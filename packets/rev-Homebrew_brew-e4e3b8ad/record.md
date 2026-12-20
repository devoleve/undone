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

## Pull request
none linked to the revert commit
