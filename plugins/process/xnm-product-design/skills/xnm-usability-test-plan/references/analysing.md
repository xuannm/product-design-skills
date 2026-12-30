# Analysing and reporting a usability test

Read with `xnm-usability-test-plan` when the sessions are done.

Check the data first (missing sessions, device faults, tasks the moderator helped with) and report it before any result.

## Qualitative
1. List every observation per participant and task; merge observations that are the same problem.
2. For each problem: where it happens, what participants did and said, how many met it ("4 of 6"), and the likely cause.
3. Rate severity from three questions: how many met it, how badly it hurt (failed the task, lost time, mild irritation), and whether people recover once they have seen it. Use Critical / Major / Minor.
4. Report problems in order of severity, with a recommendation each, and what worked well. No percentages and no averages.

## Quantitative
1. Compute each measure per task with `xnm-ux-statistics` and its script: success rate and its confidence interval, time as a geometric mean or median with its interval, ratings as a mean with its interval.
2. Compare with the criteria written in the plan. A task passes only when the interval, not just the point estimate, clears the threshold; otherwise the result is "not shown".
3. Charts: success and time per task with the interval and the threshold line.
4. Explain numbers with observations where they exist, without mixing in the qualitative sample.

## Both
- Tie the results back to the audit findings: confirmed, not confirmed, or new; update severity.
- State the limits: who was tested and who was not, the setting, what the prototype could not show.
- Never state that a design "meets" a standard when the method, the number of participants or the conditions do not follow that standard's procedure; write "indicative result".

## Report
```
# Usability test – <feature> – <date> – Mode: <qualitative | quantitative>
## Decision this supports · What was tested · Who took part (groups, n)
## Data quality
## Qualitative: Problems | # | Severity | Task and screen | What happened | Met by (n of N) | Quote | Recommendation |
## Quantitative: Results per task | Task | n | Success (rate, interval) | Time (estimate, interval) | Rating | Criterion | Verdict |
## What worked well
## Limits of this study
## Next step (fix and retest, or measure with a larger sample)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
