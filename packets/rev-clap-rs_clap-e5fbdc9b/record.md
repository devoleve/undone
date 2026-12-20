# Record for clap-rs/clap@333b9934

## Revert commit e5fbdc9b95a8b47d96d6b749df8b662624d6f13d
https://github.com/clap-rs/clap/commit/e5fbdc9b95a8b47d96d6b749df8b662624d6f13d

```
Revert "Remove {n} support"

This reverts commit 333b993481396d84197bd6e5b54c526a3b04e6a1.

PR #1810's motivation was effectively "this is redundant with `\n`".
That is a fine motivation.  Unfortunately, we don't have a way to force
a hard break in `clap_derive`.  #2389 should help with this eventually
but we shouldn't hold up 3.0 to get that ready.  So in the mean time, we
are restoring `{n}`.

We have #3230 for tracking the re-removal of it.
```

## Pull request #3231: Revert "Remove {n} support"
https://github.com/clap-rs/clap/pull/3231

This reverts commit 333b993481396d84197bd6e5b54c526a3b04e6a1.

PR #1810's motivation was effectively "this is redundant with `\n`".
That is a fine motivation.  Unfortunately, we don't have a way to force
a hard break in `clap_derive`.  #2389 should help with this eventually
but we shouldn't hold up 3.0 to get that ready.  So in the mean time, we
are restoring `{n}`.

We have #3230 for tracking the re-removal of it.

## Issue #1810: Remove {n} support
https://github.com/clap-rs/clap/pull/1810
state: closed

<!--
If your PR closes some issues, please write `Closes #XXXX`
where `XXXX` is the number of the issue you want to fix.
Each issue goes on it's own line.
-->


- @bors[bot] (2020-04-12T03:27:41Z): # Build succeeded
  * [clap-rs.clap](https://github.com/clap-rs/clap/runs/580045795)
  * [Release Profile Tests](https://github.com/clap-rs/clap/runs/580045566)
  * [continuous-integration/travis-ci/push](https://travis-ci.org/github/clap-rs/clap/builds/673959043?utm_source=github_status&utm_medium=notification)

- @epage (2021-12-20T14:40:02Z): @pksunkara what was the motivation for this change?  Solving a similar problem came up in #3198 and wanting to learn from the past on this.

- @pksunkara (2021-12-20T15:17:30Z): It was deprecated in v2.11 and was planned to be removed in v3. `\n` is the replacement which make sense for a string.

https://github.com/clap-rs/clap/commit/c5a2b352ca600f5b802290ad945731066cd53611

## Issue #2389: Clap derive should parse markdown doc comment into normal text
https://github.com/clap-rs/clap/issues/2389
state: closed

Maintainer's notes:
- Workaround: `verbatim_doc_comment` attribute
- `unstable-markdown` feature is being tracked in #5900

---
### Please complete the following tasks

- [X] I have searched the [discussions](https://github.com/clap-rs/clap/discussions)
- [X] I have searched the existing issues

### Rust Version

rustc 1.48.0 (7eac88abb 2020-11-16)

### Clap Version

3.0.0-beta.2

### Minimal reproducible code

```rust
use clap::Clap;

#[derive(Clap, Debug)]
#[clap(name = "xh")]
struct Cli {
    /// Optional key-value pairs to be included in the request.
    ///
    /// - key:=value to add a complex JSON value (e.g. `numbers:=[1,2,3]`)
    /// - key@filename to upload a file from filename (with --form)
    /// - header:value to add a header
    /// - header: to unset a header
    /// - header; to add a header with an empty value
    ///
    /// A backslash can be used to escape special characters (e.g. weird\:key=value).
    #[clap(value_name = "REQUEST_ITEM")]
    raw_rest_args: Vec<String>
}

fn main() {
      let _ = Cli::parse();
}
```


### Steps to reproduce the bug with the above code
```
cargo run -- --help
```

### Actual Behaviour
```
ARGS:
    <REQUEST_ITEM>...
            Optional key-value pairs to be included in the request.

            * key==value to add a parameter to the URL \n * key=value to add a JSON field (--json)
            or form field (--form) * key:=value to add a complex JSON value (e.g.
            `numbers:=[1,2,3]`) * key@filename to upload a file from filename (with --form) *
            header:value to add a header * header: to unset a header * header; to add a header with
            an empty value

            A backslash can be used to escape special characters (e.g. weird\:key=value).
```
### Expected Behaviour
```
ARGS:
    <REQUEST_ITEM>...
            Optional key-value pairs to be included in the request.

            * key==value to add a parameter to the URL
            * key=value to add a JSON field (--json) or form field (--form)
            * key:=value to add a complex JSON value (e.g. `numbers:=[1,2,3]`)
            * key@filename to upload a file from filename (with --form)
            * header:value to add a header
            * header: to unset a header
            * header; to add a header with an empty value

            A backslash can be used to escape special characters (e.g. weird\:key=value).
```
### Additional Context

In StructOpt, it possible to use the `long_help` attribute to preserve newlines but ~~I couldn't find something similar in clap-derive~~.

Just found that it is called `long_about` in clap-derive.

### Debug Output

Will add if requested

- @pksunkara (2021-04-06T08:49:02Z): There is quite a bit of discussion in #2401 

- @epage (2021-12-13T16:33:18Z): One of the challenges with this is we'd basically need to pull in pulldown-cmark which is quite a large dependency.  This would need to be put behind a feature flag.

- @ducaale (2021-12-13T16:53:44Z): My main goal was to preserve newlines in the doc comment and that should be achievable with the `verbatim_doc_comment` attribute.

#### Example

```rust
// clap = { version = "3.0.0-rc.4", features = ["derive"] }

use clap::Parser;

#[derive(Parser, Debug)]
#[clap(name = "xh")]
struct Cli {
    /// Optional key-value pairs to be included in the request.
    ///
    ///   • key:=value to add a complex JSON value (e.g. `numbers:=[1,2,3]`)
    ///   • key@filename to upload a file from filename (with --form)
    ///   • header:value to add a header
    ///   • header: to unset a header
    ///   • header; to add a header with an empty value
    ///
    /// A backslash can be used to escape special characters (e.g. weird\:key=value).
    #[clap(value_name = "REQUEST_ITEM", verbatim_doc_comment)]
    raw_rest_args: Vec<String>,
}

fn main() {
    let _ = Cli::parse();
}

```

#### Output
```
USAGE:
    temp-clap [REQUEST_ITEM]...

ARGS:
    <REQUEST_ITEM>...
            Optional key-value pairs to be included in the request.

              • key:=value to add a complex JSON value (e.g. `numbers:=[1,2,3]`)
              • key@filename to upload a file from filename (with --form)
              • header:value to add a header
              • header: to unset a header
              • header; to add a header with an empty value

            A backslash can be used to escape special characters (e.g. weird\:key=value).

OPTIONS:
    -h, --help
            Print help information
```

I wouldn't mind if this issue was to be closed.

- @epage (2021-12-13T17:03:18Z): I think its still an interesting topic for us to weigh out.  I did call out the workaround in the issue so its more discoverable.

- @I60R (2021-12-29T02:51:19Z): We may need only a subset of markdown features in CLI parser:

- newline escaping (implemented in #3228)
- lists as suggested here (should be relatively easy to implement, even with nesting)
- bold, italic, bold-italic, inline code - if colors enabled (not sure whether it's worth effort, but why not?)
- fenced code blocks (without syntax highlighting, of course)

There also could be some mechanism to cut off help message from doc comment as @epage suggested [here](https://github.com/clap-rs/clap/issues/3198#issuecomment-1002154924) — IMO markdown headers are a perfect mechanism for that e.g.:

- without any header everything goes to -h --help output
  - that's the same as if everything was placed under `# Help` header
- if `# Long help` is specified that section will be appended to --help output (only)
- we may also have `# Manpage` section (if clap will provide some mechanism for manpage generation)
- text under all other headers will be ignored by clap

---

I think this subset should satisfy 99.9% of all use cases of clap, everyone should like it, and it doesn't seem to be so complicated to require pulldown-cmark or any other heavy dependency.

- @epage (2021-12-29T16:23:46Z): My experience writing one off parsers has made me a bit cautious of doing so.  I threw together some [md parser benchmarks](https://github.com/epage/md-benchmarks-rs) to see what might be small enough for being an optional dependency.  `minimad` looks tempting.

- @epage (2021-12-30T12:32:17Z): Another thought on markdown support, should we support it at runtime, compile time, or both?

The core of this Issue is our line breaks which is a problem exclusive to the derive API.  For that, we could build markdown parsing directly into `clap_derive`.

Another step up is markdown formatting.  For that, we'd want to expose it to both APIs.  Say we generalized our `Colorizer` struct and accepted it for all our user-facing inputs (for #1790, #1433), users can do whatever styling they want, though it might be a bit arduous.  We then provided a markdown-parsing macro that would code-generate `Colorizer`.  `clap_derive` would then have this built-in for all doc comments.

The main benefit of this is that this would remove the binary-size overhead of the markdown parser.  We'd still need to compile it (though it'd be optional).  Though this would mean we wouldn't regress in `--help` and error performance by introducing markdown, the performance would have to be pretty bad for us to care.

This has the added benefit that we wouldn't need yet-another Setting in the API for doing controlling this at runtime.


- @epage (2021-12-30T12:34:17Z): Another question for us to answer in this issue is how disruptive would markdown parsing be.   While `--help`s output is not considered "stable", we shouldn't dramatically alter users crafting of their help output.  To what degree of markdown parsing can we add in a patch, a feature release, or a breaking release?

- @gibfahn (2021-12-30T19:38:54Z): >Another thought on markdown support, should we support it at runtime, compile time, or both?

Compile time only sounds reasonable to me (but I only use the derive API, so I guess I would say that 😁) .

> Another question for us to answer in this issue is how disruptive would markdown parsing be.

I _think_ that (as a user) if markdown parsing were turned on for existing help text that would probably break a bunch of people, but if it was behind a flag, or minor updates to the markdown output were later made in minor/patch updates, that would probably be fine, as what was intended to be output would still be there, just maybe looking slightly prettier.

>The core of this Issue is our line breaks which is a problem exclusive to the derive API. For that, we could build markdown parsing directly into clap_derive.

For what it's worth there are a bunch of other things I would use if we had markdown support, not least:

1. _Italic_ and **bold** `inline code`
2. Subheadings and code blocks, e.g.:
   ````markdown
   ## EXAMPLES: <!-- Should be highlighted yellow the same way the other sections in the generated help like USAGE: are today. -->

   <!-- Syntax highlighting in examples would be really neat. -->
   ```console
   # Run the subcommand with the arg specified.
   ❯ my-command my-subcommand --my-arg
   ```
   ````
3. docs.rs compatibility -> If you have a binary/library combo that takes a set of options, it's nice to be able to use the same documentation for docs.rs and for `mycmd --help`.

- @epage (2021-12-30T20:36:31Z): > `<!-- Syntax highlighting in examples would be really neat. -->`

I was hoping someone wasn't going to say that :)

syntect is the main go-to for syntax highlighting.    It can be a bit slow to compile and big.  It can be made optional.    Looks like we can also disable the built-in language / theme set.  I doubt we need all of them.  The question is what languages do we need at minimum and how should we respond *if* someone asks for another language.

We'll need to do some analysis to decide how worth it this is vs [generating help at build-time](https://github.com/clap-rs/clap/issues/2914)

- @epage (2023-07-17T13:22:19Z): One design problem I've been running into is how to render markdown at compile time when the colors aren't known until runtime.

I think the way to do this is to allow a `fn(fmt, palette) -> fmt::Result` to be passed into `StyledStr` and the derive would generate this, parsing the markdown at compile time but rendering the styles at runtime.

- @pronebird (2024-07-02T20:03:47Z): I'd only ask for italic and bold for basic formatting.

- @nrdxp (2024-10-20T05:02:49Z): In my case I just want to add a space in a list without having to add a newline between the bullets and without having to use verbatim doc comments (so wrap_help is respected properly)

- @ModProg (2025-01-19T22:06:44Z): Is there some specification on how this should work? Should we fully parse markdown, or should we just implement the parts that make sense, i.e., lists, bold, italic? I'm currently quite annoyed by lists not working so I'd be willing to invest some time into implementing some solution here.

- @alerque (2025-01-19T22:16:51Z): How established is CommonMark in Rust docs contexts? I would suggest pulldown-cmark or, if another Markdown parser is established in Rust context whatever that is, as a full flow Markdown parser makes more sense than a "whatever makes sense/minimalist" approach. Markdown is notoriously hard to actually get right even if small things like emphasis or list parsing.

- @epage (2025-01-20T15:44:56Z): Subsets of markdown were covered earlier in the thread
https://github.com/clap-rs/clap/issues/2389#issuecomment-1002370465



- @ModProg (2025-01-20T17:19:21Z): https://github.com/clap-rs/clap/issues/2389#issuecomment-1002673827 you also cautioned against writing a custom parser should we just use pulldown-cmark and ignore the ones we don't support?

Also should this be configurable, for some the mapping to ANSI is pretty clear e.g. **bold** or *italic* while for others it's unclear e.g. `code_block` should that set a backgroun? or keep the quotes ` ?

Another thing to consider would be should support be implemented for html tags like in color_print: https://docs.rs/color-print/latest/color_print/index.html#list-of-accepted-tags

- @epage (2025-01-20T17:27:54Z): > https://github.com/clap-rs/clap/issues/2389#issuecomment-1002673827 you also cautioned against writing a custom parser should we just use pulldown-cmark and ignore the ones we don't support?

Looking at [md parser benchmarks](https://github.com/epage/md-benchmarks-rs),  I would be curious about how well we could get by with minimad.

Details like `code_lock` would need to be figured out.  In a way, it is another form of literal.

It would be good to have a way for people to set colors but I would be worried about full HTML support.

- @ModProg (2025-01-20T18:18:39Z): > It would be good to have a way for people to set colors but I would be worried about full HTML support.

The only reason I mentioned `color_print` is that it is referenced in the clap docs, and it could be nice to also be able to use it inside of markdown.

I would agree that any block elements would be annoying to deal with, so only inline ones could work. Maybe adding some tags for all the styles definable could be useful, i.e., `<header>`, `<error>`, `usage`, ...

> Details like `code_block` would need to be figured out. In a way, it is another form of literal.

Makes sense, though one could also add the different markdown elements to `Styles`, e.g., if someone wants to color their bold text red. 

The other question is should mark down parsing be enabled at runtime as well? If not, the compile time parsed markdown needs to be converted like you suggested here:
> One design problem I've been running into is how to render markdown at compile time when the colors aren't known until runtime.
> I think the way to do this is to allow a fn(fmt, palette) -> fmt::Result to be passed into StyledStr and the derive would generate this, parsing the markdown at compile time but rendering the styles at runtime.

Even if we support markdown parsing at runtime, one might like to move that effort to compilation where possible, but we could also just implement it for runtime first and then check if there is a relevant performance penalty end disable it if so.

The whole markdown feature should probably be behind a feature flag anyway.

Would you be in favor of building a PoC for markdown parsing to test it out?

- @epage (2025-01-20T19:08:24Z): I suspect we should do this all at compile time though either direction comes with its problems.

One combination of challenges
- I intentionally switched `StyledStr` to only hold ANSI escape codes
- If we want to provide style classes like "header",  the conversion of that to ANSI is only really available at runtime

iirc there were more.  Feel free to play around and come back with more ideas.  I feel like I'd want things settled a little more before adding an unstable feature for this.

- @ModProg (2025-01-24T14:27:15Z): I found two issues with minimad, doesn't support lists using `-` and doesn't support multilevel list, because it thinks they are codeblocks https://github.com/Canop/minimad/issues/2.

While multilevel lists probably aren't as important, the list style could be quite confusing and result in unnecessary issues :D

```md
- Not recognised as list
* Is a list
    * is a code block
```
results in:
```rust
Text {
    lines: [
        Normal(
            Composite {
                style: Paragraph,
                compounds: [],
            },
        ),
        Normal(
            Composite {
                style: Paragraph,
                compounds: [
                    "- Not recognised as list",
                ],
            },
        ),
        Normal(
            Composite {
                style: ListItem(
                    0,
                ),
                compounds: [
                    "Is a list",
                ],
            },
        ),
        Normal(
            Composite {
                style: Code,
                compounds: [
                    "* is a code block",
                ],
            },
        ),
    ],
}
```

I'm gonna experiment with pulldown, but shouldn't be too bad to switch that later on

- @epage (2025-01-24T14:31:25Z): I wonder if they'd be open to adding more list styles.

- @ModProg (2025-01-24T14:53:29Z): > I wonder if they'd be open to adding more list styles.

Might be, but the issue was open for 4 years, and I was more interested in the other parts of this, but I think the main considerations are independent of parser and should be therefor easy enough to replace.

- @passcod (2025-01-24T18:15:03Z): Just because I looked it up, I'll note for context that rustdoc uses pulldown-cmark, so that would be the most directly compatible.

- @ModProg (2025-01-24T22:49:22Z): Created an initial PoC https://github.com/clap-rs/clap/pull/5891

![Image](https://github.com/user-attachments/assets/321f847b-6f33-47f8-9650-6b8d45e2dacc)

Still some things to figure out, like should we use Unicode characters for list items? And which styles should we apply as we don't have access to the actual styles.

One thing I also need to fix is that `anstyle` fully resets the style when ending e.g. bold, so I need to restart italic manually.

- @epage (2025-01-24T22:53:22Z): I know at least Cargo is cautious on the use of unicode, auto-detecting when terminals should support it with a config to override it.

- @ModProg (2025-01-25T15:55:54Z): > I know at least Cargo is cautious on the use of unicode, auto-detecting when terminals should support it with a config to override it.

As that'd be hard to do at compile time, should we only output ASCII for now? The only alternative would be to generate 2 help messages and then in the generated builder switch between them depending on Unicode capability.

- @ModProg (2025-01-26T03:12:37Z): Short works as expected, i.e., only taking the first paragraph:

![Image](https://github.com/user-attachments/assets/70664c24-9d8d-4e8c-a787-c698dfecf737)

Long takes everything

![Image](https://github.com/user-attachments/assets/ded494de-c2a3-4613-8f3e-5b2d55647f5b)

@epage Should we also investigate using headings for separating sections and if so what would be the names? `# Help` and `# Long help` (probably matching any casing)? 

Following https://github.com/clap-rs/clap/issues/2389#issuecomment-1002370465 the implementation would be as follows:

1. if the doc comment contains no top-level heading with the content `help` (any casing) then follow regular procedure, i.e. take first paragraph as `help` and everything as `long_help`.
2. if the doc comment contains a top-level `help` heading take everything below it and use it for `help` if there is also a `long help` heading take everything below `help` and `long help` and use it for the long help.

This leaves the following questions for me:
1. What if the doc comment only contains `# Long Help`?

And the following alternative implementations
1. We could instead of `# Long Help` use a sub heading of `# Help` called `## Long`.
2. We could (if there is no `# Long Help`) apply the default parsing behavior to the content of `# Help` i.e. use the first paragraph for `help` and everything for `long_help`.
3. Should we, if `# Long Help` is specified only output this section as the complete text for `long_help`? This could be helpful if the short help is redundant when the `long_help` is also printed. In this case we could use `# Long Help` to contain the complete `long_help` and use the `## Long (Help)` below `# Help` to have the behavior of everything before `## Long` is only contained in `help` while `long_help` would contain everything in the `# Help` section including `## Long`.

- @ModProg (2025-01-26T03:15:53Z): btw there was one test where the output changed because of this, as now `` ` `` is dropped in the output.

- @epage (2025-01-27T16:23:58Z): imo any handling of `# Help` and `# Long Help` would be a breaking change and doesn't need to be handled with improved markdown handling, so I'd recommend someone open a dedicated issue on it once we have this.

## Issue #3230: Remove `{n}` support
https://github.com/clap-rs/clap/issues/3230
state: open

Maintainer's notes
- Blocked on #2389
---

We previously removed `{n}` support in #1810 but found there wasn't a way to force a hard break without using `verbatim_doc_comment` which has downsides (#3198).  #2389 should address this but we don't want to block clap's development.

When we remove `{n}` support again, we should add asserts for it to help users catch the breaking change, like we did in 61c9e6265.
