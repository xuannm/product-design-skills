# xnm-persona-jtbd

> Build personas and Jobs-to-be-Done from user data, and review a design from one user's point of view. Use to settle who the design is for and what they are trying to get done. Not for a journey map across touchpoints and teams (use xnm-journey-map-service-blueprint) or collecting the data (use xnm-user-interviews).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Persona & JTBD

Use when you need to settle "who is this designed for, to do what" before drawing or reviewing; when reviewing a design from the viewpoint of a specific user group; or when writing a cross-channel journey map.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-persona-jtbd.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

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

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Persona built on demographics | "Anna, 34, married, lives in a city, likes yoga." | "Anna runs a team of six and plans their week on Sunday night, on her phone, in twenty minutes. She wants to start Monday without surprises." |
| A task given as a goal | "Wants to export a report." | End goal: "Show my manager on Friday that the team is on track." The export is one way to get there |
| A trait with no source | "Is frustrated by slow apps." | "Abandons planning when the list takes long to load (3 of 8 interviews; support tickets, March)." Or marked as an assumption |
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
2. Write one persona for each pattern of behaviour that would change a design decision: often two to four, and a single one is acceptable. Do not add personas to reach a number, and merge two that would lead to the same design. Each has a name, background, context of use, tech skill, the 3 kinds of goals, pain points and a typical scenario. A quote is included only when it is a participant's own words, with the participant code, under the quoting rule of `xnm-qualitative-analysis`; with no such quote, leave the field out. Choose the primary persona for each channel.
3. Write job stories for the feature in hand; rank by frequency × importance × how poorly served.
4. Journey map (Excel, or FigJam through the Figma connection).
5. Review the design by persona; report.

## Output
Persona documents (1 page per persona), the ranked job-story list, the journey map, review findings by persona, and the list of assumptions to verify with research.

---

## File: `references/examples.md`

# Personas and job stories: a worked example

Read with `xnm-persona-jtbd`. The product is an invented app that helps small teams plan their week. Sources named here are illustrative of how to cite; the skill never invents data for a real project.

## A one-page persona

**Anna, team lead who plans on the go** · Primary persona for the mobile app

*Based on: 8 interviews with team leads (May), 212 support tickets tagged "planning" (Q1), product analytics for the plan screen (April). Items marked (A) are assumptions.*

- **Context.** Leads six people in a company of forty. Plans the week on Sunday evening or early Monday, on her phone, in about twenty minutes (6 of 8 interviews). Re-plans two or three times a week when something slips (analytics: median 2.4 edits of the plan per week).
- **Skill.** Comfortable with apps; does not read help pages; learns by trying (A).
- **Experience goals.** Feel in control on Monday morning. Not be the bottleneck.
- **End goals.** Everyone knows what they own this week. Nothing due this week is unassigned. Changes reach the people affected the same day.
- **Life goal.** Be seen as a lead who protects the team's time.
- **Pain points.** Cannot see who is overloaded without opening each person (5 of 8). Finds out about slips in chat, not in the tool (7 of 8). Re-planning means re-typing (tickets: 31 mention copy and paste).
- **In her words.** "By Wednesday the plan is fiction." (P3)
- **Typical scenario.** Tuesday 9:10, on the train. A teammate messages that they are ill. Anna needs to see what was due from them this week and move two items before the 9:30 stand-up.
- **Not her.** She does not configure workflows or build reports; that is the operations manager (secondary persona).

## Job stories for one feature, ranked

Rank by how often the situation occurs, how much it matters, and how poorly it is served today (1 low to 5 high).

| # | Job story | Frequency | Importance | Poorly served | Evidence |
|---|---|---|---|---|---|
| 1 | When a teammate is suddenly unavailable, I want to see what they were due to finish this week, so that I can reassign before others are blocked | 3 | 5 | 5 | 7 of 8 interviews |
| 2 | When I plan the week, I want to see each person's load at a glance, so that nobody starts the week overbooked | 5 | 4 | 4 | 5 of 8; tickets |
| 3 | When I change the plan, I want the people affected to be told, so that I do not have to message each one | 4 | 4 | 3 | 4 of 8 |
| 4 | When Friday comes, I want to show what was done against the plan, so that my manager sees progress without a meeting | 2 | 3 | 2 | 2 of 8 (A: may be stronger for new leads) |

Related, emotional and social jobs sit beside the main job: "not look disorganised in front of the team" (emotional), "be trusted to run things without check-ins" (social). They explain choices; they are not features.

## Goals and tasks

| It is a task if | It is a goal if |
|---|---|
| It changes when the product changes ("filter the list") | It would still be true with a different product, or with paper |
| You can ask "why?" and get another answer | Asking "why?" leads to a life goal or stops |
| It is something the person does | It is a state the person wants to be in |

Design for goals; tasks are what the current design happens to require.

## How personas go wrong

- **Invented.** Written in a workshop from what the team believes. Call it provisional, list the assumptions, and say what data would confirm each.
- **Demographic.** Age, salary and hobbies with no behaviour. Remove anything that would not change a design decision.
- **Elastic.** One persona stretched to justify every feature. Write the second persona and choose a primary.
- **Too many.** More than about six cannot be held in mind. Merge those whose goals do not differ.
- **Flattering.** Only pleasant traits. Real pain points and workarounds are what designs are judged against.
- **Stale.** No date and no source. Put both on the page and a review date.
- **Stereotyped.** A photo and a name that carry bias. Choose names and images that do not imply traits the data does not support.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
