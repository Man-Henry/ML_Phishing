# 🎓 Hướng Dẫn Training Model Tùy Chỉnh

## 📋 Mục Lục
1. [Giới Thiệu](#giới-thiệu)
2. [Chuẩn Bị Dữ Liệu](#chuẩn-bị-dữ-liệu)
3. [Định Dạng File](#định-dạng-file)
4. [Sử Dụng Training Tab](#sử-dụng-training-tab)
5. [Tạo Dữ Liệu Mẫu](#tạo-dữ-liệu-mẫu)
6. [Ví Dụ Thực Tế](#ví-dụ-thực-tế)

---

## 🎯 Giới Thiệu

Chức năng **Train Model** trong desktop app cho phép bạn:

✅ **Train model với dữ liệu của riêng bạn**
✅ **Không cần code, chỉ cần chọn file**
✅ **Hỗ trợ CSV và NPY format**
✅ **Tự động validate và train**
✅ **Hiển thị kết quả chi tiết**

### Khi Nào Nên Train Model Mới?

🔹 Có dataset phishing email mới từ tổ chức của bạn
🔹 Muốn model nhận diện các mẫu phishing đặc thù
🔹 Có dữ liệu malware file riêng
🔹 Cải thiện accuracy cho ngành nghề cụ thể

---

## 📂 Chuẩn Bị Dữ Liệu

### Email Phishing Detector

**Cần 17 features (đặc trưng) cho mỗi email:**

| Feature ID | Tên Feature | Mô Tả | Giá Trị |
|------------|-------------|-------|---------|
| 0 | `spf_pass` | SPF authentication | 0 hoặc 1 |
| 1 | `dkim_pass` | DKIM signature | 0 hoặc 1 |
| 2 | `dmarc_pass` | DMARC validation | 0 hoặc 1 |
| 3 | `sender_domain_age` | Tuổi domain | 0-10 |
| 4 | `url_count` | Số lượng URL | 0-100 |
| 5 | `has_shortener_urls` | Có URL rút gọn | 0 hoặc 1 |
| 6 | `has_ip_based_urls` | Có IP URL | 0 hoặc 1 |
| 7 | `suspicious_keyword_count` | Số từ khóa nghi ngờ | 0-100 |
| 8 | `urgency_score` | Điểm khẩn cấp | 0.0-1.0 |
| 9 | `capitalization_ratio` | Tỷ lệ chữ hoa | 0.0-1.0 |
| 10 | `special_char_ratio` | Tỷ lệ ký tự đặc biệt | 0.0-1.0 |
| 11 | `html_tag_count` | Số lượng HTML tags | 0-1000 |
| 12 | `has_email_form` | Có form nhập email | 0 hoặc 1 |
| 13 | `avg_word_length` | Độ dài từ trung bình | 3-10 |
| 14 | `unique_word_ratio` | Tỷ lệ từ unique | 0.0-1.0 |
| 15 | `has_urgency_words` | Có từ khẩn cấp | 0 hoặc 1 |
| 16 | `additional_feature` | Feature bổ sung | bất kỳ |

### File Malware Analyzer

**Cần 11 features cho mỗi file:**

| Feature ID | Tên Feature | Mô Tả | Giá Trị |
|------------|-------------|-------|---------|
| 0 | `file_size` | Kích thước file (bytes) | 0-∞ |
| 1 | `file_extension` | Loại extension | 0-10 |
| 2 | `entropy` | Shannon entropy | 0.0-8.0 |
| 3 | `has_pe_header` | Có PE header | 0 hoặc 1 |
| 4 | `has_elf_header` | Có ELF header | 0 hoặc 1 |
| 5 | `null_byte_ratio` | Tỷ lệ null bytes | 0.0-1.0 |
| 6 | `suspicious_strings_count` | Số chuỗi đáng ngờ | 0-1000 |
| 7 | `has_zip_header` | Có ZIP header | 0 hoặc 1 |
| 8 | `has_executable_code` | Có code thực thi | 0 hoặc 1 |
| 9 | `avg_byte_value` | Giá trị byte trung bình | 0-255 |
| 10 | `magic_number` | Magic number | 0-∞ |

---

## 📄 Định Dạng File

### Format 1: CSV với Label Column

**Email Phishing:**
```csv
spf_pass,dkim_pass,dmarc_pass,sender_domain_age,url_count,has_shortener_urls,has_ip_based_urls,suspicious_keyword_count,urgency_score,capitalization_ratio,special_char_ratio,html_tag_count,has_email_form,avg_word_length,unique_word_ratio,has_urgency_words,additional_feature,label
0,0,0,1,5,1,1,8,0.9,0.35,0.2,25,1,5.2,0.45,1,0.7,1
1,1,1,8,1,0,0,1,0.1,0.05,0.05,5,0,4.8,0.85,0,0.3,0
```

**File Malware:**
```csv
file_size,file_extension,entropy,has_pe_header,has_elf_header,null_byte_ratio,suspicious_strings_count,has_zip_header,has_executable_code,avg_byte_value,magic_number,label
45000,1,7.5,1,0,0.02,25,0,1,120,5,1
2500,0,5.2,0,0,0.25,1,0,0,75,15,0
```

### Format 2: CSV không có Label (tự suy luận từ tên file)

**Phishing samples:**
```
email_phishing_samples.csv  ← Tên có "phishing" → label = 1
email_phishing_2024.csv
phishing_dataset.csv
```

**Legitimate samples:**
```
email_legitimate_samples.csv  ← Tên KHÔNG có "phishing" → label = 0
email_benign_data.csv
normal_emails.csv
```

### Format 3: NumPy Array (.npy)

```python
import numpy as np

# Lưu features và labels riêng
features = np.array([[0,0,0,1,5,...], [1,1,1,8,1,...]])  # Shape: (n_samples, n_features)
labels = np.array([1, 0, 1, 0, ...])  # Shape: (n_samples,)

np.save('email_features.npy', features)
np.save('email_labels.npy', labels)

# Hoặc lưu cả hai
data = [features, labels]
np.save('email_training_data.npy', data)
```

---

## 🖥️ Sử Dụng Training Tab

### Bước 1: Mở Desktop App

```bash
python main.py desktop
```

### Bước 2: Chuyển sang Tab "🎓 Train Model"

![Training Tab](../resources/images/training_tab_screenshot.png)

### Bước 3: Chọn Model Type

**Chọn một trong hai:**
- 📧 **Email Phishing Detector** - Train model phát hiện email phishing
- 🔒 **File Malware Analyzer** - Train model phát hiện malware

### Bước 4: Select Training Files

1. Click nút **📁 Select Training Data Files**
2. Chọn một hoặc nhiều file CSV/NPY
3. Xem danh sách files đã chọn

**Ví dụ files:**
```
✓ Selected 3 files:
  • email_phishing_samples.csv
  • email_legitimate_samples.csv
  • email_additional_data.csv
```

### Bước 5: Start Training

1. Click nút **🚀 Start Training**
2. Xác nhận dialog
3. Đợi quá trình training (1-10 phút)

**Progress hiển thị:**
```
Training model...
├─ 10% - Loading data files...
├─ 40% - Loaded 2000 samples. Training model...
├─ 95% - Saving model...
└─ 100% - Training completed!
```

### Bước 6: Xem Kết Quả

**Training Results sẽ hiển thị:**

```
✅ Training Completed Successfully!

Training Summary
├─ Training Files: 3
├─ Training Samples: 2000
└─ Model Type: Random Forest

Performance Metrics
├─ Accuracy: 95.8%
├─ Precision: 94.2%
├─ Recall: 97.1%
├─ F1-Score: 0.9565
└─ ROC-AUC: 0.9823

ℹ️ Note: Model saved to data/models/ directory.
Restart the application to use the new model.
```

### Bước 7: Restart App

```bash
# Đóng app hiện tại (Ctrl+C)
# Chạy lại
python main.py desktop
```

Model mới sẽ được load tự động! ✅

---

## 🛠️ Tạo Dữ Liệu Mẫu

Nếu chưa có dữ liệu thật, dùng script tạo dữ liệu mẫu:

### Tạo Cả Email & File Data

```bash
python dev/scripts/generate_sample_data.py --samples 1000
```

**Output:**
```
data/training_samples/
├── email_phishing_samples.csv       (1000 phishing)
├── email_legitimate_samples.csv     (1000 legitimate)
├── email_combined_dataset.csv       (2000 combined)
├── file_malware_samples.csv         (1000 malware)
├── file_benign_samples.csv          (1000 benign)
└── file_combined_dataset.csv        (2000 combined)
```

### Chỉ Tạo Email Data

```bash
python dev/scripts/generate_sample_data.py --type email --samples 1500
```

### Chỉ Tạo File Data

```bash
python dev/scripts/generate_sample_data.py --type file --samples 500
```

### Custom Output Directory

```bash
python dev/scripts/generate_sample_data.py --output my_custom_data --samples 2000
```

---

## 💡 Ví Dụ Thực Tế

### Example 1: Training với Dữ Liệu Công Ty

**Scenario:** Công ty bạn có 500 emails phishing và 500 emails thật

**Bước 1: Chuẩn bị CSV**

```python
import pandas as pd
from src.detectors.email_detector import EmailPhishingDetector

detector = EmailPhishingDetector()

# Đọc emails từ database/files
phishing_emails = ["email1", "email2", ...]
legitimate_emails = ["email1", "email2", ...]

# Extract features
phishing_features = [detector.extract_features(email) for email in phishing_emails]
legitimate_features = [detector.extract_features(email) for email in legitimate_emails]

# Tạo DataFrame
df_phishing = pd.DataFrame(phishing_features)
df_phishing['label'] = 1

df_legitimate = pd.DataFrame(legitimate_features)
df_legitimate['label'] = 0

# Lưu files
df_phishing.to_csv('company_phishing.csv', index=False)
df_legitimate.to_csv('company_legitimate.csv', index=False)
```

**Bước 2: Training trong App**

1. Mở app → Tab "Train Model"
2. Select: `company_phishing.csv` + `company_legitimate.csv`
3. Click "Start Training"
4. Đợi kết quả

**Bước 3: Test Model Mới**

```python
# Restart app
# Paste một email vào Email Detector tab
# Model mới sẽ phân tích
```

---

### Example 2: Fine-tune với Dữ Liệu Bổ Sung

**Scenario:** Model hiện tại tốt, nhưng bạn muốn thêm 200 emails mới

**Option A: Combine với Data Cũ**

```python
import pandas as pd

# Load old data (nếu có)
old_data = pd.read_csv('old_training_data.csv')

# Load new data
new_data = pd.read_csv('new_emails.csv')

# Combine
combined = pd.concat([old_data, new_data], ignore_index=True)
combined.to_csv('combined_training_data.csv', index=False)

# Train với file combined
```

**Option B: Train Chỉ với Data Mới**

```
Nếu model cũ đã tốt, train với data mới sẽ overwrite.
Chỉ làm nếu data mới đủ lớn (>1000 samples).
```

---

### Example 3: A/B Testing Models

**Scenario:** So sánh model cũ vs model mới

**Bước 1: Backup Model Cũ**

```bash
# Copy model cũ ra ngoài
cp data/models/email_phishing_detector.pkl data/models/email_phishing_detector_v1.pkl
cp data/models/email_scaler.pkl data/models/email_scaler_v1.pkl
```

**Bước 2: Train Model Mới**

```
1. Dùng Training Tab train model mới
2. Model mới sẽ ghi đè
```

**Bước 3: Test & Compare**

```python
# Test với model mới
results_v2 = test_with_current_model(test_emails)

# Restore model cũ để test
# Copy v1 files trở lại
# Test với model cũ
results_v1 = test_with_current_model(test_emails)

# So sánh accuracy
print(f"V1 Accuracy: {results_v1['accuracy']}")
print(f"V2 Accuracy: {results_v2['accuracy']}")
```

**Bước 4: Chọn Model Tốt Hơn**

```bash
# Nếu V1 tốt hơn, restore:
cp data/models/email_phishing_detector_v1.pkl data/models/email_phishing_detector.pkl

# Nếu V2 tốt hơn, giữ nguyên
```

---

## ⚠️ Lưu Ý Quan Trọng

### Chất Lượng Dữ Liệu

✅ **Cần ít nhất 500 samples mỗi class** (phishing/legitimate)
✅ **Data cần cân bằng**: 50% phishing, 50% legitimate
✅ **Features phải chính xác**: Kiểm tra kỹ giá trị
✅ **Không có missing values**: Điền 0 hoặc giá trị mặc định

### Model Performance

- Accuracy < 80%: ❌ Data chất lượng thấp hoặc quá ít
- Accuracy 80-90%: ⚠️ Khá tốt, có thể cải thiện
- Accuracy 90-95%: ✅ Tốt
- Accuracy > 95%: ✨ Rất tốt

### Overfitting Warning

Nếu training accuracy rất cao (>98%) nhưng test accuracy thấp:
- 🔴 Model bị overfit
- 💡 Giải pháp: Thêm data, giảm complexity

### Model Size

- Email model: ~15-30 MB
- File model: ~10-25 MB
- Nếu > 50 MB: Có thể quá nhiều trees, giảm `n_estimators`

---

## 🎓 Tips & Best Practices

### 1. Data Collection

```
✅ Collect phishing emails từ nhiều nguồn:
   - Spam folder
   - Phishing reports
   - Public datasets (PhishTank, etc.)
   
✅ Collect legitimate emails từ:
   - Inbox thật
   - Corporate emails
   - Newsletter subscriptions
```

### 2. Feature Engineering

```python
# Nếu muốn thêm custom features:
def extract_custom_features(email):
    features = detector.extract_features(email)
    
    # Thêm feature tùy chỉnh
    features['domain_reputation'] = check_domain_reputation(email)
    features['sender_history'] = check_sender_history(email)
    
    return features
```

### 3. Incremental Training

```
Mỗi tuần/tháng:
1. Collect thêm emails mới
2. Extract features
3. Train lại model
4. Compare với model cũ
5. Deploy nếu tốt hơn
```

### 4. Monitoring

```python
# Log predictions để monitor
import logging

logging.info(f"Email analyzed: {email_id}")
logging.info(f"Prediction: {is_phishing}, Confidence: {confidence}")

# Sau đó analyze false positives/negatives
```

---

## 📚 Tài Liệu Liên Quan

- **Model Architecture**: `docs/architecture/RANDOM_FOREST_ARCHITECTURE.md`
- **Feature Explanation**: `docs/HOW_IT_WORKS.md`
- **Desktop Guide**: `docs/user-guides/DESKTOP_GUIDE.md`
- **API Reference**: `src/ml/model_trainer.py`

---

## ❓ Troubleshooting

### Lỗi: "could not convert string to float"

**Nguyên nhân:** CSV chứa cột text (filename, ID, etc.) thay vì số

**Giải pháp:**

**Option 1: Dùng validate script (Recommended)**
```bash
# Check file trước
python dev/scripts/validate_data.py your_data.csv

# Tự động fix
python dev/scripts/validate_data.py your_data.csv --fix
```

**Option 2: Fix thủ công**
```python
import pandas as pd

# Load file
df = pd.read_csv('your_data.csv')

# Xem các cột
print(df.columns)
print(df.dtypes)

# Remove cột text (filename, ID, etc.)
df = df.drop(['filename', 'email_id', 'path'], axis=1)

# Convert sang numeric
df = df.apply(pd.to_numeric, errors='coerce')

# Fill NaN
df = df.fillna(0)

# Save lại
df.to_csv('your_data_cleaned.csv', index=False)
```

**Option 3: Tạo lại data đúng format**
```bash
python dev/scripts/generate_sample_data.py --samples 1000
# Dùng file generated làm template
```

---

### Lỗi: "No label column found"

**Giải pháp:**
- Thêm cột `label` hoặc `is_phishing` vào CSV
- Hoặc đặt tên file có "phishing" để tự động label

### Lỗi: "Feature dimension mismatch"

**Giải pháp:**
- Email model cần ĐÚNG 17 features
- File model cần ĐÚNG 11 features
- Kiểm tra số cột trong CSV

### Training quá lâu

**Giải pháp:**
- Giảm số samples (test với 1000 trước)
- Đợi thêm, Random Forest cần thời gian
- Upgrade CPU/RAM

### Accuracy thấp (<70%)

**Giải pháp:**
- Kiểm tra data quality
- Cần thêm samples (>1000)
- Features có thể không chính xác

---

**Tác giả**: Phishing Detection Team  
**Phiên bản**: 2.1.0  
**Cập nhật**: November 2025
