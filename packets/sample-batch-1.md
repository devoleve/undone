# Sample batch 1: the first thirty cases of the 147

Built by `paper/packet.py` from `sampling/sample.jsonl` (seed 20261220, drawn by
`sampling/sample.py` under SOP-1). Each folder holds the revert record, the diff, the
static checks, the suite evidence where it could be produced, and an empty `labels/`.

## Where the suite evidence stands

| | |
|---|---|
| packets | 30 |
| with a suite result recorded | 10 |
| of those, blocked because the toolchain is absent here | 8 |

`paper/packet.py` now detects the project's own runner for Go (`go.mod`), Rust
(`Cargo.toml`), Java (`pom.xml`, `gradlew`), Ruby (`Gemfile`) and npm, in that order,
before falling back to Python or a Makefile. When the runner is not installed in the
sandbox, the packet records `suite_at_bad.rc` = 127 and the log says which toolchain is
missing, rather than reporting a suite that never ran.

This machine has Go, node, Java 11 and make; it has no cargo, no ruby and no maven, so
the Rust, Ruby and Spring Boot cases are blocked by the environment and the Go, npm and
plain-Java ones can be run. That split is a fact about the sandbox, not about the cases,
and it is why the remaining suite work belongs on a machine with the toolchains.

| # | case | repository | language | suite | note |
|---|---|---|---|---|---|
| 1 | `rev-Homebrew_brew-0d40f48e` | Homebrew/brew | Ruby | no suite evidence |  |
| 2 | `rev-Homebrew_brew-2b60a99d` | Homebrew/brew | Ruby | no suite evidence |  |
| 3 | `rev-Homebrew_brew-504dfa84` | Homebrew/brew | Ruby | no suite evidence |  |
| 4 | `rev-Homebrew_brew-5280c6df` | Homebrew/brew | Ruby | no suite evidence |  |
| 5 | `rev-Homebrew_brew-57b2660c` | Homebrew/brew | Ruby | no suite evidence |  |
| 6 | `rev-Homebrew_brew-6b436309` | Homebrew/brew | Ruby | no suite evidence |  |
| 7 | `rev-Homebrew_brew-6d5f6ce9` | Homebrew/brew | Ruby | no suite evidence |  |
| 8 | `rev-Homebrew_brew-7ba0f34f` | Homebrew/brew | Ruby | no suite evidence |  |
| 9 | `rev-Homebrew_brew-7bd5374d` | Homebrew/brew | Ruby | no suite evidence |  |
| 10 | `rev-Homebrew_brew-84cb8a42` | Homebrew/brew | Ruby | no suite evidence |  |
| 11 | `rev-Homebrew_brew-8cb5350d` | Homebrew/brew | Ruby | no suite evidence |  |
| 12 | `rev-Homebrew_brew-93020904` | Homebrew/brew | Ruby | no suite evidence |  |
| 13 | `rev-Homebrew_brew-9cb36f85` | Homebrew/brew | Ruby | no suite evidence |  |
| 14 | `rev-Homebrew_brew-a4ebb96f` | Homebrew/brew | Ruby | no suite evidence |  |
| 15 | `rev-Homebrew_brew-c42b6e2c` | Homebrew/brew | Ruby | no suite evidence |  |
| 16 | `rev-Homebrew_brew-cdb9d0fb` | Homebrew/brew | Ruby | no suite evidence |  |
| 17 | `rev-Homebrew_brew-de6fe2ed` | Homebrew/brew | Ruby | no suite evidence |  |
| 18 | `rev-Homebrew_brew-e4e3b8ad` | Homebrew/brew | Ruby | no suite evidence |  |
| 19 | `rev-Homebrew_brew-f68b6355` | Homebrew/brew | Ruby | no suite evidence |  |
| 20 | `rev-Homebrew_brew-ffd6c1f5` | Homebrew/brew | Ruby | no suite evidence |  |
| 21 | `rev-clap-rs_clap-002d4421` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 22 | `rev-clap-rs_clap-26bbe606` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 23 | `rev-clap-rs_clap-7a59dc3d` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 24 | `rev-clap-rs_clap-928ded9d` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 25 | `rev-clap-rs_clap-9753f68a` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 26 | `rev-clap-rs_clap-9ee7fa2b` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 27 | `rev-clap-rs_clap-e5fbdc9b` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 28 | `rev-clap-rs_clap-ecb28249` | clap-rs/clap | Rust | rc=127 | the toolchain for this project is not installed here: cargo |
| 29 | `rev-cli_cli-052d6588` | cli/cli | Go | rc=124 | timed out after 80s |
| 30 | `rev-cli_cli-2cefb9fa` | cli/cli | Go | rc=124 | timed out after 80s |

What to do with them: `paper/SOPs.md` SOP-3 (labelling) and SOP-4 (fields). Two
labels per case, about fifteen minutes of a person's time.
