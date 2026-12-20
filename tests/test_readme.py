"""The page is the front door, so it is checked for the things a reader trips over.

A section that appears twice is not a formatting complaint: the two copies drift, a change
lands in one of them, and the page contradicts itself while both copies still look right.
A repository map that names a path which does not exist sends a reader to nothing.
"""
import os
import re
import unittest
from collections import Counter

from tests.mcp_client import ROOT, rpc

README = os.path.join(ROOT, "README.md")
TEXT = open(README, encoding="utf-8").read()


def tools():
    result = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                 {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})[1]["result"]
    return [t["name"] for t in result["tools"]]


class ReadmeStructureTest(unittest.TestCase):
    def test_no_section_appears_twice(self):
        headings = [line.strip() for line in TEXT.splitlines() if re.match(r"^##\s+\S", line)]
        repeated = {h: n for h, n in Counter(h.lower() for h in headings).items() if n > 1}
        self.assertFalse(repeated, "the README repeats %s" % sorted(repeated))

    def test_the_tool_table_lists_exactly_the_tools_the_server_offers(self):
        idx = re.search(r"(?:Five|Four|Six) tools:", TEXT).end()
        table = TEXT[idx:].lstrip("\n").split("\n\n", 1)[0]
        listed = re.findall(r"^\| `([a-z_]+)` \| ", table, re.M)
        self.assertEqual(sorted(set(listed)), sorted(tools()),
                         "the table on the page and the server's tools/list disagree")

    def test_the_repository_map_names_paths_that_exist(self):
        start = TEXT.index("## Repository map")
        section = TEXT[start:].split("\n## ", 1)[0]
        block = section.split("\n\n", 1)[1]
        checked = 0
        for line in block.splitlines():
            if not line.startswith("    ") or not line.strip():
                continue
            path = line.strip().split()[0]
            if not re.match(r"^[\w./-]+$", path):
                continue
            checked += 1
            self.assertTrue(os.path.exists(os.path.join(ROOT, path)),
                            "the repository map names %s, which is not in the repository" % path)
        self.assertGreater(checked, 10, "the repository map parsed as %d paths" % checked)

    def test_the_page_does_not_promise_a_pypi_install(self):
        # undone is not published to PyPI yet, so a `pip install undone-mcp` line would send a
        # reader to a 404. When publishing is switched on, the line has to be a release URL or
        # this test needs a deliberate change.
        for match in re.findall(r"pip install (?:'|\")?([^\s'\"|]+)", TEXT):
            self.assertTrue(match.startswith("https://github.com/"),
                            "the page tells a reader to pip install %r, which is not published" % match)


class McpDocDriftTest(unittest.TestCase):
    """docs/mcp.md is the page a client author reads, so it is checked against the server."""

    def test_the_doc_documents_exactly_the_tools_and_arguments_the_server_has(self):
        text = open(os.path.join(ROOT, "docs", "mcp.md"), encoding="utf-8").read()
        sections = re.findall(r"^### `([a-z_]+)`(.*?)(?=^#{2,3} |\Z)", text, re.S | re.M)
        documented = {name: set(re.findall(r"^\| `([a-z_]+)` \| ", body, re.M))
                      for name, body in sections}
        listed = rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
                     {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})[1]["result"]["tools"]
        offered = {t["name"]: set((t["inputSchema"].get("properties") or {}).keys())
                   for t in listed}
        self.assertEqual(sorted(documented), sorted(offered),
                         "docs/mcp.md and the server do not offer the same tools")
        for name, args in offered.items():
            self.assertEqual(documented[name], args,
                             "docs/mcp.md documents %s for %s and the schema has %s"
                             % (sorted(documented[name]), name, sorted(args)))


if __name__ == "__main__":
    unittest.main()
