# xnm-ux-statistics

> Do the calculations for UX data: confidence intervals, comparisons, sample sizes, reliability of a scale. Use to analyse quantitative results or check a claim such as B is better than A. Not for choosing what to measure (xnm-ux-metrics-heart), designing an experiment (xnm-ab-test-plan), funnels and heatmaps (xnm-behavior-analytics-review) or qualitative data (xnm-qualitative-analysis).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Statistics

Use when a number will be used to make a decision. The aim is to say how sure the data lets us be, in plain words, and to stop a small sample from being read as a fact.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-statistics.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `analysis`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
   - **A plan that somebody pays for or signs:** the section below.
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

   `paired-rates` gives no interval. Reckon it and show it: a = (only 1 + 1)/(n + 2), b = (only 2 + 1)/(n + 2); interval = (a − b) ± 1.96 × √((a + b − (a − b)²)/(n + 2)), with 1.645 for 90% (Bonett and Price). For `9 2 20`: about +3 to +61 points. With few people it can lie above zero while the test does not show a difference: the test decides, say "not shown". Never put the same people into `compare-rates`.

   Look at the values first: how many were invited, answered and counted (the three add up with those left out), missing ones, attempts broken off, one person twice. What alpha and ICC do not show, and when groups may be compared: `measurement.md` in the references of `xnm-survey-design`. The script refuses empty cells and does not choose the test for you. For the median, more than two versions and anything else, write the calculation and show it.
6. **Judge it.** "Is it as good as before?", a difference between groups, missing answers, several rows for each person, many comparisons, adjusting for other causes, "nobody had the problem": `references/judging-results.md`. **Does the formula carry here?** Few people or events, shares near 0 or 100%, long tails such as money, weights, whole groups, a number planned by a short formula: `references/limits-of-formulas.md`.
7. **Report** the estimate, the interval, the test, the p-value and the size of the difference, then what it means for the decision.

## A plan that somebody pays for or signs
One page for the person who decides; the workings after it, not before.

- **One recommendation,** and at most one alternative, with what the alternative cannot show.
- **The sum in one line that can be followed:** usable needed, divided by the share that is usable, by the share that comes, by the share that answers the invitation, then the money with everything paid also for those who do not finish. Say where each factor comes from. Add a reserve, a ceiling in money, and what happens when fewer come than hoped; check it against the people there are. Somebody who gives up is a result, not an unusable session.
- **What the draft on the table would have achieved,** as a figure: its chance of showing the difference that matters.
- **One risk level** in the size, the table and the rule (one-sided 5% and a 95% interval do not go together).
- **Try the decision rule before advising it:** it has a row for every result (better, worse, not decided), and by calculation or simulation the chance of each row if the true difference is none, the smallest that matters, and the one hoped for. A rule that even the hoped-for difference seldom meets is changed, not explained.
- **Words that change the sum** are settled at the top: points or per cent of the old value, per person or per use, what counts as success.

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
5. **How many:** `size-compare-rates <base> <base + border> --confidence 90` comes close if in truth nothing changes: base 3%, border 0.5 points gives about 15,600 for each version, 14,400 would do. It gives too few when getting worse moves the share away from 50%. The direct formula, and what a small expected worsening costs: `limits-of-formulas.md` part 5.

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
| a long tail to the right (time, money) | logarithm or median for times; for money the **mean** often decides, since it makes the sum: bootstrap interval, which is too narrow as well with few people and a long tail (`limits-of-formulas.md` part 6) |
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

## File: `references/limits-of-formulas.md`

# Where the formulas stop being reliable

Read with `xnm-ux-statistics` when people or events are few, a share is near 0 or 100%, values are very uneven, samples are weighted or come in groups, or a number of people was planned by a short formula. Most formulas for UX figures are approximations. This page says for shares, means, planned numbers, weights and whole groups how far they carry, which way they err, and what to take instead. Kappa: `two-readers.md` in the references of `xnm-qualitative-analysis`. Alpha and ICC: `measurement.md` in the references of `xnm-survey-design`.

**Contents:** 1 Three questions first · 2 Shares · 3 The same people twice · 4 Planning a number · 5 "Not worse" · 6 Means and money · 7 Weights and whole groups · 8 Reckoning with intervals · 9 How to say it

The figures marked (R) were reckoned for this page: exactly where possible, otherwise by simulation, for the cases named. For cases far from these, reckon again. "Holds what it promises" means: a 95% interval contains the true value in about 95 of 100 studies.

## 1. Three questions first
1. **Is each row independent?** Several rows for each person, people from the same firm: no formula for single persons holds, however large the number. Part 7, and `judging-results.md` part 5.
2. **How many events, not how many people?** 10,000 visitors with 6 purchases are a study of six events.
3. **Does the sample stand for those it is about?** No formula sees that. Precision about the wrong people is still wrong (STAT-10).

If two sound methods give different verdicts, the data does not carry the verdict. **Say that; do not choose the nicer one.**

## 2. Shares
| Formula | Carries | Stops | Instead |
|---|---|---|---|
| `rate` (adjusted Wald) | 5 people and more. Between 10 and 90% it holds its promise on average; at single true values 90 to 94 of 100 with 5 to 20 people (R) | a guaranteed 95% is needed (safety, a contract). At 0 or all: somewhat too wide, 0 of 10 gives up to 32% where the exact two-sided one gives 31% | exact interval (Clopper-Pearson); nobody had it: 1 − 0.05^(1/n), a one-sided limit |
| `compare-rates`, p | false alarms mostly near or below 5%; at single sizes and true shares up to 6.5% with 10 to 50 people for each version, and 7% with 10 against 1,500 (R). A p just under 0.05 carries no verdict by itself | **few people and rare events:** it then finds almost nothing. 10 against 10 with a true 10%: about 1 false alarm in 100, so it also misses real differences | more people, or a measure that happens more often. "Not shown" says nearly nothing here |
| `compare-rates`, interval | rather too wide at rare events, so on the safe side (R) | p and interval come from two methods and can part at the border | verdict by the test fixed beforehand; show both |
| 3 / n for "nobody" | from about 30 | below that too large: n = 5 gives 60% in place of 45% | 1 − 0.05^(1/n) |

**3 / n supposes that the problem would have been seen every time.** If the test notices it only every second time, the limit is twice as high.

## 3. The same people on both versions
- **The interval of Bonett and Price** (SKILL.md, step 5): holds its promise from about 15 people; with 8 to 10 it lies beside zero in up to 7 to 9 of 100 studies without any difference, instead of 5 (R). **The verdict comes from `paired-rates`** (exact); the interval shows how large the difference may be.
- What counts is **how many changed sides**. Under six who did, the exact test cannot give p below 0.05, whatever they did. Say "too few changed sides", not "no difference".
- Learning from the first version to the second is not in any formula: order drawn by lot, `comparing-designs.md` in the references of `xnm-usability-test-plan`.

## 4. Planning a number
| Formula | Errs | So |
|---|---|---|
| `size-compare-rates` | from 15 to about 770 for each version it gave the 80% it promises, or slightly more (R) | the weak point is the **base rate put in**. Show it for two or three values |
| the same people, done or not: n = (1.96 × √d + 0.84 × √(d − D²))² ÷ D², with d = share who change sides, D = difference | 5 to 10% too low for the exact test: d = 30%, D = 15 points gives 103, needed are about 112 (R) | add a tenth. d is hardly ever known: a small pilot, or 25 and 45% side by side (85 and 155) |
| `size-rate` | near 0 or 100% it promises an evenness that is not there: expected 2%, ± 2 points gives 189 people, and the interval afterwards runs from about 0.6 to 5.5% (R) | if the margin is not clearly smaller than the share itself: plan for an upper limit, or for a number of events |
| the correction for a small whole (`--population`) | holds for a random draw from exactly this list, to speak about this list today | not for next year's customers, and not for those who volunteered |
| `size-mean`, `size-compare-means` | suppose a known spread and no long tail | spread from earlier data, with a higher value beside it; money: part 6 |

**Unequal split:** both comparison sizes suppose groups of the same size. If a share q gets the new version, multiply the **total** by 1 ÷ (4 × q × (1 − q)): 10 against 90 needs 2.8 times as many people, 30 against 70 1.2 times.

All give people **whose data can be used**, not those invited: divide by the share that is usable (757 needed, 12% lost: 757 ÷ 0.88 = 861 to recruit), and price that number. Someone who gives up is a result, not a loss. Plan and verdict use the same risk: a number for one-sided 5% does not fit a rule with a 95% interval. All suppose a single look at the end. None says that the difference planned with is realistic: a wished-for effect gives a small number and a study that finds nothing.

## 5. "Not worse": how close is the short cut?
`size-compare-rates <base> <base + border> --confidence 90` plans for a real difference as large as the border. That is a neighbouring question. Compared with the right one, if in truth nothing changes (R):

| Base and border | Short cut gives |
|---|---|
| the border moves the share **towards 50%**, small beside the base (3% to 3.5%) | 1.1 times as many |
| the same, border large beside the base (0.2% to 0.3%; 1% to 2%; 98% to 96%) | 1.25 to 1.5 times as many: wasteful, not dangerous |
| around the middle (50% to 55%) | the same |
| the border moves the share **away from 50%** (3% to 2.5%; 95% to 97%) | **0.8 to 0.9 times: too few** |

- **Direct, and shorter:** n for each version = 2 × p × (1 − p) × (1.645 + 0.84)² ÷ border², with p the base. For 3% and 0.5 points: about 14,400. For one-sided 2.5% put 1.96 in place of 1.645.
- **If you expect it to get a little worse,** put (border − expected worsening) in place of the border. At 3% and 0.5: 0.1 worse needs about 22,500, 0.2 about 40,000.
- **Rare harm** (under about ten events expected in a version): no formula of this kind. Count each case, look into it, and start in steps with a limit for stopping.

## 6. Means and money
A t-interval needs an average that has settled down. With long tails it does so late, and it errs one way: **too narrow, and mostly too low,** because the rare large values are missing.

Values of which the mean is three times the median (simulated): a 95% interval held in 86 of 100 studies with 100 people, 91 with 500, 92 with 2,000 (R). The bootstrap did **not** repair it: about the same as the t-interval, and one common form a little worse. It cannot draw a large value that is not in the sample.

- **The difference of two versions** is less touchy. With equal numbers and similar tails the errors largely cancel: 96 of 100, from 100 people each, though it finds little. With unequal numbers they do not: 100 against 900 held 90, 50 against 1,000 held 85 (R).
- Ask two questions in place of one: how many buy (share), and how much those spend who buy.
- A cap for single values, fixed **before** the data, with the number of those capped. The result then holds for the capped measure, and says so.
- Show the result without the largest one to three values. If the verdict turns, one customer has decided it.
- Times: `--times` reckons with logarithms. The result is a **typical** time and a **ratio** ("B takes 0.8 times as long"), not the average, and not a sum of hours for a cost estimate. With fewer than about ten people show the single values as well.

## 7. Weights and whole groups
**Weights.** (Sum)² ÷ (sum of squares) is a rule of thumb for weights that have **nothing to do with the answer**.
- If the weights are made from something that explains the answer well (age, where age decides), the true precision can be better. A survey package with the design in it reckons this.
- A few people with very large weights: the result hangs on them. State the largest weight and the share of the sum the top five hold. Capping weights lowers the noise and brings some of the bias back: say that it was done.
- Weights set the mixture right, not the reasons why somebody took part.

**Whole groups.** 1 + (m − 1) × r supposes groups of equal size and a known r.
- **Unequal sizes:** 1 + ((c² + 1) × m − 1) × r, with c = spread of the group sizes ÷ their mean. Average 20, c = 0.9, r = 0.05: 2.8 in place of 1.95.
- **Few groups:** below about 30 use the t value for (groups − 1), not 1.96: with 4 groups 3.2, with 8 groups 2.4. Simplest: one figure for each group, then `mean`. That speaks about the average **group**; for the average person where groups differ in size, a survey package, and say which one is meant. Two sets of groups compared: t for (all groups − 2). In the simulation this held 94 to 95 of 100 from 4 groups on; reckoning as if all were strangers held 83 (r = 0.05, 20 each) (R).
- **There is a ceiling.** More people in the same groups count for at most *groups ÷ r*: ten firms at r = 0.05 never count for more than 200 people.
- r from few groups is itself nearly a guess. Take it from comparable studies, and show the result for several values.

Weights **and** groups: multiplying both factors is a first estimate only. For a published figure, a survey package or a specialist.

## 8. Reckoning with intervals
- **SE = width ÷ 3.92** holds for a 95% interval that is as wide to the left as to the right (90%: ÷ 3.29). Not for shares near 0 or 100%, not for ratios of times (take the logarithm of both ends first), and not for small groups, where the t value belongs in place of 1.96.
- **Two intervals that overlap** do not show that there is no difference. Reckon the interval of the difference.
- **Rounded figures** from a report carry rounding into the result: a difference of 1 point between "12%" and "13%" can be anything from 0 to 2.
- Benefit or harm reckoned from one interval and three assumptions: the assumptions carry most of the doubt. Vary them, not only the interval.

## 9. How to say it
Name formula and condition in half a sentence, and which way it errs: "Exact test, since only 9 changed sides." · "Upper limit reckoned as if the test always notices the problem; it may be higher." · "Eight firms: the firms were compared, not the 160 people."

**Hand over to a specialist or a package** when three of these meet, or one of them carries a costly decision: weights and groups together, repeated measurement over time, rare harm, very uneven money, many missing on the main measure, looking several times before the end.

**Sources:** interval for the same people: Bonett and Price, "Adjusted Wald Confidence Interval for a Difference of Binomial Proportions Based on Paired Data", Journal of Educational and Behavioral Statistics (2012), not read; the formula gives the published figures of the example in the R package ratesci. Unequal and few groups: a review of sample sizes for trials with whole groups, International Journal of Epidemiology (2015). The other formulas are textbook knowledge. The figures marked (R) come from our own reckoning. All examples are invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
