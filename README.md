<div align="center">

# 🎬 VidFetch Pro

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=22&duration=3000&pause=1000&color=2E9EF7&center=true&vCenter=true&width=600&lines=Professional+YouTube+Downloader;Smart+Request+Optimization;High-Quality+Video+%26+Audio;Cross-Platform+Desktop+App" alt="Typing SVG" />

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro)

[![GitHub stars](https://img.shields.io/github/stars/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/network/members)
[![GitHub issues](https://img.shields.io/github/issues/palnirupam/-VidFetch-Pro)](https://github.com/palnirupam/-VidFetch-Pro/issues)

**🚀 A robust, feature-rich YouTube downloader with intelligent quality detection, browser cookie integration, and intelligent request handling with network optimization.**

[📥 Download](https://github.com/palnirupam/-VidFetch-Pro/releases) • [📖 Documentation](https://github.com/palnirupam/-VidFetch-Pro#-usage-guide) • [🐛 Report Bug](https://github.com/palnirupam/-VidFetch-Pro/issues) • [💡 Request Feature](https://github.com/palnirupam/-VidFetch-Pro/discussions)

</div>

---

## 🌟 **Why VidFetch Pro?**

VidFetch Pro is a **professional-grade desktop application** for downloading YouTube videos and audio content. Built with modern Python technologies and rigorous testing practices, it offers a seamless user experience with advanced features that set it apart from basic downloaders.

<div align="center">

### 🎯 **Smart • Fast • Reliable**

</div>

## ✨ **Key Features**

<table>
<tr>
<td width="50%">

### 🎥 **Core Functionality**
- 🎬 **Multi-Quality Downloads** - 480p to 8K (4320p) support
- 🎵 **Audio Extraction** - High-quality MP3 from any video
- 🔍 **Smart Quality Detection** - Auto-detect available resolutions
- ⚡ **Format Intelligence** - Automatic quality management

</td>
<td width="50%">

### 🛡️ **Advanced Security**
- 🍪 **Browser Cookie Integration** - Access authenticated content
- 🤖 **Rate Control** - Adaptive request timing
- 🌐 **Proxy Support** - Network flexibility
- 🔄 **Stable Request Handling** - Reliable downloads

</td>
</tr>
<tr>
<td width="50%">

### 💎 **User Experience**
- 🎨 **Modern GUI** - Clean CustomTkinter interface
- 📊 **Real-time Progress** - Live speed & percentage
- 🔔 **Windows Notifications** - Native toast alerts
- 📁 **Duplicate Handling** - Smart file management

</td>
<td width="50%">

### 🔧 **Technical Excellence**
- 🧵 **Multi-threaded** - Responsive UI during downloads
- 🎯 **Cross-platform** - Windows, Linux, macOS
- 🔒 **Thread-safe** - Robust error handling
- ⚙️ **Auto-setup** - One-click FFmpeg installation

</td>
</tr>
</table>

---

## 🌐 **VPN Recommendation for Uninterrupted Downloads**

<div align="center">

### 🛡️ **Avoid Rate Limiting with ProtonVPN**

![VPN](https://img.shields.io/badge/VPN-Recommended-brightgreen?style=for-the-badge)
![ProtonVPN](https://img.shields.io/badge/ProtonVPN-Free%20Forever-blue?style=for-the-badge)

</div>

YouTube may temporarily block your IP if you download many videos. **ProtonVPN solves this instantly!**

### **Why You Need VPN**:

| Problem | Without VPN | With ProtonVPN |
|---------|-------------|----------------|
| **Rate Limiting** | ❌ Blocked after 5-10 videos | ✅ Unlimited downloads |
| **IP Blocks** | ❌ Wait 24 hours | ✅ Instant access |
| **Bot Detection** | ❌ Frequent errors | ✅ No detection |
| **Geo-restrictions** | ❌ Some videos blocked | ✅ Access from any country |

### **ProtonVPN Setup (2 Minutes)**:

```bash
1. Download: https://protonvpn.com/download
2. Install and create FREE account (no credit card!)
3. Open app and click "Quick Connect"
4. ✅ Start downloading without limits!
```

### **ProtonVPN Benefits**:
- ✅ **100% Free** - No hidden costs, no trials
- ✅ **Unlimited Data** - Download as much as you want
- ✅ **Fast Servers** - US, Netherlands, Japan
- ✅ **No Logs** - Your privacy protected
- ✅ **Easy to Use** - One-click connection

### **Alternative: Mobile Hotspot** (Instant & Free)
```bash
1. Enable mobile data on your phone
2. Turn on mobile hotspot
3. Connect your computer
4. ✅ New IP address, instant access!
```

---

## 🏗️ **Architecture Overview**

<div align="center">

```mermaid
graph TB
    A[🎨 GUI Layer<br/>CustomTkinter Interface] --> B[🧠 Business Logic<br/>Download Manager]
    B --> C[⚙️ Download Engine<br/>yt-dlp Integration]
    C --> D[🛠️ Support Modules]
    
    D --> E[🍪 Cookie Manager]
    D --> F[🛡️ Network Helper]
    D --> G[🔄 Retry Manager]
    D --> H[🌐 Proxy Manager]
    D --> I[⏱️ Rate Limiter]
    D --> J[🎬 Video Merger]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

</div>

### 🔧 **Component Responsibilities**

| Component | Purpose | Key Features |
|-----------|---------|--------------|
| **🎨 GUI Layer** | User interface & events | Thread-safe updates, progress visualization |
| **🧠 Business Logic** | Download orchestration | Multi-threading, state management |
| **⚙️ Download Engine** | yt-dlp integration | Format handling, progress callbacks |
| **🛠️ Support Modules** | Specialized functions | Modular, reusable, testable |

---

## 🚀 **Quick Start Guide**

<div align="center">

### ⚡ **Get Started in 3 Minutes**

</div>

<table>
<tr>
<td width="33%">

### 📋 **Prerequisites**
```bash
# Check Python version
python --version
# Requires: Python 3.10+

# Verify pip
pip --version
```

</td>
<td width="33%">

### 📦 **Installation**
```bash
# Clone repository
git clone https://github.com/palnirupam/-VidFetch-Pro.git
cd -VidFetch-Pro

# Install dependencies
pip install -r requirements.txt
```

</td>
<td width="33%">

### 🎬 **Launch**
```bash
# Auto-setup FFmpeg
python setup_ffmpeg.py

# Launch application
python main.py
```

</td>
</tr>
</table>

### 🎯 **Alternative Installation Methods**

<details>
<summary><b>📥 Download Release (Recommended for Users)</b></summary>

1. **Go to [Releases](https://github.com/palnirupam/-VidFetch-Pro/releases)**
2. **Download latest version** for your platform
3. **Extract** the archive
4. **Run** `python main.py`

</details>

<details>
<summary><b>🔧 Development Setup</b></summary>

```bash
# Fork the repository on GitHub
git clone https://github.com/YOUR_USERNAME/-VidFetch-Pro.git
cd -VidFetch-Pro

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python main.py
```

</details>

---

### 🛠️ **FFmpeg Setup Options**

<details>
<summary><b>🪟 Windows Setup</b></summary>

**Option 1: Automatic (Recommended)**
```bash
python setup_ffmpeg.py
```

**Option 2: Package Manager**
```bash
choco install ffmpeg
```

**Option 3: Manual**
1. Download from [ffmpeg.org](https://ffmpeg.org/download.html)
2. Extract and add `bin` folder to PATH
3. Verify: `ffmpeg -version`

</details>

<details>
<summary><b>🐧 Linux Setup</b></summary>

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Fedora:**
```bash
sudo dnf install ffmpeg
```

**Arch Linux:**
```bash
sudo pacman -S ffmpeg
```

</details>

<details>
<summary><b>🍎 macOS Setup</b></summary>

**Homebrew:**
```bash
brew install ffmpeg
```

**Verify Installation:**
```bash
ffmpeg -version
```

</details>

## 📖 **Usage Guide**

<div align="center">

### 🎯 **Simple 7-Step Process**

</div>

```mermaid
flowchart LR
    A[📝 Enter URL] --> B[🔍 Auto-Check Quality]
    B --> C[⚙️ Select Quality]
    C --> D[🎵 Choose Format]
    D --> E[📁 Set Location]
    E --> F[⬇️ Download]
    F --> G[✅ Complete]
    
    style A fill:#e3f2fd
    style B fill:#f1f8e9
    style C fill:#fff3e0
    style D fill:#fce4ec
    style E fill:#f3e5f5
    style F fill:#e8f5e8
    style G fill:#e0f2f1
```

### 🎬 **Basic Download Workflow**

1. **📝 Enter URL** - Paste YouTube video URL
2. **🔍 Auto-Check** - Wait 1.5s for automatic quality detection
3. **⚙️ Select Quality** - Choose from 480p to 8K
4. **🎵 Choose Format** - Video (MP4) or Audio (MP3)
5. **📁 Set Location** - Browse or use default Downloads folder
6. **⬇️ Download** - Click and monitor real-time progress
7. **✅ Complete** - Get notification and file location

---

### 🔥 **Advanced Features**

<details>
<summary><b>📁 Duplicate File Handling</b></summary>

When downloading a file that already exists:

| Option | Action | Result |
|--------|--------|--------|
| **🔄 Replace** | Overwrite existing | `video.mp4` |
| **📋 Keep Both** | Add number suffix | `video (1).mp4` |
| **❌ Cancel** | Abort download | No changes |

</details>

<details>
<summary><b>🍪 Browser Cookie Integration</b></summary>

### **Automatic Cookie Extraction (Default)**
- **Automatic Loading** - Cookies from Chrome, Firefox, Edge
- **Authenticated Access** - Download session-based content
- **Session-based Content** - Support for logged-in users
- **No Manual Setup** - Works out of the box

### **Manual Cookie Setup (Recommended for Bot Detection Issues)**

If you're getting "Sign in to confirm you're not a bot" errors, use manual cookies:

#### **Step 1: Install Browser Extension**
1. Open Chrome Web Store
2. Search for **"Get cookies.txt LOCALLY"**
3. Install the extension

#### **Step 2: Export Cookies**
1. Go to **YouTube.com** and **login** to your account
2. Click the extension icon in Chrome toolbar
3. Click **"Export"** button
4. Save the file as `cookies.txt` (anywhere on your computer)

#### **Step 3: Upload to App**
1. Open **VidFetch Pro** application
2. Click the **"📁 Upload Cookies"** button in the app
3. Select your downloaded `cookies.txt` file
4. App will automatically copy it to `C:\YT\cookies.txt`
5. You'll see: **"🍪 Cookies: Loaded ✅"**

#### **Step 4: Verify Setup**
- File location: `C:\YT\cookies.txt`
- VidFetch Pro will automatically use this file
- You'll see: **"🍪 Using manual cookies from C:\YT\cookies.txt"**

**Alternative: Manual Setup (Advanced Users)**
```bash
# Create folder manually
mkdir C:\YT

# Copy your cookies.txt to C:\YT\cookies.txt
# Then run the setup checker
python setup_manual_cookies.py
```

#### **Why Manual Cookies Work Better?**
- ✅ **Fresh authentication** - Direct from your logged-in session
- ✅ **Bypasses bot detection** - YouTube sees you as logged-in user
- ✅ **No extraction failures** - No browser locking issues
- ✅ **Always up-to-date** - Re-export when cookies expire
- ✅ **Easy upload** - Use the built-in upload button in the app

</details>

<details>
<summary><b>🔍 Quality Detection</b></summary>

- **Auto-Detection** - Types URL → waits 1.5s → checks qualities
- **Manual Check** - Click "Check Quality" button
- **Available Display** - Shows all resolutions for video
- **Smart Selection** - Defaults to highest available

</details>

## 📁 **Project Structure**

<div align="center">

### 🗂️ **Clean & Organized Codebase**

</div>

```
vidfetch-pro/
├── 🚀 main.py                    # Application entry point
├── 🎨 gui.py                     # Modern CustomTkinter interface
├── 🧠 download_manager.py        # Multi-threaded orchestration
├── ⚙️ downloader.py              # yt-dlp integration & FFmpeg
├── ⚙️ config.py                  # Configuration & constants
├── 🍪 cookie_manager.py          # Browser cookie extraction
├── 🛡️ network_helper.py          # Network compatibility techniques
├── 🔄 retry_manager.py           # Smart retry logic
├── 🌐 proxy_manager.py           # Proxy rotation support
├── ⏱️ smart_rate_limiter.py      # Adaptive request timing
├── 🎬 video_merger.py            # Video/audio stream merging
├── 🔧 utils.py                   # Shared utilities
├── 🛠️ setup_ffmpeg.py           # FFmpeg auto-installer
├── 🌐 setup_proxy.py             # Proxy configuration tool
├── 📦 requirements.txt           # Python dependencies
├── 📖 README.md                  # This documentation
└── 📁 ffmpeg/                    # FFmpeg binaries (auto-downloaded)
    └── ffmpeg.exe
```

### 🎯 **Module Purposes**

| Module | Purpose | Key Features |
|--------|---------|--------------|
| **🚀 main.py** | Entry point | Application initialization |
| **🎨 gui.py** | User interface | CustomTkinter, events, progress |
| **🧠 download_manager.py** | Orchestration | Threading, validation, callbacks |
| **⚙️ downloader.py** | Core engine | yt-dlp integration, FFmpeg handling |
| **🍪 cookie_manager.py** | Authentication | Browser cookie extraction |
| **🛡️ network_helper.py** | Security | Compatibility techniques |
| **🔄 retry_manager.py** | Reliability | Exponential backoff, user agents |
| **🌐 proxy_manager.py** | Networking | Proxy rotation, health checking |
| **⏱️ smart_rate_limiter.py** | Behavior | Adaptive request timing |

## 🛠️ **Troubleshooting**

<div align="center">

### 🚨 **Common Issues & Solutions**

</div>

### 🌐 **IMPORTANT: Rate Limiting & IP Blocks**

<div align="center">

**⚠️ If you're getting "Too many requests" or "Bot detection" errors:**

### **✅ SOLUTION: Use ProtonVPN (Free & Unlimited)**

[![ProtonVPN](https://img.shields.io/badge/ProtonVPN-Free%20Solution-brightgreen?style=for-the-badge&logo=protonvpn)](https://protonvpn.com/download)

**Why ProtonVPN?**
- ✅ 100% Free forever
- ✅ Unlimited data & bandwidth
- ✅ Solves YouTube rate limiting instantly
- ✅ No credit card required
- ✅ Works on Windows, Mac, Linux

**Quick Setup (2 minutes):**
1. Download [ProtonVPN](https://protonvpn.com/download)
2. Create free account
3. Click "Quick Connect"
4. ✅ Download videos without limits!

</div>

---

<details>
<summary><b>🌐 "Too many requests" or temporary access limitation</b></summary>

**🚨 Problem:** Your IP address is temporarily rate-limited by YouTube due to high request volume.

**⏱️ Duration:** Usually 10-30 minutes, sometimes up to 24 hours for heavy usage.

**✅ SOLUTIONS (Choose one):**

### Option 1: ProtonVPN (Recommended - Free & Unlimited)
1. Download [ProtonVPN](https://protonvpn.com/download) (100% free, unlimited data)
2. Create free account
3. Connect to any server
4. Download videos - works instantly!

### Option 2: Mobile Hotspot (Instant & Free)
1. Enable mobile data on your phone
2. Turn on mobile hotspot
3. Connect your computer to the hotspot
4. Download videos - new IP, instant access!

### Option 3: Router Restart (May Work)
1. Turn off your router for 5 minutes
2. Turn it back on
3. Check if you got a new IP: https://whatismyipaddress.com/
4. Try downloading again

### Option 4: Wait (No Cost)
- Wait 30 minutes to 24 hours
- YouTube will automatically unblock your IP
- Then download normally

**💡 Prevention Tips:**
- Don't download too many videos in a short time
- Use VPN if downloading frequently
- Space out your downloads (wait 2-3 minutes between videos)

</details>

<details>
<summary><b>❌ "FFmpeg not found" error</b></summary>

**Solutions:**
- ✅ Run automatic setup: `python setup_ffmpeg.py`
- ✅ Verify installation: `ffmpeg -version`
- ✅ Restart terminal after manual installation
- ✅ Check system PATH includes FFmpeg `bin` directory

</details>

<details>
<summary><b>🚫 Permission errors</b></summary>

**Solutions:**
- ✅ Verify write permissions for download location
- ✅ Try selecting a different download folder
- ✅ Run application with appropriate permissions
- ✅ Check antivirus isn't blocking file creation

</details>

<details>
<summary><b>🖥️ GUI doesn't appear</b></summary>

**Solutions:**
- ✅ Verify Python version: `python --version` (must be 3.10+)
- ✅ Check CustomTkinter: `pip list | grep customtkinter`
- ✅ On Linux, ensure display server (X11/Wayland) is running
- ✅ Try running with: `python -m tkinter` (test GUI support)

</details>

<details>
<summary><b>📺 Quality not available error</b></summary>

**Solutions:**
- ✅ Selected quality may not exist for the video
- ✅ Use "Check Quality" to see available options
- ✅ Application will attempt next best available quality automatically
- ✅ Try a different video to test functionality

</details>

### 🔧 **Debug Mode**

Enable verbose logging for troubleshooting:
```python
# Add to main.py before running
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 📞 **Still Having Issues?**

1. **📋 Check logs** - Look for error messages in console
2. **🧪 Test components** - Run `python setup_proxy.py` to test proxy configuration
3. **🔄 Restart application** - Close and reopen
4. **📖 Check documentation** - Review this README for solutions

## 🔒 **Privacy & Security**

<div align="center">

### 🛡️ **Your Privacy is Our Priority**

![Privacy](https://img.shields.io/badge/Privacy-First-green?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Enhanced-blue?style=for-the-badge)
![Open Source](https://img.shields.io/badge/Open-Source-orange?style=for-the-badge)

</div>

| Aspect | Implementation | Benefit |
|--------|----------------|---------|
| **🚫 No Data Collection** | All processing local | Your data stays on your machine |
| **🍪 Cookie Access** | Read-only browser cookies | Access authenticated content safely |
| **🌐 No External Servers** | Direct YouTube communication | No middleman tracking |
| **📖 Open Source** | Full code transparency | Verify all operations yourself |
| **🔒 Local Storage** | Files saved to your choice | Complete control over downloads |

---

## 📋 **Dependencies**

<div align="center">

### 🔧 **Built on Solid Foundations**

</div>

#### **🎯 Core Libraries**
```python
customtkinter>=5.2.0    # Modern GUI framework
yt-dlp>=2024.1.0        # YouTube download engine  
requests>=2.28.0        # HTTP communications
moviepy>=1.0.3          # Video processing
nodejs-bin>=18.4.0      # JavaScript runtime for YouTube decryption
pytest>=7.0.0           # Testing framework
hypothesis>=6.0.0       # Property-based testing (for future use)
```

---

## 🚧 **Known Limitations**

<div align="center">

### ⚠️ **Current Constraints**

</div>

| Limitation | Status | Workaround |
|------------|--------|------------|
| **📋 Playlist Support** | 🔄 Planned | Download videos individually |
| **🌐 Internet Required** | ⚠️ Always | Offline mode not possible |
| **📍 Region Restrictions** | ⚠️ Some content | Use VPN for geo-blocked videos |
| **📺 Live Streams** | 🔄 Planned | Special handling needed |
| **⚡ Download Speed** | ⚠️ Variable | Depends on network & YouTube servers |

---

## 🗺️ **Roadmap**

<div align="center">

### 🚀 **Exciting Features Coming Soon**

</div>

<table>
<tr>
<td width="50%">

#### **🎯 Planned Features**
- [ ] 📋 Playlist download support
- [ ] 🔄 Batch URL processing  
- [ ] 📊 Download queue management
- [ ] ⏸️ Resume interrupted downloads
- [ ] 📝 Custom filename templates

</td>
<td width="50%">

#### **🎨 UI Enhancements**
- [ ] 📺 Subtitle download support
- [ ] 🖼️ Video thumbnail extraction
- [ ] 📈 Download history tracking
- [ ] 🌙 Dark/Light theme toggle
- [ ] 🌍 Multi-language support

</td>
</tr>
</table>

## 🤝 **Contributing**

<div align="center">

### 💡 **Help Make VidFetch Pro Even Better**

![Contributors Welcome](https://img.shields.io/badge/Contributors-Welcome-brightgreen?style=for-the-badge)
[![GitHub contributors](https://img.shields.io/github/contributors/palnirupam/-VidFetch-Pro)](https://github.com/palnirupam/-VidFetch-Pro/graphs/contributors)

</div>

### 🛠️ **Development Process**

1. **🍴 Fork** the repository on GitHub
2. **📋 Plan** - Document your changes and approach
3. **⚙️ Implement** - Write clean, well-commented code
4. **✅ Test** - Manually test your changes thoroughly
5. **📤 Submit** - Pull request with clear description

### 🎯 **Contribution Areas**

| Area | Skills Needed | Impact | GitHub Label |
|------|---------------|--------|--------------|
| **🐛 Bug Fixes** | Python, Testing | High | [`bug`](https://github.com/palnirupam/-VidFetch-Pro/labels/bug) |
| **🎨 UI/UX** | CustomTkinter, Design | Medium | [`enhancement`](https://github.com/palnirupam/-VidFetch-Pro/labels/enhancement) |
| **🛡️ Security** | Networking, Request optimization | High | [`security`](https://github.com/palnirupam/-VidFetch-Pro/labels/security) |
| **📖 Documentation** | Writing, Markdown | Medium | [`documentation`](https://github.com/palnirupam/-VidFetch-Pro/labels/documentation) |
| **🌍 Localization** | Translation | Medium | [`i18n`](https://github.com/palnirupam/-VidFetch-Pro/labels/i18n) |

### 📝 **Pull Request Guidelines**

- **Clear Title** - Describe what your PR does
- **Detailed Description** - Explain the changes and why
- **Link Issues** - Reference related issues with `Fixes #123`
- **Add Tests** - Include tests for new features/fixes
- **Update Docs** - Update README if needed

---

## 📄 **License**

<div align="center">

### 📚 **Educational & Personal Use**

This project is provided **as-is** for educational and personal use.  
Please respect YouTube's Terms of Service when using this tool.

</div>

---

## 🙏 **Acknowledgments**

<div align="center">

### 💎 **Built on Amazing Open Source**

</div>

<table>
<tr>
<td width="33%" align="center">

### **🎬 Core Technologies**
[![yt-dlp](https://img.shields.io/badge/yt--dlp-Powerful%20Engine-red?style=for-the-badge)](https://github.com/yt-dlp/yt-dlp)

[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-Modern%20GUI-blue?style=for-the-badge)](https://github.com/TomSchimansky/CustomTkinter)

[![FFmpeg](https://img.shields.io/badge/FFmpeg-Media%20Processing-green?style=for-the-badge)](https://ffmpeg.org/)

</td>
<td width="33%" align="center">

### **🧪 Testing & Quality**
[![pytest](https://img.shields.io/badge/pytest-Testing%20Framework-orange?style=for-the-badge)](https://pytest.org/)

[![Hypothesis](https://img.shields.io/badge/Hypothesis-Property%20Testing-purple?style=for-the-badge)](https://hypothesis.readthedocs.io/)

</td>
<td width="33%" align="center">

### **🛠️ Development**
[![Python](https://img.shields.io/badge/Python-Language-yellow?style=for-the-badge)](https://python.org/)

</td>
</tr>
</table>

**Special Thanks:**
- **[yt-dlp team](https://github.com/yt-dlp/yt-dlp)** - Incredible YouTube download engine
- **[CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)** - Beautiful modern GUI framework  
- **[FFmpeg](https://ffmpeg.org/)** - Powerful multimedia processing

---

## 📞 **Support**

<div align="center">

### 🆘 **Need Help?**

</div>

| Issue Type | Solution | Link |
|------------|----------|------|
| **🌐 Connection Issues** | Use ProtonVPN (free) | [ProtonVPN Download](https://protonvpn.com/download) |
| **🛠️ Setup Issues** | Check troubleshooting section | [⬆️ Troubleshooting](#-troubleshooting) |
| **🐛 Bug Reports** | Create detailed issue | [GitHub Issues](https://github.com/palnirupam/-VidFetch-Pro/issues) |
| **💡 Feature Requests** | Suggest improvements | [GitHub Discussions](https://github.com/palnirupam/-VidFetch-Pro/discussions) |

---

## ⚠️ **Important Notice**

**This project is intended for educational and personal use only. Users are responsible for complying with platform terms of service and applicable laws in their jurisdiction.**

---

<div align="center">

### 🌟 **Star this project if it helped you!**

[![GitHub stars](https://img.shields.io/github/stars/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/network/members)
[![GitHub watchers](https://img.shields.io/github/watchers/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/watchers)

**Built with ❤️ using Python, CustomTkinter, and yt-dlp**

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=16&duration=2000&pause=1000&color=36BCF7&center=true&vCenter=true&width=400&lines=Happy+Downloading!;Enjoy+VidFetch+Pro!;⭐+Star+if+helpful!" alt="Typing SVG" />

---

### 📊 **Repository Stats**

![GitHub repo size](https://img.shields.io/github/repo-size/palnirupam/-VidFetch-Pro)
![GitHub code size](https://img.shields.io/github/languages/code-size/palnirupam/-VidFetch-Pro)
![GitHub last commit](https://img.shields.io/github/last-commit/palnirupam/-VidFetch-Pro)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/palnirupam/-VidFetch-Pro)

</div>
