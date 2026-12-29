# xnm-ux-statistics

> Do the calculations for UX data: confidence intervals, comparisons, sample sizes. Use to analyse quantitative results or check a claim such as B is better than A. Not for choosing what to measure (use xnm-ux-metrics-heart), designing an experiment (use xnm-ab-test-plan), funnels and heatmaps (use xnm-behavior-analytics-review) or qualitative data (use xnm-qualitative-analysis).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Statistics

Use when a number will be used to make a decision. The aim is to say how sure the data lets us be, in plain words, and to stop a small sample from being read as a fact.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-ux-statistics.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The question and the decision that depends on it.
- The data, or the planned study: metric, design (same people on both versions, or different people), sample size.
- A tool that runs Python or a spreadsheet for the calculations; without one, give formulas and say results are not computed.

## Process
1. **Name the metric type.** Binary (completed or not, converted or not), continuous (time, amount), rating scale, count.
2. **Plan the sample** from the precision or the difference that matters, not from habit:
   - Finding usability problems is qualitative: a handful of participants per round and several rounds; no percentages reported. This is the qualitative mode of `xnm-usability-test-plan`; its quantitative mode is the one that uses this skill.
   - Estimating a metric: choose the margin of error you can live with; smaller margins need many more people (halving the margin takes about four times the sample).
   - Comparing two versions: the sample depends on the baseline, the smallest difference worth detecting, the significance level and the power; state all four.
3. **Describe with intervals.** Always give a confidence interval with an estimate.
   | Metric | Estimate | Interval |
   |---|---|---|
   | Completion or conversion | Proportion | Adjusted-Wald (add two successes and two failures) for small samples |
   | Task time | Geometric mean or median, since times are skewed | For the geometric mean, an interval computed on log-transformed times and transformed back; for the median, an interval for the median (binomial or bootstrap). Report the estimate with its own interval, never a median with the log-based interval. Say how abandoned or failed attempts were treated (left out, or reported separately) |
   | Rating scale (for example SUS) | Mean | t-interval; say how the score is computed |
   | Problem frequency | Count of participants out of n | Report as "3 of 8", not as a percentage |
4. **Compare.**
   | Design | Binary | Continuous or rating |
   |---|---|---|
   | Different people per version | Two-proportion test (N-1 chi-square; Fisher exact for very small counts) | Two-sample t-test (on log time for durations) |
   | Same people on both versions | McNemar test | Paired t-test |
   | More than two versions | Correct for multiple comparisons, or test the planned pairs only | The same |
5. **Report** the estimate, the interval, the test, the p-value and the size of the difference, then what it means for the decision.

## Rules
| Code | Rule |
|---|---|
| STAT-01 | No percentage from a sample under about 20 without its interval and the raw count |
| STAT-02 | "No significant difference" is never reported as "no difference"; say what difference the study could have detected |
| STAT-03 | Statistical significance and practical importance are stated separately |
| STAT-04 | The analysis was chosen before looking at the data; exploratory findings are labelled |
| STAT-05 | Many comparisons on one dataset are corrected or flagged |
| STAT-06 | Correlation is not reported as cause |
| STAT-07 | Who was sampled, and who was not, is stated with every number |
| STAT-09 | A sample size is given only with its assumptions: base rate or spread, precision or smallest difference that matters, significance level, power, design. What the user did not give is asked for or declared, with the result for two or three values |
| STAT-10 | A margin of error or interval for a whole population needs a random draw from it, or a named model with checked assumptions. For volunteers, panels and quotas the figure describes those who answered |
| STAT-08 | Computed results come from running the calculation, never from estimation by eye |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| A rate with no interval | "Completion was 80%." | "8 of 10 completed (80%, 95% interval about 48% to 95%)." |
| No difference | "There is no difference between A and B." | "The test found no significant difference (p = 0.4); with this sample it could only have detected a gap of about 12 points or more." |
| Task time | Arithmetic mean of skewed times | Geometric mean or median, with its interval, and the slowest cases shown |
| Significance as importance | "Significant, so ship it." | "Significant (p = 0.03): 0.4 seconds faster on a 30-second task. Decide whether that is worth the change." |
| Many comparisons | Twelve segments tested, the best one reported | The planned comparison reported; the rest labelled exploratory, or corrected |
| Small-sample percentage | "67% preferred B." (2 of 3) | "2 of 3 preferred B", with no percentage |

## Output
```
# Statistics note – <study> – <date>
## Question and decision
## Data: metric type, design, sample, how collected
## Method and why
## Results (estimate, interval, test, effect size) with the computation shown
## What it means in plain words · What it does not show
## Sample needed for a firmer answer
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
