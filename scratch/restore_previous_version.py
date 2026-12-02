# -*- coding: utf-8 -*-
"""
Restore AI TTS Studio to the exact state at line 730 (prior to the 3-language update).
Extracts the exact historical file contents from transcript_full.jsonl and writes them back.
Also creates a safety backup of the current files in .backup_before_revert/
"""
import json
import os
import shutil

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'
workspace = r'd:\ai_text-to_speech'
backup_dir = os.path.join(workspace, '.backup_before_revert')

# Reconstruct files at line 730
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

# Create safety backup
os.makedirs(backup_dir, exist_ok=True)
print(f"Creating safety backup in {backup_dir}...")
for tf in target_files:
    norm = os.path.normpath(tf)
    rel = os.path.relpath(norm, workspace)
    dest = os.path.join(backup_dir, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(norm):
        shutil.copy2(norm, dest)

print("\nRestoring 13 files to their exact pre-update state...")
restored_count = 0
for tf in target_files:
    norm = os.path.normpath(tf)
    if norm not in files_730:
        print(f"[ERROR] Could not find {norm} in history!")
        continue
    
    content = files_730[norm]
    with open(norm, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"[RESTORED] {os.path.relpath(norm, workspace)} ({len(content)} chars, {len(content.splitlines())} lines)")
    restored_count += 1

print(f"\nSuccessfully restored {restored_count}/{len(target_files)} files!")
