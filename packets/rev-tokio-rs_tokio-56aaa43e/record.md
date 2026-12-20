# Record for tokio-rs/tokio@1604bc33

## Revert commit 56aaa43e91c4fbed88f0c2a5b65019ed9a0c3c61
https://github.com/tokio-rs/tokio/commit/56aaa43e91c4fbed88f0c2a5b65019ed9a0c3c61

```
rt: revert #7757 to fix regression in `spawn_blocking` (#8057)

This reverts commit 1604bc335157be9a131e24cfde55cab3c90ebc92.

Unfortunately, this commit introduced a regression that causes programs
using `spawn_blocking` to hang (see #8056). To fix the regression, we
need to undo this change and publish a v1.52.1 release as soon as
possible.

In the future, we may wish to bring back a sharded queue for
`spawn_blocking` tasks, either based on the implementation added in
#7757 or a new one. However, since this is a substantial change to the
runtime internals, I think such a change should probably be done as an
unstable, opt-in `tokio::runtime::Builder` setting initially, so that we
don't regress existing users. I had hoped we could do this now, but
unfortunately, the sharded queue implementation from #7757 is kind of
tightly coupled with the rest of the `spawn_blocking` machinery and
cannot be easily swapped out --- and the hang still occurs with
`NUM_SHARDS` set to 1, so there isn't an easy way to turn it on and off.
Therefore, in the interest of getting a fix out ASAP, this is just a
simple revert.

Fixes #8056
```

## Pull request #8057: rt: revert #7757 to fix regression in `spawn_blocking`
https://github.com/tokio-rs/tokio/pull/8057

This reverts commit 1604bc335157be9a131e24cfde55cab3c90ebc92.

Unfortunately, this commit introduced a regression that causes programs using `spawn_blocking` to hang (see #8056). To fix the regression, we need to undo this change and publish a v1.52.1 release as soon as possible.

In the future, we may wish to bring back a sharded queue for `spawn_blocking` tasks, either based on the implementation added in #7757 or a new one. However, since this is a substantial change to the runtime internals, I think such a change should probably be done as an unstable, opt-in `tokio::runtime::Builder` setting initially, so that we don't regress existing users. I had hoped we could do this now, but unfortunately, the sharded queue implementation from #7757 is kind of tightly coupled with the rest of the `spawn_blocking` machinery and cannot be easily swapped out --- and the hang still occurs with `NUM_SHARDS` set to 1, so there isn't an easy way to turn it on and off. Therefore, in the interest of getting a fix out ASAP, this is just a simple revert.

Fixes #8056

- @hawkw (2026-04-16T20:14:19Z): The remaining CI failures are due to CI picking up `rustc` 1.95, which changes some error messages and breaks some of the `trybuild` tests. I've opened a separate PR (#8058) to fix that.

- review by @Darksonn [APPROVED]: Unfortunate, but thanks.

cc @alex

## Issue #7757: rt: improve spawn_blocking scalability with sharded queue
https://github.com/tokio-rs/tokio/pull/7757
state: closed

The blocking pool's task queue was protected by a single mutex, causing severe contention when many threads spawn blocking tasks concurrently. This resulted in nearly linear degradation: 16 concurrent threads took ~18x longer than a single thread.

Replace the single-mutex queue with a sharded queue that distributes tasks across 16 lock-protected shards. The implementation adapts to concurrency levels by using fewer shards when thread count is low, maintaining cache locality while avoiding contention at scale.

Benchmark results (spawning 100 batches of 16 tasks per thread):

| Concurrency | Before   | After   | Improvement |
|-------------|----------|---------|-------------|
| 1 thread    | 13.3ms   | 17.8ms  | +34%        |
| 2 threads   | 26.0ms   | 20.1ms  | -23%        |
| 4 threads   | 45.4ms   | 27.5ms  | -39%        |
| 8 threads   | 111.5ms  | 20.3ms  | -82%        |
| 16 threads  | 247.8ms  | 22.4ms  | -91%        |

The slight overhead at 1 thread is due to the sharded infrastructure, but this is acceptable given the dramatic improvement at higher concurrency where the original design suffered from lock contention.


(Notwithstanding that this shows as a commit from claude, every line is human reviewed. If there's a mistake, it's Alex's fault.)

Closes https://github.com/tokio-rs/tokio/issues/2528.

- @alex (2025-12-04T00:37:45Z): (FreeBSD failures look unrelated.)

- @martin-g (2025-12-04T17:38:13Z): Please rebase to latest `master` to get the fix for the FreeBSD failures.

- @alex (2025-12-15T04:10:59Z): (I don't think the netlify failures are related)

- @alex (2025-12-30T13:18:16Z): No problem -- rebase was to pick up a fix for the netlify failures.

Let me know if there's other experiments it'd be useful for me to try.

- @alex (2026-02-28T15:52:24Z): rebased and resolved merge conflicts. performance continues to look good! let me know if there's anything I can do to move this forward!

- @alex (2026-03-31T03:31:50Z): I just rebased to resolve a conflict and it looks like one of the loom tests is now failing -- will investigate later this week.

- @alex (2026-04-10T14:10:14Z): Thank you for the reviews!

- @Darksonn (2026-04-10T14:13:07Z): Thank you for pushing through with this even though reviews sometimes took a while. I think it's a great improvement to the runtime, and the PR has turned out really nice.

## Issue #8056: regression in `spawn_blocking` caused by #7757 causes tests to hang
https://github.com/tokio-rs/tokio/issues/8056
state: closed

**Version**
`tokio` v1.52.0 (and specifically, commit 1604bc335157be9a131e24cfde55cab3c90ebc92)

<details>

<summary>`cargo tree | grep tokio` output (long)</summary>

```console
eliza@hekate ~/Code/oxide/omicron $ cargo tree -p omicron-sled-agent | grep tokio
│   │   │   │   └── tokio v1.52.0
│   │   │   │       └── tokio-macros v2.7.0 (proc-macro)
│   │   │   │   └── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio-util v0.7.18
│   │   │   │   │   │   └── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-rustls v0.26.4
│   │   │   │   │   └── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio-native-tls v0.3.1
│   │   │   │   │   │   └── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-native-tls v0.3.1 (*)
│   │   │   │   ├── tokio-rustls v0.26.4 (*)
│   │   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-rustls v0.26.4 (*)
│   │   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   │   ├── tokio-postgres v0.7.16
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   ├── tokio-rustls v0.26.4 (*)
│   │   │   ├── tokio-stream v0.1.18
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   └── tokio-util v0.7.18 (*)
│   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   │   ├── tokio-postgres v0.7.16 (*)
│   │   │   ├── tokio-rustls v0.26.4 (*)
│   │   │   ├── tokio-stream v0.1.18 (*)
│   │   │   ├── tokio-util v0.7.18 (*)
│   │   └── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   │   ├── tokio-rustls v0.25.0
│   │   │   └── tokio v1.52.0 (*)
│   │   │   └── tokio v1.52.0 (*)
│   │   │   └── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   └── tokio v1.52.0 (*)
│   │   └── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│       ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│       │   │   └── tokio v1.52.0 (*)
│       │   └── tokio v1.52.0 (*)
│       ├── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   │   ├── tokio-stream v0.1.18 (*)
│   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   │   └── tokio v1.52.0 (*)
│   │   │   ├── oxide-tokio-rt v0.1.3
│   │   │   │   └── tokio v1.52.0 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   │   ├── tokio-util v0.7.18 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   ├── tokio-postgres v0.7.16 (*)
│   ├── tokio v1.52.0 (*)
├── oxide-tokio-rt v0.1.3 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio-tungstenite v0.21.0
│   │   ├── tokio v1.52.0 (*)
│   │   │   └── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   │   ├── tokio-rustls v0.25.0 (*)
│   │   ├── tokio-util v0.7.18 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio-tungstenite v0.21.0 (*)
│   │   │   └── tokio v1.52.0 (*)
│   │   ├── tokio v1.52.0 (*)
│   │   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio v1.52.0 (*)
│   │   │   │   ├── tokio-stream v0.1.18 (*)
│   │   │   └── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   └── tokio v1.52.0 (*)
│   └── tokio v1.52.0 (*)
│   ├── oxide-tokio-rt v0.1.3 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio-rustls v0.26.4 (*)
├── tokio v1.52.0 (*)
├── tokio-stream v0.1.18 (*)
├── tokio-util v0.7.18 (*)
│   │   │   ├── tokio v1.52.0 (*)
│   │   │   ├── tokio-util v0.7.18 (*)
│   │   ├── oxide-tokio-rt v0.1.3 (*)
│   │   ├── tokio v1.52.0 (*)
│   ├── tokio v1.52.0 (*)
│   ├── oxide-tokio-rt v0.1.3 (*)
│   ├── tokio v1.52.0 (*)
│   ├── tokio-postgres v0.7.16 (*)
├── tokio-stream v0.1.18 (*)
├── tokio-util v0.7.18 (*)
```
</details>

**Platform**

```console
eliza@hekate ~/Code/oxide/omicron $ uname -a
Linux hekate 6.12.55 #1-NixOS SMP PREEMPT_DYNAMIC Thu Oct 23 14:20:48 UTC 2025 x86_64 GNU/Linux
```

**Description**

After updating our application ([oxidecomputer/omicron](https://github.com/oxidecomputer/omicron/)) to depend on Tokio v1.52.0, we noticed that some of our tests, which exercises code that makes use of `tokio::spawn_blocking` to perform file I/O, will now sometimes hang indefinitely. This is described in oxidecomputer/omicron#10272.

Since we were updating from Tokio v1.50.0 to v1.52.0, I bisected which Tokio versions introduced the hang, and determined that the regression was introduced in https://github.com/oxidecomputer/omicron/issues/10277#issuecomment-4261943233. Knowing that our code was using `spawn_blocking`, and #7757 changed the internal implementation of `spawn_blocking` somewhat substantially, I tried patching our Tokio dependency to specific Tokio commits. I found that on the commit immediately prior to the one that merged #7757, commit 4c7d8b2a14de81ace4d8e61cfaeb8eca26f6f68c, the hang does not reproduce, but that on 1604bc335157be9a131e24cfde55cab3c90ebc92 (the commit that merged #7757) does reproduce the hang. See https://github.com/oxidecomputer/omicron/issues/10277#issuecomment-4262067619 for details. So, **I can say conclusively that 1604bc335157be9a131e24cfde55cab3c90ebc92 has caused at least some previously-fine programs to hang indefinitely.**

I don't have a minimum reproducer yet, but will try to put one together. In the meantime, this is the test in which we noticed the hang: https://github.com/oxidecomputer/omicron/blob/0ef430324bbcc83b8fe3c733ce7629f2fd4faf93/sled-agent/src/artifact_store.rs#L1228-L1313

- @hawkw (2026-04-16T18:46:42Z): Personally, I would really like to get a v1.52.1 out that either moves #7757's sharded blocking inject to an unstable opt-in `runtime::Builder` setting for now, or reverts the change entirely, as I'd really like to be able to pick up #8010 without having the regression...

- @hawkw (2026-04-16T20:08:42Z): I had hoped that it would be possible to move the sharded blocking queue from #7757 into an opt-in unstable `tokio::runtime::Builder` feature. However, unfortunately, this isn't super easy to put behind an opt-in toggle, as the sharded queue also requires changes to the code in `spawn_blocking` itself, making it harder to switch between the sharded queue and the previous `Mutex<VecDeque>` implementation. I had hoped we could just make the value of `NUM_SHARDS` , here:
https://github.com/alex/tokio/blob/9de7950e59f8acea412600c2102ab592c419483a/tokio/src/runtime/blocking/sharded_queue.rs#L29-L32
into a variable, which gets set to either 1 or 16 based on the builder parameter. Sadly, testing this locally by patching Tokio to just always set `NUM_SHARDS = 1`, I can still reproduce the hang. Therefore, in the interest of just getting a fix back as soon as possible, I've opened #8057 to just revert #7757 for now, so that we can publish a patch release to fix the regression.

- @alex (2026-04-16T21:46:23Z): Oooof :-( Very sorry about this. If you're able to put together a reproducer, that'd be incredibly helpful.

- @hawkw (2026-04-16T22:12:22Z): @alex:

> Oooof :-( Very sorry about this. If you're able to put together a reproducer, that'd be incredibly helpful.

I'll see what I can do. Unfortunately, it's not as simple as just running any of the existing tests in `tests/task_blocking.rs` with `cargo nextest`'s `--stress-count` option. DataDog/saluki#1405 indicates that Oxide isn't the only user of Tokio to encounter this, though, so that's a useful bit of data --- a good starting point might be to figure out which of their tests were hanging, and compare them with [our test](https://github.com/oxidecomputer/omicron/blob/0ef430324bbcc83b8fe3c733ce7629f2fd4faf93/sled-agent/src/artifact_store.rs#L1228-L1313) to see if there are any common behavior patterns. Looking at the DataDog repo, it seems like @tobz or @thieman might be the people to ask. 

- @alex (2026-04-16T22:14:42Z): Ah, is this reproducibel entirely on the OSS test suite? If so, that's probably sufficient to run with.

- @thieman (2026-04-16T22:41:59Z): Our test is a huge pain to reproduce, we had to leave it running for ~15 minutes on average to get a hit. I had narrowed it down to FS reads when I saw you posted this issue, but I still didn't have a standalone reproduction.

- @hawkw (2026-04-17T04:57:04Z): > Ah, is this reproducibel entirely on the OSS test suite? If so, that's probably sufficient to run with.

Our test, https://github.com/oxidecomputer/omicron/issues/10277, reproduces this issue pretty consistently within two or three iterations. If you check out the linked issue, there should be a `cargo nextest run` command that will hang pretty consistently within the first couple of iterations. The linked issue should also have a commit you can check out with the regression already in the lockfile. 

- @alex (2026-04-17T11:03:42Z): Perfect, thank you!

- @philjb (2026-04-20T22:46:39Z): Thanks for fixing (reverting) this. I just stumbled into this ticket from the same similar sounding symptoms. We have a test that triggers a code path with spawn_blocking; the test had been stable but recently began to fail as tasks were delayed (looked like additional spawn_blocking calls were not starting new threads and tasks would run serially instead of concurrently). Traced through to tokio's code and got to this ticket. thanks again!
