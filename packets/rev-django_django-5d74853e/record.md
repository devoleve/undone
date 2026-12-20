# Record for django/django@aae5a96d

## Revert commit 5d74853e156105ea02a41f4731346dbe272c2412
https://github.com/django/django/commit/5d74853e156105ea02a41f4731346dbe272c2412

```
Revert "Ensure that passwords are never long enough for a DoS."

This reverts commit aae5a96d5754ad34e48b7f673ef2411a3bbc1015.

This fix is no longer necessary, our pbkdf2 (see next commit) implementation
no longer rehashes the password every iteration.
```

## Pull request
none linked to the revert commit
