# Changelog

The corpus version and the package version are the same number, held in `VERSION`. A figure
quoted below is one a command in this repository prints; a figure whose command is not here does
not belong here.

## 0.2.0

### The repository now checks itself, on every push
Three workflows. `test.yml` runs the suite on 3.9 through 3.13, builds the wheel, installs it
into a clean environment outside the repository and speaks MCP to it from there, then runs the
README as a stranger meets it in a fresh virtualenv. `corpus.yml` clones the eleven repositories
at their pinned shas, re-derives every fixture from scratch, requires `68/68` and `54/54`, runs
the scorers and fails if `results/` changes. `release.yml` builds the wheel and the sdist on a
tag, checks the metadata with `twine`, serves the corpus from the installed wheel, and publishes a GitHub
release with both artifacts attached; publishing sits behind `publish: true` because PyPI needs a trusted publisher that
only the account owner can configure (`docs/releasing.md`).

Before this, nothing ran on a push. A commit that broke the corpus or the server landed silently
and the first person to notice was a reader.

### The page's numbers are checked against the commands that print them
`tests/test_readme_numbers.py` reads the figures the README states — the class counts, the tier
table, the eleven repositories and pytest's share, the `catchable_by` table, the sentence about
the eight stated-reason reverts, the example `score_submission` response, the everything-flagged
precision, and the `68/68` and `54/54` lines — and compares each with what the server answers
for the same call. No expected number is stored in the test: the page is the expectation and the
command is the fact, so it can fail in either direction, a page that drifted from the code and a
code change that made the page wrong. `tests/test_readme.py` fails if a section appears twice or
if the repository map names a path that is not there.

### One version, in one file
The repository existed to point at this failure and had it: `pyproject.toml` said 0.1.0, the
server printed 0.1.0, `CITATION.cff` said 0.3.0, `fixtures/manifest.json` said corpus 0.2.0 and
the README said corpus 0.2.0. Five files, three answers, on a repository whose point is that
records should agree with their source. The version now lives in `VERSION`; the build backend
reads it, the server prints it, and `tests/test_version.py` fails when `pyproject.toml`,
`CITATION.cff`, `fixtures/manifest.json`, the README status line or `--version` disagrees.
The wheel is now `undone_mcp-0.2.0-py3-none-any.whl` and the sdist carries the same number.
The corpus number wins over the 0.3.0 that `CITATION.cff` claimed, because the fixtures are what
a version describes here and no 0.3.0 was ever tagged or released.

### A suite, instead of one self-test
`make test` runs 72 checks with no network and no clones: the corpus data against its own
manifest and against the clone manifest (the defect that cost a stranger a hard stop at one
repository out of eleven), every field documented in `fixtures/README.md`, the server driven over
stdio as a client drives it — handshake, all five tools, blind and truth views, resources, error
codes, a malformed line, a batch, `UNDONE_ROOT` pointing at nothing — the scoring arithmetic on
submissions built from the corpus, and the offline `get_diff` branch against a local clone.
`corpus/mcp_server.py --selftest` stays as the server's own smoke test; it is no longer the only
check in the repository, and it was never able to fail on a wrong number.

### The README is executed, not read
`tools/acceptance.py` builds a virtualenv, installs the package the way the README says, runs
every command block on the page with the paths it names, and then does what a stranger does in
their first ten minutes: `--version`, `--selftest`, a real MCP handshake against the installed
`undone-mcp` from outside the repository, and `UNDONE_ROOT` pointing at nothing, which must fail
closed rather than quietly read the fixtures beside the script. Commands that cannot run
unattended are listed with the reason, and the list is short on purpose.

### The example response is a real one
The `score_submission` block on the page was hand-typed. It is now a fenced block the test
parses, and the test makes the same call — flag the five catchable tier-A fixtures, decline the
three that were never defects, flag none of five controls — and compares every group. The
`caveats` list is left out of the block for length and is checked by `tests/test_score.py`.

### Three numbers disagreed with the corpus, and two of them were in the docs
`fixtures/README.md` documented `bad_paths` and `src_paths` but not `paths`, the field the control
set uses; `corpus_stats` counted repositories across both classes, so it reported 33 pytest
changes where the page and the manifest say 27 of the 68; and `docs/limits.md` said pytest was 29
of 68. Each is now checked: the data dictionary against the fields that appear, the statistic
against `fixtures/manifest.json`, and the docs against the server. A repository whose subject is
records that disagree with their source had three of its own.

### The data dictionary was missing a field
`fixtures/README.md` documented `bad_paths` and `src_paths` but not `paths`, which is the field
the control set uses. `tests/test_fixtures.py` now fails when a field in the data is not in the
dictionary, which is how this was found.

## 0.1.0

The corpus, the four scorers, the verifier, the shower, `corpus/build.py`, and the MCP server as
a standard-library stdio process with five tools and two resources. 68 reverted changes and 54
controls from 11 repositories, 8 of the reverted changes carrying a stated reason. Published as
source only; `uvx --from git+https://github.com/phanindrasai27/undone undone-mcp` was the only
way to run it.
