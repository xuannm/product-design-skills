---
name: xnm-persona-jtbd
description: "Build personas and Jobs-to-be-Done from user data, including switch interviews (why people changed product) and the opportunity score, and review a design from one user's point of view. Use to settle who the design is for and what they are trying to get done. Not for a journey map across touchpoints and teams (xnm-journey-map-service-blueprint) or collecting the data (xnm-user-interviews)."
user-invocable: false
---

# Persona & JTBD

Use when you need to settle "who is this designed for, to do what" before drawing or reviewing, or when reviewing a design from the viewpoint of a specific user group.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-persona-jtbd.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Principles (Cooper – About Face)
- Personas are built from **data** (interviews, surveys, product analytics, support tickets, store reviews). No data → call it a **provisional persona**: every attribute is an assumption, each with how it will be checked, and it carries no quote.
- Each persona has **goals** of 3 kinds: experience goals (feel in control, not be bothered), end goals (finish the task in time), life goals (be a caring parent).
- Choose a **primary persona** per interface; design for the primary, do no harm to secondary personas.
- Groups that only differ by age, sex or income get no persona each: divide by what people try to do and how. A small group stays when the harm to it is heavy.
- Who pays or decides without using it is a role of its own: `business-model.md` in the references of `xnm-ux-strategy`.
- Negative persona: the person you do not design for (for example an engineer who wants to see every parameter).

## Starting personas
The core ships none: personas come from the product's own users. An industry pack may offer provisional starting personas; treat them as assumptions to verify with market data.

## Jobs-to-be-Done
Job story formula: **When** [situation], **I want to** [motivation], **so that** [expected outcome]. Example: "When I am booking an appointment on my phone between two meetings, I want to see the earliest free slots first, so that I am done before the next meeting starts."
Separate the main job, related jobs, emotional jobs, social jobs. Record a measurable "expected outcome" (less time, fewer errors, more certainty) to link to `xnm-ux-metrics-heart`.

| Asked | Read |
|---|---|
| Why people came, changed or left | `references/switch-interview.md`: whom to ask, the timeline, the four forces |
| Which needs to serve first, with numbers from many people | `references/opportunity-score.md`: outcomes, survey, calculation, what the score hides |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Persona built on demographics | "Anna, 34, married, lives in a city, likes yoga." | "Anna runs a team of six and plans their week on Sunday night, on her phone, in twenty minutes. She wants to start Monday without surprises." |
| A task given as a goal | "Wants to export a report." | End goal: "Show my manager on Friday that the team is on track." The export is one way to get there |
| A trait with no source | "Is frustrated by slow apps." | "Abandons planning when the list takes long to load (3 of 8 participants; support tickets, March)." Or marked as an assumption |
| A job story that names the solution | "When I open the app, I want a dashboard, so that I see everything." | "When a teammate calls in sick, I want to see what they were due to finish this week, so that I can decide what to move." |
| An outcome that cannot be observed | "…so that I feel organised." | "…so that nothing due this week is left without an owner." (the feeling goes with the experience goals) |
| One persona for everyone | "The user wants simplicity and power." | Two personas with goals that conflict, and a decision on which is primary |

Every statement in a persona is either tied to data or marked as an assumption to verify. A motive is written as said, shown or assumed; a persona is not made deeper by inventing one. `references/examples.md` has a full one-page persona, a ranked set of job stories, how to tell goals from tasks, and the common ways personas go wrong.

## Journey table per persona
A short table, enough to review a design from the persona's side. For a full journey map with evidence per step, or a service blueprint of what the organisation does behind each step, use `xnm-journey-map-service-blueprint`.

Rows: the stages of the journey (for example before / first use / regular use / when something goes wrong / leaving). Columns: actions, channel (app / web / device / support / store), thoughts, emotions (curve), pain points, opportunities, related Figma screens. Mark the channel switches (for example app → web, or app → a person), because that is where things break.

## Reviewing a design with personas
For each screen / flow: walk through with the eyes of each relevant persona and ask: are their goals met? which pain points remain? does anything harm another persona (for example a power-user feature that confuses a first-time user)? Record each finding with its persona.

## Process
1. Collect the user data available (ask the user; `xnm-qualitative-analysis` turns raw notes into themes). None → provisional.
2. Say what the personas rest on: assumptions (provisional), interviews (they show which patterns exist, never what share of users each stands for), or a large survey with clusters. A share is given only in the last case.
3. Write one persona for each pattern of behaviour that would change a design decision: often two to four, and a single one is acceptable. Do not add personas to reach a number, and merge two that would lead to the same design. Each has a name, background, context of use, tech skill, the 3 kinds of goals, pain points and a typical scenario. A quote is included only when it is a participant's own words, with the participant code, under the quoting rule of `xnm-qualitative-analysis`; with no such quote, leave the field out. Choose the primary persona for each interface.
4. Write job stories for the feature in hand; rank by frequency × importance × how poorly served, and say that this is judgement; with survey answers, `references/opportunity-score.md`.
5. If the review needs it, the short journey table above.
6. Review the design by persona; report.

## Output
Persona documents (1 page per persona), the ranked job-story list, the journey table if one was made, review findings by persona, and the list of assumptions to verify with research.

**Sources:** goals, primary and negative persona: Alan Cooper and others, *About Face*. Provisional, qualitative and statistical personas and what each can claim: Page Laubheimer, "3 Persona Types: Lightweight, Qualitative, and Statistical", Nielsen Norman Group (2020). Switch interview and opportunity score have theirs in the references.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
