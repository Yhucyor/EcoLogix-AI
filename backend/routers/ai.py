"""
EcoLogix AI - Multi-Agent AI Assistant & Proposal Decision Routes
Cung cấp API Chat tương tác có State (LangGraph) và quy trình phê duyệt Human-in-the-Loop.
Hỗ trợ Voice-to-Text (Gemini AI).
"""
from typing import Dict, Any, Optional
import os
import tempfile
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from pydantic import BaseModel

from backend.dependencies import get_current_user
from backend.agents.schemas import ChatRequest, ProposalDecisionReq
from backend.services.ai_service import (
    clear_conversation,
    get_conversation_messages,
    process_agent_query,
)
from backend.services.proposal_service import decide_proposal, get_proposal_by_id
from backend.config import GEMINI_API_KEY

# Import Gemini with warning suppression
import warnings
warnings.filterwarnings("ignore", category=FutureWarning, module="google.generativeai")
try:
    import google.generativeai as genai
except ImportError:
    genai = None

router = APIRouter(prefix="/api/ai", tags=["Multi-Agent AI"])


@router.get("/messages")
def api_ai_messages(user_id: int = 1, current_user: Dict[str, Any] = Depends(get_current_user)):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    return {"messages": get_conversation_messages(user_id=target_uid)}


@router.delete("/messages")
def api_ai_clear(user_id: int = 1, current_user: Dict[str, Any] = Depends(get_current_user)):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    company_id = current_user.get("company_id") or 1
    clear_conversation(user_id=target_uid, company_id=company_id)
    return {"ok": True, "message": "Đã tạo phiên hội thoại mới và xóa sạch ngữ cảnh state cũ!"}


@router.post("/chat")
def api_ai_chat(req: ChatRequest, current_user: Dict[str, Any] = Depends(get_current_user)):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Vui lòng nhập câu hỏi.")
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else (req.user_id or 1)
    company_id = current_user.get("company_id") or 1
    user_role = current_user.get("role") or "Manager"

    result = process_agent_query(
        user_query=req.query,
        user_id=target_uid,
        conversation_id=req.conversation_id,
        thread_id=req.thread_id,
        company_id=company_id,
        user_role=user_role,
        request_id=req.request_id,
        save_to_db=True,
    )
    return result


@router.get("/proposals/{proposal_id}")
def api_get_proposal(proposal_id: int, current_user: Dict[str, Any] = Depends(get_current_user)):
    company_id = current_user.get("company_id") or 1
    proposal = get_proposal_by_id(proposal_id, company_id=company_id)
    if not proposal:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề xuất hoặc không thuộc quyền sở hữu doanh nghiệp.")
    return {"ok": True, "proposal": proposal}


@router.post("/proposals/{proposal_id}/decision")
def api_decide_proposal(
    proposal_id: int,
    req: ProposalDecisionReq,
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    company_id = current_user.get("company_id") or 1
    user_id = current_user["id"]
    user_role = current_user.get("role") or "Auditor"

    ok, msg, res_data = decide_proposal(
        proposal_id=proposal_id,
        action=req.action,
        user_id=user_id,
        user_role=user_role,
        company_id=company_id,
        expected_version=req.expected_version,
        request_id=req.request_id,
    )

    if not ok:
        if "không có quyền" in msg or "Auditor" in msg:
            raise HTTPException(status_code=403, detail=msg)
        raise HTTPException(status_code=400, detail=msg)

    return {
        "ok": True,
        "message": msg,
        "result": res_data,
        "proposal": get_proposal_by_id(proposal_id, company_id=company_id),
    }


@router.post("/transcribe")
async def api_transcribe_audio(
    audio: UploadFile = File(...),
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    """
    Voice-to-Text endpoint using Gemini AI
    Accepts audio file (webm, mp4, ogg) and returns transcribed text
    """
    # Debug: Print what we received
    print(f"[VOICE DEBUG] ✅ Endpoint called successfully!")
    print(f"[VOICE DEBUG] audio type: {type(audio)}")
    print(f"[VOICE DEBUG] audio: {audio}")
    print(f"[VOICE DEBUG] audio.filename: {getattr(audio, 'filename', 'NO ATTR')}")
    print(f"[VOICE DEBUG] audio.content_type: {getattr(audio, 'content_type', 'NO ATTR')}")
    print(f"[VOICE DEBUG] current_user: {current_user.get('email', 'unknown')}")
    
    if not genai:
        raise HTTPException(status_code=500, detail="Gemini AI package chưa được cài đặt.")
    
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY chưa được cấu hình. Vui lòng thêm API key vào file .env")
    
    # Debug log
    print(f"[VOICE] Received audio file: {audio.filename}, content_type: {audio.content_type}")
    
    # Kiểm tra file type
    allowed_types = ["audio/webm", "audio/mp4", "audio/ogg", "audio/mpeg", "audio/wav", "audio/x-m4a", ""]
    if audio.content_type and not any(audio.content_type.startswith(t) if t else True for t in allowed_types):
        raise HTTPException(status_code=400, detail=f"Định dạng audio không được hỗ trợ: {audio.content_type}")
    
    try:
        # Lưu file tạm thời
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(audio.filename or "audio.webm")[1]) as temp_file:
            content = await audio.read()
            if len(content) == 0:
                raise HTTPException(status_code=400, detail="File audio rỗng")
            temp_file.write(content)
            temp_path = temp_file.name
        
        print(f"[VOICE] Saved temp file: {temp_path}, size: {len(content)} bytes")
        
        try:
            # Sử dụng Gemini để transcribe (suppress deprecation warning)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", FutureWarning)
                genai.configure(api_key=GEMINI_API_KEY)
                
                # Upload file to Gemini
                print(f"[VOICE] Uploading to Gemini...")
                uploaded_file = genai.upload_file(temp_path)
                
                # Tạo model và yêu cầu transcribe
                model = genai.GenerativeModel("gemini-1.5-flash")
                prompt = "Please transcribe this audio to text. Return ONLY the transcribed text in Vietnamese, without any additional explanation or formatting."
                
                print(f"[VOICE] Transcribing...")
                response = model.generate_content([prompt, uploaded_file])
                text = response.text.strip()
                
                print(f"[VOICE] Transcription result: {text[:100]}...")
                
                # Xóa file sau khi upload
                genai.delete_file(uploaded_file.name)
            
            return {"text": text, "ok": True}
            
        finally:
            # Xóa file tạm
            if os.path.exists(temp_path):
                os.unlink(temp_path)
                print(f"[VOICE] Cleaned up temp file")
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"[VOICE] Error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Lỗi khi chuyển đổi giọng nói: {str(e)}")


# TEST ENDPOINT - để debug 422 error
@router.post("/transcribe-test")
async def api_transcribe_test(
    audio: UploadFile = File(...),
):
    """Test endpoint without authentication to isolate the issue"""
    print(f"[TEST] ✅ Test endpoint called!")
    print(f"[TEST] Received file: {audio.filename}, type: {audio.content_type}")
    content = await audio.read()
    print(f"[TEST] File size: {len(content)} bytes")
    return {"status": "ok", "filename": audio.filename, "size": len(content)}
