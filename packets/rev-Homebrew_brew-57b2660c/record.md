# Record for Homebrew/brew@d55bdd3d

## Revert commit 57b2660cae8cf43efd2b88d84a7174706328c001
https://github.com/Homebrew/brew/commit/57b2660cae8cf43efd2b88d84a7174706328c001

```
Revert "Merge pull request #10864 from reitermarkus/command-timeout"

This reverts commit d55bdd3ddbe7ff2b1f106a41bd994dc117ca5142, reversing
changes made to 3c3bf1c74d1d7ef1d2c792719574623b6c3c4d25.
```

## Pull request #10922: Revert allowing timeouts for commands and downloads
https://github.com/Homebrew/brew/pull/10922

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew typecheck` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

Reverts #10864 and #10898

Fixes #10913 (for real this time, I hope)

This PR reverts the PRs adding timeouts. The changes broke custom download strategies. As mentioned in #10919, alternative ways of adding timeouts can (should) be explored.

- @request-info[bot] (2021-03-24T05:26:42Z): Please provide a better issue/pull request title and/or description!


- @BrewTestBot (2021-03-24T05:26:51Z): <!-- #review-period-end -->

Review period skipped due to `critical` label.

## Issue #10864: Allow specifying timeouts for commands and downloads.
https://github.com/Homebrew/brew/pull/10864
state: closed

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [ ] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [x] Have you successfully run `brew style` with your changes locally?
- [x] Have you successfully run `brew typecheck` with your changes locally?
- [x] Have you successfully run `brew tests` with your changes locally?

---

Needed for https://github.com/Homebrew/brew/pulls.

- @BrewTestBot (2021-03-16T17:16:10Z): <!-- #review-period-begin -->

Review period will end on 2021-03-17 at 17:15:45 UTC.

- @BrewTestBot (2021-03-17T18:07:28Z): <!-- #review-period-end -->

Review period ended.

- @MikeMcQuaid (2021-03-18T13:15:45Z): Thanks @reitermarkus!
