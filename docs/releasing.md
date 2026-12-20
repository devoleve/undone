# Releasing

The wheel carries the fixtures, so a release is the corpus and the server at one version. That
version lives in `VERSION` and nowhere else: `pyproject.toml` reads it at build time, the server
prints it, and `tests/test_version.py` fails when `CITATION.cff`, `fixtures/manifest.json` or the
README's status line disagrees.

## What a tag does on its own

Push a tag and `release.yml` runs. It builds the sdist and the wheel, checks the metadata with
`twine`, installs the wheel into a clean environment, starts the server from it and calls
`corpus_stats`, then publishes a GitHub release named after the tag with both artifacts attached
and prints their names in the log. That part needs nothing from PyPI.

Publishing is the second job, and it is off unless the workflow is dispatched with
`publish: true`. A tag therefore produces a green run with the artifacts attached, not a red one.

## The one step that needs the account owner

PyPI's trusted publishing has to be configured once, by whoever owns the PyPI account, before
the publish job can work:

1. Sign in at https://pypi.org/manage/account/publishing/ and add a pending publisher:
   project `undone-mcp`, owner `phanindrasai27`, repository `undone`, workflow `release.yml`,
   environment `pypi`.
2. That is the whole configuration. There is no API token to store: the job authenticates with
   the OIDC identity of the run, which is why `release.yml` asks for `id-token: write`.

Until that exists, leave the publish job alone. Nothing in this repository is blocked by it: the
`uvx --from git+...` route in the README works from the tag or from `main` today.

## The sequence

    # 1. the version, in the one file that holds it
    echo 0.3.0 > VERSION
    # 2. the two files that state it, kept in step by hand and checked by the suite
    #    CITATION.cff  version:
    #    README.md     **Status: 0.3.0.**
    # 3. the entry that says what changed and what was measured
    #    CHANGELOG.md
    # 4. the checks, which must pass before the tag
    make test && make acceptance
    # 5. the tag, and the run it starts
    git tag -a v0.3.0 -m "0.3.0" && git push origin v0.3.0

## After the run

- Download the wheel from the release's assets (or from the run's artifacts, which hold the same
  files), and install it into an empty environment. `undone-mcp --version` must print the version you tagged.
- If publishing is switched on, check that https://pypi.org/project/undone-mcp/ serves that
  version, and only then add the PyPI install line to the README. `tests/test_readme_numbers.py`
  fails while a `pip install` line in the README names anything that is not a release URL, so a
  page that promises a package before it exists cannot ship.

## What is not automated

The PyPI click in step 1, and the decision that a release is worth making. Everything else in
this document is a workflow or a test.
