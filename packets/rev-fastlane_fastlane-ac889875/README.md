# Packet rev-fastlane_fastlane-ac889875

Everything mechanical is done. Your job is two labels, about fifteen minutes.

Read in this order:

1. `record.md` the revert message, its pull request, and any issue it names
2. `diff.stat.txt` what the change touched, then the diff itself from git:
   `git -C <clone> show 066fb0bda923` (see Reproduce below; the packet does not store the diff)
3. `logs/suite_at_bad.rc` and `logs/suite_at_parent.rc` the suite at the reverted commit and at its parent
4. `logs/suite_at_bad.log` the first failing test, if the suite failed
5. `logs/static.log` the project's own static checks
6. `case.json` the commands and exit codes behind all of it

Then write:

- `labels/stated.jsonl`: the reason the project gives, S1 to S10, quoted verbatim, from `record.md` only
- `labels/verified.jsonl`: what the evidence shows, V1 to V9, with `evidence_paths` naming the files above

Do not open `labels/verified.jsonl` while writing `labels/stated.jsonl`.

Where the packet is thin, say so in `evidence_notes` rather than guessing.


Then run:

    python3 paper/verify_labels.py packets/rev-fastlane_fastlane-ac889875/labels/*.jsonl

## Reproduce

The packet stores pointers, not other projects' code. The diff and the revert body come from
the repository:

    git clone https://github.com/fastlane/fastlane <clone>
    git -C <clone> show 066fb0bda92365f1eea47e4583e0c75efc231b68
    git -C <clone> show -s --format=%B ac889875e86955611ca7156719c3544175cbc171

`case.json` records the tree and head these commands were run at.
