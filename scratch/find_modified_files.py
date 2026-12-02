# -*- coding: utf-8 -*-
import json
import os

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'

modified_files = set()
operations = []

with open(p_full, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        if line_idx < 731:
            continue
        if line_idx >= 951:
            break
        
        try:
            entry = json.loads(line)
        except Exception:
            continue
        
        tool_calls = entry.get('tool_calls', [])
        for tc in tool_calls:
            name = tc.get('name') or tc.get('tool_name')
            args = tc.get('args') or tc.get('parameters') or {}
            if name in ('write_file', 'edit_file'):
                path = args.get('Path') or args.get('path')
                if path:
                    modified_files.add(path)
                    operations.append((line_idx, name, path))

print(f"Modified files count between 731 and 951: {len(modified_files)}")
for p in sorted(modified_files):
    print(" -", p)

print(f"\nOperations ({len(operations)}):")
for op in operations:
    print(f" Line {op[0]}: {op[1]} -> {op[2]}")
