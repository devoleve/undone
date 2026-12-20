# Record for fastlane/fastlane@066fb0bd

## Revert commit ac889875e86955611ca7156719c3544175cbc171
https://github.com/fastlane/fastlane/commit/ac889875e86955611ca7156719c3544175cbc171

```
[fastlane_core] symbolize keys in options of type Hash (#19424)

* Symbolize keys in options of type Hash

When Hash options are provided via environment, they are parsed as
JSON and auto-converted to a hash. However, Ruby treats string and
symbol keys differently, and fastlane actions normally expect keys
as symbols.

* Revert "Symbolize keys in options of type Hash"

This reverts commit 066fb0bda92365f1eea47e4583e0c75efc231b68.

* Symbolize keys in app_store_connect_api_key

Parse JSON properly when fetched from environment variable.

* Added tests

Co-authored-by: Josh Holtz <me@joshholtz.com>
```

## Pull request #19424: [fastlane_core] symbolize keys in options of type Hash
https://github.com/fastlane/fastlane/pull/19424

<!-- Thanks for contributing to _fastlane_! Before you submit your pull request, please make sure to check the following boxes by putting an x in the [ ] (don't: [x ], [ x], do: [x]) -->

### Checklist
- [x] I've run `bundle exec rspec` from the root directory to see all new and existing tests pass
- [x] I've followed the _fastlane_ code style and run `bundle exec rubocop -a` to ensure the code style is valid
- [x] I've read the [Contribution Guidelines](https://github.com/fastlane/fastlane/blob/master/CONTRIBUTING.md)
- [x] I've updated the documentation if necessary.

### Motivation and Context
<!-- Why is this change required? What problem does it solve? -->
<!-- If it fixes an open issue, please link to the issue following this format:
Resolves #999999
-->
When Hash options are provided via environment, they are parsed as JSON and auto-converted to a hash. However, Ruby treats string and symbol keys differently, and fastlane actions normally expect keys as symbols.

### Description
<!-- Describe your changes in detail. -->
<!-- Please describe in detail how you tested your changes. -->
Converts keys to symbols when parsing an option from a JSON string in the environment.

### Testing Steps
<!-- Optional: steps, commands, or code used to test your changes. -->
<!-- Providing these will reduce the time needed for testing and review by the fastlane team. -->
The `APP_STORE_CONNECT_API_KEY` environment variable is a common example exposing the issue. Any key inside the JSON would be parsed as nil, because accessing e.g. `"key_id"` (parsed) is different than `:key_id` (expected).

- @keeshux (2021-10-11T18:23:07Z): > I like this theory! But it looks like this breaks some existing tests 😔 I think the correct solution for the issue here might be to fix the string/symbol lookup in the App Store Connect API Key area if that is where its happening 🤷‍♂️ Thoughts?!

Yeah! I saw that l10n tests failed in CI, probably for the opposite reason. In fact such a change might have subtle and undesired consequences.

Therefore, I reverted the global change and restricted the fix to the `app_store_connect_api_key` action, which is where the bug is most apparent to my experience.

- @google-cla[bot] (2021-10-13T22:02:28Z): All (the pull request submitter and all commit authors) CLAs are signed, **but** one or more commits were authored or co-authored by someone other than the pull request submitter.

We need to confirm that all authors are ok with their commits being contributed to this project.  Please have them confirm that by leaving a comment that contains only `@googlebot I consent.` in this pull request.

*Note to project maintainer:* There may be cases where the author cannot leave a comment, or the comment is not properly detected as consent.  In those cases, you can manually confirm consent of the commit author(s), and set the `cla` label to `yes` (if enabled on your project).

ℹ️ **Googlers: [Go here](https://goto.google.com/prinfo/https%3A%2F%2Fgithub.com%2Ffastlane%2Ffastlane%2Fpull%2F19424) for more info**.

<!-- need_author_consent -->

- @joshdholtz (2021-10-13T22:02:33Z): @googlebot I consent.

- @keeshux (2021-10-13T22:04:55Z): @googlebot I consent.

- review by @joshdholtz [CHANGES_REQUESTED]: I like this theory! But it looks like this breaks some existing tests 😔 I think the correct solution for the issue here might be to fix the string/symbol lookup in the App Store Connect API Key area if that is where its happening 🤷‍♂️  Thoughts?!

- review by @joshdholtz [APPROVED]: This is great! Thank you so much for fixing this 🥰 

- review by @fastlane-bot [COMMENTED]: Congratulations! :tada: This was released as part of [_fastlane_ 2.196.0](https://github.com/fastlane/fastlane/releases/tag/2.196.0) :rocket:
