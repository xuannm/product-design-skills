# xnm-spec-writer

> Write or complete the spec for an app, web or embedded UI from Figma: screens, requirements with IDs, states, acceptance criteria. Use when a design must be handed to developers and testers. Not for analysing raw needs (xnm-requirements-analysis), actor-goal flows (xnm-use-case-writer), missing cases (xnm-abnormal-case-finder) coverage (xnm-spec-traceability) a design-system component (xnm-component-spec) or designing from engineering documents (xnm-technical-input-to-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Spec Writer

Use when the user wants to create a spec from a Figma design, fill in missing spec parts (often after `xnm-spec-traceability` reports TRACE-04), or normalise an old spec to one template. This is the document developers read to code and testers read to write test cases.

It has two modes. Say which one is running.

- **Light mode (default):** a spec per screen with REQ-IDs. For teams that do not run a formal requirements chain.
- **V-model mode:** a full Functional Requirements Specification (FRS / SRS), level 3 of the left branch of the V-model. Choose it when the user mentions V-model, ASPICE, FRS/SRS, or already has a system requirements specification (SysRS). The output is `FRS-<FEAT>.md`, using the project's template if it has one.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-spec-writer.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Project research
If the project keeps research (conversation, instructions, files), look up the few choices this work turns on, up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the references of `xnm-research-repository`.

## Inputs
- Figma UX link (flow, prototype) and UI link with `node-id`.
- Existing spec (if any) to keep IDs and style; the ID convention (default `REQ-<FEATURE>-<nnn>` in light mode, `FR-<FEAT>-<SCREEN>-<nnn>` in V-model mode); the ScreenID/StringID convention.
- Analysed requirements, business rules, non-functional requirements and use cases, if there are any: they are kept with their IDs and words, new ones continue the count, and a `Draft` is marked as one. Asked for none and none came: say that the requirements were read from the design.
- Translation Excel to get StringIDs.
- V-model mode also takes: the SysRS, use cases, and the alert or notification table if the product has one.
- Desired format: Word (.docx), a doc, Markdown or Excel. Ask if unclear. V-model mode defaults to Markdown.

## Process
1. `get_metadata` → list of screens and flow order; `get_screenshot` for each screen; `get_design_context` when element detail is needed (load the Figma design-to-code guidance first).
2. Write each screen to the template of the mode.
3. Where a design does not show something (timeouts, limits, backend logic): write `[TO CONFIRM: specific question]` (light) or `[TBD – who – by when]` (V-model); never invent a value.
4. End of document: open questions, grouped by who must answer (PO, dev, client, legal).

### No design yet: written from needs
Here steps 1 to 3 do not fit. A spec from needs is good when **every path is closed**: the builder never meets a case with no answer.

- **Walk each thing people handle** (an order, a job, a booking) from its first entry to its end, and give every state a way out. A waiting state (for an answer, a payment, a part, a collection) has a time limit, and says what happens when nobody answers, what is owed or given back then, and who is told. Also: refused half-way, called off, found impossible, more or less than agreed, comes back for another cause, entered by staff for somebody on the phone or at the counter.
- **What somebody said holds,** also where you would do otherwise or it is hard to keep: it is built, and your doubt is one line to them. What is done today is the next best source.
- **What the sources leave open gets one answer,** written as a rule like the others and marked `[PROPOSED]` at its place; never a second "for now" behaviour beside it, never "waits for the decision". Where it touches money, goods, rights or a promise, the answer is the one that can still be put right afterwards: hold the payment and show it on a list, never pay, charge or refuse on a guessed or averaged value; and it stands at the top. No new fee, fine, limit or procedure of your own. `[TO CONFIRM]` is for a fact somebody else knows.
- **At the top, for the person who signs,** in plain words and seldom more than six lines: what was contradicted or open and touches money, customers or rights; your answer, the other choice, what each does to the people concerned. Both values of a contradiction stand there. Small proposals are only marked at their place.
- **Then:** scope and who may do what; the states with their ways out; the rules with worked amounts just before, at and after each limit; the requirements with the check beside each; the texts people get. Each thing once. No list of elements, no screens made up.
- A length the user named counts as a requirement: count the words, and cut explanation before rules.

A feature that the team reads as flows in Figma can carry its rules, data and criteria beside the screens: `flow-specs.md` in the references of `xnm-figma-production`. Use one of the two as the source, not both.

## Rules for both modes
- **After each action** the spec says where one lands, how the result is seen, and what of the place before is kept (`after-the-action.md` in the references of `xnm-interaction-flow-design`).
- **Pictures** to hand over: format by kind, widths, cut, words, what if it fails: `references/images.md`.
- One behaviour per requirement, using "shall" (mandatory) / "should" (recommended); no vague words ("fast", "friendly"), no "etc.", no "if needed", without a measure.
- **Accessibility is behaviour and stands in the spec,** not only in a review after the build: for each control its name, role, states and how it is used without a pointer; for each screen its title, the order of focus, where focus goes after an action, and what is announced when something changes by itself; what happens with enlarged text; which time limits can be extended. Take it from the notes of the designer or from `xnm-accessibility-review`. What nobody decided is `[TO CONFIRM]`, never left out.
- Reference StringIDs instead of copying display text; if a text is not in the Excel yet, list it in the appendix "New strings to translate".
- Do not describe colour or size (that belongs to the design system or the technical design) unless it is a safety requirement, such as a warning colour.
- Keep old IDs when updating; a dropped requirement is marked `Deprecated`, and its ID is never reused. A rule is named by its `BR-` ID; its number is not copied into five places.
- `[Mandatory]` (shall) is what is agreed for this version, whatever its rank (Must, Should); `[Recommended]` (should) only what may be left out without a new agreement. A legal duty is always mandatory.

## Weak and strong requirements
| | Weak | Strong |
|---|---|---|
| Not testable | "The list shall load quickly." | "REQ-LST-004 [Mandatory] When the list is opened, the system shall show the first 20 items within 2 s on the reference device. `[TO CONFIRM: the reference device and the 2 s target]`" |
| Several behaviours | "The system shall validate the form, save it and notify the user." | Three requirements, each with its own ID |
| Design written as a requirement | "The Save button shall be blue and 48 px high." | "REQ-FRM-010 The system shall offer a Save action on every step. (Appearance: design system, Button/Primary.)" |
| An invented value | "The session shall expire after 15 minutes." (not in the design) | "The session shall expire after `[TO CONFIRM: duration, owner: security]` of inactivity." |
| Only the happy path | "The user shall be able to upload a photo." | Plus: too large, wrong format, no permission, no connection, upload interrupted, each as its own requirement |
| Accessibility | "The screen shall be accessible." | "REQ-FRM-014 When saving fails, the system shall move focus to the first field with an error and announce its message." |
| Vague condition | "If necessary, a warning shall be shown." | "When the remaining storage is below 5%, the system shall show warning STR-STO-003." |
| The user as subject | "The user shall enter a valid email." | "The system shall reject an email address that fails the format check and show STR-ERR-012 next to the field." |

Write requirements about what the system does, in a form a tester can turn into a pass or fail. `references/requirements-examples.md` has the sentence patterns, a worked screen in light mode, acceptance criteria, and the words to avoid.

## Light mode: template for each screen
```
### <ScreenID> <Screen name>
Purpose: <one sentence>
Entered from: <screen / event> · Exits to: <…> · Figma: UX <node link> · UI <node link>

Elements
| # | Element | Type | Content / StringID | Action | Display condition |

Requirements
REQ-<F>-<nnn> [Mandatory] The system shall … (one testable behaviour per REQ)

States
Default · Loading · Empty · Error (each error type) · Offline · Disabled · Light/Dark · any state the industry pack requires

Accessibility
Title · Order of focus · Name and role of each control that is not plain text · Announced without moving focus · Enlarged text · Reduced motion

Interruptions
Incoming call · System alert · App sent to the background · Connection lost → behaviour and how to return

Acceptance criteria
AC-<F>-<nnn>-<n> Given … when … then … (the number of its REQ, then a count)
```

Light mode output: scope, flow diagram (optionally FigJam), a spec per screen, **requirements without a screen** (a rule, a message or email, a record, an interface, a quality, a legal duty: ID, text, what it applies to, criterion or check), the requirements received that are not in this version, with the reason, the new-strings appendix, the open-questions list. State clearly which parts are inferred from the design and need PO confirmation.

## V-model mode: FRS structure
1. **Feature overview**: purpose, channel, SysReqs covered, version scope.
2. **Feature state machine**: states, transition events, guard conditions, actions; a transition table + a diagram (Mermaid stateDiagram in Markdown; FigJam if needed).
3. **Functional requirements by screen** (one section per ScreenID): purpose, entry/exit conditions, element table (element ID, type, content/StringID, data source, action, display condition, state), behaviour by product state, interruptions, errors.
4. **Cross-screen functional requirements**: navigation, state persistence, sync between channels, alerts, voice.
5. **Error handling and abnormal cases** (from `xnm-abnormal-case-finder`): a table of condition → behaviour → message (StringID) → recovery.
6. **Data**: entities, attributes, units, value ranges, rounding, value when no data ("--").
7. **Software-level non-functional requirements**: response time per action, refresh rate, list limits, memory.
8. **L10N**: StringIDs used, MaxChars, RTL.
9. **Traceability**: tables FR → SysReq, FR → ScreenID/node-id, FR → UC.

### Attributes of each FR
`FR-<FEAT>-<SCREEN>-<nnn>` · EARS statement (as in the SysRS, but at software level: "The app shall…", "The web client shall…") · Parent SysReq · ScreenID / node-id · Condition (product state) · Priority (Must / Should / Could / Won't this time) · Verification method · Acceptance criterion (`AC-…-<n>`, Given/When/Then) · Status (Draft / Verified / Validated by / Agreed in v<n> by <name, date> / Deprecated).

Every behaviour visible in Figma must have an FR; every FR must have a parent SysReq (otherwise it is gold-plating → ask the PO).

### FRS review checklist
| Code | Check |
|---|---|
| FRS-01 | Every FR follows EARS and has a G/W/T acceptance criterion |
| FRS-02 | Every FR has a parent SysReq; every SysReq allocated to this software has ≥ 1 FR |
| FRS-03 | The state machine is complete: every state has a way out, except final states, which are marked as final; every event is handled in every state or marked "ignored"; where two events can arrive together, the spec gives the order of priority, what is cancelled and the result the user can observe |
| FRS-04 | Every ScreenID in Figma has an FRS section and vice versa (run `xnm-spec-traceability`) |
| FRS-05 | Every Critical/Major abnormal case has an FR handling it |
| FRS-06 | StringIDs exist in the Excel; no hard text |
| FRS-07 | No vague words, no "etc.", no "if needed" |
| FRS-08 | Measures have units and tolerances |
| FRS-09 | Every control has a name, a role and a way to use it without a pointer; every change that comes by itself says whether it is announced |

V-model mode output: `FRS-<FEAT>.md`, the SysReq→FR→Screen matrix (Excel), the state diagram, the TBD list. The "PO to confirm" part is kept separate.

---

## File: `references/images.md`

# Pictures in a hand-over

For: which format, how large, how cut, what if it fails. The project's list of browsers, its design system and its budget go before what stands here. Which picture at all: `imagery-and-motion.md` in the references of `xnm-art-direction`.

| Picture | Usually | Look at |
|---|---|---|
| sign, logo, simple drawing | vector (SVG) | very detailed drawings become heavy: compare with a picture made of points |
| photo | AVIF or WebP, with JPEG for browsers that need it | faces, skies, dark parts, by eye on a device |
| picture of a screen, thin text | lossless: PNG or WebP | sharp text; is text of the page better? |
| moving, short | video or animated WebP; not GIF | can be stopped; quiet for those who asked for less motion |
| pattern, colour run | drawn by code | |

What browsers can show changes: look at the present state for the versions of the project (MDN, *Image file type and format guide*; Can I use). **No single format is best, and no single number of kilobytes fits an icon and a photo across the page.**

**Size.** For each place: how large it is shown in each window, and once more for sharp screens; two or three widths, the browser chooses. A budget is set for the **page on the slowest usual connection**, by the project; the picture seen first gets the largest part.

**Cut.** State for each place: proportion, what must stay in view (point or area), what happens with a very high or very wide picture. Text is not part of the picture. Uploaded by users: any proportion, turned, tiny, empty.

**Loading.** Room is kept, so that nothing jumps. The one seen first is not put off; those further down come when needed. Meanwhile a plain ground; **failed:** a neutral stand-in with the text, and whatever one can do with the thing still works.

**In words.** What it is for here: the product and what sets it apart; nothing for a mere ornament; for a diagram the finding, and the data beside it.

**Other languages and places.** Text in pictures, hands, flags, money, clothes, direction of reading. Signs that show a direction are mirrored, logos and clocks are not (`xnm-rtl-ltr-bidi-review`).

**As a family.** One grid, one thickness of line, one kind of corner for signs; for drawings and photos the same light, colours and nearness. Who may add one, where the sources lie, what the licence allows.

| Name | Place | Shown at (widths) | Files | Cut, point of view | In words | Fails | Source, licence |
|---|---|---|---|---|---|---|---|

---

## File: `references/official-documents.md`

# The official documents: UX and UI

Read this when an agreed design is to be released as documents that other teams build, test and translate from. The screens are finished first (WF-13 of `xnm-design-workflows`); a document does not settle what the design left open.

**Contents:** Two documents · What stands in both · Before the release · Releasing · Form

## Two documents, one truth
| | UX document | UI document |
|---|---|---|
| Answers | What happens, when and why | What it looks like, exactly |
| For | Engineering, test, product, translation | UI production, front end, test |
| Holds | Purpose and scope · who and when · the flow with every branch · each screen with its states, rules, conditions and limits · what happens when something fails · texts with IDs · what is locked or hidden when | Each screen in every state and theme · parts used, with variant · styles and variables by name · sizes, spacing and behaviour where a part does not say them · pictures, icons, motion · what changes with size and language |
| Is the source for | behaviour, texts | appearance |

**Say each thing once.** The UI document names the screen ID and points to the behaviour; it does not tell it again. Where the two differ, the table says which one holds. A placeholder in the UI document is allowed for a text that lives in the UX document, with its ID: then nobody takes it for the text.

## What stands in both
- **First page:** name, version, date, status, who released it, what it holds for (products, markets, versions of the software).
- **History:** version, date, what changed, why, who. The newest first.
- **List of the screens** with IDs, and where each stands in the other document.
- **Open points** with the person who can close them. An official document may have open points; hidden ones it may not.

## Before the release
| Check | By |
|---|---|
| Every screen and state of the UX stands in the UI, and the other way round, under the same ID | `xnm-spec-traceability` |
| No placeholder, no draft, no "Label" left, except texts that point to their ID | search in both files, also inside components |
| Same words for the same thing; English without faults | `xnm-writing-review` |
| Parts and values come from the system | `xnm-design-system-lint` |
| Forgotten cases | `xnm-abnormal-case-finder` |
| Requirements that can be tested | the rules of this skill |

What fails is mended or stands under the open points. A rule of the market, the law or safety is confirmed by the people responsible, by name.

## Releasing
Freeze it (`xnm-design-baseline`), write what changed since the last one (`xnm-design-change-log`, `xnm-design-release-notes`), hand the texts to translation. "Released" is said by a person. After that: "After the release" in `topic-life.md` of `xnm-design-workflows`.

## Form
Where the team keeps its documents. In the design file: pages by `document-pages.md` and flows by `flow-specs.md` of `xnm-figma-production`. As a document: the templates of this skill. Parts that are only for work (trials, old versions, notes) do not stand in an official document.

---

## File: `references/requirements-examples.md`

# Requirements: patterns, a worked screen and acceptance criteria

Read with `xnm-spec-writer`. The product is an invented app that helps small teams plan their week.

## Sentence patterns (EARS)

| Pattern | Form | Example |
|---|---|---|
| Ubiquitous | The system shall … | The system shall show each task's owner on the plan screen. |
| Event | When <trigger>, the system shall … | When the user moves a task to another day, the system shall save the change and show the new day within 1 s. |
| State | While <state>, the system shall … | While the device is offline, the system shall show the last synced plan and mark it "Not synced". |
| Optional feature | Where <feature is present>, the system shall … | Where the team has enabled workload limits, the system shall mark a person whose tasks exceed the limit. |
| Unwanted behaviour | If <condition>, then the system shall … | If saving a change fails, then the system shall return the task to its original day and offer Retry. |
| Combined | While <state>, when <trigger>, the system shall … | While a sync is in progress, when the user edits a task, the system shall queue the edit and apply it after the sync. |

One pattern, one behaviour, one ID. If a sentence needs "and", it is usually two requirements. One result and how it is shown may stand together ("save the date and show the card in that day"); two results that can fail apart may not ("cancel the appointment" and "start the refund").

## A worked screen (light mode)

```
### PLN-020 Week plan
Purpose: show the team's tasks for one week and let the lead move and reassign them.
Entered from: PLN-010 Home, notification "Plan changed" · Exits to: TSK-030 Task detail · Figma: UX <link> · UI <link>

Elements
| # | Element | Type | Content / StringID | Action | Display condition |
| 1 | Week selector | control | STR-PLN-001 | Previous / next week | Always |
| 2 | Day column | list | date | – | One per working day `[TO CONFIRM: are weekends shown?]` |
| 3 | Task card | card | title, owner, status | Tap: open TSK-030. Long press: move | One per task |
| 4 | Load marker | badge | STR-PLN-014 | – | Where workload limits are enabled and the person is over the limit |

Requirements
REQ-PLN-020 [Mandatory] When PLN-020 opens, the system shall show the current week.
REQ-PLN-021 [Mandatory] When the user moves a task card to another day, the system shall save the new date and show the card in that day.
REQ-PLN-022 [Mandatory] If saving the move fails, then the system shall return the card to its original day and show STR-ERR-005 with a Retry action.
REQ-PLN-023 [Mandatory] While the device is offline, the system shall show the last synced plan with the label STR-PLN-020 and the time of the last sync.
REQ-PLN-024 [Recommended] When a task is moved, the system should notify its owner. `[TO CONFIRM: channel and timing, owner: PO]`

States
Default · Loading (skeleton for cards) · Empty week (STR-PLN-030 with an Add action) · Error (plan could not be loaded: STR-ERR-001, Retry) · Offline · Read-only (member without edit rights) `[TO CONFIRM: is read-only drawn?]`

Interruptions
App sent to the background during a move → the move is completed or reverted, never left half done · Connection lost during save → REQ-PLN-022

Acceptance criteria
AC-PLN-021-1 Given a week with a task on Tuesday, when the lead drags it to Thursday, then the card appears under Thursday and remains there after the screen is reopened.
AC-PLN-022-1 Given the server rejects the save, when the lead drags a task to Thursday, then the card returns to Tuesday and STR-ERR-005 is shown with Retry.
AC-PLN-023-1 Given the device is offline, when PLN-020 opens, then the last synced plan is shown with "Not synced" and the last sync time.
```

## Acceptance criteria

- One criterion checks one outcome; a requirement usually needs one for the normal case and one for each failure.
- Given: the starting state, concrete enough to set up. When: one action or event. Then: what can be observed.
- No "should work correctly", no "as expected": name what is seen.
- Use real values at the edges: 0 items, 1 item, the maximum, a name of 60 characters, the longest translation.

## Words to avoid, and what to write instead

| Avoid | Because | Write |
|---|---|---|
| fast, quickly, responsive | No measure | A time, a device, a condition |
| user-friendly, intuitive, simple | Not testable | The behaviour that makes it so |
| etc., and so on, such as (in a requirement) | The list is open | The full list, or a reference to where it is kept |
| if needed, where appropriate | Who decides? | The condition |
| support, handle, manage | Says nothing observable | What the system shows or does |
| should (when it is mandatory) | Ambiguous force | shall for mandatory, should only for recommended |
| the user shall | Tests the person | What the system does in response |

## What specs most often leave out

Limits (length, count, size) · what happens at the limit · timeouts · concurrent edits by two people · permissions and the read-only view · first use and the empty state · returning after an interruption · the state after an error (what is kept, what is lost) · time zones and dates across midnight · the text of every message. Each becomes a requirement or a `[TO CONFIRM]` question; none is filled in by guessing.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
