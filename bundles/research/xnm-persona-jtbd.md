# xnm-persona-jtbd

> Build personas and Jobs-to-be-Done from user data, including switch interviews (why people changed product) and the opportunity score, and review a design from one user's point of view. Use to settle who the design is for and what they are trying to get done. Not for a journey map across touchpoints and teams (xnm-journey-map-service-blueprint) or collecting the data (xnm-user-interviews).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/examples.md`

# Personas and job stories: a worked example

Read with `xnm-persona-jtbd`. The product is an invented app that helps small teams plan their week. Sources named here are illustrative of how to cite; the skill never invents data for a real project.

## A one-page persona

**Anna, team lead who plans on the go** · Primary persona for the mobile app

*Based on: 8 interviews with team leads (May), 212 support tickets tagged "planning" (Q1), product analytics for the plan screen (April). Items marked (A) are assumptions.*

- **Context.** Leads six people in a company of forty. Plans the week on Sunday evening or early Monday, on her phone, in about twenty minutes (6 of 8 participants). Re-plans two or three times a week when something slips (analytics: median 2.4 edits of the plan per week).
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
| 1 | When a teammate is suddenly unavailable, I want to see what they were due to finish this week, so that I can reassign before others are blocked | 3 | 5 | 5 | 7 of 8 participants |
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

## File: `references/opportunity-score.md`

# Opportunity score: which needs are important and badly served

Read with `xnm-persona-jtbd` when needs have to be ranked with numbers from many people (Tony Ulwick, Outcome-Driven Innovation). It needs a survey. With only a handful of interviews, rank by judgement and call it that; **never make up importance or satisfaction figures**.

## 1. Outcomes, not features
First find the steps of the job in interviews or by watching, then write for each step what people measure success by:

**direction + what is measured + object + situation**, for example "**Minimise** the **time it takes** to **see who is free** when **a colleague calls in sick**".

| Weak | Why | Better |
|---|---|---|
| "A calendar with filters" | A solution | "Minimise the time it takes to find a free slot that suits three people" |
| "Easy planning" | Nobody can say when it is reached | "Minimise the number of changes needed after the plan is sent out" |
| "Find and book quickly and without errors" | Three in one | Three outcomes |

An outcome names no product, would still hold in ten years, and comes from what people said or did, with its source.

## 2. The survey
Two questions for each outcome, to people who have done this job lately:
- "How **important** is it to you to …?" from 1 (not at all) to 5 (extremely)
- "How **satisfied** are you with how you can do that today?" from 1 to 5. Name the solution they use now, and ask which it is.

Offer "does not apply to me" and count it apart. Change the order of the outcomes from person to person. The full method uses long lists; tired people tick the same box all the way down. Ask only the outcomes a decision depends on, or give each person a part of the list. Wording, pilot and choice of people: `xnm-survey-design`; number of people for the margin needed: `xnm-ux-statistics`, counted **for each group** that is to be compared.

## 3. The calculation
Importance and satisfaction are each the share who answered 4 or 5, divided by ten, so that both run from 0 to 10.

**Opportunity = importance + max(importance − satisfaction, 0)** (0 to 20)

| Outcome (invented) | Important (4 or 5) | Satisfied (4 or 5) | Score |
|---|---|---|---|
| See who is free when somebody drops out | 81 % | 30 % | 8.1 + 5.1 = **13.2** |
| Send the plan to everybody | 90 % | 85 % | 9.0 + 0.5 = **9.5** |
| Change the colours of the plan | 20 % | 60 % | 2.0 + 0 = **2.0** |

Read it as: high importance and low satisfaction, **underserved**, look here first; both high, **keep it**, a must that wins nobody; low importance and high satisfaction, **overserved**, a place to simplify. Fixed limits such as "above 10" or "above 15" are quoted often; treat them as habit and compare the outcomes of the same survey with each other.

## 4. Before anybody decides by it
- **Always show both shares beside the score.** Importance counts twice, so different situations get the same number: importance 9 with satisfaction 6 gives 12, and so does importance 6 with satisfaction 0.
- **Show how sure it is.** With 50 answers a share of 80 % may lie between about 67 % and 89 %. Outcomes whose scores lie close together are a tie; do not rank by the decimal.
- **Look at groups.** An average of 5 can be one group at 9 and one at 1. Groups found afterwards in the same data are a guess to be checked.
- **Said importance is not behaviour.** People call nearly everything important. Set the first few against what they do: time lost, workarounds, money spent (`xnm-behavior-analytics-review`, a visit on site).
- **Cutting at 4 loses information.** If the order changes when the averages or only the 5s are taken, say so: then the ranking is not firm.
- **It is silent about** cost, feasibility, strategy, and harm to a few. A need that concerns safety, access or money of a small group is reported beside the list, whatever its score. The choice of what to build: `xnm-prioritization`.
- The success rates that are quoted for the method come from the firm that sells it.

## Hand over
The list of outcomes with their sources; for each both shares, the score, the number of answers and the interval; who was asked and who is missing; the groups; which places in the ranking are ties; what was set against behaviour.

**Sources:** formula and use of the two top answers: Strategyn, "Quantify your customers' unmet needs", and the article "Outcome-Driven Innovation" on Wikipedia, which gives the form with max. That importance counts twice, that the cut and the limits are arbitrary, and that the formula has not been shown to beat simpler ones: "The Problems with Traditional JTBD Quantification" (an online book on the method, author not named there). The scale of five and the checks in part 4 are our choice.

---

## File: `references/switch-interview.md`

# Switch interview: why people changed from one product to another

Read with `xnm-persona-jtbd` when the question is why people started, changed or left. It rebuilds one real change, from the first thought to the use afterwards. The general rules for questions are in `xnm-user-interviews`.

It does not fit where nobody chose (a tool the employer set), for something bought out of habit in seconds, or for how a screen is used.

## Whom to ask
- People who **changed recently**, about the last three months; later the memory tidies itself. A big, rare decision may lie further back: then ask for mails, receipts and dates.
- Those who came to you, those who **left you**, those who chose another, and those who **nearly changed and did not**. Only happy new customers show what pulls and hide what holds back.
- The one who decided. If several did, talk to each: who pays and who uses may have different reasons.
- Start with about five to eight for one kind of change, analyse as you go, and go on while new talks still bring new reasons.

## The timeline
Draw it before the talk and fill it in with dates, places and people. Begin with the purchase or sign-up, which is remembered best, then go back to the first thought and forward again.

| Moment | What to find out | Ask |
|---|---|---|
| **First thought** | When the old way first felt wrong. Often long before the purchase | "When did it first cross your mind that this could not go on?" |
| **Looking passively** | What they noticed without searching | "What did you do about it then?" "Nothing? What made it bearable?" |
| **Event 1** | What made them start to search | "What happened that week?" |
| **Looking actively** | What they compared, also doing nothing, paper, a person | "What else did you look at? What spoke against it?" |
| **Event 2** | What put a date on it | "Why that day, and not a month earlier or later?" |
| **Deciding** | What they gave up, who had a say | "Who did you talk to? What did they say?" |
| **First use** | Whether it did what they had hoped for | "What was the first thing you did with it?" |
| **Now** | What is better, what is missed, what is still done the old way | "What do you still use the old one for?" |

45 to 90 minutes. One leads, one listens for gaps and forces. Open with: "I would like to understand how it came about, like for a documentary. Small things help. There are no right answers."

- Ask for scenes, not reasons: where were you, who was there, what was on the table. "Why did you buy it?" brings a tidy reason that was found later.
- "It was easier", "it was cheaper": "Easier than what? Show me what was hard before."
- Two statements that do not fit are a place to dig, not an error: "Help me with the order. The trial came before the talk with your partner?"
- Do not explain the four forces and do not ask for them by name.

## The four forces
Sort what was said after the talk.

| | For the change | Against the change |
|---|---|---|
| **About the old** | **Push:** what no longer worked. "I missed two deadlines in one month." | **Habit:** what ties them to it. "All my templates are in there." |
| **About the new** | **Pull:** the better life they pictured. "My colleague was done by five." | **Anxiety:** what could go wrong. "What if the import eats my data?" |

People change when push and pull together are felt more strongly than habit and anxiety. This is a way to think, not a sum: do not give the forces numbers.

| What stands out | What it points to |
|---|---|
| Strong push, much anxiety | Take away the risk: a trial, import with a preview, a way back. More features do not help |
| Strong pull, no push | Interest without a reason to act. Do not count on it |
| Strong habit | Carry over what they have, let old and new run side by side |
| Those who left were pushed by you | What broke, and when it began: long before they cancelled |

## What comes out
1. For each person a timeline and the four forces, every entry with the words and the participant code.
2. Across people: which **situations** lead to the same change. Group by situation and wished-for progress, not by age or trade.
3. For each group a job story, in the form in `xnm-persona-jtbd`, and what they left for it. The real competitor is often a spreadsheet, a person or doing nothing.
4. What spoke against it, who is missing (often those who never changed), and what remains a guess.

It shows which reasons exist and how they work together. How many people have each one is a question for `xnm-survey-design`; how badly each step is served, `opportunity-score.md`.

**Sources:** the approach is that of Bob Moesta and Chris Spiek. Whom to ask, how recent, how many and the four forces: jobstobedone.org, "Switch interview" and "The four forces". The moments of the timeline and several questions: dscout People Nerds on Jobs-to-be-Done interviews. The numbers there are experience, not proof. The table of what the forces point to is our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
