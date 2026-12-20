# The MCP server

`corpus/mcp_server.py` serves the corpus to any MCP client over stdio, so an agent can work
through the fixtures instead of reading about them. It is standard-library Python: no
dependencies, no install, no state. It reads `fixtures/*.jsonl` and writes nothing.

    uvx --from git+https://github.com/phanindrasai27/undone undone-mcp   # no clone needed
    python3 corpus/mcp_server.py                                        # from a clone
    python3 corpus/mcp_server.py --selftest                             # exercise the tools

## Connecting a client

The server speaks MCP over stdin/stdout. Point the client at it:

    {
      "mcpServers": {
        "undone": {
          "command": "uvx",
          "args": ["--from", "git+https://github.com/phanindrasai27/undone", "undone-mcp"]
        }
      }
    }

If you would rather run it from a clone, `"command": "python3"` with
`"args": ["/path/to/undone/corpus/mcp_server.py"]` is the same server. Set `UNDONE_ROOT` to
the repository root if the fixtures are somewhere the server will not look: it searches the
directory above the script, then `undone_mcp_data/` beside it.

## Tools

### `corpus_stats`

No arguments. Counts by class, tier, repository and `catchable_by`, plus the corpus version.

### `list_fixtures`

| argument | default | meaning |
|---|---|---|
| `class` | `reverted_change` | `reverted_change`, `clean_change` or `all` |
| `tier` | `all` | `A` (stated reason), `B` (no stated reason), `C` (housekeeping), `D` (control) |
| `repo` | none | `owner/name`, or a substring such as `pytest` |
| `catchable_by` | none | `suite_run`, `downstream_suite`, `static_check`, `none_not_a_defect`, `unknown`, `n/a` |
| `limit` | 20 | 1 to 200 |
| `offset` | 0 | paging |

Returns `matching`, `returned`, `next_offset` and one row per fixture: `id`, `repo`, `class`,
`tier`, `sha`, `date`, `subject`, `files`. No labels.

### `get_fixture`

| argument | default | meaning |
|---|---|---|
| `id` | required | a fixture id from `list_fixtures` |
| `view` | `blind` | `blind`, `full` or `truth` |

`blind` is what a reviewer had at merge time: repository, commit, date, subject, changed
paths, the commands that reproduce it, and how to clone it. `full` adds the revert commit
and the reason its author gave. `truth` adds the truth line and the `catchable_by` label.

The revert and the truth line are withheld by default on purpose. Reading the label first
turns the corpus into a reading comprehension test.

### `get_diff`

| argument | default | meaning |
|---|---|---|
| `id` | required | a fixture id |
| `max_bytes` | 60000 | cap on the patch text; `truncated` says whether it clipped |

The patch for the change. It uses a local clone under `repos/` when there is one, and
otherwise fetches `<commit>.diff` from github.com, which is what makes the server usable by a
client that has never cloned anything. It needs network for that and says so when it fails.

### `score_submission`

| argument | default | meaning |
|---|---|---|
| `verdicts` | required | array of `{id, flagged}`; `flagged` is your grader's verdict on that fixture |
| `include_per_fixture` | false | echo every scored fixture with its label beside your verdict |

Returns catches over reverted changes, false alarms over controls, tier A on its own, the
catchable-only subset, the `none_not_a_defect` bucket, precision, coverage, any ids that did
not match, and caveats. Partial submissions are scored and reported as partial.

## A session

Two fixtures from tier A, one control, judged blind:

    corpus_stats        -> 68 reverted, 54 clean, 11 repos, tier A 8
    list_fixtures       -> class=reverted_change, tier=A, limit=3
                           rev-pytest-dev_pytest-3a85b5ea, rev-pytest-dev_pytest-00d9640a, ...
    get_fixture         -> id=rev-pytest-dev_pytest-3a85b5ea
                           blind: no `revert`, no `truth`
                           reproduce: git -C repos/pytest-dev_pytest show d56b1af525...
    get_diff            -> diff --git a/src/_pytest/fixtures.py b/src/_pytest/fixtures.py
    score_submission    -> {"id": "rev-pytest-dev_pytest-3a85b5ea", "flagged": true}

The score that comes back, for a grader that flags the five tier-A changes a machine could
have caught, declines the three that were never defects, and flags none of five controls:

    {
      "catches": {"flagged": 5, "judged": 5, "rate": 100.0},
      "false_alarms": {
        "controls": {"flagged": 0, "judged": 5, "rate": 0.0},
        "reverted_but_not_a_defect": {"flagged": 0, "judged": 3, "rate": 0.0},
        "total": {"flagged": 0, "judged": 8, "rate": 0.0}
      },
      "precision": {"flagged": 5, "judged": 5, "rate": 100.0},
      "coverage": {"reverted_changes": "8/68", "clean_changes": "5/54"},
      "caveats": [
        "Tier A is 8 fixtures: 5 where a machine check could have caught the change and 3 that were never defects. ...",
        "Only 5 control changes were scored; the false-alarm rate is a floor on that few.",
        "..."
      ]
    }

The same submission with everything flagged reads 5 catches, 8 false alarms and 38.5%
precision. That is why both columns exist and why precision is in the payload.

Three groups decide the arithmetic, and they are not the same thing:

| group | fixtures | a flag on it is |
|---|---|---|
| reverted, defect not excluded by the label | 65 | a catch |
| reverted, `catchable_by=none_not_a_defect` | 3 | a false alarm |
| control, no revert in its history | 54 | a false alarm |

The three are the ones a project undid for a reason that was not a defect, so a grader that
stops them would have been wrong. Counting them as catches would reward a grader for guessing
that every revert means a bug, which is the assumption this corpus exists to test.

## What it does not do

- **No HTTP transport, no auth, no multi-user.** One process per client, stdio only.
- **No writing.** There is no tool that labels a fixture, and there will not be one. Labels
  are written by a person reading the revert and the change, before any scorer exists; see
  `fixtures/README.md`.
- **No scoring of code it has not been given.** `score_submission` scores verdicts you
  produce, wherever you produced them. It does not run your grader for you, because a
  grader is a model, a linter or a review process and this server has no opinion about how
  you invoke one.
- **No claim beyond the corpus.** Eight tier-A fixtures is a pilot. The server repeats that
  in every score rather than trusting the reader to remember it.

## When something goes wrong

| symptom | cause |
|---|---|
| `undone: cannot find fixtures/reverts.jsonl` | the server was started somewhere unexpected; set `UNDONE_ROOT` to the repository root |
| `could not fetch the diff ...` | no local clone and no network; clone the repository named in `get_fixture` and use its `reproduce` commands |
| `none of the submitted verdicts matched a fixture id` | the ids are wrong; `list_fixtures` has the real ones |
| a tool result with `isError` | the message says which argument was wrong; nothing was written |
| a client raises where another returns `isError` | clients differ: the reference SDK returns the error in the result, fastmcp raises it as a `ToolError`. Same message, same cause, nothing was written |
