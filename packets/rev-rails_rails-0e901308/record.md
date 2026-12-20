# Record for rails/rails@67a4ac6c

## Revert commit 0e9013081e1398f09a3420536317d9c176688709
https://github.com/rails/rails/commit/0e9013081e1398f09a3420536317d9c176688709

```
Revert "Focus editor after calling `fill_in_rich_text_area`"

Closes [rails/rails#46803][].

This reverts commit 67a4ac6c5651a00e613de298631d460116bba38c.

Once the system test helper test suite executes in CI, we can
re-introduce the changes as part of [rails/rails#46807][].

[rails/rails#46803]: https://github.com/rails/rails/issues/46803#issuecomment-1364112967
[rails/rails#46807]: https://github.com/rails/rails/pull/46807
```

## Pull request #46808: Revert "Focus editor after calling `fill_in_rich_text_area`"
https://github.com/rails/rails/pull/46808

### Motivation / Background

Closes [rails/rails#46803][].

### Detail

This reverts commit 67a4ac6c5651a00e613de298631d460116bba38c.

### Additional information

Once the system test helper test suite executes in CI, we can re-introduce the changes as part of [rails/rails#46807][].

[rails/rails#46803]: https://github.com/rails/rails/issues/46803#issuecomment-1364112967
[rails/rails#46807]: https://github.com/rails/rails/pull/46807

### Checklist

Before submitting the PR make sure the following are checked:

* [x] This Pull Request is related to one change. Changes that are unrelated should be opened in separate PRs.
* [x] Commit message has a detailed description of what changed and why. If this PR fixes a related issue include it in the commit message. Ex: `[Fix #issue-number]`
* [x] Tests are added or updated if you fix a bug or add a feature.
* [x] CHANGELOG files are updated for the changed libraries if there is a behavior change or additional feature. Minor bug fixes and documentation changes should not be included.


- @jonathanhefner (2022-12-23T20:16:36Z): Thank you for following up, @seanpdoyle! :arrows_counterclockwise: 

