# -*- coding: utf-8 -*-
import json
import os
import difflib

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'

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

print("=== SUMMARY OF DIFFERENCES (PREVIOUS AT LINE 730 vs CURRENT DISK) ===")
for tf in target_files:
    norm = os.path.normpath(tf)
    prev_content = files_730.get(norm, '')
    if not os.path.exists(norm):
        print(f"\n[FILE MISSING ON DISK] {norm}")
        continue
    
    with open(norm, 'r', encoding='utf-8') as f:
        curr_content = f.read()
    
    diff = list(difflib.unified_diff(
        prev_content.splitlines(keepends=True),
        curr_content.splitlines(keepends=True),
        fromfile='previous_line_730',
        tofile='current_disk'
    ))
    
    added_lines = [l for l in diff if l.startswith('+') and not l.startswith('+++')]
    removed_lines = [l for l in diff if l.startswith('-') and not l.startswith('---')]
    print(f"\nFile: {os.path.basename(norm)}")
    print(f"  Path: {norm}")
    print(f"  Diff lines: +{len(added_lines)} / -{len(removed_lines)}")
    if len(diff) == 0:
        print("  Status: IDENTICAL")
    else:
        print(f"  First 4 diff lines:")
        for dl in diff[:6]:
            print("   ", dl.rstrip())
