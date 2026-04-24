"""
Advanced YouTube Bypass Helper

This module provides additional bypass methods when standard approaches fail.
"""

import time
import random
import subprocess
from pathlib import Path


def get_alternative_download_options():
    """
    Get alternative yt-dlp options for aggressive bot detection.
    
    Returns:
        Dictionary with alternative options
    """
    return {
        # Disable all automatic sleeping
        'sleep_interval': 0,
        'max_sleep_interval': 0,
        'sleep_interval_subtitles': 0,
        'sleep_interval_requests': 0,
        'sleep_interval_fragments': 0,
        
        # Use different extraction method
        'extract_flat': False,
        'force_json': False,
        'simulate': False,
        
        # Bypass geo-restrictions
        'geo_bypass': True,
        'geo_bypass_country': 'US',
        
        # Use different user agent strategy
        'user_agent': get_random_mobile_ua(),
        
        # Reduce retries to avoid triggering more detection
        'extractor_retries': 2,
        'fragment_retries': 2,
        'file_access_retries': 2,
        
        # Use different format selection
        'format_sort': ['res:720', 'ext:mp4'],
        
        # Disable unnecessary features
        'writesubtitles': False,
        'writeautomaticsub': False,
        'writedescription': False,
        'writeinfojson': False,
        'writethumbnail': False,
    }


def get_random_mobile_ua():
    """Get random mobile user agent to appear less bot-like."""
    mobile_uas = [
        'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (iPad; CPU OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (Linux; Android 14; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
        'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36',
    ]
    return random.choice(mobile_uas)


def try_alternative_extraction(url: str, output_path: str):
    """
    Try alternative extraction method using direct yt-dlp command.
    
    Args:
        url: YouTube URL
        output_path: Output directory
        
    Returns:
        Tuple of (success, message)
    """
    try:
        # Use direct yt-dlp command with minimal options
        cmd = [
            'yt-dlp',
            '--no-warnings',
            '--no-playlist',
            '--extract-flat', 'false',
            '--user-agent', get_random_mobile_ua(),
            '--output', str(Path(output_path) / '%(title)s.%(ext)s'),
            '--format', 'best[height<=720]',
            url
        ]
        
        print("🔄 Trying alternative extraction method...")
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        if result.returncode == 0:
            return (True, "Alternative extraction successful")
        else:
            error_msg = result.stderr or result.stdout
            return (False, f"Alternative extraction failed: {error_msg}")
            
    except subprocess.TimeoutExpired:
        return (False, "Alternative extraction timed out")
    except Exception as e:
        return (False, f"Alternative extraction error: {str(e)}")


def wait_and_retry_strategy():
    """
    Implement smart waiting strategy when bot detection occurs.
    
    Returns:
        Recommended wait time in seconds
    """
    # Random wait between 5-15 minutes
    wait_time = random.randint(300, 900)
    
    print(f"⏳ YouTube bot detection active. Recommended wait: {wait_time//60} minutes")
    print("💡 Suggestions:")
    print("   1. Wait and try again later")
    print("   2. Try a different video")
    print("   3. Use a VPN/proxy")
    print("   4. Try mobile user agent")
    
    return wait_time


def get_bypass_suggestions():
    """Get user-friendly bypass suggestions."""
    return [
        "Wait 10-15 minutes before trying again",
        "Try downloading a different video first",
        "Use a VPN or proxy service",
        "Close and restart the application",
        "Try downloading during off-peak hours",
        "Use mobile data instead of WiFi (if available)",
    ]