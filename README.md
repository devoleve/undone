# undone

A corpus of real changes that projects merged, then undid.

Every fixture is a commit that passed review, passed CI, landed on the default branch, and
was later reverted by a commit whose body names it. The project's own history states the
verdict, so the ground truth is a fact in git rather than an opinion about what bad code
looks like.

**Status: corpus 0.2.0.** 68 reverted changes and 54 controls from 11 repositories. The
scorers and the verifier run; the guide is not written yet.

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

## Getting the clones

`repos/` is gitignored. `corpus/clones.json` records the 11 repositories and the HEAD sha
each was pinned to on 2026-12-20, so a clone can be reproduced at the same point:

    git clone https://github.com/<owner>/<name> repos/<owner>_<name>
    git -C repos/<owner>_<name> checkout <head_sha>

`corpus/build.py` does that from the manifest and can find candidate fixtures in any other
repository (see below).

## Repository map

    fixtures/reverts.jsonl   the known-bad changes, one JSON object per line
    fixtures/clean.jsonl     the control set, same shape
    fixtures/manifest.json   counts, tiers, per-repo coverage
    fixtures/README.md       the data dictionary: every field, and how to add a fixture
    corpus/build.py          finds candidate reverts in a repository, and clones the corpus
    corpus/verify.py         re-checks every fixture against its clone
    corpus/show.py           prints one fixture and its reproduction
    corpus/score.py          the deterministic scorers and the matrix
    corpus/clones.json       the clones and their pinned HEAD shas
    docs/limits.md           what this corpus cannot support
    paper/paper.md           the protocol draft for the audit, results as placeholders
    paper/SOPs.md            the operating procedures for running that audit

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

## Limits

Read `docs/limits.md` before quoting a number. The short version: the unit is a reverted
change, not an agent run; tier A is 8 fixtures; the control set is a floor, because absence
of a revert is weaker evidence than a revert; the sample is biased toward changes somebody
noticed and bothered to undo; and Python and TypeScript dominate it.

## Licence and citation

MIT for the repository and the fixture metadata, which are facts about public commits (shas,
subjects, URLs) rather than copies of the code. See `LICENSE` and `CITATION.cff`.
