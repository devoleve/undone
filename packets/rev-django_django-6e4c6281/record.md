# Record for django/django@550cb3a3

## Revert commit 6e4c6281dbb7ee12bcdc22620894edb4e9cf623f
https://github.com/django/django/commit/6e4c6281dbb7ee12bcdc22620894edb4e9cf623f

```
Reverted "Fixed #27818 -- Replaced try/except/pass with contextlib.suppress()."

This reverts commit 550cb3a365dee4edfdd1563224d5304de2a57fda
because try/except performs better.
```

## Pull request
none linked to the revert commit

## Issue #27818
not retrievable: HTTP Error 403: rate limit exceeded
