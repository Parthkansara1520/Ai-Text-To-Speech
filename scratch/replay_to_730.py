# -*- coding: utf-8 -*-
import json
import os
import sys

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'

# Track state of files
files = {}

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
                if append and path in files:
                    files[path] += content
                else:
                    files[path] = content
            elif name == 'edit_file':
                path = os.path.normpath(args.get('Path') or args.get('path'))
                target = args.get('Target', '')
                replacement = args.get('Replacement', '')
                if path in files:
                    if target in files[path]:
                        files[path] = files[path].replace(target, replacement)
                    else:
                        print(f"Warning at line {line_idx}: Target not found in {path}")
                else:
                    print(f"Warning at line {line_idx}: File {path} not in files dict")

target_files = [
    r"d:\ai_text-to_speech\backend\services\base.py",
    r"d:\ai_text-to_speech\backend\services\edge_engine.py",
    r"d:\ai_text-to_speech\backend\services\sapi_engine.py",
    r"d:\ai_text-to_speech\backend\services\kokoro_engine.py",
    r"d:\ai_text-to_speech\backend\services\diagnostic_engine.py",
    r"d:\ai_text-to_speech\backend\services\engine_manager.py",
    r"d:\ai_text-to_speech\backend\main.py",
    r"d:\ai_text-to_speech\backend\static\index.html",
    r"d:\ai_text-to_speech\frontend\src\types.ts",
    r"d:\ai_text-to_speech\frontend\src\components\VoiceControls.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\TextEditor.tsx",
    r"d:\ai_text-to_speech\frontend\src\components\AudioPlayer.tsx",
    r"d:\ai_text-to_speech\frontend\src\App.tsx",
]

print("\n--- File Status at Line 730 ---")
for tf in target_files:
    norm = os.path.normpath(tf)
    if norm in files:
        print(f"FOUND: {norm} (len: {len(files[norm])} chars, lines: {len(files[norm].splitlines())})")
    else:
        # Check case-insensitive
        match = None
        for k in files:
            if k.lower() == norm.lower():
                match = k
                break
        if match:
            print(f"FOUND (ci): {match} (len: {len(files[match])} chars)")
        else:
            print(f"NOT FOUND: {norm}")
