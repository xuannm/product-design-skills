# xnm-ux-metrics-heart

> Decide what to measure: success of a feature or product, scorecard, north star metric, metric tree, OKRs. Use to define success and to track it. Not for the calculations and significance of the numbers (xnm-ux-statistics), reading the data: retention, churn, funnels, why a figure moved (xnm-behavior-analytics-review), or planning an experiment (xnm-ab-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Metrics (HEART)

Use when you need to define "what success looks like" for a feature, choose the measures to track after a release, or show the value of a design change.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-metrics-heart.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## The HEART framework (Rodden, Hutchinson, Fu – Google)
| Dimension | Suggested signals |
|---|---|
| Happiness | SUS/UMUX-Lite after a test; in-app CSAT after a task; store ratings; post-release survey |
| Engagement | Sessions per week; depth of use; features switched on |
| Adoption | % of new users reaching the first act of value within 7 days (not: finishing the tour); % of those it is meant for using a new feature after its release |
| Retention (in the rhythm of the need) | % still active in month 3; % still using a feature after 1 month (switching it off = a poor signal) |
| Task success | Completion rate, time, errors, abandonments |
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

## File: `references/metric-record.md`

# A measure that means one thing

Read when a measure is defined, compared, or used as a goal.

| Field | Question | Example (invented) |
|---|---|---|
| Name | in plain words | Plants that arrive alive |
| Why, for people and for the business | what gets better when it rises | people get what they paid for; fewer replacements |
| Counts (above the line) | which event, once per what | parcels without a complaint about damage within 7 days |
| Out of (below the line) | who could have | all parcels delivered in the week |
| Who | segment, new or known, device | all customers; also by kind of packing |
| When | period, how late may it arrive | week, known 7 days after |
| Now | value, date, source, or **"not known"** and how to get it | not known; count the replacements by hand for a month |
| Wanted | value and why this one, or "after the first four weeks" | open |
| Moves early or late | early: weeks; late: months | early, for "orders again next season" |
| Must not get worse | the harm this goal could cause | parcels held back, longer delivery |
| Does not show | | damage nobody reports |

Events: name, when it fires, properties, once or each time. No contents, no names.

**Few.** One that says whether people got what they came for, one or two on the way there, one that must not get worse. A list of fifteen is a question not answered.

## Usual ones, and what goes wrong
| Measure | Counts / out of | Trap |
|---|---|---|
| Task done | finished with the right result / began | began by mistake; done but wrong |
| Recovered | finished after an error / had an error | errors nobody sees |
| Activated | reached first value within n days / arrived in the same period | value defined as "completed the tour" |
| Adopted | used it / **those it is meant for** | the lower number changes from month to month |
| Kept | active in period n / began in the same period | those who pay and do not use it |
| Dropped off | did not reach the next step / reached this one | a step that is optional |
| Time | middle and slow quarter | an average; less is not better everywhere |
| Effort, satisfaction | answers / asked | only those who answered |
| Contacts to support | per 1,000 finished tasks | falls when help is hidden |
| Access | main task done by keyboard, reader, enlarged text | a score of a tool |

**Compared only if** both lines, period, people and way of counting are the same. Before a headline look at the plain counts: a share can rise because the lower line was cut.

## When the goal does harm
A measure under pressure is met in the easiest way. Ask: **how could this rise while people are worse off?**

| Goal | Also rises by | Put beside or instead |
|---|---|---|
| visits per week | having to look again and again | what they came for, done |
| fewer returns | a form nobody finds | kept and used; complaints |
| messages opened | alarming words | turned off; acted on |
| forms sent | fields that are guessed | corrected later |
| fewer calls | no number to be found | solved without asking again |
| faster handling | cases closed too soon | opened again |

## From the goal to the measure
One line for each thing worth building; leave out cells that are empty for a reason, and mark what is assumed:

`goal of the business → who → need (evidence) → opportunity → what we design → what changes for them → early measure → late measure → how we find out whether it was us`

Where the project keeps findings, needs and requirements in files, the line refers to their IDs (`xnm-research-repository`) and nothing is written twice. A quick question gets the line in a sentence.

---

## File: `references/north-star-and-tree.md`

# One leading measure, and the tree below it

Read with `xnm-ux-metrics-heart` for a north star, a metric tree, KPIs of several teams, or "which number should we steer by". The definition of a single measure: `metric-record.md`. Why a number in the tree moved: `root-cause.md` in the references of `xnm-behavior-analytics-review`. Examples are invented.

## Is one needed?
For a product that several people or teams improve over time. Not for one feature or one release: three to five measures do. Two products in one, such as buyers and sellers: one for the exchange that serves both, else one each and an order between them. Before anybody stays, no star: find out whether a few people get lasting use.

## The leading measure
**Who gets which value, how often:** "teams that finished a week's plan, per week".

| Test | Falls through |
|---|---|
| Rises only when people got what they came for | sign-ups, visits, time in the app, messages sent |
| Holds number **and** value: people × act of value within the rhythm | an average for each user, which rises when the weak ones leave |
| Moves within weeks, and the teams can move it | yearly renewals, share price |
| Goes ahead of income, with a reason; looked at in the data, not only believed | "engagement drives revenue" |
| Can fall | any total since the beginning |
| Hard to raise by harm | see "When the goal does harm" in `metric-record.md` |

Income is a result and stands beside it, not in its place: it comes late and also rises by harm. Propose two or three candidates, play each through **a good month and a bad one of the past**, and take the one that would have told the truth. State what it is blind to and set one guard beside it.

## The tree
From the leading measure down to what a team can change. Two kinds of line, never drawn alike:

| Line | Means | Proof |
|---|---|---|
| **Reckons** (=) | the lower ones add up or multiply to the upper one | put in last month's figures: does it come out? |
| **Influences** (~) | we believe that it helps | how sure: tried by experiment · goes together in our data · only assumed |

1. First split so that it **reckons**: active teams = kept + new + returned; plans = teams × plans for each. No part missing, none counted twice.
2. Below, what influences each part, with its proof. Two people moving together in a chart is "goes together", also when a tool prints a score on the line.
3. Two or three levels, three to five below one. Stop where a team can act within a quarter. What nobody can move is context, not a branch.
4. For each lowest one: owner, value now or "not known", guard, usual ups and downs.
5. **Try it:** take a past change of the upper one. Can the tree say where it came from? If not, a branch is missing.

```
teams that finish a week's plan            1,840 a week
= kept from last week        1,510   ~ plan carried over by itself (tried: +3 points)
= new this week                190   ~ first plan within a day (goes together; cause open)
= returned after a pause       140   ~ reminder on Friday (assumed) · guard: reminders turned off
```

## Use it for decisions
- **Which branch first?** The size of what can be won: `opportunity-size.md` in the references of `xnm-behavior-analytics-review`. Not the reddest one.
- A bet hangs on a line "influences". When it fails, first ask whether the lower one moved. It did and the upper one did not: **the line is wrong**, correct the tree.
- The upper one is for the month, the lower ones for the week. No goal on a line nobody has tried.
- A branch without a decision in half a year goes.
- HEART says which **kinds** of measure are missing: a tree of only adoption and use has no happiness and no task success.

How it is shown: "Rank of the figures" in `dashboards.md` of `xnm-data-visualization-design`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Star | "Monthly active users" | "Households with a week of meals cooked from their plan" |
| Tree | every KPI of the company, in boxes | parts that add up, below them bets with their proof |
| Line | "NPS drives retention" | "~ goes together in two cohorts; not tried" |

**Sources:** value for customers, ahead of income, in reach of the teams, three to five inputs; downloads, page views and daily users as bad examples: Amplitude, "What makes a good vs bad north star metric". Parts that reckon against parts that influence, leading and late measures, an owner for each: Mixpanel, "Metric trees best practices"; that scores on the lines show no cause: Mixpanel Docs, "Metric trees". The tests with a good and a bad month and the grades of proof are ours.

---

## File: `references/okr.md`

# OKRs out of goals and measures

Read when the organisation works with objectives and key results. They are a way to write down a goal that has been chosen; they do not choose it (`xnm-ux-strategy`) and do not define the measure (`metric-record.md`).

**Objective:** what is better for whom by the end of the period, in one sentence without a figure. **Key results,** two to four: by which figures one would see it, each **from → to, until, out of whom, source, owner**.

1. Take the goal and the measures that exist. No goal: first that.
2. **A key result is an effect, not a piece of work.** Test: could we do all of it and nobody be better off? Then it is a task: "release the new search", "hold ten interviews". Tasks stand below as the way we try, and may change.
3. **One of them guards:** what must not get worse while the others rise.
4. **Today's value is known,** or the first key result is to know it. Never fill in a start or a target nobody gave: "from **not known** (count from 1 March)".
5. **Within reach of this team,** and seen within the period. Income and staying over a year move too late: take the step before, and say that the link is believed or shown.
6. **Few:** one to three objectives for a team. What is not in it is said.
7. **Say which kind:** a promise (to be met) or a stretch (about two thirds is good). Mixed up, one is punished for courage. Not a mark for a person.

| Weak | Strong (invented) |
|---|---|
| O: "Improve onboarding" | O: "New volunteers manage their first evening alone" |
| KR: "Ship the new guide" | KR: "Calls for help on the first evening: from 9 to 4 of 10, by 30 June, from the desk's book" |
| KR: "Satisfaction +20%" | Guard: "Wrong entries stay below 2 of 100" |

At the end: reached or not, what moved it as far as one can tell, what we now believe. `prediction-and-result.md` in the references of `xnm-design-decision-record`.

**Sources:** effects instead of activities, few, about 60 to 70% as good for ambitious ones, no judgement of people: Google re:Work, "Set goals with OKRs". The guard and "not known" are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
