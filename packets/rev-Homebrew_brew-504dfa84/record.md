# Record for Homebrew/brew@fc7462ac

## Revert commit 504dfa84944500c807d0e7e3774dc75f7bb91e4f
https://github.com/Homebrew/brew/commit/504dfa84944500c807d0e7e3774dc75f7bb91e4f

```
Revert "remove on_os from formula"

This is causing `post_install` failures. Spotted in
Homebrew/homebrew-core#91763.

This reverts commit fc7462acd5ffb7cc393d2b56b989e96112ade896.
```

## Pull request #12615: Revert "remove on_os from formula"
https://github.com/Homebrew/brew/pull/12615

This is causing `post_install` failures. Spotted in
Homebrew/homebrew-core#91763.

This reverts commit fc7462acd5ffb7cc393d2b56b989e96112ade896.

- @BrewTestBot (2021-12-21T12:45:46Z): <!-- #review-period-end -->

Review period skipped due to `critical` label.

- @MikeMcQuaid (2021-12-22T13:46:55Z): Thanks @carlocab!
