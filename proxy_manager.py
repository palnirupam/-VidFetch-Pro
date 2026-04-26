"""
Proxy Manager for YouTube Downloader

This module handles proxy configuration, rotation, and health checking
to bypass bot detection and rate limiting.
"""

import json
import time
import threading
from pathlib import Path
from typing import Optional, List
import random


class ProxyManager:
    """Manages proxy rotation and health checking."""
    
    def __init__(self):
        """Initialize proxy manager with configuration."""
        self.config_file = Path.home() / ".youtube_downloader" / "proxy_config.json"
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        
        self.proxies: List[dict] = []
        self.current_index = 0
        self.lock = threading.Lock()
        self.last_rotation_time = 0
        self.rotation_cooldown = 60  # Minimum seconds between rotations
        
        self._load_config()
    
    def _load_config(self):
        """Load proxy configuration from file."""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    data = json.load(f)
                    self.proxies = data.get('proxies', [])
                    self.rotation_cooldown = data.get('rotation_cooldown', 60)
                    
                    # Initialize health status for proxies
                    for proxy in self.proxies:
                        if 'healthy' not in proxy:
                            proxy['healthy'] = True
                        if 'last_check' not in proxy:
                            proxy['last_check'] = 0
                        if 'failures' not in proxy:
                            proxy['failures'] = 0
        except Exception as e:
            print(f"Failed to load proxy config: {e}")
    
    def _save_config(self):
        """Save proxy configuration to file."""
        try:
            data = {
                'proxies': self.proxies,
                'rotation_cooldown': self.rotation_cooldown
            }
            
            with open(self.config_file, 'w') as f:
                json.dump(data, f, indent=2)
                
        except Exception as e:
            print(f"Failed to save proxy config: {e}")
    
    def _is_valid_proxy_url(self, proxy_url: Optional[str]) -> bool:
        """
        Validate proxy URL format.
        
        Args:
            proxy_url: Proxy URL to validate
            
        Returns:
            True if URL is valid, False otherwise
        """
        if proxy_url is None:
            return False
        
        # Check for invalid values
        if proxy_url in ["0", "", " ", "http://0", "https://0", "socks5://0"]:
            return False
        
        # Check for valid protocol
        valid_protocols = ["http://", "https://", "socks5://"]
        if not any(proxy_url.startswith(protocol) for protocol in valid_protocols):
            return False
        
        # Extract URL after protocol
        try:
            protocol_end = proxy_url.index("://") + 3
            url_part = proxy_url[protocol_end:]
            
            # Check for host and port components
            if not url_part or url_part.strip() == "":
                return False
            
            # Check for invalid host values
            if url_part in ["0", "0:", ":0"]:
                return False
            
            # Basic check for host:port format
            if ":" in url_part:
                host, port = url_part.rsplit(":", 1)
                if not host or not port:
                    return False
                # Check for invalid host
                if host in ["0", ""]:
                    return False
                # Validate port is numeric
                try:
                    port_num = int(port)
                    if port_num < 1 or port_num > 65535:
                        return False
                except ValueError:
                    return False
            else:
                # No port specified, just check host exists and is valid
                if not url_part or url_part.strip() == "" or url_part == "0":
                    return False
            
            return True
            
        except (ValueError, IndexError):
            return False
    
    def add_proxy(self, proxy_url: str, protocol: str = 'http'):
        """
        Add a proxy to the rotation pool.
        
        Args:
            proxy_url: Proxy URL (e.g., "proxy.example.com:8080")
            protocol: Proxy protocol ('http', 'https', 'socks5')
        """
        with self.lock:
            proxy_entry = {
                'url': proxy_url,
                'protocol': protocol,
                'healthy': True,
                'last_check': 0,
                'failures': 0
            }
            
            # Check if proxy already exists
            if not any(p['url'] == proxy_url for p in self.proxies):
                self.proxies.append(proxy_entry)
                self._save_config()
                print(f"✅ Added proxy: {proxy_url}")
    
    def remove_proxy(self, proxy_url: str):
        """
        Remove a proxy from the rotation pool.
        
        Args:
            proxy_url: Proxy URL to remove
        """
        with self.lock:
            self.proxies = [p for p in self.proxies if p['url'] != proxy_url]
            self._save_config()
            print(f"🗑️ Removed proxy: {proxy_url}")
    
    def get_proxy(self) -> Optional[str]:
        """
        Get current proxy URL for use.
        
        Returns:
            Proxy URL in format "protocol://url" or None if no proxies configured
        """
        with self.lock:
            # Explicit check for empty proxy list
            if len(self.proxies) == 0:
                return None
            
            # Find next healthy proxy
            attempts = 0
            while attempts < len(self.proxies):
                proxy = self.proxies[self.current_index]
                
                if proxy['healthy']:
                    protocol = proxy['protocol']
                    url = proxy['url']
                    proxy_url = f"{protocol}://{url}"
                    
                    # Validate proxy URL before returning
                    if self._is_valid_proxy_url(proxy_url):
                        return proxy_url
                    else:
                        # Invalid proxy URL, mark as unhealthy and continue
                        proxy['healthy'] = False
                        self.current_index = (self.current_index + 1) % len(self.proxies)
                        attempts += 1
                        continue
                
                # Move to next proxy if current is unhealthy
                self.current_index = (self.current_index + 1) % len(self.proxies)
                attempts += 1
            
            # No healthy proxies found, return None instead of unhealthy proxy
            return None
    
    def rotate_proxy(self):
        """Rotate to the next proxy in the pool."""
        with self.lock:
            if len(self.proxies) <= 1:
                return
            
            # Check cooldown to prevent excessive rotation
            current_time = time.time()
            if current_time - self.last_rotation_time < self.rotation_cooldown:
                return
            
            self.current_index = (self.current_index + 1) % len(self.proxies)
            self.last_rotation_time = current_time
            
            current_proxy = self.proxies[self.current_index]
            print(f"🔄 Rotated to proxy: {current_proxy['url']}")
    
    def on_bot_detection(self):
        """
        Handle bot detection event by rotating proxy.
        Called when YouTube detects bot-like behavior.
        """
        print("🤖 Bot detection triggered - rotating proxy")
        self.rotate_proxy()
    
    def mark_proxy_failed(self, proxy_url: str):
        """
        Mark a proxy as failed and potentially unhealthy.
        
        Args:
            proxy_url: Proxy URL that failed
        """
        with self.lock:
            for proxy in self.proxies:
                if proxy['url'] in proxy_url:
                    proxy['failures'] += 1
                    
                    # Mark unhealthy after 3 failures
                    if proxy['failures'] >= 3:
                        proxy['healthy'] = False
                        print(f"❌ Proxy marked unhealthy: {proxy['url']}")
                    
                    self._save_config()
                    break
    
    def mark_proxy_success(self, proxy_url: str):
        """
        Mark a proxy as successful, resetting failure count.
        
        Args:
            proxy_url: Proxy URL that succeeded
        """
        with self.lock:
            for proxy in self.proxies:
                if proxy['url'] in proxy_url:
                    proxy['failures'] = 0
                    proxy['healthy'] = True
                    proxy['last_check'] = time.time()
                    self._save_config()
                    break
    
    def check_proxy_health(self, proxy_url: str) -> bool:
        """
        Check if a proxy is healthy by making a test request.
        
        Args:
            proxy_url: Proxy URL to check
            
        Returns:
            True if proxy is healthy, False otherwise
        """
        try:
            import requests
            
            # Extract protocol and URL
            if '://' in proxy_url:
                protocol, url = proxy_url.split('://', 1)
            else:
                protocol = 'http'
                url = proxy_url
            
            proxies = {
                'http': f'{protocol}://{url}',
                'https': f'{protocol}://{url}'
            }
            
            # Test with a simple request
            response = requests.get(
                'https://www.youtube.com',
                proxies=proxies,
                timeout=10
            )
            
            is_healthy = response.status_code == 200
            
            if is_healthy:
                self.mark_proxy_success(url)
            else:
                self.mark_proxy_failed(url)
            
            return is_healthy
            
        except Exception as e:
            print(f"Proxy health check failed for {proxy_url}: {e}")
            self.mark_proxy_failed(proxy_url)
            return False
    
    def check_all_proxies(self):
        """Check health of all configured proxies."""
        print("🔍 Checking health of all proxies...")
        
        for proxy in self.proxies:
            proxy_url = f"{proxy['protocol']}://{proxy['url']}"
            is_healthy = self.check_proxy_health(proxy_url)
            
            status = "✅ Healthy" if is_healthy else "❌ Unhealthy"
            print(f"  {proxy['url']}: {status}")
    
    def get_proxy_stats(self) -> dict:
        """
        Get statistics about configured proxies.
        
        Returns:
            Dictionary with proxy statistics
        """
        with self.lock:
            total = len(self.proxies)
            healthy = sum(1 for p in self.proxies if p['healthy'])
            unhealthy = total - healthy
            
            return {
                'total': total,
                'healthy': healthy,
                'unhealthy': unhealthy,
                'current_index': self.current_index,
                'proxies': self.proxies
            }


# Global proxy manager instance
_proxy_manager = None
_proxy_lock = threading.Lock()


def get_proxy_manager() -> ProxyManager:
    """
    Get global proxy manager instance (singleton).
    
    Returns:
        ProxyManager instance
    """
    global _proxy_manager
    if _proxy_manager is None:
        with _proxy_lock:
            if _proxy_manager is None:
                _proxy_manager = ProxyManager()
    return _proxy_manager


def get_proxy() -> Optional[str]:
    """
    Convenience function to get current proxy.
    
    Returns:
        Proxy URL or None
    """
    manager = get_proxy_manager()
    return manager.get_proxy()
