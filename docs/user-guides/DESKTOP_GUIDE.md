# 🛡️ Desktop Application Installation & User Guide

## Quick Start (All Platforms)

### Option 1: Automated Setup (Recommended)

**Windows:**
```powershell
python setup.py
```

**macOS/Linux:**
```bash
python3 setup.py
```

This will:
- ✅ Check Python installation
- ✅ Install all dependencies
- ✅ Download NLTK data
- ✅ Create configuration directories
- ✅ Create desktop shortcuts
- ✅ Verify everything is ready

---

## Platform-Specific Installation

### 🪟 Windows Installation

#### Method 1: Automated (Easiest)
1. Open PowerShell
2. Navigate to project folder: `cd path\to\Model_Phishing`
3. Run: `python setup.py`
4. Wait for setup to complete
5. Click "Phishing Detection Suite" on your Desktop

#### Method 2: Manual Installation
1. **Install Python 3.9+** (if not already installed)
   - Download from python.org
   - Check "Add Python to PATH" during installation

2. **Install Dependencies:**
   ```powershell
   python -m pip install --upgrade pip
   python -m pip install PyQt6 PyQt6-Charts scikit-learn pandas numpy nltk requests beautifulsoup4
   ```

3. **Download NLTK Data:**
   ```powershell
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```

4. **Create Shortcuts** (Optional):
   ```powershell
   python setup.py
   ```

5. **Run Application:**
   ```powershell
   python desktop_app.py
   ```

#### Troubleshooting Windows

**"Python not found" error:**
- Add Python to PATH: `setx PATH "%PATH%;C:\Python39"` (adjust version)
- Or use full path: `C:\Python39\python.exe desktop_app.py`

**PyQt6 won't install:**
```powershell
python -m pip install --upgrade pip setuptools wheel
python -m pip install PyQt6
```

**"Permission denied" when creating shortcuts:**
- Run PowerShell as Administrator
- Run: `python setup.py` again

---

### 🍎 macOS Installation

#### Method 1: Automated (Easiest)
1. Open Terminal
2. Navigate to project: `cd ~/path/to/Model_Phishing`
3. Run: `python3 setup.py`
4. Wait for setup to complete
5. Find in Launchpad: "Phishing Detection Suite"

#### Method 2: Manual Installation
1. **Install Python 3.9+** (if using system Python)
   - Install Homebrew: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
   - Install Python: `brew install python@3.11`

2. **Install Dependencies:**
   ```bash
   python3 -m pip install --upgrade pip
   python3 -m pip install PyQt6 PyQt6-Charts scikit-learn pandas numpy nltk requests beautifulsoup4
   ```

3. **Download NLTK Data:**
   ```bash
   python3 -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```

4. **Create Application Alias** (Optional):
   ```bash
   python3 setup.py
   ```

5. **Run Application:**
   ```bash
   python3 desktop_app.py
   ```

#### Troubleshooting macOS

**"Python3 not found":**
- Install from python.org or use Homebrew
- Or use full path: `/usr/local/bin/python3 desktop_app.py`

**Permission denied errors:**
- Run: `chmod +x setup.py`
- Run with: `python3 setup.py`

**PyQt6 installation fails:**
```bash
python3 -m pip install --upgrade pip setuptools wheel
python3 -m pip install --pre PyQt6
```

---

### 🐧 Linux Installation

#### Method 1: Automated (Easiest)
1. Open Terminal
2. Navigate to project: `cd ~/path/to/Model_Phishing`
3. Run: `python3 setup.py`
4. Wait for setup to complete
5. Search applications for "Phishing Detection Suite"

#### Method 2: Manual Installation

**Debian/Ubuntu:**
```bash
# Install Python and dependencies
sudo apt update
sudo apt install python3 python3-pip python3-pyqt6

# Install Python packages
python3 -m pip install --upgrade pip
python3 -m pip install PyQt6 PyQt6-Charts scikit-learn pandas numpy nltk requests beautifulsoup4

# Download NLTK data
python3 -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Create shortcuts (optional)
python3 setup.py

# Run application
python3 desktop_app.py
```

**Fedora/RHEL:**
```bash
# Install dependencies
sudo dnf install python3 python3-pip qt6-base

# Install Python packages
python3 -m pip install --upgrade pip
python3 -m pip install PyQt6 PyQt6-Charts scikit-learn pandas numpy nltk requests beautifulsoup4

# Download NLTK data
python3 -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Run application
python3 desktop_app.py
```

**Arch Linux:**
```bash
# Install dependencies
sudo pacman -S python python-pip pyqt6

# Install Python packages
python -m pip install --upgrade pip
python -m pip install PyQt6 PyQt6-Charts scikit-learn pandas numpy nltk requests beautifulsoup4

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Run application
python desktop_app.py
```

#### Troubleshooting Linux

**"No module named PyQt6":**
```bash
sudo apt install python3-pyqt6
# or
python3 -m pip install PyQt6
```

**Permission denied errors:**
```bash
chmod +x setup.py
python3 setup.py
```

**Display server issues (headless systems):**
- Install X server or use remote display
- Try: `DISPLAY=:0 python3 desktop_app.py`

---

## First-Time Setup

### Initial Configuration

When you first launch the application:

1. **Welcome Screen** - Application starts with default settings
2. **Settings Tab** - Configure your preferences:
   - Phishing Detection Threshold (default: 50%)
   - Auto-analyze clipboard on startup
   - Save analysis logs
   - Choose UI theme (Light, Dark, Blue)

3. **Create Folders** - Application creates:
   - `~/.phishing_detector/` - Configuration directory
   - `~/.phishing_detector/logs/` - Analysis logs
   - `~/.phishing_detector/cache/` - Cached results
   - `~/.phishing_detector/results/` - Saved analyses

### Initial Settings

Located in **Settings** tab:
```json
{
    "version": "1.0.0",
    "threshold": 50,          # Phishing detection sensitivity
    "auto_analyze": false,    # Auto-check clipboard
    "save_logs": true,        # Keep analysis history
    "theme": "Light",         # UI color scheme
    "log_level": "INFO",      # Logging verbosity
    "cache_enabled": true,    # Cache analysis results
    "cache_size_mb": 100,     # Maximum cache size
    "auto_update": true       # Check for updates
}
```

---

## Using the Application

### 📧 Email Phishing Detector

1. **Open Email Detector Tab**
2. **Paste Email Content:**
   - Include Subject line
   - Include From/To addresses
   - Include email body
3. **Click "Analyze Email"**
4. **View Results:**
   - **Threat Level** - PHISHING or LEGITIMATE
   - **Risk Level** - Critical/High/Medium/Low/Safe
   - **Confidence Score** - 0-100%
   - **Feature Analysis** - 16 security metrics

**What It Checks:**
- ✓ SPF/DKIM/DMARC email authentication
- ✓ URL analysis and counting
- ✓ Suspicious keyword detection
- ✓ Urgency language scoring
- ✓ Capitalization patterns
- ✓ Special character usage
- ✓ Sender address validation
- ✓ Link legitimacy
- ✓ Common phishing templates
- ✓ Linguistic anomalies

### 🔒 File Malware Analyzer

1. **Open File Analyzer Tab**
2. **Select File:**
   - Click "Browse" button
   - Choose any file type
   - See file size and name
3. **Click "Analyze File"**
4. **View Results:**
   - **Threat Level** - MALWARE or SAFE
   - **Risk Level** - Critical/High/Medium/Low/Safe
   - **Confidence Score** - 0-100%
   - **File Hashes** - MD5, SHA1, SHA256
   - **Analysis Details** - 11 security metrics

**What It Checks:**
- ✓ File entropy (compression/encryption)
- ✓ PE (Windows) executable headers
- ✓ ELF (Linux) executable headers
- ✓ ZIP/Archive signatures
- ✓ Null byte ratios
- ✓ Suspicious string patterns
- ✓ Magic number detection
- ✓ Binary structure analysis
- ✓ File size anomalies
- ✓ Embedded executable detection
- ✓ Polymorphic behavior indicators

### ⚙️ Settings & Preferences

**Analysis Settings:**
- Set detection sensitivity (0-100%)
- Enable/disable auto-analysis
- Toggle log saving

**UI Preferences:**
- Choose theme (Light/Dark/Blue)
- Customize display options

**Application Info:**
- Version information
- System requirements
- Update status

---

## Advanced Features

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Q` | Quit application |
| `Ctrl+E` | Focus Email tab |
| `Ctrl+F` | Focus File tab |
| `Ctrl+S` | Save settings |
| `Ctrl+H` | Open Help |
| `F1` | Show Help window |

### Command Line Usage

```bash
# Run with debug mode
python desktop_app.py --debug

# Analyze email directly
python desktop_app.py --analyze-email "email content"

# Analyze file directly
python desktop_app.py --analyze-file "/path/to/file"

# Export results
python desktop_app.py --export-results results.json

# Use specific theme
python desktop_app.py --theme dark
```

### Configuration Files

Located at `~/.phishing_detector/config.json`:
```json
{
    "threshold": 50,
    "auto_analyze": false,
    "save_logs": true,
    "theme": "Light",
    "log_level": "INFO"
}
```

Edit directly or use Settings tab.

### Log Files

Analysis logs saved to: `~/.phishing_detector/logs/`

Each log contains:
- Timestamp
- Analysis type (email/file)
- Input data
- Detection result
- Confidence score
- Feature values
- Risk assessment

---

## Troubleshooting

### Application Won't Start

**Windows:**
```powershell
# Check Python installation
python --version

# Reinstall PyQt6
python -m pip install --force-reinstall PyQt6

# Run in debug mode
python desktop_app.py --debug
```

**macOS/Linux:**
```bash
python3 --version
python3 -m pip install --force-reinstall PyQt6
python3 desktop_app.py --debug
```

### Memory Usage Too High

The application may use significant memory when analyzing large files:
- Restart the application
- Reduce cache size in Settings
- Process files one at a time
- Ensure sufficient RAM available

### Analysis Takes Too Long

- Reduce file size (application analyzes entire files)
- Check CPU usage - may be normal for large files
- Verify internet connection (for URL analysis)
- Consider increasing detection threshold

### Configuration Issues

Reset to defaults:
```bash
rm ~/.phishing_detector/config.json
# or use Settings > Reset to Defaults button
```

---

## Uninstallation

### Windows

1. **Via Control Panel:**
   - Settings > Apps > Apps & Features
   - Find "Phishing Detection Suite"
   - Click Uninstall

2. **Manual Removal:**
   ```powershell
   Remove-Item -Path "$env:APPDATA\.phishing_detector" -Recurse
   Remove-Item -Path "$env:Desktop\Phishing Detection Suite.lnk"
   ```

### macOS

```bash
# Remove from Applications
rm -rf ~/Applications/Phishing\ Detection\ Suite.app

# Remove configuration
rm -rf ~/.phishing_detector
```

### Linux

```bash
# Remove desktop entry
rm ~/.local/share/applications/phishing-detection-suite.desktop

# Remove configuration
rm -rf ~/.phishing_detector

# If installed via package manager
sudo dpkg --remove phishing-detection-suite
```

---

## System Requirements

### Minimum Requirements
- **OS:** Windows 7+ / macOS 10.12+ / Linux (any modern distro)
- **Python:** 3.9 or higher
- **RAM:** 2 GB
- **Disk Space:** 500 MB
- **Display:** 1024x768 or higher

### Recommended Requirements
- **OS:** Windows 10+ / macOS 11+ / Linux (Ubuntu 20.04+)
- **Python:** 3.10 or higher
- **RAM:** 4 GB or more
- **Disk Space:** 1 GB
- **Display:** 1920x1080 or higher
- **Network:** Internet connection (for URL validation)

### Network Features
- Real-time URL validation requires internet
- Update checking requires internet
- Offline mode available (basic detection)

---

## Getting Help

### In-Application Help

1. **Help Tab** - Comprehensive FAQ
2. **Settings > About** - System information
3. **Status Bar** - Current status and tips

### External Resources

- **GitHub Issues:** Report bugs and feature requests
- **Documentation:** Check DESKTOP_GUIDE.md
- **Email:** security@example.com

---

## Privacy & Security

### What We Don't Do
- ❌ Send data to external servers
- ❌ Collect personal information
- ❌ Store email content permanently
- ❌ Require account creation
- ❌ Include tracking or analytics

### What We Do
- ✅ Analyze locally on your device
- ✅ Cache results temporarily
- ✅ Use open-source libraries
- ✅ Run entirely offline (except URL checks)
- ✅ Store configuration locally

### Data Storage
- Configuration: `~/.phishing_detector/config.json`
- Logs: `~/.phishing_detector/logs/`
- Cache: `~/.phishing_detector/cache/`

All data remains on your device.

---

## Updates

### Checking for Updates

1. Go to **Settings** tab
2. Check "Auto-update" checkbox
3. Application checks for updates on startup

### Manual Update

```bash
# Windows
cd path\to\Model_Phishing
git pull origin main
python setup.py

# macOS/Linux
cd ~/path/to/Model_Phishing
git pull origin main
python3 setup.py
```

---

## License & Legal

This application is an **educational and defensive security tool** for:
- ✅ Learning about cybersecurity
- ✅ Protecting yourself from phishing
- ✅ Analyzing suspicious files
- ✅ Security research

**Not for:**
- ❌ Creating malware
- ❌ Unauthorized access
- ❌ Malicious activities

© 2024 - Educational Security Project
