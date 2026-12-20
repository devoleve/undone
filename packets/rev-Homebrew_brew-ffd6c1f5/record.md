# Record for Homebrew/brew@3d114161

## Revert commit ffd6c1f5c37fb34ecc39bbcb4185a25991aa1abe
https://github.com/Homebrew/brew/commit/ffd6c1f5c37fb34ecc39bbcb4185a25991aa1abe

```
Revert "Enable HOMEBREW_AUTOREMOVE by autoremove_default"

`autoremove` is destructive, and it can be difficult for users to
recover from it occuring when they weren't expecting it.

Fixes #17363
Fixes Homebrew/discussions#5395

This reverts commit 3d114161b3c3f1a95b94e8530f5bc45bb44bbbd9.
This reverts commit efb14a0ec264c4ef408dbbd5330905dd230e979c.
```

## Pull request #17364: Revert "Enable HOMEBREW_AUTOREMOVE by autoremove_default"
https://github.com/Homebrew/brew/pull/17364

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [ ] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [ ] Have you successfully run `brew style` with your changes locally?
- [ ] Have you successfully run `brew typecheck` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

`autoremove` is destructive, and it can be difficult for users to
recover from it occuring when they weren't expecting it.

Fixes #17363
Fixes Homebrew/discussions#5395

This reverts commit 3d114161b3c3f1a95b94e8530f5bc45bb44bbbd9.
This reverts commit efb14a0ec264c4ef408dbbd5330905dd230e979c.


- @MikeMcQuaid (2024-05-26T14:39:36Z): This should not have been merged so quickly (<4 hours) without further discussion based on two reports (one of which was immediately banned) on a weekend.

We announced this as a breaking change in our release notes. Let's figure out how to improve the feature rather than yo-yoing on functionality like this.

- @MikeMcQuaid (2024-05-26T14:49:42Z): > https://github.com/orgs/Homebrew/discussions/5395

It was either not manually installed or there's a bug here that needs fixed with `brew autoremove`, too.

> https://github.com/Homebrew/brew/issues/17363

In both of these cases: the solution is to run a `brew install <formula>`. I'm not seeing what's hard about doing so?

Note this is pretty similar behaviour to `brew cleanup` which will also remove cached downloads the user may soon need similarly aggressively.

## Issue #17363: WTF!  
https://github.com/Homebrew/brew/issues/17363
state: closed

### `brew doctor` output

```shell
Does not matter...

Please note that these warnings are just used to help the Homebrew maintainers
with debugging if you file an issue. If everything you use Homebrew for is
working fine: please don't worry or file an issue; just ignore this. Thanks!

Warning: Some installed kegs have no formulae!
This means they were either deleted or installed manually.
You should find replacements for the following formulae:
  logstream
  display_manager
  Foundation
  kextdebug
  emsdk
  sshfs_androidmedia
  import

Warning: Some installed formulae are deprecated or disabled.
You should find replacements for the following formulae:
  isc-dhcp

Warning: You have unlinked kegs in your Cellar.
Leaving kegs unlinked can lead to build-trouble and cause formulae that depend on
those kegs to fail to run properly once built. Run `brew link` on these:
  logstream
  display_manager
  Foundation
  kextdebug
  emsdk
  sshfs_androidmedia
  import

Warning: Your Xcode (14.3.1) is outdated.
Please update to Xcode 15.1 (or delete it).
Xcode can be updated from the App Store.
```


### Verification

- [X] My "`brew doctor` output" above says `Your system is ready to brew.` and am still able to reproduce my issue.
- [X] I ran `brew update` twice and am still able to reproduce my issue.
- [X] This issue's title and/or description do not reference a single formula e.g. `brew install wget`. If they do, open an issue at https://github.com/Homebrew/homebrew-core/issues/new/choose instead.

### `brew config` output

```shell
HOMEBREW_VERSION: 4.3.1
ORIGIN: https://github.com/Homebrew/brew
HEAD: e0bc557e7b991cb23583679e1cf1c8a92b793aeb
Last commit: 5 days ago
Core tap JSON: 24 May 19:10 UTC
Core cask tap JSON: 24 May 19:10 UTC
HOMEBREW_PREFIX: /usr/local
HOMEBREW_CASK_OPTS: []
HOMEBREW_DISPLAY: /private/tmp/com.apple.launchd.cFkvSgK8L8/org.xquartz:0
HOMEBREW_MAKE_JOBS: 24
Homebrew Ruby: 3.3.1 => /usr/local/Homebrew/Library/Homebrew/vendor/portable-ruby/3.3.1/bin/ruby
CPU: 24-core 64-bit skylake
Clang: 14.0.3 build 1403
Git: 2.39.2 => /Volumes/Development/Xcode.14.3.1.app/Contents/Developer/usr/bin/git
Curl: 8.4.0 => /usr/bin/curl
macOS: 13.6.4-x86_64
CLT: 15.1.0.0.1.1700200546
Xcode: 14.3.1 => /Volumes/Development/Xcode.14.3.1.app/Contents/Developer
```


### What were you trying to do (and why)?

I brew installed the openjdk

### What happened (include all command output)?

While installing openjdk brew removed my working /usr/local/Celler/openocd, also proceeded to replace my working python3.11 (aka python3) with python3.12 which does not work because it is missing all the installed python3.11 packages!

Brew use to be good then I guess a bunch of mentally deficient people started to help and have mode the system unusable now. 

Brew should never remove something from a Cellar without an express command to do so!  This might be the bloody packages or might be something else in brew but it also needs to stop trying to update my python3.11 to python3.12.  I am a software developer for a large Aerospace company I don't have time for the bullshit to upgrade my bloody tools because someone thinks I should. 

### What did you expect to happen?

Just install openjdk

### Step-by-step reproduction instructions (by running `brew` commands)

```shell
brew install openjdk
```


- @p-linnane (2024-05-25T17:07:21Z): This should be resolved by https://github.com/Homebrew/brew/pull/17364.

I am also permanently banning you from interacting with Homebrew on GitHub due to your derogatory comment about people with disabilities.
