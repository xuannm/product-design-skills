**No, not as the report stands.** I recalculated everything from the raw data, and both headline findings turn around:

- **SUS was scored wrongly.** Scored correctly, B is not ahead: A 64.3, B 59.5.
- **B is not slower for people who finish.** The 104 s average comes from one person who spent 612 s and failed. Everyone who completed both tasks was faster with B, by about 12%.

What you can say is: "B is faster for people who complete the task. It is not shown to be better liked, and may be liked less."

## What is wrong in the report

| # | Report | Problem | Effect |
|---|---|---|---|
| 1 | SUS = sum of answers x 2 | SUS alternates positive and negative statements. Odd items score (answer − 1), even items (5 − answer), and the total is multiplied by 2.5. A plain sum rewards agreement with complaints such as "unnecessarily complex". | Reverses the SUS result |
| 2 | Mean time A 75 s, B 104 s | P09 failed with B after 612 s, and P04 failed with A at 87 s. Both failed attempts are averaged in with the completed ones. | Reverses the time result |
| 3 | Two-sample t-test, two groups of 14 | The same 14 people used both designs, so there are 14 pairs, not 28 people. A paired test is needed. | Hides the time difference: on completed pairs, p = 0.24 with a two-sample test, p < 0.001 with a paired one |
| 4 | "Clearly better", no intervals | No interval or p-value is given for any figure. | Readers cannot see the uncertainty |

I could reproduce the report's averages from your files, so the data matches the report. The method is the problem.

## Corrected results

| Measure | A | B | Difference (B compared with A) | Reading |
|---|---|---|---|---|
| SUS, mean (95% interval), n = 14 | 64.3 (60.5 to 68.1) | 59.5 (55.6 to 63.4) | **−4.8 points** (−9.9 to +0.3), paired t-test p = 0.06 | Leans towards A, not conclusive |
| Time, geometric mean (95% interval), 12 people who completed both | 70.8 s (60.0 to 83.7) | 62.0 s (51.7 to 74.3) | **12% faster** (9% to 16%), paired t-test on log times p < 0.001 | B is faster |
| Completed | 13 of 14 (interval about 66% to 100%) | 13 of 14 (same) | One person failed only with A, one only with B; McNemar p = 1 | No difference detected, but 14 people is too few to call them equal |

- **SUS by person:** 9 scored B lower, 4 scored it higher, 1 gave the same score.
- **Both scores are below 68**, the commonly cited SUS average. Neither design is a clear success on this measure.
- **The time saving is small in seconds:** about 9 s per task on average. Whether that matters depends on how often people do the task.
- **P09 should be reported, not hidden.** With all 14 people included, the median is still lower for B (70 s against 80 s), and 13 of 14 were faster with B. But one person was stuck for 10 minutes, which could be a serious problem in B or a recording error.

## Text you can send to management

> We compared designs A and B with 14 people, each using both. The 12 people who completed the task with both designs were about 12% faster with B (95% interval 9% to 16%), roughly 9 seconds. Completion was the same, 13 of 14 for each. Satisfaction did not favour B: SUS was 59 for B and 64 for A, a difference that is not statistically conclusive. One participant failed with B after about 10 minutes, and we are looking into why. We do not yet recommend B as the better design overall.

If the earlier version has already been shared, say explicitly that this corrects it.

## Before you decide

1. **Check P09's session** (recording or notes). This is the most useful next step: was it a design problem, a technical fault or a timer left running?
2. **Confirm the questionnaire** used the standard SUS wording and order, with 1 = strongly disagree and 5 = strongly agree. My scores depend on this. If the items were all worded positively, the scoring changes.
3. **Check the order effect.** The report says half started with A, but the files do not record who. Without that I cannot rule out that practice or tiredness affected the results.
4. **Find out why B scores lower** despite being faster. Comments from P02, P07, P03 and P10, who had the largest drops, are the place to start.
5. **If satisfaction will decide it, test more people.** With 14, this study could reliably detect (80% power, 5% significance) only a SUS gap of about 7 points or more. For a 5-point gap, plan about 27 people using both designs, and fix the analysis and the handling of failed attempts beforehand.

## Limits

- This covers one task and 14 people. The report does not say who they were or how they were recruited, so I cannot say how far it applies to your users.
- I chose the corrected analysis after seeing the data. It follows standard practice, but a repeat study would be firmer evidence.
- I applied no industry-specific rules. If the product is in health or finance, for example, a specialist should judge how serious the failed attempts are.

**What decision will management make from this: launch B, or keep developing it?** If it is a launch, I would settle P09 first.
