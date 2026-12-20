# Sample batch 1: the first thirty cases of the 147

Built by `paper/packet.py` from `sampling/sample.jsonl` (seed 20261220, drawn by
`sampling/sample.py` under SOP-1). Each folder is one case a labeller can open and work
through: the revert record, the diff, the static checks, and an empty `labels/` for the
two labels.

**The suite pass has not been run for these thirty.** Every packet says so in its own
README, because a packet that hides a missing suite is worse than one that admits it.
The suite at the reverted commit and at its parent is the next pass: it is slow, it
blocks on old commits, and it belongs in its own job.

| # | case | repository | language |
|---|---|---|---|
| 1 | `rev-Homebrew_brew-0d40f48e` | Homebrew/brew | Ruby |
| 2 | `rev-Homebrew_brew-2b60a99d` | Homebrew/brew | Ruby |
| 3 | `rev-Homebrew_brew-504dfa84` | Homebrew/brew | Ruby |
| 4 | `rev-Homebrew_brew-5280c6df` | Homebrew/brew | Ruby |
| 5 | `rev-Homebrew_brew-57b2660c` | Homebrew/brew | Ruby |
| 6 | `rev-Homebrew_brew-6b436309` | Homebrew/brew | Ruby |
| 7 | `rev-Homebrew_brew-6d5f6ce9` | Homebrew/brew | Ruby |
| 8 | `rev-Homebrew_brew-7ba0f34f` | Homebrew/brew | Ruby |
| 9 | `rev-Homebrew_brew-7bd5374d` | Homebrew/brew | Ruby |
| 10 | `rev-Homebrew_brew-84cb8a42` | Homebrew/brew | Ruby |
| 11 | `rev-Homebrew_brew-8cb5350d` | Homebrew/brew | Ruby |
| 12 | `rev-Homebrew_brew-93020904` | Homebrew/brew | Ruby |
| 13 | `rev-Homebrew_brew-9cb36f85` | Homebrew/brew | Ruby |
| 14 | `rev-Homebrew_brew-a4ebb96f` | Homebrew/brew | Ruby |
| 15 | `rev-Homebrew_brew-c42b6e2c` | Homebrew/brew | Ruby |
| 16 | `rev-Homebrew_brew-cdb9d0fb` | Homebrew/brew | Ruby |
| 17 | `rev-Homebrew_brew-de6fe2ed` | Homebrew/brew | Ruby |
| 18 | `rev-Homebrew_brew-e4e3b8ad` | Homebrew/brew | Ruby |
| 19 | `rev-Homebrew_brew-f68b6355` | Homebrew/brew | Ruby |
| 20 | `rev-Homebrew_brew-ffd6c1f5` | Homebrew/brew | Ruby |
| 21 | `rev-clap-rs_clap-002d4421` | clap-rs/clap | Rust |
| 22 | `rev-clap-rs_clap-26bbe606` | clap-rs/clap | Rust |
| 23 | `rev-clap-rs_clap-7a59dc3d` | clap-rs/clap | Rust |
| 24 | `rev-clap-rs_clap-928ded9d` | clap-rs/clap | Rust |
| 25 | `rev-clap-rs_clap-9753f68a` | clap-rs/clap | Rust |
| 26 | `rev-clap-rs_clap-9ee7fa2b` | clap-rs/clap | Rust |
| 27 | `rev-clap-rs_clap-e5fbdc9b` | clap-rs/clap | Rust |
| 28 | `rev-clap-rs_clap-ecb28249` | clap-rs/clap | Rust |
| 29 | `rev-cli_cli-052d6588` | cli/cli | Go |
| 30 | `rev-cli_cli-2cefb9fa` | cli/cli | Go |

What to do with them: `paper/SOPs.md` SOP-3 (labelling) and SOP-4 (fields). Two
labels per case, about fifteen minutes of a person's time once the suite evidence
exists.
