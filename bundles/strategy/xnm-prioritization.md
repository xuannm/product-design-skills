# xnm-prioritization

> Rank a given list of items (problems, findings, ideas, features) with an explicit method and criteria. Use when a team must choose what to do first. Not for placing work on a timeline with themes and owners (use xnm-ux-roadmap) or deciding the direction (use xnm-ux-strategy).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Prioritization

Use when there is more to do than capacity allows and the choice should rest on stated criteria. The method matters less than agreeing the criteria before scoring and showing the evidence behind each score.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-prioritization.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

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
