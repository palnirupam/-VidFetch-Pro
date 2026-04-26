"""
Manual Cookie Setup Helper for VidFetch Pro

This script helps you set up manual cookies to bypass YouTube bot detection.
"""

import os
from pathlib import Path


def check_manual_cookies():
    """Check if manual cookies are set up correctly."""
    cookie_path = Path(r'C:\YT\cookies.txt')
    
    print("=" * 60)
    print("🍪 Manual Cookie Setup Checker")
    print("=" * 60)
    print()
    
    if cookie_path.exists():
        # Check file size
        file_size = cookie_path.stat().st_size
        
        if file_size > 0:
            print("✅ Manual cookies found!")
            print(f"📁 Location: {cookie_path}")
            print(f"📊 Size: {file_size} bytes")
            print()
            
            # Read first few lines to verify format
            try:
                with open(cookie_path, 'r', encoding='utf-8') as f:
                    first_line = f.readline().strip()
                    if first_line.startswith('#'):
                        print("✅ Cookie file format looks correct")
                        print()
                        print("🎉 You're all set! VidFetch Pro will use these cookies.")
                    else:
                        print("⚠️  Cookie file format might be incorrect")
                        print("   Expected: Netscape HTTP Cookie File format")
            except Exception as e:
                print(f"⚠️  Could not read cookie file: {e}")
        else:
            print("❌ Cookie file is empty!")
            print(f"📁 Location: {cookie_path}")
            print()
            print("Please follow the setup instructions below.")
    else:
        print("❌ Manual cookies not found!")
        print(f"📁 Expected location: {cookie_path}")
        print()
        print("Please follow the setup instructions below.")
    
    print()
    print("=" * 60)
    print("📖 How to Set Up Manual Cookies")
    print("=" * 60)
    print()
    print("Step 1: Install Browser Extension")
    print("   1. Open Chrome Web Store")
    print("   2. Search for: 'Get cookies.txt LOCALLY'")
    print("   3. Click 'Add to Chrome' to install")
    print()
    print("Step 2: Export Cookies")
    print("   1. Go to YouTube.com and LOGIN to your account")
    print("   2. Click the extension icon in Chrome toolbar")
    print("   3. Click 'Export' button")
    print("   4. Save as 'cookies.txt' in C:\\YT\\ folder")
    print()
    print("Step 3: Create Folder (if needed)")
    print("   Run this command in Command Prompt:")
    print("   mkdir C:\\YT")
    print()
    print("Step 4: Verify Setup")
    print("   Run this script again: python setup_manual_cookies.py")
    print()
    print("=" * 60)
    print()
    
    # Offer to create directory
    if not cookie_path.parent.exists():
        print("💡 Tip: The C:\\YT folder doesn't exist yet.")
        response = input("   Would you like to create it now? (y/n): ").strip().lower()
        if response == 'y':
            try:
                cookie_path.parent.mkdir(parents=True, exist_ok=True)
                print("✅ Created C:\\YT folder successfully!")
                print("   Now export your cookies to this folder.")
            except Exception as e:
                print(f"❌ Failed to create folder: {e}")
                print("   Please create it manually.")
        print()


if __name__ == "__main__":
    check_manual_cookies()
    input("Press Enter to exit...")
