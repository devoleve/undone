# Record for cli/cli@57fbe4f3

## Revert commit 2cefb9fa591893cd677a88ef81186329c21272f2
https://github.com/cli/cli/commit/2cefb9fa591893cd677a88ef81186329c21272f2

```
Fix pr create regression (#6472)

* Revert "Refactor to use new git client (#6447)"

This reverts commit 57fbe4f317ca7d0849eeeedb16c1abc21a81913b.

* Fix pr create regression
```

## Pull request #6472: Fix pr create regression
https://github.com/cli/cli/pull/6472

This PR fixes a regression in PR create command. I want to get this deployed in a patch release so I reverted the most recent commit on trunk that I do not also want in the patch release. The first commit of the PR is the revert and the second commit is the actual bug fix.

Fixes https://github.com/cli/cli/issues/6467

- review by @nicholaschoi168 [COMMENTED]: 👍

- review by @nicholaschoi168 [COMMENTED]: 👍
