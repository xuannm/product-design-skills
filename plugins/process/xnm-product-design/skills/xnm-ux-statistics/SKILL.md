---
name: xnm-ux-statistics
description: "Do the calculations for UX data: confidence intervals, comparisons, sample sizes, reliability of a scale. Use to analyse quantitative results or check a claim such as B is better than A. Not for choosing what to measure (xnm-ux-metrics-heart), designing an experiment (xnm-ab-test-plan), funnels and heatmaps (xnm-behavior-analytics-review) or qualitative data (xnm-qualitative-analysis)."
user-invocable: false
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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
