"""
YouTube Downloader Application Entry Point (OLD CustomTkinter version)

This module initializes and launches the YouTube Downloader GUI application.
"""

import customtkinter as ctk
from gui import YouTubeDownloaderGUI


def main():
    """Initialize and run the YouTube Downloader application."""
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("blue")
    
    app = YouTubeDownloaderGUI()
    app.mainloop()


if __name__ == "__main__":
    main()
