import subprocess
import sys
import time
import urllib.request
import webview


def wait_for_server(url, timeout=15):
    """الانتظار حتى يعمل سيرفر Streamlit المحلي"""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            with urllib.request.urlopen(url):
                return True
        except Exception:
            time.sleep(0.3)
    return False


if __name__ == "__main__":
    url = "http://localhost:8501"

    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.headless=true",
            "--server.port=8501",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        wait_for_server(url)
        window = webview.create_window(
            "Cairo Metro Navigator | AI Project",
            url,
            width=1280,
            height=820,
            min_size=(900, 600),
        )
        webview.start()
    finally:
        process.terminate()