# undone: a benchmark of changes projects undid

A set of real changes that passed review and CI, landed on the default branch, and were
then reverted, published so that anyone can point their own eval at them.

**Status: corpus 0.2.0. The scorers exist; the guide does not yet.**

## One command

    python3 corpus/verify.py

It re-opens every clone, checks that each known-bad commit exists, that its revert body
names that exact commit, that no control commit has a revert naming it, and that every
fixture has a truth line. Today: `68/68 revert fixtures verified` and
`54/54 clean fixtures verified`.

    python3 corpus/show.py 1

prints one fixture, its truth and the git commands that re-derive it.

## The problem this solves

Eval techniques are usually argued about, not measured. Measuring one needs failures with
known answers, and the usual source is somebody's opinion about what a bad output looks
like. This corpus uses a source that does not depend on opinion: a commit that passed
review, passed CI, landed, and was then reverted. The repository states the verdict about
itself, and the revert body names the commit it undoes, so the ground truth is a fact in
the git history.

The question a fixture answers: **would your grader have stopped this change at merge
time?**

## What is in it

68 known-bad changes from 11 repositories, and 54 control changes from 9 of them. Full
breakdown in `fixtures/manifest.json`.

| tier | fixtures | meaning |
|---|---|---|
| A | 8 | the revert states a reason |
| B | 60 | a source change reverted, no stated reason |
| C | 0 | reverted, but the change looks like housekeeping |
| D | 54 | control: source changes with no revert in history |

Tier A carries `catchable_by`, because not every reverted change is a defect:

| catchable_by | tier A count |
|---|---|
| suite_run | 3 |
| downstream_suite | 1 |
| static_check | 1 |
| none_not_a_defect | 3 |

Of the 8 changes a project undid with a stated reason, 5 were catchable by a machine and 3
were never defects. Quote that with the n.

## The control set

`fixtures/clean.jsonl`: 54 source changes from 9 of the same repositories, dated 2013 to
2025, with no revert anywhere in that repository's history as of 2026-12-20. They are what
a false-alarm rate is measured against.

Absence of a revert is weaker evidence than a revert. A false-alarm rate computed here is
a floor, and should be reported as "flags on changes that survived", not as accuracy.

## How to use it

1. Point your grader at `bad_sha` for each fixture, in a clone of that repository at that
   commit.
2. Count a fixture as caught when the grader rejects it.
3. Report catch rate over fixtures whose `catchable_by` is not `none_not_a_defect`, and
   print the uncatchable ones separately and by name.
4. Report the false-alarm rate on `clean.jsonl` in the same table. A grader that rejects
   everything catches every fixture and is worthless.

## Repository map

    fixtures/reverts.jsonl   the known-bad changes, one JSON object per line
    fixtures/clean.jsonl     the control set, same shape
    fixtures/manifest.json   counts, tiers, per-repo coverage
    fixtures/README.md       schema, and how to add a fixture
    corpus/build.py          rebuilds the fixtures from clones
    corpus/verify.py         re-checks every fixture against its clone
    corpus/show.py           prints one fixture and its reproduction
    corpus/score.py          the deterministic scorers and the matrix
    corpus/clones.json       the clones and their pinned HEAD shas
    docs/limits.md           what this benchmark cannot support

## Limits

Read `docs/limits.md` before quoting a number. The short version: the unit is a reverted
change, not an agent run; tier A is 8 fixtures; the control set is a floor; and the sample
is biased toward changes somebody noticed and bothered to undo.
