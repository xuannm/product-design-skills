**No, not from this study.** Both main findings in the report are wrong, and each points the wrong way. I recalculated them from the raw data:

| | Report says | Raw data says |
|---|---|---|
| Satisfaction (SUS) | B better: 65 against 59 | **B scores lower: 59.5 against A 64.3.** The gap is not statistically significant |
| Task time | B slower: 104 s against 75 s | **B was faster for 13 of 14 people**, by about 12% among those who completed both. One failed 612 s attempt creates the "slower" average |
| Completion | 13 of 14 each | Correct, but it does not show that the designs are equal |

So "people like B better although it is slower" should not go to management. The data leans towards the opposite: B is faster, and people may like it a little less.

## What went wrong in the report

**1. The SUS formula is wrong.** The report adds all ten answers and doubles the sum. In the standard SUS, the even-numbered questions are negative statements ("unnecessarily complex"), so agreeing with them must lower the score. The correct formula is:

> ((sum of odd answers − 5) + (25 − sum of even answers)) × 2.5

With B, people agreed more with the negative statements (their total rose from 12.0 to 14.4 on average). The report counted that as praise. This assumes that you used the standard question order, so please check the questionnaire.

**2. One failed attempt distorts the time.** P09 spent 612 s on B and did not finish. No other attempt took more than 95 s. Averaging it in moves B from about 65 s to 104 s.

**3. The test does not fit the study.** The same 14 people used both designs, so the comparison needs a paired test, not a two-sample test on "two groups of 14".

## Corrected results

| Measure | A | B | Difference, B compared with A |
|---|---|---|---|
| SUS mean (95% interval), n = 14 | 64.3 (60.5 to 68.1) | 59.5 (55.6 to 63.4) | **−4.8 points** (−9.9 to +0.3), paired t-test p = 0.06 |
| Time, geometric mean (95% interval), 12 people who completed both | 70.8 s (60.0 to 83.7) | 62.0 s (51.7 to 74.3) | **12% faster** (9% to 16%), paired t-test on log times p < 0.001 |
| Completed (adjusted-Wald 95% interval) | 13 of 14 (66% to 100%) | 13 of 14 (66% to 100%) | One person failed only with A, one only with B; McNemar p = 1.0 |

- **SUS:** 9 people scored B lower, 4 higher and 1 the same. This does not prove that B is liked less, nor that the two are equal. With 14 people, the study could reliably detect only a gap of about 7 points or more.
- **Time:** I left out P04 (failed with A) and P09 (failed with B), because a failed attempt is not a completion time. I made that choice after seeing the data, so report it openly. Even with everyone included, 13 of 14 were faster with B.
- **Size of the gain:** about 9 seconds on a task of just over a minute. Whether that matters depends on how often people do the task.

## What you can tell management

> "In a test with 14 people, those who completed the task with both designs were about 12% faster with B. Satisfaction did not improve: B scored about 5 points lower, a gap that could be chance. One person failed with each design, and the failure with B took over ten minutes. We do not yet recommend B as the better design overall. An earlier version of the report had calculation errors and should not be used."

## Before you decide

1. **Find out what happened to P09.** Check the recording or notes. A real dead end in B could outweigh a 9-second gain; an interruption or a timer left running would not.
2. **Look at why B scored lower.** Ask what felt complex or inconsistent, and fix that before retesting.
3. **Check the order effect.** The report says half started with A, but the files do not show who. If you have that list, I can check whether it affected the results.
4. **Agree what "better" means before a new test**, for example "faster, with no loss of satisfaction or completion". To detect a 5-point SUS gap you would need about 27 people using both designs (80% power, 5% significance, similar spread). Comparing completion rates would need many more.

**Limits:** this covers one task and 14 people, and the report does not say who they were or how they were recruited. I applied no industry-specific rules. If the product is in a field such as health or finance, a specialist should check whether the failed attempts carry extra risk.

Do you know what happened in P09's session, and which decision is management about to make: launch B, or keep working on it?
