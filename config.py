"""
Configuration and Constants for YouTube Downloader

This module contains quality mappings, format configurations, and application constants.
"""

import platform
from pathlib import Path

# Quality mapping from UI labels to yt-dlp format strings
# Optimized for maximum quality - prefers best available formats
QUALITY_MAP = {
    "480p": "bestvideo[height<=480]+bestaudio/best[height<=480]",
    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
    "4K": "bestvideo[height<=2160]+bestaudio/best[height<=2160]",
    "8K": "bestvideo[height<=4320]+bestaudio/best[height<=4320]"
}

# Format mapping for video and audio downloads
FORMAT_MAP = {
    "Video": {"format": "video", "ext": "mp4"},
    "Audio": {"format": "audio", "ext": "mp3"}
}

# Available quality options for GUI dropdown
QUALITY_OPTIONS = ["480p", "720p", "1080p", "4K", "8K"]

# Available format options for GUI dropdown
FORMAT_OPTIONS = ["Video", "Audio"]

# Quality height mapping for progressive fallback logic
QUALITY_HEIGHT_MAP = {
    "480p": 480,
    "720p": 720,
    "1080p": 1080,
    "4K": 2160,
    "8K": 4320
}


def get_default_download_location() -> Path:
    """
    Get platform-specific default downloads folder.
    
    Returns the user's Downloads folder on Windows, macOS, and Linux.
    Falls back to the user's home directory if Downloads doesn't exist.
    
    Returns:
        Path: The default download location as a Path object
    """
    home = Path.home()
    
    # All major platforms use ~/Downloads as the standard location
    if platform.system() == "Windows":
        downloads = home / "Downloads"
    elif platform.system() == "Darwin":  # macOS
        downloads = home / "Downloads"
    else:  # Linux and other Unix-like systems
        downloads = home / "Downloads"
    
    # Fallback to home directory if Downloads doesn't exist
    if not downloads.exists():
        return home
    
    return downloads
