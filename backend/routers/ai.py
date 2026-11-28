"""
EcoLogix AI - Multi-Agent AI Assistant & Proposal Decision Routes
Cung cấp API Chat tương tác có State (LangGraph) và quy trình phê duyệt Human-in-the-Loop.
Hỗ trợ Voice-to-Text (Gemini AI + Fallback).
"""
import importlib
from typing import Dict, Any, Optional
import os
import warnings
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Header
from pydantic import BaseModel

from backend import config
from backend.database.connection import execute_query
from backend.dependencies import get_current_user
from backend.agents.schemas import ChatRequest, ProposalDecisionReq
from backend.services.ai_service import (
    clear_conversation,
    create_conversation,
    delete_single_conversation,
    get_conversation_messages,
    get_or_create_default_conversation,
    list_user_conversations,
    process_agent_query,
    rename_conversation,
)
from backend.services.proposal_service import decide_proposal, get_proposal_by_id


class ConversationCreateReq(BaseModel):
    title: Optional[str] = "Cuộc trò chuyện mới"
    user_id: Optional[int] = 1


class ConversationRenameReq(BaseModel):
    title: str
    user_id: Optional[int] = 1

with warnings.catch_warnings():
    warnings.simplefilter("ignore", FutureWarning)
    try:
        import google.generativeai as genai
    except ImportError:
        genai = None

router = APIRouter(prefix="/api/ai", tags=["Multi-Agent AI"])


def _resolve_gemini_api_key(company_id: int = 1) -> str:
    """Lấy GEMINI_API_KEY linh hoạt từ biến môi trường, file .env hoặc bảng system_settings (LLM_API_KEY)."""
    try:
        importlib.reload(config)
    except Exception:
        pass
    key = (os.environ.get("GEMINI_API_KEY") or getattr(config, "GEMINI_API_KEY", "") or "").strip()
    if key and key != "your-api-key-here":
        return key
    try:
        rows = execute_query(
            "SELECT setting_value FROM system_settings WHERE company_id = ? AND setting_key IN ('GEMINI_API_KEY', 'LLM_API_KEY') ORDER BY id DESC;",
            (company_id,),
        )
        for r in rows or []:
            val = str(r.get("setting_value") or "").strip()
            if val and val != "your-api-key-here":
                return val
    except Exception:
        pass
    return ""


@router.get("/conversations")
def api_ai_list_conversations(user_id: int = 1, current_user: Dict[str, Any] = Depends(get_current_user)):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    convs = list_user_conversations(user_id=target_uid)
    active_id = convs[0]["id"] if convs else None
    return {"ok": True, "conversations": convs, "active_conversation_id": active_id}


@router.post("/conversations")
def api_ai_create_conversation(req: Optional[ConversationCreateReq] = None, current_user: Dict[str, Any] = Depends(get_current_user)):
    req_uid = req.user_id if req and req.user_id else 1
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else req_uid
    title = req.title if req else "Cuộc trò chuyện mới"
    conv = create_conversation(user_id=target_uid, title=title)
    convs = list_user_conversations(user_id=target_uid)
    return {
        "ok": True,
        "message": "Đã tạo cuộc trò chuyện mới!",
        "conversation": conv,
        "conversations": convs,
        "messages": [],
    }


@router.patch("/conversations/{conversation_id}")
def api_ai_rename_conversation(
    conversation_id: int,
    req: ConversationRenameReq,
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else (req.user_id or 1)
    ok, msg, updated = rename_conversation(conversation_id=conversation_id, title=req.title, user_id=target_uid)
    if not ok:
        raise HTTPException(status_code=400, detail=msg)
    return {
        "ok": True,
        "message": msg,
        "conversation": updated,
        "conversations": list_user_conversations(user_id=target_uid),
    }


@router.delete("/conversations/{conversation_id}")
def api_ai_delete_conversation(
    conversation_id: int,
    user_id: int = 1,
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    company_id = current_user.get("company_id") or 1
    ok, msg, remaining = delete_single_conversation(
        conversation_id=conversation_id,
        user_id=target_uid,
        company_id=company_id,
    )
    if not ok:
        raise HTTPException(status_code=404, detail=msg)
    active_id = remaining[0]["id"] if remaining else None
    active_msgs = get_conversation_messages(conversation_id=active_id, user_id=target_uid) if active_id else []
    return {
        "ok": True,
        "message": msg,
        "conversations": remaining,
        "active_conversation_id": active_id,
        "messages": active_msgs,
    }


@router.get("/messages")
def api_ai_messages(
    user_id: int = 1,
    conversation_id: Optional[int] = None,
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    convs = list_user_conversations(user_id=target_uid)
    active_cid = conversation_id or (convs[0]["id"] if convs else None)
    return {
        "conversation_id": active_cid,
        "conversations": convs,
        "messages": get_conversation_messages(conversation_id=active_cid, user_id=target_uid),
    }


@router.delete("/messages")
def api_ai_clear(
    user_id: int = 1,
    conversation_id: Optional[int] = None,
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    target_uid = current_user["id"] if not current_user.get("is_demo_fallback") else user_id
    company_id = current_user.get("company_id") or 1
    clear_conversation(user_id=target_uid, company_id=company_id, conversation_id=conversation_id)
    return {"ok": True, "message": "Đã làm mới hội thoại và xóa sạch ngữ cảnh state cũ!"}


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
    audio: Optional[UploadFile] = File(default=None),
    file: Optional[UploadFile] = File(default=None),
    authorization: Optional[str] = Header(default=None),
    current_user: Dict[str, Any] = Depends(get_current_user),
):
    """
    Voice-to-Text endpoint using Gemini AI.
    Accepts audio file (webm, mp4, ogg, wav, mp3) and returns transcribed text.
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để sử dụng tính năng nhận diện giọng nói.")

    upload = audio or file
    if upload is None:
        raise HTTPException(status_code=400, detail="Không nhận được file âm thanh (trường 'audio').")

    raw_ct = (upload.content_type or "").split(";")[0].strip().lower()
    allowed_types = ("audio/webm", "audio/mp4", "audio/ogg", "audio/mpeg", "audio/wav", "audio/x-m4a", "video/webm")
    if raw_ct and not any(raw_ct.startswith(t) for t in allowed_types):
        raise HTTPException(status_code=400, detail=f"Định dạng audio không được hỗ trợ: {upload.content_type}")

    content = await upload.read()
    if not content:
        raise HTTPException(status_code=400, detail="File audio rỗng.")

    company_id = current_user.get("company_id") or 1
    api_key = _resolve_gemini_api_key(company_id=company_id)

    if not genai:
        raise HTTPException(status_code=500, detail="Thư viện google-generativeai chưa được cài đặt.")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY chưa được cấu hình trong .env hoặc Cài đặt AI. Vui lòng dùng trình duyệt Chrome/Edge để nhận diện giọng nói trực tiếp hoặc thêm GEMINI_API_KEY.",
        )

    clean_mime = "audio/webm" if raw_ct in ("", "video/webm") else raw_ct

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", FutureWarning)
            genai.configure(api_key=api_key)

            prompt = (
                "Hãy chuyển đoạn ghi âm tiếng Việt này thành văn bản. "
                "Chỉ trả về đúng nội dung văn bản tiếng Việt nghe được, không thêm bất kỳ lời giải thích hay định dạng nào."
            )
            audio_part = {"mime_type": clean_mime, "data": content}

            last_err = None
            text = ""
            for model_name in ("gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-flash-latest", "gemini-1.5-flash"):
                try:
                    model = genai.GenerativeModel(model_name)
                    response = model.generate_content([prompt, audio_part])
                    text = (getattr(response, "text", "") or "").strip()
                    if text:
                        break
                except Exception as model_err:
                    last_err = model_err
                    continue

            if not text and last_err is not None:
                raise last_err

            return {"text": text, "ok": True}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi chuyển đổi giọng nói: {str(e)}")


@router.post("/transcribe-test")
async def api_transcribe_test(
    audio: UploadFile = File(...),
):
    """Test endpoint without authentication to isolate upload status."""
    content = await audio.read()
    return {"status": "ok", "filename": audio.filename, "size": len(content)}
