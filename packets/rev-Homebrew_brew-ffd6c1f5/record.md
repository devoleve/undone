# Record for Homebrew/brew@3d114161

## Revert commit ffd6c1f5c37fb34ecc39bbcb4185a25991aa1abe
https://github.com/Homebrew/brew/commit/ffd6c1f5c37fb34ecc39bbcb4185a25991aa1abe

```
Revert "Enable HOMEBREW_AUTOREMOVE by autoremove_default"

`autoremove` is destructive, and it can be difficult for users to
recover from it occuring when they weren't expecting it.

Fixes #17363
Fixes Homebrew/discussions#5395

This reverts commit 3d114161b3c3f1a95b94e8530f5bc45bb44bbbd9.
This reverts commit efb14a0ec264c4ef408dbbd5330905dd230e979c.
```

## Pull request
none linked to the revert commit

## Issue #17363
not retrievable: HTTP Error 403: rate limit exceeded
