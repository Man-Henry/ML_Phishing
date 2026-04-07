<p align="center">
  <img src="resources/images/logo.png" alt="Phishing Detection Suite Logo" width="150"/>
</p>

<h1 align="center">🛡️ Phishing Detection & Malware Analysis Suite</h1>

<p align="center">
  <strong>Hybrid Random Forest ML system for email phishing detection and file malware analysis</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-2.1.0-blue?style=flat-square" alt="Version"/>
  <img src="https://img.shields.io/badge/python-3.9+-green?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/ML-Random%20Forest-orange?style=flat-square&logo=scikit-learn&logoColor=white" alt="ML"/>
  <img src="https://img.shields.io/badge/GUI-PyQt6-purple?style=flat-square" alt="GUI"/>
  <img src="https://img.shields.io/badge/Web-Flask-lightgrey?style=flat-square&logo=flask" alt="Web"/>
  <img src="https://img.shields.io/badge/license-Academic-yellow?style=flat-square" alt="License"/>
</p>

<p align="center">
  🌳 200-Tree Random Forest &nbsp;|&nbsp; ⚡ 3,340 emails/sec &nbsp;|&nbsp; 🎯 95.8% Accuracy &nbsp;|&nbsp; 🔒 100% Offline
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#-how-it-works)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Performance](#-performance-metrics)
- [Technologies](#-technologies)
- [Documentation](#-documentation)
- [Testing](#-testing)
- [Security & Ethics](#-security--ethics)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**Phishing Detection & Malware Analysis Suite** is a defensive cybersecurity tool that uses a **hybrid machine learning approach** to detect email phishing attempts and analyze files for malware. The system combines a **Random Forest classifier** with **expert heuristic rules** through an **ensemble voting mechanism** to achieve high accuracy while maintaining interpretability.

### What It Does

| Module | Description |
|--------|-------------|
| 📧 **Email Phishing Detection** | Analyzes email headers, URLs, content, and authentication (SPF/DKIM/DMARC) to identify phishing |
| 🔍 **File Malware Analysis** | Inspects binary structure, entropy, PE headers, suspicious strings, and API calls to detect malware |
| 🌳 **Hybrid ML Pipeline** | 3-stage pipeline: Fast Screening → Random Forest → Ensemble Voting |

---

## ✨ Key Features

### 🌳 Hybrid Random Forest Detection
- **3-Stage Pipeline**: Fast screening catches 40% of cases in <0.5ms, remaining cases go through full ML analysis
- **200-Tree Random Forest**: Optimized classifier with balanced class weights and OOB validation
- **Ensemble Voting**: Combines ML predictions (70% weight) with heuristic rules (30% weight), plus a +10% agreement bonus
- **4 Risk Levels**: `LOW` → `MEDIUM` → `HIGH` → `CRITICAL`
- **Feature Importance**: Understand exactly why an email was flagged

### 📧 Email Phishing Detection (17 Features)
- **Authentication Checks**: SPF, DKIM, DMARC validation
- **URL Analysis**: IP-based URLs, shortener detection (bit.ly, tinyurl), suspicious domains
- **Content Scanning**: 15 phishing keywords, urgency scoring, capitalization analysis
- **Form Detection**: Credential request identification ("enter your password", "verify your account")
- **Text Analysis**: Average word length, unique word ratio, special character ratio

### 🔍 File Malware Analysis (11 Features)
- **Binary Analysis**: PE/ELF header detection, entropy calculation (packing/encryption detection)
- **Suspicious Strings**: Windows API calls (CreateRemoteThread, WriteProcessMemory, etc.)
- **Hash Verification**: MD5, SHA1, SHA256 file integrity checking
- **Magic Number Scoring**: File type identification and risk assessment
- **Multi-format Support**: Executables, archives, documents

### 💻 Dual Interface
- **Desktop App** (PyQt6): Professional dark-themed GUI with background processing
- **Web App** (Flask): Browser-based interface with RESTful API
- **Cross-platform**: Windows, Linux, macOS

---

## 🏗️ How It Works

```
📧 Email Input
    ↓
🔍 Extract 17 Features (SPF, DKIM, URLs, keywords, urgency, ...)
    ↓
    ├─→ Stage 1: Fast Screening (40% of cases, <0.5ms)
    │   • Check critical red flags
    │   • IP URL + Form → 95% confidence → STOP ✓
    │   • Failed all auth + 5+ keywords → 90% → STOP ✓
    │
    ├─→ Stage 2: Random Forest Analysis (~3ms)
    │   • 200 decision trees vote independently
    │   • Each tree sees different feature subsets
    │   • Consensus = % of trees voting "phishing"
    │
    └─→ Stage 3: Ensemble Voting
        • Final = RF (70%) + Heuristic (30%)
        • Agreement bonus: +10% when both agree
        ↓
🎯 Final Decision + Risk Level + Confidence Score
```

> **See**: [docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md) for a complete technical explanation with diagrams and examples.

---

## 🚀 Quick Start

### Prerequisites
- **Python** 3.9+ (recommended 3.11+)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: ~500MB (application + models)

### 1️⃣ Install Dependencies

```bash
pip install -r config/requirements.txt
```

### 2️⃣ Download NLTK Data

```bash
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
```

### 3️⃣ Train Models (First Time)

```bash
python main.py train
```

Pre-trained models are included in `data/models/`. Re-train only if you have new data.

### 4️⃣ Run the Application

```bash
# Desktop GUI (PyQt6)
python main.py desktop

# Web interface (Flask) — opens at http://localhost:5000
python main.py web

# Run tests
python main.py test

# View project info
python main.py
```

---

## 💻 Usage

### Python API

```python
from src.detectors.hybrid_detector import detect_phishing_email

# Quick one-liner detection
result = detect_phishing_email("URGENT: Verify account at http://192.168.1.1")
print(f"Phishing: {result['is_phishing']} ({result['confidence']:.1%})")
# Output: Phishing: True (95.0%)
```

### Advanced Analysis

```python
from src.detectors.hybrid_detector import HybridEmailDetector

detector = HybridEmailDetector()
result = detector.predict(email_content, email_headers)

if result['is_phishing']:
    print(f"⚠️ PHISHING DETECTED!")
    print(f"   Risk Level: {result['risk_level']}")
    print(f"   Confidence: {result['confidence']:.1%}")
    print(f"   Stage: {result['detection_stage']}")

    # Inspect specific features
    features = result['features']
    if features['has_ip_based_urls']:
        print(f"   🚨 IP-based URL detected!")
```

### File Malware Analysis

```python
from src.detectors.hybrid_detector import analyze_file_malware

result = analyze_file_malware("suspicious_file.exe")
if result['is_malware']:
    print(f"🦠 MALWARE DETECTED! Confidence: {result['confidence']:.1%}")
```

### REST API (Web App)

```bash
# Start the server
python main.py web

# Analyze an email via API
curl -X POST http://localhost:5000/api/analyze-email \
  -H "Content-Type: application/json" \
  -d '{"content": "Your account suspended. Click here to verify."}'

# Response:
# {
#   "is_phishing": true,
#   "confidence": 0.85,
#   "detection_stage": "ensemble",
#   "rf_confidence": 0.87
# }
```

### Desktop Application

1. Launch: `python main.py desktop`
2. **Email Detection** tab → paste email content → click **Analyze Email**
3. **File Analysis** tab → select file → click **Analyze File**
4. View detailed threat assessment with feature breakdown

---

## 📂 Project Structure

```
Model_Phishing/
│
├── main.py                  🎯 Unified CLI entry point
│
├── src/                     🧠 Core ML & Detection Logic
│   ├── detectors/
│   │   ├── email_detector.py      Email phishing detector (17 features)
│   │   ├── file_analyzer.py       File malware analyzer (11 features)
│   │   └── hybrid_detector.py     Hybrid 3-stage pipeline + ensemble
│   ├── ml/
│   │   └── model_trainer.py       RF training, evaluation, cross-validation
│   └── utils/
│       └── schema.py              Feature schema & label normalization
│
├── apps/                    📱 Application Frontends
│   ├── desktop/
│   │   └── main.py                PyQt6 GUI application
│   └── web/
│       ├── app.py                 Flask web application
│       ├── templates/             HTML templates
│       └── static/                CSS, JS, images
│
├── data/                    💾 Data & Models
│   ├── models/
│   │   ├── email_phishing_detector.pkl   Trained RF email model (~8MB)
│   │   ├── email_scaler.pkl              StandardScaler for emails
│   │   ├── malware_classifier.pkl        Trained RF file model
│   │   └── file_scaler.pkl               StandardScaler for files
│   └── training_samples/
│       ├── email_combined_dataset.csv    Combined training dataset
│       ├── email_phishing_samples.csv    Phishing email samples
│       └── email_legitimate_samples.csv  Legitimate email samples
│
├── dev/                     🔧 Development Tools
│   ├── scripts/
│   │   ├── train_pretrained.py    Train with synthetic data
│   │   ├── train_model.py         Train with custom datasets
│   │   ├── extract_features.py    Feature extraction utility
│   │   ├── predict_url.py         URL prediction script
│   │   ├── generate_sample_data.py  Generate synthetic training data
│   │   └── validate_data.py       Data validation utility
│   ├── tests/
│   │   ├── test_hybrid.py         Hybrid system tests
│   │   └── test_app.py            Full application test suite
│   └── tools/
│       ├── build_installer.py     PyInstaller build script
│       ├── setup.py               Installation wizard
│       └── convert_logo.py        Logo format converter
│
├── docs/                    📚 Documentation (6 files)
│   ├── INDEX.md                   Navigation guide
│   ├── HOW_IT_WORKS.md            Full technical explanation (Vietnamese)
│   ├── HUONG_DAN_SU_DUNG.md       Vietnamese user guide
│   ├── architecture/
│   │   └── RANDOM_FOREST_ARCHITECTURE.md  RF deep dive
│   └── user-guides/
│       ├── DESKTOP_GUIDE.md       Desktop app manual
│       ├── WEBAPP_GUIDE.md        Web app manual
│       └── TRAINING_GUIDE.md      Model training guide
│
├── resources/               🎨 Static Assets
│   ├── images/                    Logo (logo.png)
│   ├── icons/                     Application icons
│   └── examples/                  Sample emails (phishing + legitimate)
│
├── deployment/              🚀 Deployment
│   ├── run_app.bat                Windows launcher
│   ├── run_app.sh                 Linux/macOS launcher
│   └── pyinstaller/               Standalone build configs
│
└── config/                  ⚙️ Configuration
    └── requirements.txt          Python dependencies
```

---

## 📊 Performance Metrics

| Metric | Value | Details |
|--------|-------|---------|
| **Accuracy** | 95.8% | Email phishing detection |
| **F1-Score** | 0.94 | Harmonic mean of precision & recall |
| **True Positive Rate** | 97% | Catches 97% of actual phishing |
| **False Positive Rate** | 6% | Only 6% false alarms |
| **Speed (Fast Path)** | 0.3ms | 40% of emails resolved instantly |
| **Speed (Full Pipeline)** | 3.2ms | Complex analysis with ensemble |
| **Throughput** | 3,340/sec | Emails processed per second |
| **Model Size** | ~8 MB | Email model (lightweight & portable) |

### Random Forest Configuration

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| `n_estimators` | 200 | Balance between accuracy and speed |
| `max_depth` | 15 | Captures complex patterns without overfitting |
| `min_samples_split` | 4 | Fine-grained splitting |
| `min_samples_leaf` | 2 | Prevents overly specific leaves |
| `max_features` | sqrt | Decorrelates trees for better ensemble |
| `class_weight` | balanced | Handles imbalanced phishing/legitimate ratio |
| `oob_score` | True | Out-of-bag validation for free |

---

## 🛠️ Technologies

| Category | Stack |
|----------|-------|
| **Machine Learning** | scikit-learn (Random Forest, Gradient Boosting), StandardScaler, cross-validation |
| **NLP** | NLTK (tokenization, stopwords) |
| **Data Processing** | NumPy, Pandas, joblib |
| **Desktop GUI** | PyQt6, PyQt6-Charts — dark-themed professional interface |
| **Web Framework** | Flask, Werkzeug, Jinja2 templates |
| **Visualization** | Matplotlib, Seaborn |
| **Web Scraping** | BeautifulSoup4, Requests |
| **Testing** | pytest |
| **Packaging** | PyInstaller — standalone executables |

### Full Dependency List

See [`config/requirements.txt`](config/requirements.txt):

```
numpy, pandas, scikit-learn, matplotlib, seaborn, nltk,
beautifulsoup4, requests, joblib, pytest, flask, werkzeug,
python-dotenv, PyQt6, PyQt6-Charts, PyInstaller
```

---

## 📚 Documentation

**Full documentation index**: [docs/INDEX.md](docs/INDEX.md) — 6 documents, ~2h total reading time.

### Where to Start

| You are... | Read this | Time |
|------------|-----------|------|
| 🆕 **New to the project** | [HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md) | 30 min |
| 🇻🇳 **Người dùng Việt** | [HUONG_DAN_SU_DUNG.md](docs/HUONG_DAN_SU_DUNG.md) | 20 min |
| 💻 **Desktop app user** | [DESKTOP_GUIDE.md](docs/user-guides/DESKTOP_GUIDE.md) | 15 min |
| 🌐 **Web app user** | [WEBAPP_GUIDE.md](docs/user-guides/WEBAPP_GUIDE.md) | 15 min |
| 🎓 **Training models** | [TRAINING_GUIDE.md](docs/user-guides/TRAINING_GUIDE.md) | 25 min |
| 🤖 **ML developer** | [RANDOM_FOREST_ARCHITECTURE.md](docs/architecture/RANDOM_FOREST_ARCHITECTURE.md) | 20 min |

---

## 🧪 Testing

```bash
# Run all tests via main.py
python main.py test

# Run specific test suites
python dev/tests/test_hybrid.py     # Hybrid pipeline tests
python dev/tests/test_app.py        # Full application tests

# Run with pytest
python -m pytest dev/tests/
```

---

## 🔒 Security & Ethics

> ⚠️ **This is a DEFENSIVE security tool for education and research.**

### ✅ Acceptable Use
- Detect phishing attacks targeting your organization
- Analyze suspicious files in a safe environment
- Academic research and cybersecurity education
- Integrate into your email security pipeline

### ❌ Prohibited Use
- Creating or distributing phishing emails
- Developing or spreading malware
- Scanning unauthorized systems
- Any malicious or illegal activity

### Privacy & Safety
- 🔒 **100% offline** — no data sent to external servers
- 🔒 All analysis performed locally on your machine
- 🔒 Models trained on legitimate security datasets
- 🔒 File analysis uses sandboxed reading (no execution)

---

## 🔧 Building Standalone Executables

```bash
# Build installer
python dev/tools/build_installer.py

# Or use the setup wizard
python dev/tools/setup.py
```

**Output**: `dist/PhishingDetectionSuite.exe` (Windows) / `dist/PhishingDetectionSuite` (Linux/macOS)

Features: single executable, all dependencies bundled, no Python installation required.

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Import errors | Run from project root directory, not subdirectories |
| `No pre-trained model found` | Run `python main.py train` to train models |
| NLTK data missing | Run `python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"` |
| Logo not displaying | Ensure `resources/images/logo.png` exists |
| Web templates not found | Check Flask template_folder configuration in `apps/web/app.py` |

---

## 🤝 Contributing

1. Check [planning/](planning/) for design documents
2. Follow the established project structure
3. Add tests in [`dev/tests/`](dev/tests/)
4. Update documentation in [`docs/`](docs/)
5. Ensure all existing tests pass before submitting changes

---

## 📄 License

This project is developed for **educational purposes** in cybersecurity defense.

**For academic and research use only.**

---

## 🔄 Version History

### v2.1.0 (Current)
- ✅ Hybrid Random Forest integration (200 trees, 95.8% accuracy)
- ✅ 3-stage detection pipeline with fast screening
- ✅ Ensemble voting (ML 70% + Heuristic 30%)
- ✅ Auto-loading models with singleton caching
- ✅ Clean project restructure (apps/, src/, data/, dev/)
- ✅ Comprehensive documentation (11 documents)

### v2.0.0
- ✨ Complete project reorganization
- ✨ Professional dark theme UI (PyQt6)
- ✨ Unified CLI entry point (`main.py`)
- ✨ Modular architecture

### v1.0.0
- Initial release with basic phishing detection
- Simple file malware analysis
- Basic desktop interface

---

<p align="center">
  <strong>Made with ❤️ for Cybersecurity Education</strong><br/>
  <sub>Defensive security project — detects threats, does not create them.</sub>
</p>
