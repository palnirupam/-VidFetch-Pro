"""
Smart Rate Limiter - Mimics Human Behavior

This makes your downloads look more natural to YouTube.
"""

import time
import random
from datetime import datetime, timedelta
from pathlib import Path
import json


class SmartRateLimiter:
    """Intelligent rate limiting to avoid bot detection."""
    
    def __init__(self):
        """Initialize rate limiter with tracking."""
        self.state_file = Path.home() / ".youtube_downloader" / "rate_limit_state.json"
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        
        self.state = self._load_state()
        
        # Configuration
        self.min_delay = 30  # Minimum 30 seconds between downloads
        self.max_delay = 120  # Maximum 2 minutes between downloads
        self.downloads_per_hour_limit = 10  # Max 10 downloads per hour
        self.daily_limit = 50  # Max 50 downloads per day
        
    def _load_state(self):
        """Load rate limit state from file."""
        try:
            if self.state_file.exists():
                with open(self.state_file, 'r') as f:
                    return json.load(f)
        except Exception:
            pass
        
        return {
            'last_download_time': 0,
            'downloads_today': 0,
            'last_reset_date': datetime.now().strftime('%Y-%m-%d'),
            'recent_downloads': []  # Last hour
        }
    
    def _save_state(self):
        """Save rate limit state to file."""
        try:
            with open(self.state_file, 'w') as f:
                json.dump(self.state, f, indent=2)
        except Exception as e:
            print(f"Failed to save rate limit state: {e}")
    
    def _reset_daily_counter(self):
        """Reset daily counter if it's a new day."""
        today = datetime.now().strftime('%Y-%m-%d')
        
        if self.state['last_reset_date'] != today:
            self.state['downloads_today'] = 0
            self.state['last_reset_date'] = today
            self._save_state()
    
    def _clean_recent_downloads(self):
        """Remove downloads older than 1 hour."""
        one_hour_ago = time.time() - 3600
        
        self.state['recent_downloads'] = [
            t for t in self.state['recent_downloads']
            if t > one_hour_ago
        ]
    
    def can_download(self) -> tuple[bool, str]:
        """
        Check if download is allowed based on rate limits.
        
        Returns:
            Tuple of (allowed, reason)
        """
        self._reset_daily_counter()
        self._clean_recent_downloads()
        
        # Check daily limit
        if self.state['downloads_today'] >= self.daily_limit:
            return (False, f"Daily limit reached ({self.daily_limit} downloads). Try again tomorrow.")
        
        # Check hourly limit
        if len(self.state['recent_downloads']) >= self.downloads_per_hour_limit:
            return (False, f"Hourly limit reached ({self.downloads_per_hour_limit} downloads). Wait a bit.")
        
        # Check minimum delay
        current_time = time.time()
        time_since_last = current_time - self.state['last_download_time']
        
        if time_since_last < self.min_delay:
            wait_time = int(self.min_delay - time_since_last)
            return (False, f"Please wait {wait_time} seconds before next download.")
        
        return (True, "OK")
    
    def calculate_smart_delay(self) -> float:
        """
        Calculate intelligent delay that mimics human behavior.
        
        Returns:
            Delay in seconds
        """
        # Base delay with randomness
        base_delay = random.uniform(self.min_delay, self.max_delay)
        
        # Add extra delay if many recent downloads
        recent_count = len(self.state['recent_downloads'])
        if recent_count > 5:
            # Getting aggressive, slow down more
            base_delay *= 1.5
        
        # Add extra delay during peak hours (YouTube is more strict)
        current_hour = datetime.now().hour
        if 18 <= current_hour <= 23:  # Evening peak hours
            base_delay *= 1.3
        
        # Add random jitter to look more human
        jitter = random.uniform(-5, 10)
        
        return max(self.min_delay, base_delay + jitter)
    
    def record_download(self):
        """Record a successful download."""
        current_time = time.time()
        
        self.state['last_download_time'] = current_time
        self.state['downloads_today'] += 1
        self.state['recent_downloads'].append(current_time)
        
        self._save_state()
    
    def get_stats(self) -> dict:
        """Get current rate limit statistics."""
        self._reset_daily_counter()
        self._clean_recent_downloads()
        
        return {
            'downloads_today': self.state['downloads_today'],
            'daily_limit': self.daily_limit,
            'downloads_this_hour': len(self.state['recent_downloads']),
            'hourly_limit': self.downloads_per_hour_limit,
            'time_since_last': int(time.time() - self.state['last_download_time']),
            'min_delay': self.min_delay
        }
    
    def wait_if_needed(self) -> bool:
        """
        Wait if rate limit requires it.
        
        Returns:
            True if waited, False if no wait needed
        """
        can_proceed, reason = self.can_download()
        
        if not can_proceed:
            print(f"⏳ Rate limit: {reason}")
            
            # Extract wait time from reason if present
            if "wait" in reason.lower() and "seconds" in reason.lower():
                try:
                    wait_time = int(reason.split()[2])
                    print(f"⏳ Waiting {wait_time} seconds...")
                    time.sleep(wait_time)
                    return True
                except Exception:
                    pass
            
            return False
        
        return False


# Global instance
_rate_limiter = None


def get_rate_limiter() -> SmartRateLimiter:
    """Get global rate limiter instance."""
    global _rate_limiter
    if _rate_limiter is None:
        _rate_limiter = SmartRateLimiter()
    return _rate_limiter
