# -*- coding: utf-8 -*-
import sys
import os
import asyncio
from pathlib import Path

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

workspace_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(workspace_dir))

from backend.main import get_system_status, list_voices, app

async def verify():
    print("=" * 60)
    print("AI TTS Studio - Midnight Navy & Champagne Gold UI Verification")
    print("=" * 60)

    # 1. Test get_system_status
    print("\n[1] Checking backend system status...")
    status = await get_system_status()
    print("  Status:", status.get("status"))
    print("  Default engine:", status.get("default_engine"))
    assert status.get("status") == "online"
    print("  [PASS] Backend online.")

    # 2. Check static index.html content
    print("\n[2] Checking backend/static/index.html UI theme & components...")
    index_path = workspace_dir / "backend" / "static" / "index.html"
    assert index_path.exists(), "index.html missing!"
    content = index_path.read_text(encoding="utf-8")

    # Check color palette
    assert "#101827" in content, "Missing #101827 (Midnight Navy background)"
    assert "#1C2940" in content, "Missing #1C2940 (Navy Card surface)"
    assert "#D6B875" in content, "Missing #D6B875 (Champagne Gold primary accent)"
    assert "#F5F1E8" in content, "Missing #F5F1E8 (Cream main text)"
    assert "#A9B4C7" in content, "Missing #A9B4C7 (Muted secondary text)"
    assert "#43C99A" in content, "Missing #43C99A (Mint success indicator)"
    assert "#24344D" in content, "Missing #24344D (Subtle navy borders)"
    print("  [PASS] All 7 exact color codes verified in static UI.")

    # Check components
    assert "Text to Speech" in content, "Missing Text to Speech header"
    assert "ગુજરાતી" in content, "Missing Gujarati language card"
    assert "हिन्दी" in content, "Missing Hindi language card"
    assert "English" in content, "Missing English language card"
    assert "scriptInput" in content, "Missing text input area"
    assert "generateBtn" in content, "Missing Generate button"
    assert "waveformVisualizer" in content, "Missing waveform visualizer"
    assert "sidebar" in content, "Missing sidebar navigation"
    assert "historyDrawer" in content, "Missing audio history drawer"
    assert "engineModal" in content, "Missing engine modal"
    print("  [PASS] All dashboard components verified.")

    # 3. Check voice availability
    print("\n[3] Checking voices list from Edge engine...")
    voices_res = await list_voices(engine="edge")
    voices = voices_res.get("voices", [])
    print(f"  [PASS] Retrieved {len(voices)} voices.")
    v_ids = [v["id"] for v in voices]
    # Check that English, Gujarati, Hindi are represented
    assert any(v.startswith("en") for v in v_ids), "English voices missing"
    assert any(v.startswith("gu") for v in v_ids), "Gujarati voices missing"
    assert any(v.startswith("hi") for v in v_ids), "Hindi voices missing"
    print("  [PASS] English, Gujarati, and Hindi voices confirmed in voice list.")

    print("\n" + "=" * 60)
    print("UI THEME UPDATE VERIFIED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(verify())
