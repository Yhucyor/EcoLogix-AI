const { useState, useRef, useCallback, useEffect } = React;

// Thứ tự ưu tiên định dạng audio cho MediaRecorder (chỉ dùng khi trình duyệt không có Web Speech API)
const MIME_CANDIDATES = ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/ogg;codecs=opus"];
const AUDIO_BITS_PER_SECOND = 32000; // 32 kbps
const MAX_RECORD_MS = 120000; // 2 phút
const MIN_RECORD_MS = 400; // 0.4 giây

const getSpeechRecognitionCtor = () =>
  typeof window !== "undefined"
    ? window.SpeechRecognition || window.webkitSpeechRecognition || null
    : null;

const canRecordMedia = () =>
  typeof navigator !== "undefined" &&
  Boolean(navigator.mediaDevices?.getUserMedia) &&
  typeof MediaRecorder !== "undefined";

const canRecord = () => Boolean(getSpeechRecognitionCtor()) || canRecordMedia();

const pickMimeType = () => {
  if (typeof MediaRecorder === "undefined" || typeof MediaRecorder.isTypeSupported !== "function") {
    return "";
  }
  return MIME_CANDIDATES.find((t) => MediaRecorder.isTypeSupported(t)) || "";
};

const normalizeMimeType = (mime) => {
  const base = String(mime || "audio/webm").split(";")[0].trim().toLowerCase();
  if (base === "video/webm") return "audio/webm";
  return base || "audio/webm";
};

const extensionOf = (mime) => {
  const clean = normalizeMimeType(mime);
  if (clean.includes("mp4") || clean.includes("m4a")) return "m4a";
  if (clean.includes("ogg")) return "ogg";
  if (clean.includes("wav")) return "wav";
  if (clean.includes("mpeg") || clean.includes("mp3")) return "mp3";
  return "webm";
};

function micErrorMessage(err) {
  const name = err?.name || (err instanceof DOMException ? err.name : "");
  if (name === "NotAllowedError" || name === "SecurityError" || err === "not-allowed" || err === "service-not-allowed") {
    return "Chưa cho phép dùng microphone. Vui lòng bấm vào biểu tượng ổ khóa cạnh thanh địa chỉ để cấp quyền Microphone.";
  }
  if (name === "NotFoundError" || err === "audio-capture") {
    return "Không tìm thấy thiết bị microphone trên máy của bạn.";
  }
  return "Không mở được microphone, vui lòng kiểm tra thiết bị và thử lại.";
}

/**
 * Hook Voice-to-Text cho Chatbox EcoLogix AI:
 * - Ưu tiên 1: Sử dụng độc lập Web Speech API (SpeechRecognition 'vi-VN') trên Chrome/Edge/Safari
 *   (Tránh mở song song getUserMedia gây xung đột Microphone trên Windows).
 * - Ưu tiên 2: Nếu trình duyệt không có Web Speech API (VD: Firefox), dùng MediaRecorder gửi về /api/ai/transcribe.
 */
function useVoiceRecorder({ onTranscript, onInterim, onError }) {
  const [supported] = useState(() => canRecord());
  const [state, setState] = useState("idle"); // "idle" | "recording" | "transcribing"

  const recorderRef = useRef(null);
  const streamRef = useRef(null);
  const recognitionRef = useRef(null);
  const sessionFinalRef = useRef("");
  const sessionInterimRef = useRef("");
  const lastKnownTextRef = useRef("");
  const transcriptDeliveredRef = useRef(false);
  const chunksRef = useRef([]);
  const startedAtRef = useRef(0);
  const timerRef = useRef(null);
  const abortRef = useRef(null);
  const discardRef = useRef(false);

  // Luôn đồng bộ callbacks ngay trong lúc render để tránh stale closure
  const callbacksRef = useRef({ onTranscript, onInterim, onError });
  callbacksRef.current = { onTranscript, onInterim, onError };

  const release = useCallback(() => {
    if (timerRef.current) clearTimeout(timerRef.current);
    timerRef.current = null;
    if (recognitionRef.current) {
      try {
        recognitionRef.current.onresult = null;
        recognitionRef.current.onerror = null;
        recognitionRef.current.onend = null;
        recognitionRef.current.stop();
      } catch {}
      recognitionRef.current = null;
    }
    streamRef.current?.getTracks().forEach((track) => track.stop());
    streamRef.current = null;
    recorderRef.current = null;
  }, []);

  const finalizeSpeechTranscript = useCallback(() => {
    if (transcriptDeliveredRef.current || discardRef.current) return true;
    const combined =
      `${sessionFinalRef.current} ${sessionInterimRef.current}`.replace(/\s+/g, " ").trim() ||
      lastKnownTextRef.current.trim();
    if (combined) {
      transcriptDeliveredRef.current = true;
      if (typeof callbacksRef.current.onInterim === "function") {
        callbacksRef.current.onInterim("");
      }
      if (typeof callbacksRef.current.onTranscript === "function") {
        callbacksRef.current.onTranscript(combined);
      }
      return true;
    }
    return false;
  }, []);

  const transcribe = useCallback(async (blob, mime) => {
    const controller = new AbortController();
    abortRef.current = controller;
    setState("transcribing");

    try {
      const cleanMime = normalizeMimeType(mime);
      const cleanBlob = new Blob([blob], { type: cleanMime });
      const formData = new FormData();
      formData.append("audio", cleanBlob, `voice.${extensionOf(cleanMime)}`);

      const token =
        (typeof getAuthToken === "function" && getAuthToken()) ||
        localStorage.getItem("ecologix_token") ||
        sessionStorage.getItem("ecologix_token") ||
        "";
      const baseURL = window.ECOLOGIX_API_URL || "";

      const res = await fetch(`${baseURL}/api/ai/transcribe`, {
        method: "POST",
        body: formData,
        signal: controller.signal,
        headers: {
          ...(token ? { Authorization: `Bearer ${token}` } : {}),
        },
      });

      if (!res.ok) {
        let errDetail = `Lỗi máy chủ (${res.status})`;
        try {
          const errJson = await res.json();
          if (Array.isArray(errJson?.detail)) {
            errDetail = errJson.detail.map((d) => d.msg || JSON.stringify(d)).join("; ");
          } else {
            errDetail = errJson?.detail || errJson?.message || errDetail;
          }
        } catch {
          const errorText = await res.text().catch(() => "");
          if (errorText) errDetail = errorText;
        }
        throw new Error(errDetail);
      }

      const data = await res.json();

      if (data.text?.trim()) {
        callbacksRef.current.onTranscript(data.text.trim());
      } else {
        callbacksRef.current.onError("Không nghe rõ giọng nói, vui lòng nói rõ hơn và thử lại.");
      }
    } catch (err) {
      if (!controller.signal.aborted) {
        const errorMsg = err?.message || err?.detail || String(err);
        callbacksRef.current.onError(errorMsg);
      }
    } finally {
      abortRef.current = null;
      setState("idle");
    }
  }, []);

  // Hủy ghi âm ngay lập tức mà không gọi onTranscript (dùng khi người dùng bấm thẳng nút Gửi lúc đang ghi âm)
  const cancel = useCallback(() => {
    discardRef.current = true;
    transcriptDeliveredRef.current = true;
    abortRef.current?.abort();
    release();
    setState("idle");
  }, [release]);

  const stop = useCallback(() => {
    if (timerRef.current) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }

    // Nếu đang dùng Web Speech API
    if (recognitionRef.current) {
      const rec = recognitionRef.current;
      try {
        rec.stop();
      } catch {}
      setTimeout(() => {
        const ok = finalizeSpeechTranscript();
        release();
        setState("idle");
        if (!ok && !discardRef.current) {
          callbacksRef.current.onError("Không nhận diện được giọng nói. Vui lòng nói to và rõ hơn.");
        }
      }, 180);
      return;
    }

    // Nếu đang dùng MediaRecorder
    if (recorderRef.current && recorderRef.current.state === "recording") {
      try {
        recorderRef.current.stop();
      } catch {}
    } else {
      release();
      setState("idle");
    }
  }, [finalizeSpeechTranscript, release]);

  const start = useCallback(async () => {
    if (state !== "idle" || !canRecord()) return;

    sessionFinalRef.current = "";
    sessionInterimRef.current = "";
    lastKnownTextRef.current = "";
    transcriptDeliveredRef.current = false;
    discardRef.current = false;

    // ƯU TIÊN 1: Dùng Web Speech API trực tiếp (Chrome, Edge, Safari, Brave...)
    // Không gọi getUserMedia cùng lúc để tránh khóa kênh âm thanh trên Windows
    const SpeechCtor = getSpeechRecognitionCtor();
    if (SpeechCtor) {
      try {
        const recognition = new SpeechCtor();
        recognition.lang = "vi-VN";
        recognition.continuous = true;
        recognition.interimResults = true;
        recognition.maxAlternatives = 1;

        recognition.onresult = (event) => {
          let finalParts = "";
          let interimParts = "";
          for (let i = 0; i < event.results.length; i++) {
            const res = event.results[i];
            const piece = (res[0]?.transcript || "").trim();
            if (!piece) continue;
            if (res.isFinal) {
              finalParts = `${finalParts} ${piece}`.trim();
            } else {
              interimParts = `${interimParts} ${piece}`.trim();
            }
          }
          sessionFinalRef.current = finalParts;
          sessionInterimRef.current = interimParts;
          const liveText = `${finalParts} ${interimParts}`.replace(/\s+/g, " ").trim();
          if (liveText) {
            lastKnownTextRef.current = liveText;
            if (typeof callbacksRef.current.onInterim === "function") {
              callbacksRef.current.onInterim(liveText);
            }
          }
        };

        recognition.onerror = (event) => {
          if (discardRef.current) return;
          if (event.error === "not-allowed" || event.error === "service-not-allowed" || event.error === "audio-capture") {
            discardRef.current = true;
            release();
            setState("idle");
            callbacksRef.current.onError(micErrorMessage(event.error));
          }
        };

        recognition.onend = () => {
          if (discardRef.current) {
            release();
            setState("idle");
            return;
          }
          // Khi người dùng ngừng nói hoặc bấm Dừng, chốt văn bản và gửi đi
          const ok = finalizeSpeechTranscript();
          release();
          setState("idle");
          if (!ok && Date.now() - startedAtRef.current >= MIN_RECORD_MS) {
            callbacksRef.current.onError("Không nghe rõ giọng nói, vui lòng thử lại.");
          }
        };

        recognitionRef.current = recognition;
        startedAtRef.current = Date.now();
        recognition.start();
        setState("recording");
        timerRef.current = setTimeout(stop, MAX_RECORD_MS);
        return;
      } catch (e) {
        recognitionRef.current = null;
      }
    }

    // ƯU TIÊN 2: Fallback sang MediaRecorder + Backend /api/ai/transcribe (cho Firefox)
    if (!canRecordMedia()) {
      callbacksRef.current.onError("Trình duyệt không hỗ trợ ghi âm giọng nói.");
      return;
    }

    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({
        audio: {
          channelCount: 1,
          echoCancellation: true,
          noiseSuppression: true,
          autoGainControl: true,
        },
      });
    } catch (err) {
      release();
      setState("idle");
      callbacksRef.current.onError(micErrorMessage(err));
      return;
    }

    const mimeType = pickMimeType();
    let recorder;
    try {
      recorder = new MediaRecorder(stream, {
        ...(mimeType ? { mimeType } : {}),
        audioBitsPerSecond: AUDIO_BITS_PER_SECOND,
      });
    } catch {
      recorder = new MediaRecorder(stream);
    }

    streamRef.current = stream;
    recorderRef.current = recorder;
    chunksRef.current = [];

    recorder.ondataavailable = (e) => {
      if (e.data && e.data.size > 0) chunksRef.current.push(e.data);
    };

    recorder.onstop = () => {
      const rawMime = recorder.mimeType || mimeType || "audio/webm";
      const cleanMime = normalizeMimeType(rawMime);
      const blob = new Blob(chunksRef.current, { type: cleanMime });
      const duration = Date.now() - startedAtRef.current;
      release();

      if (discardRef.current) {
        setState("idle");
        return;
      }
      if (duration < MIN_RECORD_MS || blob.size === 0) {
        setState("idle");
        callbacksRef.current.onError("Thời gian ghi âm quá ngắn. Vui lòng nói ít nhất 1 giây.");
        return;
      }

      transcribe(blob, cleanMime);
    };

    startedAtRef.current = Date.now();
    recorder.start(250);
    setState("recording");
    timerRef.current = setTimeout(stop, MAX_RECORD_MS);
  }, [finalizeSpeechTranscript, release, state, stop, transcribe]);

  useEffect(() => {
    return () => {
      discardRef.current = true;
      abortRef.current?.abort();
      release();
    };
  }, [release]);

  return { supported, state, start, stop, cancel };
}

// Export to window
Object.assign(window, { useVoiceRecorder });
