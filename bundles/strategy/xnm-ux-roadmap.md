# xnm-ux-roadmap

> Build or review a UX roadmap. Use to align a team and its stakeholders on future UX work. Not for ranking a list without a timeline (xnm-prioritization), not for setting direction (xnm-ux-strategy), and not for a release plan of features with dates.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UX Roadmap

Use when design and research work must be made visible, ordered and agreed. A UX roadmap is a living, strategic record of the problems the team will solve, in priority order. It is not a list of features with delivery dates.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ux-roadmap.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The goals the roadmap serves (`xnm-ux-strategy`, product goals).
- Inputs to sort: research findings, audit findings, support themes, requests from other teams, technical debt in the experience.
- The scope: the whole product, the UX field, or one specialty such as content. Which research comes first: `research-programme.md` in the references of `xnm-discovery-plan`.
- Who must agree to it.

## Process
1. **Establish goals.** Why this roadmap, for whom, covering what scope and period.
2. **Gather inputs.** Collect the problems to be solved from research and from the people who hold them. Rewrite feature requests as the problem behind them (`customer-requests.md` in the references of `xnm-requirements-analysis`).
3. **Create themes.** Cluster related problems. Name each theme as a problem or outcome ("New users cannot finish setup"), not as a solution.
4. **Prioritise themes** with agreed criteria and a scoring method (`xnm-prioritization`).
5. **Visualise and share.** Place themes on time horizons (for example now, next, later) rather than fixed dates. For each theme: the problem, the user and business outcome, the owner, the evidence, and how success is measured.
6. **Revisit and update** on a fixed rhythm; record what changed and why.

## Rules
| Code | Rule |
|---|---|
| RM-01 | Themes are problems or outcomes, not solutions or features |
| RM-02 | Every theme cites its evidence |
| RM-03 | Every theme has an owner and a measure |
| RM-04 | Horizons further out are less detailed; no false precision in dates |
| RM-05 | The roadmap states what was left out and why |
| RM-06 | It aligns with the product roadmap above it; a conflict is raised, not hidden |
| RM-07 | It promises only what the team's capacity allows |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Theme | "Dark mode" (a feature) | "People planning at night find the screen too bright" (a problem), with dark mode as one possible answer |
| Time | "15 March" for something nine months away | Now / Next / Later, with detail only in Now |
| Evidence | None | The finding behind each theme, with its source |
| Owner and measure | Missing | A named owner and how success will be seen |
| What is left out | Silent | A short list of what is not on the roadmap, and why |

## Output
A table (rows: themes; columns: horizon, problem, outcome, evidence, owner, measure, confidence) in the report. Asked for in Figma: the same as a page: kind `roadmap` in `document-pages.md` in the references of `xnm-figma-production`. The table stays in the file it came from; the page shows horizons and themes. Then:
```
## Goals and scope of this roadmap
## Not on the roadmap, and why
## Dependencies and risks
## Next review date
```

---

## File: `references/team-plan.md`

# A plan for the team: a month or a quarter

Read this when findings, issues, feedback and topics are to become a plan that people work by, or when its state is to be told. A roadmap says which problems come first; this plan says who does what until when.

**Contents:** What is needed · Making it · The table · The state · Limits

## What is needed
Ask in one form, with fields: the period and its fixed dates · where the work comes from (reviews, issues, feedback, topics) · **who is there, for which kind of work, and how many days each really has** after meetings, leave and daily business. Nobody is given days that were not named. Not known: the plan has an order and no names.

## Making it
1. **Collect into one list;** doubles become one, with all sources. A wish becomes the problem behind it.
2. **Order** by `xnm-prioritization`: what harms or stops somebody first, then what others wait for, then worth against effort. Say what is left out.
3. **Cut** into pieces of half a day to five days with a result one can look at. Larger is cut again or called a topic with its next piece.
4. **Effort** comes from those who do the work. Until then a span, marked as a guess.
5. **Fill up to about three quarters of the days.** The rest goes to what nobody expects. It does not fit: show what falls out, never squeeze.
6. **Order by what waits for what;** one person on whom three things wait is named as a risk.
7. **Give each piece one name.** Propose by kind of work, and where somebody wants to learn something; the lead decides.

## The table
| Piece of work | Problem, source | Result | Who | Days | From, to | Waits for | State |
|---|---|---|---|---|---|---|---|

A sheet people can change. On top three to five lines: what the period is for, what will be different at its end, what is not done and why.

**A task for one person** holds: the problem and for whom · what is settled · what is open and theirs to decide · what to hand in, in which form, by when · who to ask · an example of good.

## The state
Every week the same five lines: done · in work, with what has changed against the plan · stuck, and who can loosen it · decisions needed · next. Dates that moved are shown beside the first ones. It tells of work, never of how somebody performs.

## Limits
No judgement of people, no ranking, no guess at who is fast. Days off and reasons for absence do not stand in the plan, only that somebody is not there.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
