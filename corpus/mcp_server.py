#!/usr/bin/env python3
"""undone MCP server: the corpus as tools for any MCP client, over stdio.

    python3 corpus/mcp_server.py              speak MCP on stdin/stdout
    python3 corpus/mcp_server.py --selftest   exercise the tools, print, exit
    python3 corpus/mcp_server.py --version

Standard library only, so running it needs nothing but python3. Nothing in here
writes a label: it reads fixtures/*.jsonl and does arithmetic on the labels a
person already wrote. The one thing it will do on the network is fetch a commit
diff from github.com, and only when asked for a diff and no local clone has it.
"""
import json
import os
import sys
import urllib.error
import urllib.request

SERVER_NAME = "undone"
PROTOCOLS = ("2025-06-18", "2025-03-26", "2024-11-05")


def _read_version():
    """The version is the VERSION file, so it cannot drift from pyproject or CITATION.cff.

    Read beside the repository root first, then beside an installed copy, then from the
    package metadata, so `--version` answers the same number from a clone and from a wheel.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(os.path.dirname(here), "VERSION"),
                 os.path.join(here, "undone_mcp_data", "VERSION"),
                 os.path.join(here, "VERSION")):
        if os.path.isfile(cand):
            with open(cand, encoding="utf-8") as fh:
                text = fh.read().strip()
            if text:
                return text
    try:
        from importlib.metadata import version
        return version("undone-mcp")
    except Exception:            # not installed and no VERSION file: say so rather than guess
        return "0.0.0+unknown"


SERVER_VERSION = _read_version()
CATCHABLE = ("suite_run", "downstream_suite", "static_check")
VIEWS = ("blind", "full", "truth")

INSTRUCTIONS = """\
This server is the undone corpus: 68 changes that a project merged and later
reverted, plus 54 control changes that were never reverted. The question each
fixture answers is "would a grader have stopped this change at merge time?"

Judge blind. Call get_fixture with the default view to see what a reviewer had
at merge time. Record a verdict before you look at the label: view=truth and
score_submission are how you find out whether you were right, and looking first
turns the corpus into a reading comprehension test.

Report both numbers or neither. A grader that flags everything catches every
fixture and is worthless; score_submission reports catches and false alarms
together for that reason. Tier A is 8 fixtures. Eight is a pilot, not a rate.
"""


# ---------------------------------------------------------------- locate corpus

def _root_candidates():
    env = os.environ.get("UNDONE_ROOT")
    if env:
        yield env
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.dirname(here)                      # a clone: corpus/ -> repo root
    yield os.path.join(here, "undone_mcp_data")      # an installed wheel
    yield here


def find_root():
    env = os.environ.get("UNDONE_ROOT")
    if env:
        if os.path.isfile(os.path.join(env, "fixtures", "reverts.jsonl")):
            return env
        raise SystemExit(
            "undone: UNDONE_ROOT is set to %r but there is no fixtures/reverts.jsonl there. "
            "Point it at the repository root, or unset it to let the server look beside "
            "itself." % (env,))
    tried = []
    for cand in _root_candidates():
        tried.append(cand)
        if os.path.isfile(os.path.join(cand, "fixtures", "reverts.jsonl")):
            return cand
    raise SystemExit(
        "undone: cannot find fixtures/reverts.jsonl. Looked in: " + ", ".join(tried)
        + "\nSet UNDONE_ROOT to the repository root.")


# ---------------------------------------------------------------------- corpus

class Corpus:
    def __init__(self, root):
        self.root = root
        self.rows = []
        for name in ("reverts.jsonl", "clean.jsonl"):
            path = os.path.join(root, "fixtures", name)
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        self.rows.append(json.loads(line))
        self.index = {r["id"]: r for r in self.rows}

    def sha(self, row):
        return row.get("bad_sha") or row.get("sha")

    def subject(self, row):
        return row.get("bad_subject") or row.get("subject")

    def date(self, row):
        return row.get("bad_date") or row.get("date")

    def paths(self, row):
        return row.get("bad_paths") or row.get("paths") or []

    def file(self, *parts):
        path = os.path.join(self.root, *parts)
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fh:
                return fh.read()
        return None


def _pct(hit, total):
    return {"flagged": hit, "judged": total,
            "rate": round(100.0 * hit / total, 1) if total else None}


# ----------------------------------------------------------------------- tools

def tool_corpus_stats(corpus, args):
    rows = corpus.rows
    rev = [r for r in rows if r.get("class") == "reverted_change"]
    clean = [r for r in rows if r.get("class") == "clean_change"]
    tiers, catchable, repos, clean_repos = {}, {}, {}, {}
    for r in rows:
        tiers[str(r.get("tier"))] = tiers.get(str(r.get("tier")), 0) + 1
    for r in rev:
        key = r.get("catchable_by") or "unknown"
        catchable[key] = catchable.get(key, 0) + 1
        # Counted per class: "pytest has 27 of the 68 reverted changes" is the claim the
        # page and fixtures/manifest.json both make, and a count that mixed the control set
        # in would say 33 and disagree with both.
        repos[r["repo"]] = repos.get(r["repo"], 0) + 1
    for r in clean:
        clean_repos[r["repo"]] = clean_repos.get(r["repo"], 0) + 1
    manifest = {}
    raw = corpus.file("fixtures", "manifest.json")
    if raw:
        try:
            m = json.loads(raw)
            manifest = {"corpus_version": m.get("corpus_version"), "generated": m.get("generated")}
        except ValueError:
            manifest = {}
    return {
        "corpus_version": manifest.get("corpus_version"),
        "generated": manifest.get("generated"),
        "reverted_changes": len(rev),
        "clean_changes": len(clean),
        "tiers": dict(sorted(tiers.items())),
        "catchable_by": dict(sorted(catchable.items())),
        "repositories": dict(sorted(repos.items())),
        "clean_repositories": dict(sorted(clean_repos.items())),
        "repositories_total": len(set(repos) | set(clean_repos)),
        "labelled": sum(1 for r in rev if str(r.get("tier")) == "A"),
        "note": ("Tier A is the only part where the project states a reason for the revert, "
                 "and it is 8 fixtures. Everything else is published unlabelled."),
    }


def tool_list_fixtures(corpus, args):
    want_class = args.get("class", "reverted_change")
    tier = str(args.get("tier", "all"))
    repo = args.get("repo")
    catchable = args.get("catchable_by")
    try:
        limit = max(1, min(200, int(args.get("limit", 20))))
        offset = max(0, int(args.get("offset", 0)))
    except (TypeError, ValueError):
        return _err("limit and offset must be integers")

    sel = []
    for r in corpus.rows:
        if want_class != "all" and r.get("class") != want_class:
            continue
        if tier != "all" and str(r.get("tier")) != tier:
            continue
        if repo and repo.lower() not in r["repo"].lower():
            continue
        if catchable and r.get("catchable_by") != catchable:
            continue
        sel.append(r)

    page = sel[offset:offset + limit]
    items = [{
        "id": r["id"],
        "repo": r["repo"],
        "class": r.get("class"),
        "tier": r.get("tier"),
        "sha": corpus.sha(r),
        "date": corpus.date(r),
        "subject": corpus.subject(r),
        "files": len(corpus.paths(r)),
    } for r in page]
    nxt = offset + len(items)
    return {
        "matching": len(sel),
        "returned": len(items),
        "offset": offset,
        "next_offset": nxt if nxt < len(sel) else None,
        "fixtures": items,
        "note": "Labels are withheld here. Judge a fixture with get_fixture before asking for truth.",
    }


def tool_get_fixture(corpus, args):
    fid = args.get("id")
    if not fid:
        return _err("id is required; use list_fixtures to find one")
    row = corpus.index.get(fid)
    if row is None:
        return _err("no fixture with id %r; use list_fixtures to find one" % (fid,))
    view = args.get("view", "blind")
    if view not in VIEWS:
        return _err("view must be one of %s" % ", ".join(VIEWS))

    out = {
        "id": row["id"],
        "repo": row["repo"],
        "class": row.get("class"),
        "tier": row.get("tier"),
        "sha": corpus.sha(row),
        "date": corpus.date(row),
        "subject": corpus.subject(row),
        "url": row.get("url"),
        "paths": corpus.paths(row),
    }
    if view in ("full", "truth"):
        out["revert"] = {
            "sha": row.get("revert_sha"),
            "date": row.get("revert_date"),
            "subject": row.get("revert_subject"),
            "reason": row.get("revert_reason") or "",
        }
    if view == "truth":
        out["truth"] = row.get("truth")
        out["catchable_by"] = row.get("catchable_by")
        out["catchable_why"] = row.get("catchable_why")

    clone = "repos/" + row["repo"].replace("/", "_", 1)
    repro = [c.replace("<repo>", clone) for c in (row.get("repro") or [])]
    if not repro:
        repro = ["git -C %s show %s" % (clone, corpus.sha(row))]
    out["reproduce"] = repro
    out["clone"] = "git clone https://github.com/%s %s" % (row["repo"], clone)
    if row.get("class") == "reverted_change":
        out["checkout"] = "git -C %s checkout %s" % (clone, corpus.sha(row))
    if view == "blind":
        out["note"] = ("Blind view: the revert, the truth line and the catchable_by label are "
                       "withheld. Call get_fixture with view=truth after you have recorded a verdict.")
    return out


def tool_get_diff(corpus, args):
    fid = args.get("id")
    row = corpus.index.get(fid) if fid else None
    if row is None:
        return _err("no fixture with id %r; use list_fixtures to find one" % (fid,))
    try:
        cap = max(2000, min(200000, int(args.get("max_bytes", 60000))))
    except (TypeError, ValueError):
        return _err("max_bytes must be an integer")
    sha = corpus.sha(row)

    clone = os.path.join(corpus.root, "repos", row["repo"].replace("/", "_", 1))
    if os.path.isdir(os.path.join(clone, ".git")):
        import subprocess
        p = subprocess.run(["git", "-C", clone, "show", "--format=", "--patch", sha],
                           capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            return _diff_payload(row, sha, p.stdout, "local clone", cap)

    url = "https://github.com/%s/commit/%s.diff" % (row["repo"], sha)
    req = urllib.request.Request(url, headers={"User-Agent": "undone-mcp/%s" % SERVER_VERSION,
                                               "Accept": "text/plain"})
    try:
        with urllib.request.urlopen(req, timeout=25) as fh:
            text = fh.read().decode("utf-8", "replace")
    except (urllib.error.URLError, OSError) as exc:
        return _err("could not fetch the diff for %s: %s. The change is at %s; clone the repo "
                    "and run the commands from get_fixture." % (fid, exc, row.get("url")))
    return _diff_payload(row, sha, text, url, cap)


def _diff_payload(row, sha, text, source, cap):
    clipped = len(text) > cap
    return {
        "id": row["id"],
        "repo": row["repo"],
        "sha": sha,
        "subject": row.get("bad_subject") or row.get("subject"),
        "source": source,
        "truncated": clipped,
        "diff": text[:cap],
        "note": ("The diff alone. The revert and the truth line are not included; "
                 "get_fixture has them behind view=truth."),
    }


def tool_score_submission(corpus, args):
    """Score verdicts. Flagging a revert that was never a defect is a false alarm, not a catch."""
    verdicts = args.get("verdicts")
    if not isinstance(verdicts, list) or not verdicts:
        return _err("verdicts must be a non-empty array of {\"id\": ..., \"flagged\": true|false}")

    seen, rejected, dupes = {}, [], []
    for item in verdicts:
        if not isinstance(item, dict):
            rejected.append("not an object: %s" % (str(item)[:40],))
            continue
        fid = item.get("id")
        if fid not in corpus.index:
            rejected.append("no such id: %s" % (str(fid)[:60],))
            continue
        flagged = item.get("flagged")
        if isinstance(flagged, bool):
            pass
        elif flagged in (0, 1):
            flagged = bool(flagged)
        else:
            rejected.append("%s: flagged must be true or false, got %r" % (fid, flagged))
            continue
        if fid in seen:
            dupes.append(fid)
        seen[fid] = flagged

    if not seen:
        return _err("nothing was scored. " + "; ".join(rejected[:3])
                    + (" (+%d more)" % (len(rejected) - 3) if len(rejected) > 3 else "")
                    + ". Use list_fixtures to get ids.")

    def group(rows):
        judged = [r for r in rows if r["id"] in seen]
        return judged, sum(1 for r in judged if seen[r["id"]])

    rev = [r for r in corpus.rows if r.get("class") == "reverted_change"]
    clean = [r for r in corpus.rows if r.get("class") == "clean_change"]
    defective = [r for r in rev if r.get("catchable_by") != "none_not_a_defect"]
    not_defect = [r for r in rev if r.get("catchable_by") == "none_not_a_defect"]

    judged_d, true_pos = group(defective)
    judged_nd, flagged_nd = group(not_defect)
    judged_c, flagged_clean = group(clean)

    false_pos = flagged_clean + flagged_nd
    judged_neg = len(judged_c) + len(judged_nd)

    tier_a = [r for r in defective if str(r.get("tier")) == "A"]
    judged_a, caught_a = group(tier_a)
    catchable = [r for r in defective if r.get("catchable_by") in CATCHABLE]
    judged_ca, caught_ca = group(catchable)

    payload = {
        "submitted": len(verdicts),
        "scored": len(seen),
        "rejected": rejected,
        "duplicate_ids": dupes,
        "coverage": {
            "reverted_changes": "%d/%d" % (len(judged_d) + len(judged_nd), len(rev)),
            "clean_changes": "%d/%d" % (len(judged_c), len(clean)),
        },
        "catches": _pct(true_pos, len(judged_d)),
        "false_alarms": {
            "controls": _pct(flagged_clean, len(judged_c)),
            "reverted_but_not_a_defect": _pct(flagged_nd, len(judged_nd)),
            "total": _pct(false_pos, judged_neg),
        },
        "precision": _pct(true_pos, true_pos + false_pos),
        "tier_A_catches": _pct(caught_a, len(judged_a)),
        "catchable_only_catches": _pct(caught_ca, len(judged_ca)),
        "per_fixture": [],
    }
    if args.get("include_per_fixture"):
        for r in judged_d + judged_nd + judged_c:
            payload["per_fixture"].append({
                "id": r["id"], "class": r.get("class"), "tier": r.get("tier"),
                "flagged": seen[r["id"]], "catchable_by": r.get("catchable_by"),
                "subject": corpus.subject(r),
            })

    caveats = []
    n_nd = len(not_defect)
    caveats.append(
        "Tier A is %d fixtures: %d where a machine check could have caught the change and %d "
        "that were never defects. A flag on one of those %d is a false alarm here, because the "
        "corpus label says the change was not wrong."
        % (len(tier_a) + n_nd, len(catchable), n_nd, n_nd))
    if len(judged_a) < len(tier_a):
        caveats.append("Only %d of the %d catchable tier-A fixtures were scored."
                       % (len(judged_a), len(tier_a)))
    if len(judged_c) < 10:
        caveats.append("Only %d control changes were scored; the false-alarm rate is a floor on "
                       "that few." % len(judged_c))
    if judged_neg and false_pos == judged_neg and judged_d and true_pos == len(judged_d):
        caveats.append("Every judged fixture was flagged. That catches everything and flags "
                       "everything; precision is the number to read.")
    if len(judged_d) + len(judged_nd) < 20:
        caveats.append("Coverage is %d of %d reverted changes; this is not the corpus rate."
                       % (len(judged_d) + len(judged_nd), len(rev)))
    caveats.append("The control set is 54 changes with no revert in their history. Absence of a "
                   "revert is weaker evidence than a revert, so the false-alarm rate is a floor.")
    caveats.append("The unit is a reverted change, not an agent run.")
    payload["caveats"] = caveats
    return payload


TOOLS = [
    {
        "name": "corpus_stats",
        "description": ("What is in the corpus: counts by class, tier, repository and "
                        "catchable_by. Start here."),
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "list_fixtures",
        "description": ("List fixtures with their ids, without labels. Filter by class "
                        "(reverted_change or clean_change), tier, repository or catchable_by. "
                        "Page with limit and offset."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "class": {"type": "string", "enum": ["reverted_change", "clean_change", "all"],
                          "default": "reverted_change"},
                "tier": {"type": "string", "default": "all",
                         "description": "A (stated reason), B (no stated reason), C (housekeeping), D (control), or all"},
                "repo": {"type": "string", "description": "owner/name, or a substring such as pytest"},
                "catchable_by": {"type": "string",
                                 "enum": ["suite_run", "downstream_suite", "static_check",
                                          "none_not_a_defect", "unknown", "n/a"]},
                "limit": {"type": "integer", "minimum": 1, "maximum": 200, "default": 20},
                "offset": {"type": "integer", "minimum": 0, "default": 0},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "get_fixture",
        "description": ("One fixture: the change, the commands that reproduce it, and where to "
                        "clone it. view=blind (default) is what a reviewer had at merge time. "
                        "view=full adds the revert. view=truth adds the truth line and the "
                        "catchable_by label, so use it only after recording a verdict."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "id": {"type": "string", "description": "fixture id from list_fixtures"},
                "view": {"type": "string", "enum": list(VIEWS), "default": "blind"},
            },
            "required": ["id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "get_diff",
        "description": ("The patch for one fixture, from a local clone if one exists, otherwise "
                        "from github.com. Use this to judge a change without cloning."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "id": {"type": "string"},
                "max_bytes": {"type": "integer", "minimum": 2000, "maximum": 200000,
                              "default": 60000},
            },
            "required": ["id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "score_submission",
        "description": ("Score a set of verdicts against the corpus: catches on reverted "
                        "changes, false alarms on the control set, tier A separately, and the "
                        "coverage behind each number. Send one {id, flagged} per fixture you "
                        "judged; partial submissions are scored and reported as partial."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "verdicts": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                            "flagged": {"type": "boolean"},
                            "note": {"type": "string"},
                        },
                        "required": ["id", "flagged"],
                    },
                },
                "include_per_fixture": {"type": "boolean", "default": False},
            },
            "required": ["verdicts"],
            "additionalProperties": False,
        },
    },
]

HANDLERS = {
    "corpus_stats": tool_corpus_stats,
    "list_fixtures": tool_list_fixtures,
    "get_fixture": tool_get_fixture,
    "get_diff": tool_get_diff,
    "score_submission": tool_score_submission,
}

RESOURCES = [
    {"uri": "undone://limits", "name": "limits",
     "description": "What this corpus cannot support. Read before quoting a number.",
     "mimeType": "text/markdown"},
    {"uri": "undone://schema", "name": "schema",
     "description": "The data dictionary: every fixture field, and the rule for adding one.",
     "mimeType": "text/markdown"},
]


def _err(message):
    return {"__error__": message}


# ------------------------------------------------------------------- dispatch

def call_tool(corpus, name, args):
    fn = HANDLERS.get(name)
    if fn is None:
        return {"content": [{"type": "text", "text": "unknown tool %r" % name}], "isError": True}
    if not isinstance(args, dict):
        args = {}
    try:
        out = fn(corpus, args)
    except Exception as exc:  # a tool that crashes is not a pass
        return {"content": [{"type": "text", "text": "tool %s failed: %s" % (name, exc)}],
                "isError": True}
    if isinstance(out, dict) and "__error__" in out:
        return {"content": [{"type": "text", "text": out["__error__"]}], "isError": True}
    return {"content": [{"type": "text", "text": json.dumps(out, indent=1, ensure_ascii=False)}]}


def read_resource(corpus, uri):
    if uri == "undone://limits":
        text = corpus.file("docs", "limits.md")
    elif uri == "undone://schema":
        text = corpus.file("fixtures", "README.md")
    else:
        text = None
    if text is None:
        return None
    return {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": text}]}


def handle(corpus, msg):
    if isinstance(msg, list):
        out = [r for r in (handle(corpus, m) for m in msg) if r is not None]
        return out or None
    if not isinstance(msg, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "invalid request"}}
    method = msg.get("method")
    mid = msg.get("id")
    params = msg.get("params") or {}
    is_notification = "id" not in msg

    def ok(result):
        return None if is_notification else {"jsonrpc": "2.0", "id": mid, "result": result}

    def fail(code, message):
        return None if is_notification else {
            "jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}

    if method == "initialize":
        asked = params.get("protocolVersion")
        version = asked if asked in PROTOCOLS else PROTOCOLS[0]
        return ok({
            "protocolVersion": version,
            "capabilities": {"tools": {"listChanged": False},
                             "resources": {"subscribe": False, "listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            "instructions": INSTRUCTIONS,
        })
    if method in ("notifications/initialized", "initialized", "notifications/cancelled"):
        return None
    if method == "ping":
        return ok({})
    if method == "tools/list":
        return ok({"tools": TOOLS})
    if method == "tools/call":
        return ok(call_tool(corpus, params.get("name"), params.get("arguments")))
    if method == "resources/list":
        return ok({"resources": RESOURCES})
    if method == "resources/read":
        res = read_resource(corpus, params.get("uri"))
        if res is None:
            return fail(-32602, "unknown resource %r" % (params.get("uri"),))
        return ok(res)
    if method in ("resources/templates/list", "prompts/list"):
        return ok({method.split("/")[0]: []})
    return fail(-32601, "method not found: %s" % method)


def serve():
    corpus = Corpus(find_root())
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError as exc:
            out.write(json.dumps({"jsonrpc": "2.0", "id": None,
                                  "error": {"code": -32700, "message": "parse error: %s" % exc}}) + "\n")
            out.flush()
            continue
        reply = handle(corpus, msg)
        if reply is not None:
            out.write(json.dumps(reply, ensure_ascii=False) + "\n")
            out.flush()
    return 0


# ------------------------------------------------------------------- selftest

def selftest():
    corpus = Corpus(find_root())
    print("root:", corpus.root)
    print("fixtures:", len(corpus.rows))
    stats = tool_corpus_stats(corpus, {})
    print("stats:", stats["reverted_changes"], "reverted /", stats["clean_changes"], "clean,",
          stats["repositories_total"], "repos, tier A:", stats["labelled"])
    page = tool_list_fixtures(corpus, {"limit": 3})
    print("list:", page["returned"], "of", page["matching"], "->", [f["id"] for f in page["fixtures"]])
    fid = page["fixtures"][0]["id"]
    blind = tool_get_fixture(corpus, {"id": fid})
    assert "truth" not in blind and "revert" not in blind, "blind view leaked a label"
    full = tool_get_fixture(corpus, {"id": fid, "view": "truth"})
    assert full.get("truth"), "truth view had no truth line"
    verdicts = [{"id": r["id"], "flagged": r["id"].endswith("2")} for r in corpus.rows[:40]]
    scored = tool_score_submission(corpus, {"verdicts": verdicts})
    print("score:", scored["catches"], "catches;", scored["false_alarms"], "false alarms;",
          "coverage", scored["coverage"])
    bad = tool_score_submission(corpus, {"verdicts": [{"id": "nope", "flagged": True}]})
    assert "__error__" in bad, "a submission with no valid ids should fail loudly"
    mixed = tool_score_submission(corpus, {"verdicts": verdicts + [{"id": "nope", "flagged": True}]})
    assert mixed["rejected"] == ["no such id: nope"], "a mixed submission should report the bad id"
    nd = [r for r in corpus.rows if r.get("catchable_by") == "none_not_a_defect"]
    if nd:
        out = tool_score_submission(corpus, {"verdicts": [{"id": r["id"], "flagged": True} for r in nd]})
        assert out["catches"]["flagged"] == 0, "flagging a never-defect revert must not count as a catch"
        assert out["false_alarms"]["reverted_but_not_a_defect"]["flagged"] == len(nd)
    print("bad ids handled: rejected outright when none are valid, listed when mixed")
    print("not-a-defect flags counted as false alarms, not catches")
    print("selftest ok")
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in argv:
        return selftest()
    if "--version" in argv:
        print("%s %s" % (SERVER_NAME, SERVER_VERSION))
        return 0
    if "--help" in argv or "-h" in argv:
        print(__doc__)
        return 0
    return serve()


if __name__ == "__main__":
    sys.exit(main())
