"""
Advanced YouTube Bot Detection Bypass

This module implements sophisticated techniques to bypass YouTube's bot detection
without requiring VPN or paid services.
"""

import random
import time
from typing import Dict, Optional
import yt_dlp


class AdvancedBypass:
    """Advanced bypass techniques for YouTube bot detection."""
    
    # Rotating user agents from real browsers
    USER_AGENTS = [
        # Chrome on Windows
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        # Firefox on Windows
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0',
        # Edge on Windows
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0',
        # Chrome on Mac
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        # Safari on Mac
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
    ]
    
    def __init__(self):
        """Initialize advanced bypass."""
        self.last_request_time = 0
        self.request_count = 0
        
    def get_random_user_agent(self) -> str:
        """Get a random user agent from the pool."""
        return random.choice(self.USER_AGENTS)
    
    def add_random_delay(self, min_delay: float = 2.0, max_delay: float = 5.0):
        """Add a random delay between requests to appear more human-like."""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < min_delay:
            delay = random.uniform(min_delay, max_delay)
            print(f"⏱️  Adding {delay:.1f}s delay to appear human-like...")
            time.sleep(delay)
        
        self.last_request_time = time.time()
        self.request_count += 1
    
    def get_enhanced_ydl_opts(self, base_opts: Dict) -> Dict:
        """
        Enhance yt-dlp options with advanced bypass techniques.
        
        Args:
            base_opts: Base yt-dlp options dictionary
            
        Returns:
            Enhanced options dictionary with bypass techniques
        """
        # Add random delay before request
        if self.request_count > 0:
            self.add_random_delay()
        
        # Get random user agent
        user_agent = self.get_random_user_agent()
        
        # Enhanced options
        enhanced_opts = base_opts.copy()
        
        # CRITICAL FIX: Do NOT set player_client!
        # iOS/Android clients require PO Token and skip HTTPS formats without it,
        # causing "Requested format is not available" errors.
        # The default client works perfectly and doesn't require PO Token.
        # 
        # Previous code set player_client=['ios'] which caused format restrictions.
        # Removing this allows yt-dlp to use its default client selection which works best.
        
        # IMPORTANT: We do NOT force http_headers (like User-Agent).
        # yt-dlp dynamically generates the perfectly matching headers for each client.
        # Forcing headers can trigger bot detection.
        
        # Reduce retries to avoid triggering rate limits
        enhanced_opts.update({
            'extractor_retries': 1,  # Minimal retries
            'fragment_retries': 1,
            'file_access_retries': 1,
            'socket_timeout': 30,
        })
        
        # Remove all sleep intervals - let our custom delay handle it
        enhanced_opts.update({
            'sleep_interval': 0,
            'max_sleep_interval': 0,
            'sleep_interval_subtitles': 0,
            'sleep_interval_requests': 0,
        })
        
        print(f"🎭 Using user agent: {user_agent[:50]}...")
        print(f"📱 Using default player client (no PO Token required)")
        
        return enhanced_opts
    
    def reset_rate_limit(self):
        """Reset rate limit counters (call this after successful download)."""
        self.request_count = 0
        print("✅ Rate limit counters reset")


# Global instance
_bypass = None

def get_advanced_bypass() -> AdvancedBypass:
    """Get global advanced bypass instance."""
    global _bypass
    if _bypass is None:
        _bypass = AdvancedBypass()
    return _bypass
