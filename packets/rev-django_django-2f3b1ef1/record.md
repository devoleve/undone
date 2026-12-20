# Record for django/django@8afdd2bd

## Revert commit 2f3b1ef1235c500019a1dc6de44cc15b1389fd53
https://github.com/django/django/commit/2f3b1ef1235c500019a1dc6de44cc15b1389fd53

```
Reverted "Fixed #37536, Refs #36593 -- Skipped deferred foreign keys in automatic admin changelist joins."

This reverts commit 8afdd2bda1063a737bca7e3ecfa41bbbaf03c161.

In the reported case, the defer() was ignored anyway on Django 6.0. It's better
to surface this user error rather than silently introduce N+1 problems.
```

## Pull request
none linked to the revert commit

## Issue #36593
not retrievable: HTTP Error 403: rate limit exceeded

## Issue #37536
not retrievable: HTTP Error 403: rate limit exceeded
