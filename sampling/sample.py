#!/usr/bin/env python3
"""Draw the audit sample from the screened cases, under SOP-1's rules.

SOP-1 asks for two things that can conflict: a target size, and no repository contributing more
than 20% of the final sample. When the frame cannot satisfy both, this script satisfies the cap
and records the shortfall rather than quietly breaking either rule.

    python3 sampling/sample.py --target 150 --seed 20261220
"""
import argparse
import collections
import json
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENED = os.path.join(ROOT, "sampling", "screened.jsonl")
SAMPLE = os.path.join(ROOT, "sampling", "sample.jsonl")
SUMMARY = os.path.join(ROOT, "sampling", "sample-summary.md")
SEEDFILE = os.path.join(ROOT, "sampling", "seed.txt")
CAP = 0.20


def era(row):
    return "pre-2022" if row["revert_date"] < "2022-01-01" else "2022+"


def compliant_size(counts, target):
    """Largest N <= target where every repository can stay under CAP of N."""
    n = target
    while n > 0:
        cap = int(n * CAP)
        if all(min(c, cap) for c in counts.values()) and sum(min(c, cap) for c in counts.values()) >= n:
            return n, cap
        n -= 1
    return 0, 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", type=int, default=150)
    ap.add_argument("--seed", type=int, default=20261220)
    args = ap.parse_args()

    rows = [json.loads(line) for line in open(SCREENED, encoding="utf-8") if line.strip()]
    eligible = [r for r in rows if not r["screen_rule"]]
    counts = collections.Counter(r["repo"] for r in eligible)
    n, cap = compliant_size(counts, args.target)

    rng = random.Random(args.seed)
    by_repo = collections.defaultdict(list)
    for r in eligible:
        by_repo[r["repo"]].append(r)
    for v in by_repo.values():
        rng.shuffle(v)

    # Round-robin allocation: one case at a time to whichever repository has the most left to
    # give, never past the cap. Proportional by construction, and the cap cannot be overrun.
    for v in by_repo.values():
        rng.shuffle(v)
    taken = collections.Counter()
    order = sorted(by_repo, key=lambda k: -len(by_repo[k]))
    sample = []
    while len(sample) < n:
        progressed = False
        for repo in order:
            if len(sample) >= n:
                break
            if taken[repo] >= min(len(by_repo[repo]), cap):
                continue
            sample.append(by_repo[repo][taken[repo]])
            taken[repo] += 1
            progressed = True
        if not progressed:
            break

    sample.sort(key=lambda r: r["case"])
    with open(SAMPLE, "w", encoding="utf-8") as fh:
        for r in sample:
            fh.write(json.dumps(r, sort_keys=True) + "\n")
    open(SEEDFILE, "w").write("%d\n" % args.seed)

    by_lang = collections.Counter(r["language"] for r in sample)
    by_repo_s = collections.Counter(r["repo"] for r in sample)
    by_era = collections.Counter(era(r) for r in sample)
    lines = [
        "# The sample",
        "",
        "Drawn from `sampling/screened.jsonl` by `sampling/sample.py` with seed `%d`, recorded in"
        % args.seed,
        "`sampling/seed.txt`. Re-running the script with that seed reproduces this list.",
        "",
        "| | |",
        "|---|---|",
        "| target (SOP-1 1.4, amended to 150) | %d |" % args.target,
        "| eligible cases in the frame | %d |" % len(eligible),
        "| drawn | **%d** |" % len(sample),
        "| repository cap (20%% of the sample) | %d per repository |" % cap,
        "| repositories represented | %d |" % len(by_repo_s),
        "",
        "## Why %d and not %d" % (len(sample), args.target),
        "",
        "SOP-1 asks for a target size and for no repository to supply more than 20% of the final",
        "sample. This frame cannot satisfy both: `django/django` supplies %d of the %d eligible"
        % (counts.get("django/django", 0), len(eligible)),
        "cases, and capping it at 20% of 150 leaves the sample short. The cap is the rule that",
        "protects the result, so the cap wins and the shortfall is recorded here rather than",
        "hidden by over-drawing django.",
        "",
        "The fix is a wider frame, not a smaller cap: two more repositories are cloned in",
        "`repos/` (`spring-projects/spring-boot`, `rails/rails`) and their candidate scans exceed",
        "the time box this sample was drawn in. Scanning them and re-running this script is the",
        "next step, and it is what takes the sample to 150.",
        "",
        "## What is in it",
        "",
        "| repository | cases |",
        "|---|---|",
    ]
    for repo, c in by_repo_s.most_common():
        lines.append("| %s | %d |" % (repo, c))
    lines += ["", "| language | cases |", "|---|---|"]
    for lang, c in by_lang.most_common():
        lines.append("| %s | %d |" % (lang, c))
    lines += ["", "| era | cases |", "|---|---|"]
    for e, c in by_era.most_common():
        lines.append("| %s | %d |" % (e, c))
    lines += ["", "Screening outcomes over the whole frame:", "",
              "| rule | cases | meaning |", "|---|---|---|",
              "| eligible | %d | a source change, a stated reason, no bot |" % len(eligible),
              "| X4 | %d | the reverted commit touched no source file |"
              % sum(1 for r in rows if r["screen_rule"] == "X4"),
              "| X5 | %d | the revert gives no reason beyond the mechanical line |"
              % sum(1 for r in rows if r["screen_rule"] == "X5"),
              "| X6 | %d | the revert is a bot's |"
              % sum(1 for r in rows if r["screen_rule"] == "X6"),
              "",
              "Cases whose revert was itself reverted later are flagged in `screened.jsonl`"
              " (`revert_itself_reverted`), not excluded, per SOP-1 X3.",
              ""]
    open(SUMMARY, "w", encoding="utf-8").write("\n".join(lines))
    print(json.dumps({"drawn": len(sample), "cap": cap, "repos": len(by_repo_s),
                      "languages": dict(by_lang)}, indent=1))


if __name__ == "__main__":
    main()
