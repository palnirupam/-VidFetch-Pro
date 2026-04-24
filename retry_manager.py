"""
Retry Manager for YouTube Downloader

This module implements request throttling, exponential backoff,
and automatic retry logic with rotating user agents.
"""

import time
import random
import threading
from typing import Dict, Callable


class RetryManager:
    """Manages retry logic with exponential backoff and throttling."""
    
    def __init__(self):
        """Initialize retry manager with default configuration."""
        self.max_retries = 5
        self.base_delay = 2  # Base delay in seconds
        self.max_delay = 60  # Maximum delay in seconds
        self.jitter_range = 0.5  # Random jitter factor (0-50%)
        
        # User agent rotation
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/120.0.0.0',
        ]
        
        self.current_ua_index = 0
        self.lock = threading.Lock()
        self.last_request_time = 0
        self.min_request_interval = 2  # Minimum seconds between requests
    
    def calculate_backoff_delay(self, attempt: int) -> float:
        """
        Calculate exponential backoff delay with jitter.
        
        Args:
            attempt: Current retry attempt number (0-indexed)
            
        Returns:
            Delay in seconds
        """
        # Exponential backoff: base_delay * (2 ^ attempt)
        delay = self.base_delay * (2 ** attempt)
        
        # Cap at maximum delay
        delay = min(delay, self.max_delay)
        
        # Add random jitter to prevent thundering herd
        jitter = delay * random.uniform(-self.jitter_range, self.jitter_range)
        delay += jitter
        
        return max(0, delay)
    
    def get_user_agent(self) -> str:
        """
        Get current user agent and rotate to next.
        
        Returns:
            User agent string
        """
        with self.lock:
            ua = self.user_agents[self.current_ua_index]
            self.current_ua_index = (self.current_ua_index + 1) % len(self.user_agents)
            return ua
    
    def throttle_request(self):
        """
        Throttle requests to maintain minimum interval between requests.
        Blocks until enough time has passed since last request.
        """
        with self.lock:
            current_time = time.time()
            time_since_last = current_time - self.last_request_time
            
            if time_since_last < self.min_request_interval:
                sleep_time = self.min_request_interval - time_since_last
                # Add small random delay
                sleep_time += random.uniform(0, 1)
                time.sleep(sleep_time)
            
            self.last_request_time = time.time()
    
    def retry_with_backoff(self, func: Callable, *args, **kwargs):
        """
        Execute function with exponential backoff retry logic.
        
        Args:
            func: Function to execute
            *args: Positional arguments for function
            **kwargs: Keyword arguments for function
            
        Returns:
            Function result if successful
            
        Raises:
            Last exception if all retries exhausted
        """
        last_exception = None
        
        for attempt in range(self.max_retries):
            try:
                # Throttle request
                self.throttle_request()
                
                # Execute function
                result = func(*args, **kwargs)
                return result
                
            except Exception as e:
                last_exception = e
                
                # Check if we should retry
                if attempt < self.max_retries - 1:
                    delay = self.calculate_backoff_delay(attempt)
                    print(f"⏳ Retry attempt {attempt + 1}/{self.max_retries} after {delay:.1f}s delay")
                    time.sleep(delay)
                    
                    # Rotate user agent for next attempt
                    self.get_user_agent()
                else:
                    print(f"❌ All {self.max_retries} retry attempts exhausted")
        
        # All retries exhausted, raise last exception
        raise last_exception
    
    def get_retry_config(self) -> Dict:
        """
        Get yt-dlp compatible retry configuration.
        
        Returns:
            Dictionary with retry settings for yt-dlp
        """
        return {
            'extractor_retries': self.max_retries,
            'fragment_retries': self.max_retries,
            'file_access_retries': self.max_retries,
            'retry_sleep_functions': {
                'http': lambda n: self.calculate_backoff_delay(n),
                'fragment': lambda n: self.calculate_backoff_delay(n),
                'file_access': lambda n: self.calculate_backoff_delay(n),
                'extractor': lambda n: self.calculate_backoff_delay(n),
            },
        }
    
    def set_throttle_interval(self, seconds: float):
        """
        Set minimum interval between requests.
        
        Args:
            seconds: Minimum seconds between requests
        """
        with self.lock:
            self.min_request_interval = max(0, seconds)
    
    def set_max_retries(self, retries: int):
        """
        Set maximum number of retry attempts.
        
        Args:
            retries: Maximum retry attempts
        """
        self.max_retries = max(1, retries)
    
    def add_user_agent(self, user_agent: str):
        """
        Add a custom user agent to rotation pool.
        
        Args:
            user_agent: User agent string to add
        """
        with self.lock:
            if user_agent not in self.user_agents:
                self.user_agents.append(user_agent)
    
    def get_stats(self) -> Dict:
        """
        Get retry manager statistics.
        
        Returns:
            Dictionary with current configuration
        """
        with self.lock:
            return {
                'max_retries': self.max_retries,
                'base_delay': self.base_delay,
                'max_delay': self.max_delay,
                'min_request_interval': self.min_request_interval,
                'user_agents_count': len(self.user_agents),
                'current_user_agent': self.user_agents[self.current_ua_index]
            }


# Global retry manager instance
_retry_manager = None
_retry_lock = threading.Lock()


def get_retry_manager() -> RetryManager:
    """
    Get global retry manager instance (singleton).
    
    Returns:
        RetryManager instance
    """
    global _retry_manager
    if _retry_manager is None:
        with _retry_lock:
            if _retry_manager is None:
                _retry_manager = RetryManager()
    return _retry_manager


def get_retry_config() -> Dict:
    """
    Convenience function to get retry configuration.
    
    Returns:
        yt-dlp compatible retry configuration
    """
    manager = get_retry_manager()
    return manager.get_retry_config()


def get_user_agent() -> str:
    """
    Convenience function to get rotating user agent.
    
    Returns:
        User agent string
    """
    manager = get_retry_manager()
    return manager.get_user_agent()
