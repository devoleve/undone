# Record for Homebrew/brew@9fb18761

## Revert commit 6d5f6ce96cdaeb82aa9ddb0584c6fc0efaf1c8c2
https://github.com/Homebrew/brew/commit/6d5f6ce96cdaeb82aa9ddb0584c6fc0efaf1c8c2

```
Revert "pull: use `homebrew` remote if HOMEBREW_FORCE_HOMEBREW_ON_LINUX"

- This reverts commit 9fb1876101a1abac8e3bfcc9f4f6fadbf0921c7c and commit
f8863c8a3bbef32dc65c9b95a57b54d7fc26c27e.
- The `JENKINS_HOME` envvar appears to be unset on the Linux Jenkins
master that holds the BinTray credentials.
- It's bed time, we're too tired to be fixing forward!
```

## Pull request
none linked to the revert commit
