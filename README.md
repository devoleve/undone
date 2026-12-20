# undone

A corpus of real changes that projects merged, then undid.

Every fixture is a commit that passed review, passed CI, landed on the default branch, and
was later reverted by a commit whose body names it. The project's own history states the
verdict, so the ground truth is a fact in git rather than an opinion about what bad code
looks like.

**Status: 0.2.0.** 68 reverted changes and 54 controls from 11 repositories. The
scorers, the verifier and an MCP server run; the guide is not written yet.

## What this is for

The question a fixture answers: **would your grader have stopped this change at merge time?**

Point a check, a linter, a model or a review agent at the reverted commit, in a clone at
that commit, and see whether it rejects it. Then run the same check over the control set and
count the flags. A grader that rejects everything catches every fixture and is worthless,
which is why the control set ships with the corpus.

## What is in it

| tier | fixtures | meaning |
|---|---|---|
| A | 8 | the revert states a reason |
| B | 60 | a source change reverted, no stated reason |
| C | 0 | reverted, but the change looks like housekeeping |
| D | 54 | control: source changes with no revert in their history |

The 11 repositories are Python and TypeScript: `pytest-dev/pytest` (27 of the 68),
`confident-ai/deepeval`, `pydantic/pydantic`, `EleutherAI/lm-evaluation-harness`,
`jlowin/fastmcp`, `encode/httpx`, `openai/openai-python`, `simonw/llm`, `pallets/flask`,
`modelcontextprotocol/python-sdk`, `openai/evals`. There is no Go, Rust or Java repository
in the set.

### The eight stated-reason reverts

Tier A is the only part of the corpus where the project says why it undid the change, and it
carries a `catchable_by` field saying whether a machine check could have caught it:

| catchable_by | count |
|---|---|
| `suite_run` | 3 |
| `downstream_suite` | 1 |
| `static_check` | 1 |
| `none_not_a_defect` | 3 |

So: of the 8 changes a project undid with a stated reason, 5 were catchable by a machine and
3 were never defects. **Quote that with the n.** Eight cases is a pilot, not a rate, and no
confidence interval belongs on it.

The other 60 reverted changes have no stated reason. They are published for completeness and
for anyone who wants to label them; a catch rate over them would mix defects with design
reversals and housekeeping.

## One command

    python3 corpus/verify.py

It re-opens every clone, checks that each known-bad commit exists, that its revert body names
that exact commit, that no control commit has a revert naming it, and that every fixture has
a truth line. It prints `68/68 revert fixtures verified` and `54/54 clean fixtures verified`.
It needs the clones, which are not in this repository (see below).

    python3 corpus/show.py 1

prints one fixture, its truth line, and the git commands that re-derive it.

    python3 corpus/score.py

runs the four deterministic scorers and writes `results/matrix.json` and `results/matrix.md`.

## Use it from an MCP client

The corpus is also an MCP server, so an agent can work through it rather than read about it:
list fixtures, pull one with the commands that reproduce it, and score a set of verdicts for
catches and false alarms.

    uvx --from git+https://github.com/phanindrasai27/undone undone-mcp

From a clone, with nothing installed and no network:

    python3 corpus/mcp_server.py

Any client that launches a stdio server will take it. The JSON config most of them read:

    {
      "mcpServers": {
        "undone": {
          "command": "uvx",
          "args": ["--from", "git+https://github.com/phanindrasai27/undone", "undone-mcp"]
        }
      }
    }

Five tools:

| tool | what it does |
|---|---|
| `corpus_stats` | counts by class, tier, repository and `catchable_by` |
| `list_fixtures` | ids, subjects and file counts, filtered by class, tier, repo or `catchable_by`, with labels withheld |
| `get_fixture` | one fixture, the commands that reproduce it and where to clone it. `view=blind` (the default) is what a reviewer had at merge time; `view=truth` adds the label |
| `get_diff` | the patch, from a local clone if there is one, otherwise from github.com |
| `score_submission` | verdicts in, catches and false alarms out, with the coverage behind each number |

The server is standard-library Python and writes nothing. It reads `fixtures/*.jsonl`, and
the only thing it fetches from the network is a commit diff, when you ask for one and no
local clone has it.

Judging blind is the point. `get_fixture` withholds the revert and the truth line until you
ask for `view=truth`, and `score_submission` reports catches and false alarms together,
because a grader that flags everything catches every fixture and is worthless. It reports
the coverage too: a rate over 12 of 68 reverted changes is not the corpus rate, and the tool
says so in its own output.

```json
{
  "catches": {"flagged": 5, "judged": 5, "rate": 100.0},
  "false_alarms": {
    "controls": {"flagged": 0, "judged": 5, "rate": 0.0},
    "reverted_but_not_a_defect": {"flagged": 0, "judged": 3, "rate": 0.0},
    "total": {"flagged": 0, "judged": 8, "rate": 0.0}
  },
  "precision": {"flagged": 5, "judged": 5, "rate": 100.0},
  "coverage": {"reverted_changes": "8/68", "clean_changes": "5/54"}
}
```

That is a real response: a grader that flagged the five tier-A changes a machine could have
caught, declined the three that were never defects, and flagged none of five controls. The
response also carries a `caveats` list, left out of the block above for length;
`tests/test_readme_numbers.py` makes the same call and compares every number here with what
comes back, so this block cannot drift from the server.

The same grader with everything flagged reads 5 catches, 8 false alarms and 38.5% precision. A
flag on one of the three never-defect reverts is a false alarm, not a catch, because the
corpus label says that change was not wrong.

More detail, including the argument for each tool and what the server does not do:
`docs/mcp.md`.

## Getting the clones

`repos/` is gitignored. `corpus/clones.json` records the 11 repositories and the HEAD sha
each was pinned to on 2026-12-20, so a clone can be reproduced at the same point:

    git clone https://github.com/<owner>/<name> repos/<owner>_<name>
    git -C repos/<owner>_<name> checkout <head_sha>

`corpus/build.py` does that from the manifest and can find candidate fixtures in any other
repository (see below).

## Repository map

    VERSION                  the one version, read by the build and printed by the server
    fixtures/reverts.jsonl   the known-bad changes, one JSON object per line
    fixtures/clean.jsonl     the control set, same shape
    fixtures/manifest.json   counts, tiers, per-repo coverage
    fixtures/README.md       the data dictionary: every field, and how to add a fixture
    corpus/build.py          finds candidate reverts in a repository, and clones the corpus
    corpus/verify.py         re-checks every fixture against its clone
    corpus/show.py           prints one fixture and its reproduction
    corpus/score.py          the deterministic scorers and the matrix
    corpus/mcp_server.py     the corpus as an MCP server, standard library only
    corpus/clones.json       the clones and their pinned HEAD shas
    pyproject.toml           packaging, so the MCP server runs from `uvx`
    docs/limits.md           what this corpus cannot support
    docs/mcp.md              the MCP server: tools, arguments, client config, limits
    paper/paper.md           the protocol draft for the audit, results as placeholders
    paper/SOPs.md            the operating procedures for running that audit
    tests/                   the suite: the data, the server over stdio, the scoring, this page
    tools/acceptance.py      this README executed in a fresh virtualenv
    .github/workflows/       test, corpus and release
    Makefile                 the commands a contributor runs
    CHANGELOG.md             what changed, and what was measured
    docs/releasing.md        the tag-and-publish sequence

## Growing the corpus

`corpus/build.py` is the harness the fixtures came from. It takes a repository, finds every
commit whose body says `This reverts commit <sha>`, resolves the target, and emits one
candidate object per revert with the git-derived fields filled and `truth`, `tier` and
`catchable_by` left empty on purpose:

    python3 corpus/build.py --repo pytest-dev/pytest --clone
    python3 corpus/build.py --from-file repos.txt --out candidates.jsonl

Nothing in it writes a label. Labels are written by a person reading the revert and the
change, before any scorer exists, and `corpus/verify.py` will refuse a fixture with no truth
line. That is the rule that makes the corpus worth anything, and scaling the corpus does not
change it.

## Running the checks

Everything this repository claims is checked by something a stranger can run:

    make test        # the data, the server over stdio, the scoring, this page, the version
    make acceptance  # every command in this README, in a fresh virtualenv
    make selftest    # the server's own pass over all five tools

`make test` needs nothing but python3. `make acceptance` builds a virtualenv and installs the
package into it, which is the one step that needs the network.

## What CI proves

Three workflows, on every push and pull request:

- `test.yml` runs the suite on 3.9 through 3.13, builds the wheel, installs it into a clean
  environment outside the repository and speaks MCP to it from there, then runs this page as
  a stranger meets it in a fresh virtualenv.
- `corpus.yml` clones the eleven repositories at their pinned shas, re-derives every fixture
  from scratch, requires `68/68` and `54/54`, runs the scorers and fails if `results/` changes.
  That is the job that keeps the numbers here re-executed rather than inherited.
- `release.yml` builds the wheel and the sdist on a tag, checks the metadata, installs the
  wheel into a clean environment and serves the corpus from it.

The page is checked twice, because a page fails in two ways. `tests/test_readme_numbers.py`
runs the commands this README shows and fails when a number on the page disagrees with what
they print, in either direction. `tools/acceptance.py` runs every command block on the page
and fails when one of them no longer runs at all. Neither stores an expected number: the page
is the expectation and the command is the fact.

## Releasing

A tag is a version marker until the PyPI trusted publisher exists for this repository, and
configuring it is a click only the account owner can make. `docs/releasing.md` has the
sequence, and the publish job stays behind `publish: true` so a tag produces a green run with
the wheel and the sdist attached rather than a red one.

## Limits

Read `docs/limits.md` before quoting a number. The short version: the unit is a reverted
change, not an agent run; tier A is 8 fixtures; the control set is a floor, because absence
of a revert is weaker evidence than a revert; the sample is biased toward changes somebody
noticed and bothered to undo; and Python and TypeScript dominate it.

## Licence and citation

MIT for the repository and the fixture metadata, which are facts about public commits (shas,
subjects, URLs) rather than copies of the code. See `LICENSE` and `CITATION.cff`.
