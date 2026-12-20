# Record for clap-rs/clap@98f696c0

## Revert commit 26bbe606d3b74e20f9d1be59c0dfedb37d9995e4
https://github.com/clap-rs/clap/commit/26bbe606d3b74e20f9d1be59c0dfedb37d9995e4

```
Revert "Revert "Revert "docs: Clarify corner caseses with default values"""

This reverts commit 98f696c0a62e487e00070bc35d5a7a384550bb2e.

This was previously missed.  See #3076
```

## Pull request #3078: Misc fixes from clapng fork review
https://github.com/clap-rs/clap/pull/3078

(empty body)

- @pksunkara (2021-12-08T01:04:30Z): > We had only that line in the list. Not sure what it was about though. Do you remember?

I just remembered that we want to make sure none of the examples in clap_derive were lost. I am assuming you will be making other PRs for this?

- @epage (2021-12-08T01:25:04Z): > I just remembered that we want to make sure none of the examples in clap_derive were lost. I am assuming you will be making other PRs for this?

Yes, that ended up being the other PR thats now merged.

- @epage (2021-12-08T01:25:50Z): > What did you think on this? (minimal clippy)

Still thinking on it.  Just getting the rest of this out of the way

- review by @pksunkara [CHANGES_REQUESTED]: > Move debug from check to test

I have just realised that we need not do that because the `debug_assertions` are tested in normal tests anyway.

> https://github.com/epage/clapng/commit/befee6667b585567f66f59e89ea4b782013debff

We had only that line in the list. Not sure what it was about though. Do you remember?

> minimal feature set for clippy

What did you think on this?

## Issue #3076: Require rules ignore a defaulted value
https://github.com/clap-rs/clap/issues/3076
state: closed

### 

- [x] I have searched the [discussions](https://github.com/clap-rs/clap/discussions)
- [x] I have searched the existing issues

### Description

This consolidates:
- https://github.com/clap-rs/clap/issues/2714
- https://github.com/clap-rs/clap/issues/1586
- https://github.com/clap-rs/clap/issues/1906
- https://github.com/clap-rs/clap/issues/2897

An attempt at a fix was reverted in 9753f68a76091bebd7743dc2763bb272cbd4054a.  See also #3020 
