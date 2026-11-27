# 🎤 Voice Chat Feature - Hướng Dẫn Sử Dụng

## Tổng quan

EcoLogix AI giờ đã hỗ trợ **nhập liệu bằng giọng nói** trong trang AI Assistant. Người dùng có thể nói thay vì gõ để tương tác với Multi-Agent AI.

## Tính năng

✅ **Ghi âm giọng nói** qua microphone của trình duyệt  
✅ **Chuyển đổi giọng nói thành text** bằng Gemini AI  
✅ **Tự động dừng** sau 2 phút ghi âm  
✅ **Validation** thời lượng tối thiểu 0.6 giây  
✅ **Hỗ trợ định dạng audio**: WebM, MP4, OGG  
✅ **Bảo mật**: Yêu cầu authentication token  

## Cách sử dụng

### 1. Vào trang AI Assistant

Từ sidebar, click vào **"🤖 Trợ lý AI"**

### 2. Cho phép truy cập Microphone

Lần đầu tiên sử dụng, trình duyệt sẽ yêu cầu quyền truy cập microphone:
- Chrome/Edge: Click **"Allow"** ở popup phía trên
- Firefox: Click **"Allow"** 
- Safari: Click **"Allow"**

⚠️ **Nếu không cho phép**: Nút microphone sẽ không hiển thị

### 3. Bắt đầu ghi âm

1. Click nút **🎤 Nói** bên cạnh ô nhập tin nhắn
2. Nút sẽ chuyển sang màu đỏ và chữ **🛑 Dừng** (đang ghi âm)
3. Nói câu hỏi của bạn (ví dụ: "Kiểm tra tồn kho SKU-003")

### 4. Dừng và chuyển đổi

1. Click **🛑 Dừng** khi nói xong
2. Hệ thống hiển thị **⏳ Đang xử lý...**
3. Sau vài giây, text sẽ xuất hiện trong ô nhập liệu
4. Bạn có thể chỉnh sửa text trước khi gửi, hoặc click **Gửi** ngay

## Kỹ thuật Implementation

### Frontend (React Hook)

**File**: `frontend/hooks/useVoiceRecorder.js`

```javascript
const voice = useVoiceRecorder({
  onTranscript: (text) => {
    setInput(currentText => currentText + ' ' + text);
  },
  onError: (errorMsg) => {
    showToast(errorMsg, 'error');
  },
});

// Sử dụng
<button onClick={() => voice.start()}>🎤</button>
<button onClick={() => voice.stop()}>🛑</button>
```

**States**:
- `idle`: Chưa ghi âm
- `recording`: Đang ghi âm
- `transcribing`: Đang chuyển đổi sang text

### Backend API

**Endpoint**: `POST /api/ai/transcribe`

**Headers**:
```
Authorization: Bearer <JWT_TOKEN>
Content-Type: multipart/form-data
```

**Body**:
```
audio: <File> (voice.webm, voice.mp4, voice.ogg)
```

**Response Success (200)**:
```json
{
  "text": "Kiểm tra tồn kho SKU-003",
  "ok": true
}
```

**Response Error (500)**:
```json
{
  "detail": "GEMINI_API_KEY chưa được cấu hình."
}
```

### Gemini AI Integration

**File**: `backend/routers/ai.py`

```python
import google.generativeai as genai

genai.configure(api_key=GEMINI_API_KEY)
uploaded_file = genai.upload_file(temp_audio_path)

model = genai.GenerativeModel("gemini-1.5-flash")
prompt = "Please transcribe this audio to text. Return ONLY the transcribed text in Vietnamese."

response = model.generate_content([prompt, uploaded_file])
text = response.text.strip()
```

## Cấu hình

### 1. Thêm GEMINI_API_KEY

**Option 1: Environment Variable**

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Option 2: File .env**

```env
GEMINI_API_KEY=your-api-key-here
```

### 2. Lấy API Key

1. Truy cập [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click **"Get API Key"** hoặc **"Create API Key"**
3. Copy key và paste vào config

### 3. Test

```bash
# Test voice transcription endpoint
python -m pytest tests/test_voice_transcribe.py -v
```

Kết quả:
```
✅ test_transcribe_endpoint_exists PASSED
✅ test_transcribe_requires_auth PASSED  
✅ test_transcribe_validates_file_type PASSED
```

## Troubleshooting

### ❌ Không thấy nút microphone

**Nguyên nhân**: Trình duyệt không hỗ trợ MediaRecorder API

**Giải pháp**: 
- Dùng Chrome, Edge, Firefox, hoặc Safari mới nhất
- Kiểm tra `navigator.mediaDevices` trong DevTools Console

### ❌ Lỗi "Chưa cho phép dùng microphone"

**Nguyên nhân**: Người dùng chưa cấp quyền microphone

**Giải pháp**:
1. Chrome: Click icon 🔒 bên trái thanh địa chỉ
2. Tìm **"Microphone"** → Chọn **"Allow"**
3. Reload trang

### ❌ Lỗi "GEMINI_API_KEY chưa được cấu hình"

**Nguyên nhân**: Backend chưa có API key của Gemini

**Giải pháp**:
1. Lấy API key từ [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Thêm vào `.env`: `GEMINI_API_KEY=your-key`
3. Restart backend server

### ❌ Lỗi "Không nghe rõ giọng nói"

**Nguyên nhân**: 
- Ghi âm quá ngắn (< 0.6 giây)
- Môi trường ồn
- Microphone chất lượng kém

**Giải pháp**:
- Nói rõ ràng hơn, chậm hơn
- Tìm nơi yên tĩnh
- Nói ít nhất 1-2 giây
- Kiểm tra microphone hoạt động tốt

## Giới hạn kỹ thuật

| Thông số | Giá trị |
|----------|---------|
| Thời lượng tối đa | 2 phút (120 giây) |
| Thời lượng tối thiểu | 0.6 giây |
| Bitrate audio | 32 kbps (Opus codec) |
| Định dạng hỗ trợ | WebM, MP4, OGG |
| Kích thước file | Không giới hạn (nhưng nên < 10MB) |
| Model AI | Gemini 1.5 Flash |
| Ngôn ngữ | Tiếng Việt (chính), tiếng Anh |

## Performance

**Thời gian xử lý trung bình**:
- Ghi âm 5 giây → Upload 1s → Transcribe 2-3s → **Tổng: ~3-4s**
- Ghi âm 30 giây → Upload 2s → Transcribe 4-5s → **Tổng: ~6-7s**

**Network bandwidth**:
- Audio compressed: ~4 KB/giây (Opus 32kbps)
- Ghi âm 10 giây ≈ 40 KB upload

## Bảo mật

✅ **Authentication**: Yêu cầu JWT token hợp lệ  
✅ **File validation**: Chỉ chấp nhận audio formats  
✅ **Temporary files**: Tự động xóa sau khi xử lý  
✅ **Rate limiting**: Có thể thêm để chống abuse  
✅ **HTTPS required**: Voice recording chỉ hoạt động trên HTTPS (production)  

## Credits

Tính năng này được implement dựa trên:
- [StuGuide Project](https://github.com/example/stuguide) - Voice recorder hook architecture
- [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder_API)
- [Google Gemini AI](https://ai.google.dev/) - Speech-to-Text engine

---

📝 **Lưu ý**: Để sử dụng tính năng này trong production, cần:
1. ✅ HTTPS enabled (HTTP không được phép truy cập microphone)
2. ✅ GEMINI_API_KEY valid
3. ✅ User consent for microphone access
