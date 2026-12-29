**No, not as the report puts it.** I recalculated everything from the raw data, and both of its main claims are wrong:

- **"People like B better" is not supported.** The SUS scores were calculated with the wrong formula. Scored the standard way, B is *lower* than A (59.5 against 64.3), and that gap is not statistically significant.
- **"B is slower" is wrong for nearly everyone.** 13 of 14 people were faster with B. One failed attempt of 612 seconds pulls B's average up.

What you can say is that B was faster on this one task, by about 12%, with no evidence that people prefer it. Please don't send the report until it is corrected.

## Report against recalculation

| | Report | Recalculated | Status |
|---|---|---|---|
| SUS | A 59, B 65, "clearly better" | A 64.3, B 59.5. Difference −4.8 (95% interval −9.9 to +0.3), p = 0.06 | Direction reversed, not significant |
| Task time | A 75 s, B 104 s, "slower" | 12 people who completed both: A 70.8 s, B 62.0 s (geometric means). B is 12% faster (95% interval 9% to 16%), p < 0.001 | Direction reversed |
| Completion | 13 of 14 each | 13 of 14 each (95% interval about 66% to 100%) | Correct, but too few people to show the designs are equal |
| Test | Two-sample t-test, two groups of 14 | Paired t-test: the same 14 people used both designs | Wrong test |

## What went wrong

**1. SUS formula.** The report adds up all ten answers and doubles the total. In standard SUS, the even questions are worded negatively, so agreeing with them is bad. The correct score is:

- odd questions: answer − 1
- even questions: 5 − answer
- add them up and multiply by 2.5

The report's formula rewards B for complaints. Average agreement with the negative questions rose from 2.40 (A) to 2.89 (B), while the positive ones barely moved (3.54 to 3.64). With correct scoring, 9 people scored B lower, 4 higher and 1 the same.

**2. One extreme time.** P09 spent 612 s on B and did not complete the task. Without P09, the plain averages are A 74 s and B 65 s. The median, which one extreme value hardly affects, is also lower for B with all 14 included: 80 s for A, 70 s for B.

**3. How I treated failed attempts.** I left P04 (failed with A) and P09 (failed with B) out of the main time comparison and report them separately. I made that choice after seeing the data, so I checked it with everyone included: 13 of 14 were still faster with B (sign test, p = 0.002). A paired t-test on all 14 raw times shows no significant difference (p = 0.45), because P09 dominates it.

## Wording you can use with management

> In a test with 14 people, design B was about 12% faster than design A among the 12 who completed the task with both (roughly 9 seconds). One person failed with each design; the failure with B lasted over 10 minutes and is being looked into. Satisfaction scores do not show that people prefer B: they were slightly lower for B, but the difference is not conclusive. We recommend understanding that failure and the lower scores before deciding.

Whether 9 seconds matters is a separate question. It counts for a task people repeat all day, and much less for one they do once a year.

## What this does not show

- **That the designs are equally liked.** With 14 people, the study could reliably detect only a SUS gap of about 7 points or more (80% power).
- **Anything beyond this task and these people.** The report does not say who they were or how they were recruited.
- **Whether order played a part.** Half started with A, which is good, but the files don't record who. I could not check for a learning effect.

## Before you decide

1. **Look at P09's session with B first.** Was it a real struggle, or a timer left running? A real 10-minute dead end could matter more than 9 seconds saved.
2. **Confirm the questionnaire used the standard SUS wording and order.** My scoring depends on it. If all ten questions were worded positively, the SUS result must be recalculated.
3. **Find out why B scored lower.** Look at the notes or recordings, especially for questions 4, 8 and 10, where agreement with the negative statements rose most.
4. **If satisfaction decides the matter, test more people.** Detecting a 5-point SUS difference takes about 27 people using both designs (5% significance, 80% power, same spread as here).
5. **Correct the report:** the SUS scores, the time comparison, the test and the conclusion.

Two questions for you: what decision will management make from this, and what kind of product is it? In health or finance, for example, a specialist should also check whether a failure like P09's carries a safety or money risk. I applied no industry-specific rules here.
