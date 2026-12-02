# -*- coding: utf-8 -*-
"""
Verification of the restored Mocha-Brown and Champagne-Gold AI TTS Studio
with Edge TTS Gujarati and Hindi voice support.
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

async def run_checks():
    print("=" * 65)
    print("AI TTS Studio - Final Restoration & Enhancement Verification")
    print("=" * 65)

    # 1. Check index.html colors and layout
    print("\n[1] Checking index.html design & palette...")
    html_path = workspace_dir / "backend" / "static" / "index.html"
    content = html_path.read_text(encoding="utf-8")

    # Verify Mocha-Brown and Champagne-Gold palette
    assert "#150F0B" in content, "Missing mocha #150F0B"
    assert "#D4AF37" in content, "Missing gold #D4AF37"
    assert "#E06D1E" in content, "Missing amber #E06D1E"
    assert "btn-gold-amber" in content, "Missing btn-gold-amber class"
    assert "glass-panel" in content, "Missing glass-panel class"
    # Ensure Midnight Navy was reverted
    assert "bg-midnight" not in content, "Midnight navy class found in index.html!"
    assert "navyCard" not in content, "navyCard class found in index.html!"
    print("  [PASS] Mocha-Brown (#150F0B) & Champagne-Gold (#D4AF37) palette verified.")

    # 2. Check layout
    print("\n[2] Checking original UI layout...")
    assert "Transform Text into" in content, "Original Hero heading missing"
    assert "Script & Text Editor" in content, "Original Script Editor header missing"
    assert "Language & Accent" in content, "Original Language dropdown missing"
    assert "Speaker Voice Profile" in content, "Original Voice Profile dropdown missing"
    assert "Speech Cadence & Speed" in content, "Original Speed slider missing"
    assert "Studio Audio Master Ready" in content, "Original Audio Player empty state missing"
    print("  [PASS] Original layout, hero, editor, controls, and player confirmed.")

    # 3. Check voices list for Gujarati, Hindi, and English
    print("\n[3] Checking available Edge TTS voices...")
    v_res = await list_voices(engine="edge")
    voices = v_res.get("voices", [])
    v_ids = [v["id"] for v in voices]
    print(f"  Total voices: {len(voices)}")

    # Check Gujarati voices
    assert "gu-IN-DhwaniNeural" in v_ids, "gu-IN-DhwaniNeural voice missing!"
    assert "gu-IN-NiranjanNeural" in v_ids, "gu-IN-NiranjanNeural voice missing!"
    print("  [PASS] Gujarati voices present: gu-IN-DhwaniNeural, gu-IN-NiranjanNeural")

    # Check Hindi voices
    assert "hi-IN-SwaraNeural" in v_ids, "hi-IN-SwaraNeural voice missing!"
    assert "hi-IN-MadhurNeural" in v_ids, "hi-IN-MadhurNeural voice missing!"
    print("  [PASS] Hindi voices present: hi-IN-SwaraNeural, hi-IN-MadhurNeural")

    # Check English voices
    assert "en-US-AriaNeural" in v_ids, "en-US-AriaNeural voice missing!"
    assert "en-US-GuyNeural" in v_ids, "en-US-GuyNeural voice missing!"
    print("  [PASS] English voices present: en-US-AriaNeural, en-US-GuyNeural, etc.")

    # 4. Check speech synthesis for Gujarati & Hindi
    print("\n[4] Testing synthesis of Gujarati and Hindi speech...")
    out_dir = workspace_dir / "backend" / "audio_output"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Gujarati test
    gu_file = str(out_dir / "verify_gu.mp3")
    gu_res = await engine_manager.synthesize(
        text="નમસ્કાર. AI TTS સ્ટુડિયોમાં આપનું સ્વાગત છે.",
        voice_id="gu-IN-DhwaniNeural",
        speed=1.0,
        engine_id="edge",
        output_path=gu_file
    )
    assert Path(gu_file).exists() and Path(gu_file).stat().st_size > 5000
    print(f"  [PASS] Gujarati audio synthesized: {Path(gu_file).stat().st_size} bytes")
    Path(gu_file).unlink(missing_ok=True)

    # Hindi test
    hi_file = str(out_dir / "verify_hi.mp3")
    hi_res = await engine_manager.synthesize(
        text="नमस्कार। AI TTS स्टूडियो में आपका स्वागत है।",
        voice_id="hi-IN-SwaraNeural",
        speed=1.0,
        engine_id="edge",
        output_path=hi_file
    )
    assert Path(hi_file).exists() and Path(hi_file).stat().st_size > 5000
    print(f"  [PASS] Hindi audio synthesized: {Path(hi_file).stat().st_size} bytes")
    Path(hi_file).unlink(missing_ok=True)

    print("\n" + "=" * 65)
    print("ALL CHECKS PASSED: RESTORATION & ENHANCEMENT VERIFIED!")
    print("=" * 65)

if __name__ == "__main__":
    asyncio.run(run_checks())
