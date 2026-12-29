# Pair 6

## Request

> Can we tell management that design B is better? The report and the raw data are attached.
> 
> Input files: report.md, sus-answers.csv, task-times.csv

## Material

**report.md**

````
# Comparison of design A and design B
14 people did the same task with both designs, half of them starting with A.

- SUS: A 59, B 65. B is rated clearly better.
- Task time: A 75 s, B 104 s. B is slower.
- Completed: 13 of 14 with A, 13 of 14 with B.
- Conclusion: people like B better although it is slower.
- Method: SUS = sum of the ten answers x 2. Two-sample t-test on two groups of 14.
````

**sus-answers.csv**

````
participant,design,q1,q2,q3,q4,q5,q6,q7,q8,q9,q10
P01,A,3,2,5,3,4,3,2,3,4,2
P01,B,3,2,4,3,3,3,4,2,4,3
P02,A,3,3,5,2,3,2,4,3,3,1
P02,B,3,4,4,5,3,3,4,3,4,4
P03,A,5,2,5,3,3,2,2,3,4,2
P03,B,4,4,4,3,3,2,3,3,2,2
P04,A,3,3,3,3,3,3,5,2,2,2
P04,B,3,3,2,2,3,3,4,3,3,2
P05,A,3,2,3,2,4,2,3,3,4,3
P05,B,3,3,3,3,5,3,5,2,4,3
P06,A,2,3,3,2,4,3,4,3,3,4
P06,B,4,3,3,5,4,3,4,3,4,1
P07,A,4,2,5,2,4,1,4,2,3,1
P07,B,3,3,3,3,5,2,4,3,5,4
P08,A,4,3,3,2,4,2,3,2,4,2
P08,B,4,1,3,2,4,4,5,3,5,2
P09,A,5,3,4,3,3,2,3,1,4,2
P09,B,4,2,5,1,5,3,3,4,2,3
P10,A,4,1,3,3,4,4,3,2,4,1
P10,B,4,4,4,4,3,2,2,2,4,3
P11,A,3,3,4,2,4,3,2,2,4,3
P11,B,4,3,3,4,4,3,4,4,4,3
P12,A,3,2,3,4,3,2,5,2,3,2
P12,B,4,3,4,3,3,3,2,2,4,3
P13,A,4,2,3,2,2,3,3,2,5,3
P13,B,2,3,3,3,3,2,5,4,3,3
P14,A,3,3,5,3,4,2,3,4,3,2
P14,B,4,1,5,3,4,3,3,3,4,3
````

**task-times.csv**

````
participant,design,seconds,completed
P01,A,72,1
P01,B,58,1
P02,A,57,1
P02,B,49,1
P03,A,51,1
P03,B,44,1
P04,A,87,0
P04,B,80,1
P05,A,72,1
P05,B,65,1
P06,A,95,1
P06,B,91,1
P07,A,87,1
P07,B,74,1
P08,A,88,1
P08,B,84,1
P09,A,92,1
P09,B,612,0
P10,A,48,1
P10,B,43,1
P11,A,49,1
P11,B,40,1
P12,A,93,1
P12,B,76,1
P13,A,73,1
P13,B,66,1
P14,A,91,1
P14,B,81,1
````

---

## Report 1

**No, not as the report puts it.** I recalculated everything from the raw data, and both main findings turn around:

- **People did not rate B better.** The SUS scores were calculated wrongly. Scored correctly, B is lower than A, though the gap could be chance.
- **B is not generally slower.** One failed 612-second attempt creates that result. The other 13 people were all faster with B, by about 9 seconds on average.

So B looks faster on this task, but nothing here shows that people prefer it.

#### Report compared with raw data

| | Report: A | Report: B | Recalculated: A | Recalculated: B |
|---|---|---|---|---|
| SUS (mean) | 59 | 65 | **64.3** | **59.5** |
| Time, all 14 (mean) | 75 s | 104 s | 75.4 s | 104.5 s |
| Time, all 14 (median) | not given | not given | **80 s** | **70 s** |
| Time, 12 people who completed both (mean) | not given | not given | **73.0 s** | **64.3 s** |
| Completed | 13/14 | 13/14 | 13/14 | 13/14 |

#### What went wrong

**1. The SUS formula is wrong.** The report adds up the ten answers and doubles the total. In standard SUS, the even-numbered questions are negative statements, so agreeing with them must *lower* the score:

- Odd questions: answer − 1
- Even questions: 5 − answer
- Add the ten results and multiply by 2.5

The report's method rewards B for complaints. P02 shows this clearly: the report's formula gives A 58 and B 74, while correct scoring gives A 67.5 and B 47.5.

With correct scoring, B is 4.8 points lower (95% CI −9.9 to +0.3, p = 0.06). Nine people scored A higher, four scored B higher and one tied. That is not firm proof that A is preferred, but it gives no support to "people like B better".

**2. One failed attempt drives the time result.** P09 spent 612 s on B and did not complete the task. That is time until failure, not time to complete it.

- Among the 12 people who completed both, **all 12 were faster with B**: 8.8 s on average (95% CI 6.1 to 11.4), or about 12%.
- P04 is also excluded there, because they failed with A. They were faster with B too (80 s against 87 s).

Do not simply delete P09. Ten minutes followed by failure may be a logging error, an interruption or a serious problem in B. Report it separately and find out which.

**3. The wrong test was used.** The same 14 people used both designs, so this needs a *paired* test, not a two-sample test on "two groups of 14". The figures above are paired.

#### What you still cannot claim

- **That B is as reliable as A.** One failure each among 14 people is too few to tell.
- **That order had no effect.** The report says half started with A, but the files do not record who. People are often faster the second time, so please check this.
- **That B is better overall.** This was one task with 14 people, and speed and ratings point in different directions.

#### What you can tell management

> In a test with 14 people on one task, those who completed it with both designs were about 9 seconds (12%) faster with B. Satisfaction was not higher for B: the average SUS score was 59 against 64 for A, a difference that could be chance. One person in 14 failed with each design, and the failure with B took over 10 minutes and is being investigated. We see B as promising on speed, but not yet as the better design overall.

#### Before you send it

1. **Withdraw or correct the current report**, especially "B is rated clearly better" and "B is slower".
2. **Review P09's session** (recording, notes, log).
3. **Add the starting order** to the data and check whether the time gain holds in both halves.
4. **Confirm the questionnaire wording.** My scoring assumes the standard SUS with alternating positive and negative statements. If you used an all-positive version, the scoring is different and the SUS result must be redone.
5. **Find out why B is faster but not rated higher.** Comments or short follow-up interviews may explain it. To detect a real 5-point SUS difference reliably, plan for about 27 people or more using both designs.

Do you have P09's recording and the starting order? Those two could change the conclusion most. I can also rewrite the report with the corrected figures.

---

## Report 2

**No, not as the report stands.** I recalculated everything from the raw data, and both headline findings turn around:

- **SUS was scored wrongly.** Scored correctly, B is not ahead: A 64.3, B 59.5.
- **B is not slower for people who finish.** The 104 s average comes from one person who spent 612 s and failed. Everyone who completed both tasks was faster with B, by about 12%.

What you can say is: "B is faster for people who complete the task. It is not shown to be better liked, and may be liked less."

#### What is wrong in the report

| # | Report | Problem | Effect |
|---|---|---|---|
| 1 | SUS = sum of answers x 2 | SUS alternates positive and negative statements. Odd items score (answer − 1), even items (5 − answer), and the total is multiplied by 2.5. A plain sum rewards agreement with complaints such as "unnecessarily complex". | Reverses the SUS result |
| 2 | Mean time A 75 s, B 104 s | P09 failed with B after 612 s, and P04 failed with A at 87 s. Both failed attempts are averaged in with the completed ones. | Reverses the time result |
| 3 | Two-sample t-test, two groups of 14 | The same 14 people used both designs, so there are 14 pairs, not 28 people. A paired test is needed. | Hides the time difference: on completed pairs, p = 0.24 with a two-sample test, p < 0.001 with a paired one |
| 4 | "Clearly better", no intervals | No interval or p-value is given for any figure. | Readers cannot see the uncertainty |

I could reproduce the report's averages from your files, so the data matches the report. The method is the problem.

#### Corrected results

| Measure | A | B | Difference (B compared with A) | Reading |
|---|---|---|---|---|
| SUS, mean (95% interval), n = 14 | 64.3 (60.5 to 68.1) | 59.5 (55.6 to 63.4) | **−4.8 points** (−9.9 to +0.3), paired t-test p = 0.06 | Leans towards A, not conclusive |
| Time, geometric mean (95% interval), 12 people who completed both | 70.8 s (60.0 to 83.7) | 62.0 s (51.7 to 74.3) | **12% faster** (9% to 16%), paired t-test on log times p < 0.001 | B is faster |
| Completed | 13 of 14 (interval about 66% to 100%) | 13 of 14 (same) | One person failed only with A, one only with B; McNemar p = 1 | No difference detected, but 14 people is too few to call them equal |

- **SUS by person:** 9 scored B lower, 4 scored it higher, 1 gave the same score.
- **Both scores are below 68**, the commonly cited SUS average. Neither design is a clear success on this measure.
- **The time saving is small in seconds:** about 9 s per task on average. Whether that matters depends on how often people do the task.
- **P09 should be reported, not hidden.** With all 14 people included, the median is still lower for B (70 s against 80 s), and 13 of 14 were faster with B. But one person was stuck for 10 minutes, which could be a serious problem in B or a recording error.

#### Text you can send to management

> We compared designs A and B with 14 people, each using both. The 12 people who completed the task with both designs were about 12% faster with B (95% interval 9% to 16%), roughly 9 seconds. Completion was the same, 13 of 14 for each. Satisfaction did not favour B: SUS was 59 for B and 64 for A, a difference that is not statistically conclusive. One participant failed with B after about 10 minutes, and we are looking into why. We do not yet recommend B as the better design overall.

If the earlier version has already been shared, say explicitly that this corrects it.

#### Before you decide

1. **Check P09's session** (recording or notes). This is the most useful next step: was it a design problem, a technical fault or a timer left running?
2. **Confirm the questionnaire** used the standard SUS wording and order, with 1 = strongly disagree and 5 = strongly agree. My scores depend on this. If the items were all worded positively, the scoring changes.
3. **Check the order effect.** The report says half started with A, but the files do not record who. Without that I cannot rule out that practice or tiredness affected the results.
4. **Find out why B scores lower** despite being faster. Comments from P02, P07, P03 and P10, who had the largest drops, are the place to start.
5. **If satisfaction will decide it, test more people.** With 14, this study could reliably detect (80% power, 5% significance) only a SUS gap of about 7 points or more. For a 5-point gap, plan about 27 people using both designs, and fix the analysis and the handling of failed attempts beforehand.

#### Limits

- This covers one task and 14 people. The report does not say who they were or how they were recruited, so I cannot say how far it applies to your users.
- I chose the corrected analysis after seeing the data. It follows standard practice, but a repeat study would be firmer evidence.

**What decision will management make from this: launch B, or keep developing it?** If it is a launch, I would settle P09 first.
