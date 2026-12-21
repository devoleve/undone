# Limits

**The unit is a reverted change, not an agent run.** A commit is a human artefact. It does
not reproduce the failure an agent produces, which is often a confident summary of work it
did not do. Treat the corpus as a proxy: it answers "would a grader have stopped something
the project later decided was wrong", not "does this grader catch agent failures".

**Selection bias.** A change only enters the corpus if someone reverted it. Changes that
were wrong and never noticed, or noticed and quietly fixed forward, are invisible here.
Reverts also skew toward changes that broke something loudly.

**Tier A is 8 fixtures.** Any headline catch rate over catchable fixtures should be quoted
with that n. A matrix over 5 catchable fixtures is a pilot, not a ranking.

**Tier B is unclassified.** 60 fixtures are real reverts with no stated reason, as judged by the
person who wrote the label. They are published for completeness, but a catch rate over them
would mix defects with design reversals. Fifteen of them carry revert-body text that was not
read as a reason, so the field alone does not determine the tier.

**The control set is weak evidence.** `fixtures/clean.jsonl` is 54 changes with no revert
in their history. That is not proof they were correct, only that nobody undid them. A
false-alarm rate computed on it is a floor.

**The repositories are 11, and pytest is 27 of 68.** Every one of them is a Python project.
There is no Go, Rust, Java or TypeScript repository in the set.

**History can move.** Fixtures reference immutable commit shas, but a repository can be
deleted or made private. `corpus/verify.py` detects drift against a local clone; it cannot
detect a deleted upstream.

**Licensing.** MIT for the repository and the fixture metadata, which are facts about public
commits (shas, subjects, URLs) rather than copies of the code. See the README's licence
section for what that does and does not cover.
