# Record for django/django@cf63ff21

## Revert commit 3a9325587d6029406462be7b1c7a1cea32d35e0a
https://github.com/django/django/commit/3a9325587d6029406462be7b1c7a1cea32d35e0a

```
Fixed #37506 -- Reverted "Fixed #37411 -- Added compatibility for oracledb 26.0.0+."

This reverts commit cf63ff2186852ee1aac4a802b0ff6a93f6e08891.
It was the wrong layer for the fix, as demonstrated by a bug report
in executemany() and edge cases in bulk_create()/bulk_insert().
```

## Pull request
none linked to the revert commit

## Issue #37411
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #37506
not retrievable: HTTP Error 403: rate limit exceeded
