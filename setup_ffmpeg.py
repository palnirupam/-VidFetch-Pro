"""
FFmpeg Auto-Setup for YouTube Downloader

This script automatically downloads and sets up FFmpeg for the application.
"""

import os
import sys
import zipfile
import requests
from pathlib import Path


def download_ffmpeg():
    """Download FFmpeg binary for Windows."""
    print("🔄 Downloading FFmpeg...")
    
    # FFmpeg download URL (Windows 64-bit)
    ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    
    # Create ffmpeg directory
    ffmpeg_dir = Path("ffmpeg")
    ffmpeg_dir.mkdir(exist_ok=True)
    
    # Download
    response = requests.get(ffmpeg_url, stream=True)
    zip_path = ffmpeg_dir / "ffmpeg.zip"
    
    with open(zip_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    print("📦 Extracting FFmpeg...")
    
    # Extract
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(ffmpeg_dir)
    
    # Find ffmpeg.exe
    for root, dirs, files in os.walk(ffmpeg_dir):
        if "ffmpeg.exe" in files:
            ffmpeg_exe = Path(root) / "ffmpeg.exe"
            # Move to main ffmpeg directory
            final_path = ffmpeg_dir / "ffmpeg.exe"
            ffmpeg_exe.rename(final_path)
            break
    
    # Cleanup
    zip_path.unlink()
    
    print("✅ FFmpeg setup complete!")
    return final_path


def check_ffmpeg():
    """Check if FFmpeg is available."""
    # Check system PATH first
    import shutil
    if shutil.which("ffmpeg"):
        return "system"
    
    # Check local directory
    local_ffmpeg = Path("ffmpeg/ffmpeg.exe")
    if local_ffmpeg.exists():
        return str(local_ffmpeg)
    
    return None


if __name__ == "__main__":
    ffmpeg_path = check_ffmpeg()
    
    if ffmpeg_path:
        print(f"✅ FFmpeg found: {ffmpeg_path}")
    else:
        print("❌ FFmpeg not found. Setting up...")
        try:
            download_ffmpeg()
        except Exception as e:
            print(f"❌ Failed to setup FFmpeg: {e}")
            print("Please install FFmpeg manually from: https://ffmpeg.org/download.html")