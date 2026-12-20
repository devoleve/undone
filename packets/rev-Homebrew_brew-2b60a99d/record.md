# Record for Homebrew/brew@7e6be5eb

## Revert commit 2b60a99d4ac8721d2976db0fa1447f90768ebd07
https://github.com/Homebrew/brew/commit/2b60a99d4ac8721d2976db0fa1447f90768ebd07

```
Revert "shebang: raise error if no rewriting"

This is causing failures when attempting to rewrite shebangs during the
cleanup stage of `brew install`.

See, for example, Homebrew/homebrew-core#94323,
Homebrew/homebrew-core#94321.

This reverts commit 7e6be5eb4474ed9eaa4b8e9a5a45e3340186840c.
```

## Pull request
none linked to the revert commit
