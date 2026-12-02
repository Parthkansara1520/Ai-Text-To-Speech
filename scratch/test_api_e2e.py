# -*- coding: utf-8 -*-
"""
Full FastAPI endpoint verification for AI TTS Studio.
Tests HTTP endpoints via starlette TestClient:
- GET /api/status
- GET /api/voices?language=gu
- GET /api/voices?language=hi
- GET /api/voices?language=en
- POST /api/generate (Gujarati)
- POST /api/generate (Hindi)
- POST /api/generate (English)
- GET /api/audio/{filename}
"""
import sys
import os
import asyncio
from pathlib import Path

# Force utf-8 stdout
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

workspace_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(workspace_dir))

from starlette.testclient import TestClient
from backend.main import app

def run_api_tests():
    print("=" * 65)
    print("AI TTS Studio - FastAPI Endpoints & Language Modes Test")
    print("=" * 65)

    client = TestClient(app)

    # 1. Test /api/status
    print("\n[1] Testing GET /api/status...")
    res = client.get("/api/status")
    assert res.status_code == 200, f"Status code: {res.status_code}"
    data = res.json()
    assert "language_modes" in data, "language_modes missing from status"
    lang_ids = [m["id"] for m in data["language_modes"]]
    print(f"  [PASS] Status 200 OK. Available modes: {lang_ids}")

    # 2. Test /api/voices?language=...
    print("\n[2] Testing GET /api/voices with language filter...")
    for lang in ['gu', 'hi', 'en']:
        res = client.get(f"/api/voices?engine=edge&language={lang}")
        assert res.status_code == 200
        voices = res.json().get("voices", [])
        v_ids = [v["id"] for v in voices]
        print(f"  [PASS] {lang.upper()} voices ({len(voices)}): {v_ids[:3]}")
        assert len(voices) > 0, f"No voices returned for {lang}"

    # 3. Test POST /api/generate for Gujarati
    print("\n[3] Testing POST /api/generate (Gujarati)...")
    res = client.post("/api/generate", json={
        "text": "નમસ્તે ભારત. AI TTS સ્ટુડિયોમાં ગુજરાતી ભાષાનો અવાજ અદભુત લાગે છે.",
        "voice_id": "gu-IN-DhwaniNeural",
        "speed": 1.0,
        "engine": "edge",
        "language": "gu"
    })
    assert res.status_code == 200, f"Failed: {res.text}"
    gu_data = res.json()
    assert gu_data["success"] is True
    print(f"  [PASS] Gujarati audio generated: {gu_data['filename']} ({gu_data['file_size']} bytes)")

    # 4. Test POST /api/generate for Hindi
    print("\n[4] Testing POST /api/generate (Hindi)...")
    res = client.post("/api/generate", json={
        "text": "नमस्ते। भारतीय भाषाओं के लिए यह स्टूडियो अत्यंत उपयोगी और प्रभावशाली है।",
        "voice_id": "hi-IN-SwaraNeural",
        "speed": 1.0,
        "engine": "edge",
        "language": "hi"
    })
    assert res.status_code == 200, f"Failed: {res.text}"
    hi_data = res.json()
    assert hi_data["success"] is True
    print(f"  [PASS] Hindi audio generated: {hi_data['filename']} ({hi_data['file_size']} bytes)")

    # 5. Test POST /api/generate for English
    print("\n[5] Testing POST /api/generate (English)...")
    res = client.post("/api/generate", json={
        "text": "AI TTS Studio generates crystal clear audio across multiple languages and voices.",
        "voice_id": "en-US-AriaNeural",
        "speed": 1.0,
        "engine": "edge",
        "language": "en"
    })
    assert res.status_code == 200, f"Failed: {res.text}"
    en_data = res.json()
    assert en_data["success"] is True
    print(f"  [PASS] English audio generated: {en_data['filename']} ({en_data['file_size']} bytes)")

    # 6. Test GET /api/audio/{filename} to verify audio streaming
    print("\n[6] Testing GET /api/audio/{filename} audio file download...")
    audio_res = client.get(f"/api/audio/{gu_data['filename']}")
    assert audio_res.status_code == 200
    assert len(audio_res.content) > 5000
    print(f"  [PASS] Audio stream verified: {len(audio_res.content)} bytes downloaded.")

    print("\n" + "=" * 65)
    print("ALL API ENDPOINTS & 3 LANGUAGE MODES TESTED AND VERIFIED!")
    print("=" * 65)

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    run_api_tests()
