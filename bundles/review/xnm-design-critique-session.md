# xnm-design-critique-session

> Facilitate a design critique, as a meeting or in writing without one. Use when a team reviews work in progress together. Not for a review done by the assistant alone (xnm-heuristic-evaluation or xnm-visual-design-review), and not for other kinds of group session (xnm-workshop-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Critique Session

Use when a team needs to run or record a design critique, or when a designer wants the AI to act as a disciplined critic before presenting a design. Unlike an audit (finding defects against rules), a critique discusses **whether the design meets its goals, and why**.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-critique-session.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Critique principles (drawn from Discussing Design by Connor & Irizarry, and studio practice)
1. Start from the **goals and constraints**: which persona, which job, context of use, technical/legal constraints. Without goals there is nothing to critique against.
2. The designer states **what feedback is wanted** and the stage (exploration / fixing the flow / visual polish). No visual comments while the flow is under discussion.
3. Feedback follows the formula: **Observation** (I see…) → **Link to the goal** (this affects goal X because…) → **Question or suggestion** (have you considered…?). Avoid "I like / I don't like".
4. Separate 3 kinds of content: **evidence** (rules, data, research), **expert judgement**, **personal preference**. Only the first two feed decisions.
5. The designer **does not have to defend on the spot**; they note, ask for clarification, and decide later.
6. End with **decisions and actions**, not a list of opinions.
7. **Write before talking.** Everybody notes their own points in silence before the first one is spoken. Whoever speaks first, or ranks highest, otherwise sets what the others see.
8. Look for the **cause**, not only the place: which decision behind the screen makes several points at once?

## Pre-session checklist (the designer prepares)
- Goal, primary persona, job story (from `xnm-persona-jtbd`).
- The main flow + the 2 most important exception flows.
- Options already rejected and why (so the critique does not retrace old ground).
- Results of the automatic audits already run (so the session does not spend time on measurable defects).
- The specific questions to be answered (at most 3).

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Feedback | "I don't like the colours." | "The goal is that people notice the price first; here the photo and the badge both compete with it." |
| Question | "Why didn't you use tabs?" | "What made a single long page the better fit for this task?" |
| Scope | Everything about the design, at any stage | What the presenter asked feedback on, at the stage the work is in |
| Record | Nothing written down | Each point as observation, link to the goal, kind (evidence, judgement, preference), and the decision |
| Solutions | Redesigning in the meeting | Problems named in the session; solutions explored by the designer afterwards |

## Facilitation frame (45–60 minutes)
| Minute | Content |
|---|---|
| 0–5 | The designer states the goal, context, stage, and the questions to answer |
| 5–15 | Walk through the flow (no comments); participants take notes |
| 15–20 | **In silence:** each writes their points by the formula, one per note, without seeing the others' |
| 20–40 | One point each in turn, the most important first, the most senior person last; same points are put together, single ones stay. From the big goals → details |
| 40–50 | What lies behind several points (`root-causes.md` in the references of `xnm-review-summary`)? Classify: evidence / judgement / preference; identify what needs more research |
| 50–60 | Decisions, actions, owners, next session |

## Without a meeting
For teams in several time zones, small questions, or people who think better in writing. Not for a conflict, a first look at a whole new direction, or when the third round of comments has settled nothing: then talk.
1. **The designer posts one page:** goal, for whom, stage, at most three questions, what is not up for comment, a link or pictures with numbers, until when (usually one or two working days), who decides.
2. **First round, unseen:** each sends their points to the facilitator or into a form of their own, before reading the others'. Each point by itself: place, what I see, what it does to the goal, question or suggestion, and **blocks** or **optional**. Also what should stay.
3. **The facilitator joins them:** same points together with their number of people, contradictions side by side, names left out if the team wants it.
4. **Second round, open:** only on contradictions and what blocks. Silence is not agreement: note who did not answer.
5. **The designer closes it on the day named:** taken, not taken with the reason, open with who settles it. The same record as below.

The assistant can write the page, join the points and draft the record. It adds a point of its own only when asked, marked as its own and after the first round.

## When the AI acts as the critic
- Read the goals first; if they are missing, ask 1–2 questions before looking at the design (`get_screenshot`).
- Give at most 5–7 points, ordered by effect on the goals; each follows observation → goal → question/suggestion, labelled evidence / judgement.
- Name at least 2 things the design does well and why (to keep them through revisions).
- Propose alternatives as "what if…" questions, never as impositions.
- Say what the design trades, and give the strongest case for it before arguing against it: `deep-review.md`, part 5, in the references of `xnm-review-summary`. Whether it serves the goal, what can go and what else one could do: `solution-critique.md` there.
- Try to refute each point at the picture before you give it. Leave out what an earlier critique rejected with a reason, unless something is new.
- Pass measurable defects to the matching audit skill instead of discussing them in the critique.

## Record (output)
```
# Critique – <design> – <date>
Goal · Persona · Context · Stage · Questions to answer · Participants
## Feedback by theme
| # | Observation | Link to the goal | Question / suggestion | Kind (evidence / judgement / preference) | Raised by |
## What lies behind several points
## What works and should be kept
## Decisions
## Actions (what, who, by when)
## Research / data needed before deciding
## Unresolved views (recorded, not forced to a close)
```
Keep the record in the project so the next critique can read earlier decisions. The next one begins with it: what was changed, what stays open, what was not taken and why.

**Sources:** Adam Connor and Aaron Irizarry, *Discussing Design* (2015). Taking turns, and sharing the work beforehand: Nielsen Norman Group, [What Is a Critique?](https://www.nngroup.com/articles/design-critiques/). Written feedback, one point at a time, marked as blocking or optional: Erin Casali, [Async Design Critique: Giving Feedback](https://alistapart.com/article/async-design-critique-giving-feedback/) (A List Apart, 2021). Writing alone first: carried over from research on brainstorming, where people wait for their turn and hold back (Michael Diehl and Wolfgang Stroebe, 1987); it was about ideas, not about critique. Times and rounds are our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
