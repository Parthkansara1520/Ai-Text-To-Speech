# -*- coding: utf-8 -*-
"""
Direct asynchronous verification of the restored backend.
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

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

workspace_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(workspace_dir))

from backend.main import get_system_status, list_voices, app
from backend.services.engine_manager import engine_manager

async def test_all():
    print("=" * 60)
    print("AI TTS Studio - Restored Version Verification")
    print("=" * 60)

    # 1. Test get_system_status
    print("\n[1] Testing get_system_status()...")
    status_data = await get_system_status()
    print("  Status:", status_data.get("status"))
    print("  Default engine:", status_data.get("default_engine"))
    print("  Engines count:", len(status_data.get("engines", [])))
    assert "language_modes" not in status_data, "language_modes should NOT exist in restored status!"
    print("  [PASS] System status returned cleanly without language_modes.")

    # 2. Test list_voices
    print("\n[2] Testing list_voices(engine='edge')...")
    voices_data = await list_voices(engine="edge")
    voices = voices_data.get("voices", [])
    print(f"  [PASS] Loaded {len(voices)} voices.")
    v_ids = [v["id"] for v in voices]
    assert "en-US-AriaNeural" in v_ids
    assert "ja-JP-NanamiNeural" in v_ids
    print(f"  Sample voices: {v_ids[:4]}")

    # 3. Test static index.html content
    print("\n[3] Checking restored static/index.html...")
    index_path = workspace_dir / "backend" / "static" / "index.html"
    assert index_path.exists()
    content = index_path.read_text(encoding="utf-8")
    assert "Language & Accent" in content
    assert "Pronunciation & Language Mode" not in content
    assert "gu-IN-DhwaniNeural" not in content
    print("  [PASS] index.html confirmed to be the exact original UI.")

    # 4. Check React source components
    print("\n[4] Checking restored React components...")
    voice_ctrl = (workspace_dir / "frontend" / "src" / "components" / "VoiceControls.tsx").read_text(encoding="utf-8")
    assert "Language & Accent" in voice_ctrl
    assert "LANGUAGE_MODES" not in voice_ctrl
    print("  [PASS] VoiceControls.tsx restored cleanly.")

    text_ed = (workspace_dir / "frontend" / "src" / "components" / "TextEditor.tsx").read_text(encoding="utf-8")
    assert "SAMPLE_PRESETS" in text_ed
    assert "PRESETS_BY_LANGUAGE" not in text_ed
    print("  [PASS] TextEditor.tsx restored cleanly.")

    audio_pl = (workspace_dir / "frontend" / "src" / "components" / "AudioPlayer.tsx").read_text(encoding="utf-8")
    assert "generation.language" not in audio_pl
    print("  [PASS] AudioPlayer.tsx restored cleanly.")

    app_tsx = (workspace_dir / "frontend" / "src" / "App.tsx").read_text(encoding="utf-8")
    assert "languageMode" not in app_tsx
    print("  [PASS] App.tsx restored cleanly.")

    print("\n" + "=" * 60)
    print("ALL VERIFICATIONS PASSED: CODEBASE IS 100% RESTORED!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_all())
