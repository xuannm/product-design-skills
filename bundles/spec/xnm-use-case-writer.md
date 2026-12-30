# xnm-use-case-writer

> Write, normalise and present use cases. Use to describe how actors reach a goal. Not for the map of actors and goals with its use-case diagram (use xnm-use-case-model), the screen-by-screen spec with requirement IDs (use xnm-spec-writer), or hunting missing cases in an existing flow (use xnm-abnormal-case-finder).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Use Case Writer

Use when the user wants to write new use cases, normalise old ones, review whether use cases are complete, or present use cases to the team (table, diagram, storyboard). Applies to any app, web or embedded UI.
To find missing abnormal cases, also use `xnm-abnormal-case-finder`.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-use-case-writer.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- Sources: Word specs, Figma UX (flow, prototype), meeting notes, or a verbal description.
- Feature code (for example `ONB`, `PAY`, `SRCH`), REQ-ID / ScreenID convention if any.
- Desired presentation (ask if unclear): Excel table, document (doc / Word / Markdown), FigJam diagram, flow boards in Figma.

## Standard use case template
```
UC-<FEAT>-<nn>  <Name: verb + object, e.g. "Play a playlist from the phone">
Channel: App | Web | Device / embedded UI | Voice
Primary actor: End user (which role) | Admin | Support agent | System
Secondary actors: other devices, cloud, third-party services…
User goal: <one sentence>
States allowed: <the product, device or account states in which the UC is available>   ← state how behaviour differs
Preconditions: <…>
Trigger: touch | voice | hardware button | system event | notification | schedule
Main flow:
  1. <Actor> <action> → [ScreenID]
  2. System <response> → [ScreenID]
  …
Alternative flows: A1 (at step n) <condition> → <steps> → return to step m / end
Exception flows: E1 (at step n) <error/incident> → <system handling> → <final state>
Interruptions: incoming call, system alert, app sent to the background, connection lost midway → behaviour + how to resume
Postconditions: success / failure
Non-functional requirements: response time, maximum steps, accessibility
Links: REQ-… · ScreenID · main StringIDs
Acceptance criteria: Given / When / Then (at least 1 for the main flow, 1 for each E)
Priority: Must / Should / Could · Frequency of use: high / medium / low
```

## Writing rules
- One action by one actor per step; no detailed UI description (colour, position) in a flow, only a pointer to the ScreenID.
- Every UC has the "States allowed" line, and a flow for a state change in the middle of the task where one can happen.
- The UC name is the user's goal, not a screen name.
- Never invent system behaviour the source does not state: write `[TO CONFIRM: …]`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Goal | "UC-03: Settings screen" | "UC-03: A team lead moves a task to another day" (an actor reaching a goal) |
| Step | "The user clicks the blue button top right." | "The lead chooses the new day." (intent, not the interface) |
| Exception | "On error, show an error." | "3a. The save fails: the system keeps the task on its original day, says so, and offers Retry." |
| Precondition | "The system works." | "The lead is signed in and has edit rights on the plan." |
| Scope | One use case for the whole feature | One goal per use case; alternatives and exceptions as numbered branches of the step they leave |

## Reviewing existing use cases
| Code | Check | Level |
|---|---|---|
| UC-01 | The states in which the UC is allowed, and how behaviour differs, are missing | M |
| UC-02 | No exception flow, or only a generic "show an error" | M |
| UC-03 | No interruption handling | M |
| UC-04 | A step has no link to its evidence, or the link points to nothing that exists. A step with something on screen links to a ScreenID in Figma; a spoken step links to the turn of the dialogue or the prompt ID; a background step links to the event or the requirement. A step with nothing on screen needs no ScreenID | M |
| UC-05 | No link to a REQ / a REQ with no UC | m |
| UC-06 | Several goals mixed in one UC → propose a split | m |
| UC-07 | Acceptance criteria not testable | m |
| UC-08 | Two UCs with conflicting behaviour on the same screen | M |

## Presentation
1. **UC catalogue** (Excel / doc): `UC-ID | Name | Channel | Actor | States allowed | Priority | No. of A | No. of E | REQ | ScreenID | Status (Draft/Review/Approved)`. Second sheet: detail of each UC in the template.
2. **UC × state matrix** (the product's own states as columns): each cell is Allowed / Limited / Locked. Lets the team see restrictions at a glance.
3. **FigJam diagram** (load the Figma diagram guidance first): flowchart for the main flow + A/E branches; sequence diagram when several systems are involved (client ↔ server ↔ third party). One diagram per UC, diagram name = UC-ID.
4. **Flow boards in Figma** (only when the user agrees to write to the file; load the Figma writing guidance first): an overview of the UCs on one page, then one board for each UC: its screens in step order from left to right, arrows from the control that is used, A/E branches in one row below, trigger and result beside it. Steps that several UCs share are drawn once and linked. Never one long flow for the feature; never edit the original screens. Rules and script: `flow-pages.md` in the references of `xnm-figma-production`; without that skill what stands here is enough.

End with the open questions and the UCs still missing (suggest running `xnm-abnormal-case-finder`).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
