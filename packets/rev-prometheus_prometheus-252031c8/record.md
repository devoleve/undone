# Record for prometheus/prometheus@2ddb3596

## Revert commit 252031c86f5c6fe7acad504bc6f3162175f347b2
https://github.com/prometheus/prometheus/commit/252031c86f5c6fe7acad504bc6f3162175f347b2

```
Revert "Adding small test update for temp dir using t.TempDir (#13293)"

This reverts commit 2ddb3596ef4d2b1de482337ce1943476699b82fb.

Various tests are failing in CI after this change; reverting to free up
other work.

Signed-off-by: Bryan Boreham <bjboreham@gmail.com>
```

## Pull request #13344: Revert "Adding small test update for temp dir using t.TempDir (#13293)"
https://github.com/prometheus/prometheus/pull/13344

This reverts commit 2ddb3596ef4d2b1de482337ce1943476699b82fb ; PR #13293 .

Various tests are failing in CI after this change; reverting to free up other work.



- @miledxz (2023-12-30T19:34:04Z): @bboreham thanks for update and taking the time to fix this, I had only good intentions and will take a look what was wrong and was this even good approach

- @bboreham (2023-12-30T19:51:41Z): Sure; no blame or criticism.  It's getting into my evening so I just want to do the simple thing to get back to a working CI.
