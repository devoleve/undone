# Record for pytest-dev/pytest@8a1633c3

## Revert commit 1eb2b45db578306a201cf1c51f6fca2b7e407a70
https://github.com/pytest-dev/pytest/commit/1eb2b45db578306a201cf1c51f6fca2b7e407a70

```
Revert "tmpdir: clean up indirection via config for factories (#6767)"

This reverts commit 8a1633c3b4a75caff946c1fb5fefaa73f61e5556.

+ add changelog
```

## Pull request #6992: Revert "tmpdir: clean up indirection via config for factories"
https://github.com/pytest-dev/pytest/pull/6992

Reverts pytest-dev/pytest#6767

closes #6987
closes pytest-dev/pytest-xdist#510

unfortunately the cleanup also removes the structural escape hatch `pytest-xdist` uses to ensure correct `tmpdir` setup

until that can be fixed, we have to return to the old way

- @blueyed (2020-03-31T07:56:53Z): Cannot xdist create it itself in its pytest_configure?

- @RonnyPfannschmidt (2020-03-31T08:13:37Z): right now its broken and we dont have a fix in place - there was ample time for this to happen, it didn't, this is simply to return to a working state right now

- review by @blueyed [COMMENTED]: I think it should be fixed in pytest-xdist: https://github.com/pytest-dev/pytest-xdist/pull/517

- review by @nicoddemus [APPROVED]: Changelog perhaps?
