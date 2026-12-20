"""The scoring is the part a reader trusts a number from, so it is asserted directly.

These call the server's own handlers rather than re-implementing the arithmetic: the
numbers in the README are the numbers this file gets, or the page is wrong.
"""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = importlib.util.spec_from_file_location(
    "undone_mcp_server", os.path.join(ROOT, "corpus", "mcp_server.py"))
SERVER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SERVER)


class ScoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = SERVER.Corpus(ROOT)
        cls.reverts = [r for r in cls.corpus.rows if r["class"] == "reverted_change"]
        cls.clean = [r for r in cls.corpus.rows if r["class"] == "clean_change"]
        cls.never_defect = [r for r in cls.reverts
                            if r.get("catchable_by") == "none_not_a_defect"]
        cls.defective = [r for r in cls.reverts if r not in cls.never_defect]

    def score(self, ids, flagged):
        return SERVER.tool_score_submission(
            self.corpus, {"verdicts": [{"id": i, "flagged": flagged} for i in ids]})

    def test_the_corpus_splits_the_way_the_scoring_assumes(self):
        self.assertEqual(len(self.reverts), 68)
        self.assertEqual(len(self.clean), 54)
        self.assertEqual(len(self.never_defect), 3)
        self.assertEqual(len(self.defective), 65)

    def test_flagging_everything_catches_everything_and_is_worthless(self):
        out = self.score([r["id"] for r in self.corpus.rows], True)
        self.assertEqual(out["catches"]["flagged"], 65)
        self.assertEqual(out["catches"]["judged"], 65)
        self.assertEqual(out["false_alarms"]["controls"]["flagged"], 54)
        self.assertEqual(out["false_alarms"]["reverted_but_not_a_defect"]["flagged"], 3)
        self.assertEqual(out["precision"]["flagged"], 65)
        self.assertEqual(out["precision"]["judged"], 122)
        self.assertEqual(out["precision"]["rate"], 53.3)
        self.assertTrue(any("precision is the number to read" in c for c in out["caveats"]),
                        "a grader that flags everything must be told what to read instead")

    def test_flagging_nothing_is_zero_catches_and_no_precision(self):
        out = self.score([r["id"] for r in self.corpus.rows], False)
        self.assertEqual(out["catches"], {"flagged": 0, "judged": 65, "rate": 0.0})
        self.assertIsNone(out["precision"]["rate"],
                          "nothing was flagged, so precision is undefined rather than zero")

    def test_a_flag_on_a_never_defect_revert_is_a_false_alarm_not_a_catch(self):
        out = self.score([r["id"] for r in self.never_defect], True)
        self.assertEqual(out["catches"]["flagged"], 0,
                         "the corpus label says these changes were not wrong")
        self.assertEqual(out["false_alarms"]["reverted_but_not_a_defect"]["flagged"], 3)
        self.assertEqual(out["coverage"]["reverted_changes"], "3/68")

    def test_tier_a_and_catchable_only_are_scored_separately(self):
        catchable = [r for r in self.reverts if r.get("catchable_by") in SERVER.CATCHABLE]
        out = self.score([r["id"] for r in catchable], True)
        self.assertEqual(out["catchable_only_catches"]["flagged"], len(catchable))
        self.assertEqual(out["tier_A_catches"]["flagged"], len(catchable))
        self.assertEqual(out["tier_A_catches"]["judged"], len(catchable))

    def test_a_submission_of_only_bad_ids_fails_loudly(self):
        out = SERVER.tool_score_submission(self.corpus, {"verdicts": [{"id": "nope", "flagged": True}]})
        self.assertIn("__error__", out)
        self.assertIn("nope", out["__error__"])

    def test_a_mixed_submission_scores_the_good_ids_and_lists_the_bad_ones(self):
        good = [{"id": r["id"], "flagged": False} for r in self.reverts[:5]]
        out = SERVER.tool_score_submission(
            self.corpus, {"verdicts": good + [{"id": "nope", "flagged": True},
                                              {"id": None, "flagged": True}]})
        self.assertEqual(out["scored"], 5)
        self.assertEqual(len(out["rejected"]), 2)

    def test_a_duplicate_id_is_reported_rather_than_counted_twice(self):
        fid = self.reverts[0]["id"]
        out = SERVER.tool_score_submission(
            self.corpus, {"verdicts": [{"id": fid, "flagged": True}, {"id": fid, "flagged": False}]})
        self.assertEqual(out["scored"], 1)
        self.assertEqual(out["duplicate_ids"], [fid])

    def test_a_non_boolean_verdict_is_rejected(self):
        out = SERVER.tool_score_submission(
            self.corpus, {"verdicts": [{"id": self.reverts[0]["id"], "flagged": "yes"}]})
        self.assertIn("__error__", out)

    def test_an_empty_submission_is_an_error(self):
        self.assertIn("__error__", SERVER.tool_score_submission(self.corpus, {"verdicts": []}))

    def test_a_partial_submission_says_it_is_partial(self):
        out = self.score([r["id"] for r in self.reverts[:5]], True)
        self.assertEqual(out["coverage"]["reverted_changes"], "5/68")
        self.assertTrue(any("not the corpus rate" in c for c in out["caveats"]))

    def test_per_fixture_rows_are_offered_and_match_the_scored_count(self):
        ids = [r["id"] for r in self.reverts[:7]]
        out = SERVER.tool_score_submission(
            self.corpus, {"verdicts": [{"id": i, "flagged": True} for i in ids],
                          "include_per_fixture": True})
        self.assertEqual(len(out["per_fixture"]), 7)
        self.assertEqual({row["id"] for row in out["per_fixture"]}, set(ids))


if __name__ == "__main__":
    unittest.main()
