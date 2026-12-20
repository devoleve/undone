# Record for Homebrew/brew@68dbf122

## Revert commit 0d40f48e8d9c989695de7a94a8adaee3ad0150b3
https://github.com/Homebrew/brew/commit/0d40f48e8d9c989695de7a94a8adaee3ad0150b3

```
Reapply "Make some of the `bundle` commands Sorbet `typed: true`"

- This reverts commit 68dbf12220f9a52ddf5ca5eb3aa1b356aa42da3a that was
  a revert of commit 68596ec720a50f44ae9c30c5806aa7f2d4bcc96f because I
  put the RBI file in the wrong place and Tapioca got rid of it, causing
  this week's release to be blocked.
```

## Pull request #20182: Reapply "Make some of the `bundle` commands Sorbet `typed: true`"
https://github.com/Homebrew/brew/pull/20182

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [x] Have you successfully run `brew typecheck` with your changes locally?
  - And `brew typecheck --update` this time to make sure Tapioca doesn't mess with the RBI file!
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

- This reverts commit 68dbf12220f9a52ddf5ca5eb3aa1b356aa42da3a that was a revert of commit 68596ec720a50f44ae9c30c5806aa7f2d4bcc96f because I put the RBI file in the wrong place and Tapioca got rid of it, causing this week's release to be blocked.


- review by @MikeMcQuaid [APPROVED]: Let's try it!

- review by @Bo98 [APPROVED]: Thanks!
