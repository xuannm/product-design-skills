# xnm-prioritization

> Rank a given list of items (problems, findings, ideas, features) with an explicit method and criteria. Use when a team must choose what to do first. Not for placing work on a timeline with themes and owners (use xnm-ux-roadmap) or deciding the direction (use xnm-ux-strategy).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prioritization

Use when there is more to do than capacity allows and the choice should rest on stated criteria. The method matters less than agreeing the criteria before scoring and showing the evidence behind each score.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-prioritization.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project research
If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- The list of items, each with a one-line description.
- The goal the ranking serves and the constraints (time, people, deadlines).
- Evidence available per item: research, data, estimates.
- Who scores and who decides.

## Choose the method
| Method | How it works | Fits when |
|---|---|---|
| Impact–effort matrix | Place each item by its impact and the effort it needs; take high impact, low effort first | A quick, visual first cut with a group |
| Feasibility, desirability, viability scorecard | Score each item on whether it can be built, whether users want it, and whether it serves the business; sum the scores | Ideas early on, with several disciplines in the room |
| RICE | Reach × Impact × Confidence ÷ Effort | There is data for reach and a need to compare many items consistently |
| MoSCoW | Sort into must have, should have, could have, will not have this time | Scoping a release with stakeholders |
| Kano | Classify features by how their presence or absence affects satisfaction, from user survey data | Deciding which features satisfy, which are expected, and which do not matter; needs user data |
| MaxDiff | Many people choose the most and least important item in small sets; the score is relative to the list | Eight items or more and about 200 people to ask; gives the user side only, never effort or duties. `maxdiff.md` in the references of `xnm-survey-design` |

State which method is used and why it fits the context and the team.

Confidence in RICE is a planning figure of the team: fix before scoring which percentage stands for which kind of evidence, and keep the level from `xnm-research-review` (strong to insufficient) in words beside it. It never becomes a statement about the research.

## Process
1. Agree the criteria and the scale, with a definition for each score value, before scoring anything.
2. Score each item, writing the evidence beside each score. A score with no evidence is marked as a guess, and its confidence lowered.
3. Rank, then look at the result critically: does anything rank high only through one generous guess? What changes if the least certain scores move by one step?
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
## Decision: do now, do later, not doing, with owners
```

**Sources:** RICE: Intercom, "RICE: Simple prioritization for product managers". The other methods are common practice; the rules are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
