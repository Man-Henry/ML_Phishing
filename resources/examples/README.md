# Example Emails for Testing

This folder contains sample emails for testing the Phishing Detection Suite.

## Files

### High Risk Phishing Examples

**1. phishing_high_risk.txt**
- IP-based URL (http://192.168.1.100/)
- Urgent threatening language
- Requests credentials
- Expected: 🚨 **High Risk** (60-80% confidence)

**2. phishing_scam.txt**
- Lottery scam
- Multiple urgency triggers
- Requests money and banking info
- Expected: 🚨 **Critical Risk** (80-100% confidence)

### Moderate Risk Examples

**3. phishing_moderate.txt**
- URL shortener (bit.ly)
- Mild urgency (48 hours)
- Vague sender
- Expected: ⚠️ **Moderate Risk** (40-60% confidence)

### Legitimate Examples

**4. legitimate_email.txt**
- Professional newsletter
- Clear company information
- Legitimate domain
- Unsubscribe option
- Expected: ✅ **Safe** (0-20% risk)

**5. legitimate_personal.txt**
- Personal correspondence
- No suspicious elements
- Expected: ✅ **Safe** (0-20% risk)

## How to Use

### In Desktop App:
1. Launch: `python main.py desktop`
2. Click "Email Detector" tab
3. Click "Load Example" or copy text from files
4. Click "Analyze Email"
5. Compare results with expected outcomes

### In Web App:
1. Start server: `python main.py web`
2. Open: http://localhost:5000/email-detector
3. Paste email content
4. Click "Analyze"

### Via Command Line:
```python
from src.detectors.email_detector import EmailPhishingDetector

detector = EmailPhishingDetector()

# Read example file
with open('resources/examples/phishing/phishing_high_risk.txt', 'r') as f:
    email = f.read()

# Analyze
result = detector.predict(email)
print(f"Is Phishing: {result['is_phishing']}")
print(f"Confidence: {result['confidence']:.1%}")
```

## Expected Feature Detection

### phishing_high_risk.txt should detect:
- ✓ IP-based URLs
- ✓ High urgency score (1.0)
- ✓ Suspicious keywords: "URGENT", "suspended", "immediately"
- ✓ Credential request patterns
- ✓ Threatening language

### phishing_scam.txt should detect:
- ✓ Extreme urgency
- ✓ Financial request
- ✓ Excessive capitalization
- ✓ Suspicious domain (.xyz)
- ✓ Lottery/prize scam patterns

### legitimate_email.txt should show:
- ✓ Low urgency score
- ✓ Legitimate domain
- ✓ Professional tone
- ✓ Clear contact information
- ✓ Unsubscribe option

## Testing Tips

1. **Compare Results**: Check if detection matches expected risk levels
2. **Review Features**: Look at specific features detected (URLs, keywords, etc.)
3. **Test Variations**: Modify examples to see how detection changes
4. **Real Emails**: Try with your own emails (remove personal info first)

## Creating Your Own Examples

To test specific patterns:

```
Subject: Your Test Subject

Email body with:
- URLs to test: http://example.com
- Keywords: urgent, verify, suspend
- Capitalization patterns
- Special characters
```

Save as .txt file and test in the app!

## Performance Benchmarks

Expected analysis times:
- Short emails (< 500 chars): < 10ms
- Medium emails (500-2000 chars): 10-50ms
- Long emails (> 2000 chars): 50-100ms

## Notes

- These examples are for educational testing only
- Do NOT use real phishing emails with active links
- Always remove personal information before testing
- Report real phishing to appropriate authorities

---

**Happy Testing! 🧪**
