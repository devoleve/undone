# Record for tokio-rs/tokio@826fc21a

## Revert commit 5c71268bb88a1125e822f5a0a68ff996f6811736
https://github.com/tokio-rs/tokio/commit/5c71268bb88a1125e822f5a0a68ff996f6811736

```
sync: broadcast, revert "Keep lock until sender notified" (#2348)

This reverts commit 826fc21abfd04779cde92e4cc33de2adb42cf327.

The code was intentional. Holding the lock while notifying is
unnecessary. Also change the code to use `drop` so clippy doesn't
confuse people against their will.
```

## Pull request #2348: Revert "Keep lock until sender notified (#2302)"
https://github.com/tokio-rs/tokio/pull/2348

This reverts commit 826fc21abfd04779cde92e4cc33de2adb42cf327.

The code was intentional. Holding the lock while notifying is
unnecessary. Also change the code to use `drop` so clippy doesn't
confuse people against their will.
