# Record for Homebrew/brew@575cb026

## Revert commit a4ebb96fe60205d9181ab9eff1fe2bfad23676ab
https://github.com/Homebrew/brew/commit/a4ebb96fe60205d9181ab9eff1fe2bfad23676ab

```
Remove `MacOS` definition from generic OS

We don't want to define `MacOS` in the generic OS, so let's make sure we
refer to it as `OS::Mac` in the places we need it.

This reverts commit 575cb0263cb1428c63b9428bbd913ffde83bd317.
```

## Pull request #15131: dev-cmd/determine-test-runners: add command to set test runners
https://github.com/Homebrew/brew/pull/15131

- [x] Have you followed the guidelines in our [Contributing](https://github.com/Homebrew/brew/blob/HEAD/CONTRIBUTING.md) document?
- [x] Have you checked to ensure there aren't other open [Pull Requests](https://github.com/Homebrew/brew/pulls) for the same change?
- [x] Have you added an explanation of what your changes do and why you'd like us to include them?
- [x] Have you written new tests for your changes? [Here's an example](https://github.com/Homebrew/brew/blob/HEAD/Library/Homebrew/test/PATH_spec.rb).
- [x] Have you successfully run `brew style` with your changes locally?
- [x] Have you successfully run `brew typecheck` with your changes locally?
- [ ] Have you successfully run `brew tests` with your changes locally?

-----

This is based on feedback from Homebrew/homebrew-core#127236.

To-do:

- [x] tests
- [x] type-checking


- @carlocab (2023-04-03T14:31:52Z): @dduugg, I added type-checking here. Not super sure about all of it; would be nice if you could take a look.

- @dduugg (2023-04-03T16:48:32Z): > @dduugg, I added type-checking here. Not super sure about all of it; would be nice if you could take a look.

Nice work, @carlocab! Left a couple of tiny suggestions.

- @carlocab (2023-04-04T07:02:26Z): Ok, I've added a bunch of tests, and made this work on macOS (as long as you don't use the `--dependents` flag). This is ready for another round of review.

One thing missing here is tests for use of the `--dependents` flag. Unfortunately, it doesn't seem possible to do this in RSpec without messing around with our RSpec setup: https://github.com/Homebrew/brew/pull/15131#discussion_r1156228104

- @carlocab (2023-04-07T14:43:07Z): I've replaced nearly all the integration tests with unit tests, and ensured that the tests have relatively broad coverage.

There is one important gap, though: the tests don't check that dependencies inside `on_*` blocks are handled correctly. I've verified that this is behaving correctly by hand at the moment, though.

The problem is that I don't know how to make it so that a formula is instantiated multiple times for each OS-Arch pair during the test -- I can only manage to have a single instantiation for the host machine, which doesn't capture the variation inside `on_*` blocks. (CC @Rylan12 in case you have ideas here.)

- @Rylan12 (2023-04-08T03:35:11Z): I think you can use a method similar to what we do in `brew readall`:

https://github.com/Homebrew/brew/blob/a911e6305ad025d65c5c730ca5a45ba35f3c3957/Library/Homebrew/readall.rb#L42-L63

It requires loading the formula manually with `Formulary.load_formula` (instead of `Formulary.factory` or `Formula[]`) under a new namespace only for that particular OS configuration's formulae.

- @carlocab (2023-04-08T06:27:57Z): Thanks for the tip! Not sure I see how to use that during the test though. The issue is that I stub the `Formula` class (couldn't get `Formula.all` or `Formula.installed` to return any formulae otherwise), and the stub doesn't respond to the `Homebrew::SimulateSystem` settings inside the method it's called from.

- @MikeMcQuaid (2023-04-10T11:49:37Z): > The issue is that I stub the Formula class (couldn't get Formula.all or Formula.installed to return any formulae otherwise)

IMO this is a bit of a smell, I'd instead stub "lower" down so that the methods they call are stubbed instead. In general I'd say with stubs:
- avoid them whenever possible
- when you need them: stub as low-level as possible to preserve as much of the functionality as you can

Otherwise you end up writing tests that don't actually exercise the functionality you want/need them to.

- @carlocab (2023-04-10T11:57:22Z): > Otherwise you end up writing tests that don't actually exercise the functionality you want/need them to.

Yes, this is why I acknowledged that there's a gap in testing here.

That said, I think the tests give us pretty good coverage, despite the aforementioned gap.

- @carlocab (2023-04-10T14:42:57Z): Thanks @MikeMcQuaid!

- review by @MikeMcQuaid [COMMENTED]: Looks good so far! Can this get a basic `integration_test` that runs it and does something? Alternatively, add some unit tests for the relevant classes.

- review by @MikeMcQuaid [COMMENTED]: Great work so far, sorry to be hindering progress!
