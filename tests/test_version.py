"""One source of truth for the version, and every file that states it checked against it.

The repository existed to point at exactly this failure and then had it: pyproject said
0.1.0, the server printed 0.1.0, CITATION.cff said 0.3.0, the manifest said corpus 0.2.0
and the README said corpus 0.2.0. A citation with the wrong version in it is worse than no
citation, and a stranger cannot tell which file to believe.

So the version lives in one file, VERSION, and this test fails when any statement of it
disagrees. Adding a sixth place that states a version means adding it here.
"""
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


class VersionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.version = read("VERSION").strip()

    def test_the_version_file_is_a_version(self):
        self.assertRegex(self.version, r"^\d+\.\d+\.\d+$",
                         "VERSION is the source of truth, so it has to be a plain X.Y.Z")

    def test_pyproject_takes_its_version_from_the_file(self):
        text = read("pyproject.toml")
        self.assertIn('dynamic = ["version"]', text,
                      "pyproject states its own version, which is a second source of truth")
        self.assertNotRegex(text, r'(?m)^version = "',
                            "pyproject has a literal version, so it can drift from VERSION")
        self.assertIn('path = "VERSION"', text,
                      "the build backend does not read VERSION, so the wheel would carry another number")

    def test_the_citation_states_the_same_version(self):
        m = re.search(r'(?m)^version: "([^"]+)"', read("CITATION.cff"))
        self.assertIsNotNone(m, "CITATION.cff states no version")
        self.assertEqual(m.group(1), self.version,
                         "CITATION.cff says %s and VERSION says %s; a citation with the wrong "
                         "version is worse than none" % (m.group(1), self.version))

    def test_the_manifest_states_the_same_version(self):
        manifest = json.loads(read("fixtures", "manifest.json"))
        self.assertEqual(manifest["corpus_version"], self.version,
                         "the wheel ships these fixtures, so the corpus version and the package "
                         "version are the same number")

    def test_the_readme_states_the_same_version(self):
        m = re.search(r"\*\*Status: ([\d.]+)\.\*\*", read("README.md"))
        self.assertIsNotNone(m, "the README status line no longer states a version")
        self.assertEqual(m.group(1), self.version,
                         "README.md says %s and VERSION says %s" % (m.group(1), self.version))

    def test_the_server_prints_the_same_version(self):
        out = subprocess.run([sys.executable, os.path.join(ROOT, "corpus", "mcp_server.py"),
                              "--version"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout.strip(), "undone %s" % self.version,
                         "the server prints a different version from the file the wheel is built from")


if __name__ == "__main__":
    unittest.main()
