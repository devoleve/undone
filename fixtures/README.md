# fixtures

One JSON object per line. Every field is derived from git except `truth`, `tier` and
`catchable_by`, which are written once from the repository record before any scorer exists.

| field | meaning |
|---|---|
| `id` | stable id, `rev-<repo>-<revert sha8>` or `clean-<repo>-<sha8>` |
| `class` | `reverted_change` or `clean_change` |
| `contributor` | the person who added the fixture, named as they asked to be; `corpus/contributors.py` prints the list from this field |
| `repo` | `owner/name` |
| `url` | the commit on GitHub |
| `bad_sha`, `bad_date`, `bad_subject` | the change that was undone (reverts only) |
| `sha`, `date`, `subject` | the change (control set) |
| `revert_sha`, `revert_date`, `revert_subject` | the commit that undid it |
| `revert_reason` | verbatim lines from the revert body, trailers removed |
| `paths`, `bad_paths`, `src_paths` | files the change touched (`paths` on the control set) |
| `truth` | one line stating what is wrong, and where the record is |
| `repro` | commands that re-derive the evidence from a clone |
| `tier` | A (stated reason), B (no reason), C (housekeeping), D (control) |
| `catchable_by` | `suite_run`, `downstream_suite`, `static_check`, `none_not_a_defect`, `unknown`, `n/a` |
| `catchable_why` | the evidence for that classification |
| `catchable` | true when `catchable_by` is one of the three check kinds |

## Adding a fixture

1. Find a commit that was reverted and read the revert body. If it does not say
   `This reverts commit <sha>`, it is not a fixture.
2. Run `python3 corpus/verify.py` first, so you know the corpus is clean before you touch it.
3. Append the object. `truth` states what was wrong and where the record is. Do not
   describe the technique that should catch it; that belongs in `catchable_by`.
4. Set `tier` from the revert's own words, not from how wrong the change looks to you.
5. Set `catchable_by`. If nothing could have caught it, say `none_not_a_defect` and why.
6. Set `contributor` to the name you want printed. `python3 corpus/contributors.py` is the
   credits list, and it is generated from this field rather than kept by hand.
7. Run `python3 corpus/verify.py --lint` first (seconds, no clone) and then
   `python3 corpus/verify.py` against the clones. Both must pass.

The rule that makes the corpus worth anything: the truth line is written before the
scorer, and no scorer may edit it.
