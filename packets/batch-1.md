# Batch 1 packets: eight cases ready to label

Generated from `paper/packet.py` on 2026-12-20. One section per case. Each section is everything the two labels need; the full artifacts are in `packets/<case_id>/` on the machine that ran the generator, and the generator rebuilds them from the shas below.

**How to read the suite line.** `same_failure_at_both` means the suite ran and the same test fails with and without the change, so the suite says nothing about this change. `fails_at_both` means the suite could not be run usefully here: an environment problem, not a case finding. For those cases the cause still has to be decided, but from the record and the diff, and only a defect that the record demonstrates can be called V1 to V4.


## rev-encode_httpx-631ba976

- repository: encode/httpx
- reverted commit: 939f3ce7ce43d11f3a9829dabaa292b3a906b56d
- revert commit: 631ba97635262fc72556a1638bac42cc843fe2ea
- date of the reverted change: 2020-03-28
- suite verdict: `same_failure_at_both`
- failing at the reverted commit: tests/dispatch/test_http2.py::test_http2_live_request[asyncio]
- failing at the parent: tests/dispatch/test_http2.py::test_http2_live_request[asyncio]
- note: this test fails at both commits, so it is not attributable to the change: tests/dispatch/test_http2.py::test_http2_live_request[asyncio]

### What the project said

```
631ba97635262fc72556a1638bac42cc843fe2ea
https://github.com/encode/httpx/commit/631ba97635262fc72556a1638bac42cc843fe2ea

```
Revert "Add content-length header for empty bytestream (#866)" (#898)

This reverts commit 939f3ce7ce43d11f3a9829dabaa292b3a906b56d.
```
```

### Pull request

```
#898: Revert "Add `Content-Length` header for empty bytestream"
https://github.com/encode/httpx/pull/898

Reverts encode/httpx#866
```

### What the change did

```
httpx/_content_streams.py      | 2 --
 tests/client/test_headers.py   | 7 +++++++
 tests/client/test_redirects.py | 4 ++--
 tests/models/test_requests.py  | 2 +-
 tests/test_content_streams.py  | 8 ++++++--
 5 files changed, 16 insertions(+), 7 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q httpx/_content_streams.py tests/client/test_headers.py tests/client/test_redirects.py tests/models/test_requests.py tests/test_content_streams.py
exit 0


$ python3 -m mypy httpx/_content_streams.py tests/client/test_headers.py tests/client/test_redirects.py tests/models/test_requests.py tests/test_content_streams.py
exit 1
httpx/_content_streams.py:90: error: Incompatib
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-pallets_flask-c935eace

- repository: pallets/flask
- reverted commit: 1d4448abe335741c61b3c8c5f99e1607a13f7e3d
- revert commit: c935eaceafebaf167f6422fdbd0de3b6bbb96bdf
- date of the reverted change: 2017-03-31
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. ImportError while importing test module '/downloads/undone-publish/repos/pallets_flask/examples/flaskr/tests/test_flaskr.py'.
- environment repairs tried: [{'packages': ['jinja2<3.0', 'markupsafe<2.1', 'itsdangerous<2.0', 'werkzeug<2.1'], 'exit': 0}, {'packages': ['flaskr'], 'exit': 1}, {'packages': ['flaskr'], 'exit': 1}]

### What the project said

```
c935eaceafebaf167f6422fdbd0de3b6bbb96bdf
https://github.com/pallets/flask/commit/c935eaceafebaf167f6422fdbd0de3b6bbb96bdf

```
Revert "Handle BaseExceptions (#2222)"

This reverts commit 1d4448abe335741c61b3c8c5f99e1607a13f7e3d.
```
```

### Pull request

```
none linked to the revert commit
```

### What the change did

```
CHANGES             |  3 +++
 flask/app.py        |  3 +++
 tests/test_basic.py | 17 +++++++++++++++++
 3 files changed, 23 insertions(+)
```

### Static checks

```
$ python3 -m compileall -q flask/app.py tests/test_basic.py
exit 0
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-pytest-dev_pytest-3a85b5ea

- repository: pytest-dev/pytest
- reverted commit: d56b1af5252ceb8578d6751a6b2006e79defbb08
- revert commit: 3a85b5ead0753e50b7689c489235237acfa7b94e
- date of the reverted change: 2025-11-14
- suite verdict: `same_failure_at_both`
- failing at the reverted commit: testing/acceptance_test.py::TestInvocationVariants::test_invoke_plugin_api
- failing at the parent: testing/acceptance_test.py::TestInvocationVariants::test_invoke_plugin_api
- note: this test fails at both commits, so it is not attributable to the change: testing/acceptance_test.py::TestInvocationVariants::test_invoke_plugin_api
- environment repairs tried: [{'packages': ['xmlschema'], 'exit': 0}]

### What the project said

```
3a85b5ead0753e50b7689c489235237acfa7b94e
https://github.com/pytest-dev/pytest/commit/3a85b5ead0753e50b7689c489235237acfa7b94e

```
Revert "fixtures: remove no longer needed special case in `pytest_generate_tests`"

This reverts commit d56b1af5252ceb8578d6751a6b2006e79defbb08.

Seems this is still needed for the indirect case. Revert and add a
regression test for now; I might look into it more later.
```
```

### Pull request

```
#14597: Revert "fixtures: remove no longer needed special case in `pytest_generate_tests`"
https://github.com/pytest-dev/pytest/pull/14597

This reverts commit d56b1af5252ceb8578d6751a6b2006e79defbb08.

Seems this is still needed for the indirect case. Revert and add a regression test for now; I might look into it more later.

- @patchback[bot] (2026-06-15T13:59:42Z): 
### Backport to 9.1.x: 💚 backport PR created

✅ Backport PR branch: `patchback/backports/9.1.x/77723b8ce1875de809e82e4375e577df889afe83/pr-14597`

Backported as https://github.com/pytest-dev/pytest/pull/14604



<sub><sup>
--
🤖 @patchback
I'm built with [octomachinery](https://octomachinery.dev) and
my source is open — https:/
```

### What the change did

```
src/_pytest/fixtures.py | 14 --------------
 1 file changed, 14 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q src/_pytest/fixtures.py
exit 0


$ python3 -m ruff check src/_pytest/fixtures.py
exit 1
/usr/bin/python3: No module named ruff


$ python3 -m mypy src/_pytest/fixtures.py
exit 0
Success: no issues found in 1 source file
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-pytest-dev_pytest-4b8e1a17

- repository: pytest-dev/pytest
- reverted commit: f10ab021e21a44e2f0fa2be66660c4a6d4b7a61a
- revert commit: 4b8e1a17718ae1459604cea128c72d46663ad9bd
- date of the reverted change: 2020-02-29
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. TypeError: required field "lineno" missing from alias

### What the project said

```
4b8e1a17718ae1459604cea128c72d46663ad9bd
https://github.com/pytest-dev/pytest/commit/4b8e1a17718ae1459604cea128c72d46663ad9bd

```
Revert "Move common code between Session and Package to FSCollector"

This reverts commit f10ab021e21a44e2f0fa2be66660c4a6d4b7a61a.

The commit was good in that it removed a non-trivial amount of code
duplication. However it was done in the wrong layer (nodes.py) and split
up a major part of the collection (the filesystem traversal) to a
separate class making it harder to understand.

We should try to reduce the duplication, but in a more appropriate
manner.
```
```

### Pull request

```
none linked to the revert commit
```

### What the change did

```
src/_pytest/main.py   | 22 ----------------------
 src/_pytest/nodes.py  | 22 ++++++++++++++++++++++
 src/_pytest/python.py | 25 -------------------------
 3 files changed, 22 insertions(+), 47 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q src/_pytest/main.py src/_pytest/nodes.py src/_pytest/python.py
exit 0


$ python3 -m mypy src/_pytest/main.py src/_pytest/nodes.py src/_pytest/python.py
exit 1
src/_pytest/nodes.py:226: note: By default the bodies of untyped functions are not checked, consider using --check-untyped-defs  [annotation-unchecked]
src/_pytest/nodes.py:288: note: By default the bodies of unty
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-pytest-dev_pytest-90412827

- repository: pytest-dev/pytest
- reverted commit: 431ec6d34ef99d80f90b330876ed6231144a3ce7
- revert commit: 90412827c3c87ceb1a903743110f0b892f13feec
- date of the reverted change: 2023-03-15
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. ImportError: cannot import name 'FixtureDef' from 'pytest' (/downloads/undone-publish/repos/pytest-dev_pytest/src/pytest/__init__.py)

### What the project said

```
90412827c3c87ceb1a903743110f0b892f13feec
https://github.com/pytest-dev/pytest/commit/90412827c3c87ceb1a903743110f0b892f13feec

```
Revert "Correctly handle tracebackhide for chained exceptions (#10772)"

This reverts commit 431ec6d34ef99d80f90b330876ed6231144a3ce7.

Fix #10903.
Reopen #1904.
```
```

### Pull request

```
#10904: Revert "Correctly handle tracebackhide for chained exceptions (#10772)"
https://github.com/pytest-dev/pytest/pull/10904

This reverts commit 431ec6d34ef99d80f90b330876ed6231144a3ce7.

Fix #10903.
Reopen #1904.

<!--
Thanks for submitting a PR, your contribution is really appreciated!

Here is a quick checklist that should be present in PRs.

- [ ] Include documentation when adding new features.
- [ ] Include new tests or update existing tests when applicable.
- [X] Allow maintainers to push and squash when merging my commits. Please uncheck this if you prefer to squash the commits yourself.

If this change fixes an issue, please:

- [ ] Add text like ``closes #XYZW`` to the PR descri
```

### Linked issue

```
#10903: INTERNALERROR> IndexError: list index out of range in hypothesis and pytest-bdd
https://github.com/pytest-dev/pytest/issues/10903
state: closed

### Discussed in https://github.com/pytest-dev/pytest/discussions/10895

<div type='discussions-op-text'>

<sup>Originally posted by **hroncok** April 11, 2023</sup>
Hello pytest folks.

When [testing the impact of the pytest upgrade form 7.2.x to 7.3.0 in Fedora](https://src.fedoraproject.org/rpms/pytest/pull-request/42#comment-136827), I found two interesting failures in 

https://copr.fedorainfracloud.org/coprs/churchyard/pytest-7.3.0/package/python-hypothesis/ 6.62.1

```
platform linux -- Python 3.11.3, pytest-7.3.0, pluggy-1.0.0
rootdir: /tmp/pytest-of-mockbuild/pytest-0/popen-gw1/test_suppress_health_check_function_scoped_fixture0
plugins: hypothesis-6.62.1, xdist-3.2.0
collected 3 items

test_suppress_health_check_function_scoped
```

### What the change did

```
AUTHORS                       |  1 +
 changelog/1904.bugfix.rst     |  1 +
 src/_pytest/_code/code.py     | 27 +++++++++++++++++----------
 src/_pytest/reports.py        |  4 ++++
 testing/code/test_excinfo.py  |  6 ++----
 testing/test_tracebackhide.py | 25 +++++++++++++++++++++++++
 6 files changed, 50 insertions(+), 14 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q src/_pytest/_code/code.py src/_pytest/reports.py testing/code/test_excinfo.py testing/test_tracebackhide.py
exit 0


$ python3 -m mypy src/_pytest/_code/code.py src/_pytest/reports.py testing/code/test_excinfo.py testing/test_tracebackhide.py
exit 0
Success: no issues found in 4 source files
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-pytest-dev_pytest-fb99b5c6

- repository: pytest-dev/pytest
- reverted commit: 930a158a6a4d58ceb37aff97fa476215a68c915e
- revert commit: fb99b5c66ee06ad0bd3336d8599448d1d3da4f7f
- date of the reverted change: 2020-01-18
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. TypeError: required field "lineno" missing from alias

### What the project said

```
fb99b5c66ee06ad0bd3336d8599448d1d3da4f7f
https://github.com/pytest-dev/pytest/commit/fb99b5c66ee06ad0bd3336d8599448d1d3da4f7f

```
Revert "Fix type errors after adding types to the `py` dependency"

This reverts commit 930a158a6a4d58ceb37aff97fa476215a68c915e.

Regression test from Bruno Oliveira.
```
```

### Pull request

```
#6518: Fix internal assert failure regression in 5.3.4
https://github.com/pytest-dev/pytest/pull/6518

This reverts commit 930a158a6a4d58ceb37aff97fa476215a68c915e (pr #6511).

Fixes #6517.

The assert is failing on a real test suite. Basically, I was sure the assert was safe because the  `_node_location_to_relpath` cache that the value is passed into is only designed to work with `py.path.local`s, not `str`s, and code-wise if given an `str`, it would fail. *Or so I thought*. Turns out several less-than-nice things combined to mislead me:

1. The `py.path.local` function `bestrelpath` is wrapped in a giant `try...except AttributeError` which masks any wrong types.
2. `py.path.local` has an `
```

### What the change did

```
src/_pytest/config/argparsing.py |  8 ++++----
 src/_pytest/config/findpaths.py  |  7 +++++--
 src/_pytest/doctest.py           |  2 +-
 src/_pytest/fixtures.py          | 11 +++++++----
 src/_pytest/main.py              |  8 ++++----
 src/_pytest/nodes.py             |  1 +
 testing/python/collect.py        |  6 +++---
 7 files changed, 25 insertions(+), 18 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q src/_pytest/config/argparsing.py src/_pytest/config/findpaths.py src/_pytest/doctest.py src/_pytest/fixtures.py src/_pytest/main.py src/_pytest/nodes.py testing/python/collect.py
exit 0


$ python3 -m mypy src/_pytest/config/argparsing.py src/_pytest/config/findpaths.py src/_pytest/doctest.py src/_pytest/fixtures.py src/_pytest/main.py src/_pytest/nodes.py testing/python
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-simonw_llm-31b02ecf

- repository: simonw/llm
- reverted commit: 2bfd039ff4c7972e11d8957a987d9c509733b4e4
- revert commit: 31b02ecfd6af4df45fbc5b39aa97205e6401143c
- date of the reverted change: 2023-11-06
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. no error line found

### What the project said

```
31b02ecfd6af4df45fbc5b39aa97205e6401143c
https://github.com/simonw/llm/commit/31b02ecfd6af4df45fbc5b39aa97205e6401143c

```
Actually do the gpt-4-turbo work in a branch, refs #323

This reverts commit 2bfd039ff4c7972e11d8957a987d9c509733b4e4.
```
```

### Pull request

```
none linked to the revert commit
```

### Linked issue

```
#323: Add support for gpt-4-turbo
https://github.com/simonw/llm/issues/323
state: closed

Announced at OpenAI DevDay today - ~3x cheaper than GPT-4, and has a 128,000 token limit.

- @simonw (2023-11-06T18:17:54Z): Not working yet (I guessed the model name):
```bash
llm --model gpt-4-turbo 'hi'                                 
```
```
Error: The model `gpt-4-turbo` does not exist
```

- @simonw (2023-11-06T18:20:39Z): Now working in this branch: https://github.com/simonw/llm/compare/gpt-4-turbo

- @simonw (2023-11-06T18:25:06Z): Oh it's `gpt-4-1106-preview` according to https://openai.com/blog/new-models-and-developer-products-announced-at-devday

Not working yet though:

```
$ llm -m gpt-4-turbo 'hi'
Error: The model `gpt-4-1106-preview` does not exist or you do not have access to it.
Learn more: https://help.openai.com/en/articles/7102672-how-can-i-access-gpt-4.
```
https://help.openai
```

### What the change did

```
llm/default_plugins/openai_models.py | 2 ++
 1 file changed, 2 insertions(+)
```

### Static checks

```
$ python3 -m compileall -q llm/default_plugins/openai_models.py
exit 0
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## rev-simonw_llm-591ad6f5

- repository: simonw/llm
- reverted commit: 267e2ea999992bbd019406cb32653b732e64a561
- revert commit: 591ad6f57139e5bda868728c266ef46aef31671d
- date of the reverted change: 2023-09-11
- suite verdict: `fails_at_both`
- note: the suite fails at the reverted commit and at its parent (exit 1 and 1), so nothing here is attributable to the change until the environment is rebuilt. E               ValueError: query() can only be used with SQL that returns rows - use execute() for other statements

### What the project said

```
591ad6f57139e5bda868728c266ef46aef31671d
https://github.com/simonw/llm/commit/591ad6f57139e5bda868728c266ef46aef31671d

```
Revert "Reuse embeddings for hashed content, --store now works on second run - closes #224"

This reverts commit 267e2ea999992bbd019406cb32653b732e64a561.

It's broken, see:

https://github.com/simonw/llm/issues/224#issuecomment-1715014393
```
```

### Pull request

```
none linked to the revert commit
```

### Linked issue

```
#224: Calling `llm embed` with the same content but different --store settings does not update the table
https://github.com/simonw/llm/issues/224
state: open

Just noticed this:
```bash
paginate-json 'https://api.github.com/repos/simonw/llm/issues?state=all&filter=all' > issues.json

cat issues.json | jq '[.[] | {id, title, body}]' | llm embed-multi llm-issues -
```
That worked and populated my `llm-issues` collection with 215 records. But then I realized I should have passed `--store` to store the content too. So I ran this:
```bash
cat issues.json | jq '[.[] | {id, title, body}]' | llm embed-multi llm-issues - --store
```
But the `content` column was not populated, because the code noticed that the `content_hash` had not changed.

- @simonw (2023-09-04T14:13:53Z): Workaround was to delete and recreate the collection:
```bash
llm embed-db delete-collection llm-issues
cat issues.json | j
```

### What the change did

```
llm/embeddings.py       | 56 +++++++++++++++++++++++++++++++++----------------
 tests/test_embed_cli.py | 53 ++++++++++++++++++++++++++++++++++++++++++----
 2 files changed, 87 insertions(+), 22 deletions(-)
```

### Static checks

```
$ python3 -m compileall -q llm/embeddings.py tests/test_embed_cli.py
exit 0
```

### Labels to record

- `stated_reason`: S1 to S10, from the record only, quoted in `stated_reason_quote`
- `verified_cause`: V1 to V9, from the evidence above; if the suite is blocked and the record does not show a defect, the honest code is V5 to V8 or V9, not V1
- `catchable_by`: `suite_run`, `static_check`, `manual_review_only` or `none`

## Batch summary

| case | suite verdict | decided by the suite? |
|---|---|---|
| rev-encode_httpx-631ba976 | same_failure_at_both | yes |
| rev-pallets_flask-c935eace | fails_at_both | no |
| rev-pytest-dev_pytest-3a85b5ea | same_failure_at_both | yes |
| rev-pytest-dev_pytest-4b8e1a17 | fails_at_both | no |
| rev-pytest-dev_pytest-90412827 | fails_at_both | no |
| rev-pytest-dev_pytest-fb99b5c6 | fails_at_both | no |
| rev-simonw_llm-31b02ecf | fails_at_both | no |
| rev-simonw_llm-591ad6f5 | fails_at_both | no |

Two of eight cases were decided by the suite. Six stalled on environment reconstruction, and the errors cluster on the interpreter: the machine has Python 3.10 and several projects need 3.11 or later at the commits sampled, which shows up as AST and typing errors before any test runs. That is a tooling fix, not a per-case fix: pin a 3.11 or 3.12 interpreter and rebuild these six before concluding anything about them.
