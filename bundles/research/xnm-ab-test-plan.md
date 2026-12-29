# xnm-ab-test-plan

> Plan an A/B or multivariate experiment on a live product and read its result. Use before running an experiment, or to check whether a finished test supports its conclusion. Not for products with too little traffic (use xnm-usability-test-plan), the statistics alone (use xnm-ux-statistics) or choosing metrics (use xnm-ux-metrics-heart).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# A/B Test Plan

Use when two or more versions will be shown to real users to learn which performs better on a metric. An experiment tells you what happened, not why: pair it with qualitative research.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-ab-test-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Inputs
- The change and the reason to believe it helps (research, analytics, a problem observed).
- Traffic and the current value of the metric.
- Who decides, and what each outcome would lead to.
- Constraints: legal, brand, technical, audiences that must be excluded.

## Process
1. **Is an experiment the right tool?** Enough traffic to reach the sample in a reasonable time; a metric that responds within the test; a change that can be assigned at random; a decision that depends on the result. If not, say so and propose another method.
2. **Hypothesis:** "Because <evidence>, changing <what> for <whom> will move <metric> by at least <amount>."
3. **Metrics:** one primary metric that reflects user value; guardrail metrics that must not get worse (errors, refunds, cancellations, contacts to support, speed); diagnostic metrics to explain.
4. **Design:** unit of assignment (person, account, session), split, audiences, exposure point; one change per variant unless the plan is multivariate.
5. **Sample and duration:** from baseline, smallest effect worth detecting, significance level and power (`xnm-ux-statistics`); run whole weeks to cover weekly cycles; fix the stopping rule in advance.
6. **Quality checks before reading results:** the split matches the planned ratio; both variants were recorded correctly; no overlapping experiment distorts it. If a check fails (the split is off, or one variant recorded events differently), do not read the effect: put the conclusion on hold, record who verifies the cause, which period and which users are affected, and the condition for analysing again.
7. **Analysis and decision:** effect with confidence interval on the primary metric; guardrails; planned segments only; then ship, iterate or stop, with the reason.

## Rules
| Code | Rule |
|---|---|
| ABT-01 | The hypothesis, primary metric, sample size and stopping rule are written before the test starts |
| ABT-02 | The test is not stopped early because the result looks good, unless a sequential method was planned |
| ABT-03 | A variant that wins on the primary metric and harms a guardrail is not a win |
| ABT-04 | Segments found after the fact are hypotheses for a new test, not conclusions |
| ABT-05 | No variant hides a cost, weakens a warning, makes refusal or cancellation harder, or treats people unfairly; price and consent variants need sign-off from the owners of legal and privacy |
| ABT-06 | Novelty effects are considered: a short test on returning users can mislead |
| ABT-07 | An inconclusive result is reported as such, with what difference the test could detect |
| ABT-08 | Results are recorded where the team can find them, including the losers |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Hypothesis | "The new page will perform better." | "Because 4 of 6 test participants missed the price, showing it above the button will raise checkout starts by at least 2 points." |
| Primary metric | Clicks on the changed button | The outcome the user and the business care about (orders completed), with clicks as a diagnostic |
| Guardrail | None | Refunds, cancellations, support contacts and page speed must not get worse |
| Stopping | "Stop when it reaches significance." | A sample size and a duration of whole weeks fixed in advance, or a sequential method chosen before the start |
| Variant | Three changes bundled in B | One change per variant, or a planned multivariate design |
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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
