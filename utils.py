"""
Utility functions for YouTube Downloader
"""

import time
from pathlib import Path


def wait_with_countdown(seconds: int, message: str = "Waiting"):
    """
    Wait with a countdown display.
    
    Args:
        seconds: Number of seconds to wait
        message: Message to display
    """
    print(f"\n{message}...")
    for i in range(seconds, 0, -1):
        print(f"⏳ {i} seconds remaining...", end='\r')
        time.sleep(1)
    print("✅ Ready to continue!        ")


def clear_download_cache():
    """Clear all cached data (cookies, tokens, etc.)"""
    try:
        # Clear PO token cache
        po_cache = Path("po_token_cache.json")
        if po_cache.exists():
            po_cache.unlink()
            print("✅ Cleared PO token cache")
        
        # Clear cookie manager temp files
        from cookie_manager import get_cookie_manager
        cookie_manager = get_cookie_manager()
        cookie_manager.cleanup()
        print("✅ Cleared cookie cache")
        
        print("\n🎉 All caches cleared! Try downloading again.")
        
    except Exception as e:
        print(f"❌ Error clearing cache: {e}")


def show_bot_bypass_tips():
    """Display tips for bypassing YouTube bot detection."""
    tips = """
    🤖 YouTube Bot Detection Bypass Tips:
    
    1. ⏰ Wait 5-10 minutes between download attempts
       - YouTube tracks request frequency
       - Taking breaks helps avoid detection
    
    2. 🍪 Use browser cookies (automatic)
       - The app extracts cookies from Chrome/Firefox
       - Make sure you're logged into YouTube in your browser
    
    3. 🔄 Try different videos
       - Some videos have stricter protection
       - Test with a different video first
    
    4. 🌐 Use a VPN (if available)
       - Change your IP address
       - Helps if your IP is rate-limited
    
    5. 🧹 Clear cache and try again
       - Run: python -c "from utils import clear_download_cache; clear_download_cache()"
       - Fresh start sometimes helps
    
    6. 📱 Try lower quality
       - 480p or 720p instead of 4K
       - Lower quality = less scrutiny
    
    7. 🎵 Try MP3 format
       - Audio-only downloads are less restricted
       - Good alternative if video fails
    """
    print(tips)


if __name__ == "__main__":
    # Show tips when run directly
    show_bot_bypass_tips()
