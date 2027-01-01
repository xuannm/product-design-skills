---
name: xnm-ux-metrics-heart
description: "Decide what to measure: success of a feature or product, scorecard, north star metric, metric tree, OKRs. Use to define success and to track it. Not for the calculations and significance of the numbers (xnm-ux-statistics), reading the data: retention, churn, funnels, why a figure moved (xnm-behavior-analytics-review), or planning an experiment (xnm-ab-test-plan)."
user-invocable: false
---

# UX Metrics (HEART)

Use when you need to define "what success looks like" for a feature, choose the measures to track after a release, or show the value of a design change.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-metrics-heart.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## The HEART framework (Rodden, Hutchinson, Fu – Google)
| Dimension | Meaning | Suggested signals |
|---|---|---|
| Happiness | Attitude, satisfaction | SUS/UMUX-Lite after a test; in-app CSAT after a task; store ratings; post-release survey |
| Engagement | Level of use | Sessions per week; depth of use; features switched on |
| Adoption | New users of a feature | % of new users reaching the first act of value within 7 days (not: finishing the tour); % of those it is meant for using a new feature after its release |
| Retention | Coming back, in the rhythm of the need | % still active in month 3; % still using a feature after 1 month (switching it off = a poor signal) |
| Task success | Effectiveness | Completion rate, time, errors, abandonments |
All 5 dimensions are not required; choose the ones that serve the decision.

## Goals → Signals → Metrics
For each chosen dimension: **Goal** (the user books without doubt) → **Signal** (fewer returns to check the status; fewer support contacts about bookings) → **Metric** (status checks per booking; booking tickets per 1,000 users per month). For each metric record: how it is collected (product analytics, survey, lab test), frequency, target threshold, owner, risk of misreading.

Defining one measure so that it means one thing, usual ones with their traps, goals that do harm, and the line from a business goal to a measure: `references/metric-record.md`. For each main measure: what counts, out of whom, over what time, the value now or **"not known" with how to get it**, and one that must not get worse. A present value or a target that nobody gave is not filled in.

A product that several teams steer, a north star, a metric tree: `references/north-star-and-tree.md`. One feature or release needs none. Objectives and key results: `references/okr.md`.

## Measures an industry requires
An industry pack can make some measures required (safety, compliance, risk). Usage data is personal data: state the legal basis, anonymisation and user consent – legal must confirm.

## Standard scales
- **SUS** (10 items, 0–100; the commonly cited average is about 68) after a usability test.
- **UMUX-Lite** (2 items) when it must be short, in the app.
- **SEQ** (1 item after each task, 1–7).
- **NASA-TLX** for the load people felt, right after a demanding task. No agreed limit, never filled in for them; this and measures of overview and interruptions: `measuring-load.md` in the references of `xnm-usability-test-plan`.
- NPS/CSAT: use with care; they do not replace task measures.
- A scale that was changed or translated, or markets compared by a score: `measurement.md` in the references of `xnm-survey-design`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Goal | "Increase engagement." | "People who start a weekly plan finish it." |
| Signal | "Time in app" (more is not better here) | "Plans completed per active team per week" |
| Metric | "Engagement score" with no definition | "Share of teams with at least one plan marked done by Friday", with the query and the period |
| Vanity | Total registered users | Active users who completed the core task in the last 28 days |
| One number | Only a satisfaction score | A small set: task success, time, one attitude measure, one adoption measure |
| Target | "Improve by 10%." (from what?) | Baseline, target and date: "from 41% to 50% by the end of Q3" |

## Process
1. Identify the decision that needs data (which option to ship? keep the feature? what to fix first?).
2. Build the HEART × Goals-Signals-Metrics table for the feature; choose 3–5 main metrics, plus the measures an industry pack requires.
3. Propose the analytics events to log (event name, properties, when it fires) for dev to implement; never log private content.
4. If data exists (CSV/Excel/analytics export): fill the scorecard: value, threshold, previous version, period and base. Whether a number can be trusted and where people leave: `xnm-behavior-analytics-review`. Whether a difference is more than noise: `xnm-ux-statistics`.
5. Shown on a page people return to: `dashboards.md` in the references of `xnm-data-visualization-design`. Scorecard per release. If the release was to show that an insight is right, write the expected value and what would be wrong **before** it, and compare afterwards: `prediction-and-result.md` in the references of `xnm-design-decision-record`.

## Output
```
# UX Metrics – <feature> – <date>
Decision to support: <…>
## HEART table: Dimension | Goal | Signal | Metric | How collected | Threshold | Owner | Risk of misreading
## Analytics events to log
## Scorecard (if data exists): metric × version, trend, met/not met
## Interpretation and proposed actions
## Data limits and legal notes
```

**Sources:** the five dimensions and goals, signals, metrics: Kerry Rodden, Hilary Hutchinson and Xin Fu, "Measuring the User Experience on a Large Scale", CHI (2010). The average of about 68 for SUS is the figure Jeff Sauro (MeasuringU) reports; use one from your own field where there is one.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
