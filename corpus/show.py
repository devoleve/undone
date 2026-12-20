#!/usr/bin/env python3
"""Print one fixture, its truth and how to reproduce it. Usage: show.py <id-or-index>"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [json.loads(l) for l in open(os.path.join(ROOT, "fixtures", "reverts.jsonl"))]
arg = sys.argv[1] if len(sys.argv) > 1 else "0"
row = next((r for r in rows if r["id"] == arg), None) or rows[int(arg)]
print(json.dumps(row, indent=2))
print("\nreproduce:")
for cmd in row["repro"]:
    print("  " + cmd.replace("<repo>", "repos/" + row["repo"].replace("/", "_", 1)))
