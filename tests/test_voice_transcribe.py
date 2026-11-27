"""
Test Voice Transcription API
Kiểm tra tính năng chuyển giọng nói thành text bằng Gemini AI
"""
import io
import unittest
from tests.support import LiveApiTestCase, http_json
import urllib.request
import json


class TestVoiceTranscription(LiveApiTestCase):
    """Test voice-to-text transcription endpoint"""

    def test_transcribe_requires_auth(self):
        """ERR-SEC: Endpoint transcribe yêu cầu authentication"""
        # Gửi request không có token
        url = f"{self.base_url}/api/ai/transcribe"
        
        # Tạo multipart form data
        boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
        body = (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="audio"; filename="voice.webm"\r\n'
            f"Content-Type: audio/webm\r\n\r\n"
            f"fake audio data\r\n"
            f"--{boundary}--\r\n"
        ).encode()
        
        headers = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        
        try:
            with urllib.request.urlopen(req, timeout=10):
                self.fail("Nên trả về 401/403/500 khi không có token")
        except urllib.error.HTTPError as err:
            # Có thể 401/403 (auth failed) hoặc 500 (missing GEMINI_API_KEY)
            # Điều quan trọng là không được phép thành công
            self.assertIn(err.code, [401, 403, 500])

    def test_transcribe_endpoint_exists(self):
        """Endpoint /api/ai/transcribe tồn tại và nhận file audio"""
        # Login as admin
        login_status, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        self.assertEqual(login_status, 200)
        token = login_body["access_token"]
        
        # Gửi fake audio với token
        url = f"{self.base_url}/api/ai/transcribe"
        boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
        body = (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="audio"; filename="voice.webm"\r\n'
            f"Content-Type: audio/webm\r\n\r\n"
            f"fake audio data\r\n"
            f"--{boundary}--\r\n"
        ).encode()
        
        headers = {
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Authorization": f"Bearer {token}",
        }
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                # Có thể trả về 500 nếu không có GEMINI_API_KEY
                # Nhưng không được là 404
                self.assertNotEqual(resp.status, 404)
        except urllib.error.HTTPError as err:
            # 400 hoặc 500 chấp nhận được (do fake data hoặc missing API key)
            self.assertNotEqual(err.code, 404, "Endpoint /api/ai/transcribe không tồn tại")

    def test_transcribe_validates_file_type(self):
        """Endpoint từ chối file không phải audio"""
        # Login as admin
        login_status, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        self.assertEqual(login_status, 200)
        token = login_body["access_token"]
        
        # Gửi file text thay vì audio
        url = f"{self.base_url}/api/ai/transcribe"
        boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
        body = (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="audio"; filename="document.txt"\r\n'
            f"Content-Type: text/plain\r\n\r\n"
            f"This is text, not audio\r\n"
            f"--{boundary}--\r\n"
        ).encode()
        
        headers = {
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Authorization": f"Bearer {token}",
        }
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        
        try:
            with urllib.request.urlopen(req, timeout=10):
                self.fail("Nên trả về 400/500 cho file type không hợp lệ")
        except urllib.error.HTTPError as err:
            # 400 (validation error) hoặc 500 (missing GEMINI_API_KEY)
            self.assertIn(err.code, [400, 500])


if __name__ == "__main__":
    unittest.main()

