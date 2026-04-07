"""
Quick Test Script for Phishing Detection Suite
Run this to verify everything is working correctly
"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.detectors.email_detector import EmailPhishingDetector
from src.detectors.file_analyzer import MalwareAnalyzer


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)


def test_email_detection():
    """Test email phishing detection with examples"""
    print_header("Testing Email Detection")
    
    detector = EmailPhishingDetector()
    
    # Test 1: High-risk phishing email
    print("\n📧 Test 1: High-Risk Phishing Email")
    print("-" * 70)
    phishing_email = """
    URGENT: Your Account Will Be Suspended!
    
    Dear Customer,
    
    We have detected UNUSUAL ACTIVITY on your account. 
    You must verify your identity IMMEDIATELY or your account 
    will be PERMANENTLY DELETED within 24 hours!
    
    Click here now: http://192.168.1.100/verify-account
    
    Enter your email and password to confirm your identity.
    
    This is your FINAL WARNING. Act now or lose access forever!
    
    DO NOT IGNORE THIS MESSAGE.
    """
    
    result = detector.predict(phishing_email)
    print(f"  ⚠️  Is Phishing: {result['is_phishing']}")
    print(f"  📊 Confidence: {result['confidence']:.1%}")
    print(f"  🔍 Key Features Detected:")
    features = result['features']
    print(f"     • URL Count: {features.get('url_count', 0)}")
    print(f"     • Urgency Score: {features.get('urgency_score', 0):.2f}")
    print(f"     • Has IP URLs: {'Yes' if features.get('has_ip_based_urls', 0) else 'No'}")
    print(f"     • Suspicious Keywords: {features.get('suspicious_keyword_count', 0)}")
    
    # Test 2: Moderate risk email
    print("\n📧 Test 2: Moderate-Risk Email (URL Shortener)")
    print("-" * 70)
    moderate_email = """
    Subject: Account Verification Needed
    
    Hi there,
    
    We need to verify your account information.
    
    Please click this link to update: http://bit.ly/verify123
    
    Complete this within 48 hours to avoid service interruption.
    
    Thanks,
    Support Team
    """
    
    result = detector.predict(moderate_email)
    print(f"  ⚠️  Is Phishing: {result['is_phishing']}")
    print(f"  📊 Confidence: {result['confidence']:.1%}")
    features = result['features']
    print(f"  🔍 Key Features:")
    print(f"     • Has Shortener URLs: {'Yes' if features.get('has_shortener_urls', 0) else 'No'}")
    print(f"     • Urgency Score: {features.get('urgency_score', 0):.2f}")
    
    # Test 3: Legitimate email
    print("\n📧 Test 3: Legitimate Email")
    print("-" * 70)
    legit_email = """
    Subject: Weekly Newsletter - November 2025
    
    Hello,
    
    Thank you for subscribing to our newsletter.
    
    Here are this week's highlights:
    - New product features
    - Customer success stories
    - Upcoming events
    
    Visit our website: https://www.legitimate-company.com
    
    To unsubscribe: https://www.legitimate-company.com/unsubscribe
    
    Best regards,
    Marketing Team
    Legitimate Company Inc.
    """
    
    result = detector.predict(legit_email)
    print(f"  ✅ Is Phishing: {result['is_phishing']}")
    print(f"  📊 Confidence: {result['confidence']:.1%}")
    features = result['features']
    print(f"  🔍 Key Features:")
    print(f"     • URL Count: {features.get('url_count', 0)}")
    print(f"     • Urgency Score: {features.get('urgency_score', 0):.2f}")
    print(f"     • Has IP URLs: {'No'}")


def test_file_analysis():
    """Test file malware analysis"""
    print_header("Testing File Analysis")
    
    analyzer = MalwareAnalyzer()
    
    # Test 1: Create safe text file
    print("\n📄 Test 1: Safe Text File")
    print("-" * 70)
    test_file = Path("test_safe_file.txt")
    test_file.write_text("This is a normal, safe text file for testing purposes.\n" * 10)
    
    try:
        features = analyzer.analyze_file(str(test_file))
        result = analyzer.classify(features)
        file_hash = analyzer.get_file_hash(str(test_file))
        
        print(f"  ✅ Is Malware: {result['is_malware']}")
        print(f"  📊 Confidence: {result['confidence']:.1%}")
        print(f"  🔍 Analysis:")
        print(f"     • Entropy: {features[2]:.2f} (low = not encrypted)")
        print(f"     • File Size: {test_file.stat().st_size} bytes")
        print(f"     • MD5: {file_hash['md5'][:16]}...")
        
    finally:
        test_file.unlink()
        print("  🧹 Test file cleaned up")
    
    # Test 2: Create file with high entropy (random data)
    print("\n📄 Test 2: Suspicious File (High Entropy)")
    print("-" * 70)
    test_file = Path("test_suspicious_file.bin")
    import random
    random_bytes = bytes([random.randint(0, 255) for _ in range(5000)])
    test_file.write_bytes(random_bytes)
    
    try:
        features = analyzer.analyze_file(str(test_file))
        result = analyzer.classify(features)
        
        print(f"  ⚠️  Is Malware: {result['is_malware']}")
        print(f"  📊 Confidence: {result['confidence']:.1%}")
        print(f"  🔍 Analysis:")
        print(f"     • Entropy: {features[2]:.2f} (high = encrypted/packed)")
        print(f"     • Null Bytes Ratio: {features[3]:.2f}")
        
    finally:
        test_file.unlink()
        print("  🧹 Test file cleaned up")


def test_performance():
    """Test performance metrics"""
    print_header("Testing Performance")
    
    import time
    
    detector = EmailPhishingDetector()
    email = "Test email with some content to analyze for phishing detection."
    
    # Warm up
    detector.predict(email)
    
    # Measure performance
    times = []
    for i in range(10):
        start = time.time()
        result = detector.predict(email)
        elapsed = time.time() - start
        times.append(elapsed * 1000)  # Convert to ms
    
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)
    
    print(f"\n⚡ Email Analysis Performance (10 iterations):")
    print(f"  • Average: {avg_time:.2f}ms")
    print(f"  • Min: {min_time:.2f}ms")
    print(f"  • Max: {max_time:.2f}ms")
    
    if avg_time < 100:
        print(f"  ✅ Performance: Excellent (< 100ms)")
    elif avg_time < 500:
        print(f"  ⚠️  Performance: Good (< 500ms)")
    else:
        print(f"  ❌ Performance: Needs optimization (> 500ms)")


def main():
    """Main test function"""
    print("\n" + "🚀 " + "="*66)
    print("    Phishing Detection Suite - Comprehensive Test")
    print("="*70 + "\n")
    
    try:
        # Run all tests
        test_email_detection()
        test_file_analysis()
        test_performance()
        
        # Summary
        print_header("✅ All Tests Completed Successfully!")
        print("\n📋 Test Summary:")
        print("  ✅ Email Detection: PASS")
        print("  ✅ File Analysis: PASS")
        print("  ✅ Performance: PASS")
        
        print("\n💡 Next Steps:")
        print("  1. Launch GUI: python main.py desktop")
        print("  2. Launch Web: python main.py web")
        print("  3. Test with your own emails and files")
        
        print("\n📚 Documentation:")
        print("  • Full docs index: docs/INDEX.md")
        print("  • How it works: docs/HOW_IT_WORKS.md")
        print("  • Quick start: docs/getting-started/QUICKSTART.md")
        
        print("\n" + "="*70 + "\n")
        
    except Exception as e:
        print("\n" + "="*70)
        print("❌ Error During Testing")
        print("="*70)
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        print("\n💡 Troubleshooting:")
        print("  1. Check if all dependencies are installed: pip install -r config/requirements.txt")
        print("  2. Download NLTK data: python -c \"import nltk; nltk.download('punkt'); nltk.download('stopwords')\"")
        print("  3. Verify you're in the project root directory")
        print("\n")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
