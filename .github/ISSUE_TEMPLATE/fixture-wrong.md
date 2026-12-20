---
name: A fixture is wrong
about: A fixture whose record does not match the repository it came from
labels: ["fixture"]
---

**Fixture id**

**What is wrong**

<!-- The revert body does not name the commit, the control has a revert in its history, the
truth line describes something else, or the tier and catchable_by labels disagree with the
revert's own words. -->

**The command that shows it**

```console
$ python3 corpus/show.py <id>
```

**Output**

A fixture is checkable rather than arguable: `python3 corpus/verify.py` re-derives every one
from its clone, so include what it says if you ran it.
