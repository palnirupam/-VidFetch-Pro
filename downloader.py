"""
yt-dlp Integration for YouTube Downloader

This module provides a wrapper around the yt-dlp library for YouTube content retrieval.
All fixes applied:
  1. Manual cookies priority everywhere (C:\YT\cookies.txt)
  2. Single extract_info() call for title + format pre-check (reduces bot detection)
  3. Fixed format string syntax for yt-dlp
  4. Progressive fallback based on actual available formats
  5. User notification when quality degradation occurs
  6. download_with_action() also uses cookies consistently
  7. Removed geo_bypass conflict
"""

from typing import Callable, Tuple, Dict, Optional
import yt_dlp
from pathlib import Path
from config import QUALITY_MAP, FORMAT_MAP, QUALITY_HEIGHT_MAP


# Manual cookies path — exported via "Get cookies.txt LOCALLY" Chrome extension
MANUAL_COOKIES_PATH = Path(r'C:\YT\cookies.txt')


def _get_cookie_file() -> Optional[str]:
    """
    Get best available cookie file.
    Priority 1: Manual cookies (C:\\YT\\cookies.txt) — most reliable
    Priority 2: Auto-extracted cookies from browser
    Returns None if no valid cookies found.
    """
    if MANUAL_COOKIES_PATH.exists():
        return str(MANUAL_COOKIES_PATH)

    try:
        from cookie_manager import get_best_cookies
        cookie_file = get_best_cookies()
        if cookie_file:
            return cookie_file
    except Exception:
        pass

    return None


def _build_info_opts() -> Dict:
    """
    Build minimal yt-dlp options for extract_info() calls.
    Includes cookies and proxy — reduces bot detection risk.
    """
    opts = {'quiet': True, 'no_warnings': True}

    cookie_file = _get_cookie_file()
    if cookie_file:
        opts['cookiefile'] = cookie_file

    try:
        from proxy_manager import get_proxy
        proxy_url = get_proxy()
        if proxy_url:
            opts['proxy'] = proxy_url
    except Exception:
        pass

    return opts


class YouTubeDownloader:
    """Wrapper around yt-dlp for downloading YouTube content."""

    def __init__(self):
        """Initialize downloader."""
        self.progress_callback = None
        self.cancel_check = None
        self.last_progress_time = 0
        self.max_available_height = 0

        self._setup_cookies()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def get_available_qualities(self, url: str) -> Tuple[bool, any]:
        """
        Get available video qualities for a YouTube URL.

        Returns:
            (True, ["480p", "720p", "1080p", ...]) on success
            (False, "error message") on failure
        """
        try:
            ydl_opts = _build_info_opts()

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                formats = info.get('formats', [])

                # Collect heights from combined formats (video+audio)
                downloadable_heights = set()
                video_heights = set()
                has_audio = False

                for fmt in formats:
                    height  = fmt.get('height', 0) or 0
                    vcodec  = fmt.get('vcodec', 'none')
                    acodec  = fmt.get('acodec', 'none')

                    if height and vcodec != 'none' and acodec != 'none':
                        downloadable_heights.add(height)

                    if height and vcodec != 'none' and acodec == 'none':
                        video_heights.add(height)

                    if vcodec == 'none' and acodec != 'none':
                        has_audio = True

                # If separate audio exists, all video heights are downloadable
                if has_audio:
                    downloadable_heights.update(video_heights)

                # Fallback: just use max height
                if not downloadable_heights:
                    max_h = max(
                        (fmt.get('height', 0) or 0 for fmt in formats),
                        default=0
                    )
                    if max_h:
                        downloadable_heights.add(max_h)

                quality_thresholds = {480: "480p", 720: "720p", 1080: "1080p", 2160: "4K", 4320: "8K"}
                max_downloadable = max(downloadable_heights) if downloadable_heights else 0

                available_qualities = [
                    label
                    for threshold, label in quality_thresholds.items()
                    if max_downloadable >= threshold
                ]

                return (True, available_qualities or ["480p"])

        except Exception as e:
            return (False, f"Failed to fetch video info: {str(e)}")

    def download(self, url: str, quality: str, format: str,
                 output_path: str, progress_callback: Callable,
                 cancel_check: Callable = None) -> Tuple[bool, str]:
        """
        Download video/audio.

        Returns:
            (True, "Download completed: <path>")  on success
            (False, "error message")              on failure
            (None, "<filepath>")                  when file already exists (needs user action)
        """
        try:
            self.progress_callback = progress_callback
            self.cancel_check = cancel_check

            import shutil
            has_ffmpeg = shutil.which("ffmpeg") is not None or Path("ffmpeg/ffmpeg.exe").exists()

            # ----------------------------------------------------------------
            # SINGLE extract_info() call — gets title AND format list
            # (reduces YouTube API calls from 3 → 2, cutting bot detection risk)
            # ----------------------------------------------------------------
            info_opts = _build_info_opts()

            cookie_file = _get_cookie_file()
            if cookie_file:
                if MANUAL_COOKIES_PATH.exists():
                    print("🍪 Using manual cookies (C:\\YT\\cookies.txt)")
                else:
                    print("🍪 Using auto-extracted cookies")
            else:
                print("⚠️ No cookies found — bot detection risk is higher")

            with yt_dlp.YoutubeDL(info_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_title = info.get('title', 'video')

                # Extract max available height for progressive fallback
                formats = info.get('formats', [])
                heights = [f.get('height', 0) for f in formats if f.get('height')]
                self.max_available_height = max(heights) if heights else 0

                print(f"🔍 Pre-check: {len(formats)} formats, "
                      f"heights={sorted(set(heights)) if heights else 'none'}, "
                      f"max={self.max_available_height}p")

            # Sanitize filename
            import re
            video_title = re.sub(r'[^\w\s-]', '', video_title)
            video_title = re.sub(r'[-\s]+', '_', video_title)
            video_title = video_title[:200]

            ext = 'mp3' if format == "Audio" else 'mp4'
            base_filename = Path(output_path) / f"{video_title}.{ext}"

            # Duplicate check
            if base_filename.exists():
                print(f"File exists: {base_filename}")
                return (None, str(base_filename))

            # Build download options
            ydl_opts = self._build_ydl_opts(quality, format, output_path, progress_callback)
            ydl_opts['outtmpl'] = str(base_filename)

            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    filename = ydl.prepare_filename(info)

                # Post-processing without FFmpeg
                if not has_ffmpeg:
                    filename = self._postprocess_without_ffmpeg(info, filename, format)
                    if filename is None:
                        return (False, "Post-processing failed")

                # Quality degradation notification
                if format == "Video" and quality in QUALITY_HEIGHT_MAP:
                    return self._build_success_message(filename, quality, info)

                return (True, f"Download completed: {filename}")

            except yt_dlp.utils.DownloadCancelled:
                self._cleanup_partial(base_filename)
                return (False, "Download cancelled by user")

        except yt_dlp.utils.DownloadError as e:
            return self._handle_download_error(e, url, output_path)
        except PermissionError:
            return (False, "Permission denied. Check download location access.")
        except OSError as e:
            if "ffmpeg" in str(e).lower():
                return (False, "FFmpeg error. Run 'python setup_ffmpeg.py' to install FFmpeg.")
            return (False, f"File system error: {str(e)}")
        except Exception as e:
            if "ffmpeg" in str(e).lower() or "merging" in str(e).lower():
                return (False, "FFmpeg is required. Run 'python setup_ffmpeg.py'.")
            return (False, f"Unexpected error: {str(e)}")

    def download_with_action(self, url: str, quality: str, format: str,
                             output_path: str, progress_callback: Callable,
                             action: str, existing_file: str = None,
                             cancel_check: Callable = None) -> Tuple[bool, str]:
        """
        Download with action for duplicate files (replace / keep_both / cancel).
        """
        try:
            if action == 'cancel':
                return (False, "Download cancelled by user")

            self.progress_callback = progress_callback
            self.cancel_check = cancel_check
            self.max_available_height = 0

            import shutil
            has_ffmpeg = shutil.which("ffmpeg") is not None or Path("ffmpeg/ffmpeg.exe").exists()

            # Get video info with cookies
            info_opts = _build_info_opts()
            with yt_dlp.YoutubeDL(info_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                video_title = info.get('title', 'video')

            import re
            video_title = re.sub(r'[^\w\s-]', '', video_title)
            video_title = re.sub(r'[-\s]+', '_', video_title)
            video_title = video_title[:200]

            ext = 'mp3' if format == "Audio" else 'mp4'

            if action == 'replace' and existing_file:
                Path(existing_file).unlink(missing_ok=True)
                output_filename = Path(existing_file)
            elif action == 'keep_both':
                base = Path(output_path) / f"{video_title}.{ext}"
                counter = 1
                while True:
                    candidate = Path(output_path) / f"{video_title} ({counter}).{ext}"
                    if not candidate.exists():
                        output_filename = candidate
                        break
                    counter += 1
            else:
                output_filename = Path(output_path) / f"{video_title}.{ext}"

            ydl_opts = self._build_ydl_opts(quality, format, output_path, progress_callback)
            ydl_opts['outtmpl'] = str(output_filename)

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)

                if not has_ffmpeg:
                    filename = self._postprocess_without_ffmpeg(info, filename, format)
                    if filename is None:
                        return (False, "Post-processing failed")

                if format == "Audio" and not filename.endswith('.mp3'):
                    filename = str(Path(filename).with_suffix('.mp3'))

                return (True, f"Download completed: {filename}")

        except Exception as e:
            if "ffmpeg" in str(e).lower() or "merging" in str(e).lower():
                return (False, "FFmpeg is required. Run 'python setup_ffmpeg.py'.")
            return (False, f"Unexpected error: {str(e)}")

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _build_ydl_opts(self, quality: str, format: str,
                        output_path: str, progress_callback: Callable) -> Dict:
        """Build complete yt-dlp options dictionary."""

        ydl_opts = {
            'outtmpl': str(Path(output_path) / '%(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'restrictfilenames': True,
            'no_warnings': True,
            'ignoreerrors': False,
            'nooverwrites': False,
            'overwrites': False,
        }

        # Advanced bypass (single iOS client — avoids multiple-client conflicts)
        try:
            from advanced_bypass import get_advanced_bypass
            bypass = get_advanced_bypass()
            ydl_opts = bypass.get_enhanced_ydl_opts(ydl_opts)
            print("🚀 Advanced bypass enabled")
        except Exception as e:
            print(f"⚠️ Advanced bypass not available: {e}")

        # Minimal retries to reduce detection
        ydl_opts.update({
            'extractor_retries': 2,
            'fragment_retries': 2,
            'file_access_retries': 2,
        })

        # Proxy
        try:
            from proxy_manager import get_proxy
            proxy_url = get_proxy()
            if proxy_url:
                ydl_opts['proxy'] = proxy_url
                print(f"🌐 Using proxy: {proxy_url}")
        except Exception:
            pass

        # FFmpeg location
        import shutil
        has_ffmpeg = shutil.which("ffmpeg") is not None or Path("ffmpeg/ffmpeg.exe").exists()
        if Path("ffmpeg/ffmpeg.exe").exists():
            ydl_opts['ffmpeg_location'] = str(Path("ffmpeg").absolute())

        # Cookies — manual takes priority
        cookie_file = _get_cookie_file()
        if cookie_file:
            ydl_opts['cookiefile'] = cookie_file
            if MANUAL_COOKIES_PATH.exists():
                print("🍪 Using manual cookies (C:\\YT\\cookies.txt)")
            else:
                print("🍪 Using auto-extracted cookies")

        # Throttling — keep at 0 (advanced_bypass handles delays)
        ydl_opts.update({
            'sleep_interval': 0,
            'max_sleep_interval': 0,
            'sleep_interval_subtitles': 0,
            'sleep_interval_requests': 0,
            'sleep_interval_fragments': 0,
        })

        ydl_opts.update({
            'extract_flat': False,
            'no_check_certificate': False,
            'prefer_insecure': False,
            'call_home': False,
            'no_color': True,
            'quiet': True,
            'no_warnings': True,
        })

        # Format selection
        if format == "Audio":
            ydl_opts['format'] = 'bestaudio/best'
            if has_ffmpeg:
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '320',
                }]
            else:
                print("🎵 Will convert to MP3 using Python (no FFmpeg)")

        else:
            requested_height = QUALITY_HEIGHT_MAP.get(quality, 720)

            if has_ffmpeg:
                # Check for format restriction using pre-fetched max_available_height
                if (quality in QUALITY_HEIGHT_MAP
                        and self.max_available_height > 0
                        and self.max_available_height < requested_height):

                    # Format restriction — build progressive fallback from actual max
                    print(f"⚠️ Format restriction detected: "
                          f"requested={quality} ({requested_height}p), "
                          f"max available={self.max_available_height}p")

                    cap = self.max_available_height
                    ydl_opts['format'] = (
                        f"bestvideo[height<={cap}]+bestaudio"
                        f"/best[height<={cap}]"
                        f"/bestvideo+bestaudio"
                        f"/best"
                    )
                    print(f"📹 Progressive fallback: capped at {cap}p")

                else:
                    # Normal download — use requested height with safe fallback
                    ydl_opts['format'] = (
                        f"bestvideo[height<={requested_height}]+bestaudio"
                        f"/best[height<={requested_height}]"
                        f"/bestvideo+bestaudio"
                        f"/best"
                    )
                    print(f"📹 Downloading {quality} "
                          f"(bestvideo[height<={requested_height}]+bestaudio/...)")

            else:
                # Without FFmpeg — single merged format
                ydl_opts['format'] = (
                    f"bestvideo[height<={requested_height}]+bestaudio"
                    f"/best[height<={requested_height}]"
                )
                print(f"🎬 Downloading {quality} (Python merge, no FFmpeg)")

        return ydl_opts

    def _build_success_message(self, filename: str, quality: str, info: Dict) -> Tuple[bool, str]:
        """Return success message, with degradation note if quality was reduced."""
        actual_height = info.get('height', 0) or 0
        requested_height = QUALITY_HEIGHT_MAP.get(quality, 720)

        if actual_height > 0 and actual_height < requested_height and self.max_available_height > 0:
            if self.max_available_height < requested_height:
                # Restriction-induced degradation
                actual_q = f"{actual_height}p"
                note = (f" (Note: Downloaded at {actual_q} due to format restrictions, "
                        f"requested {quality})")
                print(f"⚠️ Degradation: {quality} → {actual_q} "
                      f"(max available: {self.max_available_height}p)")
                return (True, f"Download completed: {filename}{note}")
            else:
                # Genuine unavailability — video native max < requested
                print(f"ℹ️ Genuine unavailability: requested {quality}, "
                      f"video max {self.max_available_height}p, got {actual_height}p")
                return (True, f"Download completed: {filename}")

        return (True, f"Download completed: {filename}")

    def _postprocess_without_ffmpeg(self, info: Dict, filename: str, format: str) -> Optional[str]:
        """Handle audio/video merging when FFmpeg is unavailable."""
        try:
            from video_merger import get_video_merger
            merger = get_video_merger()

            if format == "Audio":
                mp3_path = Path(filename).with_suffix('.mp3')
                success, result = merger.convert_to_mp3(filename, str(mp3_path))
                if success:
                    filename = result
                else:
                    return None
            else:
                fmt_id = info.get('format_id', '')
                video_file = Path(filename).with_suffix(f'.f{fmt_id}.mp4')
                audio_file = Path(filename).with_suffix(f'.f{fmt_id}.m4a')

                if video_file.exists() and audio_file.exists():
                    merged = Path(filename).with_suffix('.mp4')
                    success, result = merger.merge_video_audio(
                        str(video_file), str(audio_file), str(merged)
                    )
                    if success:
                        filename = result
                    else:
                        return None

            if format == "Audio" and not filename.endswith('.mp3'):
                filename = str(Path(filename).with_suffix('.mp3'))

            return filename

        except Exception as e:
            print(f"⚠️ Post-processing failed: {e}")
            return None

    def _cleanup_partial(self, base_filename: Path):
        """Remove partial download files after cancellation."""
        import glob
        for partial in glob.glob(str(base_filename.with_suffix('')) + '*'):
            try:
                Path(partial).unlink(missing_ok=True)
            except Exception:
                pass

    def _handle_download_error(self, e: Exception, url: str, output_path: str) -> Tuple[bool, str]:
        """Handle yt_dlp.utils.DownloadError with friendly messages."""
        error_msg = str(e)

        if "sign in to confirm" in error_msg.lower() or "bot" in error_msg.lower():
            try:
                from proxy_manager import get_proxy_manager
                get_proxy_manager().on_bot_detection()
            except Exception:
                pass

            print("🤖 Bot detection triggered — trying alternative method...")
            try:
                from network_helper import try_alternative_extraction, get_network_suggestions
                success, result = try_alternative_extraction(url, output_path)
                if success:
                    return (True, f"Download completed using alternative method: {result}")
                suggestions = get_network_suggestions()
                tip = "\n".join(f"   • {s}" for s in suggestions[:3])
                return (False, f"YouTube bot detection active. Try:\n{tip}")
            except Exception:
                return (False,
                        "YouTube bot detection triggered.\n"
                        "   • Make sure C:\\YT\\cookies.txt exists and is fresh\n"
                        "   • Re-export cookies from your browser\n"
                        "   • Wait 10-15 minutes and try again")

        if "too many requests" in error_msg.lower() or "429" in error_msg:
            return (False, "Rate limited by YouTube. Wait 10-15 minutes before retrying.")
        if "unavailable" in error_msg.lower():
            return (False, "This video is not available.")
        if "private" in error_msg.lower():
            return (False, "This video is private.")
        if "age" in error_msg.lower() and "restricted" in error_msg.lower():
            return (False, "This video is age-restricted and cannot be downloaded.")
        if "no supported javascript runtime" in error_msg.lower():
            return (False, "JavaScript runtime required. Try a different video.")

        return (False, f"Download failed: {error_msg}")

    def _progress_hook(self, d: Dict):
        """Forward yt-dlp progress to callback."""
        if self.cancel_check and self.cancel_check():
            raise yt_dlp.utils.DownloadCancelled("Download cancelled by user")

        if not self.progress_callback:
            return

        import time
        current_time = time.time()
        status = d.get('status')

        if status == 'downloading':
            if current_time - self.last_progress_time < 1.0:
                return
            self.last_progress_time = current_time

            downloaded = d.get('downloaded_bytes', 0)
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            speed = d.get('speed')

            if total > 0:
                self.progress_callback((downloaded / total) * 100, 'downloading', speed)

        elif status == 'finished':
            self.progress_callback(100, 'processing', None)

        elif status == 'error':
            self.progress_callback(0, 'failed', None)

    def _setup_cookies(self):
        """Log cookie status on startup."""
        if MANUAL_COOKIES_PATH.exists():
            print(f"🍪 Manual cookies found: {MANUAL_COOKIES_PATH}")
            print("✅ Manual cookies will be used for all downloads")
        else:
            try:
                from cookie_manager import get_best_cookies
                cookie_file = get_best_cookies()
                if cookie_file:
                    print("🍪 Browser cookies loaded successfully")
                else:
                    print("⚠️ No cookies found!")
                    print("💡 Fix: Export cookies from Chrome using 'Get cookies.txt LOCALLY' extension")
                    print(f"   Save as: {MANUAL_COOKIES_PATH}")
            except Exception as e:
                print(f"Cookie setup failed: {e}")

    def cleanup(self):
        """Release resources."""
        try:
            from cookie_manager import get_cookie_manager
            get_cookie_manager().cleanup()
        except Exception:
            pass