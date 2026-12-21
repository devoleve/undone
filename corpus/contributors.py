#!/usr/bin/env python3
"""Who contributed the corpus, printed from the data rather than kept in a file.

Every fixture carries a `contributor`. This reads them and prints the list, so a person who
adds a fixture appears here without anyone maintaining a credits file:

    python3 corpus/contributors.py
    python3 corpus/contributors.py --json
"""
import argparse
import collections
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(ROOT, "fixtures", name), encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", action="store_true", help="emit the list as JSON")
    args = ap.parse_args()

    rows = load("reverts.jsonl") + load("clean.jsonl")
    missing = [r["id"] for r in rows if not (r.get("contributor") or "").strip()]
    if missing:
        print("%d fixtures name no contributor, so the list would be wrong: %s"
              % (len(missing), ", ".join(missing[:5])), file=sys.stderr)
        sys.exit(1)

    counts = collections.Counter()
    reverted = collections.Counter()
    for r in rows:
        name = r["contributor"].strip()
        counts[name] += 1
        if r["class"] == "reverted_change":
            reverted[name] += 1

    if args.json:
        print(json.dumps({"contributors": [
            {"name": n, "fixtures": counts[n], "reverted_changes": reverted[n]}
            for n in sorted(counts, key=lambda n: (-counts[n], n))]}, indent=1))
        return

    print("| contributor | fixtures | reverted changes |")
    print("|---|---|---|")
    for name in sorted(counts, key=lambda n: (-counts[n], n)):
        print(f"| {name} | {counts[name]} | {reverted[name]} |")
    print(f"\n{sum(counts.values())} fixtures from {len(counts)} contributor(s).")


if __name__ == "__main__":
    main()
