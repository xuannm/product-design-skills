# xnm-ab-test-plan

> Plan an A/B or multivariate experiment on a live product and read its result. Use before running an experiment, or to check whether a finished test supports its conclusion. Not for products with too little traffic (xnm-usability-test-plan), the statistics alone (xnm-ux-statistics) or choosing metrics (xnm-ux-metrics-heart).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# A/B Test Plan

Use when two or more versions will be shown to real users to learn which performs better on a metric. An experiment tells you what happened, not why: pair it with qualitative research.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ab-test-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `plan`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The change and the reason to believe it helps (research, analytics, a problem observed).
- Traffic and the current value of the metric.
- Who decides, and what each outcome would lead to.
- Constraints: legal, brand, technical, audiences that must be excluded.

## Process
1. **Is an experiment the right tool?** Enough traffic to reach the sample in a reasonable time; a metric that responds within the test; a change that can be assigned at random; a decision that depends on the result. If not, say so and propose another method. Already live for everybody, or no split possible: `references/without-a-split.md`, the best comparison that is left and how to try to break it.
2. **Hypothesis:** "Because <evidence>, changing <what> for <whom> will move <metric> by at least <amount>."
3. **Metrics:** one primary metric that reflects user value; guardrail metrics that must not get worse (errors, refunds, cancellations, contacts to support, speed); diagnostic metrics to explain.
4. **Design:** unit of assignment (person, account, session), split, audiences, exposure point; one change per variant, a multivariate plan, or a bundle when the decision is about the bundle: then no single part gets the credit.
5. **Sample and duration:** from baseline, smallest effect worth detecting, significance level and power (`xnm-ux-statistics`); size each guardrail for its border too (one with a low base rate and a tight border can need more people than the primary metric). Out of reach: say so before the start, and decide whether to release in steps with a limit for stopping instead. Run whole weeks to cover weekly cycles; fix the stopping rule in advance.
6. **Quality checks before reading results:** the split matches the planned ratio (chi-square test against the plan; p below about 0.001 means hold: with 100,000 people at 50/50, a side more than about 520 away from 50,000); both variants were recorded correctly; no overlapping experiment distorts it. If a check fails (the split is off, or one variant recorded events differently), do not read the effect: put the conclusion on hold, record who verifies the cause, which period and which users are affected, and the condition for analysing again.
7. **Analysis and decision:** effect with confidence interval on the primary metric; guardrails against their border; planned segments only; then ship, iterate or stop, with the reason.

## Rules
| Code | Rule |
|---|---|
| ABT-01 | The hypothesis, primary metric, sample size and stopping rule are written before the test starts |
| ABT-02 | The test is not stopped early because the result looks good, unless a sequential method was planned. Stopping for harm or broken recording is always allowed: the limit, who watches it and how often are fixed before the start. After such a stop no gain is claimed on the primary metric |
| ABT-03 | A variant that wins on the primary metric and harms a guardrail is not a win. "No significant harm" is no proof of safety: each guardrail gets the largest worsening that is acceptable, fixed before the start, and its interval has to stay within it |
| ABT-10 | The figures are reckoned in the unit that was split: people split and visits counted, or shops split and customers counted, makes chance look like an effect. If one version reaches the people of the other (shared stock, chats, sellers), split whole groups |
| ABT-04 | Segments found after the fact are hypotheses for a new test, not conclusions |
| ABT-05 | No variant hides a cost, weakens a warning, makes refusal or cancellation harder, or treats people unfairly; price and consent variants need sign-off from the owners of legal and privacy |
| ABT-09 | Without a split by chance no effect is stated from before and after alone; the comparison, what it rests on and the tests it passed stand in the same sentence or beside it |
| ABT-06 | Novelty effects are considered: a short test on returning users can mislead |
| ABT-07 | An inconclusive result is reported as such, with what difference the test could detect |
| ABT-08 | Results are recorded where the team can find them, including the losers, and go back to the insight they were to test (`prediction-and-result.md` in the references of `xnm-design-decision-record`) |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Hypothesis | "The new page will perform better." | "Because 4 of 6 test participants missed the price, showing it above the button will raise checkout starts by at least 2 points." |
| Primary metric | Clicks on the changed button | The outcome the user and the business care about (orders completed), with clicks as a diagnostic |
| Guardrail | None | Refunds, cancellations, support contacts and page speed must not get worse |
| Stopping | "Stop when it reaches significance." | A sample size and a duration of whole weeks fixed in advance, or a sequential method chosen before the start |
| Variant | Three changes bundled in B | One change per variant, a planned multivariate design, or a redesign judged as a whole, with nothing said about its parts |
| Conclusion | "B won on mobile users in one country." (found afterwards) | The planned result first; the segment noted as a hypothesis for a new test |

## Output
```
# Experiment plan – <name> – <date>
## Problem and evidence · Hypothesis
## Variants (with screens) · Audience and exposure
## Primary metric · Guardrails · Diagnostics
## Sample size, duration, stopping rule (inputs shown)
## Risks and ethics check · Sign-offs needed
## Analysis plan and decision table (if X then Y)
## (after the test) Results, quality checks, decision, what was learned
```

**Sources:** deciding the measure and the end beforehand, guardrails, novelty and a split that is off: Ron Kohavi, Diane Tang and Ya Xu, *Trustworthy Online Controlled Experiments* (2020). A border for guardrails: Mårten Schultzberg, "Better Product Decisions with Guardrail Metrics", Spotify (2024). Unit of the split and of the figures: Deng, Knoblich and Lu (2018), https://arxiv.org/abs/1803.06336. How to reckon both: `judging-results.md` in the references of `xnm-ux-statistics`.

---

## File: `references/without-a-split.md`

# Did it work, when nobody was split by chance?

Read with `xnm-ab-test-plan` when a change went out to everybody, cannot be split, or is already live. What follows is weaker than an experiment; say so in the result, not in a footnote. Examples are invented.

## Before the release: can chance still get in?
In this order: a split · **a release in steps, with the order drawn by lot** (cities, shops, companies) · a part that gets it later · switching on and off by days or hours, for things without a memory. An hour of planning here is worth more than any reckoning afterwards. A handful of places is a small sample, whatever the number of people in them.

## Afterwards: the best comparison that exists
| There is | Take | Rests on | Test it by |
|---|---|---|---|
| a group that did not get it, and figures from before for both | **change of the one minus change of the other** | without the release both would have moved alike | the 6 to 12 periods before: did they run side by side? |
| no such group, a long even series | **the series before, carried on**, against what came | nothing else happened at that time | 12 periods or more, season in it; a measure that should not move |
| a limit that decides who gets it, such as accounts opened before a day nobody knew of | **those just above and just below** | they are alike | nobody can place themselves on the right side. Shoppers fill up a basket to pass "free delivery from 50", so that limit would not do |
| only users against non-users of a feature | nearly nothing: those who chose it differ | that all that matters was recorded, which is seldom so | the same people **before** they used it: were they ahead already? |
| before and after, one figure each | description only | | |

**Reckoned** (invented): Lyon got the new booking page, Nantes did not. Lyon 41% to 47%, Nantes 40% to 43%. Not +6 points but 6 − 3 = **+3**, if Lyon would have moved like Nantes.

## Try to break it
1. **A false date:** the same reckoning for a day before the release. An effect there means that the method makes effects.
2. **A measure that should not move,** such as visits to the opening hours. It moved: something else is at work.
3. **Dose:** more where more people saw it? Those who could not see it unchanged?
4. **Chosen because it was bad?** The worst shops get better by themselves. Compare with others that were as bad and got nothing.
5. **Spill-over:** did the ones without it feel it (same stock, same staff, friends)?
6. **How uncertain?** Count places and periods, not people. With two cities there is no honest interval: show the usual ups and downs of the difference instead.

## What may be said
| Came through | Say |
|---|---|
| comparison group, ran side by side before, 1 to 5 clean, and larger than the usual ups and downs of the difference (6) | "probably about +3 points through the change" |
| series only, clean | "since the release about +3 points; no other reason found among …" |
| one test failed or could not be made | "cannot be told", with what would be needed |

Never "the release brought +6 points" from before and after alone. Keep, correct or take back can still be decided: by the guard measures, by what a wrong decision costs, and by whether it can be undone.

**Sources:** differences between two groups over time, and that watching gives weaker proof than chance: Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments* (2020), read through a summary (A. Akimenko, 2023), which also quotes Young and Karr (2011): of 52 claims from observation none was confirmed in trials by chance. Threats to a cause: V3 in `validity.md` of `xnm-research-review`. The order, the tests chosen and the wording are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
