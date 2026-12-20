# Record for clap-rs/clap@7dcdfc8b

## Revert commit 928ded9d42f80089a7cfff8b7afb7ac6e6c60e1a
https://github.com/clap-rs/clap/commit/928ded9d42f80089a7cfff8b7afb7ac6e6c60e1a

```
Revert "Remove `#[macro_use]` from src"

This reverts commit 7dcdfc8b231b41a46d4d7ab7ec2664d32804b4a3.

That commit caused doc tests to break, as well as issues with importing
macros in other modules. Note that the yaml example in `src/lib.rs` at
line 184 is broken and should probably be fixed.
```

## Pull request #1628: Macro use removal
https://github.com/clap-rs/clap/pull/1628

[As of Rust 2018][macro changes], there is no need to call `#[macro_use] extern crate foo` to import the macros from crate `foo`.

This pull request removes mentions of `#[macro_use]` from documentation examples, tests, and benchmarks, in favor of importing the macros directly.

The PR cuts down the number of instances of `#[macro_use]` from 39 down to one, required for importing in-crate macros.

[macro changes]: https://doc.rust-lang.org/nightly/edition-guide/rust-2018/macros/macro-changes.html#macro_rules-style-macros

- @igneousflock (2020-01-09T15:56:18Z): Whoops, I only built locally on linux. I'll fix windows this afternoon.

- @pksunkara (2020-02-02T06:50:19Z): bors r+

- @pksunkara (2020-02-02T06:57:42Z): Linting is failing. Please run `cargo fmt` on the files you are changing.

- @bors[bot] (2020-02-02T06:58:09Z): # Build failed
  * [continuous-integration/appveyor/branch](https://ci.appveyor.com/project/kbknapp/clap/builds/30514292)

- @pksunkara (2020-02-02T09:43:42Z): bors r-

- @igneousflock (2020-02-03T16:57:12Z): I see the bors build failed but I get 'permission denied' when I try to view the details.

I presume the fmt regression is from the 1.41 rustfmt updates? In that case, should I just rebase onto master?

- @pksunkara (2020-02-03T16:59:51Z): Yes, Please rebase onto master.

- @pksunkara (2020-02-03T18:41:21Z): bors r+

- @bors[bot] (2020-02-03T19:02:16Z): # Build succeeded
  * clap-rs.clap
  * [continuous-integration/travis-ci/push](https://travis-ci.org/clap-rs/clap/builds/645597805?utm_source=github_status&utm_medium=notification)
