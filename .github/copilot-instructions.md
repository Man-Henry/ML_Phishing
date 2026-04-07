# Email Phishing Detection & Malware Analysis ML Project

## Project Type
Python-based Machine Learning project for cybersecurity education and defense.

## Objectives
- Build ML models to detect phishing emails and malware files
- Hybrid detection: Random Forest + Heuristic rules + Ensemble voting
- Desktop (PyQt6) and Web (Flask) interfaces
- Extract and engineer security-relevant features
- Evaluate and optimize model performance

## Key Technologies
- Python 3.9+
- scikit-learn (Random Forest, Gradient Boosting)
- pandas / NumPy (Data processing)
- NLTK (NLP for email analysis)
- PyQt6 (Desktop GUI)
- Flask (Web application)

## Project Structure
- `src/` - Core ML detectors and training pipeline
- `apps/` - Desktop (PyQt6) and Web (Flask) applications
- `data/` - Trained models (.pkl) and training datasets
- `dev/` - Scripts, tests, and build tools
- `docs/` - Full documentation (see docs/INDEX.md)
- `config/` - Requirements and configuration
- `resources/` - Images, icons, example emails
- `deployment/` - Launchers and PyInstaller configs
- `main.py` - Unified CLI entry point

## Security Guidelines
- This is a DEFENSIVE security project
- Models are trained to DETECT threats, not create them
- Always use authorized, legitimate datasets
- Follow ethical guidelines for security research
