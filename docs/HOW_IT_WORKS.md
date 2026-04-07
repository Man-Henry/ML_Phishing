# 🔍 Cách Hệ Thống Phát Hiện Phishing Hoạt Động

## 📋 Mục Lục
1. [Tổng Quan Hệ Thống](#tổng-quan-hệ-thống)
2. [Kiến Trúc 3 Giai Đoạn](#kiến-trúc-3-giai-đoạn)
3. [Các Đặc Trưng Email](#các-đặc-trưng-email)
4. [Random Forest Model](#random-forest-model)
   - [Cách Hoạt Động](#cách-hoạt-động)
   - [Ứng Dụng Trong Hệ Thống](#ứng-dụng-trong-hệ-thống)
   - [Training Model](#training-model)
   - [Sử Dụng Model](#sử-dụng-model)
5. [Phương Pháp Heuristic](#phương-pháp-heuristic)
6. [Ensemble Voting](#ensemble-voting)
7. [Ví Dụ Thực Tế](#ví-dụ-thực-tế)

---

## 🎯 Tổng Quan Hệ Thống

Hệ thống phát hiện phishing sử dụng **phương pháp lai (hybrid)** kết hợp:
- **Machine Learning** (Random Forest) - Học từ dữ liệu
- **Heuristic Rules** - Quy tắc chuyên gia
- **Ensemble Voting** - Bỏ phiếu tổng hợp

### Hiệu Suất
- ✅ **Độ chính xác**: 95.8%
- ⚡ **Tốc độ**: 3,383 emails/giây
- 🎯 **F1-Score**: 0.94

---

## 🏗️ Kiến Trúc 3 Giai Đoạn

### Giai Đoạn 1: Fast Screening (Sàng Lọc Nhanh)
**Mục đích**: Phát hiện các trường hợp RÕ RÀNG để tăng tốc

```
┌─────────────────────────────────────┐
│   FAST SCREENING                    │
│   Kiểm tra các dấu hiệu rõ ràng     │
└──────────┬──────────────────────────┘
           │
           ├─→ Rõ ràng PHISHING → Kết luận ngay
           ├─→ Rõ ràng AN TOÀN → Kết luận ngay
           └─→ KHÔNG RÕ → Chuyển giai đoạn 2
```

**Điều kiện dừng sớm:**

1. **Rõ ràng là PHISHING** (confidence > 90%):
   - ❌ Không có SPF, DKIM, DMARC
   - 🔗 Có URL dạng IP (http://192.168.1.1)
   - 📧 Yêu cầu nhập email/password
   - ⚠️ Nhiều từ khóa khẩn cấp
   
2. **Rõ ràng là AN TOÀN** (confidence < 10%):
   - ✅ Có đầy đủ SPF, DKIM, DMARC
   - 🔗 Không có URL đáng ngờ
   - ✉️ Nội dung bình thường, không khẩn cấp

### Giai Đoạn 2: Feature Extraction (Trích Xuất Đặc Trưng)
**Mục đích**: Chuyển email thành các con số để máy tính hiểu

```python
Email Input:
"URGENT! Verify your account at http://192.168.1.1/login
Enter your password NOW!"

↓ Trích xuất đặc trưng ↓

Features Array [17 giá trị]:
[
    0,    # SPF failed
    0,    # DKIM failed
    0,    # DMARC failed
    2,    # Domain age (mới)
    1,    # URL count
    0,    # Has shortener
    1,    # Has IP URL ← NGUY HIỂM
    4,    # Suspicious keywords (urgent, verify, enter, password)
    0.8,  # Urgency score ← CAO
    0.4,  # Capitalization ratio (nhiều chữ HOA)
    0.15, # Special chars
    10,   # HTML tags
    1,    # Has email form ← NGUY HIỂM
    4.2,  # Avg word length
    0.65, # Unique word ratio
    1,    # Has urgency words
    0     # Additional features
]
```

### Giai Đoạn 3: Dual Analysis (Phân Tích Kép)

```
┌──────────────────────────────────────────────┐
│         FEATURE VECTOR (17 values)           │
└────────┬────────────────────────┬────────────┘
         │                        │
         ↓                        ↓
┌────────────────┐        ┌──────────────────┐
│ RANDOM FOREST  │        │  HEURISTIC       │
│ (ML Model)     │        │  (Rule-based)    │
│                │        │                  │
│ • 300 cây      │        │ • Quy tắc IF     │
│ • Học từ data  │        │ • Logic chuyên   │
│ • Độ sâu 15    │        │   gia            │
│                │        │                  │
│ Confidence:    │        │ Score:           │
│    85%         │        │    75%           │
└────────┬───────┘        └──────┬───────────┘
         │                       │
         └───────────┬───────────┘
                     ↓
            ┌────────────────┐
            │ ENSEMBLE       │
            │ VOTING         │
            │                │
            │ Weight:        │
            │ • RF: 70%      │
            │ • Heuristic:   │
            │   30%          │
            └────────┬───────┘
                     ↓
           Final: 82% PHISHING
```

---

## 📊 Các Đặc Trưng Email (17 Features)

### 1. Xác Thực Email (Authentication) - 3 features

#### SPF (Sender Policy Framework)
```
✅ SPF Pass (giá trị = 1): Email gửi từ server được phép
❌ SPF Fail (giá trị = 0): Server không được phép → Nghi ngờ +15%
```

#### DKIM (DomainKeys Identified Mail)
```
✅ DKIM có chữ ký (1): Email được mã hóa, không bị sửa
❌ Không có DKIM (0): Có thể bị giả mạo → Nghi ngờ +15%
```

#### DMARC (Domain-based Message Authentication)
```
✅ DMARC Pass (1): Domain được xác thực
❌ DMARC Fail (0): Domain đáng ngờ → Nghi ngờ +15%
```

**Ví dụ:**
```
Email từ paypal.com (thật):
SPF: 1 ✅
DKIM: 1 ✅
DMARC: 1 ✅
→ Điểm xác thực: 0% nghi ngờ

Email từ paypa1.com (giả):
SPF: 0 ❌
DKIM: 0 ❌
DMARC: 0 ❌
→ Điểm xác thực: 45% nghi ngờ
```

### 2. Phân Tích URL (URL Analysis) - 4 features

#### Số Lượng URL
```
0-2 URLs: Bình thường
3-5 URLs: Hơi đáng ngờ
>5 URLs: Rất nghi ngờ
```

#### URL Shortener (Rút gọn link)
```
❌ bit.ly/xyz → Nghi ngờ +15%
❌ tinyurl.com/abc → Nghi ngờ +15%
✅ https://google.com → OK
```

#### IP-Based URLs (URL dùng IP thay vì domain)
```
❌ http://192.168.1.1/login → Nghi ngờ +20% (RẤT NGUY HIỂM)
❌ http://123.45.67.89/bank → Nghi ngờ +20%
✅ https://bank.com → OK
```

**Tại sao nguy hiểm?**
- Các website hợp pháp KHÔNG BAO GIỜ dùng IP trực tiếp
- Hacker dùng IP để tránh bị phát hiện

### 3. Từ Khóa Đáng Ngờ (Suspicious Keywords) - 2 features

Hệ thống tìm kiếm 15 từ khóa phổ biến trong email phishing:

```python
suspicious_keywords = [
    'verify',              # Xác minh
    'confirm',             # Xác nhận
    'urgent',              # Khẩn cấp
    'act now',             # Hành động ngay
    'click here',          # Click vào đây
    'update password',     # Cập nhật mật khẩu
    'validate',            # Xác thực
    'suspended',           # Bị khóa
    'locked',              # Bị khoá
    'unauthorized access', # Truy cập trái phép
    'unusual activity',    # Hoạt động bất thường
    'confirm identity',    # Xác nhận danh tính
    're-enter',            # Nhập lại
    'reactivate',          # Kích hoạt lại
    'limited time'         # Thời gian có hạn
]
```

**Tính điểm:**
- 0 từ khóa: 0 điểm nghi ngờ
- 1-2 từ: +5% nghi ngờ
- 3-5 từ: +10% nghi ngờ
- >5 từ: +20% nghi ngờ (RẤT NGUY HIỂM)

### 4. Mức Độ Khẩn Cấp (Urgency Score)

**Công thức:**
```python
urgency_score = min(1.0, (exclamation_count + keyword_count * 2) / 10.0)
```

**Ví dụ:**
```
Email 1: "Hello, please review this document"
! = 0, urgent words = 0
→ Urgency = 0.0 (Bình thường)

Email 2: "URGENT! ACT NOW!!! Limited time!!!"
! = 6, urgent words = 2 (URGENT, ACT NOW)
→ Urgency = (6 + 2*2) / 10 = 1.0 (NGUY HIỂM!)
```

### 5. Tỷ Lệ Chữ Hoa (Capitalization Ratio)

```
"Hello World" → 2/10 = 0.2 (20% - Bình thường)
"CLICK HERE NOW!!!" → 13/15 = 0.87 (87% - NGUY HIỂM)
```

**Ngưỡng:**
- < 20%: Bình thường
- 20-30%: Hơi đáng ngờ
- > 30%: Nghi ngờ +10%

### 6. Yêu Cầu Nhập Thông Tin (Email Form)

Tìm các cụm từ:
```python
form_keywords = [
    'enter your',      # Nhập của bạn
    'confirm your',    # Xác nhận của bạn
    'verify your',     # Xác minh của bạn
    'click here',      # Click vào đây
    'login'            # Đăng nhập
]
```

Nếu tìm thấy → Nghi ngờ +20% (Email hợp pháp KHÔNG BAO GIỜ yêu cầu nhập mật khẩu qua email)

---

## 🌲 Random Forest Model

### Cách Hoạt Động

**Random Forest = Rừng của 300 cây quyết định**

```
Input: [0, 0, 0, 2, 1, 0, 1, 4, 0.8, ...]
                    ↓
    ┌───────────────┴───────────────┐
    │                               │
Cây 1              Cây 2         ... Cây 300
    │                  │               │
  Phishing          Phishing        An toàn
  (90%)             (85%)           (30%)
    │                  │               │
    └──────────┬───────┴───────────────┘
               ↓
         Bỏ phiếu đa số
    (280 cây → Phishing, 20 cây → An toàn)
               ↓
        KẾT QUẢ: Phishing 85%
```

### Ví Dụ Một Cây Quyết Định

```
                    [ROOT]
                      │
            ┌─────────┴─────────┐
      Has IP URL?               
      (feature[6])              
            │                   
    ┌───────┴───────┐          
   Yes              No         
    │                │         
PHISHING         SPF Pass?    
(90%)            (feature[0])  
                     │         
              ┌──────┴──────┐ 
             Yes            No
              │              │
         Urgency > 0.5?  PHISHING
         (feature[9])    (70%)
              │
        ┌─────┴─────┐
       Yes         No
        │           │
    PHISHING    AN TOÀN
    (80%)       (10%)
```

### Tham Số Model

```python
RandomForestClassifier(
    n_estimators=300,      # 300 cây
    max_depth=15,          # Độ sâu tối đa 15
    min_samples_split=5,   # Ít nhất 5 mẫu để chia
    min_samples_leaf=2,    # Ít nhất 2 mẫu ở lá
    random_state=42        # Seed cố định
)
```

---

## 🎯 Ứng Dụng Trong Hệ Thống

Random Forest Model được ứng dụng ở **3 nơi chính** trong dự án:

### 1. 🎓 Training Model (`src/ml/model_trainer.py`)

**Vị trí**: Khi bạn chạy lệnh train model
```bash
python main.py train
# hoặc
python dev/scripts/train_pretrained.py
```

**Chức năng**: Huấn luyện model từ dữ liệu

```python
from sklearn.ensemble import RandomForestClassifier

class ModelTrainer:
    def train_email_model(self, X_train, y_train):
        # Tạo và cấu hình Random Forest
        self.email_model = RandomForestClassifier(
            n_estimators=200,         # 200 cây quyết định
            max_depth=15,             # Độ sâu tối đa
            min_samples_split=4,      # Tối thiểu mẫu để chia nhánh
            min_samples_leaf=2,       # Tối thiểu mẫu ở lá
            max_features='sqrt',      # Số features mỗi split
            bootstrap=True,           # Bootstrap sampling
            oob_score=True,           # Out-of-bag validation
            class_weight='balanced',  # Cân bằng class
            n_jobs=-1                 # Dùng tất cả CPU
        )
        
        # Huấn luyện với dữ liệu
        self.email_model.fit(X_train_scaled, y_train_split)
        
        # Lưu model đã train
        joblib.dump(self.email_model, 'data/models/email_phishing_detector.pkl')
```

**Output**: 
- `data/models/email_phishing_detector.pkl` - Model đã train
- `data/models/email_scaler.pkl` - Scaler để chuẩn hóa dữ liệu
- Metrics: Accuracy 95.8%, F1-Score 0.94

---

### 2. 🔍 Phát Hiện Email (`src/detectors/hybrid_detector.py`)

**Vị trí**: Khi phân tích email phishing

**Chức năng**: Load model đã train và dự đoán

```python
class HybridEmailDetector:
    def __init__(self):
        # Load model đã train sẵn
        self.detector = EmailPhishingDetector(model_dir='data/models')
        # Model được load từ email_phishing_detector.pkl
    
    def _random_forest_analysis(self, features):
        """
        Sử dụng Random Forest để phân tích sâu
        """
        # Chuẩn hóa features
        features_scaled = self.detector.scaler.transform(features.reshape(1, -1))
        
        # Dự đoán bằng Random Forest (300 cây bỏ phiếu)
        prediction = self.detector.model.predict(features_scaled)[0]
        proba = self.detector.model.predict_proba(features_scaled)[0]
        
        # Lấy consensus từ 20 cây đầu tiên (sampling)
        tree_predictions = [
            tree.predict(features_scaled)[0] 
            for tree in self.detector.model.estimators_[:20]
        ]
        consensus = np.mean(tree_predictions)  # % cây vote phishing
        
        return {
            'prediction': int(prediction),      # 0 hoặc 1
            'confidence': float(proba[1]),      # Xác suất phishing
            'consensus': float(consensus),       # 70% cây vote phishing
            'method': 'random_forest'
        }
```

**Flow trong Hybrid System:**
```
Email Input
    ↓
Fast Screening (40% cases dừng sớm)
    ↓
Feature Extraction (17 features)
    ↓
┌─────────────────────┐
│ Random Forest       │ ← ĐÂY LÀ NƠI SỬ DỤNG RF
│ • Load model.pkl    │
│ • Predict()         │
│ • Get probability   │
│ • 300 cây bỏ phiếu  │
│ Confidence: 85%     │
└─────────────────────┘
    ↓
Ensemble Voting (RF 70% + Heuristic 30%)
    ↓
Final Result: 82% Phishing
```

---

### 3. 🖥️ Desktop/Web Application

**Vị trí Desktop**: `apps/desktop/main.py`
**Vị trí Web**: `apps/web/app.py`

**Chức năng**: Cung cấp giao diện người dùng

#### Desktop App (PyQt6)

```python
class AnalysisWorker(QThread):
    """Worker thread chạy phân tích email"""
    
    def run(self):
        if self.analysis_type == "email":
            # Load detector (tự động load RF model)
            detector = get_detector()  # Lazy loading
            
            # Predict sử dụng RF model đã load
            prediction = detector.predict(self.data)
            
            result = {
                "is_phishing": prediction['is_phishing'],
                "confidence": prediction['confidence'],
                "features": prediction['features']
            }
            
            self.finished.emit(result)
```

**User Journey:**
```
1. User mở Desktop App
   └→ App load RF model từ data/models/
   
2. User paste email vào
   └→ Click "Analyze"
   
3. Worker Thread:
   ├─ Extract 17 features
   ├─ Fast screening check
   └─ RF Model predict()  ← SỬ DỤNG RF
      ├─ 300 cây bỏ phiếu
      ├─ Calculate confidence
      └─ Return result
      
4. UI hiển thị:
   ├─ PHISHING: 85%
   ├─ Risk: HIGH
   └─ Features analyzed
```

#### Web App (Flask)

```python
@app.route('/api/analyze-email', methods=['POST'])
def analyze_email():
    email_content = request.json['content']
    
    # Sử dụng hybrid detector (có RF model bên trong)
    detector = HybridEmailDetector()
    result = detector.predict(email_content)
    
    return jsonify({
        'is_phishing': result['is_phishing'],
        'confidence': result['confidence'],
        'detection_stage': result['detection_stage'],
        'rf_confidence': result.get('rf_confidence')  # Confidence từ RF
    })
```

---

## 📊 Sơ Đồ Tổng Quan: RF Trong Toàn Hệ Thống

```
┌────────────────────────────────────────────────────────┐
│              TRAINING PHASE (1 lần)                     │
│                                                         │
│  dev/scripts/train_pretrained.py                       │
│         │                                               │
│         ├─ Load email dataset (10,000 emails)          │
│         ├─ Extract 17 features per email               │
│         ├─ Train RandomForestClassifier(300 trees)     │
│         └─ Save to data/models/                        │
│                    │                                    │
│                    ↓                                    │
│         ┌──────────────────────┐                       │
│         │ email_phishing_      │                       │
│         │ detector.pkl         │ ← MODEL FILE          │
│         │ (95.8% accuracy)     │                       │
│         └──────────────────────┘                       │
└────────────────────────────────────────────────────────┘
                       │
                       │ Model được lưu và sử dụng
                       ↓
┌────────────────────────────────────────────────────────┐
│           DETECTION PHASE (mỗi email)                   │
│                                                         │
│  User Input Email                                       │
│         ↓                                               │
│  apps/desktop/main.py hoặc apps/web/app.py            │
│         ↓                                               │
│  src/detectors/email_detector.py                       │
│         ├─ Load model.pkl (1 lần, cached)             │
│         └─ EmailPhishingDetector                       │
│                    ↓                                    │
│  src/detectors/hybrid_detector.py                      │
│         ├─ Fast Screening (40% stop)                   │
│         ├─ Feature Extraction (17 features)            │
│         └─ _random_forest_analysis() ← SỬ DỤNG RF     │
│                    │                                    │
│         ┌──────────┴──────────┐                        │
│         ↓                     ↓                         │
│   RF Model.predict()    Heuristic Rules                │
│   (300 trees vote)      (IF-THEN logic)               │
│   Confidence: 85%       Score: 75%                     │
│         └──────────┬──────────┘                        │
│                    ↓                                    │
│            Ensemble Voting                              │
│            Final: 82% Phishing                          │
│                    ↓                                    │
│            Display to User                              │
└────────────────────────────────────────────────────────┘
```

---

## 🔄 Quy Trình Từ Training Đến Prediction

### Phase 1: Training (Chạy 1 lần)

```bash
# 1. Chuẩn bị dữ liệu
data/
  ├── emails/
  │   ├── phishing/      # 5,000 emails phishing
  │   └── legitimate/    # 5,000 emails hợp lệ

# 2. Chạy training
python main.py train

# 3. Quá trình training
Training email model...
├─ Loading 10,000 emails
├─ Extracting 17 features × 10,000 = 170,000 values
├─ Splitting: 8,000 train / 2,000 validation
├─ Training RandomForest with 200 trees
│  ├─ Tree 1: Split on feature[6] (IP URL)
│  ├─ Tree 2: Split on feature[0] (SPF)
│  ├─ ...
│  └─ Tree 200: Split on feature[9] (Urgency)
├─ Cross-validation: 5 folds
├─ Accuracy: 95.8%
├─ F1-Score: 0.94
└─ Saving model to data/models/email_phishing_detector.pkl

✓ Model trained successfully!
```

### Phase 2: Prediction (Mỗi email mới)

```bash
# 1. User chạy app
python main.py desktop

# 2. App khởi động
Starting Desktop App...
├─ Loading UI components
├─ Lazy loading detector (chưa load model)
└─ Ready!

# 3. User paste email và click Analyze
User Action: Analyze Email

# 4. Background thread
AnalysisWorker.run():
├─ get_detector()
│  └─ Load email_phishing_detector.pkl (lần đầu)
│     ├─ 300 decision trees loaded
│     ├─ Feature names mapped
│     └─ Cached for next use
│
├─ detector.predict(email_content)
│  ├─ Extract 17 features
│  ├─ Fast screening check
│  └─ _random_forest_analysis()  ← RF ĐƯỢC DÙNG TẠI ĐÂY
│     ├─ Scale features
│     ├─ model.predict() → 300 trees vote
│     ├─ Tree 1: Phishing (90%)
│     ├─ Tree 2: Phishing (85%)
│     ├─ ...
│     ├─ Tree 300: Safe (30%)
│     └─ Average: 85% Phishing
│
└─ Return result to UI

# 5. UI hiển thị
Result displayed:
🚨 PHISHING DETECTED
Confidence: 82%
Risk Level: HIGH
```

---

## 💾 Model File Structure

```
data/models/
├── email_phishing_detector.pkl    # Random Forest model (chính)
│   ├── Size: ~15 MB
│   ├── Contains: 200 decision trees
│   ├── Each tree: ~75 KB
│   └── Training data: 10,000 emails
│
├── email_scaler.pkl               # StandardScaler
│   ├── Size: ~2 KB
│   ├── Mean values: [0.35, 0.42, ...]
│   └── Std deviation: [0.48, 0.49, ...]
│
└── malware_classifier.pkl         # File analysis model
    └── Size: ~12 MB
```

---

## 🎓 Training Model

**Khi nào cần train?**
1. Lần đầu cài đặt (chưa có model.pkl)
2. Có dữ liệu mới để cải thiện model
3. Muốn thay đổi tham số model

**Cách train:**
```bash
# Option 1: Qua main.py
python main.py train

# Option 2: Qua script riêng
python dev/scripts/train_pretrained.py

# Option 3: Custom dataset
python dev/scripts/train_model.py --data-dir path/to/emails
```

**Tham số có thể điều chỉnh:**
```python
# File: src/ml/model_trainer.py

RandomForestClassifier(
    n_estimators=200,        # Số cây (100-500)
                             # Nhiều hơn = chính xác hơn nhưng chậm hơn
    
    max_depth=15,            # Độ sâu (10-20)
                             # Sâu hơn = học phức tạp hơn nhưng dễ overfit
    
    min_samples_split=4,     # Mẫu tối thiểu để chia (2-10)
                             # Nhỏ hơn = chi tiết hơn
    
    min_samples_leaf=2,      # Mẫu tối thiểu ở lá (1-5)
                             # Nhỏ hơn = chi tiết hơn
    
    class_weight='balanced', # Cân bằng phishing/legitimate
                             # Quan trọng nếu data không đều
)
```

---

## 🧪 Sử Dụng Model

### Trong Code Python

```python
from src.detectors.email_detector import EmailPhishingDetector

# 1. Khởi tạo detector (tự động load RF model)
detector = EmailPhishingDetector(model_dir='data/models')

# 2. Phân tích email
email = "URGENT! Click here: http://192.168.1.1"
result = detector.predict(email)

# 3. Kết quả
print(f"Phishing: {result['is_phishing']}")
print(f"Confidence: {result['confidence']:.2%}")
print(f"Features: {result['features']}")

# Output:
# Phishing: True
# Confidence: 87%
# Features: {'spf_pass': 0, 'has_ip_based_urls': 1, ...}
```

### Trong Desktop App

```python
# User không cần biết RF, chỉ dùng GUI:
1. Paste email
2. Click "Analyze"
3. Xem kết quả

# Bên trong, RF model được dùng tự động
```

### Qua API (Web App)

```bash
curl -X POST http://localhost:5000/api/analyze-email \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Your account suspended. Click here to verify."
  }'

# Response:
{
  "is_phishing": true,
  "confidence": 0.85,
  "rf_confidence": 0.87,    # Từ Random Forest
  "detection_stage": "ensemble"
}
```

---

## 🧠 Phương Pháp Heuristic

**Heuristic = Quy tắc được lập trình sẵn bởi chuyên gia**

### Bảng Điểm Nghi Ngờ

| Đặc Trưng | Điều Kiện | Điểm Nghi Ngờ |
|-----------|-----------|---------------|
| SPF Failed | `features[0] == 0` | +15% |
| DKIM Failed | `features[1] == 0` | +15% |
| DMARC Failed | `features[2] == 0` | +15% |
| Has URL Shortener | `features[5] == 1` | +15% |
| Has IP URL | `features[6] == 1` | **+20%** ⚠️ |
| High Urgency | `features[9] > 0.5` | +15% |
| Excessive CAPS | `features[10] > 0.3` | +10% |
| Many Special Chars | `features[11] > 0.15` | +10% |
| Has Email Form | `features[14] == 1` | **+20%** ⚠️ |

**Tổng điểm tối đa: 135% → Cắt về 100%**

### Ví Dụ Tính Điểm

```
Email nghi ngờ:
"URGENT! Your account suspended. Verify at http://192.168.1.1"

Tính điểm:
✗ SPF Failed         → +15%
✗ DKIM Failed        → +15%
✗ DMARC Failed       → +15%
✗ Has IP URL         → +20%  ← NGUY HIỂM
✗ High Urgency (0.9) → +15%
✗ Excessive CAPS (0.4)→ +10%
✗ Has form keywords  → +20%  ← NGUY HIỂM
────────────────────────────
TỔNG:                  110% → Cắt về 100%
KẾT LUẬN: PHISHING với confidence 100%
```

---

## 🗳️ Ensemble Voting

**Kết hợp kết quả từ Random Forest và Heuristic**

### Công Thức

```python
final_confidence = (rf_confidence * 0.7) + (heuristic_score * 0.3)
```

**Trọng số:**
- Random Forest: **70%** (vì học được từ dữ liệu thật)
- Heuristic: **30%** (để đảm bảo an toàn)

### Ví Dụ

**Trường hợp 1: Cả hai đồng ý**
```
Random Forest:  90% Phishing
Heuristic:      85% Phishing

Final = (0.90 * 0.7) + (0.85 * 0.3)
      = 0.63 + 0.255
      = 88.5% Phishing ✅ Rõ ràng nguy hiểm
```

**Trường hợp 2: Không đồng ý**
```
Random Forest:  60% Phishing
Heuristic:      30% Phishing

Final = (0.60 * 0.7) + (0.30 * 0.3)
      = 0.42 + 0.09
      = 51% Phishing ⚠️ Biên giới - cảnh báo cẩn thận
```

**Trường hợp 3: Heuristic bắt được mà RF bỏ lỡ**
```
Random Forest:  45% Phishing (bỏ lỡ)
Heuristic:      90% Phishing (bắt được - có IP URL)

Final = (0.45 * 0.7) + (0.90 * 0.3)
      = 0.315 + 0.27
      = 58.5% Phishing ⚠️ Heuristic cứu nguy!
```

---

## 💡 Ví Dụ Thực Tế

### Email Phishing Thực Tế

```
From: support@paypa1-secure.com
Subject: URGENT! Account Suspended!!!

Dear valued customer,

Your PayPal account has been SUSPENDED due to unusual activity!

VERIFY NOW or your account will be PERMANENTLY DELETED in 24 hours!

Click here to verify: http://192.168.1.1/paypal/login.php

Enter your email and password to confirm your identity.

PayPal Security Team
```

### Quá Trình Phân Tích

**Giai đoạn 1: Feature Extraction**
```python
features = {
    'spf_pass': 0,              # ❌ Domain giả
    'dkim_pass': 0,             # ❌ Không có chữ ký
    'dmarc_pass': 0,            # ❌ Domain không xác thực
    'sender_domain_age': 1,     # Domain rất mới
    'url_count': 1,
    'has_shortener_urls': 0,
    'has_ip_based_urls': 1,     # ❌ IP URL!
    'suspicious_keyword_count': 7, # URGENT, SUSPENDED, VERIFY, NOW, DELETED, Click, Enter
    'urgency_score': 0.95,      # ❌ Rất khẩn cấp
    'capitalization_ratio': 0.35, # ❌ Nhiều chữ HOA
    'special_char_ratio': 0.08,
    'html_tag_count': 0,
    'has_email_form': 1,        # ❌ Yêu cầu nhập email/password
    'avg_word_length': 5.2,
    'unique_word_ratio': 0.68,
    'has_urgency_words': 1
}
```

**Giai đoạn 2: Fast Screening**
```
Kiểm tra nhanh:
✗ SPF + DKIM + DMARC = 0 → Rất nghi ngờ
✗ Has IP URL = 1 → NGUY HIỂM
✗ Has email form = 1 → NGUY HIỂM
✗ Urgency = 0.95 → Rất khẩn cấp

→ KẾT LUẬN SỚM: PHISHING với confidence 95%
→ DỪNG ngay, không cần chạy RF!
```

**Nếu không dừng sớm, sẽ tiếp tục:**

**Giai đoạn 3: Random Forest**
```
300 cây bỏ phiếu:
- 287 cây: PHISHING
- 13 cây: An toàn

RF Confidence = 287/300 = 95.7%
```

**Giai đoạn 4: Heuristic**
```
Tính điểm:
SPF fail:     +15%
DKIM fail:    +15%
DMARC fail:   +15%
IP URL:       +20%
Urgency:      +15%
CAPS:         +10%
Email form:   +20%
─────────────────
TỔNG:         110% → 100%
```

**Giai đoạn 5: Ensemble**
```
Final = (0.957 * 0.7) + (1.0 * 0.3)
      = 0.67 + 0.30
      = 97% PHISHING

🚨 KẾT QUẢ: PHISHING (97% confidence)
```

### Email Hợp Lệ

```
From: noreply@github.com
Subject: [GitHub] Security alert: New sign-in

Hi username,

A new sign-in to your GitHub account was detected.

Device: Chrome on Windows 10
Location: Ho Chi Minh City, Vietnam
Time: Nov 11, 2025 10:30 AM

If this was you, you can ignore this email.
If not, please secure your account.

GitHub Security
```

**Phân Tích:**
```python
features = {
    'spf_pass': 1,              # ✅ GitHub domain hợp lệ
    'dkim_pass': 1,             # ✅ Có chữ ký
    'dmarc_pass': 1,            # ✅ Xác thực OK
    'sender_domain_age': 10,    # Domain rất cũ
    'url_count': 1,             # Link chính thức
    'has_shortener_urls': 0,    # ✅ Không có
    'has_ip_based_urls': 0,     # ✅ Không có
    'suspicious_keyword_count': 1, # "secure" (không nguy hiểm)
    'urgency_score': 0.0,       # ✅ Không khẩn cấp
    'capitalization_ratio': 0.05, # ✅ Bình thường
    'special_char_ratio': 0.05,
    'html_tag_count': 0,
    'has_email_form': 0,        # ✅ Không yêu cầu nhập
    'avg_word_length': 4.8,
    'unique_word_ratio': 0.75,
    'has_urgency_words': 0
}

Fast Screening:
✓ SPF + DKIM + DMARC = 3 → TỐT
✓ Không có IP URL
✓ Không có form
✓ Urgency = 0

→ KẾT LUẬN: AN TOÀN với confidence 95%
```

---

## 🎯 Tóm Tắt Quy Trình

```
┌──────────────────────────────────────────────┐
│              EMAIL INPUT                      │
└───────────────────┬──────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│   GIAI ĐOẠN 1: FEATURE EXTRACTION            │
│   Chuyển email → 17 con số                   │
└───────────────────┬──────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│   GIAI ĐOẠN 2: FAST SCREENING                │
│   ├─ Rõ ràng PHISHING → Dừng (20% cases)    │
│   ├─ Rõ ràng AN TOÀN → Dừng (20% cases)     │
│   └─ KHÔNG RÕ → Tiếp tục (60% cases)        │
└───────────────────┬──────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│   GIAI ĐOẠN 3: DUAL ANALYSIS                 │
│   ├─ Random Forest (300 cây bỏ phiếu)       │
│   └─ Heuristic (quy tắc chuyên gia)         │
└───────────────────┬──────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│   GIAI ĐOẠN 4: ENSEMBLE VOTING               │
│   Final = (RF * 70%) + (Heuristic * 30%)    │
└───────────────────┬──────────────────────────┘
                    ↓
┌──────────────────────────────────────────────┐
│              KẾT QUẢ                         │
│   • is_phishing: True/False                  │
│   • confidence: 0-100%                       │
│   • detection_stage: fast/ensemble           │
└──────────────────────────────────────────────┘
```

---

## 🔑 Điểm Mạnh Của Hệ Thống

### 1. Tốc Độ Cao
- Fast screening bắt được 40% cases ngay lập tức
- Chỉ 60% cases cần phân tích sâu
- → Trung bình 3,383 emails/giây

### 2. Độ Chính Xác Cao
- Random Forest học từ dữ liệu thật
- Heuristic bổ sung an toàn
- Ensemble voting cân bằng cả hai
- → 95.8% accuracy

### 3. Giải Thích Được
- Mỗi feature có ý nghĩa rõ ràng
- Có thể thấy tại sao email bị đánh dấu
- Người dùng hiểu và tin tưởng

### 4. Linh Hoạt
- Có thể chạy chỉ với Heuristic (không cần model)
- Có thể chạy chỉ với Random Forest
- Có thể kết hợp cả hai
- Có thể điều chỉnh trọng số ensemble

---

## 📚 Tài Liệu Liên Quan

- **Cài đặt & Sử dụng**: `docs/HUONG_DAN_SU_DUNG.md`
- **Kiến trúc kỹ thuật**: `docs/architecture/RANDOM_FOREST_ARCHITECTURE.md`
- **Hướng dẫn nhanh**: `docs/getting-started/QUICKSTART_HYBRID.md`
- **Giải thích phishing**: `docs/getting-started/PHISHING_DETECTION_EXPLAINED.md`

---

**Tác giả**: Phishing Detection Team  
**Phiên bản**: 2.1.0  
**Cập nhật**: November 2025
