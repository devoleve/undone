# Record for django/django@8d6e1afe

## Revert commit 6d11bb102dd6876a936297c1ee8cddbaca22eee3
https://github.com/django/django/commit/6d11bb102dd6876a936297c1ee8cddbaca22eee3

```
Revert "Fixed #23650 -- Prevented migrate from calling checks 3 times"

This reverts commit 8d6e1afe0be0570253a508f43e2ef89ae640984e.
call_command now always set skip_checks to True (tested in
user_commands).
```

## Pull request
none linked to the revert commit

## Issue #23650
not retrievable: HTTP Error 403: rate limit exceeded
