# Record for Homebrew/brew@b4cd90a3

## Revert commit 9302090404877e898ae1c382c42781e918f7d994
https://github.com/Homebrew/brew/commit/9302090404877e898ae1c382c42781e918f7d994

```
Revert "Allow `resource` blocks to include `on_*` blocks or conditionals"

This reverts commit b4cd90a3cc47bc2f94e4449fa99b37445b878a5f.

This should never have been merged, given its extraction into PR 15062
had a reasonably long discussion and was decided against in
https://github.com/Homebrew/homebrew-core/pull/126705#discussion_r1149545828,
but I didn't realise I hadn't backed it out of PR 15060 before it was
approved and I merged it.
```

## Pull request
none linked to the revert commit
