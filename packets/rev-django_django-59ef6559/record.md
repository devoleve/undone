# Record for django/django@312fc1af

## Revert commit 59ef6559a31c175c1f52668ef0ffe9b8d87aa5a5
https://github.com/django/django/commit/59ef6559a31c175c1f52668ef0ffe9b8d87aa5a5

```
Reverted #25961 -- Removed handling of thread-non-safe GEOS functions.

This reverts commit 312fc1af7b8a028611b45ee272652d59ea7bd85a as it seems
to cause segmentation faults as described in the ticket.
```

## Pull request
none linked to the revert commit

## Issue #25961
not retrievable: HTTP Error 403: rate limit exceeded
