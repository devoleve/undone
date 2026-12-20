# The sample

Drawn from `sampling/screened.jsonl` by `sampling/sample.py` with seed `20261220`, recorded in
`sampling/seed.txt`. Re-running the script with that seed reproduces this list.

| | |
|---|---|
| target (SOP-1 1.4, amended to 150) | 150 |
| eligible cases in the frame | 181 |
| drawn | **147** |
| repository cap (20% of the sample) | 29 per repository |
| repositories represented | 11 |

## Why 147 and not 150

SOP-1 asks for a target size and for no repository to supply more than 20% of the final
sample. On this frame the cap binds before the target does. Every repository that is not
at the cap has been drawn dry:

| repository | eligible | drawn | at the cap? |
|---|---|---|---|
| spring-projects/spring-boot | 50 | 29 | yes |
| rails/rails | 42 | 29 | yes |
| Homebrew/brew | 20 | 20 | no, exhausted |
| django/django | 15 | 15 | no, exhausted |
| pytest-dev/pytest | 13 | 13 | no, exhausted |
| prometheus/prometheus | 11 | 11 | no, exhausted |
| vuejs/core | 8 | 8 | no, exhausted |
| clap-rs/clap | 8 | 8 | no, exhausted |
| tokio-rs/tokio | 6 | 6 | no, exhausted |
| fastlane/fastlane | 5 | 5 | no, exhausted |
| cli/cli | 3 | 3 | no, exhausted |

The only repositories with cases left over are the ones the cap stopped, so 147 is the
largest sample this frame can supply without breaking 1.2. Reaching 150 needs more
repositories in the frame, not a looser cap.

Two more are named in `sampling/repos.csv` and were not drawn on: `microsoft/TypeScript`
did not clone inside the time box, and `laravel/framework` cloned but its candidate scan
did not finish. Both are the next addition, not a redesign.

## What is in it

| repository | cases |
|---|---|
| rails/rails | 29 |
| spring-projects/spring-boot | 29 |
| Homebrew/brew | 20 |
| django/django | 15 |
| pytest-dev/pytest | 13 |
| prometheus/prometheus | 11 |
| clap-rs/clap | 8 |
| vuejs/core | 8 |
| tokio-rs/tokio | 6 |
| fastlane/fastlane | 5 |
| cli/cli | 3 |

| language | cases |
|---|---|
| Ruby | 54 |
| Java | 29 |
| Python | 28 |
| Rust | 14 |
| Go | 14 |
| TypeScript | 8 |

| era | cases |
|---|---|
| 2022+ | 92 |
| pre-2022 | 55 |

Screening outcomes over the whole frame:

| rule | cases | meaning |
|---|---|---|
| eligible | 181 | a source change, a stated reason, no bot |
| X4 | 312 | the reverted commit touched no source file |
| X5 | 230 | the revert gives no reason beyond the mechanical line |
| X6 | 0 | the revert is a bot's |

Cases whose revert was itself reverted later are flagged in `screened.jsonl` (`revert_itself_reverted`), not excluded, per SOP-1 X3.
