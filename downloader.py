"""
yt-dlp Integration for YouTube Downloader

This module provides a wrapper around the yt-dlp library for YouTube content retrieval.
"""

from typing import Callable, Tuple, Dict
import yt_dlp
from pathlib import Path
from config import QUALITY_MAP, FORMAT_MAP


class YouTubeDownloader:
    """Wrapper around yt-dlp for downloading YouTube content."""
    
    def __init__(self):
        """Initialize yt-dlp configuration."""
        self.progress_callback = None
        self.cancel_check = None
        self.last_progress_time = 0
        
        # Initialize cookies on startup
        self._setup_cookies()
    
    def get_available_qualities(self, url: str) -> Tuple[bool, any]:
        """
        Get available video qualities for a YouTube URL.
        
        Args:
            url: YouTube video URL
            
        Returns:
            Tuple of (success, data)
            - If success: data is list of available qualities ["480p", "720p", "1080p", "4K"]
            - If failed: data is error message string
        """
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': False,
            }
            
            # Add cookies if available
            from cookie_manager import get_best_cookies
            cookie_file = get_best_cookies()
            if cookie_file:
                ydl_opts['cookiefile'] = cookie_file
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Get all available formats
                formats = info.get('formats', [])
                
                # Find maximum available height
                max_height = 0
                for fmt in formats:
                    height = fmt.get('height', 0)
                    if height and height > max_height:
                        max_height = height
                
                # Map heights to quality labels
                available_qualities = []
                quality_map = {
                    480: "480p",
                    720: "720p",
                    1080: "1080p",
                    2160: "4K",
                    4320: "8K"
                }
                
                for height, label in quality_map.items():
                    if max_height >= height:
                        available_qualities.append(label)
                
                # If no qualities found, return at least 480p
                if not available_qualities:
                    available_qualities = ["480p"]
                
                return (True, available_qualities)
                
        except Exception as e:
            return (False, f"Failed to fetch video info: {str(e)}")
    
    def download(self, url: str, quality: str, format: str, 
                output_path: str, progress_callback: Callable, cancel_check: Callable = None) -> Tuple[bool, str]:
        """
        Download video with specified options.
        
        Args:
            url: YouTube video URL
            quality: Video quality (480p, 720p, 1080p, 4K, 8K)
            format: Output format (MP4, MP3)
            output_path: Destination directory path
            progress_callback: Callback for progress updates
            cancel_check: Optional callable that returns True if cancellation is requested
            
        Returns:
            Tuple of (success, message/error)
            Special return: (None, filepath) means file exists, need user confirmation
        """
        try:
            self.progress_callback = progress_callback
            self.cancel_check = cancel_check
            
            # Check if FFmpeg is available
            import shutil
            has_ffmpeg = shutil.which("ffmpeg") is not None or (Path("ffmpeg/ffmpeg.exe").exists())
            
            # Get video info first to get the title
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)
                video_title = info.get('title', 'video')
            
            # Sanitize filename exactly like yt-dlp does with restrictfilenames
            import re
            # Remove special characters
            video_title = re.sub(r'[^\w\s-]', '', video_title)
            # Replace spaces with underscores
            video_title = re.sub(r'[-\s]+', '_', video_title)
            # Limit length
            video_title = video_title[:200]
            
            # Check for duplicate file
            ext = 'mp3' if format == "Audio" else 'mp4'
            base_filename = Path(output_path) / f"{video_title}.{ext}"
            
            print(f"Checking for duplicate: {base_filename}")
            
            # If file exists, return special signal for user confirmation
            if base_filename.exists():
                print(f"File exists! Returning duplicate signal")
                return (None, str(base_filename))
            
            ydl_opts = self._build_ydl_opts(quality, format, output_path, progress_callback)
            ydl_opts['outtmpl'] = str(base_filename.with_suffix(''))  # Remove extension, yt-dlp adds it
            
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    filename = ydl.prepare_filename(info)
                    
                # Check if we need to do post-processing with Python
                if not has_ffmpeg:
                    from video_merger import get_video_merger
                    merger = get_video_merger()
                    
                    if format == "Audio":
                        # Convert audio to MP3 using Python
                        mp3_filename = Path(filename).with_suffix('.mp3')
                        success, result = merger.convert_to_mp3(filename, str(mp3_filename))
                        if success:
                            filename = result
                        else:
                            return (False, result)
                    else:
                        # Check if video and audio need merging
                        # yt-dlp might have downloaded them separately
                        video_file = Path(filename).with_suffix('.f' + info.get('format_id', '') + '.mp4')
                        audio_file = Path(filename).with_suffix('.f' + info.get('format_id', '') + '.m4a')
                        
                        if video_file.exists() and audio_file.exists():
                            # Merge video and audio using Python
                            merged_filename = Path(filename).with_suffix('.mp4')
                            success, result = merger.merge_video_audio(
                                str(video_file), 
                                str(audio_file), 
                                str(merged_filename)
                            )
                            if success:
                                filename = result
                            else:
                                return (False, result)
                    
                    # For Audio format, ensure .mp3 extension
                    if format == "Audio" and not filename.endswith('.mp3'):
                        filename = str(Path(filename).with_suffix('.mp3'))
                
                return (True, f"Download completed: {filename}")
                
            except yt_dlp.utils.DownloadCancelled:
                # Clean up partial files
                import glob
                partial_files = glob.glob(str(base_filename.with_suffix('')) + '*')
                for partial_file in partial_files:
                    try:
                        Path(partial_file).unlink(missing_ok=True)
                    except Exception:
                        pass
                return (False, "Download cancelled by user")
                
        except yt_dlp.utils.DownloadError as e:
            error_msg = str(e)
            if "sign in to confirm" in error_msg.lower() or "bot" in error_msg.lower():
                # Trigger proxy rotation on bot detection
                try:
                    from proxy_manager import get_proxy_manager
                    proxy_manager = get_proxy_manager()
                    proxy_manager.on_bot_detection()
                except Exception:
                    pass
                
                # Try alternative extraction method
                print("🤖 Bot detection triggered - trying alternative method...")
                try:
                    from bypass_helper import try_alternative_extraction, get_bypass_suggestions
                    success, result = try_alternative_extraction(url, output_path)
                    
                    if success:
                        return (True, f"Download completed using alternative method: {result}")
                    else:
                        suggestions = get_bypass_suggestions()
                        suggestion_text = "\n".join([f"   • {s}" for s in suggestions[:3]])
                        return (False, f"YouTube bot detection active. Try:\n{suggestion_text}")
                        
                except Exception as alt_error:
                    return (False, "YouTube bot detection triggered. Try:\n   • Wait 10-15 minutes\n   • Use a different video\n   • Try again later\n   • Configure a proxy")
                
            elif "too many requests" in error_msg.lower() or "429" in error_msg:
                return (False, "Rate limited by YouTube. Please wait 10-15 minutes before trying again.")
            elif "unavailable" in error_msg.lower():
                return (False, "This video is not available.")
            elif "private" in error_msg.lower():
                return (False, "This video is private.")
            elif "age" in error_msg.lower() and "restricted" in error_msg.lower():
                return (False, "This video is age-restricted and cannot be downloaded.")
            elif "no supported javascript runtime" in error_msg.lower():
                return (False, "JavaScript runtime required. This is a YouTube restriction - try a different video.")
            else:
                return (False, f"Download failed: {error_msg}")
        except PermissionError:
            return (False, "Permission denied. Check download location access.")
        except OSError as e:
            error_msg = str(e)
            if "ffmpeg" in error_msg.lower():
                return (False, "FFmpeg error. Run 'python setup_ffmpeg.py' to install FFmpeg automatically.")
            return (False, f"File system error: {error_msg}")
        except Exception as e:
            error_msg = str(e)
            if "ffmpeg" in error_msg.lower() or "merging" in error_msg.lower():
                return (False, "FFmpeg is required for this quality. Run 'python setup_ffmpeg.py' to install it.")
            return (False, f"Unexpected error: {error_msg}")
    
    def download_with_action(self, url: str, quality: str, format: str, 
                            output_path: str, progress_callback: Callable,
                            action: str, existing_file: str = None, cancel_check: Callable = None) -> Tuple[bool, str]:
        """
        Download with specific action for duplicate files.
        
        Args:
            url: YouTube video URL
            quality: Video quality
            format: Output format
            output_path: Destination directory path
            progress_callback: Callback for progress updates
            action: 'replace', 'keep_both', or 'cancel'
            existing_file: Path to existing file (for replace action)
            cancel_check: Optional callable that returns True if cancellation is requested
            
        Returns:
            Tuple of (success, message/error)
        """
        try:
            if action == 'cancel':
                return (False, "Download cancelled by user")
            
            self.progress_callback = progress_callback
            self.cancel_check = cancel_check
            
            # Check if FFmpeg is available
            import shutil
            has_ffmpeg = shutil.which("ffmpeg") is not None or (Path("ffmpeg/ffmpeg.exe").exists())
            
            # Get video info
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                info = ydl.extract_info(url, download=False)
                video_title = info.get('title', 'video')
            
            # Sanitize filename exactly like yt-dlp does with restrictfilenames
            import re
            # Remove special characters
            video_title = re.sub(r'[^\w\s-]', '', video_title)
            # Replace spaces with underscores
            video_title = re.sub(r'[-\s]+', '_', video_title)
            # Limit length
            video_title = video_title[:200]
            
            ext = 'mp3' if format == "Audio" else 'mp4'
            
            if action == 'replace' and existing_file:
                # Delete existing file
                Path(existing_file).unlink(missing_ok=True)
                output_filename = Path(existing_file)
            elif action == 'keep_both':
                # Create new filename with number
                base_filename = Path(output_path) / f"{video_title}.{ext}"
                counter = 1
                while True:
                    new_filename = Path(output_path) / f"{video_title} ({counter}).{ext}"
                    if not new_filename.exists():
                        output_filename = new_filename
                        break
                    counter += 1
            else:
                output_filename = Path(output_path) / f"{video_title}.{ext}"
            
            ydl_opts = self._build_ydl_opts(quality, format, output_path, progress_callback)
            ydl_opts['outtmpl'] = str(output_filename.with_suffix(''))
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                
                # Check if we need to do post-processing with Python
                if not has_ffmpeg:
                    from video_merger import get_video_merger
                    merger = get_video_merger()
                    
                    if format == "Audio":
                        mp3_filename = Path(filename).with_suffix('.mp3')
                        success, result = merger.convert_to_mp3(filename, str(mp3_filename))
                        if success:
                            filename = result
                        else:
                            return (False, result)
                    else:
                        video_file = Path(filename).with_suffix('.f' + info.get('format_id', '') + '.mp4')
                        audio_file = Path(filename).with_suffix('.f' + info.get('format_id', '') + '.m4a')
                        
                        if video_file.exists() and audio_file.exists():
                            merged_filename = Path(filename).with_suffix('.mp4')
                            success, result = merger.merge_video_audio(
                                str(video_file), 
                                str(audio_file), 
                                str(merged_filename)
                            )
                            if success:
                                filename = result
                            else:
                                return (False, result)
                
                if format == "Audio" and not filename.endswith('.mp3'):
                    filename = str(Path(filename).with_suffix('.mp3'))
                
                return (True, f"Download completed: {filename}")
                
        except Exception as e:
            error_msg = str(e)
            if "ffmpeg" in error_msg.lower() or "merging" in error_msg.lower():
                return (False, "FFmpeg is required for this quality. Run 'python setup_ffmpeg.py' to install it.")
            return (False, f"Unexpected error: {error_msg}")
    
    def _build_ydl_opts(self, quality: str, format: str, 
                       output_path: str, progress_callback: Callable) -> Dict:
        """
        Build yt-dlp options dictionary.
        
        Args:
            quality: Video quality
            format: Output format
            output_path: Destination directory path
            progress_callback: Callback for progress updates
            
        Returns:
            Dictionary of yt-dlp options
        """
        # Base options with enhanced bot detection bypass
        ydl_opts = {
            'outtmpl': str(Path(output_path) / '%(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'restrictfilenames': True,  # Sanitize filenames automatically
            'no_warnings': True,
            'ignoreerrors': False,
            'nooverwrites': False,  # Allow overwriting/renaming duplicates
            'overwrites': False,  # Don't overwrite, create new file with number
        }
        
        # Add retry configuration with exponential backoff
        try:
            from retry_manager import get_retry_config, get_user_agent
            retry_config = get_retry_config()
            # Don't use retry config - it may cause more detection
            # ydl_opts.update(retry_config)
            
            # Use rotating user agent
            user_agent = get_user_agent()
            print(f"🔄 Using rotating user agent")
        except Exception as e:
            # Fallback to default retry settings - MINIMAL retries
            ydl_opts.update({
                'extractor_retries': 2,  # Reduced from 5
                'fragment_retries': 2,   # Reduced from 5
                'file_access_retries': 2,
            })
            user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        
        # Add OAuth token if available (DISABLED - not implemented)
        # OAuth functionality removed to keep codebase clean
        
        # Add proxy if configured
        try:
            from proxy_manager import get_proxy
            proxy_url = get_proxy()
            
            if proxy_url:
                ydl_opts['proxy'] = proxy_url
                print(f"🌐 Using proxy: {proxy_url}")
        except Exception as e:
            print(f"Proxy not available: {e}")
        
        # Check if FFmpeg is available
        import shutil
        has_ffmpeg = shutil.which("ffmpeg") is not None or (Path("ffmpeg/ffmpeg.exe").exists())
        
        # Add PO Token for enhanced bot bypass (DISABLED - not implemented)
        # PO Token functionality removed to keep codebase clean
        
        # Add cookies for bot detection bypass
        from cookie_manager import get_best_cookies
        cookie_file = get_best_cookies()
        if cookie_file:
            ydl_opts['cookiefile'] = cookie_file
            print("🍪 Using cookies for YouTube access")
        
        # Enhanced headers to mimic real browser more closely
        ydl_opts['http_headers'] = {
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
        }
        
        # Reduce throttling to avoid triggering bot detection
        # CRITICAL: Set all sleep intervals to 0 to avoid YouTube's aggressive rate limiting
        ydl_opts.update({
            'sleep_interval': 0,
            'max_sleep_interval': 0,  # Don't allow ANY forced sleeping
            'sleep_interval_subtitles': 0,
            'sleep_interval_requests': 0,
            'sleep_interval_fragments': 0,
        })
        
        # Add more aggressive bot bypass options
        ydl_opts.update({
            'extract_flat': False,
            'no_check_certificate': False,  # Changed to False for better compatibility
            'prefer_insecure': False,
            'call_home': False,
            'no_color': True,
            'quiet': False,  # Show output for debugging
            'no_warnings': False,  # Show warnings to understand issues
        })
        
        # Set FFmpeg location if available locally
        if Path("ffmpeg/ffmpeg.exe").exists():
            ydl_opts['ffmpeg_location'] = str(Path("ffmpeg").absolute())
        
        # Get format configuration
        format_config = FORMAT_MAP.get(format, FORMAT_MAP["Video"])
        
        if format == "Audio":
            # Audio-only download
            ydl_opts['format'] = 'bestaudio/best'
            
            if has_ffmpeg:
                # Use FFmpeg for conversion
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            else:
                # Download audio, will convert using Python later
                print("🎵 Will convert to MP3 using Python (no FFmpeg needed)")
        else:
            # Video download with quality selection
            quality_format = QUALITY_MAP.get(quality, QUALITY_MAP["720p"])
            
            # Map quality to height
            quality_height_map = {
                "480p": 480,
                "720p": 720,
                "1080p": 1080,
                "4K": 2160,
                "8K": 4320
            }
            height = quality_height_map.get(quality, 720)
            
            if has_ffmpeg:
                # With FFmpeg: can merge video+audio
                ydl_opts['format'] = quality_format
            else:
                # Without FFmpeg: download best video and audio separately, merge with Python
                ydl_opts['format'] = f'bestvideo[height<={height}]+bestaudio/best[height<={height}]'
                print(f"🎬 Will merge video+audio using Python (no FFmpeg needed)")
        
        return ydl_opts
    
    def _progress_hook(self, d: Dict):
        """
        Process yt-dlp progress updates and call callback.
        
        Args:
            d: Progress dictionary from yt-dlp
        """
        # Check for cancellation request
        if self.cancel_check and self.cancel_check():
            raise yt_dlp.utils.DownloadCancelled("Download cancelled by user")
        
        if not self.progress_callback:
            return
        
        import time
        current_time = time.time()
        
        status = d.get('status')
        
        if status == 'downloading':
            # Throttle progress updates to ~1 per second
            if current_time - self.last_progress_time < 1.0:
                return
            
            self.last_progress_time = current_time
            
            # Calculate percentage
            downloaded = d.get('downloaded_bytes', 0)
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            
            # Get download speed
            speed = d.get('speed')  # bytes per second
            
            if total > 0:
                percentage = (downloaded / total) * 100
                # Pass speed along with percentage and status
                self.progress_callback(percentage, 'downloading', speed)
        
        elif status == 'finished':
            # Always send final 100% update
            self.progress_callback(100, 'processing', None)
        
        elif status == 'error':
            self.progress_callback(0, 'failed', None)
    
    def _setup_cookies(self):
        """Setup cookies for YouTube access."""
        try:
            from cookie_manager import get_best_cookies
            cookie_file = get_best_cookies()
            if cookie_file:
                print("🍪 Browser cookies loaded successfully")
            else:
                print("⚠️ No browser cookies found - using fallback method")
        except Exception as e:
            print(f"Cookie setup failed: {e}")
    
    def cleanup(self):
        """Cleanup resources."""
        try:
            from cookie_manager import get_cookie_manager
            cookie_manager = get_cookie_manager()
            cookie_manager.cleanup()
        except Exception:
            pass
