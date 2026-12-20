#!/usr/bin/env python3
"""Validate label files against the schema in SOP-4.

    python3 paper/verify_labels.py labels/stated/*.jsonl labels/verified/*.jsonl

Checks the schema, the controlled vocabularies, the case-id format, the order rules
(stated reasons must be written before verified causes) and, when both are given, that
every verified case has a stated row. Read-only: it never writes or fixes a file.

Exit status 1 when any file fails, so it can gate a commit.
"""
import json
import os
import re
import sys

STATED = {"S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"}
VERIFIED = {"V1", "V2", "V3", "V4", "V5", "V6", "V7", "V8", "V9"}
CATCHABLE = {"suite_run", "static_check", "manual_review_only", "none"}
SOURCE = {"revert_message", "pull_request", "issue", "none"}
CASE = re.compile(r"^rev-[A-Za-z0-9_.-]+_[A-Za-z0-9_.-]+-[0-9a-f]{8}$")
SHA = re.compile(r"^[0-9a-f]{40}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

REQUIRED = ["case_id", "repo", "bad_sha", "revert_sha", "bad_date", "revert_date",
            "labeller", "labelled_on", "stated_reason", "stated_reason_quote",
            "stated_reason_source", "verified_cause", "catchable_by",
            "evidence_paths", "evidence_notes", "minutes_spent", "disputed",
            "schema_version"]


def fail(path, lineno, msg):
    print(f"{path}:{lineno}: {msg}")


def check_row(path, lineno, row, problems):
    missing = [k for k in REQUIRED if k not in row]
    if missing:
        fail(path, lineno, f"missing fields: {', '.join(missing)}")
        problems.append(1)
        return None
    if not CASE.match(row["case_id"]):
        fail(path, lineno, f"case_id does not match rev-<owner>_<repo>-<sha8>: {row['case_id']}")
        problems.append(1)
    for k in ("bad_sha", "revert_sha"):
        if not SHA.match(str(row[k])):
            fail(path, lineno, f"{k} is not a full 40-character sha")
            problems.append(1)
    for k in ("bad_date", "revert_date", "labelled_on"):
        if not DATE.match(str(row[k])):
            fail(path, lineno, f"{k} is not YYYY-MM-DD")
            problems.append(1)
    if row["stated_reason"] not in STATED:
        fail(path, lineno, f"stated_reason not in S1-S10: {row['stated_reason']}")
        problems.append(1)
    if row["verified_cause"] not in VERIFIED:
        fail(path, lineno, f"verified_cause not in V1-V9: {row['verified_cause']}")
        problems.append(1)
    if row["catchable_by"] not in CATCHABLE:
        fail(path, lineno, f"catchable_by not in {sorted(CATCHABLE)}: {row['catchable_by']}")
        problems.append(1)
    if row["stated_reason_source"] not in SOURCE:
        fail(path, lineno, f"stated_reason_source not in {sorted(SOURCE)}: {row['stated_reason_source']}")
        problems.append(1)
    if row["stated_reason"] == "S10" and str(row["stated_reason_quote"]).strip():
        fail(path, lineno, "S10 means no reason was given, so stated_reason_quote must be empty")
        problems.append(1)
    if row["stated_reason"] != "S10" and not str(row["stated_reason_quote"]).strip():
        fail(path, lineno, "a stated reason other than S10 needs a verbatim quote")
        problems.append(1)
    if len(str(row["stated_reason_quote"])) > 400:
        fail(path, lineno, "stated_reason_quote exceeds 400 characters")
        problems.append(1)
    if not isinstance(row["evidence_paths"], list) or not row["evidence_paths"]:
        fail(path, lineno, "evidence_paths must be a non-empty list")
        problems.append(1)
    for p in row["evidence_paths"] or []:
        if str(p).startswith("/"):
            fail(path, lineno, f"evidence path must be relative to the case directory: {p}")
            problems.append(1)
    if row["verified_cause"] != "V9" and not str(row["evidence_notes"]).strip():
        fail(path, lineno, "a conclusive cause needs evidence_notes")
        problems.append(1)
    if not isinstance(row["disputed"], bool):
        fail(path, lineno, "disputed must be true or false")
        problems.append(1)
    if row["schema_version"] != "1.0":
        fail(path, lineno, f"schema_version must be 1.0, got {row['schema_version']}")
        problems.append(1)
    return row["case_id"]


def main(argv):
    if not argv:
        print(__doc__.strip())
        return 2
    problems, stated_ids, verified_ids = [], set(), set()
    for path in argv:
        if not os.path.isfile(path):
            print(f"{path}: no such file")
            problems.append(1)
            continue
        seen = set()
        with open(path) as fh:
            for lineno, line in enumerate(fh, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError as e:
                    fail(path, lineno, f"not valid JSON: {e}")
                    problems.append(1)
                    continue
                case = check_row(path, lineno, row, problems)
                if not case:
                    continue
                if case in seen:
                    fail(path, lineno, f"duplicate case_id in this file: {case}")
                    problems.append(1)
                seen.add(case)
                if "stated" in os.path.basename(os.path.dirname(path)):
                    stated_ids.add(case)
                elif "verified" in os.path.basename(os.path.dirname(path)):
                    verified_ids.add(case)
        print(f"{path}: {len(seen)} rows checked")

    orphan = verified_ids - stated_ids
    if stated_ids and verified_ids and orphan:
        print(f"{len(orphan)} verified cases have no stated row, which breaks the order rule: "
              f"{', '.join(sorted(orphan)[:5])}")
        problems.append(1)

    if problems:
        print(f"\n{len(problems)} problem(s). This file set is not releasable.")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
