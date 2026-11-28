const { useState, useEffect, useRef, useMemo } = React;

// ==================== 12. AI ASSISTANT VIEW (GEMINI-STYLE MULTI-CONVERSATION & VOICE) ====================
function AiAssistantView({ user, preloadedPrompt, clearPreloaded, onNavigate, showToast }) {
  const [conversations, setConversations] = useState([]);
  const [activeConvId, setActiveConvId] = useState(null);
  const [convSearch, setConvSearch] = useState('');
  const [editingConvId, setEditingConvId] = useState(null);
  const [editingTitle, setEditingTitle] = useState('');
  const [deleteTargetConv, setDeleteTargetConv] = useState(null);

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [lastAction, setLastAction] = useState(null);
  const [activeProposal, setActiveProposal] = useState(null);
  const [deciding, setDeciding] = useState(false);
  const [confirmClear, setConfirmClear] = useState(false);
  const [voiceError, setVoiceError] = useState(null);
  const [interimVoice, setInterimVoice] = useState('');
  const [autoSendVoice, setAutoSendVoice] = useState(true);
  const baseInputBeforeVoiceRef = useRef('');
  const messagesEndRef = useRef(null);

  const uid = user?.id || 1;

  // Hàm loại bỏ markdown formatting để hiển thị text thuần túy
  const stripMarkdown = (text) => {
    if (!text) return '';
    return text
      .replace(/\*\*([^*]+)\*\*/g, '$1')
      .replace(/\*([^*]+)\*/g, '$1')
      .replace(/^#{1,6}\s+/gm, '')
      .replace(/`([^`]+)`/g, '$1')
      .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
      .replace(/^[-*+]\s+/gm, '• ')
      .replace(/^\d+\.\s+/gm, '')
      .trim();
  };

  const loadConversationData = async (targetConvId = activeConvId) => {
    try {
      const qs = new URLSearchParams({ user_id: String(uid) });
      if (targetConvId) qs.set('conversation_id', String(targetConvId));
      const d = await apiFetch(`/api/ai/messages?${qs.toString()}`);
      if (Array.isArray(d.conversations)) {
        setConversations(d.conversations);
      }
      if (d.conversation_id) {
        setActiveConvId(d.conversation_id);
      }
      setMessages(d.messages || []);
    } catch {}
  };

  useEffect(() => {
    loadConversationData(null);
  }, [uid]);

  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: 'smooth', block: 'end' });
    }
  }, [messages.length, loading]);

  const handleSelectConversation = async (convId) => {
    if (convId === activeConvId || loading) return;
    setActiveConvId(convId);
    setLastAction(null);
    setActiveProposal(null);
    setEditingConvId(null);
    await loadConversationData(convId);
  };

  const handleNewConversation = async () => {
    if (loading) return;
    try {
      const res = await apiFetch('/api/ai/conversations', {
        method: 'POST',
        body: JSON.stringify({
          title: 'Cuộc trò chuyện mới',
          user_id: uid,
        }),
      });
      if (res.conversations) setConversations(res.conversations);
      if (res.conversation?.id) {
        setActiveConvId(res.conversation.id);
      }
      setMessages([]);
      setLastAction(null);
      setActiveProposal(null);
      setInput('');
      showToast('✨ Đã tạo cuộc trò chuyện mới!', 'success');
    } catch (err) {
      showToast(err.message, 'error');
    }
  };

  const startRenameConversation = (conv, e) => {
    if (e) e.stopPropagation();
    setEditingConvId(conv.id);
    setEditingTitle(conv.title || '');
  };

  const submitRenameConversation = async (convId, e) => {
    if (e) {
      e.preventDefault();
      e.stopPropagation();
    }
    const clean = (editingTitle || '').trim();
    if (!clean) {
      showToast('Tên cuộc hội thoại không được để trống.', 'error');
      return;
    }
    try {
      const res = await apiFetch(`/api/ai/conversations/${convId}`, {
        method: 'PATCH',
        body: JSON.stringify({ title: clean, user_id: uid }),
      });
      if (res.conversations) setConversations(res.conversations);
      setEditingConvId(null);
      showToast('✏️ Đã đổi tên cuộc hội thoại!', 'success');
    } catch (err) {
      showToast(err.message, 'error');
    }
  };

  const confirmDeleteConversation = async () => {
    if (!deleteTargetConv) return;
    const targetId = deleteTargetConv.id;
    setDeleteTargetConv(null);
    try {
      const res = await apiFetch(`/api/ai/conversations/${targetId}?user_id=${uid}`, {
        method: 'DELETE',
      });
      const nextConvs = res.conversations || [];
      setConversations(nextConvs);
      const nextActiveId = res.active_conversation_id || (nextConvs[0]?.id ?? null);
      setActiveConvId(nextActiveId);
      setMessages(res.messages || []);
      setLastAction(null);
      setActiveProposal(null);
      showToast('🗑️ Đã xóa cuộc hội thoại!', 'info');
    } catch (err) {
      showToast(err.message, 'error');
    }
  };

  const sendMessage = async (text) => {
    const fallbackText = interimVoice
      ? `${baseInputBeforeVoiceRef.current ? baseInputBeforeVoiceRef.current.trimEnd() + ' ' : ''}${interimVoice}`
      : input;
    const q = (text !== undefined && text !== null ? String(text) : fallbackText).trim();
    if (!q || loading) return;
    if (voice && voice.state === 'recording' && typeof voice.cancel === 'function') {
      voice.cancel();
    }
    setInterimVoice('');
    baseInputBeforeVoiceRef.current = '';
    setInput('');
    setLoading(true);
    try {
      const res = await apiFetch('/api/ai/chat', {
        method: 'POST',
        body: JSON.stringify({
          query: q,
          user_id: uid,
          conversation_id: activeConvId,
        }),
      });
      setMessages(res.messages || []);
      if (res.conversation_id) setActiveConvId(res.conversation_id);
      if (Array.isArray(res.conversations)) {
        setConversations(res.conversations);
      } else {
        loadConversationData(res.conversation_id || activeConvId);
      }
      setLastAction(res.action || null);
      if (res.proposal) {
        setActiveProposal(res.proposal);
      }
      if (res.status === 'needs_clarification') {
        showToast('Vui lòng cung cấp thêm thông tin theo hướng dẫn.', 'info');
      }
    } catch (err) {
      showToast(err.message, 'error');
    } finally {
      setLoading(false);
    }
  };

  // Voice recorder hook (Hybrid Web Speech API vi-VN + Backend Gemini fallback)
  const useVoiceHook = window.useVoiceRecorder || (() => ({ supported: false, state: 'idle', start: () => { }, stop: () => { }, cancel: () => { } }));
  const voice = useVoiceHook({
    onTranscript: (text) => {
      setVoiceError(null);
      setInterimVoice('');
      const prefix = baseInputBeforeVoiceRef.current.trim();
      const fullQuery = prefix ? `${prefix} ${text.trim()}` : text.trim();
      baseInputBeforeVoiceRef.current = '';
      if (!fullQuery) return;
      if (autoSendVoice) {
        sendMessage(fullQuery);
      } else {
        setInput(fullQuery);
        showToast('🎤 Đã điền giọng nói vào ô chat. Bấm Gửi để thực hiện!', 'success');
      }
    },
    onInterim: (liveText) => {
      setInterimVoice(liveText || '');
      if (liveText) {
        const prefix = baseInputBeforeVoiceRef.current.trim();
        setInput(prefix ? `${prefix} ${liveText}` : liveText);
      }
    },
    onError: (errorMsg) => {
      setInterimVoice('');
      setVoiceError(errorMsg);
      showToast(errorMsg, 'error');
    },
  });

  const handleDecision = async (action) => {
    if (!activeProposal || deciding) return;
    setDeciding(true);
    try {
      const res = await apiFetch(`/api/ai/proposals/${activeProposal.id}/decision`, {
        method: 'POST',
        body: JSON.stringify({
          action,
          expected_version: activeProposal.version || 1,
          request_id: `req_${Date.now()}`,
        }),
      });
      showToast(res.message, action === 'approve' ? 'success' : 'info');
      setActiveProposal((prev) => ({
        ...prev,
        status: action === 'approve' ? 'APPROVED' : 'REJECTED',
      }));
      loadConversationData(activeConvId);
    } catch (err) {
      showToast(err.message, 'error');
    } finally {
      setDeciding(false);
    }
  };

  const resetChat = async () => {
    setConfirmClear(false);
    try {
      const qs = new URLSearchParams({ user_id: String(uid) });
      if (activeConvId) qs.set('conversation_id', String(activeConvId));
      await apiFetch(`/api/ai/messages?${qs.toString()}`, { method: 'DELETE' });
      setLastAction(null);
      setActiveProposal(null);
      await loadConversationData(activeConvId);
      showToast('Đã làm mới nội dung cuộc hội thoại hiện tại & reset state đồ thị AI.');
    } catch (err) {
      showToast(err.message, 'error');
    }
  };

  useEffect(() => {
    if (preloadedPrompt) {
      sendMessage(preloadedPrompt);
      clearPreloaded();
    }
  }, [preloadedPrompt]);

  const canApprove = ['Admin', 'Manager'].includes(user?.role || '');
  const activeConv = useMemo(
    () => conversations.find((c) => c.id === activeConvId) || conversations[0] || null,
    [conversations, activeConvId]
  );
  const filteredConversations = useMemo(() => {
    const kw = convSearch.trim().toLowerCase();
    if (!kw) return conversations;
    return conversations.filter(
      (c) =>
        (c.title || '').toLowerCase().includes(kw) ||
        (c.last_message_preview || '').toLowerCase().includes(kw)
    );
  }, [conversations, convSearch]);

  return (
    <>
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5">
        {/* CỘT TRÁI: SIDEBAR LỊCH SỬ HỘI THOẠI KIỂU GEMINI WEB */}
        <div className="lg:col-span-3 eco-card-glow bg-white p-4 rounded-3xl border border-sky-100 shadow-sm flex flex-col justify-between h-[clamp(360px,72dvh,720px)]">
          <div className="space-y-3 flex-1 flex flex-col min-h-0">
            <button
              type="button"
              onClick={handleNewConversation}
              disabled={loading}
              className="w-full py-2.5 px-4 rounded-2xl bg-gradient-to-r from-brand-600 to-emerald-500 hover:shadow-md text-white text-xs font-extrabold flex items-center justify-center gap-2 transition disabled:opacity-50"
            >
              <i className="fa-solid fa-plus"></i>
              <span>Cuộc trò chuyện mới</span>
            </button>

            <div className="relative">
              <i className="fa-solid fa-magnifying-glass absolute left-3 top-1/2 -translate-y-1/2 text-slate-400 text-[11px]"></i>
              <input
                value={convSearch}
                onChange={(e) => setConvSearch(e.target.value)}
                placeholder="Tìm lịch sử trò chuyện..."
                className="w-full pl-8 pr-3 py-2 text-xs rounded-xl border border-sky-100 bg-slate-50/80 focus:bg-white focus:outline-none focus:border-brand-500"
              />
            </div>

            <div className="flex items-center justify-between px-1 pt-1">
              <span className="text-[10px] font-extrabold uppercase tracking-wider text-slate-400">
                Lịch sử gần đây ({filteredConversations.length})
              </span>
            </div>

            <div className="overflow-y-auto space-y-1.5 custom-scrollbar pr-1 flex-1">
              {filteredConversations.map((conv) => {
                const isSelected = conv.id === (activeConv?.id ?? activeConvId);
                const isEditing = editingConvId === conv.id;

                return (
                  <div
                    key={conv.id}
                    onClick={() => !isEditing && handleSelectConversation(conv.id)}
                    className={`group rounded-2xl p-2.5 border transition cursor-pointer ${
                      isSelected
                        ? 'bg-emerald-50/90 border-brand-300 shadow-xs'
                        : 'bg-slate-50/50 hover:bg-sky-50/60 border-transparent hover:border-sky-100'
                    }`}
                  >
                    {isEditing ? (
                      <form onSubmit={(e) => submitRenameConversation(conv.id, e)} onClick={(e) => e.stopPropagation()} className="space-y-1.5">
                        <input
                          autoFocus
                          value={editingTitle}
                          onChange={(e) => setEditingTitle(e.target.value)}
                          onKeyDown={(e) => {
                            if (e.key === 'Escape') setEditingConvId(null);
                          }}
                          className="w-full px-2.5 py-1.5 text-xs font-bold rounded-xl border border-brand-400 bg-white focus:outline-none"
                          placeholder="Nhập tên cuộc hội thoại..."
                        />
                        <div className="flex justify-end gap-1.5">
                          <button
                            type="button"
                            onClick={() => setEditingConvId(null)}
                            className="px-2.5 py-1 rounded-lg border border-slate-200 bg-white text-[10px] font-bold text-slate-600 hover:bg-slate-100"
                          >
                            Hủy
                          </button>
                          <button
                            type="submit"
                            className="px-2.5 py-1 rounded-lg bg-brand-600 text-white text-[10px] font-bold hover:bg-brand-700"
                          >
                            Lưu tên
                          </button>
                        </div>
                      </form>
                    ) : (
                      <div className="flex items-start justify-between gap-1.5">
                        <div className="min-w-0 flex-1">
                          <div className={`text-xs font-bold truncate flex items-center gap-1.5 ${isSelected ? 'text-brand-900' : 'text-slate-800'}`}>
                            <i className={`fa-regular fa-message text-[11px] shrink-0 ${isSelected ? 'text-brand-600' : 'text-slate-400'}`}></i>
                            <span className="truncate">{conv.title || `Hội thoại #${conv.id}`}</span>
                          </div>
                          <div className="text-[10px] text-slate-500 truncate mt-0.5 pl-4">
                            {conv.last_message_preview || 'Chưa có tin nhắn'}
                          </div>
                          <div className="text-[10px] text-slate-400 mt-1 pl-4 flex items-center gap-2">
                            <span>{conv.message_count || 0} tin nhắn</span>
                          </div>
                        </div>

                        <div className={`flex items-center gap-1 shrink-0 ${isSelected ? 'opacity-100' : 'opacity-70 group-hover:opacity-100'}`}>
                          <button
                            type="button"
                            title="Đổi tên cuộc hội thoại"
                            onClick={(e) => startRenameConversation(conv, e)}
                            className="w-6 h-6 rounded-lg hover:bg-white border border-transparent hover:border-slate-200 text-slate-500 hover:text-brand-700 flex items-center justify-center text-[11px] transition"
                          >
                            <i className="fa-solid fa-pen"></i>
                          </button>
                          <button
                            type="button"
                            title="Xóa cuộc hội thoại này"
                            onClick={(e) => {
                              e.stopPropagation();
                              setDeleteTargetConv(conv);
                            }}
                            className="w-6 h-6 rounded-lg hover:bg-red-50 border border-transparent hover:border-red-200 text-slate-400 hover:text-red-600 flex items-center justify-center text-[11px] transition"
                          >
                            <i className="fa-solid fa-trash-can"></i>
                          </button>
                        </div>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>

          <div className="pt-3 mt-2 border-t border-sky-100 text-[11px] text-slate-500 flex items-center justify-between">
            <span>💾 Tự động lưu TiDB Cloud</span>
            <span className="font-mono text-[10px] bg-emerald-50 text-brand-700 px-2 py-0.5 rounded-full font-bold">
              Thread #{activeConv?.id || 1}
            </span>
          </div>
        </div>

        {/* CỘT GIỮA: KHUNG CHAT MULTI-AGENT CHÍNH */}
        <div className="lg:col-span-6 eco-card-glow bg-white p-4 sm:p-5 rounded-3xl border border-sky-100 shadow-sm flex flex-col justify-between h-[clamp(440px,72dvh,720px)]">
          <div className="flex flex-wrap items-center justify-between gap-2 pb-3 mb-3 border-b border-sky-100">
            <div className="flex items-center gap-2 min-w-0">
              <span className="w-2 h-2 rounded-full bg-brand-500 pulse-dot shrink-0"></span>
              <span className="text-xs font-extrabold text-slate-800 truncate">
                {activeConv?.title || 'Cuộc trò chuyện mới'}
              </span>
              {activeConv && (
                <button
                  type="button"
                  title="Đổi tên cuộc hội thoại này"
                  onClick={(e) => startRenameConversation(activeConv, e)}
                  className="text-slate-400 hover:text-brand-600 text-xs px-1.5 py-0.5 rounded-lg hover:bg-slate-100 transition shrink-0"
                >
                  <i className="fa-solid fa-pen text-[10px]"></i>
                </button>
              )}
            </div>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setConfirmClear(true)}
                title="Làm trống tin nhắn trong cuộc hội thoại này"
                className="px-3 py-1.5 rounded-full bg-sky-50 hover:bg-amber-50 border border-sky-200 hover:border-amber-200 text-[11px] font-bold text-slate-600 hover:text-amber-700 transition"
              >
                🔄 Làm mới
              </button>
              {activeConv && (
                <button
                  type="button"
                  onClick={() => setDeleteTargetConv(activeConv)}
                  title="Xóa cuộc hội thoại này"
                  className="px-3 py-1.5 rounded-full bg-rose-50 hover:bg-rose-100 border border-rose-200 text-[11px] font-bold text-rose-600 transition"
                >
                  🗑️ Xóa
                </button>
              )}
            </div>
          </div>

          <div className="overflow-y-auto space-y-4 custom-scrollbar pr-2 flex-1">
            {messages.length === 0 && !loading ? (
              <div className="h-full flex flex-col items-center justify-center text-center p-6 text-slate-500 space-y-2">
                <div className="w-12 h-12 rounded-2xl bg-emerald-50 border border-emerald-200 text-brand-600 flex items-center justify-center text-xl">
                  🤖
                </div>
                <div className="text-sm font-extrabold text-slate-800">
                  Xin chào {user?.name || 'bạn'}, tôi có thể giúp gì hôm nay?
                </div>
                <p className="text-xs text-slate-500 max-w-md m-0">
                  Mỗi cuộc trò chuyện có bộ nhớ ngữ cảnh LangGraph riêng biệt. Bạn có thể gõ câu hỏi, chọn kịch bản bên phải, hoặc bấm <strong>🎤 Nói</strong> để ra lệnh bằng giọng nói.
                </p>
              </div>
            ) : (
              messages.map((m, idx) => (
                <div key={m.id || idx} className={`flex flex-col ${m.sender === 'user' ? 'items-end' : 'items-start'}`}>
                  <div
                    className={`max-w-[92%] sm:max-w-[85%] p-3.5 sm:p-4 rounded-2xl text-xs whitespace-pre-line leading-relaxed ${
                      m.sender === 'user'
                        ? 'bg-emerald-100 text-text-main font-semibold rounded-br-none border border-emerald-200'
                        : 'bg-sky-50/60 text-text-main rounded-bl-none border border-sky-100'
                    }`}
                  >
                    {stripMarkdown(m.content)}
                  </div>
                  {m.trace && m.trace.length > 0 && (
                    <details className="mt-1.5 max-w-[92%] sm:max-w-[85%] bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-[11px] text-slate-600">
                      <summary className="font-bold cursor-pointer text-brand-700">
                        🔍 Chuỗi điều phối đồ thị LangGraph ({m.trace.length} bước)
                      </summary>
                      <ul className="mt-1.5 space-y-1 list-disc pl-4">
                        {m.trace.map((st, sIdx) => (
                          <li key={sIdx}>
                            <strong>{st.agent}:</strong> {st.action}
                          </li>
                        ))}
                      </ul>
                    </details>
                  )}
                </div>
              ))
            )}

            {loading && (
              <div className="text-xs text-brand-600 font-bold animate-pulse flex items-center gap-2">
                <span>🤖</span>
                <span>LangGraph đang điều phối Multi-Agent (Intent ➔ Slots ➔ Routing ➔ Finance & ESG)...</span>
              </div>
            )}

            {/* BẢN DUYỆT ĐỀ XUẤT PROPOSAL (HUMAN-IN-THE-LOOP) */}
            {activeProposal && (
              <div className="p-4 rounded-2xl bg-gradient-to-r from-emerald-50 to-teal-50 border border-brand-200 shadow-sm mt-3 space-y-2">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <span className="text-sm">📋</span>
                    <strong className="text-xs text-brand-900 font-extrabold">
                      Bản đề xuất phê duyệt: {activeProposal.proposal_code}
                    </strong>
                  </div>
                  <span
                    className={`text-[10px] font-bold px-2.5 py-0.5 rounded-full ${
                      activeProposal.status === 'APPROVED'
                        ? 'bg-emerald-100 text-emerald-800 border border-emerald-300'
                        : activeProposal.status === 'REJECTED'
                        ? 'bg-rose-100 text-rose-800 border border-rose-300'
                        : activeProposal.status === 'STALE'
                        ? 'bg-amber-100 text-amber-800 border border-amber-300'
                        : 'bg-sky-100 text-sky-800 border border-sky-300 animate-pulse'
                    }`}
                  >
                    {activeProposal.status}
                  </span>
                </div>
                <p className="text-xs text-slate-700 m-0">{activeProposal.summary}</p>

                {activeProposal.status === 'PENDING' && (
                  <div className="flex items-center gap-2 pt-2 border-t border-brand-100">
                    {canApprove ? (
                      <>
                        <button
                          onClick={() => handleDecision('approve')}
                          disabled={deciding}
                          className="px-4 py-1.5 rounded-full bg-brand-600 hover:bg-brand-700 text-white text-xs font-bold shadow-sm transition disabled:opacity-50"
                        >
                          ✓ Duyệt & Áp dụng ngay
                        </button>
                        <button
                          onClick={() => handleDecision('reject')}
                          disabled={deciding}
                          className="px-4 py-1.5 rounded-full bg-white hover:bg-rose-50 border border-slate-300 hover:border-rose-300 text-slate-700 hover:text-rose-600 text-xs font-bold transition disabled:opacity-50"
                        >
                          ✕ Từ chối
                        </button>
                      </>
                    ) : (
                      <span className="text-[11px] text-amber-700 italic">
                        🔒 Vai trò '{user?.role || 'Auditor'}' chỉ có quyền xem. Cần vai trò Admin hoặc Manager để phê duyệt.
                      </span>
                    )}
                  </div>
                )}

                {activeProposal.status === 'APPROVED' && (
                  <div className="flex items-center gap-2 pt-1 text-[11px] text-emerald-700 font-semibold">
                    <span>✓ Đã lưu vào hệ thống và kích hoạt trạng thái giao hàng.</span>
                    <button
                      onClick={() => onNavigate('routing')}
                      className="text-brand-700 underline font-bold hover:text-brand-900"
                    >
                      Mở trang Lộ trình xem xe →
                    </button>
                  </div>
                )}
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {lastAction && (
            <div className="pt-2">
              <button
                onClick={() => onNavigate(lastAction.target_page === 'route_planner' ? 'routing' : lastAction.target_page)}
                className="px-4 py-1.5 rounded-full bg-emerald-50 border border-brand-300 text-brand-700 text-xs font-bold hover:bg-brand-600 hover:text-white transition"
              >
                ⚡ {lastAction.label} →
              </button>
            </div>
          )}

          {voice.state === 'recording' && (
            <div className="mt-2 px-3.5 py-2 rounded-2xl bg-red-50 border border-red-200 flex items-center justify-between text-xs text-red-700">
              <div className="flex items-center gap-2 truncate">
                <span className="w-2 h-2 rounded-full bg-red-500 animate-ping shrink-0"></span>
                <span className="font-bold shrink-0">Đang nghe (Tiếng Việt):</span>
                <span className="italic truncate text-slate-700">{interimVoice || input || 'Hãy nói câu hỏi của bạn vào microphone...'}</span>
              </div>
              <button
                type="button"
                onClick={() => voice.stop()}
                className="ml-2 px-3 py-1 rounded-full bg-red-600 text-white text-[11px] font-bold shrink-0 hover:bg-red-700"
              >
                {autoSendVoice ? '🛑 Dừng & Gửi ngay' : '🛑 Hoàn tất'}
              </button>
            </div>
          )}

          <div className="pt-3 mt-2 border-t border-sky-100 flex flex-wrap sm:flex-nowrap items-center gap-2">
            <input
              value={input}
              onChange={(e) => {
                setInput(e.target.value);
                if (voice.state !== 'recording') {
                  baseInputBeforeVoiceRef.current = e.target.value;
                }
              }}
              onKeyDown={(e) => e.key === 'Enter' && !e.shiftKey && sendMessage()}
              placeholder={voice.state === 'recording' ? '🎤 Đang nghe trực tiếp... nói xong bấm Dừng hoặc Enter để gửi' : voice.state === 'transcribing' ? '⏳ Đang chuyển giọng nói thành chữ...' : 'Hỏi về SKU, kho hàng hoặc lộ trình (VD: Kiểm tra tồn SKU-003)...'}
              disabled={loading || voice.state === 'transcribing'}
              className="flex-1 min-w-[180px] text-xs px-4 py-3 rounded-full border border-sky-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:border-brand-500 disabled:opacity-60"
            />
            {voice.supported && (
              <>
                <button
                  type="button"
                  onClick={() => {
                    setVoiceError(null);
                    if (voice.state === 'recording') {
                      voice.stop();
                    } else {
                      baseInputBeforeVoiceRef.current = input;
                      voice.start();
                    }
                  }}
                  disabled={loading || voice.state === 'transcribing'}
                  title={voice.state === 'recording' ? 'Dừng ghi âm và gửi lệnh' : 'Nhấn để nói tiếng Việt'}
                  className={`px-4 py-3 rounded-full font-bold text-xs shadow-sm transition disabled:opacity-50 shrink-0 ${
                    voice.state === 'recording'
                      ? 'bg-red-500 hover:bg-red-600 text-white animate-pulse'
                      : 'bg-sky-100 hover:bg-sky-200 text-sky-700 border border-sky-300'
                  }`}
                >
                  {voice.state === 'transcribing' ? (
                    <>⏳ Đang xử lý...</>
                  ) : voice.state === 'recording' ? (
                    <>{autoSendVoice ? '🛑 Dừng & Gửi' : '🛑 Dừng'}</>
                  ) : (
                    <>🎤 Nói</>
                  )}
                </button>
                <label
                  title="Tự động gửi câu lệnh vào khung chat ngay sau khi nói xong"
                  className="hidden xl:inline-flex items-center gap-1 text-[11px] font-semibold text-slate-600 cursor-pointer select-none px-1 shrink-0"
                >
                  <input
                    type="checkbox"
                    checked={autoSendVoice}
                    onChange={(e) => setAutoSendVoice(e.target.checked)}
                    className="rounded border-slate-300 text-brand-600 focus:ring-brand-500"
                  />
                  <span>Tự gửi</span>
                </label>
              </>
            )}
            <button
              type="button"
              onClick={() => sendMessage()}
              disabled={loading || voice.state === 'transcribing'}
              className="bg-gradient-to-r from-brand-600 to-emerald-500 hover:shadow-lg text-white px-5 py-3 rounded-full font-bold text-xs shadow-sm transition disabled:opacity-50 shrink-0"
            >
              Gửi
            </button>
          </div>
        </div>

        {/* CỘT PHẢI: KỊCH BẢN MẪU & TRẠNG THÁI LANGGRAPH */}
        <div className="lg:col-span-3 eco-card-glow bg-white p-5 rounded-3xl border border-sky-100 shadow-sm space-y-4 h-fit">
          <h4 className="font-extrabold text-sm m-0">✨ Kịch bản hỏi nhanh</h4>
          <div className="space-y-2">
            {[
              'Kiểm tra tồn kho SKU-003 tại Kho Thủ Đức',
              'Dự báo 14 ngày cho SKU đó',
              'Tối ưu giao 5 đơn Bình Dương và so chi phí, CO2',
              'Tính lượng CO2 phát thải và báo cáo ESG tháng này',
            ].map((s, i) => (
              <button
                key={i}
                onClick={() => sendMessage(s)}
                className="w-full text-left p-3 rounded-2xl bg-sky-50/60 hover:bg-emerald-50 border border-sky-100 hover:border-emerald-200 text-xs font-semibold flex justify-between items-center transition"
              >
                <span>💬 {s}</span>
                <span className="text-brand-600 ml-2">→</span>
              </button>
            ))}
          </div>
          <div className="bg-emerald-50 border border-emerald-200 p-3.5 rounded-2xl text-[11px] text-brand-900 leading-relaxed space-y-1.5">
            <div>
              <strong>Quản lý Đa Hội Thoại (Gemini Style):</strong>
            </div>
            <ul className="list-disc pl-4 m-0 space-y-1">
              <li>Tự động đặt tên hội thoại theo câu hỏi đầu tiên.</li>
              <li>Mỗi hội thoại có bộ nhớ <code>confirmed_slots</code> độc lập.</li>
              <li>Bấm <strong>✏️</strong> để đổi tên hoặc <strong>🗑️</strong> để xóa từng cuộc trò chuyện.</li>
            </ul>
          </div>
        </div>
      </div>

      <ConfirmModal
        open={confirmClear}
        title="Làm mới cuộc hội thoại hiện tại"
        message={`Xóa các tin nhắn trong "${activeConv?.title || 'cuộc hội thoại này'}" và reset state đồ thị Multi-Agent của phiên này?`}
        confirmText="Làm mới ngay"
        onCancel={() => setConfirmClear(false)}
        onConfirm={resetChat}
      />

      <ConfirmModal
        open={!!deleteTargetConv}
        title="Xóa cuộc hội thoại"
        message={`Bạn có chắc chắn muốn xóa vĩnh viễn cuộc hội thoại "${deleteTargetConv?.title || ''}" cùng toàn bộ tin nhắn bên trong không?`}
        confirmText="Xóa hội thoại"
        onCancel={() => setDeleteTargetConv(null)}
        onConfirm={confirmDeleteConversation}
      />
    </>
  );
}

Object.assign(window, { AiAssistantView });
