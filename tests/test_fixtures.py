"""The corpus data is the product, so it is asserted like code.

Every number in fixtures/manifest.json is a claim about fixtures/*.jsonl, and every field
in a fixture is a claim about a commit. Nothing here needs the clones or the network: it
checks that the data is internally consistent. The corpus workflow re-derives the same
fixtures against the real repositories.
"""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(ROOT, "fixtures")


def load(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def manifest():
    with open(os.path.join(FIXTURES, "manifest.json"), encoding="utf-8") as fh:
        return json.load(fh)


def clones():
    with open(os.path.join(ROOT, "corpus", "clones.json"), encoding="utf-8") as fh:
        return json.load(fh)


class CorpusShapeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reverts = load("reverts.jsonl")
        cls.clean = load("clean.jsonl")
        cls.rows = cls.reverts + cls.clean

    def test_the_two_classes_are_what_the_page_says(self):
        self.assertEqual(len(self.reverts), 68)
        self.assertEqual(len(self.clean), 54)

    def test_ids_are_unique_across_both_files(self):
        ids = [r["id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)), "two fixtures share an id, so a score is ambiguous")

    def test_every_revert_carries_the_evidence_a_label_needs(self):
        for r in self.reverts:
            with self.subTest(fixture=r["id"]):
                self.assertEqual(r["class"], "reverted_change")
                for field in ("bad_sha", "bad_date", "bad_subject", "revert_sha",
                              "revert_date", "revert_subject", "url", "repo"):
                    self.assertTrue(r.get(field), "%s is empty" % field)
                self.assertTrue(r.get("truth", "").strip(),
                                "no truth line: a fixture without one cannot be scored")
                self.assertTrue(r.get("bad_paths"), "no paths, so the diff cannot be scoped")
                self.assertIn(r["tier"], ("A", "B", "C"))
                self.assertIn(r.get("catchable_by", "unknown"),
                              ("suite_run", "downstream_suite", "static_check",
                               "none_not_a_defect", "unknown"))

    def test_every_control_carries_what_it_needs_and_no_revert_label(self):
        for r in self.clean:
            with self.subTest(fixture=r["id"]):
                self.assertEqual(r["class"], "clean_change")
                for field in ("sha", "date", "subject", "url", "repo"):
                    self.assertTrue(r.get(field), "%s is empty" % field)
                self.assertTrue(r.get("paths"), "no paths")
                self.assertIn(r["tier"], ("D", "n/a", None))
                self.assertIn(r.get("catchable_by"), (None, "n/a"),
                              "a control change is not a revert, so it has no catchable_by label")

    def test_the_repro_commands_name_the_change_they_re_derive(self):
        for r in self.reverts:
            with self.subTest(fixture=r["id"]):
                self.assertTrue(r["repro"], "no repro commands")
                joined = " ".join(r["repro"])
                self.assertIn(r["bad_sha"], joined,
                              "the repro commands do not mention the change they reproduce")
                self.assertIn("<repo>", joined, "no <repo> placeholder, so the path is hard-coded")

    def test_the_truth_line_is_not_a_description_of_the_technique(self):
        # The rule that makes the corpus worth anything: truth states what was wrong, the
        # catchable_by field states what could have caught it. A truth line that names a
        # check instead of the defect has the two confused.
        for r in self.reverts:
            with self.subTest(fixture=r["id"]):
                truth = r["truth"].lower()
                for technique in ("claim_only", "scope_guard", "test_weakening", "compile_guard"):
                    self.assertNotIn(technique, truth,
                                     "the truth line names a scorer instead of the defect")


class FixtureRuleTest(unittest.TestCase):
    """The rules a fixture has to satisfy on its own, which `corpus/verify.py --lint` enforces.

    These run without the clones, so a pull request that adds a fixture is told which rule it
    broke in seconds rather than after a two-gigabyte clone.
    """

    @classmethod
    def setUpClass(cls):
        cls.reverts = load("reverts.jsonl")
        cls.clean = load("clean.jsonl")
        cls.rows = cls.reverts + cls.clean

    def test_no_two_fixtures_are_the_same_change(self):
        changes = [(r["bad_sha"] or "")[:12] for r in self.reverts]
        reverts = [(r["revert_sha"] or "")[:12] for r in self.reverts]
        self.assertEqual(len(changes), len(set(changes)),
                         "two fixtures name the same reverted change, so one of them is a duplicate")
        self.assertEqual(len(reverts), len(set(reverts)),
                         "two fixtures name the same revert commit")
        controls = [(r["sha"] or "")[:12] for r in self.clean]
        self.assertEqual(len(controls), len(set(controls)), "two controls name the same commit")
        both = set(changes) & set(controls)
        self.assertEqual(sorted(both), [], "a commit is both a reverted change and a control")

    def test_the_id_names_the_commit_it_comes_from(self):
        for r in self.rows:
            with self.subTest(fixture=r["id"]):
                expected = (r.get("revert_sha") or r.get("sha"))[:8]
                self.assertTrue(r["id"].endswith("-" + expected),
                                "the id does not end in the commit it names, so a score line "
                                "cannot be traced back to the change")
                prefix = {"reverted_change": "rev", "clean_change": "clean"}[r["class"]]
                self.assertTrue(r["id"].startswith(prefix + "-"),
                                "the id's prefix disagrees with the class")

    def test_the_tier_agrees_with_the_label_it_claims(self):
        for r in self.reverts:
            with self.subTest(fixture=r["id"]):
                reason = (r.get("revert_reason") or "").strip()
                if r["tier"] == "A":
                    self.assertTrue(reason, "tier A says the project stated a reason, and the body is empty")
                    self.assertNotIn(r.get("catchable_by"), (None, "unknown"),
                                     "tier A has a reason, so catchable_by has to say what could catch it")
                if r["tier"] in ("B", "C"):
                    self.assertEqual(r.get("catchable_by"), "unknown",
                                     "tier %s states no reason, so catchable_by is unknown" % r["tier"])
                self.assertEqual(bool(r.get("catchable")),
                                 r.get("catchable_by") in ("suite_run", "downstream_suite", "static_check"),
                                 "the catchable flag disagrees with catchable_by")
                self.assertTrue((r.get("catchable_why") or "").strip(),
                                "catchable_why is empty, so the label has no evidence behind it")

    def test_every_fixture_names_who_contributed_it(self):
        for r in self.rows:
            with self.subTest(fixture=r["id"]):
                self.assertTrue((r.get("contributor") or "").strip(),
                                "no contributor, so corpus/contributors.py cannot credit it")

    def test_a_control_is_labelled_as_a_control(self):
        for r in self.clean:
            with self.subTest(fixture=r["id"]):
                self.assertIn(r.get("tier"), ("D", None, "n/a"))
                self.assertIn(r.get("catchable_by"), (None, "n/a"),
                              "a control is not a revert, so it has no catchable_by label")


class ManifestAgreementTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reverts = load("reverts.jsonl")
        cls.clean = load("clean.jsonl")
        cls.rows = cls.reverts + cls.clean
        cls.manifest = manifest()

    def test_the_counts_match_the_fixtures(self):
        m = self.manifest
        self.assertEqual(m["classes"]["reverted_change"], len(self.reverts))
        self.assertEqual(m["classes"]["clean_change"], len(self.clean))

    def test_the_tiers_match_the_fixtures(self):
        counted = {}
        for r in self.rows:
            counted[str(r.get("tier"))] = counted.get(str(r.get("tier")), 0) + 1
        for tier, n in self.manifest["tiers"].items():
            self.assertEqual(counted.get(tier, 0), n, "tier %s" % tier)
        self.assertEqual(sum(self.manifest["tiers"].values()), len(self.reverts),
                         "the tier table does not add up to the reverted changes")

    def test_the_catchable_by_table_matches_the_fixtures(self):
        counted = {}
        for r in self.reverts:
            key = r.get("catchable_by") or "unknown"
            counted[key] = counted.get(key, 0) + 1
        self.assertEqual(self.manifest["catchable_by"], dict(sorted(counted.items())))
        self.assertEqual(sum(self.manifest["catchable_by"].values()), len(self.reverts))

    def test_the_per_repository_counts_match_the_fixtures(self):
        counted = {}
        for r in self.reverts:
            counted[r["repo"]] = counted.get(r["repo"], 0) + 1
        self.assertEqual(self.manifest["repos"], dict(sorted(counted.items())))
        self.assertEqual(self.manifest["repos_total"], len(counted))
        clean_repos = {}
        for r in self.clean:
            clean_repos[r["repo"]] = clean_repos.get(r["repo"], 0) + 1
        self.assertEqual(self.manifest["clean_repos"], dict(sorted(clean_repos.items())))

    def test_every_repository_in_the_fixtures_is_in_the_clone_manifest(self):
        # This is the defect that cost a stranger a hard stop at one repo out of eleven:
        # the fixtures referenced a repository the clone manifest had dropped, so
        # --from-manifest could not reach 68/68 and nothing said why.
        listed = {entry["repo"] for entry in clones()["repos"]}
        used = {r["repo"] for r in self.rows}
        self.assertEqual(sorted(used - listed), [],
                         "these repositories have fixtures but no clone entry, so "
                         "corpus/build.py --from-manifest cannot reach them")
        self.assertEqual(sorted(listed - used), [],
                         "these repositories are cloned for no fixture")

    def test_every_clone_is_pinned_to_a_full_sha(self):
        for entry in clones()["repos"]:
            with self.subTest(repo=entry["repo"]):
                self.assertRegex(entry["head_sha"], r"^[0-9a-f]{40}$",
                                 "a pin that is not a full sha cannot be reproduced")
                self.assertTrue(entry.get("head_date"))


class DataDictionaryTest(unittest.TestCase):
    """A field nobody documented is a field a stranger cannot use."""

    def test_every_field_in_the_data_is_documented(self):
        documented = open(os.path.join(FIXTURES, "README.md"), encoding="utf-8").read()
        fields = set()
        for name in ("reverts.jsonl", "clean.jsonl"):
            for row in load(name):
                fields.update(row.keys())
        missing = sorted(f for f in fields if "`%s`" % f not in documented)
        self.assertEqual(missing, [],
                         "fixtures/README.md does not document %s, so the data dictionary "
                         "and the data have drifted apart" % ", ".join(missing))


if __name__ == "__main__":
    unittest.main()
