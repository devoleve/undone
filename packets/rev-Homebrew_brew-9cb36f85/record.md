# Record for Homebrew/brew@f383ae25

## Revert commit 9cb36f8569bc1b6926be91eaaec1bbc2914e1170
https://github.com/Homebrew/brew/commit/9cb36f8569bc1b6926be91eaaec1bbc2914e1170

```
Revert "Link versioned keg-only formulae by default"

This reverts commit f383ae2516b350926c0083f47a54a7a662c1aefc
due to regressions in linking non-keg-only dependencies of
installed formulae.
```

## Pull request #21682: Revert "Link versioned keg-only formulae by default"
https://github.com/Homebrew/brew/pull/21682

This reverts commit f383ae2516b350926c0083f47a54a7a662c1aefc due to regressions in linking non-keg-only dependencies of installed formulae. See discussion in https://github.com/Homebrew/brew/pull/21676#issuecomment-4014481008 and example failure in https://github.com/Homebrew/homebrew-core/pull/271015.

- [X] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [X] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [X] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew lgtm` (style, typechecking and tests) with your changes locally?

-----

- [ ] AI was used to generate or assist with generating this PR. *Please specify below how you used AI to help you, and what steps you have taken to manually verify the changes*.

-----



- @MikeMcQuaid (2026-03-07T07:58:28Z): @scpeters @carlocab @cho-m Thanks for quick work reverting this. Another go in #21684

- @scpeters (2026-03-08T22:08:43Z): thanks!
