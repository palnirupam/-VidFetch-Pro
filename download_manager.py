"""
Download Manager for YouTube Downloader

This module orchestrates downloads, validates inputs, and manages threading.
"""

import os
import threading
from pathlib import Path
from typing import Callable, Tuple
from urllib.parse import urlparse, parse_qs
from downloader import YouTubeDownloader


class DownloadManager:
    """Core business logic coordinator for download operations."""
    
    def __init__(self, gui_callback: Callable):
        """
        Initialize with GUI callback for progress updates.
        
        Args:
            gui_callback: Callback function for updating GUI with progress
        """
        self.gui_callback = gui_callback
        self.download_thread = None
        self.is_downloading = False
        self.download_lock = threading.Lock()
        self.downloader = YouTubeDownloader()
        self.cancel_requested = False  # Flag for cancellation
        
    def validate_url(self, url: str) -> Tuple[bool, str]:
        """
        Validate YouTube URL format.
        
        Args:
            url: YouTube URL to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check if URL is empty
        if not url or not url.strip():
            return False, "Please enter a YouTube URL"
        
        url = url.strip()
        
        try:
            parsed = urlparse(url)
            
            # Check for valid YouTube domains
            valid_domains = ['youtube.com', 'www.youtube.com', 'youtu.be', 'm.youtube.com']
            if parsed.netloc not in valid_domains:
                return False, "Invalid YouTube URL. Please enter a valid video URL."
            
            # Check for playlist URLs and reject them
            # Playlists can be identified by 'list=' parameter or '/playlist' path
            if 'list=' in url.lower() or '/playlist' in parsed.path.lower():
                return False, "Playlists are not supported. Please enter a single video URL."
            
            # For youtube.com, check for video ID in query parameters
            if parsed.netloc in ['youtube.com', 'www.youtube.com', 'm.youtube.com']:
                # Check if it's a watch URL with video ID
                if '/watch' in parsed.path:
                    query_params = parse_qs(parsed.query)
                    if 'v' not in query_params:
                        return False, "Invalid YouTube URL. Missing video ID."
                # Check for shorts URLs
                elif '/shorts/' not in parsed.path and '/embed/' not in parsed.path and '/v/' not in parsed.path:
                    return False, "Invalid YouTube URL format."
            
            # For youtu.be, check for video ID in path
            elif parsed.netloc == 'youtu.be':
                if not parsed.path or parsed.path == '/':
                    return False, "Invalid YouTube URL. Missing video ID."
            
            return True, ""
            
        except Exception:
            return False, "Invalid URL format. Please enter a valid YouTube URL."
    
    def validate_download_location(self, path: str) -> Tuple[bool, str]:
        """
        Check if download location is writable.
        
        Args:
            path: File system path to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check if path is empty
        if not path or not path.strip():
            return False, "Please select a download location"
        
        path = path.strip()
        
        try:
            # Convert to Path object for cross-platform handling
            path_obj = Path(path)
            
            # Check if directory exists
            if not path_obj.exists():
                return False, "Download location does not exist. Please choose a valid folder."
            
            # Check if it's a directory
            if not path_obj.is_dir():
                return False, "Download location must be a folder, not a file."
            
            # Check if directory is writable
            if not os.access(path_obj, os.W_OK):
                return False, "Download location is not writable. Please choose a different folder."
            
            return True, ""
            
        except Exception as e:
            return False, f"Invalid download location: {str(e)}"
    
    def start_download(self, url: str, quality: str, format: str, 
                      download_path: str) -> bool:
        """
        Initiate download in background thread.
        
        Args:
            url: YouTube video URL
            quality: Video quality (480p, 720p, 1080p, 4K, 8K)
            format: Output format (MP4, MP3)
            download_path: Destination directory path
            
        Returns:
            True if started successfully, False otherwise
        """
        # Check smart rate limiting
        from smart_rate_limiter import get_rate_limiter
        rate_limiter = get_rate_limiter()
        
        can_proceed, reason = rate_limiter.can_download()
        if not can_proceed:
            # Notify GUI about rate limit
            self.gui_callback('error', f"Rate limit: {reason}")
            return False
        
        # Thread-safe check to prevent concurrent downloads
        with self.download_lock:
            if self.is_downloading:
                return False
            self.is_downloading = True
            self.cancel_requested = False  # Reset cancel flag
        
        # Record download attempt
        rate_limiter.record_download()
        
        # Create and start download thread
        self.download_thread = threading.Thread(
            target=self._download_worker,
            args=(url, quality, format, download_path),
            daemon=True
        )
        self.download_thread.start()
        return True
    
    def cancel_download(self):
        """Request cancellation of current download."""
        with self.download_lock:
            if self.is_downloading:
                self.cancel_requested = True
                return True
            return False
    
    def _download_worker(self, url: str, quality: str, format: str, 
                        download_path: str):
        """
        Worker function executed in download thread.
        
        Args:
            url: YouTube video URL
            quality: Video quality
            format: Output format
            download_path: Destination directory path
        """
        try:
            # Check for cancellation before starting
            if self.cancel_requested:
                self.gui_callback('cancelled')
                return
            
            # Call YouTubeDownloader with progress callback
            success, message = self.downloader.download(
                url=url,
                quality=quality,
                format=format,
                output_path=download_path,
                progress_callback=self._progress_callback,
                cancel_check=lambda: self.cancel_requested
            )
            
            # Check if cancelled during download
            if self.cancel_requested:
                self.gui_callback('cancelled')
                return
            
            # Check if file already exists (success=None means duplicate)
            if success is None:
                # File exists, ask user what to do
                self.gui_callback('duplicate', message, url, quality, format, download_path)
                return
            
            # Notify GUI of completion
            if success:
                self.gui_callback('success', message)
            else:
                self.gui_callback('error', message)
                
        except Exception as e:
            # Handle unexpected exceptions
            if self.cancel_requested:
                self.gui_callback('cancelled')
            else:
                error_message = f"Unexpected error: {str(e)}"
                self.gui_callback('error', error_message)
            
        finally:
            # Reset download state
            with self.download_lock:
                self.is_downloading = False
                self.cancel_requested = False
    
    def continue_download_with_action(self, url: str, quality: str, format: str,
                                     download_path: str, action: str, existing_file: str = None):
        """
        Continue download after user chooses action for duplicate file.
        
        Args:
            url: YouTube video URL
            quality: Video quality
            format: Output format
            download_path: Destination directory path
            action: User's choice ('replace', 'keep_both', 'cancel')
            existing_file: Path to existing file
        """
        try:
            success, message = self.downloader.download_with_action(
                url=url,
                quality=quality,
                format=format,
                output_path=download_path,
                progress_callback=self._progress_callback,
                action=action,
                existing_file=existing_file,
                cancel_check=lambda: self.cancel_requested
            )
            
            if success:
                self.gui_callback('success', message)
            else:
                self.gui_callback('error', message)
                
        except Exception as e:
            error_message = f"Unexpected error: {str(e)}"
            self.gui_callback('error', error_message)
        
        finally:
            with self.download_lock:
                self.is_downloading = False
    
    def _progress_callback(self, percentage: float, status: str, speed: float = None):
        """
        Progress callback for YouTubeDownloader.
        
        Args:
            percentage: Download completion percentage (0-100)
            status: Current status ('downloading', 'processing', 'failed')
            speed: Download speed in bytes per second (optional)
        """
        # Forward progress updates to GUI callback
        self.gui_callback('progress', percentage, status, speed)
