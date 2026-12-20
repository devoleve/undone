# Record for django/django@18711820

## Revert commit d569c1dcfeb26ca9ee391e5dfeadedf2b5ed4253
https://github.com/django/django/commit/d569c1dcfeb26ca9ee391e5dfeadedf2b5ed4253

```
Fixed #34639 -- Reverted "Fixed #32682 -- Made admin changelist use Exists() instead of distinct() for preventing duplicates."

This reverts commit 187118203197801c6cb72dc8b06b714b23b6dd3d which
moved to using Exists() instead due to an overly strict
distinct().delete() check added in #32433.
```

## Pull request
none linked to the revert commit

## Issue #32433
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #32682
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #34639
not retrievable: HTTP Error 403: rate limit exceeded
