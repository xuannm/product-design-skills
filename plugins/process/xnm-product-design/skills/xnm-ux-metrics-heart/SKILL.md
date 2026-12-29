---
name: xnm-ux-metrics-heart
description: "Decide what to measure and build the scorecard. Use to define success for a product or feature and to track it. Not for the calculations and significance of the numbers (use xnm-ux-statistics), reading funnels, heatmaps and recordings (use xnm-behavior-analytics-review), or planning an experiment (use xnm-ab-test-plan)."
---

# UX Metrics (HEART)

Use when you need to define "what success looks like" for a feature, choose the measures to track after a release, analyse analytics or survey data already collected, or show the value of a design change.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-ux-metrics-heart.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## The HEART framework (Rodden, Hutchinson, Fu – Google)
| Dimension | Meaning | Suggested signals |
|---|---|---|
| Happiness | Attitude, satisfaction | SUS/UMUX-Lite after a test; in-app CSAT after a task; store ratings; post-release survey |
| Engagement | Level of use | Sessions per week; depth of use; features switched on |
| Adoption | New users of a feature | % of new users finishing onboarding within 7 days; % using a new feature after its release |
| Retention | Coming back | % still active in month 3; % still using a feature after 1 month (switching it off = a poor signal) |
| Task success | Effectiveness | Completion rate, time, errors, abandonments |
All 5 dimensions are not required; choose the ones that serve the decision.

## Goals → Signals → Metrics
For each chosen dimension: **Goal** (the user books without doubt) → **Signal** (fewer returns to check the status; fewer support contacts about bookings) → **Metric** (status checks per booking; booking tickets per 1,000 users per month). For each metric record: how it is collected (product analytics, survey, lab test), frequency, target threshold, owner, risk of misreading.

Defining one measure so that it means one thing, usual ones with their traps, goals that do harm, and the line from a business goal to a measure: `references/metric-record.md`. For each main measure: what counts, out of whom, over what time, the value now or **"not known" with how to get it**, and one that must not get worse. A present value or a target that nobody gave is not filled in.

## Measures an industry requires
An industry pack can make some measures required (safety, compliance, risk). Usage data is personal data: state the legal basis, anonymisation and user consent – legal must confirm.

## Standard scales
- **SUS** (10 items, 0–100; the commonly cited average is about 68) after a usability test.
- **UMUX-Lite** (2 items) when it must be short, in the app.
- **SEQ** (1 item after each task, 1–7).
- **NASA-TLX** for workload.
- NPS/CSAT: use with care; they do not replace task measures.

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
4. If data exists (CSV/Excel/analytics export): clean it, compute the metrics, compare with the thresholds and the previous version, chart it, and warn about sample size and noise.
5. Scorecard per release.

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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
