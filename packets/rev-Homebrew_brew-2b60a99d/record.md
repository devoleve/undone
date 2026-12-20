# Record for Homebrew/brew@7e6be5eb

## Revert commit 2b60a99d4ac8721d2976db0fa1447f90768ebd07
https://github.com/Homebrew/brew/commit/2b60a99d4ac8721d2976db0fa1447f90768ebd07

```
Revert "shebang: raise error if no rewriting"

This is causing failures when attempting to rewrite shebangs during the
cleanup stage of `brew install`.

See, for example, Homebrew/homebrew-core#94323,
Homebrew/homebrew-core#94321.

This reverts commit 7e6be5eb4474ed9eaa4b8e9a5a45e3340186840c.
```

## Pull request #12828: Revert "shebang: raise error if no rewriting"
https://github.com/Homebrew/brew/pull/12828

This is causing failures when attempting to rewrite shebangs during the
cleanup stage of `brew install`.

See, for example, Homebrew/homebrew-core#94323,
Homebrew/homebrew-core#94321.

This reverts commit 7e6be5eb4474ed9eaa4b8e9a5a45e3340186840c.


- @BrewTestBot (2022-02-02T12:46:15Z): <!-- #review-period-end -->

Review period skipped due to `critical` label.

- @carlocab (2022-02-02T12:46:43Z): Marking as `do not merge` while testing to verify the source of the problem in Homebrew/homebrew-core#94323.

- @carlocab (2022-02-02T13:07:49Z): Yea, the `install` error is coming from `rewrite_shebang`:

https://github.com/Homebrew/homebrew-core/runs/5036636311?check_suite_focus=true#step:7:16325

@branchvincent we probably want to be able to allow `rewrite_shebang` to error out; especially when called from inside `brew` rather than in a formula.

- @carlocab (2022-02-02T13:15:42Z): ```
GitHub API Error: You have exceeded a secondary rate limit. Please wait a few minutes before you try again.
```
Thanks, GitHub

- @branchv (2022-02-02T13:53:58Z): thanks @carlocab for beating me to the revert, I'll rework this to be less invasive. sorry for causing trouble!

- review by @MikeMcQuaid [APPROVED]: Happy to merge when you're happy with it.
