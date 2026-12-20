# Record for pytest-dev/pytest@12b9bd58

## Revert commit 00d9640abc783e714881a2380af22ed77462ab21
https://github.com/pytest-dev/pytest/commit/00d9640abc783e714881a2380af22ed77462ab21

```
Revert "Fix teardown error reporting when `--maxfail=1` (#11721)"

Fix #12021.
Reopens #11706.

This reverts commit 12b9bd580198edf88a795b692cbd6a1a05fe408a.

This change caused a bad regression in pytest-xdist:
https://github.com/pytest-dev/pytest-xdist/issues/1024

pytest-xdist necessarily has special handling of `--maxfail` and session
fixture teardown get executed multiple times with the change.

Since I'm not sure how to adapt pytest-xdist myself, revert for now.

I kept the sticky `shouldstop`/`shouldfail` changes as they are good
ideas regardless I think.
```

## Pull request #12022: Revert "Fix teardown error reporting when `--maxfail=1` (#11721)"
https://github.com/pytest-dev/pytest/pull/12022

Fix #12021.
Reopens #11706.

This reverts commit 12b9bd580198edf88a795b692cbd6a1a05fe408a.

This change caused a bad regression in pytest-xdist: https://github.com/pytest-dev/pytest-xdist/issues/1024

pytest-xdist necessarily has special handling of `--maxfail` and session fixture teardown get executed multiple times with the change.

Since I'm not sure how to adapt pytest-xdist myself, revert for now.

I kept the sticky `shouldstop`/`shouldfail` changes as they are good ideas regardless I think.

<!--
Thanks for submitting a PR, your contribution is really appreciated!

Here is a quick checklist that should be present in PRs.

- [ ] Include documentation when adding new features.
- [ ] Include new tests or update existing tests when applicable.
- [X] Allow maintainers to push and squash when merging my commits. Please uncheck this if you prefer to squash the commits yourself.

If this change fixes an issue, please:

- [ ] Add text like ``closes #XYZW`` to the PR description and/or commits (where ``XYZW`` is the issue number). See the [github docs](https://help.github.com/en/github/managing-your-work-on-github/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword) for more information.

Unless your change is trivial or a small documentation fix (e.g., a typo or reword of a small section) please:

- [ ] Create a new changelog file in the `changelog` folder, with a name like `<ISSUE NUMBER>.<TYPE>.rst`. See [changelog/README.rst](https://github.com/pytest-dev/pytest/blob/main/changelog/README.rst) for details.

  Write sentences in the **past or present tense**, examples:

  * *Improved verbose diff output with sequences.*
  * *Terminal summary statistics now use multiple colors.*

  Also make sure to end the sentence with a `.`.

- [ ] Add yourself to `AUTHORS` in alphabetical order.
-->


- @bluetech (2024-02-23T09:49:45Z): @bbrown1867 FYI

## Issue #11706: Pytest aborts when fixture errors during teardown and `--maxfail=1`
https://github.com/pytest-dev/pytest/issues/11706
state: closed

- [x] a detailed description of the bug or problem you are having
- [x] output of `pip list` from the virtual environment you are using
- [x] pytest and operating system versions
- [x] minimal example if possible

## Description

Pytest aborts if a session-scoped fixture errors during teardown when (a) one or more test cases fail and (b) `--maxfail=1` is used.

When this happens, `test-report.xml` does not contain the teardown fixture error. This is problematic as users may want to also record teardown fixture errors when their test cases fail.

## Minimal Example

### Code

```python
import pytest


def some_condition() -> bool:
    return True


@pytest.fixture(scope="session", autouse=True)
def my_end_of_session_check():
    yield

    print("Running end of session check!")
    if some_condition():
        pytest.fail("Oh noes")


def test_case_1():
    pytest.fail("This is a failing test")


def test_case_2():
     pytest.fail("This is also a failing test")
```

### Args

`pytest example.py --maxfail=1 --junitxml=test-report.xml`

### Output

Console:

```txt
============================================================================== test session starts ===============================================================================
platform darwin -- Python 3.8.13, pytest-7.4.3, pluggy-1.3.0
rootdir: /Users/bbrown/Downloads
collected 2 items

example.py FRunning end of session check!
Traceback (most recent call last):
  File "/Users/bbrown/Downloads/.venv/bin/pytest", line 8, in <module>
    sys.exit(console_main())
  <clipped>
  File "/Users/bbrown/Downloads/.venv/lib/python3.8/site-packages/_pytest/fixtures.py", line 911, in _teardown_yield_fixture
    next(it)
  File "/Users/bbrown/Downloads/example.py", line 14, in my_end_of_session_check
    pytest.fail("Oh noes")
  File "/Users/bbrown/Downloads/.venv/lib/python3.8/site-packages/_pytest/outcomes.py", line 198, in fail
    raise Failed(msg=reason, pytrace=pytrace)
Failed: Oh noes
```

`test-report.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?><testsuites><testsuite name="pytest" errors="0" failures="1" skipped="0" tests="1" time="0.035" timestamp="2023-12-15T08:56:19.980572" hostname="macbookpro"><testcase classname="example" name="test_case_1" time="0.001"><failure message="Failed: This is a failing test">def test_case_1():
&gt;       pytest.fail("This is a failing test")
E       Failed: This is a failing test

example.py:18: Failed</failure></testcase></testsuite></testsuites>
```

### Expected Output

I expect pytest to not abort, and report "1 failed, 1 error, 1 skipped" in both the console and `test-report.xml` when this happens.

### Environment

__OS:__

macOS Sonoma 14.1.2

__Virtual environment:__

```txt
(.venv) % pip list
Package        Version
-------------- -------
exceptiongroup 1.2.0
iniconfig      2.0.0
packaging      23.2
pip            23.3.1
pluggy         1.3.0
pytest         7.4.3
setuptools     56.0.0
tomli          2.0.1
```

- @bbrown1867 (2023-12-15T14:58:33Z): Note that this also happens when the fixture is `module` scoped, but does _not_ happen if the fixture is `function` scoped. Will update the issue name to indicate this.

- @bluetech (2023-12-16T14:41:13Z): This is an interesting edge case you've stumbled upon.

### Background

pytest's setups/teardowns are managed by the [`SetupState`](https://github.com/pytest-dev/pytest/blob/047ba83dabe492af938104fe0058597f67a672be/src/_pytest/runner.py#L401) class.

You can see the docstring for how it works, but the important part here is that we're tearing down some `item` (test), we look at the next item (`nextitem`), see which fixtures the nextitem won't be needing, and tear them down in the context of `item`. In particular, the last item gets `nextitem = None` which tears down everything.

When `--maxfail=N` is used (or `-x` which is alias for `--maxfail=1`), if the N failures are reached, the runner [sets `session.shouldfail = ...`](https://github.com/pytest-dev/pytest/blob/047ba83dabe492af938104fe0058597f67a672be/src/_pytest/main.py#L547-L548C20), then the runner loop checks it and [exits the loop](https://github.com/pytest-dev/pytest/blob/047ba83dabe492af938104fe0058597f67a672be/src/_pytest/main.py#L355-L356).

### Problem

Let's call the Nth failing test "test N" and assume there is at least one test after it, "test N + 1", which shares some higher-scoped fixtures.

"test N" is torn down with `nextitem = test N + 1`, then `shouldfail` is set and the loop exits. But, all of the remaining fixtures weren't torn down because nothing told them to.

To fix this, pytest in a last ditch effort runs the remaining teardowns in a [`pytest_sessionfinish` hook](https://github.com/pytest-dev/pytest/blob/047ba83dabe492af938104fe0058597f67a672be/src/_pytest/runner.py#L106-L107). 

But this `pytest_sessionfinish` hook currently is not written to handle exceptions, except for `pytest.exit`, even though it executes user code. So if one of the remaining teardowns raises, the exception just propagates.

### Possible solution 1

Catch the exceptions from the `pytest_sessionfinish` and issue some warning.

This would work, however then the teardown failures aren't reported in the context of any test. In particular they won't show in any xml reports and such.

### Possible solution 2

Detect when an item had set `shouldfail = True`, then instead of tearing it down with `nextitem = item N+1`, tear it down with `nextitem = None`.

This would work and run the teardowns in the context of the test, but is a bit dangerous - doesn't handle the case where plugins reset `shouldfail`. Also, I think there are other cases where we bail early, those would still need `pytest_sessionfinish` and the problem would still be possible there.

- @bbrown1867 (2023-12-18T15:09:02Z): Thanks for the detailed reply @bluetech! 

The real pain point here is the lack of reporting - my team's observability tools consume `test-report.xml` and want all errors/failures to be reported such that we can triage them. Because of that, I'll try to investigate _Possible solution 2_ you've outlined above.

- @bbrown1867 (2023-12-18T16:07:15Z): > Detect when an item had set shouldfail = True, then instead of tearing it down with nextitem = item N+1, tear it down with nextitem = None.

This was pretty easy to implement, basically a one-line change in `pytest_runtest_teardown`:

```python
def pytest_runtest_teardown(item: Item, nextitem: Optional[Item]) -> None:
    _update_current_test_var(item, "teardown")
    nextitem = None if item.session.shouldfail else nextitem
    item.session._setupstate.teardown_exact(nextitem)
    _update_current_test_var(item, None)
```

I also added a unittest in `test_runner.py` mimicking the sample code above. I can open a PR with this change, however I'm not sure what to do about these comments:

> This would work and run the teardowns in the context of the test, but is a bit dangerous - doesn't handle the case where plugins reset shouldfail. 

A plugin resetting `shouldfail` feels like even more of an edge-case, not sure if we should be that concerned about it?

> Also, I think there are other cases where we bail early, those would still need pytest_sessionfinish and the problem would still be possible there.

I'm not really following this comment, likely just due to my lack of context about the codebase.


- @bluetech (2024-02-23T13:34:53Z): Reopening since the fix was reverted.

- @bbrown1867 (2024-04-02T14:39:09Z): @bluetech do you think we can "revert the revert" (93cd7ba857471dc9f2322246f37ec5eb10cbc91c) now that we have a fix in `pytest-xdist`? Or will we need to wait for a release of `pytest-xdist`?

- @bluetech (2024-04-06T20:53:14Z): Let's wait for a pytest-xdist release as there is no rush on the pytest side (there's probably some time until we release 8.2).

I think we will do a pytest-xdist release soon (once we tie up so some typing changes there). I will notify you when we can reapply the fix here (unless I forget...).

I do foresee we'll get some complaints from users who will be using new pytest with old pytest-xdist, since we can't use dependency constraints to prevent this scenario, but that's OK.

- @bluetech (2024-04-28T19:33:25Z): > I think we will do a pytest-xdist release soon (once we tie up so some typing changes there). I will notify you when we can reapply the fix here (unless I forget...).

@bbrown1867 We has some issues with the 3.6.0 xdist release which had to be yanked, but I released 3.6.1 now and hopefully it'd be fine. So we can proceed on the pytest side.

- @bbrown1867 (2024-05-01T16:04:57Z): Okay sounds good, I'll open a PR to revert 4cc87ad1f6b3bc694ecdbf5567902aeecb03783d

## Issue #12021: Pytest 8.0.0 `--maxfail` fix caused a regression in pytest-xdist
https://github.com/pytest-dev/pytest/issues/12021
state: closed

See https://github.com/pytest-dev/pytest-xdist/issues/1024. When using `--maxfail` and the max fails is reached in a certain worker, the worker executes session fixture teardown twice. A fix in pytest-xdist is not very simple from what I can tell.
