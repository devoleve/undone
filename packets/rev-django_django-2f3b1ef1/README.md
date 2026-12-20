# Packet rev-django_django-2f3b1ef1

Everything mechanical is done. Your job is two labels, about fifteen minutes.

Read in this order:

1. `record.md` the revert message, its pull request, and any issue it names
2. `diff.stat.txt` and `diff.patch` what the change did
3. `logs/suite_at_bad.rc` and `logs/suite_at_parent.rc` the suite at the reverted commit and at its parent
4. `logs/suite_at_bad.log` the first failing test, if the suite failed
5. `logs/static.log` the project's own static checks
6. `case.json` the commands and exit codes behind all of it

Then write:

- `labels/stated.jsonl`: the reason the project gives, S1 to S10, quoted verbatim, from `record.md` only
- `labels/verified.jsonl`: what the evidence shows, V1 to V9, with `evidence_paths` naming the files above

Do not open `labels/verified.jsonl` while writing `labels/stated.jsonl`.

Where the packet is thin, say so in `evidence_notes` rather than guessing.
**Environment warning:** project requires >= 3.12, this machine has 3.10.12; the suite may not run. If the suite could not run, record `catchable_by: none` only if nothing else could have caught it, and say what was blocked.

Then run:

    python3 paper/verify_labels.py packets/rev-django_django-2f3b1ef1/labels/*.jsonl

> **The suite pass has not run for this packet yet.** `logs/suite_*` does not exist, so
> step 3 and step 4 of the list above have nothing to read. The evidence that is here is
> the revert record, the diff and the static checks. A packet whose suite did not run is
> still a packet, as long as it says so; this line is that statement.
