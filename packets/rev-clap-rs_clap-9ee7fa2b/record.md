# Record for clap-rs/clap@9031deb8

## Revert commit 9ee7fa2b017e923952301e71c3a4183afa3e8d4f
https://github.com/clap-rs/clap/commit/9ee7fa2b017e923952301e71c3a4183afa3e8d4f

```
feat(yaml): Implement help_heading support

Now that `help_heading`'s API is loosened with an `Into<Option>`, we can
more easily allow the existing yaml functionality to work.  This still
misses the ability to set the help heading to nothing.

This reverts commit 9031deb806c2f6b708ba6d786ab2cac79fc18da8.
```

## Pull request #2872: Iterate on help_heading to prepare for derive support
https://github.com/clap-rs/clap/pull/2872

This a collection of small tweaks to the builder API to help with #2785 and #2803.  Details are in the individual commits.

YAML support was removed and re-added to keep things building / testable through the changes and came back as a somewhat more complete feature, support for `Arg::help_heading`!  Its still missing overriding `App:help_heading` to go into a default group.

- @bors[bot] (2021-10-14T21:42:33Z): Build succeeded:
  * [CI](https://github.com/clap-rs/clap/runs/3900015207)

- review by @pksunkara [APPROVED]: bors r+
