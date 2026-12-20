# Record for Homebrew/brew@e49cd331

## Revert commit f68b635513a9322a1d6fa9790b64d60f557a6368
https://github.com/Homebrew/brew/commit/f68b635513a9322a1d6fa9790b64d60f557a6368

```
Revert "Revert "Enable Sorbet by default for Homebrew developers and developer commands.""

Along with some fixes for failures in Homebrew/core. See discussion at #15368.

This reverts commit e49cd331dba71b1ced341f1838c7651ecff46a38.
```

## Pull request #15369: Revert "Revert "Enable Sorbet by default for Homebrew developers and developer commands.""
https://github.com/Homebrew/brew/pull/15369

Along with some fixes for failures in Homebrew/core. See discussion at #15368.

This reverts commit e49cd331dba71b1ced341f1838c7651ecff46a38.


- @MikeMcQuaid (2023-05-05T14:37:12Z): Thanks @carlocab!

- @chenrui333 (2023-05-05T16:15:13Z): there are couple of new run failures per this merge (I guess?)
- https://github.com/Homebrew/homebrew-core/actions/runs/4895155082/jobs/8740881050?pr=130257
- https://github.com/Homebrew/homebrew-core/actions/runs/4894945525/jobs/8740877896?pr=130256

## Issue #15368: Revert "Enable Sorbet by default for Homebrew developers and developer commands."
https://github.com/Homebrew/brew/pull/15368
state: closed

Reverts Homebrew/brew#15326

This is causing some breakage in homebrew-core:
https://github.com/Homebrew/homebrew-core/actions/runs/4892972572/jobs/8735383323?pr=130235
https://github.com/Homebrew/homebrew-core/actions/runs/4892972572/jobs/8735365498?pr=130235

Plus: https://github.com/Homebrew/brew/issues/15366

- @MikeMcQuaid (2023-05-05T12:35:15Z): @dawidd6 Can we make this revert more selective so disable the specific failing commands/configurations?

- @dawidd6 (2023-05-05T12:55:23Z): @MikeMcQuaid  I'm not sure, judging by the code `brew readall` should not have been affected by the Sorbet changes, yet looking at https://github.com/Homebrew/homebrew-core/actions/runs/4892972572/jobs/8735365498?pr=130235 proves otherwise :thinking:.

- @MikeMcQuaid (2023-05-05T13:20:59Z): @dawidd6 I think the issue here is `brew readall` was just being excluded from developer commands but would still be run with Sorbet if `HOMEBREW_DEVELOPER` was set (which is is in homebrew-core).

- @carlocab (2023-05-05T13:43:06Z): #15369
