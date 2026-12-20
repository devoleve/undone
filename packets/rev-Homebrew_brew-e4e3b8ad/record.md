# Record for Homebrew/brew@e8b5eb7e

## Revert commit e4e3b8ad2d8e021f729a2d2299021acce3085c18
https://github.com/Homebrew/brew/commit/e4e3b8ad2d8e021f729a2d2299021acce3085c18

```
Revert "extend/os/mac/keg_relocate: fix relocation of duplicate `RPATH`s"

Upon reflection, I realised that this is probably a bug in `ruby-macho`,
and should be fixed there instead.

Needs https://github.com/Homebrew/ruby-macho/pull/362.

This reverts commit e8b5eb7e42c925b7cc10c78a029b8c70e4d7965b.
```

## Pull request #11405: Revert "extend/os/mac/keg_relocate: fix relocation of duplicate `RPATH`s"
https://github.com/Homebrew/brew/pull/11405

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew typecheck` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

Upon reflection, I realised that this is probably a bug in `ruby-macho`,
and should be fixed there instead.

Needs https://github.com/Homebrew/ruby-macho/pull/362.

This reverts commit e8b5eb7e42c925b7cc10c78a029b8c70e4d7965b.

- @BrewTestBot (2021-05-18T19:04:45Z): <!-- #review-period-begin -->

Review period will end on 2021-05-19 at 19:04:26 UTC.

- @BrewTestBot (2021-05-19T09:06:50Z): <!-- #review-period-end -->

Review period ended.

- @github-actions[bot] (2021-06-10T00:02:52Z): This pull request has been automatically marked as stale because it has not had recent activity. It will be closed if no further activity occurs.

- @carlocab (2022-01-18T05:08:31Z): We need this now that `ruby-macho` has cut a new release.
