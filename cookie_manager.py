"""
Cookie Manager for YouTube Downloader

This module handles browser cookie extraction for bypassing YouTube bot detection.
Uses multiple fallback methods for maximum compatibility.
Implements advanced caching with thread-safety to prevent repeated extractions.
"""

import os
import json
import tempfile
import subprocess
import threading
import time
from pathlib import Path
from typing import Optional, Dict, Any
import sqlite3
import shutil


class CookieManager:
    """
    Manages browser cookies for YouTube access with multiple fallback methods.
    
    Implements advanced caching with thread-safety to prevent repeated cookie
    extraction during application startup. Cookies are extracted once and cached
    for the lifetime of the application.
    
    Thread Safety:
        All cache operations are protected by a threading.Lock to ensure
        thread-safe access in multi-threaded environments.
    
    Cache Behavior:
        - First call: Performs actual cookie extraction
        - Subsequent calls: Returns cached result immediately
        - Failed extractions: Cached as None to prevent retry loops
    
    Attributes:
        cookie_file (Optional[str]): Legacy attribute for backward compatibility
        temp_dir (Path): Directory for temporary cookie files
        _cached_cookie_file (Optional[str]): Cached cookie file path
        _extraction_attempted (bool): Flag to prevent retry loops on failure
        _cache_lock (threading.Lock): Lock for thread-safe cache access
        _cache_timestamp (float): Timestamp when cache was created
        _cache_hits (int): Number of cache hits for statistics
        _cache_misses (int): Number of cache misses for statistics
    """
    
    def __init__(self):
        """
        Initialize cookie manager with caching support.
        
        Sets up temporary directory and initializes cache attributes with
        thread-safe locking mechanism.
        """
        # Legacy attributes for backward compatibility
        self.cookie_file = None
        self.temp_dir = Path(tempfile.gettempdir()) / "youtube_downloader"
        self.temp_dir.mkdir(exist_ok=True)
        
        # Advanced cache attributes
        self._cached_cookie_file: Optional[str] = None
        self._extraction_attempted: bool = False
        self._cache_lock: threading.Lock = threading.Lock()
        self._cache_timestamp: float = 0.0
        
        # Cache statistics for debugging and monitoring
        self._cache_hits: int = 0
        self._cache_misses: int = 0
        self._extraction_time: float = 0.0
    
    def get_cookies(self) -> Optional[str]:
        """
        Get cookies using the best available method with advanced caching.
        
        This method implements a thread-safe caching mechanism to prevent repeated
        cookie extraction. The first call performs actual extraction, subsequent
        calls return the cached result immediately.
        
        Cache Behavior:
            - Cache hit: Returns cached cookie file path in <1ms
            - Cache miss: Performs extraction and caches result
            - Failed extraction: Caches None to prevent retry loops
        
        Thread Safety:
            All cache operations are protected by self._cache_lock to ensure
            thread-safe access in multi-threaded environments.
        
        Error Handling:
            All cache operations are wrapped in try-except blocks. If cache
            access fails, falls back to direct extraction without caching.
        
        Returns:
            Optional[str]: Path to cookie file if successful, None otherwise.
                          Returns cached result on subsequent calls.
        
        Examples:
            >>> manager = CookieManager()
            >>> # First call - performs extraction
            >>> cookies = manager.get_cookies()  # Takes ~30 seconds
            >>> # Second call - returns cached result
            >>> cookies = manager.get_cookies()  # Returns in <1ms
        """
        try:
            # Thread-safe cache check with lock acquisition
            with self._cache_lock:
                # Check cache first - return immediately if cached
                if self._cached_cookie_file is not None:
                    self._cache_hits += 1
                    print("🎯 Cookie cache hit - using cached file")
                    return self._cached_cookie_file
                
                # Check if extraction already failed - don't retry
                if self._extraction_attempted:
                    self._cache_hits += 1
                    print("🎯 Cookie cache hit - extraction previously failed")
                    return None
                
                # Cache miss - need to perform extraction
                self._cache_misses += 1
                print("🔍 Cookie cache miss - extracting cookies")
                
                # Mark extraction as attempted to prevent retry loops
                self._extraction_attempted = True
        
        except Exception as e:
            # Cache access failed - fall back to direct extraction without caching
            print(f"⚠️ Cache access failed: {e} - falling back to direct extraction")
            return self._extract_cookies_without_cache()
        
        # Perform actual cookie extraction (outside lock for better concurrency)
        extraction_start = time.time()
        cookie_file = self._extract_cookies()
        extraction_time = time.time() - extraction_start
        
        # Store result in cache with thread-safe lock
        try:
            with self._cache_lock:
                self._cached_cookie_file = cookie_file
                self._cache_timestamp = time.time()
                self._extraction_time = extraction_time
                print(f"⏱️ Cookie extraction took {extraction_time:.2f} seconds")
        except Exception as e:
            # Cache update failed - log error but return result anyway
            print(f"⚠️ Cache update failed: {e} - returning result without caching")
        
        return cookie_file
    
    def _extract_cookies(self) -> Optional[str]:
        """
        Perform actual cookie extraction using multiple fallback methods.
        
        This is the core extraction logic that tries multiple methods in order:
        1. yt-dlp's built-in cookie extraction (Firefox, Chrome, Edge)
        2. Manual browser cookie extraction (Chrome database)
        3. Fallback cookie file creation
        
        Returns:
            Optional[str]: Path to cookie file if successful, None otherwise
        """
        # Method 1: Try yt-dlp's built-in cookie extraction
        try:
            cookie_file = self._try_ytdlp_cookies()
            if cookie_file:
                return cookie_file
        except Exception as e:
            print(f"⚠️ yt-dlp cookie extraction failed: {e}")
        
        # Method 2: Try manual browser cookie extraction (no admin needed)
        try:
            cookie_file = self._try_manual_extraction()
            if cookie_file:
                return cookie_file
        except Exception as e:
            print(f"⚠️ Manual cookie extraction failed: {e}")
        
        # Method 3: Create a basic cookie file with common headers
        try:
            cookie_file = self._create_fallback_cookies()
            if cookie_file:
                return cookie_file
        except Exception as e:
            print(f"⚠️ Fallback cookie creation failed: {e}")
        
        print("⚠️ No cookies available - using fallback method")
        return None
    
    def _extract_cookies_without_cache(self) -> Optional[str]:
        """
        Fallback extraction method when cache access fails.
        
        This method performs direct cookie extraction without using the cache.
        Used as a safety fallback when cache operations fail.
        
        Returns:
            Optional[str]: Path to cookie file if successful, None otherwise
        """
        try:
            return self._extract_cookies()
        except Exception as e:
            print(f"⚠️ Direct extraction failed: {e}")
            return None
    
    def _try_ytdlp_cookies(self) -> Optional[str]:
        """Try using yt-dlp's built-in cookie extraction."""
        try:
            # Try Firefox first (better success rate with YouTube)
            browsers = ['firefox', 'chrome', 'edge']
            
            for browser in browsers:
                try:
                    cookie_file = self.temp_dir / f"cookies_{browser}.txt"
                    
                    # Use yt-dlp to extract cookies
                    cmd = [
                        'python', '-m', 'yt_dlp',
                        '--cookies-from-browser', browser,
                        '--print-to-file', 'cookies', str(cookie_file),
                        '--no-download',
                        'https://www.youtube.com'
                    ]
                    
                    try:
                        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                    except subprocess.TimeoutExpired:
                        print(f"⚠️ yt-dlp cookie extraction from {browser} timed out after 30 seconds")
                        continue
                    except FileNotFoundError:
                        print(f"⚠️ yt-dlp not found. Install yt-dlp to enable cookie extraction.")
                        return None  # No point trying other browsers if yt-dlp is missing
                    except Exception as e:
                        print(f"⚠️ yt-dlp command failed for {browser}: {e}")
                        continue
                    
                    if result.returncode == 0 and cookie_file.exists():
                        print(f"✅ Cookies extracted using yt-dlp from {browser}")
                        self.cookie_file = str(cookie_file)
                        return self.cookie_file
                    else:
                        print(f"⚠️ yt-dlp cookie extraction from {browser} failed (exit code {result.returncode})")
                        
                except Exception as e:
                    print(f"⚠️ yt-dlp cookie extraction from {browser} failed: {e}")
                    continue
            
            return None
            
        except Exception as e:
            print(f"⚠️ yt-dlp cookie extraction failed: {e}")
            return None
    
    def _try_manual_extraction(self) -> Optional[str]:
        """Try manual cookie extraction without admin rights."""
        try:
            # Try to find Chrome cookies (most common)
            chrome_paths = [
                Path.home() / "AppData/Local/Google/Chrome/User Data/Default/Cookies",
                Path.home() / "AppData/Local/Google/Chrome/User Data/Default/Network/Cookies",
                Path.home() / ".config/google-chrome/Default/Cookies",  # Linux
                Path.home() / "Library/Application Support/Google/Chrome/Default/Cookies"  # macOS
            ]
            
            for chrome_path in chrome_paths:
                if chrome_path.exists():
                    return self._extract_from_chrome_db(chrome_path)
            
            print("Chrome cookies not found or not accessible")
            return None
            
        except Exception as e:
            print(f"Manual cookie extraction failed: {e}")
            return None
    
    def _extract_from_chrome_db(self, db_path: Path) -> Optional[str]:
        """Extract cookies from Chrome database."""
        temp_db = self.temp_dir / "temp_cookies.db"
        
        try:
            # Copy database to temp location (to avoid locking issues)
            try:
                shutil.copy2(db_path, temp_db)
            except FileNotFoundError:
                print(f"⚠️ Chrome cookie database file not found at {db_path}")
                return None
            except PermissionError:
                print(f"⚠️ Chrome cookie database file locked (permission denied). Close Chrome and try again.")
                return None
            except OSError as e:
                if "being used by another process" in str(e).lower():
                    print(f"⚠️ Chrome cookie database file locked (in use by Chrome). Close Chrome and try again.")
                else:
                    print(f"⚠️ Chrome cookie database file access error: {e}")
                return None
            
            # Connect to database
            try:
                conn = sqlite3.connect(temp_db)
                cursor = conn.cursor()
            except sqlite3.Error as e:
                print(f"⚠️ Failed to open Chrome cookie database: {e}")
                return None
            
            # Query YouTube cookies
            # Try new Chrome schema first (host_key), fallback to old schema (domain)
            try:
                cursor.execute("""
                    SELECT name, value, host_key, path, expires_utc, is_secure
                    FROM cookies 
                    WHERE host_key LIKE '%youtube.com%' OR host_key LIKE '%google.com%'
                """)
            except sqlite3.OperationalError:
                # Fallback to old schema
                cursor.execute("""
                    SELECT name, value, domain, path, expires_utc, is_secure
                    FROM cookies 
                    WHERE domain LIKE '%youtube.com%' OR domain LIKE '%google.com%'
                """)
            
            cookies = cursor.fetchall()
            conn.close()
            
            if not cookies:
                return None
            
            # Create cookie file
            cookie_file = self.temp_dir / "manual_cookies.txt"
            with open(cookie_file, 'w') as f:
                f.write("# Netscape HTTP Cookie File\n")
                f.write("# This is a generated file! Do not edit.\n\n")
                
                for name, value, domain, path, expires, secure in cookies:
                    domain_flag = "TRUE" if domain.startswith('.') else "FALSE"
                    secure_flag = "TRUE" if secure else "FALSE"
                    expires_str = str(expires) if expires else "0"
                    path = path or "/"
                    
                    f.write(f"{domain}\t{domain_flag}\t{path}\t{secure_flag}\t{expires_str}\t{name}\t{value}\n")
            
            print("✅ Cookies extracted manually from Chrome")
            self.cookie_file = str(cookie_file)
            return self.cookie_file
            
        except Exception as e:
            print(f"⚠️ Chrome database extraction failed: {e}")
            return None
        finally:
            # Cleanup temp database
            try:
                if temp_db.exists():
                    temp_db.unlink()
            except Exception:
                pass  # Ignore cleanup errors
    
    def _create_fallback_cookies(self) -> Optional[str]:
        """Create a basic cookie file with common YouTube cookies."""
        try:
            cookie_file = self.temp_dir / "fallback_cookies.txt"
            
            # Create basic cookie file with common YouTube cookies
            with open(cookie_file, 'w') as f:
                f.write("# Netscape HTTP Cookie File\n")
                f.write("# Fallback cookies for YouTube access\n\n")
                
                # Add some basic cookies that might help
                basic_cookies = [
                    (".youtube.com", "CONSENT", "YES+cb.20210328-17-p0.en+FX+667"),
                    (".youtube.com", "VISITOR_INFO1_LIVE", ""),
                    (".google.com", "NID", ""),
                ]
                
                for domain, name, value in basic_cookies:
                    f.write(f"{domain}\tTRUE\t/\tFALSE\t0\t{name}\t{value}\n")
            
            print("✅ Fallback cookies created")
            self.cookie_file = str(cookie_file)
            return self.cookie_file
            
        except Exception as e:
            print(f"Fallback cookie creation failed: {e}")
            return None
    
    def cleanup(self):
        """
        Clean up temporary files and log cache statistics.
        
        Removes all temporary cookie files and logs cache performance statistics
        for debugging and monitoring purposes.
        
        Cache Statistics:
            - Cache hits: Number of times cached result was returned
            - Cache misses: Number of times extraction was performed
            - Time saved: Estimated time saved by caching (hits × avg extraction time)
        """
        try:
            # Log cache statistics before cleanup
            if self._cache_hits > 0 or self._cache_misses > 0:
                time_saved = self._cache_hits * self._extraction_time
                print(f"📊 Cache stats: {self._cache_hits} hits, {self._cache_misses} misses, {time_saved:.2f} seconds saved")
            
            # Clean up temporary directory
            if self.temp_dir.exists():
                shutil.rmtree(self.temp_dir)
                print("🧹 Cookie files cleaned up")
        except Exception as e:
            print(f"Cleanup failed: {e}")


def get_best_cookies() -> Optional[str]:
    """
    Get the best available cookies for YouTube access.
    
    Uses the global singleton CookieManager instance to ensure caching
    works correctly across multiple calls.
    
    Returns:
        str: Path to cookie file if successful, None otherwise
    """
    cookie_manager = get_cookie_manager()
    return cookie_manager.get_cookies()


# Global cookie manager instance with thread-safe singleton pattern
_cookie_manager: Optional[CookieManager] = None
_cookie_manager_lock: threading.Lock = threading.Lock()


def get_cookie_manager() -> CookieManager:
    """
    Get global cookie manager instance with thread-safe singleton pattern.
    
    Uses double-checked locking pattern to ensure thread-safe singleton
    creation while minimizing lock contention for better performance.
    
    Thread Safety:
        The double-checked locking pattern ensures that only one instance
        is created even in multi-threaded environments, while avoiding
        unnecessary lock acquisition on subsequent calls.
    
    Returns:
        CookieManager: Global singleton cookie manager instance
    
    Examples:
        >>> manager1 = get_cookie_manager()
        >>> manager2 = get_cookie_manager()
        >>> assert manager1 is manager2  # Same instance
    """
    global _cookie_manager
    
    # First check (without lock) - fast path for already initialized instance
    if _cookie_manager is not None:
        return _cookie_manager
    
    # Acquire lock for initialization
    with _cookie_manager_lock:
        # Second check (with lock) - ensure only one thread creates instance
        if _cookie_manager is None:
            _cookie_manager = CookieManager()
        
        return _cookie_manager