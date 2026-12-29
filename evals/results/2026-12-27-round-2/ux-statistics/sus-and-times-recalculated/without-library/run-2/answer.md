**No, not yet.** The report's two main findings both change when I recalculate them from the raw data. Correctly scored, SUS leans towards **A**, not B. On time, B was **faster** for 13 of 14 people, not slower. Please don't send the report in its current form.

| | Report says | Raw data say |
|---|---|---|
| SUS | A 59, B 65, "B clearly better" | **A 64.3, B 59.5**; not a statistically clear difference |
| Task time | A 75 s, B 104 s, "B is slower" | Median **A 80 s, B 70 s**; one 612 s value causes the high B average |
| Completed | 13 of 14 each | Correct, but different people failed: P04 with A, P09 with B |

## What went wrong

**1. The SUS formula is wrong, and this reverses the result.**
"Sum of the ten answers x 2" ignores that the even-numbered SUS questions are negative. Agreeing with "unnecessarily complex" therefore *raises* the score. The correct scoring is:
- odd questions: answer − 1
- even questions: 5 − answer
- add these up and multiply by 2.5

With this scoring, 9 people rated A higher, 4 rated B higher and 1 tied. The average difference (B − A) is −4.8 points, with a 95% confidence interval of −9.9 to +0.3 (paired t-test, p = 0.06). So this is a lean towards A, not proof that A is better. It gives no support for "people like B better".

This assumes the questionnaire used the standard SUS wording and order. Please check that.

**2. One person creates the "B is slower" result.**
P09 spent 612 s on B and did not finish. Everyone else took 40 to 91 s with B, and all 13 were faster with B than with A.

- **Without P09:** A 74.1 s, B 65.5 s. B is 8.6 s faster (95% CI 6.2 to 11.0).
- **Only the 12 people who completed both:** A 73.0 s, B 64.3 s. B is 8.8 s faster (95% CI 6.1 to 11.4).

Don't simply delete P09. An interruption or a logging error would be one thing, but if this person was stuck for ten minutes, it may be B's most important finding. Report the case separately, and say that the speed gain applies to people who completed the task.

**3. The statistical test does not fit the study.**
The same 14 people used both designs, so this is not "two groups of 14". It needs a paired test, which compares each person with themselves. The choice matters: without P09, the two-sample test misses the time difference (p = 0.22), while the paired test shows it clearly (p < 0.001).

## What you can tell management

> In a test with 14 people, those who completed the task were about 9 seconds (12%) faster with design B. Satisfaction scores did not favour B; they leaned towards A, but the difference is not conclusive. 13 of 14 people completed the task with each design. One person spent over ten minutes on B without finishing, and we are looking into why. We do not yet recommend B as the better design overall.

Also correct the report's conclusion. "People like B better although it is slower" is closer to the reverse of what the data show: **most people were faster with B, but did not rate it higher.**

## Before you decide

1. **Find out what happened to P09**, from the recording, notes or log. This matters most.
2. **Check the order effect.** The report says half started with A, but the files don't show who did. With that list, we can check whether practice affected the times or ratings.
3. **Look for why B scored lower** in comments and recordings, especially from P02, P07, P03 and P10, whose scores fell most (12.5 to 20 points).
4. **Agree what "better" means.** Is 9 seconds worth a possible drop in satisfaction? That depends on how often people do this task.
5. **If the decision is costly, test more people.** With this much variation, detecting a 5-point SUS difference reliably takes roughly 27 people using both designs (80% power). One failure each among 14 people also says very little about which design has the better completion rate.

Do you know what happened in P09's session, and do you have the list of who started with which design? With those I can finalise the comparison and correct the report.
