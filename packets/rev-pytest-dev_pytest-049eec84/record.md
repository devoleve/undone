# Record for pytest-dev/pytest@e9385802

## Revert commit 049eec8474d3238b056a42fa07558c4293a97f05
https://github.com/pytest-dev/pytest/commit/049eec8474d3238b056a42fa07558c4293a97f05

```
Revert iter raises checks

This reverts commit e938580257e8120dabbea789d5b7a3dd3354d0a3.

Revert "improve error msg and test"

This reverts commit c0cf822ca1d5d6ac74f46ddccbe377c254c6084a.

Revert "error msg"

This reverts commit ec1053cc162250e42ae220ebe91c3bf00b22b084.

Revert "changelog"

This reverts commit d2dc8a70b593b61a013ae3eba99bb3f10e82eb65.

Revert "simplify code / take out user-gen typeerror case"

This reverts commit b9cb87d862bb3f841d67723ac5717ce90b219dc2.
```

## Pull request #11308: Improve reporting from __iter__ exceptions
https://github.com/pytest-dev/pytest/pull/11308

Fixes #7966

Previously, the assertion rewrite mechanism would fail to capture raised errors within ``__iter__`` and suggest the error is within ``__repr__``, which this new reporting now fixes.

<!--
Thanks for submitting a PR, your contribution is really appreciated!

Here is a quick checklist that should be present in PRs.

- [ ] Include documentation when adding new features.
- [X] Include new tests or update existing tests when applicable.
- [X] Allow maintainers to push and squash when merging my commits. Please uncheck this if you prefer to squash the commits yourself.

If this change fixes an issue, please:

- [ ] Add text like ``closes #XYZW`` to the PR description and/or commits (where ``XYZW`` is the issue number). See the [github docs](https://help.github.com/en/github/managing-your-work-on-github/linking-a-pull-request-to-an-issue#linking-a-pull-request-to-an-issue-using-a-keyword) for more information.

Unless your change is trivial or a small documentation fix (e.g., a typo or reword of a small section) please:

- [ ] Create a new changelog file in the `changelog` folder, with a name like `<ISSUE NUMBER>.<TYPE>.rst`. See [changelog/README.rst](https://github.com/pytest-dev/pytest/blob/main/changelog/README.rst) for details.

  Write sentences in the **past or present tense**, examples:

  * *Improved verbose diff output with sequences.*
  * *Terminal summary statistics now use multiple colors.*

  Also make sure to end the sentence with a `.`.

- [ ] Add yourself to `AUTHORS` in alphabetical order.
-->


- @Zac-HD (2023-08-21T23:28:03Z): Thanks Reagan!
