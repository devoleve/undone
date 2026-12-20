"""Talk to the server the way a client does: JSON-RPC lines over stdio.

Every number a test asserts is produced by this module, so a test can only fail because
the server or the page changed, never because the test re-implemented the arithmetic.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(ROOT, "corpus", "mcp_server.py")


def rpc(*messages, **kwargs):
    """Send messages to a fresh server and return its replies, in order."""
    env = dict(os.environ)
    env.pop("UNDONE_ROOT", None)                      # a stray variable must not redirect a test
    env.update(kwargs.pop("env", None) or {})
    payload = "".join(json.dumps(m) + "\n" for m in messages)
    proc = subprocess.run([sys.executable, SERVER], input=payload, capture_output=True,
                          text=True, timeout=kwargs.pop("timeout", 120), cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise AssertionError("the server exited %d, so no client could talk to it:\n%s"
                             % (proc.returncode, proc.stderr[-2000:]))
    return [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]


def call(name, args=None):
    """Call one tool. Returns (result envelope, parsed payload or None when it errored)."""
    replies = rpc(
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18"}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
         "params": {"name": name, "arguments": args or {}}},
    )
    result = replies[1]["result"]
    text = result["content"][0]["text"]
    return result, (None if result.get("isError") else json.loads(text))
