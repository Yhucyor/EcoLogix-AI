"""
EcoLogix AI - Stateful Multi-Agent AI Service (PR 4, 5, 6)
Điều phối đồ thị LangGraph Stateful Multi-Agent System, quản lý đa phiên hội thoại (kiểu Gemini Web: Tạo mới, Đổi tên, Xóa, Chuyển phiên) và lưu trữ checkpoint bền vững.
"""
import json
import uuid
from typing import List, Dict, Any, Optional, Tuple

from backend.database.connection import execute_query, execute_insert, execute_update, rows_to_dicts
from backend.agents.graph import build_ecologix_graph
from backend.services.checkpoint_service import DbCheckpointer
from backend.utils.helpers import log_activity

DEFAULT_NEW_TITLES = ("Cuộc trò chuyện mới", "Phiên điều hành EcoLogix AI")


class AgentQueryResult(dict):
    """
    Dict chứa kết quả LangGraph đầy đủ, đồng thời hỗ trợ giải nén tuple 3 phần tử
    (trace, reply, action) cho các hàm gọi cũ hoặc test cũ.
    """
    def __iter__(self):
        return iter((self.get("trace", []), self.get("reply", ""), self.get("action")))


def _generate_auto_title(user_query: str) -> str:
    cleaned = " ".join((user_query or "").strip().split())
    if not cleaned:
        return "Cuộc trò chuyện mới"
    return cleaned if len(cleaned) <= 46 else cleaned[:43].rstrip() + "..."


def list_user_conversations(user_id: int = 1) -> List[Dict[str, Any]]:
    """Lấy danh sách tất cả cuộc hội thoại của người dùng kèm số tin nhắn và tin nhắn gần nhất."""
    rows = rows_to_dicts(execute_query(
        """
        SELECT c.id,
               c.user_id,
               c.title,
               c.created_at,
               COUNT(m.id) AS message_count,
               MAX(m.id) AS last_msg_id
        FROM ai_conversations c
        LEFT JOIN ai_messages m ON m.conversation_id = c.id
        WHERE c.user_id = ?
        GROUP BY c.id, c.user_id, c.title, c.created_at
        ORDER BY COALESCE(MAX(m.id), 0) DESC, c.id DESC;
        """,
        (user_id,),
    ))
    if not rows:
        conv_id = execute_insert(
            "INSERT INTO ai_conversations (user_id, title) VALUES (?, 'Cuộc trò chuyện mới');",
            (user_id,),
        )
        rows = rows_to_dicts(execute_query(
            "SELECT id, user_id, title, created_at, 0 AS message_count, NULL AS last_msg_id FROM ai_conversations WHERE id = ?;",
            (conv_id,),
        ))

    result = []
    for r in rows:
        cid = int(r["id"])
        preview = ""
        if r.get("last_msg_id"):
            last_rows = rows_to_dicts(execute_query(
                "SELECT content, sender FROM ai_messages WHERE id = ?;",
                (r["last_msg_id"],),
            ))
            if last_rows:
                raw_txt = " ".join(str(last_rows[0].get("content") or "").split())
                preview = raw_txt[:60] + ("..." if len(raw_txt) > 60 else "")
        result.append({
            "id": cid,
            "user_id": r.get("user_id") or user_id,
            "title": r.get("title") or f"Hội thoại #{cid}",
            "created_at": r.get("created_at"),
            "message_count": int(r.get("message_count") or 0),
            "last_message_preview": preview,
            "thread_id": f"thread_u{user_id}_conv_{cid}",
        })
    return result


def get_or_create_default_conversation(user_id: int = 1) -> Tuple[int, str]:
    convs = list_user_conversations(user_id=user_id)
    first = convs[0]
    return int(first["id"]), str(first["thread_id"])


def create_conversation(user_id: int = 1, title: Optional[str] = None) -> Dict[str, Any]:
    """Tạo một cuộc hội thoại mới độc lập (như nút + New Chat trên Gemini Web)."""
    clean_title = (title or "").strip() or "Cuộc trò chuyện mới"
    conv_id = execute_insert(
        "INSERT INTO ai_conversations (user_id, title) VALUES (?, ?);",
        (user_id, clean_title),
    )
    log_activity(user_id, "AI_CREATE_CONVERSATION", "ai_conversations", conv_id, f"Tạo hội thoại AI: {clean_title}")
    rows = rows_to_dicts(execute_query(
        "SELECT id, user_id, title, created_at FROM ai_conversations WHERE id = ?;",
        (conv_id,),
    ))
    row = rows[0] if rows else {"id": conv_id, "user_id": user_id, "title": clean_title, "created_at": None}
    return {
        "id": int(row["id"]),
        "user_id": user_id,
        "title": row["title"],
        "created_at": row.get("created_at"),
        "message_count": 0,
        "last_message_preview": "",
        "thread_id": f"thread_u{user_id}_conv_{conv_id}",
    }


def rename_conversation(conversation_id: int, title: str, user_id: int = 1) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
    """Đổi tên cuộc hội thoại theo yêu cầu người dùng."""
    clean_title = (title or "").strip()
    if not clean_title:
        return False, "Tên cuộc hội thoại không được để trống.", None
    existing = rows_to_dicts(execute_query(
        "SELECT id, user_id FROM ai_conversations WHERE id = ?;",
        (conversation_id,),
    ))
    if not existing:
        return False, "Không tìm thấy cuộc hội thoại.", None
    execute_update(
        "UPDATE ai_conversations SET title = ? WHERE id = ?;",
        (clean_title[:120], conversation_id),
    )
    log_activity(user_id, "AI_RENAME_CONVERSATION", "ai_conversations", conversation_id, f"Đổi tên hội thoại thành: {clean_title[:60]}")
    convs = list_user_conversations(user_id=user_id)
    updated = next((c for c in convs if c["id"] == int(conversation_id)), None)
    return True, "Đã đổi tên cuộc hội thoại!", updated


def delete_single_conversation(conversation_id: int, user_id: int = 1, company_id: int = 1) -> Tuple[bool, str, List[Dict[str, Any]]]:
    """Xóa một cuộc hội thoại cụ thể cùng tin nhắn và state checkpoint của nó."""
    existing = rows_to_dicts(execute_query(
        "SELECT id, user_id, title FROM ai_conversations WHERE id = ?;",
        (conversation_id,),
    ))
    if not existing:
        return False, "Không tìm thấy cuộc hội thoại cần xóa.", list_user_conversations(user_id=user_id)

    owner_uid = existing[0].get("user_id") or user_id
    for uid_candidate in {user_id, owner_uid}:
        thread_id = f"thread_u{uid_candidate}_conv_{conversation_id}"
        try:
            checkpointer = DbCheckpointer(company_id=company_id)
            checkpointer.delete(thread_id)
        except Exception:
            pass

    execute_update("DELETE FROM ai_messages WHERE conversation_id = ?;", (conversation_id,))
    execute_update("DELETE FROM ai_conversations WHERE id = ?;", (conversation_id,))
    log_activity(user_id, "AI_DELETE_CONVERSATION", "ai_conversations", conversation_id, f"Xóa hội thoại #{conversation_id}")

    remaining = list_user_conversations(user_id=user_id)
    return True, "Đã xóa cuộc hội thoại!", remaining


def get_conversation_messages(conversation_id: Optional[int] = None, user_id: int = 1) -> List[Dict[str, Any]]:
    if conversation_id:
        check = rows_to_dicts(execute_query("SELECT id FROM ai_conversations WHERE id = ?;", (conversation_id,)))
        conv_id = int(conversation_id) if check else get_or_create_default_conversation(user_id)[0]
    else:
        conv_id, _ = get_or_create_default_conversation(user_id)

    rows = rows_to_dicts(execute_query(
        "SELECT id, sender, agent_name, content, reasoning_trace, created_at FROM ai_messages WHERE conversation_id = ? ORDER BY id ASC;",
        (conv_id,),
    ))
    messages = []
    for r in rows:
        parsed_trace = []
        if r.get("reasoning_trace"):
            try:
                parsed_trace = json.loads(r["reasoning_trace"])
            except Exception:
                parsed_trace = []
        messages.append({
            "id": r["id"],
            "conversation_id": conv_id,
            "sender": r["sender"],
            "agent_name": r.get("agent_name"),
            "content": r["content"],
            "trace": parsed_trace,
            "created_at": r["created_at"],
        })
    return messages


def process_agent_query(
    user_query: str,
    user_id: int = 1,
    conversation_id: Optional[int] = None,
    save_to_db: bool = True,
    company_id: int = 1,
    user_role: str = "Manager",
    thread_id: Optional[str] = None,
    request_id: Optional[str] = None,
) -> Dict[str, Any]:
    """Chạy LangGraph stateful workflow trên đúng cuộc hội thoại được chọn và tự động đặt tiêu đề cho cuộc hội thoại mới."""
    if conversation_id:
        check = rows_to_dicts(execute_query("SELECT id, title FROM ai_conversations WHERE id = ?;", (conversation_id,)))
        if check:
            actual_conv_id = int(conversation_id)
            curr_title = str(check[0].get("title") or "")
        else:
            actual_conv_id, _ = get_or_create_default_conversation(user_id)
            curr_title = ""
    else:
        actual_conv_id, _ = get_or_create_default_conversation(user_id)
        check = rows_to_dicts(execute_query("SELECT title FROM ai_conversations WHERE id = ?;", (actual_conv_id,)))
        curr_title = str(check[0].get("title") or "") if check else ""

    actual_thread = thread_id or f"thread_u{user_id}_conv_{actual_conv_id}"

    # Kiểm tra xem hội thoại này đã có tin nhắn user nào chưa để tự động đặt tiêu đề giống Gemini Web
    prev_msg_cnt_rows = execute_query(
        "SELECT COUNT(*) AS cnt FROM ai_messages WHERE conversation_id = ? AND sender = 'user';",
        (actual_conv_id,),
    )
    prev_user_msg_cnt = int(prev_msg_cnt_rows[0]["cnt"]) if prev_msg_cnt_rows else 0

    checkpointer = DbCheckpointer(company_id=company_id)
    graph = build_ecologix_graph(checkpointer=checkpointer)

    initial_state = {
        "query": user_query.strip(),
        "conversation_id": actual_conv_id,
        "thread_id": actual_thread,
        "company_id": company_id,
        "user_id": user_id,
        "user_role": user_role,
        "request_id": request_id,
    }

    final_state = graph.invoke(initial_state, config={"configurable": {"thread_id": actual_thread}})

    reply = final_state.get("reply", "")
    trace = final_state.get("trace", [])
    proposal = final_state.get("proposal")
    action_button = final_state.get("action")
    status = final_state.get("status", "completed")
    missing_slots = final_state.get("missing_slots", [])

    if save_to_db and user_query.strip():
        execute_insert(
            "INSERT INTO ai_messages (conversation_id, sender, agent_name, content) VALUES (?, 'user', NULL, ?);",
            (actual_conv_id, user_query.strip()),
        )
        execute_insert(
            "INSERT INTO ai_messages (conversation_id, sender, agent_name, content, reasoning_trace) VALUES (?, 'assistant', 'EcoLogix Multi-Agent System', ?, ?);",
            (actual_conv_id, reply, json.dumps(trace, ensure_ascii=False)),
        )
        # Tự động đặt tên cuộc hội thoại theo câu hỏi đầu tiên nếu vẫn đang là tên mặc định
        if prev_user_msg_cnt == 0 and (not curr_title or curr_title in DEFAULT_NEW_TITLES):
            auto_title = _generate_auto_title(user_query)
            execute_update(
                "UPDATE ai_conversations SET title = ? WHERE id = ?;",
                (auto_title, actual_conv_id),
            )
        log_activity(user_id, "AI_QUERY", "ai_messages", actual_conv_id, f"Hỏi đáp AI: {user_query[:80]}")

    return AgentQueryResult({
        "ok": True,
        "conversation_id": actual_conv_id,
        "thread_id": actual_thread,
        "run_id": final_state.get("run_id", f"run_{uuid.uuid4().hex[:8]}"),
        "status": status,
        "reply": reply,
        "trace": trace,
        "proposal": proposal,
        "action": action_button,
        "missing_slots": missing_slots,
        "confirmed_slots": final_state.get("confirmed_slots", {}),
        "messages": get_conversation_messages(conversation_id=actual_conv_id, user_id=user_id) if save_to_db else [],
        "conversations": list_user_conversations(user_id=user_id) if save_to_db else [],
    })


def clear_conversation(user_id: int = 1, company_id: int = 1, conversation_id: Optional[int] = None) -> bool:
    """Xóa tin nhắn hội thoại và xóa checkpoint state để bắt đầu phiên mới sạch ngữ cảnh."""
    if conversation_id:
        rows = execute_query("SELECT id FROM ai_conversations WHERE id = ?;", (conversation_id,))
    else:
        rows = execute_query("SELECT id FROM ai_conversations WHERE user_id = ?;", (user_id,))
    for r in rows:
        conv_id = r["id"]
        thread_id = f"thread_u{user_id}_conv_{conv_id}"
        checkpointer = DbCheckpointer(company_id=company_id)
        checkpointer.delete(thread_id)
        execute_update("DELETE FROM ai_messages WHERE conversation_id = ?;", (conv_id,))

    log_activity(user_id, "AI_CLEAR_CHAT", "ai_messages", conversation_id, "Làm mới lịch sử và reset state đồ thị AI")
    return True
