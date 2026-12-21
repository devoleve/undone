# Blind review of the corpus by a real model

One model, one prompt, no tuning, two runs. `results/blind_run.py` is the harness: it builds
each diff from the clone with `git show <sha>` (a commit pointer, not a stored diff), sends
the prompt, and appends the verdict to a state file so a run that stops early resumes where
it left off. The revert line and the class label are withheld from the prompt; the harness
only learns them at scoring time, from `fixtures/`.

Model `openai/gpt-oss-120b` on Groq, temperature 0, `max_tokens` 300, `reasoning_effort`
low, diffs capped at 3000 characters. Same settings in both runs. The second run repeated
nothing from the first.

## The two runs, side by side

| | run 1 | run 2 | both |
|---|---|---|---|
| fixtures reviewed | 60 | 61 | 121 of 122 |
| reverted changes covered | 29 of 68 | 38 of 68 | 67 of 68 |
| clean changes covered | 31 of 54 | 23 of 54 | 54 of 54 |
| catches (flagged / judged) | 9 of 28, 32.1% | 12 of 36, 33.3% | 21 of 64, 32.8% |
| false alarms on clean changes | 10 of 31, 32.3% | 8 of 23, 34.8% | 18 of 54, 33.3% |
| precision | 9 of 19, 47.4% | 12 of 20, 60.0% | 21 of 39, 53.8% |
| base rate in the reviewed set | 29 of 60, 48.3% | 39 of 60, 65.0% | 67 of 121, 55.4% |

Coverage travels with every rate above because the denominator is not the corpus. Run 1 saw
29 of the 68 reverted changes; run 2 saw the other 38 plus the rest of the clean set. A rate
over 21 of 64 is a rate over the changes this run actually read.

One fixture could not be reviewed: `rev-EleutherAI_lm-evaluation-harness-29ea6832`. Its
commit is not fetchable from the remote, so no diff exists to send.

## What the numbers say

With 95% Wilson intervals on the full set:

| | rate | 95% interval |
|---|---|---|
| catches | 32.8% | 22.6 to 45.0% |
| false alarms on clean changes | 33.3% | 22.2 to 46.6% |
| precision | 53.8% | 38.6 to 68.4% |
| base rate | 55.4% | 46.5 to 63.9% |

Three readings, in order of how firmly the data supports them.

1. The model does not separate reverted changes from clean ones at this sample. Its catch
   rate and its false-alarm rate are the same number to within a point (32.8% against 33.3%,
   two-proportion z = -0.06, p = 0.95). Whatever it is responding to, it is not the property
   the corpus labels.

2. Its precision is no better than flagging everything. 53.8% against a base rate of 55.4%
   means a reviewer that answered FLAG to every change, with no reading at all, would have
   scored higher precision at full recall (z = -0.17, p = 0.87). That is the number that
   matters for anyone thinking of putting this in a pipeline: on this corpus the model is
   not a filter.

3. The sample cannot see a small effect. At 64 reverted and 54 clean changes the smallest
   difference detectable at 80% power is about 26 percentage points. So the corpus rules out
   a strong detector and cannot rule out a weak one: a model that catches, say, eight points
   more than it false-alarms would look exactly like this. Detecting a ten-point effect needs
   roughly 400 changes per arm.

## What the corpus can and cannot support

It can support: a statement that a general-purpose model, asked to stop wrong changes with
this prompt, flagged a third of the changes that were later reverted and a third of the
changes that were not. That is a measurement of one model on one prompt over 121 changes,
and it is reproducible from `results/blind_run.py` and the two verdict files.

It cannot support: a claim about review quality in general, about any other model, or about
any other prompt. It also cannot support the reading that the model "found real defects" in
the changes it flagged: with precision at the base rate, the flags are not evidence of
anything the corpus labels.

Two limits worth printing beside the numbers rather than in a footnote.

- A revert is a proxy for a defect. Maintainers revert for regressions, for intent, for
  timing, and sometimes for reasons that have nothing to do with the code being wrong. A
  reviewer that passes a reverted change may be right about the code and wrong about the
  maintainer's judgement.
- 28 of the 121 diffs (23.1%) were longer than the 3000-character cap and were cut. The
  median diff is 593 characters, so most changes were read whole, but the largest were not.
  A model that never saw the rest of a large change is not being asked the same question as
  a reviewer who did.

## Reproducing

    export GROQ_API_KEY=...            # a free-tier key, read from the environment
    UNDONE_REPO=/path/to/undone python3 results/blind_run.py --rest
    UNDONE_REPO=/path/to/undone python3 results/blind_run.py --score

The free tier allows 10 requests a minute. The harness waits out the window the response
names and carries on; it never changes the prompt between runs.
