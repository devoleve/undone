# Sample batch 1: thirty cases, spread across the eleven repositories

Drawn from `sampling/sample.jsonl` (147 cases, seed 20261220) by `sampling/batch-1.jsonl`,
which takes cases round-robin across repositories rather than the first thirty in file order.
The first attempt took the first thirty and got twenty of them from Homebrew alone; a batch
shaped like that teaches a labeller one project and tells the corpus nothing.

| repository | cases |
|---|---|
| Homebrew/brew | 3 |
| clap-rs/clap | 3 |
| cli/cli | 3 |
| django/django | 3 |
| fastlane/fastlane | 3 |
| prometheus/prometheus | 3 |
| pytest-dev/pytest | 3 |
| rails/rails | 3 |
| spring-projects/spring-boot | 2 |
| tokio-rs/tokio | 2 |
| vuejs/core | 2 |

## Where the suite evidence stands

| state | packets | what it means |
|---|---|---|
| ran | 4 | the project's own runner executed; the exit code is in `logs/suite_at_bad.rc` |
| timed out | 3 | the runner started but did not finish inside the packet's cap |
| blocked | 16 | the runner is known and not installed here; rc 127, and the log names it |
| no runner detected | 4 | `detect_suite` does not know this layout, so nothing ran |
| no evidence yet | 3 | the pass has not reached this case |

Four different facts, kept apart on purpose. A suite that ran and failed is evidence about
the change. A suite that could not run because the toolchain is absent is evidence about this
machine. A suite that ran out of time is evidence about the cap. A project whose runner the
detector does not recognise is a gap in the tool, and the fix is a line in `detect_suite`.

This machine has Go, node, Java 11 and make; it has no cargo, ruby or maven. Homebrew keeps
its Gemfile in `Library/Homebrew`, and `detect_suite` now looks there (`NESTED_MANIFESTS`),
so those cases are blocked on a missing ruby rather than filed as unsuited.

| # | case | repository | state | note |
|---|---|---|---|---|
| 1 | `rev-Homebrew_brew-0d40f48e` | Homebrew/brew | blocked | toolchain absent |
| 2 | `rev-clap-rs_clap-002d4421` | clap-rs/clap | blocked | toolchain absent |
| 3 | `rev-cli_cli-052d6588` | cli/cli | ran | exit 1 |
| 4 | `rev-django_django-0e444e84` | django/django | no runner detected | the detector does not know this layout |
| 5 | `rev-fastlane_fastlane-8a58765e` | fastlane/fastlane | blocked | toolchain absent |
| 6 | `rev-prometheus_prometheus-252031c8` | prometheus/prometheus | timed out | the suite did not finish in the cap |
| 7 | `rev-pytest-dev_pytest-00d9640a` | pytest-dev/pytest | no evidence yet | the pass has not reached this case |
| 8 | `rev-rails_rails-01001028` | rails/rails | blocked | toolchain absent |
| 9 | `rev-spring-projects_spring-boot-14703cba` | spring-projects/spring-boot | no runner detected | the detector does not know this layout |
| 10 | `rev-tokio-rs_tokio-56aaa43e` | tokio-rs/tokio | blocked | toolchain absent |
| 11 | `rev-vuejs_core-11ec51aa` | vuejs/core | blocked | toolchain absent |
| 12 | `rev-Homebrew_brew-2b60a99d` | Homebrew/brew | blocked | toolchain absent |
| 13 | `rev-clap-rs_clap-26bbe606` | clap-rs/clap | blocked | toolchain absent |
| 14 | `rev-cli_cli-2cefb9fa` | cli/cli | no evidence yet | the pass has not reached this case |
| 15 | `rev-django_django-173034b0` | django/django | no runner detected | the detector does not know this layout |
| 16 | `rev-fastlane_fastlane-97aa800a` | fastlane/fastlane | blocked | toolchain absent |
| 17 | `rev-prometheus_prometheus-2fbbfc3d` | prometheus/prometheus | timed out | the suite did not finish in the cap |
| 18 | `rev-pytest-dev_pytest-049eec84` | pytest-dev/pytest | ran | exit 1 |
| 19 | `rev-rails_rails-0e901308` | rails/rails | blocked | toolchain absent |
| 20 | `rev-spring-projects_spring-boot-156c0e1f` | spring-projects/spring-boot | no runner detected | the detector does not know this layout |
| 21 | `rev-tokio-rs_tokio-5c71268b` | tokio-rs/tokio | blocked | toolchain absent |
| 22 | `rev-vuejs_core-219d83bd` | vuejs/core | blocked | toolchain absent |
| 23 | `rev-Homebrew_brew-504dfa84` | Homebrew/brew | blocked | toolchain absent |
| 24 | `rev-clap-rs_clap-7a59dc3d` | clap-rs/clap | blocked | toolchain absent |
| 25 | `rev-cli_cli-f4382d13` | cli/cli | ran | exit 1 |
| 26 | `rev-django_django-280ca147` | django/django | no evidence yet | the pass has not reached this case |
| 27 | `rev-fastlane_fastlane-ac889875` | fastlane/fastlane | blocked | toolchain absent |
| 28 | `rev-prometheus_prometheus-5449af70` | prometheus/prometheus | timed out | the suite did not finish in the cap |
| 29 | `rev-pytest-dev_pytest-1eb2b45d` | pytest-dev/pytest | ran | exit 1 |
| 30 | `rev-rails_rails-154ee7b4` | rails/rails | blocked | toolchain absent |

What to do with them: `paper/SOPs.md` SOP-3 (labelling) and SOP-4 (fields). Two labels
per case, about fifteen minutes of a person's time.
