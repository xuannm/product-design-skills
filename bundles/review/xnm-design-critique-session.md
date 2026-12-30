# xnm-design-critique-session

> Facilitate a design critique meeting. Use when a team reviews work in progress together. Not for a review done by the assistant alone (use xnm-heuristic-evaluation or xnm-visual-design-review), and not for other kinds of group session (use xnm-workshop-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Critique Session

Use when a team needs to run or record a design critique, or when a designer wants the AI to act as a disciplined critic before presenting a design. Unlike an audit (finding defects against rules), a critique discusses **whether the design meets its goals, and why**.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-design-critique-session.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Project research
Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Critique principles (drawn from Discussing Design by Connor & Irizarry, and studio practice)
1. Start from the **goals and constraints**: which persona, which job, context of use, technical/legal constraints. Without goals there is nothing to critique against.
2. The designer states **what feedback is wanted** and the stage (exploration / fixing the flow / visual polish). No visual comments while the flow is under discussion.
3. Feedback follows the formula: **Observation** (I see…) → **Link to the goal** (this affects goal X because…) → **Question or suggestion** (have you considered…?). Avoid "I like / I don't like".
4. Separate 3 kinds of content: **evidence** (rules, data, research), **expert judgement**, **personal preference**. Only the first two feed decisions.
5. The designer **does not have to defend on the spot**; they note, ask for clarification, and decide later.
6. End with **decisions and actions**, not a list of opinions.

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
| 15–40 | Feedback by the formula, from the big goals → details; the facilitator groups by theme |
| 40–50 | Classify: evidence / judgement / preference; identify what needs more research |
| 50–60 | Decisions, actions, owners, next session |

## When the AI acts as the critic
- Read the goals first; if they are missing, ask 1–2 questions before looking at the design (`get_screenshot`).
- Give at most 5–7 points, ordered by effect on the goals; each follows observation → goal → question/suggestion, labelled evidence / judgement.
- Name at least 2 things the design does well and why (to keep them through revisions).
- Propose alternatives as "what if…" questions, never as impositions.
- Pass measurable defects to the matching audit skill instead of discussing them in the critique.

## Record (output)
```
# Critique – <design> – <date>
Goal · Persona · Context · Stage · Questions to answer · Participants
## Feedback by theme
| # | Observation | Link to the goal | Question / suggestion | Kind (evidence / judgement / preference) | Raised by |
## What works and should be kept
## Decisions
## Actions (what, who, by when)
## Research / data needed before deciding
## Unresolved views (recorded, not forced to a close)
```
Keep the record in the project so the next critique can read earlier decisions.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
