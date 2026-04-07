# 🚀 Getting Started with the Web Application

## Quick Start (2 Minutes)

### 1. Install Flask
```powershell
python -m pip install flask werkzeug
```

### 2. Run the App
```powershell
python app.py
```

### 3. Open in Browser
```
http://localhost:5000
```

That's it! The web app should now be running.

---

## Complete Installation Guide

### Step 1: Install Dependencies
```powershell
# Navigate to project directory
cd c:\Users\Admin\DOANCHUYENNGANH\Model_Phishing

# Install all required packages
python -m pip install -r requirements.txt
```

### Step 2: Verify Installation
```powershell
python -c "import flask; print(f'Flask {flask.__version__} installed')"
```

Should output: `Flask 2.x.x installed`

### Step 3: Run the Application
```powershell
python app.py
```

You should see:
```
╔════════════════════════════════════════════════╗
║  Email Phishing & Malware Detection System    ║
║  Web Application                              ║
║                                               ║
║  Starting server...                           ║
║  Open: http://localhost:5000                 ║
╚════════════════════════════════════════════════╝
```

### Step 4: Access the Application
Open your browser and go to:
```
http://localhost:5000
```

---

## Features Available

### 🔍 Email Detector
- Analyze emails for phishing
- Check header authentication
- Get confidence scores
- Detailed feature breakdown

### 📁 File Analyzer
- Scan files for malware
- Calculate file hashes (MD5, SHA1, SHA256)
- Binary analysis
- Risk assessment

### 📚 Documentation
- About page
- Help & FAQ
- Security guidelines

---

## Usage Examples

### Example 1: Check a Suspicious Email
1. Go to **Email Detector**
2. Copy/paste email body:
   ```
   URGENT!!! Your PayPal account needs verification.
   Click here: http://bit.ly/paypal-verify
   Do NOT ignore this!
   ```
3. Click **Analyze Email**
4. Get results and recommendations

### Example 2: Scan a File
1. Go to **File Analyzer**
2. Click file input
3. Select a file
4. View analysis results including:
   - Threat level
   - File hashes
   - Binary analysis
   - Recommendations

---

## Stopping the Application

Press `Ctrl+C` in the terminal where the app is running.

---

## Troubleshooting

### Problem: "Flask not found"
```powershell
python -m pip install flask --upgrade
```

### Problem: "Port 5000 already in use"
The app is already running or another service is using port 5000.

**Solution 1:** Close other instances
```powershell
# Find process on port 5000
netstat -ano | findstr :5000

# Kill the process
taskkill /PID <PID> /F
```

**Solution 2:** Use different port
Edit `app.py` last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Problem: "Module not found"
```powershell
python -m pip install -r requirements.txt --upgrade
```

### Problem: NLTK data missing
```powershell
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
```

---

## Configuration

### Change Port
Edit `app.py` - last line:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Use port 8080 instead
```

### Disable Debug Mode (Production)
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

### Accept External Connections
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Already configured
```

Users on the same network can access: `http://<your-ip>:5000`

---

## File Structure

```
Model_Phishing/
├── app.py                           (Main Flask application)
├── requirements.txt                 (Python dependencies)
├── templates/                       (HTML pages)
│   ├── index.html                  (Home page)
│   ├── email_detector.html         (Email analysis page)
│   ├── file_analyzer.html          (File analysis page)
│   ├── about.html                  (About page)
│   ├── help.html                   (Help & FAQ)
│   ├── 404.html                    (Error pages)
│   └── 500.html
├── static/                          (CSS & JS)
│   └── style.css                   (Custom styling)
├── src/                             (ML modules)
│   ├── email_detector.py           (Email detection)
│   ├── file_analyzer.py            (File analysis)
│   └── model_trainer.py            (Model training)
└── uploads/                         (Temporary files)
```

---

## API Endpoints

### Email Analysis
**POST** `/api/analyze-email`

Request:
```json
{
    "email_content": "Your email body",
    "email_headers": {
        "From": "sender@example.com",
        "SPF-Result": "pass"
    }
}
```

Response:
```json
{
    "status": "success",
    "prediction": "PHISHING",
    "confidence": "65.0%",
    "features": {...},
    "recommendation": "Be cautious with this email"
}
```

### File Analysis
**POST** `/api/analyze-file`

Request: Form data with `file` field

Response:
```json
{
    "status": "success",
    "filename": "file.exe",
    "prediction": "BENIGN",
    "confidence": "95.0%",
    "hashes": {
        "md5": "...",
        "sha1": "...",
        "sha256": "..."
    },
    "features": {...}
}
```

---

## Performance Tips

1. **For many analyses:** Use the API directly with scripts
2. **For batch processing:** Create a processing script
3. **For shared use:** Keep server running on always-on machine

---

## Security Notes

- ✅ This application is for **defensive** security
- ✅ Uploads are **immediately deleted** after analysis
- ⚠️ Do not store sensitive data
- ⚠️ Use HTTPS in production
- ⚠️ Implement authentication for production use

---

## Next Steps

1. ✅ Start the app (`python app.py`)
2. ✅ Try email detection
3. ✅ Try file analysis
4. ✅ Read Help & FAQ for guidance
5. ✅ Integrate into your workflow

---

## Support

For issues:
1. Check Help & FAQ on the app
2. Review error messages
3. Check terminal output for details
4. Ensure all dependencies are installed

**Happy threat detection! 🛡️**
