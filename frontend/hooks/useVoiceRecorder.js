const { useState, useRef, useCallback, useEffect } = React;

// Thứ tự ưu tiên định dạng audio
const MIME_CANDIDATES = ["audio/webm;codecs=opus", "audio/webm", "audio/mp4", "audio/ogg;codecs=opus"];
const AUDIO_BITS_PER_SECOND = 32000; // 32 kbps
const MAX_RECORD_MS = 120000; // 2 phút
const MIN_RECORD_MS = 600; // 0.6 giây

const canRecord = () => typeof navigator !== "undefined" && Boolean(navigator.mediaDevices?.getUserMedia) && typeof MediaRecorder !== "undefined";

const pickMimeType = () => MIME_CANDIDATES.find((t) => MediaRecorder.isTypeSupported(t));

const extensionOf = (mime) => {
  if (mime.includes("mp4")) return "m4a";
  if (mime.includes("ogg")) return "ogg";
  return "webm";
};

function micErrorMessage(err) {
  const name = err instanceof DOMException ? err.name : "";
  if (name === "NotAllowedError" || name === "SecurityError") {
    return "Chưa cho phép dùng microphone. Vui lòng bấm vào biểu tượng ổ khóa cạnh địa chỉ trang để bật microphone.";
  }
  if (name === "NotFoundError") return "Không tìm thấy microphone trên thiết bị này.";
  return "Không mở được microphone, vui lòng thử lại.";
}

/**
 * Hook để ghi âm giọng nói và chuyển thành text
 * @param {Object} options
 * @param {Function} options.onTranscript - Callback khi có text từ giọng nói
 * @param {Function} options.onError - Callback khi có lỗi
 * @returns {Object} { supported, state, start, stop }
 */
function useVoiceRecorder({ onTranscript, onError }) {
  const [supported] = useState(() => canRecord());
  const [state, setState] = useState("idle"); // "idle" | "recording" | "transcribing"

  const recorderRef = useRef(null);
  const streamRef = useRef(null);
  const chunksRef = useRef([]);
  const startedAtRef = useRef(0);
  const timerRef = useRef(null);
  const abortRef = useRef(null);
  const discardRef = useRef(false);
  const callbacksRef = useRef({ onTranscript, onError });

  useEffect(() => {
    callbacksRef.current = { onTranscript, onError };
  }, [onTranscript, onError]);

  const release = useCallback(() => {
    if (timerRef.current) clearTimeout(timerRef.current);
    timerRef.current = null;
    streamRef.current?.getTracks().forEach((track) => track.stop());
    streamRef.current = null;
    recorderRef.current = null;
  }, []);

  const transcribe = useCallback(async (blob, mime) => {
    const controller = new AbortController();
    abortRef.current = controller;
    setState("transcribing");
    
    try {
      const formData = new FormData();
      formData.append("audio", blob, `voice.${extensionOf(mime)}`);

      console.log('[VOICE CLIENT] Sending FormData:', {
        hasAudio: formData.has('audio'),
        blobSize: blob.size,
        blobType: blob.type,
        mime: mime,
      });

      // Direct fetch instead of apiFetch to have full control over headers
      const token = localStorage.getItem('ecologix_token');
      const baseURL = window.ECOLOGIX_API_URL || '';
      
      const res = await fetch(`${baseURL}/api/ai/transcribe`, {
        method: "POST",
        body: formData,
        signal: controller.signal,
        headers: {
          ...(token && { 'Authorization': `Bearer ${token}` }),
          // DO NOT set Content-Type - let browser set it with boundary
        },
      });

      console.log('[VOICE CLIENT] Response:', res.status, res.statusText);

      if (!res.ok) {
        const errorText = await res.text();
        console.error('[VOICE CLIENT] Error response:', errorText);
        throw new Error(errorText || `HTTP ${res.status}`);
      }

      const data = await res.json();

      if (data.text?.trim()) {
        callbacksRef.current.onTranscript(data.text.trim());
      } else {
        callbacksRef.current.onError("Không nghe rõ giọng nói, vui lòng thử lại.");
      }
    } catch (err) {
      if (!controller.signal.aborted) {
        // Parse error message properly
        const errorMsg = err?.message || err?.detail || String(err);
        console.error('[VOICE CLIENT] Transcribe error:', errorMsg);
        callbacksRef.current.onError(errorMsg);
      }
    } finally {
      abortRef.current = null;
      setState("idle");
    }
  }, []);

  const stop = useCallback(() => {
    if (recorderRef.current?.state === "recording") {
      recorderRef.current.stop();
    }
  }, []);

  const start = useCallback(async () => {
    if (recorderRef.current || !canRecord()) return;
    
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
      callbacksRef.current.onError(micErrorMessage(err));
      return;
    }

    const mimeType = pickMimeType();
    const recorder = new MediaRecorder(stream, {
      ...(mimeType ? { mimeType } : {}),
      audioBitsPerSecond: AUDIO_BITS_PER_SECOND,
    });

    streamRef.current = stream;
    recorderRef.current = recorder;
    chunksRef.current = [];
    discardRef.current = false;

    recorder.ondataavailable = (e) => {
      if (e.data.size > 0) chunksRef.current.push(e.data);
    };

    recorder.onstop = () => {
      const mime = recorder.mimeType || mimeType || "audio/webm";
      const blob = new Blob(chunksRef.current, { type: mime });
      const duration = Date.now() - startedAtRef.current;
      release();
      
      if (discardRef.current) return;
      if (duration < MIN_RECORD_MS || blob.size === 0) {
        setState("idle");
        return;
      }
      
      transcribe(blob, mime);
    };

    startedAtRef.current = Date.now();
    recorder.start();
    setState("recording");
    timerRef.current = setTimeout(stop, MAX_RECORD_MS);
  }, [release, stop, transcribe]);

  useEffect(() => {
    return () => {
      discardRef.current = true;
      abortRef.current?.abort();
      if (recorderRef.current?.state === "recording") {
        recorderRef.current.stop();
      } else {
        release();
      }
    };
  }, [release]);

  return { supported, state, start, stop };
}

// Export to window
Object.assign(window, { useVoiceRecorder });
