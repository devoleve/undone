# Record for Homebrew/brew@6106bfc4

## Revert commit de6fe2edc1d0bc8facfd932abe5fa4018f197a40
https://github.com/Homebrew/brew/commit/de6fe2edc1d0bc8facfd932abe5fa4018f197a40

```
Revert "Enable patchelf.rb for HOMEBREW_DEVELOPERs."

This reverts commit 6106bfc4976dff2b03cf3fadbbf92dd1fd9e0f09.

Fix the error:
brew install patchelf
==> Pouring patchelf-0.10.x86_64_linux.bottle.1.tar.gz
Error: cannot load such file -- patchelf
```

## Pull request #7796: Revert "Enable patchelf.rb for HOMEBREW_DEVELOPERs."
https://github.com/Homebrew/brew/pull/7796

This reverts commit 6106bfc4976dff2b03cf3fadbbf92dd1fd9e0f09.

Fix the error:
```console
$ brew install patchelf
==> Pouring patchelf-0.10.x86_64_linux.bottle.1.tar.gz
Error: cannot load such file -- patchelf
```

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/master/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/master/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

- @sjackman (2020-06-22T21:26:20Z): cc @rmNULL

- @rmNULL (2020-06-22T21:57:25Z): @sjackman  sorry about that, i'll have another look.

