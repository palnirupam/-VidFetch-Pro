<div align="center">

# 🎬 VidFetch Pro

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=22&duration=3000&pause=1000&color=2E9EF7&center=true&vCenter=true&width=600&lines=Professional+YouTube+Downloader;Smart+Bot+Detection+Bypass;High-Quality+Video+%26+Audio;Cross-Platform+Desktop+App" alt="Typing SVG" />

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro/blob/main/LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg?style=for-the-badge)](https://github.com/palnirupam/-VidFetch-Pro)

[![GitHub stars](https://img.shields.io/github/stars/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/palnirupam/-VidFetch-Pro?style=social)](https://github.com/palnirupam/-VidFetch-Pro/network/members)
[![GitHub issues](https://img.shields.io/github/issues/palnirupam/-VidFetch-Pro)](https://github.com/palnirupam/-VidFetch-Pro/issues)

**🚀 A robust, feature-rich YouTube downloader with intelligent quality detection, browser cookie integration, and comprehensive bot bypass mechanisms.**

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
- 🍪 **Browser Cookie Integration** - Access restricted content
- 🤖 **Bot Detection Bypass** - Advanced anti-detection
- 🌐 **Proxy Support** - Built-in proxy rotation
- 🔄 **Smart Rate Limiting** - Human-like behavior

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

## 🏗️ **Architecture Overview**

<div align="center">

```mermaid
graph TB
    A[🎨 GUI Layer<br/>CustomTkinter Interface] --> B[🧠 Business Logic<br/>Download Manager]
    B --> C[⚙️ Download Engine<br/>yt-dlp Integration]
    C --> D[🛠️ Support Modules]
    
    D --> E[🍪 Cookie Manager]
    D --> F[🛡️ Bypass Helper]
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

- **Automatic Loading** - Cookies from Chrome, Firefox, Edge
- **Age-Restricted Access** - Download restricted content
- **Member-Only Content** - Access premium videos
- **No Manual Setup** - Works out of the box

</details>

<details>
<summary><b>🔍 Quality Detection</b></summary>

- **Auto-Detection** - Types URL → waits 1.5s → checks qualities
- **Manual Check** - Click "Check Quality" button
- **Available Display** - Shows all resolutions for video
- **Smart Selection** - Defaults to highest available

</details>

## 🧪 **Testing & Quality Assurance**

<div align="center">

### 🎯 **Built with Rigorous Testing**

![Testing](https://img.shields.io/badge/Tests-Comprehensive-brightgreen?style=for-the-badge)
![Coverage](https://img.shields.io/badge/Coverage-High-blue?style=for-the-badge)
![Quality](https://img.shields.io/badge/Quality-Production-gold?style=for-the-badge)

</div>

VidFetch Pro is built with **property-based testing** for critical bugfixes and comprehensive test coverage.

### 🔬 **Test Categories**

<table>
<tr>
<td width="50%">

#### ✅ **Unit Tests**
- **Download Engine** - Core functionality
- **GUI Components** - Interface testing  
- **Input Validation** - Data integrity
- **Error Handling** - Edge cases

</td>
<td width="50%">

#### 🔗 **Integration Tests**
- **Multi-threaded Operations** - Concurrency
- **End-to-end Workflows** - Complete flows
- **File System Operations** - I/O handling
- **Network Communications** - API calls

</td>
</tr>
</table>

### 🛡️ **Recent Bugfixes (Validated)**

| Issue | Status | Validation Method |
|-------|--------|-------------------|
| **FFmpeg Return Value Bug** | ✅ Fixed | Property-based testing |
| **Cancel Button State Bug** | ✅ Fixed | State machine tests |
| **Duplicate File Handling** | ✅ Enhanced | Comprehensive scenarios |

<details>
<summary><b>🔍 View Technical Details</b></summary>

**FFmpeg Return Value Bug:**
- **Issue**: Downloads showed "failed" despite successful completion
- **Root Cause**: Missing return statement in FFmpeg code path
- **Fix**: Added `return (True, filename)` after FFmpeg completion
- **Validation**: Property-based tests ensure fix works without regressions

**Cancel Button State Bug:**
- **Issue**: Cancel button remained visible after completion
- **Root Cause**: Missing button state reset in callbacks
- **Fix**: Added proper state management in completion handlers
- **Validation**: State machine tests verify correct button visibility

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
├── 🛡️ bypass_helper.py           # Bot detection bypass
├── 🔄 retry_manager.py           # Smart retry logic
├── 🌐 proxy_manager.py           # Proxy rotation support
├── ⏱️ smart_rate_limiter.py      # Human-like rate limiting
├── 🎬 video_merger.py            # Video/audio stream merging
├── 🔧 utils.py                   # Shared utilities
├── 🛠️ setup_ffmpeg.py           # FFmpeg auto-installer
├── 🌐 setup_proxy.py             # Proxy configuration tool
├── 📦 requirements.txt           # Python dependencies
├── 📖 README.md                  # This documentation
├── 📚 BYPASS_GUIDE.md            # Comprehensive bypass guide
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
| **🛡️ bypass_helper.py** | Security | Bot detection circumvention |
| **🔄 retry_manager.py** | Reliability | Exponential backoff, user agents |
| **🌐 proxy_manager.py** | Networking | Proxy rotation, health checking |
| **⏱️ smart_rate_limiter.py** | Behavior | Human-like download patterns |

## 🛠️ **Troubleshooting**

<div align="center">

### 🚨 **Common Issues & Solutions**

</div>

<details>
<summary><b>🤖 "Bot detection" or "Sign in to confirm you're not a bot"</b></summary>

**🚨 Your IP is temporarily blocked by YouTube (10-30 minutes)**

**SOLUTION:** Use [ProtonVPN](https://protonvpn.com/download) (free) to change your IP address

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
2. **🧪 Test components** - Run `python setup_proxy.py` to test tools
3. **🔄 Restart application** - Close and reopen
4. **📖 Read guides** - Check [BYPASS_GUIDE.md](BYPASS_GUIDE.md) for detailed help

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
| **🍪 Cookie Access** | Read-only browser cookies | Access restricted content safely |
| **🌐 No External Servers** | Direct YouTube communication | No middleman tracking |
| **📖 Open Source** | Full code transparency | Verify all operations yourself |
| **🔒 Local Storage** | Files saved to your choice | Complete control over downloads |

---

## 📋 **Dependencies**

<div align="center">

### 🔧 **Built on Solid Foundations**

</div>

<table>
<tr>
<td width="50%">

#### **🎯 Core Libraries**
```python
customtkinter>=5.2.0    # Modern GUI framework
yt-dlp>=2024.1.0        # YouTube download engine  
requests>=2.28.0        # HTTP communications
moviepy>=1.0.3          # Video processing
```

</td>
<td width="50%">

#### **🧪 Development Tools**
```python
pytest>=8.0.0          # Testing framework
hypothesis>=6.0.0       # Property-based testing
pytest-asyncio         # Async test support
pytest-cov             # Coverage reporting
```

</td>
</tr>
</table>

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

We follow **spec-driven development** methodology for clean, documented contributions:

### 🛠️ **Development Process**

1. **🍴 Fork** the repository on GitHub
2. **📋 Create Spec** - Document requirements, design, and tasks  
3. **🧪 Write Tests** - Property-based tests for bugfixes, unit tests for features  
4. **⚙️ Implement** - Follow the task list from your spec
5. **✅ Verify** - Ensure all tests pass: `python -m pytest -v`
6. **📤 Submit** - Pull request with spec documentation

### 🎯 **Contribution Areas**

| Area | Skills Needed | Impact | GitHub Label |
|------|---------------|--------|--------------|
| **🐛 Bug Fixes** | Python, Testing | High | [`bug`](https://github.com/palnirupam/-VidFetch-Pro/labels/bug) |
| **🎨 UI/UX** | CustomTkinter, Design | Medium | [`enhancement`](https://github.com/palnirupam/-VidFetch-Pro/labels/enhancement) |
| **🛡️ Security** | Networking, Bypass techniques | High | [`security`](https://github.com/palnirupam/-VidFetch-Pro/labels/security) |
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
- **Property-based testing** for bulletproof bugfixes

---

## 📞 **Support**

<div align="center">

### 🆘 **Need Help?**

</div>

| Issue Type | Solution | Link |
|------------|----------|------|
| **🤖 Bot Detection** | Use ProtonVPN (free) | [ProtonVPN Download](https://protonvpn.com/download) |
| **🛠️ Setup Issues** | Check troubleshooting section | [⬆️ Troubleshooting](#-troubleshooting) |
| **🐛 Bug Reports** | Create detailed issue | [GitHub Issues](https://github.com/palnirupam/-VidFetch-Pro/issues) |
| **💡 Feature Requests** | Suggest improvements | [GitHub Discussions](https://github.com/palnirupam/-VidFetch-Pro/discussions) |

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
