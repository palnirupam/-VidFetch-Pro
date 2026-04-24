"""
Cookie Manager for YouTube Downloader

This module handles browser cookie extraction for bypassing YouTube bot detection.
Uses multiple fallback methods for maximum compatibility.
"""

import os
import json
import tempfile
import subprocess
from pathlib import Path
from typing import Optional, Dict, Any
import sqlite3
import shutil


class CookieManager:
    """Manages browser cookies for YouTube access with multiple fallback methods."""
    
    def __init__(self):
        """Initialize cookie manager."""
        self.cookie_file = None
        self.temp_dir = Path(tempfile.gettempdir()) / "youtube_downloader"
        self.temp_dir.mkdir(exist_ok=True)
    
    def get_cookies(self) -> Optional[str]:
        """
        Get cookies using the best available method.
        
        Returns:
            str: Path to cookie file if successful, None otherwise
        """
        # Method 1: Try yt-dlp's built-in cookie extraction
        cookie_file = self._try_ytdlp_cookies()
        if cookie_file:
            return cookie_file
        
        # Method 2: Try manual browser cookie extraction (no admin needed)
        cookie_file = self._try_manual_extraction()
        if cookie_file:
            return cookie_file
        
        # Method 3: Create a basic cookie file with common headers
        cookie_file = self._create_fallback_cookies()
        if cookie_file:
            return cookie_file
        
        print("⚠️ No cookies available - using fallback method")
        return None
    
    def _try_ytdlp_cookies(self) -> Optional[str]:
        """Try using yt-dlp's built-in cookie extraction."""
        try:
            # Try Chrome first (most common)
            browsers = ['chrome', 'firefox', 'edge']
            
            for browser in browsers:
                try:
                    cookie_file = self.temp_dir / f"cookies_{browser}.txt"
                    
                    # Use yt-dlp to extract cookies
                    cmd = [
                        'yt-dlp',
                        '--cookies-from-browser', browser,
                        '--print-to-file', 'cookies', str(cookie_file),
                        '--no-download',
                        'https://www.youtube.com'
                    ]
                    
                    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                    
                    if result.returncode == 0 and cookie_file.exists():
                        print(f"✅ Cookies extracted using yt-dlp from {browser}")
                        self.cookie_file = str(cookie_file)
                        return self.cookie_file
                        
                except Exception as e:
                    print(f"yt-dlp cookie extraction from {browser} failed: {e}")
                    continue
            
            return None
            
        except Exception as e:
            print(f"yt-dlp cookie extraction failed: {e}")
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
        try:
            # Copy database to temp location (to avoid locking issues)
            temp_db = self.temp_dir / "temp_cookies.db"
            shutil.copy2(db_path, temp_db)
            
            # Connect to database
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            
            # Query YouTube cookies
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
            print(f"Chrome database extraction failed: {e}")
            return None
        finally:
            # Cleanup temp database
            if temp_db.exists():
                temp_db.unlink()
    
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
        """Clean up temporary files."""
        try:
            if self.temp_dir.exists():
                shutil.rmtree(self.temp_dir)
                print("🧹 Cookie files cleaned up")
        except Exception as e:
            print(f"Cleanup failed: {e}")


def get_best_cookies() -> Optional[str]:
    """
    Get the best available cookies for YouTube access.
    
    Returns:
        str: Path to cookie file if successful, None otherwise
    """
    cookie_manager = CookieManager()
    return cookie_manager.get_cookies()


# Global cookie manager instance
_cookie_manager = None

def get_cookie_manager() -> CookieManager:
    """Get global cookie manager instance."""
    global _cookie_manager
    if _cookie_manager is None:
        _cookie_manager = CookieManager()
    return _cookie_manager