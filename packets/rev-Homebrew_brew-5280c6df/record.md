# Record for Homebrew/brew@10bdd6ba

## Revert commit 5280c6df5c0cc7a29daf357041253cf9a1485a14
https://github.com/Homebrew/brew/commit/5280c6df5c0cc7a29daf357041253cf9a1485a14

```
Revert "Restore `base64` gem"

- This reverts commit 10bdd6ba4568015cfe8e7beafb64c012f63e829f.
- All formulae that needed `base64` now use native
  `String#unpack1`/`Array#pack` after Homebrew/homebrew-core#296594
  so the vendored gem is no longer needed.
- Bump `VENDOR_VERSION` as the vendored gem set changed again.
```

## Pull request
none linked to the revert commit
