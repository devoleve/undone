"""The server is what an agent actually talks to, so it is tested over stdio as a client.

Every test here starts the real process and speaks JSON-RPC to it, because the failure
that matters is not "the function returned the wrong dict" but "a client could not get an
answer". No network: the one path that would reach github.com is exercised against a local
clone instead.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from tests.mcp_client import ROOT, SERVER, call, rpc

VERSION = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()


def initialize(params=None):
    return rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": params if params is not None else {"protocolVersion": "2025-06-18"}})[0]


class HandshakeTest(unittest.TestCase):
    def test_a_client_can_initialize_and_is_told_what_it_is(self):
        reply = initialize()
        self.assertEqual(reply["id"], 1)
        result = reply["result"]
        self.assertEqual(result["protocolVersion"], "2025-06-18")
        self.assertEqual(result["serverInfo"], {"name": "undone", "version": VERSION})
        self.assertIn("tools", result["capabilities"])
        self.assertIn("resources", result["capabilities"])
        self.assertIn("blind", result["instructions"].lower(),
                      "the instructions are where a client learns to judge blind")

    def test_a_protocol_it_speaks_is_echoed_and_an_unknown_one_falls_back(self):
        self.assertEqual(initialize({"protocolVersion": "2025-03-26"})["result"]["protocolVersion"],
                         "2025-03-26")
        self.assertEqual(initialize({"protocolVersion": "1999-01-01"})["result"]["protocolVersion"],
                         "2025-06-18")

    def test_ping_answers(self):
        self.assertEqual(rpc({"jsonrpc": "2.0", "id": 7, "method": "ping"})[0]["result"], {})

    def test_a_notification_gets_no_reply(self):
        self.assertEqual(rpc({"jsonrpc": "2.0", "method": "notifications/initialized"}), [])

    def test_an_unknown_method_is_an_error_not_a_crash(self):
        reply = rpc({"jsonrpc": "2.0", "id": 3, "method": "does/not/exist"})[0]
        self.assertEqual(reply["error"]["code"], -32601)

    def test_a_malformed_line_is_a_parse_error_and_the_server_keeps_going(self):
        proc = subprocess.run([sys.executable, SERVER], input="{not json\n", capture_output=True,
                              text=True, cwd=ROOT, timeout=120)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(json.loads(proc.stdout)["error"]["code"], -32700)

    def test_a_batch_is_answered_as_a_batch(self):
        replies = rpc([{"jsonrpc": "2.0", "id": 1, "method": "ping"},
                       {"jsonrpc": "2.0", "id": 2, "method": "ping"}])
        self.assertEqual([r["id"] for r in replies[0]], [1, 2])


class ToolsTest(unittest.TestCase):
    def test_the_five_tools_are_offered_with_schemas(self):
        result = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                     {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})[1]["result"]
        names = [t["name"] for t in result["tools"]]
        self.assertEqual(names, ["corpus_stats", "list_fixtures", "get_fixture", "get_diff",
                                 "score_submission"])
        for tool in result["tools"]:
            self.assertEqual(tool["inputSchema"]["type"], "object", tool["name"])
            self.assertTrue(tool["description"].strip())

    def test_corpus_stats_answers_with_the_counts_the_page_quotes(self):
        _, stats = call("corpus_stats")
        self.assertEqual(stats["reverted_changes"], 68)
        self.assertEqual(stats["clean_changes"], 54)
        self.assertEqual(stats["repositories_total"], 11)
        self.assertEqual(stats["tiers"], {"A": 8, "B": 60, "D": 54})
        self.assertEqual(stats["labelled"], 8)
        self.assertEqual(stats["corpus_version"], VERSION)
        self.assertIn("8 fixtures", stats["note"])

    def test_corpus_stats_agrees_with_the_manifest_about_repositories(self):
        # The page says "pytest-dev/pytest (27 of the 68)", which is the reverted count. A
        # statistic that mixed the control set in would say 33 and quietly contradict both
        # the page and the manifest, so it is checked against the manifest here.
        manifest = json.load(open(os.path.join(ROOT, "fixtures", "manifest.json"), encoding="utf-8"))
        _, stats = call("corpus_stats")
        self.assertEqual(stats["repositories"], manifest["repos"])
        self.assertEqual(stats["clean_repositories"], manifest["clean_repos"])
        self.assertEqual(stats["repositories_total"], manifest["repos_total"])

    def test_list_fixtures_withholds_labels_and_pages(self):
        _, page = call("list_fixtures", {"limit": 5})
        self.assertEqual(page["matching"], 68)
        self.assertEqual(page["returned"], 5)
        self.assertEqual(page["next_offset"], 5)
        for fixture in page["fixtures"]:
            self.assertNotIn("truth", fixture)
            self.assertNotIn("revert", fixture)
        _, last = call("list_fixtures", {"limit": 10, "offset": 65})
        self.assertEqual(last["returned"], 3)
        self.assertIsNone(last["next_offset"])

    def test_list_fixtures_filters(self):
        _, by_repo = call("list_fixtures", {"repo": "pytest", "limit": 100})
        self.assertEqual(by_repo["matching"], 27)
        _, controls = call("list_fixtures", {"class": "clean_change", "limit": 1})
        self.assertEqual(controls["matching"], 54)
        _, catchable = call("list_fixtures", {"catchable_by": "none_not_a_defect", "limit": 10})
        self.assertEqual(catchable["matching"], 3)

    def test_list_fixtures_rejects_a_non_integer_page(self):
        result, payload = call("list_fixtures", {"limit": "many"})
        self.assertTrue(result["isError"])
        self.assertIn("integers", payload or result["content"][0]["text"])

    def test_get_fixture_blind_withholds_the_label_and_truth_reveals_it(self):
        _, page = call("list_fixtures", {"limit": 1, "catchable_by": "suite_run"})
        fid = page["fixtures"][0]["id"]
        _, blind = call("get_fixture", {"id": fid})
        self.assertNotIn("truth", blind)
        self.assertNotIn("revert", blind)
        self.assertIn("clone", blind)
        self.assertTrue(blind["reproduce"])
        _, truth = call("get_fixture", {"id": fid, "view": "truth"})
        self.assertTrue(truth["truth"].strip())
        self.assertIn(truth["catchable_by"], ("suite_run", "downstream_suite", "static_check"))
        self.assertTrue(truth["revert"]["subject"])

    def test_get_fixture_full_shows_the_revert_but_not_the_truth_line(self):
        _, page = call("list_fixtures", {"limit": 1})
        _, full = call("get_fixture", {"id": page["fixtures"][0]["id"], "view": "full"})
        self.assertIn("revert", full)
        self.assertNotIn("truth", full)

    def test_get_fixture_errors_are_errors(self):
        for args in ({"id": "nope"}, {}, {"id": "nope", "view": "truth"}):
            with self.subTest(args=args):
                result, _ = call("get_fixture", args)
                self.assertTrue(result["isError"])

    def test_get_diff_uses_a_local_clone_and_never_the_network(self):
        # A corpus root of our own, with one synthetic fixture whose commit really exists in
        # a clone beside it. This is the offline branch of get_diff, exercised for real.
        tmp = tempfile.mkdtemp(prefix="undone-diff-")
        try:
            clone = os.path.join(tmp, "repos", "fake_fake")
            os.makedirs(clone)
            run = lambda *a: subprocess.run(["git", "-C", clone] + list(a), capture_output=True,
                                            text=True, check=True)
            run("init", "-q")
            run("config", "user.email", "t@example.com")
            run("config", "user.name", "t")
            with open(os.path.join(clone, "a.txt"), "w", encoding="utf-8") as fh:
                fh.write("hello\n")
            run("add", "a.txt")
            run("commit", "-qm", "add a.txt")
            sha = run("rev-parse", "HEAD").stdout.strip()
            os.makedirs(os.path.join(tmp, "fixtures"))
            row = {"id": "rev-fake_fake-%s" % sha[:8], "class": "reverted_change", "tier": "B",
                   "repo": "fake/fake", "bad_sha": sha, "bad_subject": "add a.txt",
                   "bad_date": "2026-01-01", "revert_sha": sha, "revert_subject": "Revert",
                   "truth": "not used here", "bad_paths": ["a.txt"], "repro": []}
            with open(os.path.join(tmp, "fixtures", "reverts.jsonl"), "w", encoding="utf-8") as fh:
                fh.write(json.dumps(row) + "\n")
            open(os.path.join(tmp, "fixtures", "clean.jsonl"), "w").close()
            replies = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                          {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                           "params": {"name": "get_diff", "arguments": {"id": row["id"]}}},
                          env={"UNDONE_ROOT": tmp})
            payload = json.loads(replies[1]["result"]["content"][0]["text"])
            self.assertEqual(payload["source"], "local clone")
            self.assertIn("+hello", payload["diff"])
            self.assertFalse(payload["truncated"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_get_diff_refuses_an_unknown_id_without_fetching(self):
        result, _ = call("get_diff", {"id": "nope"})
        self.assertTrue(result["isError"])


class ResourcesTest(unittest.TestCase):
    def test_the_two_resources_are_listed_and_readable(self):
        replies = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                      {"jsonrpc": "2.0", "id": 2, "method": "resources/list"},
                      {"jsonrpc": "2.0", "id": 3, "method": "resources/read",
                       "params": {"uri": "undone://limits"}},
                      {"jsonrpc": "2.0", "id": 4, "method": "resources/read",
                       "params": {"uri": "undone://schema"}})
        uris = [r["uri"] for r in replies[1]["result"]["resources"]]
        self.assertEqual(uris, ["undone://limits", "undone://schema"])
        self.assertIn("limit", replies[2]["result"]["contents"][0]["text"].lower())
        self.assertIn("catchable_by", replies[3]["result"]["contents"][0]["text"])

    def test_an_unknown_resource_is_an_error(self):
        reply = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                    {"jsonrpc": "2.0", "id": 2, "method": "resources/read",
                     "params": {"uri": "undone://nope"}})[1]
        self.assertEqual(reply["error"]["code"], -32602)


class CommandLineTest(unittest.TestCase):
    def run_server(self, *args, **kwargs):
        return subprocess.run([sys.executable, SERVER] + list(args), capture_output=True,
                              text=True, cwd=ROOT, timeout=120, **kwargs)

    def test_version_prints_the_one_version(self):
        out = self.run_server("--version")
        self.assertEqual(out.stdout.strip(), "undone %s" % VERSION)

    def test_selftest_passes(self):
        out = self.run_server("--selftest")
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertIn("selftest ok", out.stdout)

    def test_a_wrong_UNDONE_ROOT_fails_closed_instead_of_falling_back(self):
        env = dict(os.environ, UNDONE_ROOT="/nonexistent/undone")
        out = self.run_server("--selftest", env=env)
        self.assertNotEqual(out.returncode, 0,
                            "a wrong root must not quietly read the fixtures beside the script")
        self.assertIn("UNDONE_ROOT", out.stderr)


if __name__ == "__main__":
    unittest.main()
