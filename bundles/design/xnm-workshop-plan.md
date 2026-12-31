# xnm-workshop-plan

> Plan a design workshop. Use when a group must reach a shared output in limited time. Not for generating ideas with the assistant (xnm-ideation) or running a critique of work in progress (xnm-design-critique-session).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Workshop Plan

Use when the result needs several people in one session: alignment, shared understanding, ideas, or a decision. A workshop is justified only by an output that the group could not produce separately. If a document and comments would do, say so.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-workshop-plan.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `plan`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
