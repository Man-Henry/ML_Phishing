"""
Email Phishing Detection Module

Analyzes email headers, content, and metadata to detect phishing attempts.
Features include:
- Header validation (SPF, DKIM, DMARC)
- URL and link analysis
- Sender reputation checking
- Content-based suspicion scoring
- Bilingual Phishing Detection (English + Vietnamese)
"""

import re
import html
import numpy as np
from typing import Dict, Tuple, Optional
from pathlib import Path
import joblib
import nltk
from nltk.tokenize import word_tokenize

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')


class EmailPhishingDetector:
    """Detects phishing emails using feature extraction and ML models."""
    
    # Class-level cache for models (singleton pattern)
    _model_cache: Optional[Dict] = None
    
    def __init__(self, model_dir: str = 'data/models'):
        # 1. SECURITY_ACCOUNT_KEYWORDS
        self.security_keywords = [
            'verify', 'confirm', 'urgent', 'action required', 'click here', 'update password', 
            'account locked', 'unauthorized access', 'suspicious activity', 'identity verification', 
            'limited time', 'security alert', 'xác minh', 'xác nhận', 'khẩn cấp', 'hành động ngay', 
            'nhấp vào đây', 'bấm vào đây', 'cập nhật mật khẩu', 'tài khoản bị khóa', 
            'truy cập trái phép', 'hoạt động bất thường', 'xác nhận danh tính', 'thời gian có hạn', 
            'cảnh báo bảo mật'
        ]
        
        # 2. MONEY_FINANCIAL_KEYWORDS
        self.money_keywords = [
            'invoice', 'payment', 'bank account', 'wire transfer', 'transfer', 'refund', 
            'transaction', 'prize', 'reward', 'tax', 'billing', 'overdue', 'chuyển khoản', 
            'tài khoản ngân hàng', 'trúng thưởng', 'nhận tiền', 'thanh toán', 'hóa đơn', 
            'cục thuế', 'nộp thuế', 'rút tiền', 'tiền thưởng', 'giao dịch', 'viện phí', 
            'chuyển tiền', 'số tài khoản'
        ]
        
        # 3. FAMILY_WORK_SOCIAL_ENGINEERING_KEYWORDS
        self.social_eng_keywords = [
            'accident', 'hospital', 'emergency', 'borrow money', 'loan', 'salary', 'contract', 
            'terminated', 'payroll', 'medical bill', 'tai nạn', 'cấp cứu', 'viện phí', 'mượn tiền', 
            'vay tiền', 'chuyển gấp', 'lương', 'hợp đồng', 'sa thải', 'bệnh viện', 'người thân', 
            'gia đình', 'cần tiền gấp', 'nhập viện'
        ]
        
        # Merge all into suspicious_keywords to keep feature count exactly the same (16 features total)
        self.suspicious_keywords = self.security_keywords + self.money_keywords + self.social_eng_keywords
        
        # 4. URGENCY_KEYWORDS
        self.urgency_keywords = [
            'urgent', 'immediately', 'as soon as possible', 'asap', 'time sensitive', 
            'action required', 'limited time', 'right away', 'final notice', 'khẩn cấp', 
            'ngay lập tức', 'càng sớm càng tốt', 'gấp', 'hành động ngay', 'thời gian có hạn', 
            'trong vòng 24 giờ', 'trong vòng 24h', 'ngay hôm nay', 'sắp hết hạn', 'lần cuối'
        ]
        
        # 5. FORM_LOGIN_KEYWORDS
        self.form_keywords = [
            'enter password', 'confirm account', 'verify account', 'log in', 'sign in', 
            'authentication', 'update account', 'reset password', 'nhập mật khẩu', 
            'xác nhận tài khoản', 'xác minh tài khoản', 'đăng nhập', 'đăng nhập ngay', 
            'liên kết đăng nhập', 'cập nhật tài khoản', 'xác thực tài khoản'
        ]
        
        self.phishing_patterns = {
            'url_shortener': r'(bit\.ly|tinyurl|goo\.gl|short\.link)',
            'ip_address': r'http://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}',
            'suspicious_domain': r'@[a-z0-9]*-[a-z0-9]*\.[a-z]+',
        }
        
        # Compile Regexes for performance and unicode boundary support
        self.suspicious_regex = self._compile_keyword_regex(self.suspicious_keywords)
        self.urgency_regex = self._compile_keyword_regex(self.urgency_keywords)
        self.form_regex = self._compile_keyword_regex(self.form_keywords)
        
        # Load ML model if available
        self.model_dir = Path(model_dir)
        self._load_models()
        
    def _normalize_text(self, text: str) -> str:
        """Process HTML, decode entities, and normalize whitespace/case for NLP matching."""
        if not text:
            return ""
        # Unescape HTML entities (e.g., &amp; -> &, &#39; -> ')
        text = html.unescape(text)
        # Remove HTML tags entirely
        text = re.sub(r'<[^>]+>', ' ', text)
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        # Casefold for robust case-insensitive matching (handles Unicode better than .lower())
        return text.strip().casefold()

    def _compile_keyword_regex(self, keywords: list) -> re.Pattern:
        """Compile regex safe with Unicode and longest match first."""
        # Sort by length descending to match longer phrases first (e.g. "xác nhận tài khoản" before "xác nhận")
        sorted_keywords = sorted(keywords, key=len, reverse=True)
        # Escape keywords
        escaped_keywords = [re.escape(kw) for kw in sorted_keywords]
        # Use negative lookbehind and lookahead for non-word characters to simulate boundaries
        # This correctly isolates words with Vietnamese accents, avoiding partial substring matches inside larger words
        pattern = r'(?<![\w])(?:' + '|'.join(escaped_keywords) + r')(?![\w])'
        return re.compile(pattern, re.IGNORECASE | re.UNICODE)

    def _count_unique_matches(self, text: str, pattern: re.Pattern) -> int:
        """Count unique matches in text to prevent ML weight skewing."""
        matches = pattern.findall(text)
        # Unique to prevent weighting spam keywords too heavily if repeated
        return len(set(m.casefold() for m in matches))
    
    def _load_models(self):
        """
        Load pre-trained Random Forest model and scaler.
        Uses class-level caching to avoid reloading models multiple times.
        """
        if EmailPhishingDetector._model_cache is not None:
            self.model = EmailPhishingDetector._model_cache.get('model')
            self.scaler = EmailPhishingDetector._model_cache.get('scaler')
            self.use_ml_model = self.model is not None and self.scaler is not None
            return
        
        model_path = self.model_dir / 'email_phishing_detector.pkl'
        scaler_path = self.model_dir / 'email_scaler.pkl'
        
        try:
            if model_path.exists() and scaler_path.exists():
                self.model = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
                self.use_ml_model = True
                
                EmailPhishingDetector._model_cache = {
                    'model': self.model,
                    'scaler': self.scaler
                }
                
                print(f"✓ Loaded optimized Random Forest email model from {model_path}")
            else:
                self.model = None
                self.scaler = None
                self.use_ml_model = False
                print(f"⚠ No pre-trained model found at {model_path}")
                print(f"  Using heuristic-based detection only.")
        except Exception as e:
            print(f"⚠ Error loading model: {e}")
            self.model = None
            self.scaler = None
            self.use_ml_model = False
    
    def extract_features(self, email_content: str, email_headers: Optional[Dict] = None) -> np.ndarray:
        """Extract features from email content and headers."""
        features_dict = self._extract_feature_dict(email_content, email_headers)
        return np.array(list(features_dict.values()), dtype=np.float32)
    
    def explain_matches(self, email_content: str) -> Dict[str, list]:
        """Optional helper to return dict of matched keywords for debugging UI."""
        norm_content = self._normalize_text(email_content)
        return {
            'suspicious': list(set(m.casefold() for m in self.suspicious_regex.findall(norm_content))),
            'urgency': list(set(m.casefold() for m in self.urgency_regex.findall(norm_content))),
            'forms_login': list(set(m.casefold() for m in self.form_regex.findall(norm_content)))
        }
    
    def _extract_feature_dict(self, email_content: str, email_headers: Optional[Dict] = None) -> Dict:
        """Extract EXACT 16 features as expected by the existing ML model."""
        features = {}
        
        # Header-based features (4 features)
        if email_headers:
            features['spf_pass'] = self._check_spf(email_headers)
            features['dkim_pass'] = self._check_dkim(email_headers)
            features['dmarc_pass'] = self._check_dmarc(email_headers)
            features['sender_domain_age'] = self._get_domain_age(email_headers.get('From', ''))
        else:
            features['spf_pass'] = 0
            features['dkim_pass'] = 0
            features['dmarc_pass'] = 0
            features['sender_domain_age'] = 0
            
        # Normalize content for robust NLP matching
        norm_content = self._normalize_text(email_content)
        
        # Content-based features (9 features)
        features['url_count'] = self._count_urls(email_content)
        features['has_shortener_urls'] = self._has_suspicious_urls(email_content)
        features['has_ip_based_urls'] = self._has_ip_urls(email_content)
        features['suspicious_keyword_count'] = self._count_unique_matches(norm_content, self.suspicious_regex)
        features['urgency_score'] = self._calculate_urgency_score(norm_content)
        
        # These retain original content to properly capture caps and HTML logic
        features['capitalization_ratio'] = self._get_capitalization_ratio(email_content)
        features['special_char_ratio'] = self._get_special_char_ratio(email_content)
        features['html_tag_count'] = email_content.count('<') + email_content.count('>')
        
        features['has_email_form'] = 1 if self._count_unique_matches(norm_content, self.form_regex) > 0 else 0
        
        # Text analysis features (3 features)
        features['avg_word_length'] = self._get_avg_word_length(norm_content)
        features['unique_word_ratio'] = self._get_unique_word_ratio(norm_content)
        features['has_urgency_words'] = 1 if self._count_unique_matches(norm_content, self.urgency_regex) > 0 else 0
        
        return features
    
    def _check_spf(self, headers: Dict) -> int:
        return 1 if headers.get('SPF-Result') == 'pass' else 0
    
    def _check_dkim(self, headers: Dict) -> int:
        return 1 if headers.get('DKIM-Signature') else 0
    
    def _check_dmarc(self, headers: Dict) -> int:
        return 1 if headers.get('DMARC-Result') == 'pass' else 0
    
    def _get_domain_age(self, sender: str) -> int:
        match = re.search(r'@([a-zA-Z0-9.-]+)', sender)
        if not match:
            return 0
        return 5
    
    def _count_urls(self, content: str) -> int:
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return len(re.findall(url_pattern, content))
    
    def _has_suspicious_urls(self, content: str) -> int:
        return 1 if re.search(self.phishing_patterns['url_shortener'], content) else 0
    
    def _has_ip_urls(self, content: str) -> int:
        return 1 if re.search(self.phishing_patterns['ip_address'], content) else 0
    
    def _calculate_urgency_score(self, norm_content: str) -> float:
        """Calculate urgency level (0-1)."""
        exclamation_count = norm_content.count('!')
        keyword_count = self._count_unique_matches(norm_content, self.urgency_regex)
        return min(1.0, (exclamation_count + keyword_count * 2) / 10.0)
    
    def _get_capitalization_ratio(self, content: str) -> float:
        if len(content) == 0:
            return 0
        capitals = sum(1 for c in content if c.isupper())
        return capitals / len(content)
    
    def _get_special_char_ratio(self, content: str) -> float:
        if len(content) == 0:
            return 0
        special = sum(1 for c in content if not c.isalnum() and not c.isspace())
        return special / len(content)
    
    def _get_avg_word_length(self, content: str) -> float:
        words = word_tokenize(content)
        if len(words) == 0:
            return 0
        return np.mean([len(word) for word in words if word.isalnum()])
    
    def _get_unique_word_ratio(self, content: str) -> float:
        words = [w.lower() for w in word_tokenize(content) if w.isalnum()]
        if len(words) == 0:
            return 0
        return len(set(words)) / len(words)
    
    def predict(self, email_content: str, email_headers: Optional[Dict] = None, model=None) -> Dict:
        features_dict = self._extract_feature_dict(email_content, email_headers)
        features = np.array(list(features_dict.values()), dtype=np.float32)
        
        active_model = model if model is not None else (self.model if self.use_ml_model else None)
        
        if active_model is not None:
            features_scaled = self.scaler.transform(features.reshape(1, -1))
            prediction = int(active_model.predict(features_scaled)[0])
            proba = active_model.predict_proba(features_scaled)[0]
            confidence = float(proba[1])
        else:
            score = self._heuristic_score(features)
            prediction = 1 if score > 0.5 else 0
            confidence = float(score)
        
        return {
            'is_phishing': bool(prediction),
            'confidence': confidence,
            'features': features_dict,
            'matches': self.explain_matches(email_content)
        }
    
    def predict_from_features(self, features: np.ndarray, model=None) -> Tuple[int, float]:
        if model is not None:
            return model.predict(features.reshape(1, -1))[0], \
                   model.predict_proba(features.reshape(1, -1))[0].max()
        else:
            score = self._heuristic_score(features)
            prediction = 1 if score > 0.5 else 0
            return prediction, score
    
    def _heuristic_score(self, features: np.ndarray) -> float:
        score = 0.0
        # Failed authentication (high weight)
        if features[0] == 0: score += 0.15
        if features[1] == 0: score += 0.15
        if features[2] == 0: score += 0.15
        # URL features
        if features[5] == 1: score += 0.15
        if features[6] == 1: score += 0.20
        # Content features
        if features[8] > 0.5: score += 0.15
        if features[9] > 0.3: score += 0.10
        if features[10] > 0.15: score += 0.10
        if features[12] == 1: score += 0.20
        return max(0.0, min(1.0, score))


class EmailHeaderParser:
    """Parses and validates email headers."""
    @staticmethod
    def parse_headers(header_string: str) -> Dict:
        headers = {}
        for line in header_string.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                headers[key.strip()] = value.strip()
        return headers
    
    @staticmethod
    def extract_sender_domain(sender_email: str) -> str:
        match = re.search(r'@([a-zA-Z0-9.-]+)', sender_email)
        return match.group(1) if match else ''
    
    @staticmethod
    def validate_sender_domain(sender_domain: str, from_header: str) -> bool:
        return sender_domain.lower() in from_header.lower()
