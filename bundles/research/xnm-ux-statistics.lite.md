# xnm-ux-statistics

> Do the calculations for UX data: confidence intervals, comparisons, sample sizes, reliability of a scale. Use to analyse quantitative results or check a claim such as B is better than A. Not for choosing what to measure (xnm-ux-metrics-heart), designing an experiment (xnm-ab-test-plan), funnels and heatmaps (xnm-behavior-analytics-review) or qualitative data (xnm-qualitative-analysis).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Statistics

Use when a number will be used to make a decision. The aim is to say how sure the data lets us be, in plain words, and to stop a small sample from being read as a fact.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-statistics.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The question and the decision that depends on it.
- The data, or the planned study: metric, design (same people on both versions, or different people), sample size.
- Python for `scripts/ux_stats.py` (standard library, nothing to install). Without it a spreadsheet; without either, give formulas and say that nothing was computed.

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
   | Different people per version | N-1 two-proportion test; Fisher exact when fewer than one person is expected in a cell | Two-sample t-test (on log time for durations) |
   | Same people on both versions | McNemar test | Paired t-test |
   | More than two versions | Test the planned pairs only. One main pair named beforehand needs no correction; several of equal rank do (Holm: `references/judging-results.md`) | The same |
5. **Calculate with the script,** so that the same data gives the same figures each time:
   | Wanted | `python scripts/ux_stats.py …` |
   |---|---|
   | Share with interval | `rate 8 10` |
   | Two shares, different people · the same people | `compare-rates 11 12 5 10` · `paired-rates 9 2 20` |
   | Mean · task time | `mean file.csv:score` · `mean file.csv:seconds --times` |
   | Two means, times or the same people | `compare-means a.csv:score b.csv:score`, with `--times` or `--paired` |
   | Two people coding the same units, one code | `agreement 18 3 2 40` (both, only the first, only the second, neither) |
   | Items that make one score: Cronbach's alpha and each item, also for each group | `scale file.csv:Q1,Q2,Q3 --reverse Q2 --range 1-5 --by language` |
   | The same people measured again: ICC | `retest file.csv:first,second` |
   | Most and least important, chosen in sets (MaxDiff) | not here: `maxdiff.py score` in the scripts of `xnm-survey-design` |
   | How many, for a share · a mean | `size-rate --margin 5 --population 640 --answer 22` · `size-mean --sd 20 --margin 5` |
   | How many, to tell two apart | `size-compare-rates 40 50` · `size-compare-means --sd 20 --difference 10` |

   `paired-rates` gives no interval. Reckon it and show it: a = (only 1 + 1)/(n + 2), b = (only 2 + 1)/(n + 2); interval = (a − b) ± 1.96 × √((a + b − (a − b)²)/(n + 2)), with 1.645 for 90% (Bonett and Price). For `9 2 20`: about +3 to +61 points. With few people it can lie above zero while the test does not show a difference: then say "not shown". Never put the same people into `compare-rates`.

   Look at the values first: missing ones, attempts broken off, one person twice. What alpha and ICC do not show, and when groups may be compared: `measurement.md` in the references of `xnm-survey-design`. The script refuses empty cells and does not choose the test for you. For the median, more than two versions and anything else, write the calculation and show it.
6. **Judge it.** "Is it as good as before?", a difference between groups, missing answers, several rows for each person, many comparisons, adjusting for other causes, "nobody had the problem": `references/judging-results.md`.
7. **Report** the estimate, the interval, the test, the p-value and the size of the difference, then what it means for the decision.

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
| STAT-08 | Computed results come from running the calculation, with the script where it has the case, never from estimation by eye |
| STAT-09 | A sample size is given only with its assumptions: base rate or spread, precision or smallest difference that matters, significance level, power, design. What the user did not give is asked for or declared, with the result for two or three values |
| STAT-10 | A margin of error or interval for a whole population needs a random draw from it, or a named model with checked assumptions. For volunteers, panels and quotas the figure describes those who answered. An interval may stand beside it with the words "chance alone, for people like these", never as a margin for everybody |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| A rate with no interval | "Completion was 80%." | "8 of 10 completed (80%, 95% interval about 48% to 95%)." |
| No difference | "There is no difference between A and B." | "The test found no significant difference (p = 0.4); with this sample it could only have detected a gap of about 12 points or more." |
| Significance as importance | "Significant, so ship it." | "Significant (p = 0.03): 0.4 seconds faster on a 30-second task. Decide whether that is worth the change." |
| Many comparisons | Twelve segments tested, the best one reported | The planned comparison reported; the rest labelled exploratory, or corrected |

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

**Sources:** Jeff Sauro and James Lewis, "Estimating completion rates from small samples" (2005) and the N-1 two-proportion test on measuringu.com; Nielsen Norman Group, "How Many Participants for Quantitative Usability Studies" (2021).

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/judging-results.md`

# What a figure allows one to say

Read with `xnm-ux-statistics` when a result is to be explained or doubted: "is it the same?", differences between groups, missing answers, several rows for each person, many comparisons, "we saw no problem". The commands are those of `scripts/ux_stats.py`; where none is named, write the calculation and show it, or use a statistics package.

**Contents:** 1 Significant, and not · 2 "As good as before" · 3 Groups · 4 Missing data · 5 What is one row? · 6 Does the test fit? · 7 Many comparisons · 8 Taking other causes into account · 9 "Nobody had the problem"

## 1. Significant, and not significant
| Often said | What holds |
|---|---|
| "p = 0.03, so 97% sure that B is better" | if there were no difference, and everything else about the study were in order, data like these or more extreme would come up in 3 of 100 studies |
| "The true value lies in this interval with 95% probability" | the method catches it in 95 of 100 studies. In daily use: "values in this range fit the data" |
| "Not significant: no effect" | look at the interval. Narrow around zero: hardly any effect. Wide: nothing is known |
| "It just missed significance" | the border is a convention. Give estimate and interval, and do not change the verdict afterwards |
| "The power was low", reckoned from the result itself | says the same as p once more. Useful is what difference the study was **planned** to find |

- **The size first,** in the unit people know: "8 seconds of 40", "3 more in 100", not "a medium effect". Whether it matters is decided by the least difference worth the effort, set before the data.
- **Small study, large effect:** what becomes significant in a small, noisy study is on average too large, for only large results get over the border. Do not plan or promise with that figure; take the lower end of the interval or repeat.

## 2. "As good as before", "did not get worse"
A missing difference is no proof of equality. It has to be shown:
1. **Set the border before the data:** the largest worsening one would accept, and why. "At most 2 points fewer finish."
2. **Look at the whole interval,** not the middle. Not worse: its bad end is still inside the border. Equal: both ends are.
3. Usual level: the 90% interval, which is a test at 5% on each side (`--confidence 90`); 95% is stricter. Fix it beforehand.
4. Bad end outside: **not shown**, whatever p says. This needs more people than expected, the more the tighter the border.
5. **How many:** `size-compare-rates <base> <base + border> --confidence 90` comes close, a little on the high side, if in truth nothing changes. Base 3%, border 0.5 points: about 15,600 for each version. If you expect it to get slightly worse, far more.

Example (invented): errors 3.0% before, 3.3% now, 90% interval of the change −0.2 to +0.8 points. Not significant. With a border of +0.5 it is **not** shown that nothing got worse.

## 3. Does it work differently for groups?
"Works on phones (p = 0.02), not on computers (p = 0.40)" is the most frequent wrong conclusion. **Compare the two effects with each other:**

difference of the effects, with standard error √(SE₁² + SE₂²); for two independent, not too small groups. Where the script gives an interval of 95%, SE is about its width divided by 3.92.

Example (invented, 400 people in each cell): phones 40% to 48%, +8 points, SE 3.5; computers 50% to 53%, +3 points, SE 3.5. Difference 5 points, SE 5.0, interval about −5 to +15. **It is not shown that it works differently.** Best estimate for both is nearer to the overall effect.

- Showing a difference between effects takes far more people than showing the effect. Most tests cannot do it: say so beforehand.
- Few groups, named before, with a reason. Found afterwards: a hypothesis for the next test.
- Absolute or relative? 2% to 4% and 20% to 40% are both "doubled"; +2 and +20 points are not alike. Name the one the decision needs.
- An average over groups can hide that some are harmed. Look at harm for each group also without significance, and call it a sign.

## 4. Missing data
**Ask why it is missing before calculating.** Not how much, but whether those who are missing would have answered differently.

| Missing because | Example | Then |
|---|---|---|
| of chance | a recording failed on one day | leaving out costs precision, not truth |
| of something we know about them | older people skip a page more often | compare within that group, weight, or a model that knows it; a specialist for multiple imputation |
| **of the value itself** | the dissatisfied stop answering; those who failed have no time | no method repairs it. Show the range |

- The data cannot tell the second from the third. Decide by what is known of the course.
- **Test the result:** put the worst plausible value in for all who are missing, then the best (in a comparison: worst for one side, best for the other, and the reverse). The verdict stands both times: missing data do not matter here. It turns: say so in the main sentence.
- **Never** put in the mean, "neutral" or zero quietly: it makes the spread too small. "Failed" for a task given up is no guess but the right value.
- Times: only those who finished have one. State the success rate beside it; a version in which the slow give up looks fast.
- Skipped, not asked, "don't know" and "does not apply" are four things.
- Rules of thumb from clinical trials: little missing (about 5%) and not one-sided, usually harmless; over about 40% on the main measure, only a source of hypotheses. A guide, no licence.
- Say in each result: how many began, how many are in this figure, why the rest are not.

## 5. What is one row?
Six tasks by ten people are not 60 people. Visits of one person, colleagues of one firm, pupils of one class are more alike than strangers. Counted as separate, the interval becomes too narrow and chance looks like a result.
- **Simplest way out:** one figure for each person (or firm), then calculate with those.
- Split by firm, city or shop: these are the cases. Eight shops are eight, with 5,000 customers too.
- Shares or averages with several rows per person: delta method, bootstrap over **persons**, or a mixed model; with a package.
- Tasks are a choice too: a result from three tasks holds for these three (`comparing-designs.md` in the references of `xnm-usability-test-plan`).

## 6. Does the test fit?
Look at the values as a picture first.
| See | Do |
|---|---|
| a long tail to the right (time, money) | logarithm or median for times; for money the **mean** often decides, since it makes the sum: bootstrap interval |
| single extreme values | a fault shown in the data: out, with the rule and the number. Otherwise in; calculate with and without, show both if the verdict turns |
| most answers at one end of the scale | the scale no longer tells people apart; show the distribution, "no difference" says little |
| few steps, one question of 1 to 5 | show shares for each step. A mean may stand beside it; t-tests usually bear it with more than a few dozen people; with few, a rank test |
| unequal spread or group sizes | Welch, which the script uses |

Do not let a test for normality choose the test: with few people it sees nothing, with many it sees everything.

## 7. Many comparisons
Twenty comparisons without any true difference give on average one that is "significant" at 5%.
1. **Name one main question** before the data. It needs no correction.
2. Several of equal rank, and one false alarm would be costly: **Holm.** Order the p values; compare the smallest with 0.05 / m, the next with 0.05 / (m − 1), and so on; stop at the first that fails. Example, four comparisons: 0.004, 0.020, 0.030, 0.200 against 0.0125, 0.0167, 0.025, 0.05: only the first holds.
3. Many, to find candidates for a further look: control the share of false finds (Benjamini-Hochberg), and call them candidates.
4. Count **all** that were looked at, also measures, cuts of the data and moments of looking.

## 8. Taking other causes into account
"Adjusted for age and device" sounds safe. What goes in is decided by what came first, not by what improves the figure.

| It is | Example: does the course lead to staying? | In? |
|---|---|---|
| a **common cause** of both | keenness at the start | yes, and if it was not recorded, the doubt stays |
| a **step on the way** | uses more functions after the course | no, it takes away the effect looked for |
| a **result of both** | answered the survey for active users | no, and do not select by it either: it makes connections that are not there |

Draw it with arrows before calculating. Adjusting never makes an experiment out of watched data: `without-a-split.md` in the references of `xnm-ab-test-plan`.

## 9. "Nobody had the problem"
Nothing seen in n people: at 95% it may still hit up to about **3 / n**. None of 30: up to about 1 in 10. None of 12: up to about 1 in 5 (for small n reckon 1 − 0.05^(1/n)).

The other way round: a problem that hits 1 in 10 is missed by five people in about 6 of 10 rounds (0.9⁵ = 0.59). So "tested with five, no problem" is weak where a rare one is dear. That holds only if the test **could** have shown it: these people, this device, this task.

"Not there" needs all three: looked for on purpose, by a method that would have found it, in enough of the people it would hit. Otherwise write "not seen", with where one looked.

**Sources:** meaning of p, intervals, power, comparing groups: Greenland and others, "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations", European Journal of Epidemiology (2016). Too large effects from small studies: Gelman and Carlin, "Beyond Power Calculations", Perspectives on Psychological Science (2014). Equality and borders: Daniël Lakens, "Equivalence Tests", Social Psychological and Personality Science (2017). Difference of two effects: Altman and Bland, "Interaction revisited", BMJ (2003). Missing data, worst and best case, the 5 and 40 per cent: Jakobsen and others, BMC Medical Research Methodology (2017), for clinical trials. Rows finer than the split: Deng, Knoblich and Lu, "Applying the Delta Method in Metric Analytics" (2018). Holm, Benjamini-Hochberg, 3 / n and part 8 are textbook knowledge, not read again for this page; part 6 is common practice. All examples are invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
