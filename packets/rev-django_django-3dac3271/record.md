# Record for django/django@9cf9c796

## Revert commit 3dac3271d286f2790780e89d31ddbb7197f8defa
https://github.com/django/django/commit/3dac3271d286f2790780e89d31ddbb7197f8defa

```
Reverted "Fixed #28646 -- Prevented duplicate index when unique is set to True on PostgreSQL."

This reverts commit 9cf9c796be8dd53bc3b11355ff39d65c81d7be6d due to a crash on Oracle
as it didn't allow multiple indexes on the same field.
```

## Pull request
none linked to the revert commit

## Issue #28646
not retrievable: HTTP Error 403: rate limit exceeded
