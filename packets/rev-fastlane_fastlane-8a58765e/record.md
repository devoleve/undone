# Record for fastlane/fastlane@6b6b98e7

## Revert commit 8a58765ef2d051c3f60616c5e9e7b9eecb061af6
https://github.com/fastlane/fastlane/commit/8a58765ef2d051c3f60616c5e9e7b9eecb061af6

```
[ci] add GitHub Action workflow to label PRs based on tools they touch (#21751)

* Add GHA workflow to label PRs based on tools they touch.

* Add rule to also add CI label when appropriate.

* Make changes to test if GHA adds correct labels.

* Update syntax.

* Update again to latest syntax in v5.

* Fix indentation for yaml file.

* Add more events so the PR's labels are kept up-to-date.

* Fix glob pattern.

* Revert "Make changes to test if GHA adds correct labels."

This reverts commit 6b6b98e72deca7b70ce6f23b3f4feb75badb9b6a.

* Set `sync-labels` to `true` so it removes labels too when needed.

* Prevent from removing labels.

* Fix syntax.

* Add 3 more labels to the auto labeler.

* Add appveyor.yml.

Co-authored-by: Jerome Lacoste <jerome.lacoste@gmail.com>

* Replace `pull_request` with `pull_request_target` as planned.

---------

Co-authored-by: Jerome Lacoste <jerome.lacoste@gmail.com>
```

## Pull request #21751: [ci] add GitHub Action workflow to label PRs based on tools they touch
https://github.com/fastlane/fastlane/pull/21751

### Checklist

- [x] I've run `bundle exec rspec` from the root directory to see all new and existing tests pass
- [x] I've followed the _fastlane_ code style and run `bundle exec rubocop -a` to ensure the code style is valid
- [x] I see several green `ci/circleci` builds in the "All checks have passed" section of my PR ([connect CircleCI to GitHub](https://support.circleci.com/hc/en-us/articles/360008097173-Why-aren-t-pull-requests-triggering-jobs-on-my-organization-) if not)
- [x] I've updated the documentation if necessary.
- [x] I've added or updated relevant unit tests.

### Motivation and Context

We keep adding these labels manually, but only when a core contributor opens/reviews a PR. A handy tool that does this automatically for us, even before we review the PR, would be helpful!

### Description

This workflow will automatically label PRs with e.g. `tool: fastlane_core`, `type: ci`, `tool: deliver`, etc. based on the directories that are being modified in the PR.

I'm wondering if I forgot any obvious rule we should be adding? What are other files associated to the `type: ci` label? Are there other labels we could automate based on file patterns?

> [!IMPORTANT]
> This automation will only kick in when PRs are open/reopened or a new commit is pushed to it. In other words, it won't update existing open PRs. We'd need to do this in a one-off basis somehow. I intend to rebase all open PRs so that should help adding labels to all PRs that don't have merge conflicts currently, otherwise, we could merge a GHA workflow that will be trigger on cron job and then remove it once it's run once. Lmk your thoughts on this 😇 

### Testing Steps

Check if it adds and removes the labels as promised, in this PR. Then, switch `pull_request` trigger to `pull_request_target`, so it works with forked PRs. Read this (https://github.com/actions/labeler#notes-regarding-pull_request_target-event) to understand why this switching is needed to test.

#### Screenshots of tests observed in this PR:

Labels successfully added by the bot once everything was configured correctly:

<img width="910" alt="image" src="https://github.com/fastlane/fastlane/assets/8419048/e4d896ab-94dd-428d-9845-7d5580020e8b">
<img width="333" alt="image" src="https://github.com/fastlane/fastlane/assets/8419048/73263276-4996-41e3-ba91-a019a40d7098">

Labels successfully removed when the code changed in those directories was removed:

<img width="810" alt="image" src="https://github.com/fastlane/fastlane/assets/8419048/98a254b2-ed8f-41bb-90db-2b7bf0e17081">

Not sure if we should allow the bot to remove labels, see this comment of mine: https://github.com/fastlane/fastlane/pull/21751#discussion_r1435292843


