import json
import os
import requests

script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "..", "agnes-config", "agnes-config.json")

with open(config_path, "r", encoding="utf-8") as f:
    config = json.load(f)

API_BASE = config["api"]["baseUrl"]
API_KEY = config["api"]["key"]
MODELS = config["models"]

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def test_chat():
    print(f"API: {API_BASE}")
    print(f"Model: {MODELS['text']}")
    
    payload = {
        "model": MODELS["text"],
        "messages": [{"role": "user", "content": "Hello"}]
    }
    
    try:
        resp = requests.post(
            f"{API_BASE}/chat/completions",
            headers=HEADERS,
            json=payload,
            timeout=30
        )
        print(f"Status: {resp.status_code}")
        if resp.status_code == 200:
            data = resp.json()
            msg = data["choices"][0]["message"]["content"]
            print(f"Reply: {msg}")
        else:
            print(f"Error: {resp.text[:500]}")
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    test_chat()
