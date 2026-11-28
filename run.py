"""
EcoLogix AI - Unified Entrypoint (`python run.py`)
Khởi chạy Backend FastAPI (`backend.main:app`) + Frontend SPA (`frontend/`) tại http://localhost:3000.
"""
import os
import socket
import subprocess
import sys
import time
import uvicorn


def _free_port_on_windows_if_busy(port: int):
    """Tự động giải phóng cổng (VD: 3000) trên Windows nếu có tiến trình Python cũ đang giữ cổng."""
    if os.name != "nt":
        return
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        if sock.connect_ex(("127.0.0.1", port)) != 0:
            return
    my_pid = os.getpid()
    try:
        out = subprocess.check_output(
            ["netstat", "-ano", "-p", "TCP"],
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        pids = set()
        target_suffix = f":{port}"
        for line in out.splitlines():
            parts = line.split()
            if len(parts) >= 5 and parts[1].endswith(target_suffix) and parts[3].upper() == "LISTENING":
                try:
                    pid = int(parts[4])
                    if pid > 0 and pid != my_pid:
                        pids.add(pid)
                except ValueError:
                    pass
        for pid in pids:
            subprocess.run(
                ["taskkill", "/F", "/PID", str(pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        if pids:
            time.sleep(0.6)
    except Exception:
        pass


def main():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root_dir)
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "3000"))
    _free_port_on_windows_if_busy(port)
    print("=" * 72)
    print("🌱 ECOLOGIX AI - FULL-STACK REACT 18 + FASTAPI + TIDB CLOUD APPLICATION")
    print("🏆 Đề án tham dự Cuộc thi AI IN ECONOMICS 2026 (HCM-UTE)")
    print(f"👉 Truy cập ngay tại: http://localhost:{port}")
    print("=" * 72)
    try:
        uvicorn.run("backend.main:app", host=host, port=port, log_level="info")
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ web.")
        sys.exit(0)


if __name__ == "__main__":
    main()
