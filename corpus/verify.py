#!/usr/bin/env python3
"""Re-check every fixture against its clone. Read-only."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHA = re.compile(r"This reverts commit ([0-9a-f]{7,40})")

def git(repo, args):
    p = subprocess.run(["git", "-C", repo] + args, capture_output=True, text=True)
    return p.returncode, p.stdout

def load(name):
    return [json.loads(l) for l in open(os.path.join(ROOT, "fixtures", name))]

bad = 0
rev = load("reverts.jsonl")
for r in rev:
    repo = os.path.join(ROOT, "repos", r["repo"].replace("/", "_", 1))
    problems = []
    if git(repo, ["cat-file", "-e", r["bad_sha"] + "^{commit}"])[0] != 0:
        problems.append("bad_sha missing")
    rc, body = git(repo, ["show", "-s", "--format=%B", r["revert_sha"]])
    m = SHA.search(body)
    if rc != 0 or not m or not r["bad_sha"].startswith(m.group(1)):
        problems.append("revert body does not name bad_sha")
    if not r["truth"].strip():
        problems.append("no truth line")
    if not r.get("bad_paths"):
        problems.append("no paths")
    if problems:
        bad += 1
        print("FAIL", r["id"], "; ".join(problems))

clean = load("clean.jsonl")
bad_clean = 0
for r in clean:
    repo = os.path.join(ROOT, "repos", r["repo"].replace("/", "_", 1))
    problems = []
    if git(repo, ["cat-file", "-e", r["sha"] + "^{commit}"])[0] != 0:
        problems.append("sha missing")
    hits = git(repo, ["log", "--all", "--grep", "This reverts commit " + r["sha"][:12], "--format=%H"])[1].strip()
    if hits:
        problems.append("a revert names this commit: " + hits.split()[0])
    if problems:
        bad_clean += 1
        print("FAIL", r["id"], "; ".join(problems))

print(f"{len(rev)-bad}/{len(rev)} revert fixtures verified")
print(f"{len(clean)-bad_clean}/{len(clean)} clean fixtures verified")
sys.exit(1 if (bad or bad_clean) else 0)
