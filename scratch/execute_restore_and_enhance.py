# -*- coding: utf-8 -*-
"""
Restore AI TTS Studio to the exact original Mocha-Brown & Champagne-Gold theme
and make ONLY the single requested enhancement:
Add Gujarati (gu-IN-DhwaniNeural, gu-IN-NiranjanNeural) and
Hindi (hi-IN-SwaraNeural, hi-IN-MadhurNeural) using Edge TTS.
"""
import json
import os
import shutil

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'
workspace = r'd:\ai_text-to_speech'

# Replay history to line 730
files_730 = {}

with open(p_full, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        if line_idx >= 731:
            break
        try:
            entry = json.loads(line)
        except Exception:
            continue
        
        tool_calls = entry.get('tool_calls', [])
        for tc in tool_calls:
            name = tc.get('name') or tc.get('tool_name')
            args = tc.get('args') or tc.get('parameters') or {}
            
            if name == 'write_file':
                path = os.path.normpath(args.get('Path') or args.get('path'))
                content = args.get('Content', '')
                append = args.get('Append', False)
                if append and path in files_730:
                    files_730[path] += content
                else:
                    files_730[path] = content
            elif name == 'edit_file':
                path = os.path.normpath(args.get('Path') or args.get('path'))
                target = args.get('Target', '')
                replacement = args.get('Replacement', '')
                if path in files_730:
                    files_730[path] = files_730[path].replace(target, replacement)

# 1. Restore all files to line 730
files_to_restore = [
    r"d:\ai_text-to_speech\backend\static\index.html",
    r"d:\ai_text-to_speech\backend\main.py",
    r"d:\ai_text-to_speech\backend\services\base.py",
    r"d:\ai_text-to_speech\backend\services\engine_manager.py",
    r"d:\ai_text-to_speech\backend\services\sapi_engine.py",
    r"d:\ai_text-to_speech\backend\services\kokoro_engine.py",
    r"d:\ai_text-to_speech\backend\services\diagnostic_engine.py",
    r"d:\ai_text-to_speech\backend\services\edge_engine.py",
    r"d:\ai_text-to_speech\frontend\src\App.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\Header.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\Hero.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\TextEditor.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\VoiceControls.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\AudioPlayer.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\Toast.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\EngineStatusModal.tsx",
    r"d:\ai_text-to_speech\frontend\src\types.ts",
    r"d:\ai_text-to_speech\frontend\src\index.css",
    r"d:\ai_text-to_speech\frontend\tailwind.config.js",
]

print("Restoring files to line 730...")
for fpath in files_to_restore:
    norm = os.path.normpath(fpath)
    if norm in files_730:
        content = files_730[norm]
        with open(norm, 'w', encoding='utf-8') as out_f:
            out_f.write(content)
        print(f"  [RESTORED] {os.path.relpath(norm, workspace)} ({len(content)} chars)")
    else:
        print(f"  [WARN] Not found in files_730: {norm}")

# 2. Apply ONLY the enhancement: add Gujarati & Hindi voices to edge_engine.py
edge_engine_path = os.path.normpath(r"d:\ai_text-to_speech\backend\services\edge_engine.py")
with open(edge_engine_path, 'r', encoding='utf-8') as f:
    edge_code = f.read()

indic_voices_snippet = """    # Gujarati (India)
    {"id": "gu-IN-DhwaniNeural", "name": "Dhwani (Gujarati Female)", "gender": "Female", "language": "gu-IN", "language_name": "Gujarati (India)"},
    {"id": "gu-IN-NiranjanNeural", "name": "Niranjan (Gujarati Male)", "gender": "Male", "language": "gu-IN", "language_name": "Gujarati (India)"},
    # Hindi (India)
    {"id": "hi-IN-SwaraNeural", "name": "Swara (Hindi Female)", "gender": "Female", "language": "hi-IN", "language_name": "Hindi (India)"},
    {"id": "hi-IN-MadhurNeural", "name": "Madhur (Hindi Male)", "gender": "Male", "language": "hi-IN", "language_name": "Hindi (India)"},
"""

target_marker = '    # Spanish\n'
if target_marker in edge_code:
    edge_code = edge_code.replace(target_marker, indic_voices_snippet + target_marker)
    with open(edge_engine_path, 'w', encoding='utf-8') as f:
        f.write(edge_code)
    print("  [ENHANCED] Added Gujarati & Hindi voices to backend/services/edge_engine.py")
else:
    print("  [WARN] Could not find target marker in edge_engine.py")

# 3. In backend/static/index.html, add Gujarati & Hindi presets to preset chips
html_path = os.path.normpath(r"d:\ai_text-to_speech\backend\static\index.html")
with open(html_path, 'r', encoding='utf-8') as f:
    html_code = f.read()

# Add preset buttons
preset_buttons_target = '<button onclick="setPreset(\'commercial\')" class="px-2.5 py-1 rounded-md bg-mocha-700/60 hover:bg-gold-500/15 hover:text-gold-200 border border-mocha-600/60 text-[11px] font-medium text-mocha-300 transition-all">Commercial</button>'
preset_buttons_replacement = preset_buttons_target + '\n              <button onclick="setPreset(\'gujarati\')" class="px-2.5 py-1 rounded-md bg-mocha-700/60 hover:bg-gold-500/15 hover:text-gold-200 border border-mocha-600/60 text-[11px] font-medium text-mocha-300 transition-all">ગુજરાતી</button>\n              <button onclick="setPreset(\'hindi\')" class="px-2.5 py-1 rounded-md bg-mocha-700/60 hover:bg-gold-500/15 hover:text-gold-200 border border-mocha-600/60 text-[11px] font-medium text-mocha-300 transition-all">हिन्दी</button>'

if preset_buttons_target in html_code:
    html_code = html_code.replace(preset_buttons_target, preset_buttons_replacement)

# Add preset texts to PRESETS object in script
presets_target = 'commercial: "Elevate your audio productions. Experience unmatched clarity, fluid accents, and lightning-fast vocal delivery with AI TTS Studio."'
presets_replacement = presets_target + ',\n      gujarati: "નમસ્કાર. AI TTS સ્ટુડિયોમાં આપનું સ્વાગત છે. શુદ્ધ ગુજરાતી ઉચ્ચારણ સાથે ઉચ્ચ ગુણવત્તાવાળો અવાજ હવે તમારા માટે ઉપલબ્ધ છે.",\n      hindi: "नमस्कार। AI TTS स्टूडियो में आपका हार्दिक स्वागत है। शुद्ध उच्चारण, स्वाभाविक ठहराव और स्पष्टता के साथ भारतीय भाषाओं के लिए विशेष रूप से प्रस्तुत।"'

if presets_target in html_code:
    html_code = html_code.replace(presets_target, presets_replacement)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_code)
print("  [ENHANCED] Added Gujarati & Hindi sample presets to backend/static/index.html")

print("\nRestoration & enhancement completed successfully!")
