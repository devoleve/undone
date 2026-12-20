# Record for django/django@64041f0e

## Revert commit 92c49d6f01700961698eb3d79fd393d673cee219
https://github.com/django/django/commit/92c49d6f01700961698eb3d79fd393d673cee219

```
Revert "Fixed #20462 - Fixed sqlite regex lookups for null values and non-string fields."

This reverts commit 64041f0e6e7a773574d7cde978d16305200004ea.

lookup.tests.LookupTests.test_regex_non_string fails under Postgres.
We should also try to rewrite the test using an existing model.
```

## Pull request
none linked to the revert commit

## Issue #20462
not retrievable: HTTP Error 403: rate limit exceeded
