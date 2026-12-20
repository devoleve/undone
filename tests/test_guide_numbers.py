"""The guide's figures are the corpus's figures.

The guide is prose a person learns from, so a figure in it that drifts from the data teaches
something false. These tests read the sentences that state a count and assert them against the
fixtures. They are deliberately few: the guide is not a report, and the counts that matter in it
are the ones about what the corpus contains.
"""
import json
import os
import re
import unittest

from tests.mcp_client import ROOT

GUIDE = os.path.join(ROOT, "docs", "guide.md")


def rows():
    out = []
    for name in ("reverts.jsonl", "clean.jsonl"):
        with open(os.path.join(ROOT, "fixtures", name), encoding="utf-8") as fh:
            out.extend(json.loads(line) for line in fh if line.strip())
    return out


def flat(text):
    return re.sub(r"\s+", " ", text)


class GuideNumbersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = flat(open(GUIDE, encoding="utf-8").read())
        cls.rows = rows()

    def test_the_tier_a_count_is_the_corpus(self):
        tier_a = [r for r in self.rows if str(r.get("tier")) == "A"]
        self.assertIn("| A | %d |" % len(tier_a), self.text)
        self.assertIn("it is %d fixtures" % len(tier_a), self.text)

    def test_the_never_defect_count_is_the_corpus(self):
        nd = [r for r in self.rows if r.get("catchable_by") == "none_not_a_defect"]
        self.assertEqual(len(nd), 3, "the guide's sentence says three")
        self.assertIn("Three of the eight were never defects.", self.text)

    def test_the_catchable_split_is_the_corpus(self):
        catchable = [r for r in self.rows if r.get("catchable_by") in
                     ("suite_run", "downstream_suite", "static_check")]
        suite = [r for r in catchable if r.get("catchable_by") == "suite_run"]
        self.assertEqual(len(catchable), 5, "the guide says five catchable")
        self.assertEqual(len(suite), 3, "the guide says three in-repo suite runs")
        self.assertIn("Three of the five catchable changes", self.text)

    def test_every_path_the_guide_names_exists(self):
        for path in ("corpus/verify.py", "corpus/score.py", "corpus/show.py",
                     "corpus/mcp_server.py", "docs/limits.md", "docs/mcp.md",
                     "results/blind-run-1.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, path)), path)
            self.assertIn(path, self.text)

    def test_the_guide_quotes_the_totals_the_manifest_states(self):
        with open(os.path.join(ROOT, "fixtures", "manifest.json"), encoding="utf-8") as fh:
            manifest = json.load(fh)
        self.assertIn("| %d |" % manifest["classes"]["clean_change"], self.text)
        self.assertIn("%d reverted" % manifest["classes"]["reverted_change"], self.text)


if __name__ == "__main__":
    unittest.main()
