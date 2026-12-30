# xnm-workshop-plan

> Plan a design workshop. Use when a group must reach a shared output in limited time. Not for generating ideas with the assistant (use xnm-ideation) or running a critique of work in progress (use xnm-design-critique-session).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Workshop Plan

Use when the result needs several people in one session: alignment, shared understanding, ideas, or a decision. A workshop is justified only by an output that the group could not produce separately. If a document and comments would do, say so.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-workshop-plan.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- The goal, and the concrete output expected at the end.
- Participants: roles, number, who decides, known tensions.
- Time, place or remote tool, and the material already available (research, data, drafts).

## Process
1. **Goal and output.** "By the end we will have <artefact>, so that <next step> can start." One goal per workshop.
2. **Type.**
   | Type | Output |
   |---|---|
   | Discovery | Shared view of the problem, knowns and unknowns |
   | Empathy or mapping | A journey map, a service blueprint, personas grounded in research |
   | Ideation | Many ideas, narrowed to a few directions |
   | Prioritization | A ranked list with the criteria used |
   | Critique | Feedback against goals, with decisions |
3. **Participants.** Those who hold the knowledge, those who will do the work, and the decider; keep the group small enough for everyone to contribute, and split larger groups into teams.
4. **Agenda.** Open (goal, rules, warm-up) · diverge (people work alone first, then share) · converge (group, discuss, decide) · close (decisions, owners, next steps). Each activity has a purpose, instructions in one sentence, a time box and an output. Plan breaks, and a buffer of about a fifth of the time.
5. **Materials.** For a room: wall space, notes, pens, printed research. Remote: the board prepared in advance with a frame per activity, an example in each, and a place to park off-topic items. Where a whiteboard tool is connected and the user agrees, build the board.
6. **Pre-work.** What participants read or bring, sent with the agenda.
7. **Facilitation notes.** How to give quiet people room (silent writing before talking), how to handle a dominant voice or the highest-paid opinion (vote before discussion), what to do when time runs out (which activity to cut).
8. **Capture and follow-up.** Photograph or export every output; send a summary within a day: decisions, owners, dates, open questions.

## Rules
| Code | Rule |
|---|---|
| WS-01 | The workshop has one goal and a named output |
| WS-02 | Every activity produces something the next one uses |
| WS-03 | Individual work comes before group discussion |
| WS-04 | Decisions made in the room are written down with an owner before people leave |
| WS-05 | Research evidence is in the room; opinions do not replace it |
| WS-06 | The plan fits the time: the timings add up, with breaks and buffer |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Goal | "Align on onboarding." | "By the end we have a ranked list of the five onboarding problems to solve this quarter." |
| Agenda item | "Discussion (60 min)" | "Silent writing, 8 min: one problem per note. Output: notes on the board." |
| Timing | Activities fill the whole slot | Breaks, and about a fifth of the time held back for overruns |
| Participation | Open discussion from the start | Individual work first, then sharing, so that quiet people contribute |
| Decision | "We'll follow up." | Decisions written with an owner and a date before people leave |
| Size | 25 people in one conversation | Teams of four to six, each with its own board area |

## Output
```
# Workshop plan – <goal> – <date, duration, place or tool>
## Goal and output · Why a workshop
## Participants and roles (facilitator, decider, note-taker)
## Pre-work
## Agenda (time, activity, purpose, instructions, output, materials)
## Board or room setup
## Facilitation notes and the cut list
## Follow-up template (decisions, owners, dates, open questions)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
