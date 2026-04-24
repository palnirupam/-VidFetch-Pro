"""
GUI Layer for YouTube Downloader

This module implements the graphical user interface using CustomTkinter.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
from config import QUALITY_OPTIONS, FORMAT_OPTIONS, get_default_download_location
from download_manager import DownloadManager


class YouTubeDownloaderGUI(ctk.CTk):
    """Main application window for YouTube Downloader."""
    
    def __init__(self):
        """Initialize GUI components and layout."""
        super().__init__()
        
        self.title("YouTube Downloader")
        self.geometry("600x500")
        
        # Configure grid layout
        self.grid_columnconfigure(0, weight=1)
        
        # Initialize download location
        self.download_location = str(get_default_download_location())
        
        # Initialize download manager
        self.download_manager = DownloadManager(self._handle_download_callback)
        
        # Setup cookies on startup
        self._setup_cookies()
        
        # Initialize components
        self._create_widgets()
        
        # Timer for auto-check quality
        self.quality_check_timer = None
        
    def _create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container with padding
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        
        # URL input section
        url_label = ctk.CTkLabel(main_frame, text="YouTube URL:", anchor="w")
        url_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
        
        # URL entry with check button
        url_frame = ctk.CTkFrame(main_frame)
        url_frame.grid(row=1, column=0, padx=10, pady=(0, 15), sticky="ew")
        url_frame.grid_columnconfigure(0, weight=1)
        
        self.url_entry = ctk.CTkEntry(url_frame, placeholder_text="Enter YouTube video URL")
        self.url_entry.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="ew")
        
        # Bind URL entry to auto-check qualities
        self.url_entry.bind("<KeyRelease>", self._on_url_typing)
        
        self.check_quality_button = ctk.CTkButton(
            url_frame,
            text="Check Quality",
            command=self._on_check_quality_click,
            width=120
        )
        self.check_quality_button.grid(row=0, column=1, padx=(5, 10), pady=10)
        
        # Quality and Format section (side by side)
        options_frame = ctk.CTkFrame(main_frame)
        options_frame.grid(row=2, column=0, padx=10, pady=(0, 15), sticky="ew")
        options_frame.grid_columnconfigure(0, weight=1)
        options_frame.grid_columnconfigure(1, weight=1)
        
        # Quality dropdown
        quality_label = ctk.CTkLabel(options_frame, text="Quality:", anchor="w")
        quality_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
        
        self.quality_dropdown = ctk.CTkComboBox(
            options_frame,
            values=QUALITY_OPTIONS,
            state="readonly"
        )
        self.quality_dropdown.set("720p")  # Default value
        self.quality_dropdown.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")
        
        # Format dropdown
        format_label = ctk.CTkLabel(options_frame, text="Format:", anchor="w")
        format_label.grid(row=0, column=1, padx=10, pady=(10, 5), sticky="w")
        
        self.format_dropdown = ctk.CTkComboBox(
            options_frame,
            values=FORMAT_OPTIONS,
            state="readonly",
            command=self._on_format_change  # Add event handler
        )
        self.format_dropdown.set("Video")  # Default value
        self.format_dropdown.grid(row=1, column=1, padx=10, pady=(0, 10), sticky="ew")
        
        # Download location section
        location_label = ctk.CTkLabel(main_frame, text="Download Location:", anchor="w")
        location_label.grid(row=3, column=0, padx=10, pady=(0, 5), sticky="w")
        
        location_frame = ctk.CTkFrame(main_frame)
        location_frame.grid(row=4, column=0, padx=10, pady=(0, 15), sticky="ew")
        location_frame.grid_columnconfigure(0, weight=1)
        
        self.location_label = ctk.CTkLabel(
            location_frame,
            text=self.download_location,
            anchor="w"
        )
        self.location_label.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        self.browse_button = ctk.CTkButton(
            location_frame,
            text="Browse",
            command=self.on_browse_click,
            width=100
        )
        self.browse_button.grid(row=0, column=1, padx=10, pady=10)
        
        # Download button (centered and prominent)
        self.download_button = ctk.CTkButton(
            main_frame,
            text="Download",
            command=self.on_download_click,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.download_button.grid(row=5, column=0, padx=10, pady=(0, 10), sticky="ew")
        
        # Cancel button (initially hidden)
        self.cancel_button = ctk.CTkButton(
            main_frame,
            text="Cancel Download",
            command=self.on_cancel_click,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="red",
            hover_color="darkred"
        )
        # Don't grid it yet - will show when download starts
        
        # Progress section
        progress_frame = ctk.CTkFrame(main_frame)
        progress_frame.grid(row=6, column=0, padx=10, pady=(10, 10), sticky="ew")
        progress_frame.grid_columnconfigure(0, weight=1)
        
        self.progress_bar = ctk.CTkProgressBar(progress_frame)
        self.progress_bar.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="ew")
        self.progress_bar.set(0)  # Initialize at 0%
        
        self.status_label = ctk.CTkLabel(
            progress_frame,
            text="Ready to download",
            anchor="w"
        )
        self.status_label.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
    
    def _setup_cookies(self):
        """Setup cookies for better YouTube access."""
        try:
            from cookie_manager import get_best_cookies
            cookie_file = get_best_cookies()
            if cookie_file:
                print("🍪 Browser cookies loaded for YouTube access")
            else:
                print("⚠️ No browser cookies found - some videos may be restricted")
        except Exception as e:
            print(f"Cookie setup warning: {e}")
    
    def _on_url_typing(self, event=None):
        """Handle URL typing with debounce - auto-check after user stops typing."""
        # Cancel previous timer if exists
        if self.quality_check_timer:
            self.after_cancel(self.quality_check_timer)
        
        url = self.url_entry.get().strip()
        
        # Only proceed if URL looks like YouTube
        if url and ("youtube.com" in url or "youtu.be" in url):
            # Wait 1.5 seconds after user stops typing, then auto-check
            self.quality_check_timer = self.after(1500, self._on_url_change)
    
    def _on_format_change(self, selected_format):
        """Handle format dropdown change - disable quality for audio."""
        if selected_format == "Audio":
            # Disable quality dropdown for audio downloads
            self.quality_dropdown.configure(state="disabled")
            self.quality_dropdown.set("N/A")  # Show that quality doesn't matter
        else:
            # Enable quality dropdown for video downloads
            self.quality_dropdown.configure(state="readonly")
            self.quality_dropdown.set("720p")  # Reset to default
    
    def _on_url_change(self, event=None):
        """Handle URL change to fetch available qualities."""
        url = self.url_entry.get().strip()
        
        # Validate URL first
        if not url or not ("youtube.com" in url or "youtu.be" in url):
            return
        
        # Show loading status
        self.status_label.configure(text="Checking video qualities...")
        self.check_quality_button.configure(state="disabled", text="Checking...")
        
        # Disable download button during quality check
        self.download_button.configure(state="disabled")
        
        # Fetch available qualities in background
        import threading
        def fetch_qualities():
            from downloader import YouTubeDownloader
            downloader = YouTubeDownloader()
            success, result = downloader.get_available_qualities(url)
            
            # Update GUI on main thread
            self.after(0, lambda: self._update_quality_options(success, result))
        
        thread = threading.Thread(target=fetch_qualities, daemon=True)
        thread.start()
    
    def _on_check_quality_click(self):
        """Handle Check Quality button click."""
        url = self.url_entry.get().strip()
        
        # Validate URL
        if not url:
            self.show_error("Please enter a YouTube URL first!")
            return
        
        if not ("youtube.com" in url or "youtu.be" in url):
            self.show_error("Please enter a valid YouTube URL!")
            return
        
        # Check qualities
        self._on_url_change()
    
    def _update_quality_options(self, success: bool, result):
        """Update quality dropdown based on available qualities."""
        self.check_quality_button.configure(state="normal", text="Check Quality")
        
        # Re-enable download button after quality check
        self.download_button.configure(state="normal")
        
        if success:
            available_qualities = result
            
            # Update dropdown with available qualities
            self.quality_dropdown.configure(values=available_qualities)
            
            # Set default to highest available
            if available_qualities:
                self.quality_dropdown.set(available_qualities[-1])
            
            self.status_label.configure(
                text=f"✅ Available: {', '.join(available_qualities)}"
            )
        else:
            # Error occurred
            self.status_label.configure(text="❌ Failed to check qualities")
            self.show_error(result)
    
    def destroy(self):
        """Clean up resources when closing application."""
        try:
            # Cleanup cookies
            from cookie_manager import get_cookie_manager
            cookie_manager = get_cookie_manager()
            cookie_manager.cleanup()
        except Exception:
            pass
        
        super().destroy()
    
    def on_download_click(self):
        """Handle download button click, delegate to DownloadManager."""
        # Get input values
        url = self.url_entry.get().strip()
        quality = self.quality_dropdown.get()
        format_type = self.format_dropdown.get()
        download_path = self.download_location
        
        # Validate URL
        is_valid, error_message = self.download_manager.validate_url(url)
        if not is_valid:
            self.show_error(error_message)
            return
        
        # Validate download location
        is_valid, error_message = self.download_manager.validate_download_location(download_path)
        if not is_valid:
            self.show_error(error_message)
            return
        
        # Hide download button, show cancel button
        self.download_button.grid_forget()
        self.cancel_button.grid(row=5, column=0, padx=10, pady=(0, 10), sticky="ew")
        
        # Reset progress
        self.progress_bar.set(0)
        self.status_label.configure(text="Starting download...")
        
        # Start download
        success = self.download_manager.start_download(url, quality, format_type, download_path)
        if not success:
            self.show_error("A download is already in progress. Please wait.")
            self._show_download_button()
    
    def on_cancel_click(self):
        """Handle cancel button click."""
        # Ask for confirmation
        from tkinter import messagebox
        response = messagebox.askyesno(
            "Cancel Download",
            "Are you sure you want to cancel the download?",
            icon='warning'
        )
        
        if response:
            # Request cancellation
            if self.download_manager.cancel_download():
                self.status_label.configure(text="Cancelling download...")
            else:
                self.show_error("No download in progress")
                self._show_download_button()
    
    def _show_download_button(self):
        """Show download button, hide cancel button."""
        self.cancel_button.grid_forget()
        self.download_button.grid(row=5, column=0, padx=10, pady=(0, 10), sticky="ew")
    
    def _show_cancel_button(self):
        """Show cancel button, hide download button."""
        self.download_button.grid_forget()
        self.cancel_button.grid(row=5, column=0, padx=10, pady=(0, 10), sticky="ew")
    
    def on_browse_click(self):
        """Open directory selection dialog."""
        selected_directory = filedialog.askdirectory(
            title="Select Download Location",
            initialdir=self.download_location
        )
        
        # Update location if user selected a directory (not cancelled)
        if selected_directory:
            self.download_location = selected_directory
            self.location_label.configure(text=self.download_location)
    
    def update_progress(self, percentage: float, status: str, speed: float = None):
        """
        Update progress bar and status label (thread-safe).
        
        Args:
            percentage: Download completion percentage (0-100)
            status: Current status message
            speed: Download speed in bytes per second (optional)
        """
        # Use after() to ensure thread-safe GUI updates on main thread
        def update():
            # Update progress bar (expects value between 0 and 1)
            self.progress_bar.set(percentage / 100.0)
            
            # Format status message with speed if available
            if speed and speed > 0:
                # Convert bytes/sec to MB/sec
                speed_mb = speed / (1024 * 1024)
                
                # Smart formatting: show KB/s if less than 1 MB/s
                if speed_mb < 1.0:
                    speed_kb = speed / 1024
                    status_text = f"{status} - {percentage:.1f}% at {speed_kb:.0f} KB/s"
                else:
                    status_text = f"{status} - {percentage:.1f}% at {speed_mb:.2f} MB/s"
            else:
                status_text = f"{status} - {percentage:.1f}%"
            
            # Update status label
            self.status_label.configure(text=status_text)
        
        self.after(0, update)
    
    def show_error(self, message: str):
        """
        Display error message dialog.
        
        Args:
            message: Error message to display
        """
        messagebox.showerror("Error", message)
    
    def show_success(self, file_path: str):
        """
        Display success message with file location.
        
        Args:
            file_path: Path to the downloaded file
        """
        message = f"Download completed successfully!\n\nFile saved to:\n{file_path}"
        messagebox.showinfo("Success", message)
    
    def set_download_enabled(self, enabled: bool):
        """
        Enable/disable download button.
        
        Args:
            enabled: True to enable, False to disable
        """
        if enabled:
            self.download_button.configure(state="normal")
        else:
            self.download_button.configure(state="disabled")
    
    def _handle_download_callback(self, event_type: str, *args):
        """
        Handle callbacks from DownloadManager (thread-safe).
        
        Args:
            event_type: Type of event ('progress', 'success', 'error', 'cancelled', 'duplicate')
            *args: Additional arguments depending on event type
        """
        if event_type == 'progress':
            # args: (percentage, status, speed)
            percentage = args[0]
            status = args[1]
            speed = args[2] if len(args) > 2 else None
            self.update_progress(percentage, status, speed)
        elif event_type == 'success':
            # args: (file_path,)
            file_path = args[0]
            # Use after() for thread-safe GUI updates
            self.after(0, lambda: self._on_download_success(file_path))
        elif event_type == 'error':
            # args: (error_message,)
            error_message = args[0]
            # Use after() for thread-safe GUI updates
            self.after(0, lambda: self._on_download_error(error_message))
        elif event_type == 'cancelled':
            # No args - download was cancelled
            self.after(0, self._on_download_cancelled)
        elif event_type == 'duplicate':
            # args: (existing_file, url, quality, format, download_path)
            existing_file, url, quality, format_type, download_path = args
            # Use after() for thread-safe GUI updates
            self.after(0, lambda: self._on_duplicate_file(existing_file, url, quality, format_type, download_path))
    
    def _on_download_success(self, file_path: str):
        """Handle successful download completion."""
        self.update_progress(100, "Download completed!")
        self.after(0, self._show_download_button)
        
        # Show notification
        self._show_notification("Download Complete", f"File saved successfully!")
        
        # Show success dialog
        self.show_success(file_path)
    
    def _show_notification(self, title: str, message: str):
        """
        Show a system notification (Windows toast notification).
        
        Args:
            title: Notification title
            message: Notification message
        """
        try:
            # Try to use Windows 10 toast notification
            import subprocess
            
            # PowerShell command to show Windows notification
            ps_script = f'''
            [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null
            $Template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
            
            $RawXml = [xml] $Template.GetXml()
            ($RawXml.toast.visual.binding.text|where {{$_.id -eq "1"}}).AppendChild($RawXml.CreateTextNode("{title}")) > $null
            ($RawXml.toast.visual.binding.text|where {{$_.id -eq "2"}}).AppendChild($RawXml.CreateTextNode("{message}")) > $null
            
            $SerializedXml = New-Object Windows.Data.Xml.Dom.XmlDocument
            $SerializedXml.LoadXml($RawXml.OuterXml)
            
            $Toast = [Windows.UI.Notifications.ToastNotification]::new($SerializedXml)
            $Toast.Tag = "YouTubeDownloader"
            $Toast.Group = "YouTubeDownloader"
            
            $Notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("YouTube Downloader")
            $Notifier.Show($Toast);
            '''
            
            # Run PowerShell command silently
            subprocess.run(
                ["powershell", "-WindowStyle", "Hidden", "-Command", ps_script],
                capture_output=True,
                creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
            )
        except Exception:
            # Fallback: just flash the window to get attention
            try:
                self.bell()  # System beep
            except Exception:
                pass
    
    def _on_download_error(self, error_message: str):
        """Handle download error."""
        self.status_label.configure(text="Download failed")
        self.after(0, self._show_download_button)
        
        # Add retry suggestion for bot detection
        if "bot detection" in error_message.lower():
            error_message += "\n\nTip: Try a different video or wait a few minutes before retrying."
        
        self.show_error(error_message)
    
    def _on_download_cancelled(self):
        """Handle download cancellation."""
        self.status_label.configure(text="Download cancelled")
        self.after(0, self._show_download_button)
    
    def _on_duplicate_file(self, existing_file: str, url: str, quality: str, format_type: str, download_path: str):
        """Handle duplicate file detection - ask user what to do."""
        from tkinter import messagebox
        
        filename = Path(existing_file).name
        
        # Create custom dialog with 3 options
        response = messagebox.askyesnocancel(
            "File Already Exists",
            f"The file '{filename}' already exists.\n\n"
            f"What would you like to do?\n\n"
            f"• Yes - Replace the existing file\n"
            f"• No - Keep both files (add number to new file)\n"
            f"• Cancel - Cancel download",
            icon='question'
        )
        
        if response is True:
            # User chose "Yes" - Replace
            action = 'replace'
        elif response is False:
            # User chose "No" - Keep both
            action = 'keep_both'
        else:
            # User chose "Cancel"
            action = 'cancel'
            self.status_label.configure(text="Download cancelled")
            self._show_download_button()
            return
        
        # Continue download with user's choice
        self.status_label.configure(text="Resuming download...")
        
        import threading
        def continue_download():
            self.download_manager.continue_download_with_action(
                url, quality, format_type, download_path, action, existing_file
            )
        
        thread = threading.Thread(target=continue_download, daemon=True)
        thread.start()
