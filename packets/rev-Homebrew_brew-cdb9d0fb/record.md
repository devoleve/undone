# Record for Homebrew/brew@081f6cdc

## Revert commit cdb9d0fbe4e3fcf3009aade0a7debfd3a1dacc39
https://github.com/Homebrew/brew/commit/cdb9d0fbe4e3fcf3009aade0a7debfd3a1dacc39

```
Revert "Merge pull request #7203 from hyuraku/audit_whether_prerelease-or-not"

This reverts commit 081f6cdcd514396b1d396ce7d0eb40291a1a317c, reversing
changes made to 12d3a2a2d269e0a26565eb3e63552803f826f366.

This fails on some formulae with:
Error: Not Found

See:
https://github.com/Homebrew/homebrew-core/pull/52031
```

## Pull request #7205: Revert "Merge pull request #7203
https://github.com/Homebrew/brew/pull/7205

This reverts commit 081f6cdcd514396b1d396ce7d0eb40291a1a317c, reversing
changes made to 12d3a2a2d269e0a26565eb3e63552803f826f366.

This fails on some formulae with:
Error: Not Found

See:
https://github.com/Homebrew/homebrew-core/pull/52031

- [ ] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/master/CONTRIBUTING.md) document?
- [ ] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [ ] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/master/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----


## Issue #7203: audit whether prerelease or not
https://github.com/Homebrew/brew/pull/7203
state: closed

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/master/CONTRIBUTING.md) document?
- [ ] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [ ] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/master/Library/Homebrew/test/PATH_spec.rb).
- [x] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?
-----
Closes https://github.com/Homebrew/brew/issues/7177
Check projects on GitHub whether pre-release or not.

- @MikeMcQuaid (2020-03-22T15:02:21Z): Looks good! Do you have any prereleases you've found that I can use to test this?

- @hyuraku (2020-03-22T15:55:29Z): > Looks good! Do you have any prereleases you've found that I can use to test this?

I audited [sysdig](https://github.com/Homebrew/homebrew-core/blob/master/Formula/sysdig.rb)
The test was successful. I write the result below.

```bash
> brew audit sysdig
sysdig:
  * 0.26.5 is a GitHub prerelease
Error: 1 problem in 1 formula detected
```

- @MikeMcQuaid (2020-03-22T17:28:59Z): Thanks so much again for your contribution! Without people like you submitting PRs we couldn't run this project. You rock, @hyuraku!

- @iMichka (2020-03-22T22:56:31Z): Hi.

I am going to revert this change:
https://github.com/Homebrew/brew/pull/7205

It broke brew audit, for example `brew audit octant --online` fails with `Error: Not Found`.
This probably needs more testing.

- @MikeMcQuaid (2020-03-25T19:16:52Z): @hyuraku Sorry we had to revert! Would you be able to look at addressing the mentioned issue and reopening a PR with fixes? Even if not: let me know, thanks!

- @hyuraku (2020-03-26T01:59:17Z): @MikeMcQuaid 
I would like to submit another PR about the issue whether GitHub prerelease or not.

- @iMichka (2020-03-26T06:41:21Z): Yes, please. Bugs happen, I think if we test it a little bit more before shipping this will be OK.
