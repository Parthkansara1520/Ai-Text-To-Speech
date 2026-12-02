# -*- coding: utf-8 -*-
import json
import os

p_full = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript_full.jsonl'
p_compact = r'C:\Users\parth\.gemini\antigravity\brain\1f9a715a-18ff-4141-8400-c3a0f55dd990\.system_generated\logs\transcript.jsonl'

p = p_full if os.path.exists(p_full) else p_compact

print("Using log path:", p)

user_requests = []
all_tool_calls = []

with open(p, 'r', encoding='utf-8') as f:
    for line_idx, line in enumerate(f):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except Exception:
            continue
        
        step_type = entry.get('type')
        if step_type == 'USER_INPUT':
            user_requests.append((line_idx, entry.get('content', '')[:100]))
        
        tool_calls = entry.get('tool_calls', [])
        for tc in tool_calls:
            name = tc.get('name') or tc.get('tool_name')
            args = tc.get('args') or tc.get('parameters') or {}
            all_tool_calls.append((line_idx, name, args))

print(f"Total user requests: {len(user_requests)}")
for idx, ur in enumerate(user_requests):
    print(f"  Request {idx}: line {ur[0]} -> {ur[1].replace(chr(10), ' ')}")

print(f"\nTotal tool calls: {len(all_tool_calls)}")
