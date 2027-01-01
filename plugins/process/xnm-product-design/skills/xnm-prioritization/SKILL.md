---
name: xnm-prioritization
description: "Rank a given list of items (problems, findings, ideas, features) with an explicit method and criteria. Use when a team must choose what to do first. Not for choosing between designs of the same thing (xnm-review-orchestrator), placing work on a timeline with themes and owners (xnm-ux-roadmap) or deciding the direction (xnm-ux-strategy)."
user-invocable: false
---

# Prioritization

Use when there is more to do than capacity allows and the choice should rest on stated criteria. The method matters less than agreeing the criteria before scoring and showing the evidence behind each score.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-prioritization.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The list of items, each with a one-line description.
- The goal the ranking serves and the constraints (time, people, deadlines).
- Evidence available per item: research, data, estimates.
- Who scores and who decides.

## Choose the method
| Method | How it works | Fits when |
|---|---|---|
| Impact–effort matrix | Place each item by its impact and the effort it needs; take high impact, low effort first | A quick, visual first cut with a group |
| Feasibility, desirability, viability scorecard | Score each item on whether it can be built, whether users want it, and whether it serves the business. One that fails a side outright is out, or gets a test first; sum only the rest | Ideas early on, with several disciplines in the room |
| RICE | Reach × Impact × Confidence ÷ Effort | There is data for reach and a need to compare many items consistently |
| MoSCoW | Sort into must have, should have, could have, will not have this time | Scoping a release with stakeholders |
| Kano | Classify features by how their presence or absence affects satisfaction, from user survey data | Deciding which features satisfy, which are expected, and which do not matter; needs user data |
| MaxDiff | Many people choose the most and least important item in small sets; the score is relative to the list | Eight items or more and about 200 people to ask; gives the user side only, never effort or duties. `maxdiff.md` in the references of `xnm-survey-design` |
| Cost of delay, WSJF | What each week without it costs, set against how long it takes | Dates, seasons, one team for many things. `references/waiting-and-cutting.md`, also for cutting a first release |

State which method is used and why it fits the context and the team.

Confidence in RICE is a planning figure of the team: fix before scoring which percentage stands for which kind of evidence, and keep the level from `xnm-research-review` (strong to insufficient) in words beside it. It never becomes a statement about the research.

## Process
1. Agree the criteria and the scale, with a definition for each score value, before scoring anything. Each criterion once: two names for one thing count it twice.
2. Score each item, writing the evidence beside each score. A score with no evidence is marked as a guess, and its confidence lowered.
3. Rank, then look at the result critically: does anything rank high only through one generous guess? What changes if the least certain scores move by one step, or if a criterion counts more or less? Items closer than that are level: say so, no decimals.
4. Note dependencies that override the ranking.
5. Record what was decided and what was dropped; a choice that is costly, disputed or hard to undo with `xnm-design-decision-record`.

## Rules
| Code | Rule |
|---|---|
| PRI-01 | Criteria and scales are fixed before scoring |
| PRI-02 | Every score cites evidence or is marked as a guess |
| PRI-03 | Effort estimates come from the people who will do the work |
| PRI-04 | Impact on users rests on research, not on the scorer's preference |
| PRI-05 | The ranking is an input to a decision; the decision and its owner are recorded |
| PRI-06 | Items that are legally or ethically required are not traded against convenience |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Criteria | Agreed after seeing the scores | Criteria and what each score value means, fixed before scoring |
| Score | "Impact: 5" with no reason | "Impact: 5: people lose what they typed and start again (seen with 3 of 8 participants). Reach: 31 tickets in June." How bad and how many stand apart; a guess is marked as a guess |
| Effort | Estimated by the person who wants the item | Estimated by the people who will build it |
| Result | A ranked list presented as the decision | The ranking, which ranks depend on guesses, and the decision taken by its owner |
| Method | RICE for five ideas in a workshop | A method that fits: a quick impact and effort grid for a first cut, RICE where reach data exists |

## Output
```
# Prioritization – <list> – <date>
Method and why · Criteria and scales · Who scored
## Scored table (item, scores, evidence per score, total, rank)
## Sensitivity: which ranks depend on guesses
## Dependencies and constraints that change the order
## Decision: do now, do later, not doing, with owners (in a list of requirements: in this version, Won't this time, Deprecated)
```

**Sources:** RICE: Intercom, "RICE: Simple prioritization for product managers". The other methods are common practice; the rules are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
