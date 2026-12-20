# Record for Homebrew/brew@575cb026

## Revert commit a4ebb96fe60205d9181ab9eff1fe2bfad23676ab
https://github.com/Homebrew/brew/commit/a4ebb96fe60205d9181ab9eff1fe2bfad23676ab

```
Remove `MacOS` definition from generic OS

We don't want to define `MacOS` in the generic OS, so let's make sure we
refer to it as `OS::Mac` in the places we need it.

This reverts commit 575cb0263cb1428c63b9428bbd913ffde83bd317.
```

## Pull request
none linked to the revert commit
