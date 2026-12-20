# Record for clap-rs/clap@50f4018d

## Revert commit 002d4421e57b35b9284fa32382d0d6a0f458e179
https://github.com/clap-rs/clap/commit/002d4421e57b35b9284fa32382d0d6a0f458e179

```
Revert "fix(parser): Don't treat missing values as missing args"

This reverts commit 50f4018dcfb1f33cb092780e27f14bfed5b0ed2c.

This broke compatibility with the derive when dealing with
`Option<Option<T>>` and related cases.
```

## Pull request #3783: refactor(derive): Prepare for action support
https://github.com/clap-rs/clap/pull/3783

A lot of misc steps towards actions
