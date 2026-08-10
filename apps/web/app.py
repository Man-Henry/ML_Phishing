"""
Flask Web Application for Email Phishing & Malware Detection
Main application file
"""

from flask import Flask, render_template, request, jsonify, send_file, session, redirect, url_for
from flask_session import Session
from google_auth_oauthlib.flow import Flow
from werkzeug.utils import secure_filename
import os
import sys
from pathlib import Path
import json
import hashlib
import logging
import threading

# Configure basic logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.detectors.email_detector import EmailPhishingDetector, EmailHeaderParser
from src.detectors.file_analyzer import MalwareAnalyzer
from src.detectors.hybrid_detector import HybridPhishingDetector
from src.integrations.gmail_client import GmailClient

# Initialize Flask app
app = Flask(__name__, 
            template_folder=str(Path(__file__).parent / 'templates'),
            static_folder=str(Path(__file__).parent / 'static'))

# Configuration
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max
ALLOWED_EXTENSIONS = {'exe', 'dll', 'bin', 'elf', 'zip', 'rar', 'pdf', 'doc', 'txt', 'docx'}

# Configure Flask-Session
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_FILE_DIR'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flask_session')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-prod')
Session(app)

# OAuth Configuration
CLIENT_SECRETS_FILE = os.path.join(Path(__file__).parent.parent.parent, "config", "credentials.json")
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
# IMPORTANT: To test on localhost, we need OAUTHLIB_INSECURE_TRANSPORT (ONLY FOR DEV)
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

# Create upload folder
Path(app.config['UPLOAD_FOLDER']).mkdir(exist_ok=True)

# Initialize detectors
email_detector = EmailPhishingDetector()
file_analyzer = MalwareAnalyzer()
hybrid_detector = HybridPhishingDetector()

def allowed_file(filename):
    """Check if file type is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ===================== EMAIL ROUTES =====================

@app.before_request
def log_request_info():
    """Log incoming request."""
    logger.info(f"Incoming Request: {request.method} {request.path} from {request.remote_addr}")

@app.route('/')
def index():
    """Home page."""
    return render_template('index.html')

@app.route('/email-detector')
def email_detector_page():
    """Email detector page."""
    return render_template('email_detector.html')

@app.route('/file-analyzer')
def file_analyzer_page():
    """File analyzer page."""
    return render_template('file_analyzer.html')

@app.route('/gmail-inbox')
def gmail_inbox_page():
    """Gmail Inbox Viewer."""
    return render_template('gmail_inbox.html')

@app.route('/gmail/login')
def gmail_login():
    if not os.path.exists(CLIENT_SECRETS_FILE):
        return jsonify({'error': 'Google Credentials file missing (config/credentials.json). Vui lòng tạo trên Google Cloud Console.'}), 500
    
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE, scopes=SCOPES,
        redirect_uri=url_for('gmail_callback', _external=True)
    )
    authorization_url, state = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent'
    )
    session['state'] = state
    return redirect(authorization_url)

@app.route('/gmail/callback')
def gmail_callback():
    state = session.get('state')
    
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE, scopes=SCOPES, state=state,
        redirect_uri=url_for('gmail_callback', _external=True)
    )
    
    authorization_response = request.url
    flow.fetch_token(authorization_response=authorization_response)
    
    credentials = flow.credentials
    session['credentials'] = {
        'token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'token_uri': credentials.token_uri,
        'client_id': credentials.client_id,
        'client_secret': credentials.client_secret,
        'scopes': credentials.scopes
    }
    
    return redirect(url_for('gmail_inbox_page'))

@app.route('/api/gmail/inbox', methods=['GET'])
def get_gmail_inbox():
    if 'credentials' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        page_token = request.args.get('pageToken')
        client = GmailClient(session['credentials'])
        
        new_creds = client._refresh_token_if_needed()
        if new_creds:
            session['credentials'] = new_creds
            
        inbox = client.get_inbox(max_results=20, page_token=page_token)
        return jsonify({'status': 'success', 'data': inbox}), 200
    except Exception as e:
        logger.error(f"Error fetching inbox: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/gmail/analyze/<message_id>', methods=['GET'])
def analyze_gmail_message(message_id):
    if 'credentials' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        client = GmailClient(session['credentials'])
        
        # 1. Fetch and Parse MIME
        msg_data = client.get_message(message_id)
        
        # 2. Analyze Email structure
        email_content = msg_data['body_text'] or msg_data['body_html']
        email_headers = msg_data['headers']
        email_pred = email_detector.predict(email_content, email_headers)
        
        # 3. Analyze URLs
        urls_analysis = []
        hybrid_score = 0.0
        
        if msg_data['urls']:
            for url in msg_data['urls']:
                try:
                    url_res = hybrid_detector.predict(url)
                    urls_analysis.append({
                        'url': url,
                        'is_phishing': url_res['is_phishing'],
                        'confidence': url_res['confidence']
                    })
                    if url_res['is_phishing']:
                        hybrid_score = max(hybrid_score, float(url_res['confidence']))
                except Exception as e:
                    logger.warning(f"Error checking URL {url}: {e}")
                    
        # 4. Decision Layer
        is_phishing = email_pred['is_phishing'] or (hybrid_score > 0.5)
        final_confidence = max(float(email_pred['confidence']), hybrid_score)
        
        reasons = email_pred.get('reasons', [])
        if hybrid_score > 0.5:
            reasons.append(f"Found malicious URLs with {hybrid_score*100:.1f}% confidence")
            
        result = {
            'status': 'success',
            'data': {
                'prediction': 'PHISHING' if is_phishing else 'LEGITIMATE',
                'confidence': float(final_confidence),
                'reasons': reasons,
                'email_headers': email_headers,
                'email_html': msg_data['body_html'], # Display purpose
                'email_text': msg_data['body_text'],
                'urls_analysis': urls_analysis,
                'recommendation': 'Quarantine this email immediately' if is_phishing else 'Appears to be legitimate'
            }
        }
        
        # Zero Data Retention
        logger.info(f"Analyzed message {message_id}. URLs found: {len(msg_data['urls'])}. Result: {result['data']['prediction']}")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error analyzing message {message_id}: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze-email', methods=['POST'])
def analyze_email():
    """Analyze email for phishing."""
    try:
        data = request.json
        
        if not data or 'email_content' not in data:
            return jsonify({'error': 'Email content required'}), 400
        
        email_content = data['email_content']
        email_headers = data.get('email_headers', {})
        
        # Make prediction (predict() accepts content string directly)
        prediction = email_detector.predict(email_content, email_headers)
        
        is_phishing = prediction['is_phishing']
        confidence = prediction['confidence']
        features = prediction['features']
        
        # Prepare response
        result = {
            'status': 'success',
            'data': {
                'prediction': 'PHISHING' if is_phishing else 'LEGITIMATE',
                'confidence': float(confidence),
                'reasons': prediction.get('reasons', []),
                'features': {
                    'spf_pass': int(features.get('spf_pass', 0)),
                    'dkim_pass': int(features.get('dkim_pass', 0)),
                    'dmarc_pass': int(features.get('dmarc_pass', 0)),
                    'url_count': int(features.get('url_count', 0)),
                    'has_shortener': int(features.get('has_shortener_urls', 0)),
                    'suspicious_keywords': int(features.get('suspicious_keyword_count', 0)),
                    'urgency_score': float(f'{features.get("urgency_score", 0):.2f}'),
                },
                'recommendation': 'Be cautious with this email' if is_phishing else 'Appears to be legitimate',
                'risk_level': prediction.get('risk_level', 'UNKNOWN')
            }
        }
        
        logger.info(f"Email analysis: {result['data']['prediction']} (Conf: {confidence:.2f})")
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in analyze_email: {e}")
        return jsonify({'error': str(e), 'status': 'error'}), 500

# ===================== FILE ROUTES =====================

@app.route('/api/analyze-file', methods=['POST'])
def analyze_file_api():
    """Analyze file for malware."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
            
        file.seek(0, os.SEEK_END)
        file_length = file.tell()
        file.seek(0)
        
        if file_length > app.config['MAX_CONTENT_LENGTH']:
            logger.warning(f"File {file.filename} exceeds size limit.")
            return jsonify({'error': 'File exceeds maximum allowed size (50MB)', 'status': 'error'}), 413
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Analyze file
            features = file_analyzer.analyze_file(filepath)
            hashes = file_analyzer.get_file_hash(filepath)
            
            # Make prediction (classify returns a dict)
            classification = file_analyzer.classify(features)
            is_malware = classification['is_malware']
            confidence = classification['confidence']
            
            # Prepare response
            result = {
                'status': 'success',
                'data': {
                    'filename': filename,
                    'prediction': 'MALICIOUS' if is_malware else 'BENIGN',
                    'confidence': float(confidence),
                    'reasons': classification.get('reasons', []),
                    'hashes': {
                        'md5': hashes['md5'],
                        'sha1': hashes['sha1'],
                        'sha256': hashes['sha256'],
                    },
                    'features': {
                        'entropy': float(f'{features[2]:.2f}'),
                        'has_pe_header': bool(features[3]),
                        'has_elf_header': bool(features[4]),
                        'suspicious_strings': int(features[6]),
                    },
                    'recommendation': 'Quarantine this file' if is_malware else 'File appears safe',
                    'risk_level': classification.get('risk_level', 'UNKNOWN')
                }
            }
            
            logger.info(f"File analysis: {filename} -> {result['data']['prediction']} (Conf: {confidence:.2f})")
            return jsonify(result), 200
        
        finally:
            # Clean up uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)
    
    except Exception as e:
        logger.error(f"Error in analyze_file: {e}")
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/api/hash-lookup', methods=['POST'])
def hash_lookup():
    """Lookup file hash (demonstration)."""
    try:
        data = request.json
        hash_value = data.get('hash', '')
        
        # This is a demonstration - in production, query VirusTotal API
        result = {
            'status': 'success',
            'hash': hash_value,
            'detections': 0,
            'status_message': 'Hash lookup would connect to VirusTotal API in production'
        }
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/api/train', methods=['POST'])
def train_models():
    """Trigger background training of models."""
    try:
        def background_train():
            logger.info("Background training started.")
            try:
                from src.ml.model_trainer import ModelTrainer
                # Placeholder for actual training logic which requires DatasetLoader and dataset paths
                # trainer = ModelTrainer()
                # trainer.train_email_model(...)
                logger.info("Background training placeholder completed successfully.")
            except Exception as e:
                logger.error(f"Background training failed: {e}")
            
        thread = threading.Thread(target=background_train)
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'status': 'success',
            'message': 'Model training started in background'
        }), 202
        
    except Exception as e:
        logger.error(f"Error starting training: {e}")
        return jsonify({'error': str(e), 'status': 'error'}), 500

# ===================== INFO ROUTES =====================

@app.route('/api/stats')
def get_stats():
    """Get system statistics."""
    return jsonify({
        'status': 'success',
        'email_features': 16,
        'file_features': 11,
        'models': ['Random Forest', 'Gradient Boosting', 'Heuristic'],
        'email_accuracy_range': '50-95%',
        'file_accuracy_range': '60-98%'
    })

@app.route('/about')
def about():
    """About page."""
    return render_template('about.html')

@app.route('/help')
def help_page():
    """Help page."""
    return render_template('help.html')

# ===================== ERROR HANDLERS =====================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors."""
    return render_template('500.html'), 500

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════╗
    ║  Email Phishing & Malware Detection System    ║
    ║  Web Application                              ║
    ║                                               ║
    ║  Starting server...                           ║
    ║  Open: http://localhost:5000                 ║
    ╚════════════════════════════════════════════════╝
    """)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
