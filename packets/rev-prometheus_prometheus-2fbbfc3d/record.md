# Record for prometheus/prometheus@50ef0dc9

## Revert commit 2fbbfc3da800d3b33c7f7b430e403f66b781b962
https://github.com/prometheus/prometheus/commit/2fbbfc3da800d3b33c7f7b430e403f66b781b962

```
Revert "Fix `MemPostings.Add` and `MemPostings.Get` data race (#15141)"

This reverts commit 50ef0dc954592666a13ff92ef20811f0127c3b49.

Memory allocation goes so high in Prombench that the system is unusable.

Signed-off-by: Bryan Boreham <bjboreham@gmail.com>
```

## Pull request #15316: Revert "Fix `MemPostings.Add` and `MemPostings.Get` data race (#15141)"
https://github.com/prometheus/prometheus/pull/15316

This reverts commit 50ef0dc954592666a13ff92ef20811f0127c3b49.

Memory allocation goes so high in Prombench that the system is unusable.

I believe the race that #15141 was fixing had existed for years, so maybe we can live with it till we find a better fix?


- @bboreham (2024-11-03T12:01:22Z): /prombench main


- @prombot (2024-11-03T12:01:24Z): ⏱️ Welcome to Prometheus Benchmarking Tool. ⏱️

**Compared versions:** [**`PR-15316`**](http://prombench.prometheus.io/15316/prometheus-pr) and [**`main`**](http://prombench.prometheus.io/15316/prometheus-release)

After successful deployment, the benchmarking results can be viewed at:

- [Prometheus Meta](http://prombench.prometheus.io/prometheus-meta/graph?g0.expr={namespace%3D"prombench-15316"}&g0.tab=1)
- [Prombench Dashboard](http://prombench.prometheus.io/grafana/d/7gmLoNDmz/prombench?orgId=1&var-pr-number=15316)
- [Grafana Explorer, Loki logs](http://prombench.prometheus.io/grafana/explore?orgId=1&left=["now-6h","now","loki-meta",{},{"mode":"Logs"},{"ui":[true,true,true,"none"]}])
- [Parca profiles (e.g. in-use memory)](http://prombench.prometheus.io/profiles?expression_a=memory%3Ainuse_space%3Abytes%3Aspace%3Abytes%7Bpr_number%3D%2215316%22%7D&time_selection_a=relative:minute|15)

**Other Commands:**
To stop benchmark: `/prombench cancel`
To restart benchmark: `/prombench restart main`


- @bboreham (2024-11-03T12:30:18Z): Going to rebase to fix the Node build errors.


- @bboreham (2024-11-03T14:50:48Z): /prombench cancel


- @prombot (2024-11-03T14:50:51Z): Benchmark cancel is in progress.


- @bboreham (2024-11-03T14:52:10Z): For the record, this the difference:
<img width="907" alt="image" src="https://github.com/user-attachments/assets/f3fed2d4-2abf-4de3-a756-ae2ecfdd7a9f">


- review by @aknuds1 [APPROVED]: Too bad it has to be reverted :( Thanks for figuring out the performance regression though.
