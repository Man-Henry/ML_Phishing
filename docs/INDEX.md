# 📚 Documentation Index

**Phishing Detection & Malware Analysis Suite v2.1.0**

---

## 📂 Documentation Structure

```
docs/
│
├── INDEX.md                          ← You are here
├── HOW_IT_WORKS.md                   ← How detection works (30 min)
├── HUONG_DAN_SU_DUNG.md              ← Vietnamese user guide (20 min)
│
├── 🏗️ architecture/
│   └── RANDOM_FOREST_ARCHITECTURE.md ← RF integration deep dive (20 min)
│
└── 👤 user-guides/
    ├── DESKTOP_GUIDE.md              ← Desktop app manual (15 min)
    ├── WEBAPP_GUIDE.md               ← Web app manual (15 min)
    └── TRAINING_GUIDE.md             ← Model training guide (25 min)
```

**Total:** 6 documents | **Reading time:** ~2h 5min

---

## 🚀 Where to Start

| You are... | Start with | Time |
|------------|-----------|------|
| 🆕 New to the project | [HOW_IT_WORKS.md](HOW_IT_WORKS.md) | 30 min |
| 🇻🇳 Vietnamese user | [HUONG_DAN_SU_DUNG.md](HUONG_DAN_SU_DUNG.md) | 20 min |
| 💻 Want to use Desktop app | [user-guides/DESKTOP_GUIDE.md](user-guides/DESKTOP_GUIDE.md) | 15 min |
| 🌐 Want to use Web app | [user-guides/WEBAPP_GUIDE.md](user-guides/WEBAPP_GUIDE.md) | 15 min |
| 🎓 Want to train models | [user-guides/TRAINING_GUIDE.md](user-guides/TRAINING_GUIDE.md) | 25 min |
| 🤖 ML developer | [architecture/RANDOM_FOREST_ARCHITECTURE.md](architecture/RANDOM_FOREST_ARCHITECTURE.md) | 20 min |

---

## 📋 Document Details

### HOW_IT_WORKS.md 🔥 Start Here
- **Purpose:** Complete technical explanation of the detection system
- **Audience:** Everyone (beginners to experts)
- **Language:** Vietnamese with English technical terms
- **Covers:**
  - 3-stage hybrid architecture (Fast Screening → Dual Analysis → Ensemble)
  - 17 email features explained with examples
  - Random Forest model (200 trees, how voting works)
  - Heuristic rules (IF-THEN logic)
  - Ensemble voting (70% RF + 30% Heuristic)
  - Real phishing email analysis walkthrough

### HUONG_DAN_SU_DUNG.md 🇻🇳
- **Purpose:** Vietnamese user guide
- **Audience:** Vietnamese speakers
- **Covers:** Installation, usage, FAQ — all in Vietnamese

---

### architecture/RANDOM_FOREST_ARCHITECTURE.md
- **Purpose:** Deep dive into the Random Forest integration
- **Audience:** ML developers, engineers
- **Covers:**
  - Hyperparameter choices (200 trees, depth 15, sqrt features)
  - 3-stage hybrid pipeline design
  - Model training and evaluation process
  - Performance benchmarks (95.8% accuracy)
  - Feature importance analysis
  - System diagrams and data flow

---

### user-guides/DESKTOP_GUIDE.md
- **Purpose:** Desktop application manual
- **Platform:** PyQt6 GUI (Windows, macOS, Linux)
- **Covers:** Interface walkthrough, email analysis, file scanning, batch processing

### user-guides/WEBAPP_GUIDE.md
- **Purpose:** Web application manual
- **Platform:** Flask (browser-based)
- **Covers:** Web interface guide, API endpoints, integration examples

### user-guides/TRAINING_GUIDE.md
- **Purpose:** Complete model training guide
- **Covers:** Data preparation, CSV format, training via desktop app and CLI, troubleshooting

---

## 📈 Performance Quick Reference

| Metric | Value |
|--------|-------|
| **Accuracy** | 95.8% |
| **Speed (fast path)** | 0.3ms |
| **Speed (full pipeline)** | 3.2ms |
| **Throughput** | 3,340 emails/sec |
| **False Positive Rate** | 6% |
| **True Positive Rate** | 97% |
| **RF Trees** | 200 |
| **RF Max Depth** | 15 |

---

**Ready to start?** → [HOW_IT_WORKS.md](HOW_IT_WORKS.md)
