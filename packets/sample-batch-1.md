# Sample batch 1: the first thirty cases of the 147

Built by `paper/packet.py` from `sampling/sample.jsonl` (seed 20261220, drawn by
`sampling/sample.py` under SOP-1). Each folder holds the revert record, the diff, the
static checks, the suite evidence where it exists, and an empty `labels/`.

## Where the suite evidence stands

| state | packets | what it means |
|---|---|---|
| ran | 2 | the project's own runner executed; the exit code is in `logs/suite_at_bad.rc` |
| blocked | 8 | the runner is known but not installed here; the rc is 127 and the log names it |
| no runner detected | 20 | `paper/packet.py` does not know this project's layout, so nothing ran |
| no evidence yet | 0 | the suite pass has not reached this case |

Those are different facts and the packets keep them apart on purpose. A suite that ran
and failed is evidence about the change. A suite that could not run because the toolchain
is absent is evidence about this machine. A project whose runner the detector does not
recognise is a gap in the tool, and the fix is a line in `detect_suite` for that layout,
not a looser reading of the packet.

This machine has Go, node, Java 11 and make, and no cargo, ruby or maven. Homebrew's
Gemfile lives in `Library/Homebrew` rather than at the root, which is why it lands in the
third row and not the second.

| # | case | repository | language | state | note |
|---|---|---|---|---|---|
| 1 | `rev-Homebrew_brew-0d40f48e` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 2 | `rev-Homebrew_brew-2b60a99d` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 3 | `rev-Homebrew_brew-504dfa84` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 4 | `rev-Homebrew_brew-5280c6df` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 5 | `rev-Homebrew_brew-57b2660c` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 6 | `rev-Homebrew_brew-6b436309` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 7 | `rev-Homebrew_brew-6d5f6ce9` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 8 | `rev-Homebrew_brew-7ba0f34f` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 9 | `rev-Homebrew_brew-7bd5374d` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 10 | `rev-Homebrew_brew-84cb8a42` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 11 | `rev-Homebrew_brew-8cb5350d` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 12 | `rev-Homebrew_brew-93020904` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 13 | `rev-Homebrew_brew-9cb36f85` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 14 | `rev-Homebrew_brew-a4ebb96f` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 15 | `rev-Homebrew_brew-c42b6e2c` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 16 | `rev-Homebrew_brew-cdb9d0fb` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 17 | `rev-Homebrew_brew-de6fe2ed` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 18 | `rev-Homebrew_brew-e4e3b8ad` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 19 | `rev-Homebrew_brew-f68b6355` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 20 | `rev-Homebrew_brew-ffd6c1f5` | Homebrew/brew | Ruby | no runner detected | the detector does not know this layout |
| 21 | `rev-clap-rs_clap-002d4421` | clap-rs/clap | Rust | blocked | toolchain absent |
| 22 | `rev-clap-rs_clap-26bbe606` | clap-rs/clap | Rust | blocked | toolchain absent |
| 23 | `rev-clap-rs_clap-7a59dc3d` | clap-rs/clap | Rust | blocked | toolchain absent |
| 24 | `rev-clap-rs_clap-928ded9d` | clap-rs/clap | Rust | blocked | toolchain absent |
| 25 | `rev-clap-rs_clap-9753f68a` | clap-rs/clap | Rust | blocked | toolchain absent |
| 26 | `rev-clap-rs_clap-9ee7fa2b` | clap-rs/clap | Rust | blocked | toolchain absent |
| 27 | `rev-clap-rs_clap-e5fbdc9b` | clap-rs/clap | Rust | blocked | toolchain absent |
| 28 | `rev-clap-rs_clap-ecb28249` | clap-rs/clap | Rust | blocked | toolchain absent |
| 29 | `rev-cli_cli-052d6588` | cli/cli | Go | ran | exit 124 |
| 30 | `rev-cli_cli-2cefb9fa` | cli/cli | Go | ran | exit 124 |

What to do with them: `paper/SOPs.md` SOP-3 (labelling) and SOP-4 (fields). Two
labels per case, about fifteen minutes of a person's time.
