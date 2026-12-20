"""Run the README as a stranger would, and check the things a stranger hits first.

Every command block in README.md is executed literally, in a fresh virtualenv, with the paths
the README names. A stale line in the page therefore breaks this run instead of misleading a
reader. Then it does what a person does in their first ten minutes: ask the installed server
for its version, talk MCP to it from outside the repository, and point it at a root that does
not exist to see whether it fails or quietly reads something else.

    python3 tools/acceptance.py            # the whole thing
    python3 tools/acceptance.py --keep     # leave the temp workspace for inspection

Lines that cannot run unattended are listed in SKIP with the reason. The list is short on
purpose: an allowlist that grows is a README that has stopped being true.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
VERSION = (ROOT / "VERSION").read_text().strip()

# A command that cannot be run unattended, and why. Nothing here is allowed to hide a
# failure: each entry names the reason, and the reason is checkable.
SKIP = {
    "corpus/verify.py": "needs the eleven clones; the corpus workflow runs it with them",
    "corpus/score.py": "needs the clones for the same reason, and rewrites results/",
    "corpus/build.py": "clones from github.com, which this run does not do",
    "uvx --from": "resolves the package from github.com; the wheel built here is tested instead",
    "corpus/mcp_server.py": "a stdio server: it runs until the client closes, so the handshake is checked below",
    "git clone": "the checkout is the clone",
    "git -C": "needs the clone the line above would have made",
    "make acceptance": "this run is that command; re-entering it would recurse",
}

VERBS = ("python3 ", "python ", "git ", "uvx ", "pip ", "make ", "./")


class Runner:
    def __init__(self, work: Path, env: dict):
        self.work = work
        self.env = env
        self.results = []

    def record(self, name, ok, detail=""):
        self.results.append((name, ok, detail))
        return ok

    def run(self, command, cwd=None):
        proc = subprocess.run(command, shell=True, cwd=str(cwd or self.work), env=self.env,
                              capture_output=True, text=True, timeout=300)
        detail = "" if proc.returncode == 0 else \
            "exit %d: " % proc.returncode + ((proc.stderr or proc.stdout).strip().splitlines() or [""])[-1][:200]
        return self.record(command, proc.returncode == 0, detail)


def blocks(text):
    """Every command block in the README, as the commands a reader would type, in order."""
    out = []
    for fence, body in re.findall(r"```(console|bash)\n(.*?)```", text, re.S):
        commands = []
        for line in body.splitlines():
            raw = line.strip()
            if fence == "console":
                if not raw.startswith("$ "):
                    continue
                raw = raw[2:]
            if not raw or raw.startswith("#"):
                continue
            if raw.startswith(VERBS):
                commands.append(re.sub(r"\s+#.*$", "", raw).strip())
        if commands:
            out.append(commands)
    for line in text.splitlines():
        if not line.startswith("    ") or not line.strip():
            continue
        raw = line.strip()
        if raw.startswith(VERBS) and not raw.startswith("#"):
            out.append([re.sub(r"\s+#.*$", "", raw).strip()])
    return out


def mcp_session(command, cwd, env, messages):
    payload = "".join(json.dumps(m) + "\n" for m in messages)
    proc = subprocess.run(command, input=payload, capture_output=True, text=True,
                          cwd=str(cwd), env=env, timeout=180)
    if proc.returncode != 0:
        raise AssertionError("exited %d: %s" % (proc.returncode, proc.stderr[-400:]))
    return [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]


def stranger_checks(runner, bin_dir, work):
    """The scenarios a person meets in their first ten minutes, from outside the repository."""
    server = bin_dir / "undone-mcp"
    base_env = dict(os.environ, PATH="%s:%s" % (bin_dir, os.environ["PATH"]))
    base_env.pop("UNDONE_ROOT", None)
    outside = work / "outside"
    outside.mkdir(exist_ok=True)

    v = subprocess.run([str(server), "--version"], capture_output=True, text=True,
                       cwd=str(outside), env=base_env)
    runner.record("undone-mcp --version prints the version in VERSION",
                  v.returncode == 0 and v.stdout.strip() == "undone %s" % VERSION,
                  (v.stdout + v.stderr).strip()[:200])

    selftest = subprocess.run([str(server), "--selftest"], capture_output=True, text=True,
                              cwd=str(outside), env=base_env)
    runner.record("the installed wheel carries the fixtures, so --selftest works away from the repo",
                  selftest.returncode == 0 and "selftest ok" in selftest.stdout,
                  (selftest.stdout + selftest.stderr).strip()[-200:])

    try:
        replies = mcp_session([str(server)], outside, base_env, [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "corpus_stats", "arguments": {}}},
        ])
        stats = json.loads(replies[2]["result"]["content"][0]["text"])
        names = [t["name"] for t in replies[1]["result"]["tools"]]
        runner.record("a client can handshake with the installed server",
                      replies[0]["result"]["serverInfo"]["version"] == VERSION,
                      str(replies[0].get("result", {}).get("serverInfo")))
        runner.record("all five tools are offered by the installed server", len(names) == 5, str(names))
        runner.record("the installed server serves 68 reverted changes and 54 controls",
                      stats["reverted_changes"] == 68 and stats["clean_changes"] == 54,
                      "%s / %s" % (stats.get("reverted_changes"), stats.get("clean_changes")))
    except (AssertionError, KeyError, json.JSONDecodeError) as exc:
        runner.record("a client can handshake with the installed server", False, str(exc)[:200])

    bogus = dict(base_env, UNDONE_ROOT="/nonexistent/undone")
    bad = subprocess.run([str(server), "--selftest"], capture_output=True, text=True,
                         cwd=str(outside), env=bogus)
    runner.record("a wrong UNDONE_ROOT fails closed instead of reading something else",
                  bad.returncode != 0 and "UNDONE_ROOT" in bad.stderr,
                  "exit %d: %s" % (bad.returncode, (bad.stderr or bad.stdout).strip()[:160]))

    readme = README.read_text()
    if "pip install" in readme:
        served = re.findall(r"pip install (?:'|\")?([^\s'\"|]+)", readme)
        bad_lines = [s for s in served if not s.startswith("https://github.com/")]
        runner.record("the page does not tell a reader to pip install from PyPI while it is not there",
                      not bad_lines, "the README names %s" % ", ".join(bad_lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep", action="store_true", help="leave the temp workspace in place")
    args = ap.parse_args()

    work = Path(tempfile.mkdtemp(prefix="undone-accept-"))
    venv_dir = work / ".venv"
    print("acceptance: fresh venv in %s, workspace %s" % (venv_dir, work))
    venv.create(venv_dir, with_pip=True)
    bin_dir = venv_dir / "bin"
    env = dict(os.environ, PATH="%s:%s" % (bin_dir, os.environ["PATH"]))
    env.pop("PYTHONHASHSEED", None)

    print("installing the package the way the README says: pip install .")
    install = subprocess.run([str(bin_dir / "pip"), "install", "-q", str(ROOT)],
                             capture_output=True, text=True, timeout=600)
    runner = Runner(work, env)
    runner.record("pip install . (from the checkout)", install.returncode == 0,
                  "" if install.returncode == 0 else install.stderr[-300:])
    if install.returncode != 0:
        return report(runner, work, args.keep)

    command_blocks = blocks(README.read_text())
    total = sum(len(b) for b in command_blocks)
    print("README: %d commands in %d blocks" % (total, len(command_blocks)))
    for block in command_blocks:
        for command in block:
            skip = next((reason for key, reason in SKIP.items() if key in command), None)
            if skip:
                runner.record(command, True, "skipped: " + skip)
                continue
            if command.startswith(("pip ", "pip3 ")):
                runner.run(command.replace("pip install", "%s install" % (bin_dir / "pip")), cwd=ROOT)
                continue
            # The README's commands are run from a clone, and this checkout is one.
            runner.run(command, cwd=ROOT)

    stranger_checks(runner, bin_dir, work)
    return report(runner, work, args.keep)


def report(runner, work, keep):
    failed = [r for r in runner.results if not r[1]]
    print("\n%d/%d checks passed\n" % (len(runner.results) - len(failed), len(runner.results)))
    for command, ok, detail in runner.results:
        print("  %s %s" % ("ok  " if ok else "FAIL", command[:96]))
        if not ok and detail:
            print("       " + detail)
    if not keep:
        shutil.rmtree(work, ignore_errors=True)
    else:
        print("\nkept: %s" % work)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
