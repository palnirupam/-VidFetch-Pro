"""
Video/Audio Merger for YouTube Downloader

This module provides Python-based video and audio merging without FFmpeg.
Uses moviepy as an alternative to FFmpeg.
"""

import os
from pathlib import Path
from typing import Tuple, Optional
from moviepy.editor import VideoFileClip, AudioFileClip


class VideoMerger:
    """Handles video and audio merging using Python libraries."""
    
    def __init__(self):
        """Initialize video merger."""
        self.temp_files = []
    
    def merge_video_audio(self, video_path: str, audio_path: str, output_path: str) -> Tuple[bool, str]:
        """
        Merge video and audio files.
        
        Args:
            video_path: Path to video file
            audio_path: Path to audio file
            output_path: Path for output file
            
        Returns:
            Tuple of (success, message/error)
        """
        try:
            print("🎬 Merging video and audio...")
            
            # Load video and audio
            video = VideoFileClip(video_path)
            audio = AudioFileClip(audio_path)
            
            # Set audio to video
            final_video = video.set_audio(audio)
            
            # Write output
            final_video.write_videofile(
                output_path,
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                logger=None  # Suppress moviepy logs
            )
            
            # Cleanup
            video.close()
            audio.close()
            final_video.close()
            
            # Remove temp files
            if os.path.exists(video_path):
                os.remove(video_path)
            if os.path.exists(audio_path):
                os.remove(audio_path)
            
            print("✅ Video and audio merged successfully")
            return (True, output_path)
            
        except Exception as e:
            print(f"❌ Merge failed: {e}")
            return (False, f"Failed to merge video and audio: {str(e)}")
    
    def convert_to_mp3(self, audio_path: str, output_path: str) -> Tuple[bool, str]:
        """
        Convert audio file to MP3.
        
        Args:
            audio_path: Path to audio file
            output_path: Path for output MP3 file
            
        Returns:
            Tuple of (success, message/error)
        """
        try:
            print("🎵 Converting to MP3...")
            
            # Load audio
            audio = AudioFileClip(audio_path)
            
            # Write as MP3
            audio.write_audiofile(
                output_path,
                codec='mp3',
                bitrate='192k',
                logger=None  # Suppress moviepy logs
            )
            
            # Cleanup
            audio.close()
            
            # Remove temp file
            if os.path.exists(audio_path):
                os.remove(audio_path)
            
            print("✅ Audio converted to MP3 successfully")
            return (True, output_path)
            
        except Exception as e:
            print(f"❌ Conversion failed: {e}")
            return (False, f"Failed to convert to MP3: {str(e)}")
    
    def cleanup(self):
        """Clean up temporary files."""
        for temp_file in self.temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except Exception:
                pass


# Global video merger instance
_video_merger = None

def get_video_merger() -> VideoMerger:
    """Get global video merger instance."""
    global _video_merger
    if _video_merger is None:
        _video_merger = VideoMerger()
    return _video_merger