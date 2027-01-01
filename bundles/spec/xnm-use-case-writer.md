# xnm-use-case-writer

> Write, normalise and present use cases, and cut them into user stories. Use to describe how actors reach a goal. Not for the map of actors and goals with its use-case diagram (xnm-use-case-model), the screen-by-screen spec with requirement IDs (xnm-spec-writer), or hunting missing cases in an existing flow (xnm-abnormal-case-finder).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Use Case Writer

Use when the user wants to write new use cases, normalise old ones, review whether use cases are complete, or present use cases to the team (table, diagram, storyboard). Applies to any app, web or embedded UI.
To find missing abnormal cases, also use `xnm-abnormal-case-finder`.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-use-case-writer.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- Sources: Word specs, Figma UX (flow, prototype), meeting notes, or a verbal description.
- Feature code (for example `ONB`, `PAY`, `SRCH`), REQ-ID / ScreenID convention if any.
- Desired presentation (ask if unclear): Excel table, document (doc / Word / Markdown), FigJam diagram, flow boards in Figma.

## Standard use case template
```
UC-<FEAT>-<nn>  <Name: verb + object, e.g. "Play a playlist from the phone">
Channel: App | Web | Device / embedded UI | Voice
Primary actor: End user (which role) | Admin | Support agent | Time (a schedule) | Outside system   ← never the system that is described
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
Links: REQ-… · NFR-… · BR-… (name the rule, do not copy its number) · ScreenID · main StringIDs
Acceptance criteria: AC-UC-<FEAT>-<nn>-<n> Given / When / Then (at least 1 for the main flow, 1 for each A and each E)
Priority: Must / Should / Could / Won't this time · Frequency of use: high / medium / low
```

**User stories** for a backlog: `references/user-stories.md`.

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
1. **UC catalogue** (Excel / doc): `UC-ID | Name | Channel | Actor | States allowed | Priority | No. of A | No. of E | REQ | ScreenID | Status (Draft / Verified / Validated by / Agreed in v<n> by <name, date> / Deprecated)`. An existing catalogue keeps its own status words; an approval without a name and a date is asked about. Second sheet: detail of each UC in the template.
2. **UC × state matrix** (the product's own states as columns): each cell is Allowed / Limited / Locked. Lets the team see restrictions at a glance.
3. **FigJam diagram** (load the Figma diagram guidance first): flowchart for the main flow + A/E branches; sequence diagram when several systems are involved (client ↔ server ↔ third party). One diagram per UC, diagram name = UC-ID.
4. **Flow boards in Figma** (only when the user agrees to write to the file; load the Figma writing guidance first): an overview of the UCs on one page, then one board for each UC: its screens in step order from left to right, arrows from the control that is used, A/E branches in one row below, trigger and result beside it. Steps that several UCs share are drawn once and linked. Never one long flow for the feature; never edit the original screens. Rules and script: `flow-pages.md` in the references of `xnm-figma-production`; without that skill what stands here is enough.

End with the open questions and the UCs still missing (suggest running `xnm-abnormal-case-finder`).

---

## File: `references/user-stories.md`

# User stories out of what is there

Read when a team works with stories and use cases, requirements or a flow exist. A story is a small piece of work and a reminder to talk; it replaces neither the use case nor the rule. No source yet: `xnm-requirements-analysis` first.

```
US-<FEAT>-<nn>  <what somebody can do afterwards>
As <role in a situation>, I want <what to reach>, so that <what is better then>.
From: UC-… step/branch · REQ-… · rule BR-…
Done when: AC-US-<FEAT>-<nn>-<n> Given … when … then … (the good case, each branch taken in, the refusal)
Not in it: … · Open: …
```

1. **Cut along the use case.** The main flow, thin, from start to end, is the first story; then branches, exceptions and rules, each by itself. Not by screen, layer or profession: "database for bookings" gives nobody anything.
2. **Too large?** Cut by: branch · rule · kind of data · role · by hand first, by itself later. Each piece can be shown to somebody.
3. **A good one** stands by itself as far as possible, leaves the way open, is worth something to somebody, can be estimated by those who build it, is small, can be tested (INVEST).
4. **What belongs to all** (access, speed, privacy, logging) is part of "done" for every story, not a story for later.
5. **Afterwards count back:** every branch and rule of the use case has a story or stands under "not now". A list of stories hides what is missing.

| Weak | Strong |
|---|---|
| "As a user I want a filter so that I can filter." | "As a volunteer at the desk I want to see only tools that are back, so that I promise nobody one that is out." |
| "As the system I want to send a mail" | the person who gets it, and what for; else a rule or a technical task, called so |
| Done when: "works well" | "Given the tool is out, when I open the list, then it is not in it" |

"So that" not in the source: a question, not an invention. Estimates come from the team. Acceptance criteria in depth: `requirements-examples.md` in the references of `xnm-spec-writer`.

**Sources:** INVEST: Bill Wake, "INVEST in Good Stories, and SMART Tasks" (2003). A card as a promise to talk: Ron Jeffries, "Essential XP: Card, Conversation, Confirmation" (2001). Counting back is ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
