"""The front page's numbers are the numbers the commands print.

Every figure on the page is typed into prose by hand, and prose does not fail when the corpus
or the server moves. This repository shipped five files disagreeing about its own version, and
a page that says "That is a real response" about a block nobody re-ran.

So this runs the commands a stranger runs first and asserts what they print against what the
page says. No expected number is stored here: the README is the expectation and the tool's
answer is the fact, which means the test can fail in either direction, a page that drifted from
the code and a code change that made the page wrong.
"""
import json
import os
import re
import unittest

from tests.mcp_client import ROOT, call

README = os.path.join(ROOT, "README.md")
TEXT = open(README, encoding="utf-8").read()


def fixture_rows():
    rows = []
    for name in ("reverts.jsonl", "clean.jsonl"):
        with open(os.path.join(ROOT, "fixtures", name), encoding="utf-8") as fh:
            rows.extend(json.loads(line) for line in fh if line.strip())
    return rows


def anchor(pattern):
    """The sentence that states a figure, with its line number, or a failure naming the pattern.

    Searched over the whole page with DOTALL so a sentence that wraps is still one sentence;
    a prose paragraph is wrapped by the editor, not by the author.
    """
    m = re.search(pattern, TEXT, re.S)
    if not m:
        raise AssertionError(
            "README.md no longer states the figure this test reads with %r. The page is the "
            "expectation, so the sentence has to stay on the page." % pattern)
    return m, TEXT[:m.start()].count("\n") + 1, re.sub(r"\s+", " ", m.group(0))


def flex(pattern):
    """A prose pattern, tolerant of where the editor wrapped the line.

    A paragraph is wrapped by the author's editor, not by the author, so a sentence that
    moved one word to the next line must not fail the test.
    """
    return pattern.replace(" ", r"\s+")


class StatsDriftTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.stats = call("corpus_stats")

    def test_the_status_line_counts_are_what_the_server_reports(self):
        m, line, sentence = anchor(flex(r"\*\*Status: [\d.]+\.\*\* (\d+) reverted changes and "
                                         r"(\d+) controls from (\d+) repositories"))
        said = tuple(int(g) for g in m.groups())
        printed = (self.stats["reverted_changes"], self.stats["clean_changes"],
                   self.stats["repositories_total"])
        self.assertEqual(said, printed,
                         "README.md:%d says %s in %r, but corpus_stats reports %s"
                         % (line, said, sentence, printed))

    def test_the_tier_table_is_what_the_server_reports(self):
        tiers = {k: v for k, v in self.stats["tiers"].items()}
        said = {m.group(1): int(m.group(2))
                for m in re.finditer(r"^\| ([ABCD]) \| (\d+) \|", TEXT, re.M)}
        self.assertEqual(len(said), 4, "the tier table no longer has four rows: %s" % sorted(said))
        self.assertEqual(said["A"], tiers.get("A", 0))
        self.assertEqual(said["B"], tiers.get("B", 0))
        self.assertEqual(said["C"], tiers.get("C", 0))
        self.assertEqual(said["D"], tiers.get("D", 0))
        self.assertEqual(said["A"] + said["B"] + said["C"], self.stats["reverted_changes"],
                         "the reverted tiers do not add up to the reverted changes")

    def test_the_repository_list_is_the_corpus(self):
        m, line, sentence = anchor(flex(r"The (\d+) repositories are"))
        self.assertEqual(int(m.group(1)), self.stats["repositories_total"])
        paragraph = TEXT[m.start():].split("\n\n")[0]
        named = set(re.findall(r"`([\w.-]+/[\w.-]+)`", paragraph))
        self.assertEqual(named, set(self.stats["repositories"]),
                         "README.md:%d names %s and the corpus has %s"
                         % (line, sorted(named), sorted(self.stats["repositories"])))

    def test_the_share_the_page_gives_pytest_is_what_the_corpus_says(self):
        m, line, sentence = anchor(r"`pytest-dev/pytest`\s+\((\d+)\s+of\s+the\s+(\d+)\)")
        said = (int(m.group(1)), int(m.group(2)))
        printed = (self.stats["repositories"]["pytest-dev/pytest"], self.stats["reverted_changes"])
        self.assertEqual(said, printed,
                         "README.md:%d says %s in %r, but the corpus has %s"
                         % (line, said, sentence, printed))

    def test_the_catchable_by_table_is_what_the_server_reports(self):
        said = {m.group(1): int(m.group(2))
                for m in re.finditer(r"^\| `([a-z_]+)` \| (\d+) \|$", TEXT, re.M)}
        self.assertTrue(said, "the catchable_by table is gone")
        printed = {k: v for k, v in self.stats["catchable_by"].items() if k != "unknown"}
        self.assertEqual(said, printed,
                         "the page's catchable_by table says %s and the corpus has %s"
                         % (said, printed))

    def test_the_sentence_about_the_eight_is_arithmetic_on_the_corpus(self):
        m, line, sentence = anchor(flex(r"of the (\d+) changes a project undid with a stated reason, "
                                   r"(\d+) were catchable by a machine and (\d+) were never defects"))
        said = tuple(int(g) for g in m.groups())
        catchable = sum(self.stats["catchable_by"].get(k, 0)
                        for k in ("suite_run", "downstream_suite", "static_check"))
        printed = (self.stats["tiers"]["A"], catchable,
                   self.stats["catchable_by"].get("none_not_a_defect", 0))
        self.assertEqual(said, printed,
                         "README.md:%d says %s in %r, but the corpus has %s"
                         % (line, said, sentence, printed))

    def test_the_verify_line_is_the_number_of_fixtures(self):
        m, line, sentence = anchor(r"prints `(\d+)/(\d+) revert fixtures verified` and "
                                   r"`(\d+)/(\d+) clean fixtures verified`")
        said = tuple(int(g) for g in m.groups())
        rows = fixture_rows()
        reverts = sum(1 for r in rows if r["class"] == "reverted_change")
        clean = sum(1 for r in rows if r["class"] == "clean_change")
        self.assertEqual(said, (reverts, reverts, clean, clean),
                         "README.md:%d says %s in %r, but the corpus holds %d reverted and %d "
                         "control fixtures" % (line, said, sentence, reverts, clean))


class ExampleResponseDriftTest(unittest.TestCase):
    """The page says of one JSON block: that is a real response. This makes it one."""

    @classmethod
    def setUpClass(cls):
        cls.rows = fixture_rows()
        reverts = [r for r in cls.rows if r["class"] == "reverted_change"]
        cls.catchable = [r for r in reverts if r.get("tier") == "A"
                         and r.get("catchable_by") in
                         ("suite_run", "downstream_suite", "static_check")]
        cls.never_defect = [r for r in reverts if r.get("catchable_by") == "none_not_a_defect"]
        cls.controls = [r for r in cls.rows if r["class"] == "clean_change"][:5]
        cls.verdicts = ([{"id": r["id"], "flagged": True} for r in cls.catchable]
                        + [{"id": r["id"], "flagged": False} for r in cls.never_defect]
                        + [{"id": r["id"], "flagged": False} for r in cls.controls])

    def block(self):
        for fence, body in re.findall(r"```(json)\n(.*?)```", TEXT, re.S):
            if '"catches"' in body:
                return json.loads(body)
        raise AssertionError("the example score_submission block is gone from README.md")

    def test_the_example_block_is_what_the_server_answers(self):
        _, payload = call("score_submission", {"verdicts": self.verdicts})
        block = self.block()
        for group in ("catches", "false_alarms", "precision", "coverage"):
            self.assertIn(group, block, "the example block lost its %r group" % group)
            self.assertEqual(block[group], payload[group],
                             "the page's %r says %s and the server answers %s for the same "
                             "submission" % (group, block[group], payload[group]))

    def test_the_submission_the_page_describes_is_the_one_this_test_sends(self):
        self.assertEqual(len(self.catchable), 5, "tier A no longer has five catchable fixtures")
        self.assertEqual(len(self.never_defect), 3, "the corpus no longer has three never-defects")

    def test_the_everything_flagged_sentence_is_what_the_server_answers(self):
        m, line, sentence = anchor(flex(r"reads (\d+) catches, (\d+) false alarms and ([\d.]+)% precision"))
        said = (int(m.group(1)), int(m.group(2)), m.group(3))
        _, payload = call("score_submission",
                          {"verdicts": [{"id": v["id"], "flagged": True} for v in self.verdicts]})
        printed = (payload["catches"]["flagged"], payload["false_alarms"]["total"]["flagged"],
                   str(payload["precision"]["rate"]))
        self.assertEqual(said, printed,
                         "README.md:%d says %s in %r, but flagging everything in the same "
                         "submission gives %s" % (line, said, sentence, printed))


class DocNumbersDriftTest(unittest.TestCase):
    """docs/limits.md is where a reader is sent before quoting a number, so it is checked too."""

    @classmethod
    def setUpClass(cls):
        _, cls.stats = call("corpus_stats")
        cls.limits = open(os.path.join(ROOT, "docs", "limits.md"), encoding="utf-8").read()
        cls.mcp_doc = open(os.path.join(ROOT, "docs", "mcp.md"), encoding="utf-8").read()

    def said(self, pattern, text):
        m = re.search(pattern, text, re.S)
        self.assertIsNotNone(m, "docs no longer state the figure this test reads with %r" % pattern)
        return tuple(int(g) for g in m.groups())

    def test_the_limits_doc_quotes_the_corpus(self):
        self.assertEqual(self.said(r"Tier A is (\d+) fixtures", self.limits),
                         (self.stats["tiers"]["A"],))
        self.assertEqual(self.said(r"Tier B is unclassified\.\*\* (\d+) fixtures", self.limits),
                         (self.stats["tiers"]["B"],))
        self.assertEqual(self.said(r"is (\d+) changes with no revert", self.limits),
                         (self.stats["clean_changes"],))
        self.assertEqual(
            self.said(r"The repositories are (\d+), and pytest is (\d+) of (\d+)", self.limits),
            (self.stats["repositories_total"], self.stats["repositories"]["pytest-dev/pytest"],
             self.stats["reverted_changes"]),
            "docs/limits.md and the corpus disagree about the repository count or pytest's share")

    def test_the_session_transcript_in_the_mcp_doc_is_what_the_server_answers(self):
        self.assertEqual(
            self.said(r"corpus_stats\s+-> (\d+) reverted, (\d+) clean, (\d+) repos, tier A (\d+)",
                      self.mcp_doc),
            (self.stats["reverted_changes"], self.stats["clean_changes"],
             self.stats["repositories_total"], self.stats["tiers"]["A"]))


class ToolCountDriftTest(unittest.TestCase):
    def test_the_page_says_how_many_tools_there_are(self):
        m, line, sentence = anchor(flex(r"(Five|Four|Six) tools:"))
        words = {"Four": 4, "Five": 5, "Six": 6}
        result = call("corpus_stats")[0]           # a real call, so the server is up
        self.assertFalse(result.get("isError"))
        from tests.mcp_client import rpc
        tools = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})[1]["result"]["tools"]
        self.assertEqual(words[m.group(1)], len(tools),
                         "README.md:%d says %r and the server offers %d tools"
                         % (line, sentence, len(tools)))


if __name__ == "__main__":
    unittest.main()
