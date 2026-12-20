# Sample batch 1: the first thirty cases

Built by `paper/packet.py` from `sampling/sample.jsonl` (seed 20261220). Each folder is
one case a labeller can open and work through: the revert record, the diff, the static
checks, and an empty `labels/` for the two labels.

**The suite pass has not been run for these thirty.** Every packet says so in its own
README. The suite at the reverted commit and at its parent is the next pass; it is slow
and it blocks on old commits, which is why it is a separate job from building the
packets.

| # | case | repository | language |
|---|---|---|---|
| 1 | `rev-clap-rs_clap-002d4421` | clap-rs/clap | Rust |
| 2 | `rev-clap-rs_clap-26bbe606` | clap-rs/clap | Rust |
| 3 | `rev-clap-rs_clap-7a59dc3d` | clap-rs/clap | Rust |
| 4 | `rev-clap-rs_clap-928ded9d` | clap-rs/clap | Rust |
| 5 | `rev-clap-rs_clap-9753f68a` | clap-rs/clap | Rust |
| 6 | `rev-clap-rs_clap-9ee7fa2b` | clap-rs/clap | Rust |
| 7 | `rev-clap-rs_clap-e5fbdc9b` | clap-rs/clap | Rust |
| 8 | `rev-clap-rs_clap-ecb28249` | clap-rs/clap | Rust |
| 9 | `rev-cli_cli-052d6588` | cli/cli | Go |
| 10 | `rev-cli_cli-2cefb9fa` | cli/cli | Go |
| 11 | `rev-cli_cli-f4382d13` | cli/cli | Go |
| 12 | `rev-django_django-01399fa0` | django/django | Python |
| 13 | `rev-django_django-0e489c19` | django/django | Python |
| 14 | `rev-django_django-280ca147` | django/django | Python |
| 15 | `rev-django_django-2f3b1ef1` | django/django | Python |
| 16 | `rev-django_django-3a932558` | django/django | Python |
| 17 | `rev-django_django-3dac3271` | django/django | Python |
| 18 | `rev-django_django-59ef6559` | django/django | Python |
| 19 | `rev-django_django-5cc81cd9` | django/django | Python |
| 20 | `rev-django_django-5d74853e` | django/django | Python |
| 21 | `rev-django_django-6d11bb10` | django/django | Python |
| 22 | `rev-django_django-6e4c6281` | django/django | Python |
| 23 | `rev-django_django-8121860b` | django/django | Python |
| 24 | `rev-django_django-886bb9d8` | django/django | Python |
| 25 | `rev-django_django-92c49d6f` | django/django | Python |
| 26 | `rev-django_django-944e66cb` | django/django | Python |
| 27 | `rev-django_django-ba9ced3e` | django/django | Python |
| 28 | `rev-django_django-d569c1dc` | django/django | Python |
| 29 | `rev-django_django-f0ad6416` | django/django | Python |
| 30 | `rev-django_django-f2a725fb` | django/django | Python |

What to do with them: `paper/SOPs.md` SOP-3 (labelling) and SOP-4 (fields). Two labels
per case, about fifteen minutes of a person's time once the suite evidence exists.
