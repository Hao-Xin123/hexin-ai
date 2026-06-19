# -*- coding: utf-8 -*-
import json
import requests
import time
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "..", "agnes-config", "agnes-config.json")

with open(config_path, "r", encoding="utf-8") as f:
    config = json.load(f)

API_BASE = config["api"]["baseUrl"]
API_KEY = config["api"]["key"]
VIDEO_MODEL = config["models"]["video"]

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

shots = [
    {
        "name": "Shot 1: Hook (0-2s)",
        "prompt": "Extreme close-up, amber-colored realgar wine drop falling in slow motion, passing through Artemisia argyi leaf tip, liquid surface reflecting blurred silhouette of ancient figure, dark background, cinematic lighting, photorealistic, 8K, macro lens"
    },
    {
        "name": "Shot 2: Story (2-5s)",
        "prompt": "Pull back shot, amber drop falls into celadon bowl creating ripples, dissolve transition, dual timeline composition: modern elderly Chinese hand and ancient poet Qu Yuan's hand reaching for same zongzi, rice dumpling texture as temporal junction, warm golden light vs cool moonlight split lighting, emotional storytelling, photorealistic portrait style"
    },
    {
        "name": "Shot 3: Visual Feast (5-8s)",
        "prompt": "Super slow motion, zongzi split open, glutinous rice stretching like waterfall, glistening salted egg yolk center bursting with golden light, camera penetrates yolk revealing sunset over Miluo River inside, lone boat silhouette on water, surreal macro photography, golden hour lighting, dreamlike composition, hyper-detailed food photography meets landscape"
    },
    {
        "name": "Shot 4: Emotional Hit (8-10s)",
        "prompt": "Black screen with golden Chinese calligraphy text, explosive transition to thousands of zongzi leaves flying, each leaf reflecting hands wrapping zongzi through different dynasties, all leaves converge into single modern young Chinese woman's hands wrapping zongzi, she looks up to camera with gentle smile, soft natural window light, photorealistic skin texture, emotional portrait, shallow depth of field, heartwarming ending"
    }
]

print("=" * 60)
print("Dragon Boat Festival - Video Generation")
print("=" * 60)

task_ids = []

for i, shot in enumerate(shots):
    print(f"\nSubmitting {shot['name']}...")
    payload = {
        "model": VIDEO_MODEL,
        "prompt": shot["prompt"]
    }
    try:
        resp = requests.post(
            f"{API_BASE}/videos",
            headers=HEADERS,
            json=payload,
            timeout=60
        )
        if resp.status_code == 200:
            data = resp.json()
            tid = data.get("task_id", "N/A")
            task_ids.append(tid)
            print(f"  Task ID: {tid}")
            print(f"  Status: {data.get('status')}")
        else:
            print(f"  Error: {resp.status_code} - {resp.text[:200]}")
            task_ids.append(None)
    except Exception as e:
        print(f"  Exception: {e}")
        task_ids.append(None)

save_path = os.path.join(script_dir, "dragon_boat_tasks.json")
with open(save_path, "w", encoding="utf-8") as f:
    json.dump({
        "shots": [shot["name"] for shot in shots],
        "task_ids": task_ids
    }, f, indent=2, ensure_ascii=False)

print(f"\nTask IDs saved to: {save_path}")
print("Run check_video.py to poll for results.")
