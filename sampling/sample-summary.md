# The sample

Drawn from `sampling/screened.jsonl` by `sampling/sample.py` with seed `20261220`, recorded in
`sampling/seed.txt`. Re-running the script with that seed reproduces this list.

| | |
|---|---|
| target (SOP-1 1.4, amended to 150) | 150 |
| eligible cases in the frame | 151 |
| drawn | **113** |
| repository cap (20% of the sample) | 22 per repository |
| repositories represented | 9 |

## Why 113 and not 150

SOP-1 asks for a target size and for no repository to supply more than 20% of the final
sample. This frame cannot satisfy both: `django/django` supplies 60 of the 151 eligible
cases, and capping it at 20% of 150 leaves the sample short. The cap is the rule that
protects the result, so the cap wins and the shortfall is recorded here rather than
hidden by over-drawing django.

The fix is a wider frame, not a smaller cap: two more repositories are cloned in
`repos/` (`spring-projects/spring-boot`, `rails/rails`) and their candidate scans exceed
the time box this sample was drawn in. Scanning them and re-running this script is the
next step, and it is what takes the sample to 150.

## What is in it

| repository | cases |
|---|---|
| django/django | 22 |
| fastlane/fastlane | 22 |
| prometheus/prometheus | 20 |
| pytest-dev/pytest | 20 |
| vuejs/core | 9 |
| clap-rs/clap | 8 |
| tokio-rs/tokio | 8 |
| cli/cli | 3 |
| gin-gonic/gin | 1 |

| language | cases |
|---|---|
| Python | 42 |
| Go | 24 |
| Ruby | 22 |
| Rust | 16 |
| TypeScript | 9 |

| era | cases |
|---|---|
| pre-2022 | 74 |
| 2022+ | 39 |

Screening outcomes over the whole frame:

| rule | cases | meaning |
|---|---|---|
| eligible | 151 | a source change, a stated reason, no bot |
| X4 | 126 | the reverted commit touched no source file |
| X5 | 184 | the revert gives no reason beyond the mechanical line |
| X6 | 0 | the revert is a bot's |

Cases whose revert was itself reverted later are flagged in `screened.jsonl` (`revert_itself_reverted`), not excluded, per SOP-1 X3.
