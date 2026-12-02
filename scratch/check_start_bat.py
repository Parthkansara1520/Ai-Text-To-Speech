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
                files_730[path] = content
            elif name == 'edit_file':
                path = os.path.normpath(args.get('Path') or args.get('path'))
                target = args.get('Target', '')
                replacement = args.get('Replacement', '')
                if path in files_730:
                    files_730[path] = files_730[path].replace(target, replacement)

sb_path = os.path.normpath(r"d:\ai_text-to_speech\start.bat")
if sb_path in files_730:
    with open(sb_path, 'r', encoding='utf-8') as f:
        curr = f.read()
    diff = list(difflib.unified_diff(files_730[sb_path].splitlines(), curr.splitlines()))
    print("start.bat diff lines:", len(diff))
else:
    print("start.bat not in files_730")
