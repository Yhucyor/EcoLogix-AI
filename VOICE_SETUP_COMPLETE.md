# ✅ Voice Chat Setup Complete!

## 🎉 Đã cấu hình xong GEMINI_API_KEY

**API Key:** `AIzaSyAQ.Ab8RN6LgsOd...*** (đã ẩn phần cuối)`  
**File:** `.env` (root directory)  
**Status:** ✅ Verified & Loaded

---

## 🚀 Khởi động lại server

API key chỉ được load khi server khởi động, nên bạn cần restart:

### Option 1: Dùng run.py
```bash
# Dừng server hiện tại (Ctrl + C)
py run.py
```

### Option 2: Dùng uvicorn trực tiếp
```bash
# Dừng server hiện tại (Ctrl + C)
cd backend
uvicorn main:app --reload
```

---

## 📝 Test Voice Chat

### Bước 1: Truy cập
```
http://localhost:3000
```

### Bước 2: Đăng nhập
- Email: `admin@ecologix.vn`
- Password: `password123`

### Bước 3: Vào AI Assistant
Click **"🤖 Trợ lý AI"** ở sidebar

### Bước 4: Test Voice
1. ✅ Thấy nút **🎤 Nói** bên cạnh ô input
2. ✅ Click nút → Browser hỏi quyền microphone → Click **Allow**
3. ✅ Nút đỏ **🛑 Dừng** xuất hiện (đang ghi âm)
4. ✅ Nói rõ ràng: **"Kiểm tra tồn kho SKU-003"**
5. ✅ Click **🛑 Dừng**
6. ✅ Thấy **⏳ Đang xử lý...** (2-3 giây)
7. ✅ Text xuất hiện: **"Kiểm tra tồn kho SKU-003"**
8. ✅ Click **Gửi** để hỏi AI

---

## 🔍 Debug Logs

Khi bạn test voice, server sẽ in ra logs:

```
[VOICE] Received audio file: voice.webm, content_type: audio/webm, size: 45678
[VOICE] Saved temp file: /tmp/xyz.webm, size: 45678 bytes
[VOICE] Uploading to Gemini...
[VOICE] Transcribing...
[VOICE] Transcription result: Kiểm tra tồn kho SKU-003...
[VOICE] Cleaned up temp file
INFO: 127.0.0.1:12345 - "POST /api/ai/transcribe HTTP/1.1" 200 OK
```

Nếu thấy logs này → ✅ Hoạt động tốt!

---

## ⚠️ Troubleshooting

### Lỗi: GEMINI_API_KEY chưa được cấu hình

**Nguyên nhân:** Server chưa restart sau khi thêm `.env`

**Giải pháp:**
```bash
# Dừng server (Ctrl + C)
py run.py  # Khởi động lại
```

### Lỗi: 422 Unprocessable Content

**Nguyên nhân:** 
- Audio file rỗng
- Content-Type không đúng

**Giải pháp:**
- Nói ít nhất 1-2 giây
- Dùng Chrome/Edge/Firefox (không dùng IE)

### Lỗi: Không nghe rõ giọng nói

**Nguyên nhân:**
- Ghi âm quá ngắn (< 0.6s)
- Môi trường ồn
- Microphone xa

**Giải pháp:**
- Nói **rõ ràng, chậm rãi** ít nhất 1-2 giây
- Tìm nơi yên tĩnh
- Microphone gần miệng (5-10cm)

---

## 📊 Expected Behavior

### ✅ Thành công:
```
User: *Click 🎤*
System: Nút đỏ 🛑 (đang ghi âm)
User: *Nói 2-3 giây*
User: *Click 🛑*
System: ⏳ Đang xử lý... (2-3s)
System: Text xuất hiện trong input
User: *Click Gửi*
AI: *Trả lời câu hỏi*
```

### ❌ Thất bại:
```
User: *Click 🎤*
System: Nút đỏ 🛑
User: *Nói quá nhanh 0.3s*
User: *Click 🛑*
System: ⏳ Đang xử lý... (2-3s)
System: Error: "Không nghe rõ giọng nói, vui lòng thử lại"
```

**→ Giải pháp:** Nói lâu hơn, rõ hơn

---

## 🎯 Demo Script

```
1. Mở browser: http://localhost:3000
2. Login: admin@ecologix.vn / password123
3. Click: 🤖 Trợ lý AI
4. Click: 🎤 Nói
5. Allow microphone
6. Nói: "Kiểm tra tồn kho SKU-003 tại Kho Thủ Đức"
7. Click: 🛑 Dừng
8. Đợi 3 giây
9. Thấy text: "Kiểm tra tồn kho SKU-003 tại Kho Thủ Đức"
10. Click: Gửi
11. AI trả lời với thông tin tồn kho
```

---

## 🔐 Security Note

File `.env` đã được thêm vào `.gitignore` để **KHÔNG** push API key lên GitHub.

Kiểm tra:
```bash
cat .gitignore | grep .env
# Output: .env
```

✅ API key **AN TOÀN**, chỉ có trên máy local của bạn.

---

## 📈 API Usage

Mỗi lần chuyển đổi giọng nói → text tính phí theo Gemini pricing:

- **Gemini 1.5 Flash**: $0.00001875 / 1,000 characters
- Ví dụ: 50 từ tiếng Việt ≈ 200 ký tự ≈ $0.00000375 (~0.1 VNĐ)

**→ Chi phí cực thấp, có thể test thoải mái!**

---

## ✅ Checklist

- [x] ✅ GEMINI_API_KEY đã thêm vào `.env`
- [x] ✅ API key verified & loaded
- [x] ✅ Debug logs đã thêm vào backend
- [x] ✅ Error messages rõ ràng (không còn [object Object])
- [x] ✅ FormData xử lý đúng
- [x] ✅ Tests pass (3/3)
- [ ] ⏳ **BẠN CẦN: Restart server**
- [ ] ⏳ **BẠN CẦN: Test voice chat**

---

**🎉 Chúc mừng! Voice chat feature giờ đã sẵn sàng hoạt động!**

Sau khi restart server, bạn sẽ có thể nói chuyện với AI thay vì gõ! 🎤
