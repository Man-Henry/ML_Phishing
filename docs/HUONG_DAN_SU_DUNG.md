# Hướng Dẫn Sử Dụng - Phishing Detection Suite

## 📋 Mục Lục
- [Giới Thiệu](#giới-thiệu)
- [Cài Đặt](#cài-đặt)
- [Khởi Động Ứng Dụng](#khởi-động-ứng-dụng)
- [Sử Dụng Email Detector](#sử-dụng-email-detector)
- [Sử Dụng File Analyzer](#sử-dụng-file-analyzer)
- [Cài Đặt](#cài-đặt-ứng-dụng)
- [Câu Hỏi Thường Gặp](#câu-hỏi-thường-gặp)

---

## 🎯 Giới Thiệu

**Phishing Detection & Malware Analysis Suite** là ứng dụng phân tích bảo mật giúp bạn:
- ✅ Phát hiện email lừa đảo (phishing)
- ✅ Quét file tìm mã độc (malware)
- ✅ Đánh giá mức độ nguy hiểm
- ✅ Hiển thị kết quả chi tiết với độ tin cậy

### Tính Năng Nổi Bật
- 🎯 **Độ chính xác cao**: 95.8% với Random Forest
- ⚡ **Xử lý nhanh**: 3,340 email/giây
- 🛡️ **An toàn**: Chỉ phân tích, không thực thi
- 💻 **Giao diện thân thiện**: Dễ sử dụng, hiển thị đầy màn hình

---

## 💾 Cài Đặt

### Yêu Cầu Hệ Thống
- **Hệ điều hành**: Windows 10/11, macOS, Linux
- **Python**: 3.9 trở lên
- **RAM**: Tối thiểu 4GB
- **Dung lượng**: ~500MB

### Cài Đặt Tự Động (Windows)

1. **Mở PowerShell** trong thư mục dự án
2. Chạy lệnh cài đặt:
   ```powershell
   python dev/tools/setup.py
   ```
3. Đợi quá trình cài đặt hoàn tất (3-5 phút)
4. Shortcut sẽ tự động xuất hiện trên Desktop

### Cài Đặt Thủ Công

Nếu cài đặt tự động không hoạt động:

```bash
# Cài đặt thư viện
pip install -r config/requirements.txt

# Tải dữ liệu NLTK
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

---

## 🚀 Khởi Động Ứng Dụng

### Cách 1: Sử dụng Shortcut
- Double-click vào **PhishingDetectionSuite.lnk** trên Desktop
- Ứng dụng sẽ mở toàn màn hình

### Cách 2: Sử dụng Command Line
```bash
# Mở ứng dụng Desktop
python main.py desktop

# Mở ứng dụng Web
python main.py web

# Xem thông tin
python main.py info
```

### Cách 3: Từ Thư Mục Apps
```bash
cd apps/desktop
python main.py
```

---

## 📧 Sử Dụng Email Detector

### Bước 1: Mở Tab "Email Detector"
- Click vào tab **📧 Email Detector** ở đầu cửa sổ

### Bước 2: Nhập Nội Dung Email
1. Sao chép toàn bộ email cần kiểm tra
2. Dán vào ô **"Paste email content here..."**
3. Nên bao gồm:
   - Subject (Tiêu đề)
   - From (Người gửi)
   - To (Người nhận)
   - Body (Nội dung)

**Ví dụ:**
```
Subject: Urgent: Your account will be suspended
From: security@paypal-verify.com
To: you@example.com

Dear customer,

Your PayPal account has been limited. Click here immediately:
http://192.168.1.1/paypal/login

If you don't verify within 24 hours, your account will be permanently closed.

Best regards,
PayPal Security Team
```

### Bước 3: Phân Tích
1. Click nút **🔍 Analyze Email**
2. Đợi thanh tiến trình chạy (1-2 giây)
3. Xem kết quả hiển thị bên dưới

### Đọc Kết Quả

#### Phần Header
- **🚨 PHISHING DETECTED**: Email lừa đảo
- **✅ LEGITIMATE EMAIL**: Email hợp lệ

#### Thông Tin Chi Tiết
```
Confidence: 95.2%        # Độ tin cậy của kết quả
Risk Level: CRITICAL     # Mức độ nguy hiểm
Detection Stage: fast_screening  # Phương pháp phát hiện
```

#### Các Dấu Hiệu Đáng Ngờ
- **IP URL**: ✓ YES - URL chứa địa chỉ IP thay vì tên miền
- **URL Shortener**: ✓ YES - Dùng link rút gọn (bit.ly, tinyurl...)
- **Email Form**: ✓ YES - Yêu cầu nhập thông tin cá nhân
- **Urgency Score**: 0.80 - Mức độ hối thúc (càng cao càng nguy hiểm)
- **Suspicious Keywords**: 6 - Số từ khóa đáng ngờ tìm thấy

### Mẹo Sử Dụng
✅ **NÊN**:
- Paste toàn bộ email (kể cả header)
- Kiểm tra email lạ trước khi click link
- Lưu kết quả quan trọng bằng screenshot

❌ **KHÔNG NÊN**:
- Chỉ paste 1 phần email
- Click vào link trong email đáng ngờ
- Tin tuyệt đối vào kết quả (kiểm tra thêm)

---

## 🔒 Sử Dụng File Analyzer

### Bước 1: Mở Tab "File Analyzer"
- Click vào tab **🔒 File Analyzer**

### Bước 2: Chọn File
1. Click nút **📁 Browse...**
2. Chọn file cần kiểm tra từ máy tính
3. Hỗ trợ các loại file:
   - Executables: `.exe`, `.dll`, `.elf`, `.bin`
   - Archives: `.zip`, `.rar`, `.7z`
   - Documents: `.pdf`, `.doc`, `.docx`
   - Bất kỳ file nào khác

### Bước 3: Phân Tích File
1. Sau khi chọn file, thông tin hiển thị:
   ```
   📄 suspicious.exe (2.45 MB)
   ```
2. Click nút **🔍 Analyze File**
3. Đợi phân tích hoàn tất (2-5 giây tùy kích thước)

### Đọc Kết Quả

#### Phần Header
- **🚨 MALWARE DETECTED**: Phát hiện mã độc
- **✅ FILE APPEARS SAFE**: File an toàn

#### File Hashes (Mã băm)
```
MD5:    d41d8cd98f00b204e9800998ecf8427e
SHA1:   da39a3ee5e6b4b0d3255bfef95601890afd80709
SHA256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
- Dùng để tra cứu trên VirusTotal hoặc cơ sở dữ liệu malware

#### Key Metrics (Chỉ số quan trọng)
```
• Entropy: 7.234         # Độ ngẫu nhiên (7-8 = mã hóa/nén)
• PE Header: True        # File Windows (.exe/.dll)
• ELF Header: False      # File Linux
• Suspicious Strings: 15 # Số chuỗi đáng ngờ tìm thấy
• File Size: 2458624 bytes
```

### Cảnh Báo Quan Trọng

⚠️ **FILE LỚN (>50MB)**
- Hệ thống sẽ hỏi xác nhận
- Phân tích có thể chậm hơn
- Click **Yes** để tiếp tục hoặc **No** để hủy

⚠️ **KHÔNG BAO GIỜ**:
- ❌ Chạy/mở file đáng ngờ
- ❌ Upload file cá nhân/nhạy cảm
- ❌ Tin 100% vào kết quả tự động

✅ **NÊN**:
- Sao lưu file quan trọng trước khi phân tích
- Kiểm tra với nhiều công cụ khác (VirusTotal, etc.)
- Báo cáo với IT/bảo mật nếu phát hiện malware

---

## ⚙️ Cài Đặt Ứng Dụng

### Mở Tab Settings
- Click vào tab **⚙️ Settings**

### Các Tùy Chọn

#### 1. Enable Result Caching
- **Bật**: Lưu 50 kết quả gần nhất để truy xuất nhanh
- **Tắt**: Phân tích lại mỗi lần (chậm hơn)
- **Khuyến nghị**: BẬT (tăng tốc 10-50x)

#### 2. Save Analysis Logs
- **Bật**: Lưu lịch sử phân tích vào thư mục logs
- **Tắt**: Không lưu lịch sử
- **Vị trí**: `%USERPROFILE%/.phishing_detector/logs/`

### Lưu Cài Đặt
1. Thay đổi các tùy chọn
2. Click nút **💾 Save Settings**
3. Thông báo "Settings saved!" xuất hiện

---

## ❓ Câu Hỏi Thường Gặp

### 1. App không mở được?

**Kiểm tra:**
- Python đã cài đặt chưa: `python --version`
- Thư viện đã đầy đủ chưa: `pip list | findstr PyQt6`
- Chạy lại setup: `python dev/tools/setup.py`

**Lỗi thường gặp:**
```
ModuleNotFoundError: No module named 'PyQt6'
→ Giải pháp: pip install PyQt6
```

### 2. Kết quả không chính xác?

**Lý do:**
- Email thiếu thông tin (chỉ có body)
- File quá nhỏ (< 100 bytes)
- Model chưa được train với loại này

**Cách xử lý:**
- Cung cấp đầy đủ email header
- Kiểm tra thêm với công cụ khác
- Report false positive để cải thiện

### 3. App chạy chậm?

**Tối ưu hóa:**
- Bật "Enable Result Caching"
- Đóng các tab/app khác
- Kiểm tra RAM (cần ít nhất 4GB)
- File quá lớn (>50MB) sẽ chậm hơn

### 4. Làm sao xem logs?

**Windows:**
```
C:\Users\<YourName>\.phishing_detector\logs\
```

**macOS/Linux:**
```
~/.phishing_detector/logs/
```

### 5. Cập nhật model mới?

**Các bước:**
1. Tải model mới (file .pkl)
2. Copy vào `data/models/`
3. Đổi tên đúng format:
   - `email_phishing_detector.pkl`
   - `malware_classifier.pkl`
4. Khởi động lại app

### 6. Gỡ cài đặt?

**Windows:**
```powershell
# Xóa shortcut
Remove-Item "$env:USERPROFILE\OneDrive\Máy tính\PhishingDetectionSuite.lnk"

# Xóa config
Remove-Item -Recurse "$env:USERPROFILE\.phishing_detector"

# Xóa thư viện (nếu muốn)
pip uninstall PyQt6 scikit-learn pandas numpy -y
```

---

## 📊 Hiểu Kết Quả Phân Tích

### Confidence (Độ Tin Cậy)
```
90-100%: Rất chắc chắn
70-89%:  Khá chắc chắn
50-69%:  Trung bình
30-49%:  Không chắc chắn
0-29%:   Rất không chắc chắn
```

### Risk Level (Mức Độ Nguy Hiểm)
```
🔴 CRITICAL (Cực kỳ nguy hiểm): Chặn ngay, báo cáo IT
🟠 HIGH (Cao): Cẩn trọng, không tương tác
🟡 MEDIUM (Trung bình): Cần xác minh thêm
🟢 LOW (Thấp): Có thể an toàn
✅ SAFE (An toàn): Không phát hiện nguy hiểm
```

### Detection Stage
```
fast_screening: Phát hiện nhanh (< 1ms) - Dấu hiệu rõ ràng
ml_path: Machine Learning (3-5ms) - Pattern phức tạp
ensemble: Kết hợp cả 2 phương pháp - Độ chính xác cao nhất
```

---

## 🎓 Mẹo & Thủ Thuật

### Email Detection
1. **Kiểm tra URL**: Rê chuột lên link (KHÔNG CLICK) để xem địa chỉ thật
2. **Xem người gửi**: Email lừa đảo thường có domain giả mạo
3. **Kiểm tra lỗi chính tả**: Email chuyên nghiệp ít khi có lỗi
4. **Cảnh giác với "urgent"**: Yêu cầu gấp là dấu hiệu lừa đảo

### File Analysis
1. **Kiểm tra extension**: File .exe từ email là nguy hiểm
2. **Scan hash**: Copy hash lên VirusTotal.com
3. **Sandbox test**: Chạy file đáng ngờ trong máy ảo
4. **Backup trước**: Luôn backup trước khi mở file lạ

### Tổng Quan Bảo Mật
```
🛡️ NGUYÊN TẮC VÀNG:
1. Nghi ngờ là tốt hơn tin tưởng
2. Xác minh nguồn gốc trước khi click
3. Không bao giờ cung cấp password qua email
4. Sử dụng nhiều công cụ kiểm tra
5. Cập nhật kiến thức bảo mật thường xuyên
```

---

## 📞 Hỗ Trợ & Liên Hệ

### Báo Lỗi
- Mở issue trên GitHub repository
- Email: [your-email@example.com]
- Cung cấp: Screenshot, log file, mô tả chi tiết

### Đóng Góp
- Fork repository và submit pull request
- Báo cáo false positive/negative
- Đề xuất tính năng mới

### Tài Liệu Thêm
- `docs/INDEX.md` - Tổng quan documentation
- `docs/getting-started/QUICKSTART.md` - Hướng dẫn nhanh (English)
- `docs/architecture/` - Kiến trúc hệ thống
- `docs/technical-reports/` - Báo cáo kỹ thuật

---

## 📜 Giấy Phép & Lưu Ý

### Educational Purpose Only
Ứng dụng này được phát triển cho **MỤC ĐÍCH HỌC TẬP VÀ PHÒNG THỦ**.

⚠️ **CẢNH BÁO**:
- KHÔNG sử dụng cho mục đích bất hợp pháp
- KHÔNG tấn công, phá hoại hệ thống
- CHỈ phân tích trên hệ thống/file được ủy quyền

### Từ Chối Trách Nhiệm
- Kết quả chỉ mang tính tham khảo
- Luôn xác minh với chuyên gia bảo mật
- Tác giả không chịu trách nhiệm về việc sử dụng sai mục đích

---

## 🎉 Cảm Ơn

Cảm ơn bạn đã sử dụng **Phishing Detection Suite**!

Nếu ứng dụng hữu ích, hãy:
- ⭐ Star trên GitHub
- 📢 Chia sẻ với bạn bè
- 🐛 Báo cáo bug để cải thiện

**Stay Safe! 🛡️**

---

*Tài liệu này được cập nhật: 11/11/2025*
*Phiên bản: 1.1.0*
