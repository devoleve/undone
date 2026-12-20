# Record for clap-rs/clap@6898fbde

## Revert commit 7a59dc3da43ded3e41bd69d71b8a1fb3a1129408
https://github.com/clap-rs/clap/commit/7a59dc3da43ded3e41bd69d71b8a1fb3a1129408

```
Revert "Automatically read license field from Cargo.toml"

This reverts commit 6898fbde334a46185d07bb40f51e4160ff67963f.

PR #2144 added the `license` field but no consumer has been added since
the (like Issue #1768).  Since this is not ready yet, I am pulling it
from the 3.0 release.

So far, our main route for pulling a feature from the release has
been to put it behind a `unstable-*` feature flag and to create a
stablization tracking issue.  I chose to instead remove the feature
because a write-only field with no effect does not provide values for
people to use in as an early access and so doesn't outweight the cost of
the extra documentation noise and code noise it creates.  Additionally,
keeping an `unstable-` feature around when it has such an unknown path
(and time table) to stalbization feels like it violates YAGNI.  I'm
uncertain how much of this feature we can implement and not create a
legal trap for users because the crate's license is insufficient for the
final artifact's license.  I feel our stabliazation process sshould be
about iteration and collecting user feedback which this doesn't line up
with.

When someone is ready to tackle #1768, it will be easy to revert this
commit and pick up the work again.

Fixes #3001
```

## Pull request #3016: Revert "Automatically read license field from Cargo.toml"
https://github.com/clap-rs/clap/pull/3016

This reverts commit 6898fbde334a46185d07bb40f51e4160ff67963f.

PR #2144 added the `license` field but no consumer has been added since
the (like Issue #1768).  Since this is not ready yet, I am pulling it
from the 3.0 release.

So far, our main route for pulling a feature from the release has
been to put it behind a `unstable-*` feature flag and to create a
stablization tracking issue.  I chose to instead remove the feature
because a write-only field with no effect does not provide values for
people to use in as an early access and so doesn't outweight the cost of
the extra documentation noise and code noise it creates.  Additionally,
keeping an `unstable-` feature around when it has such an unknown path
(and time table) to stalbization feels like it violates YAGNI.  I'm
uncertain how much of this feature we can implement and not create a
legal trap for users because the crate's license is insufficient for the
final artifact's license.  I feel our stabliazation process sshould be
about iteration and collecting user feedback which this doesn't line up
with.

When someone is ready to tackle #1768, it will be easy to revert this
commit and pick up the work again.

Fixes #3001

<!--
If your PR closes some issues, please write `Closes #XXXX`
where `XXXX` is the number of the issue you want to fix.
Each issue goes on its own line.
-->


- @bors[bot] (2021-11-12T17:24:49Z): Build succeeded:
  * [CI](https://github.com/clap-rs/clap/runs/4192631153?check_suite_focus=true)

- review by @pksunkara [APPROVED]: bors r+

## Issue #1768: Easily configurable license information
https://github.com/clap-rs/clap/issues/1768
state: open

### Describe your use case

Some types of software licenses, in particular GPL and friends, require licensing information to be displayed by the program upon request. Naturally this can already be configured with clap by creating a flag similar to -h/--help, however, I think this can be improved

### Describe the solution you'd like

A more seamlessly integrated solution similar to `.author()` would improve this. The `license()` function could take sufficient arguments to automatically generate the licensing excerpt. for instance: `.license(gplv3, 'MyNiceCompany.inc')`.

Calling the program with _--license_ could generate the following:
```
Copyright (C) 2020 MyNiceCompany.inc
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
```


- @CreepySkeleton (2020-03-27T15:06:37Z): Sounds good to me. @pksunkara @Dylan-DPC @TeXitoi what do you think?

- @pksunkara (2020-03-27T17:08:40Z): This is more similar to `version` flag and setting.

- @Dylan-DPC-zz (2020-04-01T22:10:22Z): @Dantali0n thanks for the request. In this case it is better we make it a separate crate and see how it goes and then later merge it into clap if needed. Would you like to volunteer to write it? (we can mentor). Else will try myself or get someone to write it

- @Dantali0n (2020-04-02T17:48:28Z): > @Dantali0n thanks for the request. In this case it is better we make it a separate crate and see how it goes and then later merge it into clap if needed. Would you like to volunteer to write it? (we can mentor). Else will try myself or get someone to write it

Hi, In terms of experience I don't think I am there yet as I am written my very first rust program atm. Currently I am still struggling with a lot of construct in rust, in addition, I tend not to have a lot of free time. Therefor, I think it is better if someone else tries to implement this, assuming someone has time and feels motivated to do so ofcourse.

- @TheAlgorythm (2021-11-08T17:44:44Z): I did a bit of research on the UX of displaying the license. There are mainly 2 options:

## A separate `version` subcommand

>- Most modern CLIs support a --version flag and a version command, where --version is a short, one-line machine-readable output and version is more detailed (and optionally machine readable).
>- The version command can include more detailed information, such as the backing API version or server version, git commit, build date/host, dependency versions, links to legal information, release notes, etc. It’s sort of like an “About” page on installed software.

[Opinion of Cody Ray](http://codyaray.com/2020/07/cli-design-best-practices)

> ```sh
>$ mycli version # multi only
>$ mycli --version
>$ mycli -V
>```
>Unless it’s a single-command CLI that also has a `-v`,`--verbose` flag, `$ mycli -v` should also just display the CLI version. It’s frustrating to run 3 different commands to get the version for a CLI until you find the right one.
The version command is a main place you’ll ask users for debugging information so it’s a good place to add any helpful extra information aside from just the version number that might help you diagnose issues.

[Jeff Dickey](https://medium.com/@jdxcode/12-factor-cli-apps-dd3c227a0e46)

This is an elegant solution but has the downsides of possibly breaking compatibility and Imho the `version` subcommand isn't well known.

## Additional information in `version`-flag

>The standard --version option should direct the program to print information about its name, version, origin and legal status, all on standard output, and then exit successfully. [...]
>The first line is meant to be easy for a program to parse; the version number proper starts after the last space. [...]
>The following line, after the version number line or lines, should be a copyright notice. If more than one copyright notice is called for, put each on a separate line.
>Next should follow a line stating the license, preferably using one of abbreviations below, and a brief statement that the program is free software, and that users are free to copy and change it. Also mention that there is no warranty, to the extent permitted by law. See recommended wording below.
>It is ok to finish the output with a list of the major authors of the program, as a way of giving credit.
>Here’s an example of output that follows these rules:
>```
>GNU hello 2.3
>Copyright (C) 2007 Free Software Foundation, Inc.
>License GPLv3+: GNU GPL version 3 or later <https://gnu.org/licenses/gpl.html>
>This is free software: you are free to change and redistribute it.
>There is NO WARRANTY, to the extent permitted by law.
>```
>You should adapt this to your program, of course, filling in the proper year, copyright holder, name of program, and the references to distribution terms, and changing the rest of the wording as necessary.
>This copyright notice only needs to mention the most recent year in which changes were made—there’s no need to list the years for previous versions’ changes. You don’t have to mention the name of the program in these notices, if that is inconvenient, since it appeared in the first line. (The rules are different for copyright notices in source files; see Copyright Notices in Information for GNU Maintainers.)
>Translations of the above lines must preserve the validity of the copyright notices (see Internationalization). If the translation’s character set supports it, the ‘(C)’ should be replaced with the copyright symbol, as follows: `©`
>Write the word “Copyright” exactly like that, in English. Do not translate it into another language. International treaties recognize the English word “Copyright”; translations into other languages do not have legal significance.

[The GNU Standard](https://www.gnu.org/prep/standards/html_node/_002d_002dversion.html#g_t_002d_002dversion) which could be a bit too GNU specific and hard to implement in an generic way.
But I think that should be the ultimate goal.

- @epage (2021-11-08T17:52:14Z): Do clap users need to list all of the legally relevant licenses and notices or just the license and attribution for their own program, leaving the rest to another file like with [cargo-about](https://github.com/EmbarkStudios/cargo-about)?

- @TheAlgorythm (2021-11-08T19:13:20Z): Idk, I'm not a lawyer.

- @dcampbell24 (2025-06-22T18:11:31Z): A license should also most definitely be displayed in the man page. I was thinking you should be able to display the contents of a file. Maybe you should be able to auto-generate a license excerpt from cargo's `license` attribute, but that seems more challenging.

For a file based approach I was thinking add the function `license_files_or(["LICENSE-APACHE", "LICENSE-MIT"])` to Command (maybe also allow using the cargo attribute `license-file`, but as is I use `license`, then also have `MIT-LICENSE`, not linked to, so `crates.io` works as expected, but also github works and I can link to the whole license).

Then (only bothering with the man page bit) add a `LICENSE` (or `LICENSES`) section to the man page and if, as is this example, two or more licenses are listed, put an `OR` between each license that is listed.

This is one of the features I would really like to see, because at the moment I am stuck duplicating my documentation and using `pandoc` instead of `clap_mangen`. Note, I am leaving the `copyright` as a separate issue. It would make it more challenging to combine the two.

- @epage (2025-06-23T13:31:04Z): Regarding `clap_mangen`, you can always mix your own content with what is generated and in fact I don't expect us to ever be able to fully generate man pages on our own.

We need to figure out the fundamentals about how licensing information should be included before we figure out how and where it should be rendered.

## Issue #2144: Automatically read license field from Cargo.toml
https://github.com/clap-rs/clap/pull/2144
state: closed

Note: this is my first time contributing to clap, and I'm not familiar with the codebase. Please review that I didn't forgot anything.

I recently added [support](https://github.com/rust-lang/cargo/pull/8387) in Cargo for the environment variable CARGO_PKG_LICENSE_FILE in addition to the recently added CARGO_PKG_LICENSE. This commit automatically populate the `license` field by reading those environment variable.

If both of the environment variable are empty, should we `panic!()` instead of just returning an empty string? I don't think that panicking is a good idea, since it would possibly break crates that are using the `app_from_crate!` macro, but I don't know of a better way to add a warning.

This may help a bit with #1768.

- @robinmoussu (2020-09-25T10:34:01Z): I realized that this PR bump the MSRV to 1.46 or later (since the environment variables where added in this release). Should I use [`option_env!`](https://doc.rust-lang.org/std/macro.option_env.html) instead of the [`env!`](https://doc.rust-lang.org/std/macro.env.html) macro?

- @robinmoussu (2020-09-25T12:35:00Z): > Why would this bump MSRV?

Because cargo < 1.46 doesn't set `CARGO_PKG_LICENSE_FILE`, likewise cargo < 1.45 for `CARGO_PKG_LICENSE`. If the environment variable isn't set, the `env!` macro fails at compile time. This means that this commit requires a MSRV of 1.46 or later as you can see in the results of the CI. If bumping the MSRV is not desirable, it's also possible to use `option_env!` instead of `env!` since the former returns `None` when the environment variable isn't set, while the later panics.

Looking at the [Readme](https://github.com/clap-rs/clap/blob/master/README.md#minimum-supported-version-of-rust-msrv), I found that:

> `clap` will officially support current stable Rust, minus two releases, but may work with prior releases as well.

So I think that we should either wait for 2 additional stable releases of rust, or change `env!` by `option_env!` before merging this commit.

---

> Also, please add some tests.

I tried to look at the history to know where I should add them, but unfortunately when the macro `crate_description!`, `crate_name!` and `app_from_crate!` were introduced in 4d9a82db no tests where added. Could you please help me to find where I should add them?

- @pksunkara (2020-09-29T08:24:41Z): I have created "Rust 1.46" label so that we can look at the issues for it later.

- @robinmoussu (2020-09-29T08:52:43Z): Good idea

- @pksunkara (2020-12-08T17:55:15Z): @robinmoussu Do you plan to pick this up?

- @robinmoussu (2020-12-08T18:00:32Z): Yes. Sorry the delay. I should have the time this evening.

- @robinmoussu (2020-12-08T21:30:07Z): > So, we are setting the license, but where exactly is being used?

I didn't realized that it's possible to specify the license (multiple tests where already doing it), but it doesn't seems possible to use it. This is especially weird in [new_help.rs](https://github.com/clap-rs/clap/blob/master/benches/04_new_help.rs#L53) where a `--license` argument is created, but it doesn't have any actions associated (it was modified in 03333800fe8b9056823499f20f340770994e4643).

- @robinmoussu (2020-12-08T23:04:32Z): > You haven't added a test for crate_license which would have caught the issue I mentioned in the other comment. Please do.

I am relatively surprised, and I think I totally forgot the context of when I wrote this PR. I thought that the notion of "license" was already exposed in clap, but it seems not. I'm working on it.

- @robinmoussu (2020-12-08T23:28:56Z): This is a much bigger change than what I expected. And I will not have the time to do it short term. I will finish it (unless someone does it before me) probably in a few months when my current project will no longer have high priority. Here is a list of what is missing:

- adding the version in the output of `--help` and `--version` (like what `ls` does)
- automatically add an option `--license` that displays the license if the license is provided and the option doesn't exists (like `--help` and `--version`)
- if a license file is used, I think its content should be embeded it into the binary, or at least the first line/paragraph to be able to display it correctly (in case the file is named something like "LICENSE.txt").
- make it possible to add a license for every supported way in clap (like with the yaml parser, more or less [here](https://github.com/clap-rs/clap/blob/master/src/build/app/mod.rs#L2845)).

## Issue #3001: license field is not shown
https://github.com/clap-rs/clap/issues/3001
state: closed

### Please complete the following tasks

- [X] I have searched the [discussions](https://github.com/clap-rs/clap/discussions)
- [X] I have searched the existing issues

### Rust Version

1.56

### Clap Version

master

### Minimal reproducible code

```rust
.license("MIT")
```


### Steps to reproduce the bug with the above code

```sh
$ cargo run --example 01a_quick_example -- --help
$ cargo run --example 01a_quick_example -- --version
```
I used [01a_quick_example.rs](https://github.com/clap-rs/clap/blob/master/examples/01a_quick_example.rs) as it contains the license statement.

### Actual Behaviour

The license information is not shown in the help message. Further, I tried `--version`, in case it would be there, but it wasn't.

### Expected Behaviour

The license information should be shown in the help message.

### Additional Context

Imo the functionality to render the license information was forgotten to be implemented.
Further, I will create a PR to be able to add the license with the derive macro if nobody has something against it.

### Debug Output

_No response_

- @epage (2021-11-08T13:42:06Z): Looks like `App::license` was added in https://github.com/clap-rs/clap/pull/2144 but nothing used it in that PR but it was only implemented to help prepare for https://github.com/clap-rs/clap/issues/1768.

I'm wondering if we should remove this or put it behind an `unstable-license` feature flag until we have #1768

- @TheAlgorythm (2021-11-08T14:32:55Z): If somebody guides me to the file, where the rendering happens, and says how #1768 should look like, I should be able to implement it.

- @epage (2021-11-08T14:46:50Z): > says how #1768 should look like

I think thats the important part we need to first discuss on #1768
