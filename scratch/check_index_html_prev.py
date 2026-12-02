# -*- coding: utf-8 -*-
import json
import os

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

idx_path = os.path.normpath(r"d:\ai_text-to_speech\backend\static\index.html")
html = files_730[idx_path]
print("Index.html length:", len(html))
print("Contains 'Language & Accent':", 'Language & Accent' in html)
print("Contains 'Pronunciation & Language Mode':", 'Pronunciation & Language Mode' in html)
print("Contains 'gu-IN-DhwaniNeural':", 'gu-IN-DhwaniNeural' in html)
print("Contains 'SAMPLE_PRESETS':", 'SAMPLE_PRESETS' in html)
print("Contains 'PRESETS_BY_LANGUAGE':", 'PRESETS_BY_LANGUAGE' in html)
