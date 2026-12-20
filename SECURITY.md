# Security

undone is a corpus and a stdio server. It reads files in its own repository and writes nothing.

## What it does with your machine

- `corpus/mcp_server.py` reads `fixtures/*.jsonl`, `fixtures/manifest.json`, `fixtures/README.md`
  and `docs/limits.md`. It writes no files, keeps no state and sends no telemetry.
- The only network call it can make is fetching `https://github.com/<repo>/commit/<sha>.diff`,
  and only when `get_diff` is called for a fixture and no local clone has that commit. Every
  other tool is answered from the repository.
- `corpus/build.py` clones repositories into `repos/`, which is gitignored. `corpus/score.py` and
  `corpus/verify.py` run `git` against those clones and nothing else.
- The corpus is metadata about public commits: shas, subjects, paths and URLs. It ships no source
  code from the projects it describes.

## A fixture that is wrong

A fixture whose revert does not name the commit, whose control has a revert in its history, or
whose truth line describes something other than what happened is a correctness bug in the
product. Open an issue with the fixture id and the command that shows it, or a pull request that
fixes the row. `python3 corpus/verify.py` re-derives every fixture from its clone, so a claim
about a fixture can be checked rather than argued about.

## Reporting a problem

Open a private security advisory on this repository rather than a public issue, and include the
smallest reproduction: the tool call, the fixture id, and what you got.
