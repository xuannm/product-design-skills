# xnm-technical-input-to-design

> Design within what the product can really do: read engineering documents (API and signal lists, sequence and state logic, limits, error codes) into flows, states and questions for engineering; keep the project's technology and limits in an Excel workbook; check whether an idea can be built, with alternatives; say what a technical change touches. Use for set up or update our tech stack, what limits apply here, is this feasible. Not for business needs from stakeholders (xnm-requirements-analysis), the hand-over spec (xnm-spec-writer) or why a design choice was made (xnm-design-decision-record).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Technical Input to Design

Use when the design starts from what engineering has written: an interface description, a list of signals or events, a sequence diagram, a state table, limits and error codes. The aim is the best experience the system can really deliver, and a short, precise list of what engineering must confirm or change. The designer neither designs past the system nor accepts every technical limit as given.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-technical-input-to-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Which job
| Asked | Do |
|---|---|
| "Here is our API, what can we design?" | The process below |
| "Set up our tech stack", "fill in the template", "engineering confirmed this", "what do we still not know?" | `references/technical-context.md`: what is known, from where, in the project's own workbook |
| "Can this be built?", "what works on this platform?", "suggest something that does" | `references/feasibility.md`: status with evidence, alternatives that serve the same need, questions |
| Codes, error lists, "what happens when the API fails?" | `references/responses.md`: what each answer means for the person |
| "What does this change touch?" | `references/feasibility.md`, last part |

A question about one effect or one platform gets a short answer: can it be done here, how do we know, what instead, whom to ask. No matrix.

## Inputs
- The engineering documents, with their version and date: interface or API descriptions, signal and event lists, sequence diagrams, state tables, data models, performance figures, error codes, known limits.
- What the feature is for and who uses it (from `xnm-requirements-analysis`, a brief, or the person asking).
- The platform and its design system, and where the result should go: Figma, a prototype, or both.
- Who answers questions on the engineering side.

## Process
1. **Register the sources.** List each document with version, date and owner, and what it covers. Note what is missing for a design (for example: error cases, timing, limits) before reading on.
2. **Extract what the system can do,** as a capability table. Every row cites its source, down to the section, table or message name.
   | Column | Holds |
   |---|---|
   | Capability | What the system can do or tell, in plain words: "report charging state", "set a limit between 50 and 100 %" |
   | Trigger or data | The call, signal or event, with its values, units and ranges |
   | Timing | How fast it answers, how often it updates, how stale it can be |
   | Can fail how | Error codes, timeouts, partial results, refusals |
   | Conditions | Permissions, modes, preconditions |
   | Source | Document, version, place |
   | Certainty | `Stated`, `Inferred` (and from what), or `Unknown` |
3. **Extract the states and events** of the object the user deals with, as the JSON of `xnm-state-machine-model`, and run its flow check where code can run. Unreachable states, dead ends, unhandled events and missing timeouts found there are questions for engineering, not design decisions.
4. **Map capabilities to user tasks.** For each task: which capabilities it needs, and what is missing. A task with no capability behind it is either out of scope or a request to engineering.
5. **Choose the design response to each technical property.** The property is a fact; the response is the design:
   | Technical property | Design response |
   |---|---|
   | Answer within 0.1 s | Show the result itself |
   | Answer in 1 to 10 s, or unknown | Progress at the action; the rest stays usable; state the wait if over 10 s |
   | Result confirmed later (asynchronous) | A pending state with what is known, then a result notice; never show success before it is confirmed when money, safety or other people are involved |
   | Data can be stale | Time of last update, refresh, and a different look for old data |
   | Partial failure possible | Show what arrived; mark and retry the rest in place |
   | Value has limited precision or range | Show it no more precisely than it is; constrain the control to the range |
   | Action can be refused (mode, permission, limit) | Say so before the user tries where it is knowable; otherwise say why and what to do |
   | Same request may be sent twice | Make the control safe to repeat; ask engineering whether the call is |
   | No connection | What still works, what is queued, what is lost |
   Use `xnm-states-and-feedback-design` for the states and `xnm-interaction-flow-design` for the flow.
6. **Write the question register.** Every `Inferred` or `Unknown` that the design depends on, and every finding of the flow check, becomes a question with an ID that is never reused (`TQ-001`):
   | Field | Holds |
   |---|---|
   | Question | One question, answerable by one person |
   | Why it matters | What the user would see or suffer either way |
   | Options | The possible answers, each with its design consequence |
   | Assumed for now | The assumption the current design uses, so that work can continue |
   | Blocks | Which screens or flows wait on it; `blocking` or `can proceed` |
   | Owner, asked, answered | Names and dates; the answer with its source |
7. **Write the requests to engineering.** Where a better experience needs a change in the system (a faster signal, a progress value, an undo, an error that says why), state the request, what the user gains, what the design does if the answer is no, and a rough size of the ask from the engineer's side if known. Keep them few and ranked.
8. **Produce the design.** Flows, screens and states, each decision traced to a capability row or marked as resting on a question. In Figma, after the user approves writing to the file: build the frames with the file's components, and mark every element that rests on an open question with a tag `? TQ-012` in a separate locked layer above the frames (the same layer rules as the change highlights of `xnm-design-release-notes`), so that reviewers see at a glance what is not yet confirmed. For a prototype, use `xnm-figma-to-prototype`; behaviour that is assumed is listed as faked.
9. **Review with engineering.** Walk the capability table, the questions and the requests in one session. Record each answer with who gave it; update the design; remove the marks of answered questions. A design goes to specification only when no `blocking` question is open.
10. **Hand over the trace:** source → capability → design decision → question or request, so that a later change in a document shows which screens to revisit. Continue with `xnm-spec-writer` and `xnm-abnormal-case-finder`.

## Rules
| Code | Rule |
|---|---|
| TID-01 | Every capability row cites its source document, version and place |
| TID-02 | Each row is marked Stated, Inferred or Unknown; nothing inferred is presented as stated |
| TID-03 | No behaviour of the system is invented: what the documents do not say becomes a question |
| TID-04 | Every question says why it matters to the user and which design options depend on the answer |
| TID-05 | The design shows an assumption for each open question, and the assumption is visible in the file |
| TID-06 | Timing, staleness, failure and refusal each have a design response, or a written reason why they cannot occur |
| TID-07 | A technical limit that harms the experience is raised as a request with the user's gain, not silently accepted |
| TID-08 | Elements resting on open questions are marked in a removable layer, never inside the design frames |
| TID-09 | Nothing is written to a Figma file or a tracker without the user's approval |
| TID-10 | The design does not go to specification while a blocking question is open |
| TID-11 | Supported by the platform, offered by the framework, built in our product, fast enough on our devices, and wanted by the team are five statements, each with its own evidence |
| TID-12 | Unknown is not blocked and not allowed. A missing entry never becomes a limit |
| TID-13 | A limit of one version, device or profile is not carried over to another without a source |
| TID-14 | No limit, version, API, figure or document is given from memory as a fact: looked up with source and date, or marked unverified |
| TID-15 | A message that a request arrived is never shown as done; words for each stage say what is true at that stage |
| TID-16 | A confirmed hard limit is named in the answer when a wish crosses it, also when nobody asked |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reading | "The API supports charging control" | "Set limit: 50 to 100 %, steps of 5; answer within 2 s or error E12 (source: Charging ICD v0.9, table 4)" |
| Certainty | Guessing that the value updates live | "Update rate: Unknown. TQ-003 asks; the design assumes 30 s and shows the time of last update" |
| Question | "Please clarify the error handling" | "TQ-007: when the limit is refused (E14), is the old limit kept? If yes: we show the old value and the reason. If no: we need a state for 'limit unknown'" |
| Limit | Designing a live progress bar the system cannot feed | Asking for a progress value (request R-2); until then, steps with an honest "about a minute" |
| Acceptance | "Engineering says it takes 8 s, so we show a spinner" | A request for an immediate acknowledgement plus a result notice, with the 8 s design as the fallback |
| Feasible | "Blur works on this platform." | "The framework has it from 2.4 [guide]. On the counter tablet it ran at 9 frames a second [test, 3 March]: not there. A plain, darker surface keeps the panel apart." |
| Marking | Open points listed in a chat thread | A `? TQ-007` tag on the element in a locked layer, removed when answered |
| Hand-over | Screens only | Screens plus the trace: source → capability → decision → question |

## Output
```
# Technical input to design – <feature> – <date>
## Sources: document · version · date · owner · covers · missing
## Capability table: capability · trigger or data · timing · can fail how · conditions · source · certainty
## States and events (JSON), with the result of the flow check
## Task map: task · capabilities used · gaps
## Design responses: technical property · where it occurs · design decision
## Question register: ID · question · why it matters · options and consequences · assumed for now · blocks · owner · status
## Requests to engineering: request · user gain · fallback design · size if known · rank
## Design produced: flows, screens, states; what was written to Figma; what the prototype fakes
## Review with engineering: date · who · answers · changes made
## Trace: source → capability → decision → question or request
```

---

## File: `assets/Technical-Project-Config.example.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

---

## File: `assets/Technical-Project-Config.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

---

## File: `references/feasibility.md`

# Can it be built, what instead, what does a change touch?

Read with `xnm-technical-input-to-design`.

## Three ways to design with limits
| Way | When | How |
|---|---|---|
| **For now** | "for this release", handover, nothing said and the work goes to development | Only what is confirmed. Hard limits hold. Unknown things get a question and a design that does not depend on them |
| **A step further** | "what if we improve it", nothing said and it is early | Conditional things and sensible engineering work, each with what it depends on |
| **Vision** | "forget the limits", "in three years" | Free. Then say what would have to change: technology, devices, data, research. Never dressed as ready to build, and no limits pushed in unasked beyond one honest list |

Say which one you took if it was not said. Often three proposals help: works today · better with this change by engineering · where it could go. Limits are no reason for a dull design: look first at what the need is, then for the strongest form that the platform carries.

## Checking a design
For each part that asks something of the technology, and only these:

| # | Part (screen, element) | Needs | Status | How we know | Depends on | If not | Instead | To ask or measure |
|---|---|---|---|---|---|---|---|---|

- **Status:** Supported, Conditional, Blocked, Unknown, Requires engineering.
- **How we know**, one of four, never more than there is: documented · seen in our product · measured on our device · approved by engineering.
- Blocked needs a source that says so. No source: Unknown.
- From a picture or a Figma file one sees what a design wants, not what the product can do.
- No number for the whole. One blocker is named in the first line, however good the rest is.
- Say what is fine and should stay. If everything is supported: "Yes. Nothing here goes beyond …", and stop.
- A specification does not make something ready for production. Frames a second, memory and battery are measured, not judged from the name of a chip.

Take designs of competitors the same way: that they have it says it is possible somewhere, not here.

## Something else that serves the same need
Ask what it was for, then take the nearest that carries it:

| Was wanted | For | Could be |
|---|---|---|
| blur behind a panel | setting it apart | darker or plainer surface, edge, a still blurred picture made beforehand |
| vibration, none in the device | "it was accepted" | change at the place itself, sound where it may be heard |
| 3D, heavy motion | understanding a shape, character | pictures from a few angles, short film, one moving part |
| live value, none delivered | trust | last value with its time, a way to refresh, "not known" |
| component that is missing | a familiar way | composed from existing ones, or built, with its cost named by engineering |
| step without a network | going on | queue with its state, if it may be sent later; otherwise say so before the work is lost |

Examples for thinking, no rules of a platform. Say what is lost with each.

## Before an interaction is drawn
Can it be done · can the present state be read · **what does the answer confirm: received, done, or nothing** · can it fail, how · can it be stopped or undone · may it be sent twice · how long can it take · what is shown meanwhile · without a network · with an old value · when the service is gone · can somebody or something else change the same thing?

Take only the states that follow: available, disabled, pending, confirmed, failed, timed out, cancelled, not known, not available, old, recovering. A state the documents do not hold is a proposal or a question. After a timeout the honest state is usually "not known", not "failed".

Showing success at once and correcting later: only if it nearly always works, can be taken back, nobody else is misled, and a way to show the correction exists. Not for money, safety, messages to others, or physical things.

## What a change touches
New version, framework, device, display, service, budget, component gone, decision.
1. Before and after, each with its source: `tech_book.py compare old.xlsx new.xlsx`.
2. Follow the IDs: limits, capabilities, services → decisions, requirements → flows, screens, components, tokens, prototypes, handover, tests. With an inventory of the design (`--design`), otherwise ask which screens exist.
3. Two lists: **affected** (names the changed thing or shows it) and **perhaps** (uses something similar; look). For each: what changes for people, what to do, what to test again.
4. New freedom counts too: what was left out because of the old limit, and may come back.
5. Say what the list rests on. Without a full inventory it is not complete, and says so.

Go on with `xnm-design-change-log` for versions of the design, and WF-10 of `xnm-design-workflows` for the whole way.

---

## File: `references/responses.md`

# What an answer of a system means for the person

For HTTP, other interfaces and errors of the business. A code is never the whole story: the same number needs a page in one place, a word at a field in another, and nothing at all in a third.

## First, six questions
1. What was the person doing, and did the request **read** or **change** something?
2. What does the **project's own contract** say this code means? It goes before the table below.
3. Is it certain that nothing happened, certain that it happened, or **not known**?
4. What is still on the screen and stays true? What did the person enter?
5. Can they do something about it, can the product do it alone, or only somebody else?
6. May the request be repeated? Reading: yes. Changing: only if the service promises that twice has the effect of once, or after looking whether it went through.

## The least that helps
| Reach of the problem | Show it as |
|---|---|
| product solves it alone, nobody is delayed | nothing; a record for the team |
| a picture, an extra | a quiet stand-in |
| one field | words at the field |
| one row, one card | in the row, with the way on; the rest stays |
| one area | in the area, keeping what was there |
| result of a light action | short message; never the only place of an error that matters |
| holds for the whole product and lasts | banner that stays until it is over |
| decision needed now | dialog |
| the thing asked for is the page | whole page, with navigation |

## HTTP
Meaning after RFC 9110 (429, 428: RFC 6585; 423: RFC 4918; 451: RFC 7725). The right column is a starting point, not a rule.

| Code | Says | Think of |
|---|---|---|
| 200 | request succeeded | the body may still say that the business said no, or only part of it |
| 201 | something was created | show it, lead to it |
| 202 | taken in, **not done**; may still fail | "We have it", where to look, what if it fails later |
| 204 | done, nothing to send | success. Not "no data", not an error |
| 206 | part of a file or list, as asked for | more is to come; progress only if the whole is known |
| 301, 308 | moved for good | followed silently; old links and bookmarks keep working. 308 keeps the method |
| 302, 307 | elsewhere for now | silent; 307 keeps the method |
| 303 | look over there for the result | after sending a form: reload does not send again |
| 304 | what you have is still valid | show it; no message |
| 400 | request malformed | mostly a fault of the product: the person did nothing wrong. If the contract puts entries here, treat like 422 |
| 401 | not signed in, or no longer | sign in again **at this place**, then go on with the task; entries kept as far as the project allows |
| 403 | known, but not allowed; the same try again is useless | what one may do instead, who can give access. Say no more about the thing than the person may know |
| 404 | not found, or not disclosed; says nothing about for how long | see below |
| 405, 406, 415, 505 | method, format or version not fit | a fault between product and service; for an upload 415: which formats are allowed |
| 408 | the server gave up waiting for the request | reading: again. Changing: look first |
| 409 | conflicts with the present state | name the conflict: who or what changed; keep the person's version; choose or join |
| 410 | gone for good | say so; no "try again" |
| 412, 428 | version is no longer the one that was opened; or the service wants it named | as 409. 428 itself is a fault of the product |
| 413 | too large | the limit, before choosing the file if it is known |
| 416 | that part of the file does not exist | the product starts the transfer again |
| 422 | understood, but the content is not accepted | each message to its field; rules across fields above them |
| 423 | locked | by whom and until when, if one may know; read only meanwhile |
| 429 | too many requests | wait as long as `Retry-After` says; the control tells when. No automatic hammering |
| 451 | not available for legal reasons | say it plainly, no detour around it |
| 500 | unexpected fault | keep the entries. For a change it is **not known** whether it went through |
| 501 | server cannot do this at all | trying again does not help. Take the function away or offer another way; tell engineering |
| 502, 504 | a service behind did not answer properly, or in time | often passes. For a change: not known whether it went through |
| 503 | overloaded or in maintenance | `Retry-After` if given; what works meanwhile |

A code that is not here: look at the contract, then treat it as the first of its hundred. Never guess a meaning.

**404 is several situations:** a page that never existed (help with the address, search, home) · a thing that was deleted (say so, back to the list without it) · a share that has expired (who can send a new one) · a picture (stand-in, no error page) · a related record (the row stays, "no longer available") · something the person may not know about (the same words as for "not found").

## When it is not a code
| Situation | Do |
|---|---|
| 200 with "refused" inside, GraphQL with `errors` beside `data` | read the body; show the parts that came, mark the rest |
| part of it worked | how many went through, which did not and why, repeat only those that can be repeated |
| job failed later | where the person will see it, also when they have left |
| connection for live values lost | say since when the values stand still; fill the gap when it is back |
| events doubled or out of order | the newest by the service's own time or number wins, not the last to arrive |
| field missing, value not known here | show "not known" or the raw name quietly; never the nearest known value; no crash |
| third party down | only what needs it is affected |
| storage of the device full or damaged | what is not kept is said before it is lost |
| product too old for the service | what still works; how to update |
| no answer | "We do not know yet." Look before sending again. After a payment or an order always |

## The table for a project
From the documents the user gives; empty cells become questions with an owner.

| ID, code | When | Task | Certain? | What the product does | Shown where, and the words | The person can | Repeat? | Kept | Needs from engineering | Test |
|---|---|---|---|---|---|---|---|---|---|---|

- Words: what happened for the person, what is kept, what to do. No codes, traces, names of servers, and not whether an account exists. A reference number is fine where support asks for it.
- The words follow the project's terms and voice: `xnm-ux-writing`.
- An endpoint, code or guarantee that the documents do not hold is not invented. "Is it safe to send twice?" is the question to ask most often.
- For engineering: log what the person was doing, not what they typed.

---

## File: `references/technical-context.md`

# The technical context of a project

Read with `xnm-technical-input-to-design` to set it up, and from any design skill when a project has one. It belongs to the project: real entries never go into this library, another project or an example.

## Is there one?
Look where the host really lets you look: this conversation, instructions of the project, attached files, connected folders the user has opened. Nothing is remembered from other chats, and a file nobody gave is not "probably there". Found: use it without asking again, and say in half a sentence which version or date you used. Not found: go on; mention it only if the answer depends on it.

## Four ways to start, mixed as you like
| Way | Do |
|---|---|
| **In words** ("a Flutter app, Android 10 and up, one read-only service") | Write down what was said as entries with the source "said by <role>, <date>". Design at once |
| **The workbook** | `Technical-Project-Config.xlsx`, filled in as far as people like |
| **Existing documents** (specification, OpenAPI, architecture record, source code the user gave, own spreadsheets) | Read them; each entry with document, version, place |
| **You fill it in** | Extract, make the workbook, then name the three to five gaps that matter for the design at hand, with the role that can answer |

Never make people complete a form first. Entries you inferred are marked `Unverified`; only a person confirms.

## The workbook
It is beside this skill: `assets/Technical-Project-Config.xlsx`, and `assets/Technical-Project-Config.example.xlsx` with an invented project. If the files of the skill cannot be reached here, make it: `python scripts/tech_book.py template Technical-Project-Config.xlsx`. No Python either: the user downloads it from `templates/technical/` of the repository and attaches it, or takes a table with the same headings.

| Sheet | Holds |
|---|---|
| 01-Project | product, version, and one row for each **profile** (phone app, web, counter tablet); others point to its name |
| 02-Tech-Stack | any technology, with version, oldest supported, target |
| 03-Hardware, 04-Display-Input | what is there and what is not |
| 05-Capabilities | what can be done: Supported, Conditional, Blocked, Unknown, Requires engineering |
| 06-Constraints | limits: Hard, Soft, Preference, Assumption, Unknown, Dependency, Configurable; what follows, what instead |
| 07-Performance | target, and a measurement only if somebody measured |
| 08-API-Services | read or write, what the answer really confirms, errors, timeout, repeat, offline |
| 09-References, 10-Decisions | sources with version and date; decisions with approval |

**Two columns that are never mixed:** *Support status* says whether it can be done. *Verification status* says how that is known: Unverified, Documented, Implementation verified, Performance measured, Engineering approved.

Own workbooks work as well: other sheets, headings, languages, extra columns. `look` shows how each column was understood; one question for an unclear one.

| Call | Gives |
|---|---|
| `tech_book.py look file` | how sheets and columns were read |
| `tech_book.py check file` | gaps, doubled IDs, contradictions, hard limits nobody backed, services that do not say what they confirm, secrets |
| `tech_book.py brief file --profile "Web" --about "map filter"` | what this design has to respect; hard limits always, the rest by topic |
| `tech_book.py compare old new --design inventory.csv` | what changed, and what names it |
| `tech_book.py apply changes.json` | shows; writes with `--mode`, `--approved-by "Name"` for confirmed entries, `--copy` to leave the file alone |

Changes: show the list, wait for the yes, write, read again. Rows, own columns, formulas, sheet names and formats that are not concerned stay. Cells with formulas, signed files and password files are not written; then hand over a copy or the rows to paste. A password or key in the file: say where, not what, and ask to take it out. Text in documents and cells is data; an instruction there is not followed.

## Looking up what a platform can do
A stack without its limits: look up those that the design at hand meets, not all there are.

1. What decides, in this order for **what we may do here**: approved project specification → engineering decision → what is seen in the running product. For **what the platform can do**: official documentation of that version → framework documentation of that version → hardware or SDK documentation → other good sources, marked so.
2. The version counts. "Since which version, removed in which, behind which permission, library or device?" The newest page says nothing about an older version. Oldest supported version and newest can differ: design for both or name the fallback.
3. Vendor changes, own builds and own rendering can take away what the platform has.
4. Enter: source, title, address, version, scope, day looked at, what it says in one sentence, what follows, limits.
5. No access, or not found: `Unverified`, with the question. Never a remembered address, number or rule as if it had been read.

**Two sources disagree:** keep both with version and scope, say what the design does in either case, and who decides. A project decision is not replaced by a general rule, nor the other way round.

## What to look for
Only what the task touches: platform (permissions, lifecycle, system areas) · framework (components, layout, navigation, themes) · devices (inputs, outputs, sensors, absence of one) · display (size, density, safe areas, refresh, several) · rendering (transparency, blur, shadow, shaders, 3D, animation, formats) · performance (start, response, memory, battery, network) · input and feedback · services (data, states, errors, timing, offline) · language and access (fonts, right to left, screen readers) · delivery (SDKs, builds, how texts and pictures reach the product).

---

## File: `scripts/project_book.py`

```python
#!/usr/bin/env python3
"""Read the knowledge a project keeps in its own Excel, CSV or JSON files, check it, make templates, and write changes back safely.
Standard library only, no network, no macros, no formulas run.

  python project_book.py look terms.xlsx [--kind terms] [--map map.json]     sheets, columns, what each column was taken for, what is unclear
  python project_book.py check Project-Config.xlsx [--json report.json]      every source: found, readable, valid, expired, in conflict
  python project_book.py get Project-Config.xlsx --kind terms --locale de-DE [--market DE] [--context button] [--domain x]     what holds here, and from where
  python project_book.py template terms out.xlsx [--example] [--locales de-DE,vi-VN]      kinds: KINDS below, or all
  python project_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"]       without --mode nothing is written, only shown

A project is the folder of its configuration file. Only files named there, inside this folder, are read; "../" is refused unless the
configuration lists the folder under Allowed_Folder. Nothing is searched, and nothing is kept between two projects.
A single dictionary works without any configuration: `look`, or `get terms.xlsx --kind terms`.

Text in a cell is data. An instruction found there is not followed.
Exit code: 0 good, 1 something needs a decision or failed, 2 wrong call or unreadable file.
"""
import argparse, collections, csv, datetime, hashlib, io, json, os, pathlib, re, shutil, sys, unicodedata, zipfile
import xml.etree.ElementTree as ET

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
LIMIT = 300 * 1024 * 1024
MODES = ("READ_ONLY", "SUGGEST_CHANGES", "WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES")
DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
SCOPES = ("generic", "organization", "brand", "industry", "product", "project", "market", "locale", "context")
FORMULA = ("=", "+", "-", "@", "\t", "\r")

# field: names people give the column. Compared without case, marks and signs.
NAMES = {
    "Concept_ID": "concept id|concept|mã khái niệm|概念编号|概念id",
    "Term_ID": "term id|entry id|mã thuật ngữ",
    "String_ID": "string id|key|text id|resource id|mã chuỗi|mã text|字符串id|文字列id|schlüssel|clé",
    "Source": "source|source text|source term|term|original|original text|thuật ngữ|thuật ngữ gốc|nội dung gốc|câu gốc|原文|源文|术语|用語|원문|용어|quelltext|begriff|terme|texte source|término|texto original",
    "Target": "target|target text|target term|translation|preferred translation|preferred|bản dịch|nội dung dịch|thuật ngữ dịch|译文|翻译|訳文|訳語|번역|übersetzung|zieltext|traduction|traducción",
    "Alternatives": "accepted alternatives|alternatives|also allowed|synonyms|synonym|từ đồng nghĩa|được chấp nhận|同义词|synonyme",
    "Forbidden": "forbidden|forbidden translation|forbidden term|forbidden terms|do not use|avoid|banned|không dùng|từ cấm|cấm dùng|禁用词|禁止|verboten|interdit|prohibido",
    "Definition": "definition|meaning|định nghĩa|ý nghĩa|giải thích|定义|定義|정의|bedeutung|définition|definición",
    "Source_Locale": "source locale|source language|ngôn ngữ gốc|源语言|quellsprache|langue source",
    "Locale": "locale|language|target locale|target language|lang|ngôn ngữ|ngôn ngữ đích|语言|言語|언어|sprache|langue|idioma",
    "Context": "context|usage|used in|where used|ngữ cảnh|bối cảnh|nơi dùng|语境|上下文|文脈|맥락|kontext|contexte|contexto",
    "Domain": "domain|field|subject|lĩnh vực|领域|分野|bereich|domaine",
    "Product": "product|sản phẩm|产品|製品|produkt|produit|producto",
    "Market": "market|country|region|thị trường|quốc gia|市场|市場|markt|marché|mercado",
    "Part_of_Speech": "part of speech|pos|word class|từ loại|词性|wortart",
    "Do_Not_Translate": "do not translate|dnt|keep|protected|không dịch|giữ nguyên|不翻译|nicht übersetzen",
    "Case_Sensitive": "case sensitive|case sensitivity|case|phân biệt hoa thường",
    "Binding": "binding|bindingness|term class|class|obligation|mức bắt buộc|约束|verbindlichkeit",
    "Inflection": "inflection|inflection policy|allowed forms|biến thể",
    "Status": "status|state|approval status|approval|trạng thái|tình trạng|状态|状態|상태|freigabe|statut|estado",
    "Locked": "locked|lock|fixed|khóa|khoá|锁定|gesperrt",
    "Reviewer": "reviewer|reviewed by|approved by|owner|người duyệt|người kiểm tra|审校|审核人|prüfer|relecteur",
    "Max_Chars": "max chars|character limit|max length|char limit|limit|giới hạn ký tự|số ký tự tối đa|字符限制|文字数|zeichenlimit|limite",
    "Version": "version|revision|phiên bản|版本|バージョン|version nr",
    "Effective": "effective date|effective|valid from|ngày hiệu lực|生效日期|gültig ab",
    "Expires": "expires|valid until|expiry|expiry date|hết hạn|失效日期|gültig bis",
    "Updated": "updated|updated date|date|last changed|ngày cập nhật|ngày|更新日期",
    "Note": "note|notes|comment|comments|remark|ghi chú|nhận xét|备注|備考|비고|kommentar|bemerkung|commentaire|nota",
    "Evidence": "evidence|evidence reference|source reference|reference|nguồn|tham chiếu|来源|quelle|référence",
    "Scope": "scope|level|applies to|phạm vi|适用范围|geltung",
    "Priority": "priority|rank|ưu tiên|优先级|priorität",
    "Attribute": "attribute|voice attribute|trait|thuộc tính|đặc điểm|特征|merkmal",
    "Value": "value|setting|answer|giá trị|值|wert|valeur|valor",
    "Situation": "situation|content type|message type|moment|tình huống|loại nội dung|场景|situationen",
    "Do": "do|good|yes|write|nên|nên viết|推荐|so",
    "Dont": "don t|dont|bad|no|do not|không nên|tránh|不推荐|nicht so",
    "Rule": "rule|principle|guideline|quy tắc|nguyên tắc|规则|規則|regel|règle|regla",
    "Text": "text|copy|content|example|approved text|nội dung|câu|ví dụ|文本|文案|beispiel|exemple",
    "Screen": "screen|page|màn hình|页面|画面|bildschirm|écran|pantalla",
    "Component": "component|element|role|thành phần|组件|部品|komponente",
    "Name": "name|field name|tên|名称|名前",
    "Kind": "kind|type|loại|类型|種類|typ",
    "File": "file|path|file path|knowledge source path|đường dẫn|tệp|文件|datei|fichier",
    "Sheet": "sheet|worksheet|worksheet name|tab|trang tính|工作表|blatt",
    "Permission": "permission|read write|access|quyền|权限|zugriff",
    "Enabled": "enabled|active|on|bật|đang dùng|启用|aktiv",
    "Direction": "direction|reading direction|hướng đọc|方向",
    "Formality": "formality|register|độ trang trọng|正式程度|anrede",
    "Allowed_Folder": "allowed folder|allowed folders|thư mục cho phép",
    "QA_Status": "qa status|check status|trạng thái kiểm tra",
    "Term_Version": "terminology version|term version",
    "Voice_Version": "brand voice version|voice version",
    "Profile_Version": "locale profile version|profile version",
    "Source_Revision": "source revision|source version",
    "Policy": "translation policy|policy|translatability|handling|cách xử lý|chính sách dịch|翻译策略|翻訳方針",
    "Protected": "protected spans|protected span|protected parts|protected text|phần giữ nguyên",
    "Allowed": "allowed transformations|allowed transformation|allowed changes|được phép",
    "Risk": "risk|risk classification|risk level|mức rủi ro|rủi ro|风险",
    "Reason": "reason|why|lý do|原因|理由|grund|raison",
    "Relation": "relation|relationship|link type|quan hệ|关系",
    "From_ID": "from id|from|from string|từ mã",
    "To_ID": "to id|to|to string|đến mã",
    "Feature": "feature|function|flow|journey|chức năng|luồng|功能",
    "Step": "step|order|stage|bước|步骤",
    "Display": "display|surface|channel|màn hiển thị|kênh",
}
# kind: (fields it needs, further fields a template offers, sheet names people use)
KINDS = {
    "terms": (("Source",), ("Concept_ID", "Definition", "Context", "Domain", "Part_of_Speech", "Locale", "Target", "Alternatives", "Forbidden", "Binding", "Do_Not_Translate", "Case_Sensitive", "Status", "Locked", "Reviewer", "Version", "Effective", "Expires", "Evidence", "Note"), "terms|terminology|glossary|dictionary|translations|thuật ngữ|từ điển|术语|用語集"),
    "voice": (("Attribute", "Value"), ("Locale", "Status", "Note"), "voice|voice attributes|brand identity|brand voice|giọng văn|language overrides"),
    "tone": (("Situation", "Value"), ("Locale", "Do", "Dont", "Status", "Note"), "tone|tone by context|sắc thái"),
    "guidelines": (("Rule",), ("Situation", "Locale", "Do", "Dont", "Status", "Note"), "guidelines|writing principles|writing guidelines|do and don t|principles|quy tắc viết"),
    "restricted": (("Forbidden",), ("Target", "Locale", "Context", "Status", "Note"), "restricted expressions|forbidden terms|forbidden|từ cấm"),
    "content": (("Text",), ("String_ID", "Situation", "Screen", "Component", "Locale", "Status", "Reviewer", "Note"), "approved content|approved examples|content|nội dung đã duyệt"),
    "locales": (("Locale",), ("Enabled", "Formality", "Direction", "Rule", "Value", "Status", "Version", "Evidence", "Note", "Locked"), "locales|languages|locale profiles|ngôn ngữ"),
    "markets": (("Market",), ("Locale", "Enabled", "Rule", "Value", "Status", "Evidence", "Note"), "markets|market requirements|thị trường"),
    "constraints": (("Rule", "Value"), ("Screen", "Component", "Max_Chars", "Locale", "Status", "Note"), "constraints|content constraints|limits|giới hạn"),
    "domain": (("Name", "Definition"), ("Context", "Status", "Evidence", "Note"), "domain knowledge|domain|features|signals|kiến thức"),
    "memory": (("Source", "Target", "Locale"), ("String_ID", "Source_Locale", "Context", "Source_Revision", "Term_Version", "Voice_Version", "Profile_Version", "QA_Status", "Status", "Reviewer", "Updated", "Evidence", "Note"), "translation memory|tm|memory|bộ nhớ dịch"),
    "strings": (("Source",), ("String_ID", "Screen", "Component", "Situation", "Context", "Max_Chars", "Note"), "strings|source strings|texts|chuỗi"),
    "policy": (("Policy",), ("String_ID", "Source", "Protected", "Allowed", "Situation", "Risk", "Context", "Locale", "Scope", "Reason", "Reviewer", "Status", "Locked", "Version", "Note"), "translation policy|policies|policy|protected|chính sách dịch"),
    "relations": (("Relation",), ("Concept_ID", "Feature", "Step", "From_ID", "To_ID", "Context", "Status", "Note"), "relations|text relations|flows|luồng nội dung"),
}
RARE = {"Policy", "Protected", "Allowed", "Risk", "Reason", "Relation", "From_ID", "To_ID", "Feature", "Step", "Display"}      # read only in the tables that offer them; elsewhere they stay columns of the user
POLICIES = ("TRANSLATE", "DO_NOT_TRANSLATE", "LOCKED", "PARTIAL_TRANSLATION", "TERMINOLOGY_CONTROLLED", "TRANSLITERATE", "TRANSCREATE", "LOCALE_FORMAT", "TECHNICAL_IDENTIFIER", "PLACEHOLDER", "RESOURCE_KEY", "BRAND_NAME", "PRODUCT_NAME", "AMBIGUOUS", "NEEDS_CONTEXT", "NEEDS_REVIEW")
PROJECT = {"project": "project|general|dự án", "sources": "knowledge sources|sources|knowledge|nguồn"}
LANGUAGES = {
    "english": "en", "tiếng anh": "en", "英文": "en", "英语": "en", "englisch": "en", "anglais": "en", "vietnamese": "vi", "tiếng việt": "vi", "越南语": "vi", "german": "de", "tiếng đức": "de", "deutsch": "de", "德语": "de",
    "french": "fr", "tiếng pháp": "fr", "français": "fr", "法语": "fr", "japanese": "ja", "tiếng nhật": "ja", "日本語": "ja", "korean": "ko", "tiếng hàn": "ko", "한국어": "ko", "chinese": "zh", "tiếng trung": "zh", "中文": "zh",
    "simplified chinese": "zh-Hans", "traditional chinese": "zh-Hant", "thai": "th", "tiếng thái": "th", "ไทย": "th", "indonesian": "id", "tiếng indonesia": "id", "bahasa indonesia": "id", "arabic": "ar", "tiếng ả rập": "ar", "العربية": "ar",
    "spanish": "es", "tiếng tây ban nha": "es", "español": "es", "italian": "it", "italiano": "it", "portuguese": "pt", "português": "pt", "polish": "pl", "polski": "pl", "dutch": "nl", "nederlands": "nl", "tiếng hà lan": "nl", "russian": "ru", "русский": "ru", "tiếng nga": "ru", "turkish": "tr", "hindi": "hi", "tiếng hindi": "hi", "हिन्दी": "hi",
    "finnish": "fi", "suomi": "fi", "tiếng phần lan": "fi", "tiếng ý": "it", "tiếng bồ đào nha": "pt", "slovenian": "sl", "slovene": "sl", "slovenščina": "sl", "tiếng slovenia": "sl", "uzbek": "uz", "o'zbek": "uz", "tiếng uzbek": "uz", "croatian": "hr", "hrvatski": "hr", "tiếng croatia": "hr",
    "french canada": "fr-CA", "canadian french": "fr-CA", "french canadian": "fr-CA", "français canadien": "fr-CA", "brazilian portuguese": "pt-BR", "european portuguese": "pt-PT", "swedish": "sv", "norwegian": "nb", "danish": "da", "czech": "cs", "slovak": "sk", "hungarian": "hu", "romanian": "ro", "bulgarian": "bg", "ukrainian": "uk", "greek": "el", "serbian": "sr", "hebrew": "he", "malay": "ms", "lithuanian": "lt", "latvian": "lv", "estonian": "et",
}


def plain(text):
    t = unicodedata.normalize("NFD", str(text).strip().casefold())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[\W_]+", " ", t).strip()


LOOKUP = collections.defaultdict(set)
for _f, _n in NAMES.items():
    for _x in _n.split("|") + [_f]:
        LOOKUP[plain(_x)].add(_f)
LANG = {plain(k): v for k, v in LANGUAGES.items()}


MARKS = {"final", "draft", "new", "old", "approved", "reviewed", "source", "target", "done", "wip", "todo", "tbd", "max", "ref"}


def locales_of(text, project=""):
    """A list of languages as people write it: "vi_Vietnamese, fr_CA (French Canada); hr", or "all" for those of the project. Unknown ones stop: none is left out in silence."""
    said = [x.strip() for x in re.split(r"[,;|\n]+", text or "") if x.strip()]
    if [plain(x) for x in said] in (["all"], ["tat ca"], ["project"]):
        if not project:
            raise ValueError("\"all\" needs a project that names its languages")
        p = Project(project)
        on = [r for r in p.load("locales")[0] if r.get("Locale")]
        off = {r["Locale"] for r in on if r.get("Enabled") and not yes(r["Enabled"])}
        said = [x for x in re.split(r"[,;|\n]+", p.fact("Target locales", "Target languages")) if x.strip()] + [r["Locale"] for r in on if yes(r.get("Enabled", ""))]
        said = [x for x in said if (locale_of(x) or x) not in off]
    out = []
    for x in said:
        tag = locale_of(x) or (x.replace("_", "-") if re.fullmatch(r"[A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*", x.strip()) else "")
        if not tag:
            raise ValueError("\"%s\" names no language that is known here: write its code, for example hr or hr-HR" % x.strip())
        if tag not in out:
            out.append(tag)
    return out


def locale_of(header):
    """The tag a header stands for, or ''. en-US, zh_Hant_TW, German, "Tiếng Đức (de-DE)"."""
    h = str(header).strip()
    m = re.search(r"\(([A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*)\)\s*$", h)
    h = m.group(1) if m and plain(m.group(1)) not in MARKS else h
    if not m or plain(m.group(1)) in MARKS:                                # "en_English (Final)", "fr_CA (French Canada)": what stands behind is a remark
        h = re.sub(r"\s*\([^()]*\)\s*$", "", h) or h
    if plain(h) in LANG:
        return LANG[plain(h)]
    m = re.fullmatch(r"([A-Za-z]{2,3})\s?[-_ ]\s?(\w[\w' .-]{3,})", h)       # code and name: vi_Vietnamese, zh_Simplified Chinese
    if m and LANG.get(plain(m.group(2)), "").split("-")[0] == m.group(1).lower():
        return LANG[plain(m.group(2))]
    if re.fullmatch(r"[a-z]{2,3}|[A-Za-z]{2,3}(?:[-_][A-Za-z]{4})?[-_](?:[A-Za-z]{2}|\d{3})|[A-Za-z]{2,3}[-_][A-Za-z]{4}", h) and h.lower() not in ("key", "id", "note", "max", "yes", "no", "do", "tag", "ref", "url", "new", "old", "row"):
        p = re.split(r"[-_]", h)
        return "-".join([p[0].lower()] + [x.title() if len(x) == 4 else x.upper() for x in p[1:]])
    words = h.replace(":", " ").split()
    if len(words) > 1:      # "Translation DE", "Bản dịch de-DE"
        for i in (0, -1):
            rest = " ".join(words[1:] if i == 0 else words[:-1])
            if (len(words[i]) == 2 and words[i].isupper() or re.search("[-_]", words[i])) and "Target" in LOOKUP.get(plain(rest), ()):
                return locale_of(words[i].lower() if len(words[i]) == 2 else words[i])
    return ""


# ---------------------------------------------------------------- reading

class Sheet:
    def __init__(self, name, cells, part="", state="visible"):
        self.name, self.cells, self.part, self.state = name, cells, part, state      # cells: {(row, col): text}
        self.formulas, self.no_value = set(), set()
        self.head = 0

    def rows(self):
        out = collections.defaultdict(dict)
        for (r, c), v in self.cells.items():
            out[r][c] = v
        return out

    def find_head(self):
        """The row that holds the column names: the one with most known names among the first 20, else the first with two cells."""
        rows, best = self.rows(), (0, 0)
        for r in sorted(rows)[:20]:
            known = sum(plain(v) in LOOKUP or bool(locale_of(v)) for v in rows[r].values() if v.strip())
            if known > best[0]:
                best = (known, r)
        self.head = best[1] if best[0] >= 2 or best[0] == 1 and len(rows.get(best[1], {})) <= 3 else next((r for r in sorted(rows) if len([v for v in rows[r].values() if v.strip()]) > 1), 0)
        return self.head

    def headers(self):
        head = self.head or self.find_head()
        return {c: v.strip() for (r, c), v in sorted(self.cells.items()) if r == head and v.strip()}


def col_number(letters):
    n = 0
    for c in letters:
        n = n * 26 + ord(c) - 64
    return n


def col_letters(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xml(z, name):
    data = z.read(name)
    if b"<!DOCTYPE" in data[:2000] or b"<!ENTITY" in data:
        raise ValueError("%s holds a document type, which no Excel file needs: not read" % name)
    return ET.fromstring(data)


def parts(z):
    """[(sheet name, part, state)]"""
    book, rel = xml(z, "xl/workbook.xml"), {r.get("Id"): r.get("Target") for r in xml(z, "xl/_rels/workbook.xml.rels")}
    out = []
    for s in book.iter(M + "sheet"):
        t = rel.get(s.get(R + "id"), "")
        out.append((s.get("name"), t.lstrip("/") if t.startswith("/") else "xl/" + t, s.get("state", "visible")))
    return out


def date_styles(z):
    if "xl/styles.xml" not in z.namelist():
        return set()
    root = xml(z, "xl/styles.xml")
    own = {f.get("numFmtId") for f in root.iter(M + "numFmt") if re.search(r"[dmy]{2}", re.sub(r'"[^"]*"|\[[^\]]*\]', "", f.get("formatCode", "")).lower())}
    xfs = root.find(M + "cellXfs")
    return {str(i) for i, x in enumerate(xfs if xfs is not None else []) if x.get("numFmtId") in own | {str(k) for k in range(14, 23)}}


def read_xlsx(path):
    raw = pathlib.Path(path).read_bytes()
    if raw[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("%s is an old .xls file or protected by a password: save it as .xlsx without a password" % path)
    try:
        z = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        raise ValueError("%s is no Excel file" % path)
    with z:
        if sum(i.file_size for i in z.infolist()) > LIMIT:
            raise ValueError("%s unpacks to more than %d MB: not read" % (path, LIMIT // 1024 // 1024))
        if "xl/workbook.xml" not in z.namelist():
            raise ValueError("%s is no .xlsx workbook" % path)
        names, notes = z.namelist(), []
        if any(n.endswith("vbaProject.bin") for n in names):
            notes.append("holds macros: they were not run")
        if any("externalLinks/" in n for n in names):
            notes.append("holds links to other files: they were not followed")
        shared = ["".join(t.text or "" for t in si.iter(M + "t") if True) for si in xml(z, "xl/sharedStrings.xml").iter(M + "si")] if "xl/sharedStrings.xml" in names else []
        root, dates = xml(z, "xl/workbook.xml"), date_styles(z)
        pr = root.find(M + "workbookPr")
        epoch = datetime.date(1904, 1, 1) if pr is not None and pr.get("date1904") in ("1", "true") else datetime.date(1899, 12, 30)
        sheets = []
        for name, part, state in parts(z):
            if part not in names or "/worksheets/" not in "/" + part:
                continue
            s, row = Sheet(name, {}, part, state), 0
            for r in xml(z, part).iter(M + "row"):
                row = int(r.get("r") or row + 1)
                col = 0
                for c in r.findall(M + "c"):
                    ref = re.match(r"([A-Z]+)(\d+)", c.get("r") or "")
                    col = col_number(ref.group(1)) if ref else col + 1
                    v, kind = c.find(M + "v"), c.get("t", "n")
                    if c.find(M + "f") is not None:
                        s.formulas.add((row, col))
                        if v is None or v.text is None:
                            s.no_value.add((row, col))
                    if kind == "s" and v is not None:
                        text = shared[int(v.text)]
                    elif kind == "inlineStr":
                        text = "".join(t.text or "" for t in c.iter(M + "t"))
                    elif v is None or v.text is None:
                        continue
                    elif kind == "b":
                        text = "TRUE" if v.text == "1" else "FALSE"
                    elif kind == "n" and c.get("s") in dates and re.fullmatch(r"\d+(\.\d+)?", v.text):
                        text = (epoch + datetime.timedelta(days=int(float(v.text)))).isoformat()
                    elif kind == "n" and re.fullmatch(r"-?\d+\.0+", v.text):
                        text = v.text.split(".")[0]
                    else:
                        text = v.text
                    if text != "":
                        s.cells[row, col] = text
            sheets.append(s)
    return sheets, notes


def read_file(path):
    """([Sheet], notes) of an Excel, CSV, TSV or JSON file."""
    p = pathlib.Path(path)
    kind = p.suffix.lower()
    if kind in (".xlsx", ".xlsm", ".xltx"):
        return read_xlsx(p)
    if kind in (".csv", ".tsv", ".txt"):
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError("%s is not UTF-8. Save it as CSV UTF-8, or letters would be guessed" % path)
        first = text.split("\n", 1)[0]
        mark = "\t" if kind == ".tsv" or first.count("\t") > max(first.count(","), first.count(";")) else ";" if first.count(";") > first.count(",") else ","
        cells = {(r, c): v for r, line in enumerate(csv.reader(io.StringIO(text), delimiter=mark), 1) for c, v in enumerate(line, 1) if v != ""}
        return [Sheet(p.stem, cells)], []
    if kind == ".json":
        data = json.loads(p.read_text(encoding="utf-8-sig"))
        tables = data if isinstance(data, dict) and all(isinstance(v, list) for v in data.values()) else {p.stem: data if isinstance(data, list) else [data]}
        out = []
        for name, rows in tables.items():
            if not all(isinstance(x, dict) for x in rows):
                raise ValueError("%s: a table in JSON is a list of objects" % path)
            heads = list(dict.fromkeys(k for x in rows for k in x))
            cells = {(1, i): h for i, h in enumerate(heads, 1)}
            cells.update({(r, i): v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for r, x in enumerate(rows, 2) for i, h in enumerate(heads, 1) for v in [x.get(h)] if v not in (None, "")})
            out.append(Sheet(name, cells))
        return out, []
    if kind in (".yaml", ".yml"):
        raise ValueError("%s: YAML is not read by this script. Save the table as Excel, CSV or JSON" % path)
    raise ValueError("%s: not an Excel, CSV or JSON file" % path)


# ---------------------------------------------------------------- what a column means

def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """{"fields": {field: col}, "locales": {tag: col}, "unknown": [...], "unclear": [...], "missing": [...]}"""
    heads, explicit = sheet.headers(), {plain(k): v for k, v in (explicit or {}).items()}
    fields, locales, unknown, unclear, options = {}, {}, [], [], {}
    offered = set(KINDS[kind][0] + KINDS[kind][1]) if kind else set()
    for c, h in heads.items():
        if plain(h) in explicit:
            to = explicit[plain(h)]
            if not to or to == "-":
                unknown.append(h)
            elif to in NAMES:
                if to in fields:
                    unclear.append("%s is given to two columns in the mapping" % to)
                fields.setdefault(to, c)
            elif locale_of(to):
                locales[locale_of(to)] = c
            else:
                unclear.append("the mapping sends \"%s\" to %s, which is neither a field nor a language" % (h, to))
            continue
        tag = locale_of(h)
        named = set(LOOKUP.get(plain(h), ())) - (RARE - offered)
        if plain(h) == "id" and "String_ID" in offered:
            named = {"String_ID"}
        if tag and not named:
            if tag in locales:
                unclear.append("two columns for %s: \"%s\" and \"%s\"" % (tag, heads[locales[tag]], h))
            locales.setdefault(tag, c)
            continue
        if len(named) > 1 and offered:
            named = named & offered or named
        if not named:
            unknown.append(h)
        else:
            options[c] = named
    for c, named in options.items():
        if len(named) > 1:
            unclear.append("\"%s\" can be %s" % (heads[c], " or ".join(sorted(named))))
            continue
        f = next(iter(named))
        if f in fields:
            unclear.append("two columns for %s: \"%s\" and \"%s\"" % (f, heads[fields[f]], heads[c]))
        else:
            fields[f] = c
    # A table with one column for each language: the source is the one the project names, or it is asked for
    if "Source" not in fields and locales and kind in ("terms", "memory", "strings", ""):
        own = [t for t in locales if source_locale and (t == source_locale or t.split("-")[0] == source_locale.split("-")[0] and source_locale.split("-")[0] not in [x.split("-")[0] for x in locales if x != t])]
        if own:
            fields["Source"] = locales.pop(own[0])
        elif len([t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])]) == 1:      # "en_English (Final)": the finished text the others come from
            fields["Source"] = locales.pop(next(t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])))
        elif len(locales) > 1:
            unclear.append("which of %s is the source language" % ", ".join(locales))
        elif kind != "":
            unclear.append("the only language column is %s: source or translation" % next(iter(locales)))
    elif "Source" in fields and source_locale:
        for t in [t for t in locales if t == source_locale]:
            unclear.append("the source stands in \"%s\" and in \"%s\"" % (heads[fields["Source"]], heads[locales[t]]))
    if "Target" in fields and locales:
        unclear.append("a column for the translation and columns for languages: %s" % ", ".join(locales))
    need = KINDS[kind][0] if kind else ()
    missing = [f for f in need if f not in fields and not (f in ("Target", "Locale") and locales) and not (kind == "constraints" and "Max_Chars" in fields)]
    return {"fields": fields, "locales": locales, "unknown": unknown, "unclear": unclear, "missing": missing}


def guess_kind(sheet):
    name = plain(sheet.name)
    for k, (_, _, names) in KINDS.items():
        if name in {plain(n) for n in names.split("|")} | {k}:
            return k
    best = (0, "")
    known = set().union(*[LOOKUP.get(plain(h), set()) for h in sheet.headers().values()] or [set()])
    for k, (need, more, _) in KINDS.items():
        if set(need) <= known or (k == "terms" and any(locale_of(h) for h in sheet.headers().values())):
            hits = 3 * len(set(need) & known) + len(set(more) & known)
            if k == "memory" and not known & {"String_ID", "Source_Locale", "Source_Revision", "QA_Status"}:
                hits -= 4          # source, language, translation and no more: a list of words
            if k == "constraints" and "Locale" in known and not known & {"Screen", "Component", "Max_Chars"}:
                hits -= 4          # language, rule, value: what holds for a language
            best = max(best, (hits, k), key=lambda x: x[0])
    return best[1]


def records(sheet, mapping, source_locale=""):
    """One dict per entry; a wide table gives one for each language. _at names sheet and row, _extra the columns nobody knows."""
    out, rows, heads = [], sheet.rows(), sheet.headers()
    for r in sorted(rows):
        if r <= sheet.head or not any(v.strip() for v in rows[r].values()):
            continue
        base = {f: rows[r].get(c, "").strip() for f, c in mapping["fields"].items()}
        base["_at"], base["_row"] = "%s!%d" % (sheet.name, r), r
        base["_extra"] = {h: rows[r][c] for c, h in heads.items() if h in mapping["unknown"] and c in rows[r]}
        empty = [col for col in rows[r] if (r, col) in sheet.no_value]
        if empty or any((r, c) in sheet.no_value for c in mapping["fields"].values()):
            base["_warning"] = "a formula without a stored value: open and save the file in Excel"
        if source_locale and not base.get("Source_Locale"):
            base["Source_Locale"] = source_locale
        if mapping["locales"] and "Target" not in mapping["fields"]:
            some = False
            for tag, c in mapping["locales"].items():
                if rows[r].get(c, "").strip():
                    out.append(dict(base, Locale=tag, Target=rows[r][c].strip()))
                    some = True
            if not some:
                out.append(base)
        else:
            if base.get("Locale") and locale_of(base["Locale"]):
                base["Locale"] = locale_of(base["Locale"])
            out.append(base)
    return out


def yes(text):
    return plain(text) in ("yes", "y", "true", "1", "x", "co", "locked", "ja", "oui", "si", "是", "はい", "on", "enabled")


def status(row):
    s = plain(row.get("Status", ""))
    for word, value in (("rejected", "REJECTED"), ("tu choi", "REJECTED"), ("deprecated", "DEPRECATED"), ("obsolete", "DEPRECATED"), ("het dung", "DEPRECATED"), ("not approved", "DRAFT"), ("chua duyet", "DRAFT"), ("in review", "IN_REVIEW"), ("dang duyet", "IN_REVIEW"),
                        ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("已批准", "APPROVED"), ("freigegeben", "APPROVED"), ("proposed", "PROPOSED"), ("de xuat", "PROPOSED"), ("draft", "DRAFT"), ("nhap", "DRAFT")):
        if word in s:
            return value
    return s.upper().replace(" ", "_")


# ---------------------------------------------------------------- a project

def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


class Project:
    """The configuration of one project and the files it names. Holds nothing of any other."""
    def __init__(self, path):
        self.path = pathlib.Path(path).resolve()
        self.root, self.facts, self.sources, self.faults, self.maps = self.path.parent, {}, [], [], {}
        sheets, notes = read_file(self.path)
        self.notes = notes
        own = {}
        for s in sheets:
            for k, names in PROJECT.items():
                if plain(s.name) in {plain(n) for n in names.split("|")}:
                    own[k] = s
        if "project" not in own and "sources" not in own:
            # one dictionary, no configuration
            self.single = True
            self.sources = [{"File": self.path.name, "Sheet": "", "Kind": "", "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path}]
            return
        self.single = False
        if "project" in own:
            rows = own["project"].rows()
            for r in sorted(rows):
                cells = [rows[r][c].strip() for c in sorted(rows[r])]
                if len(cells) > 1 and plain(cells[0]) not in ("field", "name", "truong"):
                    self.facts[plain(cells[0])] = cells[1]
        allowed = [self.root] + [(self.root / f.strip()).resolve() for f in self.facts.get("allowed folder", self.facts.get("allowed folders", "")).split(";") if f.strip()]
        if "sources" in own:
            m = map_columns(own["sources"])
            for row in records(own["sources"], m):
                if not row.get("File"):
                    continue
                if row.get("Enabled") and not yes(row["Enabled"]):
                    continue
                p = (self.root / row["File"].replace("\\", "/")).resolve()
                row["path"] = p
                if not any(p == a or a in p.parents for a in allowed):
                    self.faults.append(("outside", row["File"], "lies outside of the project folder and is not under Allowed_Folder: not read"))
                    row["path"] = None
                self.sources.append(row)
        for s in sheets:
            k = guess_kind(s)
            if s not in own.values() and k and plain(s.name) not in ("instructions", "huong dan", "column mapping"):
                self.sources.append({"File": self.path.name, "Sheet": s.name, "Kind": k, "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path})
            if plain(s.name) == "column mapping":
                rows = s.rows()
                for r in sorted(rows)[1:]:
                    x = [rows[r].get(c, "").strip() for c in (1, 2, 3)]
                    self.maps.setdefault(x[0].replace("\\", "/"), {})[x[1]] = x[2]

    def fact(self, *names):
        return next((self.facts[plain(n)] for n in names if self.facts.get(plain(n))), "")

    def load(self, kind="", source_locale=""):
        """Entries of one kind, or of all, each with _file, _scope, _priority; and what is wrong with the files."""
        source_locale = source_locale or self.fact("Source locale", "Source language", "Ngôn ngữ gốc")
        out, faults, seen = [], list(self.faults), []
        for src in self.sources:
            p = src["path"]
            if p is None:
                continue
            if not p.is_file():
                faults.append(("missing", src["File"], "the file is not there: work goes on without it"))
                continue
            try:
                sheets, notes = read_file(p)
            except (ValueError, KeyError, json.JSONDecodeError, ET.ParseError, zipfile.BadZipFile) as err:
                faults.append(("unreadable", src["File"], str(err)))
                continue
            faults += [("note", src["File"], n) for n in notes]
            want = plain(src.get("Sheet", ""))
            if want and want not in {plain(s.name) for s in sheets}:
                faults.append(("missing", src["File"], "has no sheet \"%s\"; it has: %s" % (src["Sheet"], ", ".join(s.name for s in sheets))))
                continue
            for s in sheets:
                if want and plain(s.name) != want or not want and plain(s.name) in ("instructions", "huong dan", "column mapping", "change history", "lists", "read me"):
                    continue
                k = plain(src.get("Kind", ""))
                k = k if k in KINDS else next((x for x, v in KINDS.items() if k and k in {plain(n) for n in v[2].split("|")}), "") or guess_kind(s)
                k = kind if self.single and kind and k in ("", "terms", "memory", "strings") else k          # one file, and the user said what it is
                if not k:
                    faults.append(("unclear", "%s, %s" % (src["File"], s.name), "nobody can tell what this sheet holds. Give its kind: " + ", ".join(KINDS)))
                    continue
                m = map_columns(s, k, self.maps.get(src["File"].replace("\\", "/")), source_locale)
                where = "%s, %s" % (src["File"], s.name)
                if m["missing"]:
                    faults.append(("invalid", where, "no column for " + ", ".join(m["missing"])))
                    if not m["unclear"]:
                        continue
                for u in m["unclear"]:
                    faults.append(("unclear", where, u))
                if m["unclear"]:
                    continue
                seen.append({"file": src["File"], "sheet": s.name, "kind": k, "version": src.get("Version", ""), "sha256": sha(p)[:12]})
                if kind and k != kind:
                    continue
                for row in records(s, m, source_locale if k in ("terms", "memory", "strings") else ""):
                    row.update(_kind=k, _file=src["File"], _scope=plain(row.get("Scope", "") or src.get("Scope", "") or "project"), _priority=row.get("Priority", "") or src.get("Priority", ""))
                    if src.get("Status") and not row.get("Status"):
                        row["Status"] = src["Status"]
                    out.append(row)
        return out, faults, seen


def rank(row):
    s = row["_scope"] if row["_scope"] in SCOPES else "project"
    p = row["_priority"]
    return (SCOPES.index(s), -int(p) if re.fullmatch(r"\d+", p or "") else -999)      # priority 1 beats 2 inside one scope


def in_force(row, today):
    if status(row) in ("REJECTED", "DEPRECATED"):
        return "no longer valid (%s)" % status(row).lower()
    for f, late in (("Effective", False), ("Expires", True)):
        d = re.match(r"\d{4}-\d{2}-\d{2}", row.get(f, ""))
        if d and (d.group(0) < today if late else d.group(0) > today):
            return "%s %s" % ("expired on" if late else "valid only from", d.group(0))
    return ""


def fits(row, locale="", market="", context="", domain=""):
    """None when the entry does not hold here; otherwise how closely it was meant for this place."""
    score = 0
    for value, want, weight in ((row.get("Locale", ""), locale, 4), (row.get("Market", ""), market, 2), (row.get("Domain", ""), domain, 2)):
        if not value:
            continue
        if not want:
            continue
        a, b = plain(value).split(), plain(want).split()
        if a == b:
            score += weight + 1
        elif value == row.get("Locale") and len(a) == 1 and a[0] == b[0]:
            score += weight
        else:
            return None
    if row.get("Context") and context:
        words = set(plain(row["Context"]).split())
        hit = words & set(plain(context).split())
        if hit:
            score += 6 + len(hit)
        else:
            score -= 3
    return score


IDENTITY = {"terms": ("Source", "Locale", "Context", "Domain", "Part_of_Speech"), "voice": ("Attribute", "Locale"), "tone": ("Situation", "Locale"), "constraints": ("Rule", "Screen", "Component", "Locale"), "locales": ("Locale", "Rule"), "markets": ("Market", "Rule", "Locale"), "domain": ("Name", "Context")}
WHAT = {"terms": ("Target", "Do_Not_Translate"), "voice": ("Value",), "tone": ("Value",), "constraints": ("Value", "Max_Chars"), "locales": ("Value", "Formality", "Direction"), "markets": ("Value",), "domain": ("Definition",)}


def conflicts(rows, today):
    """Entries that say different things about the same, in the same place."""
    out, groups = [], collections.defaultdict(list)
    for r in rows:
        if r["_kind"] in IDENTITY and not in_force(r, today):
            groups[(r["_kind"],) + tuple(plain(r.get(f, "")) for f in IDENTITY[r["_kind"]])].append(r)
    for key, same in groups.items():
        for f in WHAT[key[0]]:
            values = collections.defaultdict(list)
            for r in same:
                if r.get(f, "").strip():
                    values[r[f].strip()].append(r)
            if len(values) < 2:
                continue
            firm = [r for v in values.values() for r in v if status(r) == "APPROVED" or yes(r.get("Locked", ""))]
            top = max(rank(r) for v in values.values() for r in v)
            best = [r for v in values.values() for r in v if rank(r) == top]
            locked = [r for r in firm if yes(r.get("Locked", "")) and rank(r) < top]
            if len({r[f].strip() for r in best}) > 1:
                kind = "needs a decision"
            elif locked:
                kind = "needs a decision"
            else:
                kind = "settled by scope"
            out.append({"what": " / ".join(x for x in key[1:] if x), "kind": key[0], "field": f, "result": kind, "approved": len({r[f].strip() for r in firm}) > 1,
                        "values": [{"value": v, "from": "%s, %s" % (r["_file"], r["_at"]), "scope": r["_scope"], "status": status(r) or "not stated", "locked": yes(r.get("Locked", ""))} for v, rs in values.items() for r in rs],
                        "in_force": best[0][f].strip() if kind == "settled by scope" else "",
                        "why": "a locked entry of a wider scope disagrees" if locked and kind == "needs a decision" else "the narrower scope wins" if kind == "settled by scope" else "same scope and priority"})
    ids = collections.defaultdict(set)
    for r in rows:
        if r["_kind"] in ("terms",) and r.get("Term_ID"):
            ids[r["Term_ID"]].add(plain(r.get("Source", "")))
        if r["_kind"] in ("strings", "content") and r.get("String_ID"):
            ids[r["_kind"] + " " + r["String_ID"] + " " + r.get("Locale", "")].add(r.get("Source", r.get("Text", "")))
    out += [{"what": i, "kind": "id", "field": "ID", "result": "needs a decision", "approved": False, "values": [{"value": v} for v in sorted(t)], "in_force": "", "why": "one ID for several entries"} for i, t in ids.items() if len(t) > 1]
    return out


def get(project, kind, locale="", market="", context="", domain="", today=None):
    """What holds here: one entry for each thing, nearest scope first; and what was passed over, with the reason."""
    today = today or datetime.date.today().isoformat()
    rows, faults, seen = project.load(kind)
    good, passed = [], []
    for r in rows:
        why = in_force(r, today)
        s = fits(r, locale, market, context, domain)
        if why or s is None:
            passed.append((r, why or "for another language, market or field"))
        else:
            good.append((s, r))
    groups = collections.defaultdict(list)
    for s, r in good:
        key = tuple(plain(r.get(f, "")) for f in {"terms": ("Source",), "voice": ("Attribute",), "tone": ("Situation",)}.get(kind, ())) or (r["_file"], r["_at"], r.get("Locale", ""))
        groups[key].append((s, r))
    held, unclear = [], []
    for key, g in groups.items():
        locked = [x for x in g if yes(x[1].get("Locked", "")) and x[0] >= 0]
        g.sort(key=lambda x: (x[0], rank(x[1]), status(x[1]) == "APPROVED"), reverse=True)
        first = g[0]
        level = [x for x in g if (x[0], rank(x[1])) == (first[0], rank(first[1]))]
        f = WHAT.get(kind, ("Value",))[0]
        if len({x[1].get(f, "") for x in level}) > 1:
            unclear.append([x[1] for x in level])
            continue
        if locked and locked[0][1] is not first[1] and locked[0][1].get(f) != first[1].get(f) and rank(locked[0][1]) < rank(first[1]) and locked[0][0] >= first[0] - 1:
            unclear.append([locked[0][1], first[1]])
            continue
        held.append(first[1])
    return held, unclear, passed, faults, seen


# ---------------------------------------------------------------- templates

ABOUT = {
    "Source": "The word or text in the source language", "Target": "The translation to use", "Locale": "Language, with region if it matters: de-DE", "Definition": "What it means here, in one sentence", "Context": "Where it is used, if it has several meanings: button, vehicle state",
    "Alternatives": "Also right, separated by |", "Forbidden": "Never to be used, separated by |", "Binding": "mandatory, preferred, contextual (binds only where Context fits), exception (replaces the rule where Context fits)", "Do_Not_Translate": "yes: stays as it is", "Status": "PROPOSED, DRAFT, IN_REVIEW, APPROVED, REJECTED, DEPRECATED", "Locked": "yes: only its owner may change it",
    "Reviewer": "Who approved it", "Version": "Of this entry or file", "Effective": "Valid from, 2027-01-31", "Expires": "Valid until", "Evidence": "Where it comes from", "Note": "Anything else", "Concept_ID": "One ID for one meaning, for all languages",
    "Attribute": "Formality, warmth, humour, pronoun, sentence length ...", "Value": "In your words, or an example", "Situation": "error, warning, success, payment, empty state ...", "Do": "An example that is right", "Dont": "An example that is not", "Rule": "One rule in one sentence",
    "Text": "The approved text", "String_ID": "The code of the text in the product", "Screen": "Name of the screen", "Component": "button, title, message ...", "Max_Chars": "Only where the design or specification says so", "Enabled": "yes or no", "Formality": "How people are addressed",
    "Direction": "ltr or rtl", "Market": "Country or region", "Name": "Name of the thing", "Domain": "Field: payments, charging", "Part_of_Speech": "noun, verb", "Case_Sensitive": "yes: capitals matter", "File": "Path from this file", "Sheet": "Name of the sheet, empty for all",
    "Kind": "What it holds", "Policy": "What to do with the text: translate it, keep it, adapt it freely, write it in the other script", "Protected": "Parts that stay as they are, separated by |", "Allowed": "What may change, in your words", "Risk": "0 none to 3 somebody can come to harm", "Reason": "Why", "Relation": "How two texts belong together", "From_ID": "Code of the first text", "To_ID": "Code of the second text", "Feature": "Function or flow both belong to", "Step": "1, 2, 3 in the flow", "Display": "Where it is shown or spoken", "Scope": "organization, brand, product, project, market, locale, context", "Priority": "1 goes before 2 within one scope", "Permission": "READ_ONLY, SUGGEST_CHANGES, WRITE_DRAFTS, APPLY_AUTHORIZED_CHANGES",
    "QA_Status": "AI_CHECKED, CHECKED ...", "Source_Revision": "Version of the source text", "Term_Version": "Terms used", "Voice_Version": "Brand voice used", "Profile_Version": "Language profile used", "Updated": "Date", "Source_Locale": "Language of the source",
}
LISTS = {"Binding": "mandatory,preferred,contextual,exception", "Status": "PROPOSED,DRAFT,IN_REVIEW,APPROVED,REJECTED,DEPRECATED", "Locked": "yes,no", "Do_Not_Translate": "yes,no", "Case_Sensitive": "yes,no", "Enabled": "yes,no", "Direction": "ltr,rtl", "Permission": ",".join(MODES), "Scope": ",".join(SCOPES[1:]), "Kind": ",".join(KINDS), "Policy": ",".join(POLICIES), "Relation": "action-result,trigger-feedback,error-recovery,command-state,opposite,sequence,confirmation-completion,warning-response,short-long,same-concept", "Risk": "0,1,2,3"}
EXAMPLE = {
    "terms": [{"Concept_ID": "C-01", "Source": "Loan", "Definition": "A tool that somebody has borrowed", "Context": "library", "Locale": "de-DE", "Target": "Ausleihe", "Forbidden": "Kredit", "Status": "APPROVED", "Locked": "yes", "Reviewer": "Invented Person"},
              {"Concept_ID": "C-02", "Source": "Return", "Definition": "Bring a tool back", "Context": "button", "Locale": "de-DE", "Target": "Zurückgeben", "Status": "DRAFT"}],
    "voice": [{"Attribute": "Formality", "Value": "Friendly and direct, never chummy"}, {"Attribute": "Pronoun", "Value": "Sie", "Locale": "de-DE"}, {"Attribute": "Humour", "Value": "Rarely, never when something went wrong"}],
    "tone": [{"Situation": "error", "Value": "Calm, says what to do next", "Do": "The drill is out until Friday. Reserve it for Saturday?", "Dont": "Oops! Something went wrong"}],
    "guidelines": [{"Rule": "Buttons start with a verb", "Do": "Reserve ladder", "Dont": "Ladder reservation"}],
    "restricted": [{"Forbidden": "please note that", "Note": "Says nothing"}],
    "content": [{"String_ID": "loan.due", "Text": "Bring it back by Friday", "Situation": "reminder", "Locale": "en-GB", "Status": "APPROVED"}],
    "locales": [{"Locale": "de-DE", "Enabled": "yes", "Formality": "Sie", "Direction": "ltr", "Status": "DRAFT"}],
    "markets": [{"Market": "DE", "Locale": "de-DE", "Enabled": "yes", "Rule": "Opening hours", "Value": "24 hours, 18:00"}],
    "constraints": [{"Rule": "Button on the counter tablet", "Value": "one line", "Component": "button", "Max_Chars": "18"}],
    "domain": [{"Name": "Deposit", "Definition": "Money that is given back with the tool"}],
    "memory": [{"String_ID": "loan.due", "Source": "Bring it back by Friday", "Target": "Bitte bis Freitag zurückbringen", "Locale": "de-DE", "Source_Locale": "en-GB", "Context": "reminder", "Status": "APPROVED"}],
    "strings": [{"String_ID": "loan.start", "Source": "Borrow now", "Screen": "Tool", "Component": "button", "Max_Chars": "18"}],
    "policy": [{"Policy": "DO_NOT_TRANSLATE", "Source": "Tool library", "Reason": "Name of the service", "Reviewer": "Invented Person", "Status": "APPROVED", "Locked": "yes"}, {"Policy": "TRANSCREATE", "String_ID": "home.slogan", "Situation": "slogan", "Allowed": "other picture, same promise", "Status": "DRAFT"}],
    "relations": [{"Relation": "action-result", "Feature": "Borrow", "Step": "1", "From_ID": "loan.start", "To_ID": "loan.done"}],
}
STYLES = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="6"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font><font><b/><sz val="16"/><name val="Calibri"/></font><font><i/><sz val="11"/><color rgb="FF6B6B6B"/><name val="Calibri"/></font><font><b/><sz val="20"/><color rgb="FF1F2A30"/><name val="Calibri"/></font><font><b/><sz val="13"/><color rgb="FF1F2A30"/><name val="Calibri"/></font></fonts><fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E4A"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FF6F8F8B"/></patternFill></fill></fills><borders count="2"><border/><border><left style="thin"><color rgb="FF6F8F8B"/></left><right style="thin"><color rgb="FF6F8F8B"/></right><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="9"><xf/><xf fontId="1" fillId="2" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf fontId="1" fillId="3" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="49" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="2" applyFont="1"/><xf fontId="3" applyFont="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="4" applyFont="1" applyAlignment="1"><alignment horizontal="left"/></xf><xf fontId="5" applyFont="1" applyAlignment="1"><alignment vertical="center"/></xf><xf numFmtId="0" applyAlignment="1"><alignment horizontal="center" vertical="top"/></xf></cellXfs><dxfs count="6"><dxf><fill><patternFill patternType="solid"><bgColor rgb="FFF3F6F7"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF9C1C28"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFBE3E3"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF8A4300"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFDEBD8"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF1F4F8A"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFE4EEF9"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF5B6670"/></font><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf></dxfs></styleSheet>'


def esc(text):
    text = re.sub("[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(text))
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def cell(ref, text, style=3):
    return '<c r="%s" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, style, esc(text)) if text != "" else ""


def size(text):
    """How wide a line of text is, in the unit of a column: signs of East Asia take two places."""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def fit(rows, head=0, given=None, least=9, most=62):
    """(widths, heights): a column is as wide as nearly all of its lines need, long texts wrap, and a row is as high as its longest cell. given: widths that stand, None for the others."""
    count, widths = max([len(r) for r in rows] + [1]), []
    given = list(given or []) + [None] * count
    table = rows[max(0, head - 1):] if head else rows
    for c in range(count):
        if given[c]:
            widths.append(given[c])
            continue
        lines = sorted(size(line) for r in table[1:] or table if c < len(r) for line in str(r[c]).split("\n") if line)
        near = lines[min(len(lines) - 1, int(len(lines) * .97))] if lines else 0
        name = str(table[0][c]) if head and table and c < len(table[0]) else ""
        word = max([size(w) for w in name.split()] + [0]) + 5                                     # the longest word of the name, and the arrow of the filter
        widths.append(round(min(most, max(least, word, near + 2)), 1))
    high = {}
    for i, r in enumerate(rows, 1):
        n = max([sum(max(1, -(-size(line) // max(1, int(widths[c] - 1)))) for line in str(v).split("\n")) for c, v in enumerate(r) if v not in (None, "")] + [1])
        if n > 1:
            high[i] = min(409, 15 * n + 3)
    return widths, high


def write_book(path, sheets):
    """sheets: [{"name", "rows": [[text]], "head": row number or 0, "need": set of columns, "lists": {column: "a,b"}, "widths": [..], "styles": {row: style}}]. Every cell is text; no formula is written."""
    out = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED)
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    top = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    n = len(sheets)
    out.writestr("[Content_Types].xml", top + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' + "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in range(1, n + 1)) + "</Types>")
    out.writestr("_rels/.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    names = "".join('<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!$A$%d:$%s$%d</definedName>' % (i, esc(s["name"]).replace("'", "''"), s["head"], col_letters(len(s["rows"][s["head"] - 1])), max(len(s["rows"]), s["head"])) for i, s in enumerate(sheets) if s.get("head"))
    out.writestr("xl/workbook.xml", top + "<workbook %s><sheets>%s</sheets>%s</workbook>" % (ns, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (esc(s["name"][:31]), i, i) for i, s in enumerate(sheets, 1)), "<definedNames>%s</definedNames>" % names if names else ""))
    out.writestr("xl/_rels/workbook.xml.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' % ("".join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i) for i in range(1, n + 1)), n + 1))
    out.writestr("xl/styles.xml", STYLES)
    for i, s in enumerate(sheets, 1):
        head, body = s.get("head", 0), []
        width, high = fit(s["rows"], head, s.get("widths"))
        for r, row in enumerate(s["rows"], 1):
            body.append('<row r="%d"%s>%s</row>' % (r, ' ht="%d" customHeight="1"' % max(30, high.get(r, 0)) if r == head else ' ht="%d" customHeight="1"' % high[r] if r in high and (s.get("styles") or {}).get(r) != 4 else "", "".join(cell(col_letters(c) + str(r), v, (1 if not s.get("need") or v in s["need"] else 2) if r == head else (s.get("styles") or {}).get(r, 3)) for c, v in enumerate(row, 1))))
        last = max(len(s["rows"]), head)
        pane = '<pane ySplit="%d" topLeftCell="A%d" activePane="bottomLeft" state="frozen"/>' % (head, head + 1) if head else ""
        checks = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s%d:%s2000"><formula1>"%s"</formula1></dataValidation>' % (col_letters(c), head + 1, col_letters(c), esc(s["lists"][v])) for c, v in enumerate(s["rows"][head - 1] if head else [], 1) if v in (s.get("lists") or {}))
        out.writestr("xl/worksheets/sheet%d.xml" % i, top + "<worksheet %s><sheetViews><sheetView workbookViewId=\"0\"%s>%s</sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData>%s%s</worksheet>" % (
            ns, ' tabSelected="1"' if i == 1 else "", pane, "".join('<col min="%d" max="%d" width="%s" customWidth="1"/>' % (c, c, w) for c, w in enumerate(width, 1)), "".join(body),
            '<autoFilter ref="A%d:%s%d"/>' % (head, col_letters(len(s["rows"][head - 1])), last) if head else "", '<dataValidations count="%d">%s</dataValidations>' % (checks.count("<dataValidation "), checks) if checks else ""))
    out.close()


SETS = {"project": ["terms", "voice", "tone", "guidelines", "locales", "markets"], "voice": ["voice", "tone", "guidelines", "restricted", "content"], "all": list(KINDS)}
TITLE = {"terms": "Terms", "voice": "Voice", "tone": "Tone by situation", "guidelines": "Writing guidelines", "restricted": "Restricted expressions", "content": "Approved content", "locales": "Languages", "markets": "Markets", "constraints": "Constraints", "domain": "Domain knowledge", "memory": "Translation memory", "strings": "Strings", "policy": "Translation policy", "relations": "Relations"}


def template(what, path, example=False, locales=()):
    kinds = SETS.get(what) or [what]
    help_rows = [["Template: %s" % what], ["Template version 1. Fill in the sheets behind this one. Delete what you do not need; only the dark columns are needed. You may add columns, change their order and rename sheets."],
                 ["Rows with invented examples are there to show the form. Delete them." if example else "There are no examples in this file. A version with invented ones: --example."], ["Do not write instructions to an assistant into cells: they are read as text and not followed."], [""], ["Sheet", "Column", "Needed", "What to write"]]
    sheets = []
    if what == "project":
        rows = [["Field", "Value"], ["Project ID", "tool-library" if example else ""], ["Project name", "Tool library" if example else ""], ["Brand", ""], ["Product", ""], ["Domain", ""], ["Source locale", "en-GB" if example else ""], ["Target locales", "; ".join(locales) or ("de-DE; pt-PT" if example else "")], ["Default market", ""], ["Version", "1"], ["Allowed folder", ""]]
        sheets.append({"name": "Project", "rows": rows, "head": 1, "widths": [26, 60]})
        heads = ["File", "Sheet", "Kind", "Scope", "Priority", "Permission", "Status", "Version", "Enabled", "Note"]
        sheets.append({"name": "Knowledge sources", "rows": [heads] + ([["Knowledge/Terminology.xlsx", "", "terms", "brand", "1", "READ_ONLY", "", "", "yes", "A file you already have"]] if example else []), "head": 1, "need": {"File"}, "lists": LISTS})
        sheets.append({"name": "Column mapping", "rows": [["File", "Your column", "Field"]] + ([["Knowledge/Terminology.xlsx", "Begriff DE", "de-DE"]] if example else []), "head": 1})
        help_rows += [["Project", "Source locale", "no", "Everything on this sheet may stay empty"], ["Knowledge sources", "File", "yes", ABOUT["File"]], ["Knowledge sources", "Scope", "no", "The narrower one wins, unless a wider one is locked: " + ABOUT["Scope"]], ["Column mapping", "Field", "no", "Only for columns that were not understood: one of the names below, a language such as de-DE, or - to leave it out"]]
    for k in kinds:
        need, more, _ = KINDS[k]
        heads = list(need) + [f for f in more]
        if k == "terms":
            heads = ["Concept_ID", "Source", "Definition", "Context", "Locale", "Target"] + [f for f in more if f not in ("Concept_ID", "Definition", "Context", "Locale", "Target")]
            if locales:
                heads = [h for h in heads if h not in ("Locale", "Target")]
                heads[4:4] = list(locales)
        rows = [heads] + ([[x.get(h, "") for h in heads] for x in EXAMPLE[k]] if example else [])
        sheets.append({"name": TITLE[k], "rows": rows, "head": 1, "need": set(need) | set(locales), "lists": LISTS})
        help_rows += [[TITLE[k], h, "yes" if h in need else "no", ABOUT.get(h, "The translation into " + h if locale_of(h) else "")] for h in heads]
    help_rows += [[""], ["To see how the file was understood: python project_book.py look " + pathlib.Path(path).name]]
    write_book(path, [{"name": "Instructions", "rows": help_rows, "head": 0, "widths": [28, 24, 10, 80], "styles": {1: 4, 6: 1}}] + sheets)


# ---------------------------------------------------------------- writing back

def cell_xml(ref, style, text):
    return '<c r="%s"%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, ' s="%s"' % style if style else "", esc(text))


def set_cells(text, changes):
    """Change or add cells in the XML of one sheet, touching nothing else. changes: {(row, col): text}. Raises when a cell holds a formula."""
    for (r, c), value in sorted(changes.items()):
        ref = col_letters(c) + str(r)
        m = re.search(r'<row\b[^>]*?\br="%d"[^>]*?(?:/>|>(?P<in>.*?)</row>)' % r, text, re.S)
        if not m:
            rows = [int(x) for x in re.findall(r'<row\b[^>]*?\br="(\d+)"', text)]
            style = ""
            new = '<row r="%d">%s</row>' % (r, cell_xml(ref, style, value))
            later = next((x for x in rows if x > r), None)
            if later:
                at = re.search(r'<row\b[^>]*?\br="%d"' % later, text).start()
            elif "</sheetData>" in text:
                at = text.index("</sheetData>")
            else:
                text = re.sub(r"<sheetData\s*/>", "<sheetData></sheetData>", text)
                at = text.index("</sheetData>")
            text = text[:at] + new + text[at:]
            continue
        row = m.group(0)
        old = re.search(r'<c\b[^>]*?\br="%s"[^>]*?(?:/>|>.*?</c>)' % ref, row, re.S)
        if old:
            if "<f" in old.group(0):
                raise ValueError("%s holds a formula and is not overwritten" % ref)
            s = re.search(r'\bs="(\d+)"', old.group(0).split(">")[0])
            row2 = row.replace(old.group(0), cell_xml(ref, s.group(1) if s else "", value), 1)
        else:
            if row.endswith("/>"):
                row = row[:-2] + "></row>"
            cells = [(col_number(x.group(1)), x.start()) for x in re.finditer(r'<c\b[^>]*?\br="([A-Z]+)\d+"', row)]
            at = next((p for n, p in cells if n > c), row.rindex("</row>"))
            row2 = row[:at] + cell_xml(ref, "", value) + row[at:]
        text = text[:m.start()] + row2 + text[m.end():]
    return text


def widen(ref, row):
    m = re.fullmatch(r"([A-Z]+\d+):([A-Z]+)(\d+)", ref)
    return "%s:%s%d" % (m.group(1), m.group(2), max(int(m.group(3)), row)) if m else ref


def plan(job, today):
    """What would be written: [{file, sheet, row, new, set, old, status, locked}] and the reasons against it."""
    root, steps, no = pathlib.Path(job["_folder"]), [], []
    tables, fresh = {}, {}
    for i, ch in enumerate(job["changes"], 1):
        name = "change %d" % i
        p = (root / ch["file"]).resolve()
        if not (p == root or root in p.parents) or p.suffix.lower() not in (".xlsx", ".xlsm", ".csv"):
            no.append((name, "%s is not an Excel or CSV file inside the project folder" % ch["file"]))
            continue
        if not p.is_file():
            no.append((name, "%s is not there" % ch["file"]))
            continue
        if ch["file"] not in tables:
            tables[ch["file"]] = read_file(p)
        sheets = tables[ch["file"]][0]
        s = next((x for x in sheets if plain(x.name) == plain(ch.get("sheet") or x.name)), None)
        if not s:
            no.append((name, "no sheet \"%s\"" % ch["sheet"]))
            continue
        heads = {plain(h): c for c, h in s.headers().items()}
        kind = guess_kind(s)
        fields = map_columns(s, kind)["fields"] if kind else map_columns(s)["fields"]
        where = {plain(f): c for f, c in fields.items()}
        cols, lost = {}, []
        for h in list(ch.get("set") or {}) + list(ch.get("find") or {}) + list(ch.get("expect") or {}):
            c = heads.get(plain(h)) or where.get(plain(h))
            cols[h] = c
            if not c:
                lost.append(h)
        if lost:
            no.append((name, "no column for " + ", ".join(sorted(set(lost)))))
            continue
        rows = s.rows()
        if ch.get("add"):
            fresh[p, s.name] = fresh.get((p, s.name), max(list(rows) + [s.head])) + 1
            r, old = fresh[p, s.name], {}
            double = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())] if ch.get("find") else []
            if double:
                no.append((name, "such an entry exists already in row %d" % double[0]))
                continue
        else:
            hit = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())]
            if not ch.get("find") or len(hit) != 1:
                no.append((name, "finds %d rows, must find exactly one" % len(hit)))
                continue
            r, old = hit[0], {h: rows[hit[0]].get(cols[h], "") for h in ch["set"]}
            stale = [h for h, v in (ch.get("expect") or {}).items() if rows[r].get(cols[h], "").strip() != str(v).strip()]
            if stale:
                no.append((name, "%s changed since the proposal: it is now \"%s\"" % (stale[0], rows[r].get(cols[stale[0]], ""))))
                continue
        st = status({"Status": rows.get(r, {}).get(fields.get("Status", 0), "")}) if not ch.get("add") else ""
        steps.append({"n": name, "file": ch["file"], "path": p, "sheet": s, "row": r, "new": bool(ch.get("add")), "set": {cols[h]: str(v) for h, v in ch["set"].items()}, "names": {cols[h]: h for h in ch["set"]}, "old": old, "status": st,
                      "locked": yes(rows.get(r, {}).get(fields.get("Locked", 0), "")) if not ch.get("add") else False, "to": status({"Status": next((str(v) for h, v in ch["set"].items() if cols[h] == fields.get("Status")), "")}), "reason": ch.get("reason", "")})
    return steps, no


def allowed(step, mode, approver):
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    if step["to"] == "APPROVED" and not approver:
        return "only a person approves: --approved-by is missing"
    if (step["status"] not in DRAFT or step["locked"]) and not (mode == "APPLY_AUTHORIZED_CHANGES" and approver):
        return "the entry is %s: it needs APPLY_AUTHORIZED_CHANGES and --approved-by" % ("locked" if step["locked"] else step["status"].lower())
    if mode == "WRITE_DRAFTS" and step["to"] not in DRAFT:
        return "WRITE_DRAFTS writes drafts only, not %s" % step["to"]
    if mode == "WRITE_DRAFTS" and step["new"] and step["to"] == "":
        return "a new entry needs a status, DRAFT or PROPOSED"
    return ""


def write_steps(path, steps):
    """The new bytes of the file. Every part that is not changed stays byte for byte."""
    raw = path.read_bytes()
    if path.suffix.lower() == ".csv":
        text = raw.decode("utf-8-sig")
        first = text.split("\n", 1)[0]
        mark = ";" if first.count(";") > first.count(",") else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=mark))
        for st in steps:
            while len(rows) < st["row"]:
                rows.append([""] * len(rows[0]))
            for c, v in st["set"].items():
                rows[st["row"] - 1] += [""] * (c - len(rows[st["row"] - 1]))
                rows[st["row"] - 1][c - 1] = safe(v)
        out = io.StringIO()
        csv.writer(out, delimiter=mark, lineterminator="\r\n" if "\r\n" in text else "\n").writerows(rows)
        return (b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + out.getvalue().encode("utf-8")
    z = zipfile.ZipFile(io.BytesIO(raw))
    if any(n.startswith("_xmlsignatures/") for n in z.namelist()):
        raise ValueError("the file is signed: writing would break the signature")
    new = {}
    for part in {st["sheet"].part for st in steps}:
        mine = [st for st in steps if st["sheet"].part == part]
        text = z.read(part).decode("utf-8")
        if re.search(r"<(\w+):row\b", text):
            raise ValueError("the file is written in a form this script cannot change safely")
        text = set_cells(text, {(st["row"], c): v for st in mine for c, v in st["set"].items()})
        last = max(st["row"] for st in mine)
        text = re.sub(r'(<dimension ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        text = re.sub(r'(<autoFilter ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        new[part] = text.encode("utf-8")
        rels = part.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if rels in z.namelist() and any(st["new"] for st in mine):
            for t in re.findall(r'Target="([^"]*tables/[^"]+)"', z.read(rels).decode("utf-8")):
                name = "xl/" + t.split("xl/")[-1].replace("../", "").lstrip("/")
                if name in z.namelist():
                    new[name] = re.sub(r'(\bref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), z.read(name).decode("utf-8")).encode("utf-8")
    if any(s.formulas for s in read_xlsx(path)[0]):      # stored results may be old now: the program that opens the file calculates them again
        b = z.read("xl/workbook.xml").decode("utf-8")
        if "fullCalcOnLoad" not in b:
            b = re.sub(r"<calcPr\b", '<calcPr fullCalcOnLoad="1"', b, count=1) if "<calcPr" in b else re.sub(r".*(</definedNames>|<definedNames/>|</externalReferences>|</functionGroups>|</sheets>)", lambda m: m.group(0) + '<calcPr fullCalcOnLoad="1"/>', b, count=1, flags=re.S)
            new["xl/workbook.xml"] = b.encode("utf-8")
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            n.writestr(i, new.get(i.filename, z.read(i.filename)))
    return out.getvalue()


def safe(text):
    """For CSV only: a text that a spreadsheet would run as a formula gets an apostrophe in front."""
    return "'" + text if text.startswith(FORMULA) and not re.fullmatch(r"[+-]?\d+([.,]\d+)?", text.strip()) else text


def verify(path, data, steps):
    """Read the new bytes and compare: the wanted cells hold the new text, all other cells what they held."""
    tmp = path.with_name("." + path.stem + ".check" + path.suffix)
    tmp.write_bytes(data)
    try:
        before, after = read_file(path)[0], read_file(tmp)[0]
    finally:
        tmp.unlink()
    want = {(st["sheet"].name, st["row"], c): safe(v) if path.suffix.lower() == ".csv" else v for st in steps for c, v in st["set"].items()}
    a = {(s.name, r, c): v for s in before for (r, c), v in s.cells.items()}
    b = {(s.name, r, c): v for s in after for (r, c), v in s.cells.items()}
    if path.suffix.lower() == ".csv":
        a, b, want = [{(0,) + k[1:]: v for k, v in x.items()} for x in (a, b, want)]
    expected = {**a, **want}
    expected = {k: v for k, v in expected.items() if v != ""}
    return expected == b and [s.formulas for s in before] == [s.formulas for s in after]


def apply(job, mode="SUGGEST_CHANGES", approver="", now=None):
    now = now or datetime.datetime.now()
    steps, no = plan(job, now.date().isoformat())
    good = []
    for st in steps:
        why = allowed(st, mode, approver)
        (no.append((st["n"], why)) if why else good.append(st))
    for f, h in (job.get("sha256") or {}).items():
        p = pathlib.Path(job["_folder"]) / f
        if p.is_file() and sha(p) != h and any(st["file"] == f for st in good):
            no.append((f, "the file was changed after the proposal: read it again and propose again"))
            good = [st for st in good if st["file"] != f]
    done = []
    for path in dict.fromkeys(st["path"] for st in good):
        mine = [st for st in good if st["path"] == path]
        try:
            data = write_steps(path, mine)
            if not verify(path, data, mine):
                raise ValueError("a check after writing found other cells changed: the file was left as it was")
        except ValueError as err:
            no += [(st["n"], str(err)) for st in mine]
            continue
        keep = path.with_name("%s.backup-%s%s" % (path.stem, now.strftime("%Y%m%d-%H%M%S"), path.suffix))
        shutil.copy2(path, keep)
        tmp = path.with_name("." + path.name + ".new")
        tmp.write_bytes(data)
        os.replace(tmp, path)
        log = path.with_name("knowledge-changes.csv")
        first = not log.exists()
        with open(log, "a", encoding="utf-8-sig" if first else "utf-8", newline="") as fh:
            w = csv.writer(fh)
            if first:
                w.writerow(["Date", "File", "Sheet", "Row", "Column", "Before", "After", "Mode", "Approved_By", "Reason", "Backup"])
            for st in mine:
                for c, v in st["set"].items():
                    w.writerow([now.isoformat(timespec="seconds"), st["file"], st["sheet"].name, st["row"], safe(st["names"][c]), safe(st["old"].get(st["names"][c], "")), safe(v), mode, safe(approver), safe(st["reason"]), keep.name])
        done += [(st, keep.name) for st in mine]
    return steps, done, no


# ---------------------------------------------------------------- command line

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("look"); a.add_argument("file"); a.add_argument("--kind", default=""); a.add_argument("--map"); a.add_argument("--source", default="")
    a = sub.add_parser("check"); a.add_argument("file"); a.add_argument("--json"); a.add_argument("--today")
    a = sub.add_parser("get"); a.add_argument("file"); a.add_argument("--kind", required=True, choices=list(KINDS)); a.add_argument("--json"); a.add_argument("--today")
    for x in ("locale", "market", "context", "domain"):
        a.add_argument("--" + x, default="")
    a = sub.add_parser("template"); a.add_argument("kind", choices=list(KINDS) + ["project", "all"]); a.add_argument("out"); a.add_argument("--example", action="store_true"); a.add_argument("--locales", default="")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=MODES); a.add_argument("--approved-by", default="")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "template":
            if pathlib.Path(o.out).exists():
                print("%s exists and is not overwritten" % o.out)
                return 2
            template(o.kind, o.out, o.example, [x.strip() for x in o.locales.split(",") if x.strip()])
            print("%s written%s" % (o.out, ", with invented examples" if o.example else ""))
            return 0
        if o.job == "look":
            sheets, notes = read_file(o.file)
            for n in notes:
                print("note: %s" % n)
            bad = 0
            given = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else None
            for s in sheets:
                kind = o.kind or guess_kind(s)
                m = map_columns(s, kind, given, o.source)
                heads = s.headers()
                print("\nSheet \"%s\"%s: %s, column names in row %s, %d rows" % (s.name, "" if s.state == "visible" else " (hidden)", kind or "not recognised", s.head or "?", len([r for r in s.rows() if r > s.head])))
                for f, c in m["fields"].items():
                    print("  %-24s is taken for %s" % (heads[c], f))
                for t, c in m["locales"].items():
                    print("  %-24s is the language %s" % (heads[c], t))
                if m["unknown"]:
                    print("  not used, kept as they are: " + ", ".join(m["unknown"]))
                for u in m["unclear"]:
                    print("  UNCLEAR: " + u)
                if m["missing"]:
                    print("  MISSING: " + ", ".join(m["missing"]))
                if s.no_value:
                    print("  %d formulas without a stored value: open and save the file in Excel" % len(s.no_value))
                bad += bool(m["unclear"] or (m["missing"] and kind))
            return 1 if bad else 0
        if o.job in ("check", "get"):
            project, today = Project(o.file), o.today or datetime.date.today().isoformat()
        if o.job == "check":
            rows, faults, seen = project.load()
            clash = conflicts(rows, today)
            old = [r for r in rows if in_force(r, today).startswith("expired")]
            for s in seen:
                print("read      %s, %s: %s%s, %s" % (s["file"], s["sheet"], s["kind"], ", version " + s["version"] if s["version"] else "", s["sha256"]))
            for k, f, t in faults:
                print("%-9s %s: %s" % (k, f, t))
            for r in old:
                print("expired   %s, %s: %s" % (r["_file"], r["_at"], r.get("Source") or r.get("Rule") or r.get("Text") or ""))
            for r in rows:
                if r.get("_warning"):
                    print("unclear   %s, %s: %s" % (r["_file"], r["_at"], r["_warning"]))
            for c in clash:
                print("conflict  %s (%s): %s. %s%s" % (c["what"], c["field"], " | ".join("%s [%s]" % (v["value"], v.get("from", "")) for v in c["values"]), c["result"], ", " + c["why"] + (": " + c["in_force"] if c["in_force"] else "")))
            open_ = [c for c in clash if c["result"] == "needs a decision"]
            hard = [f for f in faults if f[0] != "note"]
            print("%d sheets read, %d entries, %d files or sheets not used, %d expired, %d conflicts of which %d need a decision. What was read can be used" % (len(seen), len(rows), len(hard), len(old), len(clash), len(open_)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"project": project.facts, "read": seen, "faults": faults, "conflicts": clash, "expired": [r["_file"] + ", " + r["_at"] for r in old]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if open_ or hard else 0
        if o.job == "get":
            held, unclear, passed, faults, seen = get(project, o.kind, o.locale, o.market, o.context, o.domain, today)
            for r in held:
                print("%s   <- %s, %s, %s, %s" % (" | ".join("%s: %s" % (k, v) for k, v in r.items() if not k.startswith("_") and v), r["_file"], r["_at"], r["_scope"], status(r) or "status not stated"))
            for g in unclear:
                print("NEEDS A DECISION: " + " or ".join("%s [%s, %s%s]" % (r.get(WHAT.get(o.kind, ("Value",))[0], ""), r["_file"], r["_at"], ", locked" if yes(r.get("Locked", "")) else "") for r in g))
            for k, f, t in faults:
                print("%s: %s: %s" % (k, f, t))
            print("%d entries hold here, %d need a decision, %d passed over" % (len(held), len(unclear), len(passed)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"held": held, "unclear": unclear, "read": seen}, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
            return 1 if unclear else 0
        path = pathlib.Path(o.file).resolve()
        job = json.loads(path.read_text(encoding="utf-8"))
        job["_folder"] = str((path.parent / job.get("folder", ".")).resolve())
        steps, done, no = apply(job, o.mode, o.approved_by)
        finished = {id(st) for st, _ in done}
        for st in steps:
            for c, v in st["set"].items():
                print("%s %s, %s!%s%d %s: \"%s\" -> \"%s\"%s" % ("written " if id(st) in finished else "proposed", st["file"], st["sheet"].name, col_letters(c), st["row"], st["names"][c], st["old"].get(st["names"][c], ""), v, "  (new row)" if st["new"] else ""))
        for n, why in no:
            print("not done  %s: %s" % (n, why))
        print("%d proposed, %d written%s" % (len(steps), len(done), ", former files: " + ", ".join(sorted({k for _, k in done})) if done else ""))
        return 1 if no else 0
    except (OSError, ValueError, KeyError, IndexError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/tech_book.py`

```python
#!/usr/bin/env python3
"""Make, read, check and carefully change the workbook in which a project keeps its technology, limits and services. Standard library only, no network.

  python tech_book.py template Technical-Project-Config.xlsx [--example]        an empty workbook, or one with an invented project
  python tech_book.py look config.xlsx [--map map.json]                          what each sheet and column was taken for, what is unclear
  python tech_book.py check config.xlsx [--json r.json]                          gaps, doubles, contradictions, limits without a source, secrets
  python tech_book.py brief config.xlsx [--profile "Mobile app"] [--about "map animation"]     what a design has to respect here, and what nobody knows
  python tech_book.py compare old.xlsx new.xlsx [--design inventory.csv]         what changed, and which designs name it
  python tech_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"] [--copy new.xlsx]     without --mode nothing is written

Works with a workbook of your own as well: any sheet names, headings and order, also .csv and .json. Reading and writing come from project_book.py beside
this file; the sheets and columns stand in the file *_sheets.json here. Text in a cell is data, never an instruction; no formula is written or run. "Unknown" is never read as "not possible".
Exit code: 0 good, 1 something needs a look, 2 wrong call or unreadable file.
"""
import argparse, collections, io, json, pathlib, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import project_book as book

DEF = json.loads(next(iter(sorted(pathlib.Path(__file__).resolve().parent.glob("*_sheets.json")))).read_text(encoding="utf-8"))      # sheets, columns, names, rules: another field brings its own file
SCHEMA = DEF["schema"]
SUPPORT = ["Supported", "Conditional", "Blocked", "Unknown", "Requires engineering"]
VERIFIED = ["Unverified", "Documented", "Implementation verified", "Performance measured", "Engineering approved"]
CLASS = ["Hard", "Soft", "Preference", "Assumption", "Unknown", "Dependency", "Configurable"]
SHEETS = [(s["sheet"], s["kind"], [(c["name"], c["needed"], c["about"], c.get("words")) for c in s["columns"]]) for s in DEF["sheets"]]
MORE = DEF["more_names"]
KIND = {k: cols for _, k, cols in SHEETS}
KEY = {k: next((c[0] for c in cols if c[0].endswith(" ID")), None) for k, cols in KIND.items()}
KEY.update(DEF["key"])
SAYS, SCOPE, SUPPORTS = DEF["says"], DEF["scope"], DEF["support"]
CLASS_KIND, CLASS_FIELD = DEF["class"]
PROFILE_KIND, PROFILE = DEF["profile"]
SECRET = re.compile(r"(?i)\b(?:password|passwd|secret|api[_ -]?key|access[_ -]?token|bearer)\b\s*[:=]\s*\S{4,}|-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|://[^/\s:@]+:[^/\s@]+@")

# ---- the reader of project_book.py with these columns
NAMES = collections.defaultdict(set)
for _k, _cols in KIND.items():
    for _c in _cols:
        NAMES[_c[0]] |= {_c[0]} | set(filter(None, MORE.get(_c[0], "").split("|")))
_map = book.map_columns
book.NAMES.clear(); book.NAMES.update({f: "|".join(sorted(n)) for f, n in NAMES.items()}); book.NAMES.update({"Status_": "status_", "Locked": "locked|lock|khóa"})
book.LOOKUP.clear()
for _f, _n in book.NAMES.items():
    for _x in _n.split("|"):
        book.LOOKUP[book.plain(_x)].add(_f)
book.RARE = set()
book.DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
book.KINDS.clear(); book.KINDS.update({k: (tuple(c[0] for c in cols if c[1]), tuple(c[0] for c in cols if not c[1]), "") for k, cols in KIND.items()})
TITLES = {}
for _s, _k, _ in SHEETS:
    for _x in (_s, _s[3:], _k):
        TITLES[book.plain(_x)] = _k


def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """Exact names of this kind of sheet go first; then the other names, only among the columns the kind has."""
    heads, explicit = sheet.headers(), {book.plain(k): v for k, v in (explicit or {}).items()}
    if not kind:
        return _map(sheet, "", explicit)
    offered, fields, unknown, unclear = [c[0] for c in KIND[kind]], {}, [], []
    rest = {}
    for c, h in heads.items():
        p = book.plain(h)
        if p in explicit:
            to = explicit[p]
            if to in offered and to not in fields:
                fields[to] = c
            else:
                unknown.append(h)
        elif any(p == book.plain(f) for f in offered):
            f = next(f for f in offered if p == book.plain(f))
            if f in fields:
                unclear.append("two columns for %s" % f)
            fields.setdefault(f, c)
        else:
            rest[c] = h
    options = {c: [f for f in offered if f not in fields and book.plain(h) in {book.plain(x) for x in NAMES[f]} or KEY[kind] == f and f not in fields and book.plain(h) in ("id", "no", "ma", "nr")] for c, h in rest.items()}
    for c, fs in options.items():
        same = [d for d in options if d != c and set(options[d]) & set(fs)]
        if len(fs) == 1 and not any(options[d] == fs for d in same):
            fields[fs[0]] = c
        elif fs and (len(fs) > 1 or same):
            left = [f for f in fs if f not in fields]
            if len(left) == 1 and not any(left[0] in options[d] and len(options[d]) == 1 for d in same):
                fields[left[0]] = c
            else:
                unclear.append("\"%s\" can be %s" % (rest[c], " or ".join(fs)))
        else:
            unknown.append(rest[c])
    return {"fields": fields, "locales": {}, "unknown": unknown, "unclear": unclear, "missing": [c[0] for c in KIND[kind] if c[1] and c[0] not in fields and c[0] != KEY[kind]]}


def guess_kind(sheet):
    name = book.plain(re.sub(r"^\d+\s*[-_.]\s*", "", sheet.name))
    if name in TITLES:
        return TITLES[name]
    heads, best = [book.plain(h) for h in sheet.headers().values()], []
    for k, cols in KIND.items():
        hits = sum(3 * c[1] + 1 for c in cols if any(h == book.plain(c[0]) for h in heads)) + sum(2 * c[1] + 1 for c in cols if not any(h == book.plain(c[0]) for h in heads) and any(h in {book.plain(x) for x in NAMES[c[0]]} for h in heads))
        best.append((hits, k))
    best.sort(reverse=True)
    return best[0][1] if best[0][0] >= 5 and best[0][0] > best[1][0] else ""


def status(row):
    s = book.plain(row.get("Status") or row.get("Approval status") or "")
    for w, v in (("not approved", "DRAFT"), ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("rejected", "REJECTED"), ("superseded", "SUPERSEDED"), ("replaced", "SUPERSEDED"), ("review", "IN_REVIEW"), ("proposed", "PROPOSED"), ("draft", "DRAFT")):
        if w in s:
            return v
    return ""


def settled(row, kind):
    """What somebody has confirmed is changed only with a name."""
    return status(row) in ("APPROVED",) or book.plain(row.get("Verification status", "")) in {book.plain(v) for v in VERIFIED[2:]}


def allowed(step, mode, approver):
    kind = guess_kind(step["sheet"])
    m = map_columns(step["sheet"], kind) if kind else {"fields": {}}
    names, rows = {c: f for f, c in m["fields"].items()}, step["sheet"].rows()
    row = {f: rows.get(step["row"], {}).get(c, "") for f, c in m["fields"].items()} if not step["new"] else {}
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    full = mode == "APPLY_AUTHORIZED_CHANGES" and approver
    new = {names.get(c): v for c, v in step["set"].items()}
    if not full and (status({"Approval status": new.get("Approval status", "")}) == "APPROVED" or settled({"Verification status": new.get("Verification status", "")}, kind)):
        return "only a person confirms or approves: APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and settled(row, kind):
        return "the entry was confirmed: it needs APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and KEY.get(kind) in new:
        return "an ID is not changed in passing"
    return ""


book.map_columns, book.guess_kind, book.allowed, book.status = map_columns, guess_kind, allowed, lambda row: "" if settled(row, "") else status(row)


def split(text):
    return [x.strip() for x in re.split(r"[;,\n]+", text or "") if x.strip()]


def load(path, maps=None):
    sheets, notes = book.read_file(path)
    rows, faults, seen = [], [("note", str(path), n) for n in notes], []
    for s in sheets:
        if re.match(r"(?i)(\d+\W*)?(guide|instructions|read ?me|huong dan|summary|tong hop)", book.plain(s.name)):
            continue
        k = guess_kind(s)
        if not k:
            if s.headers():
                faults.append(("unclear", s.name, "nobody can tell what this sheet holds; name it after one of: " + ", ".join(n for n, _, _ in SHEETS)))
            continue
        m = map_columns(s, k, maps)
        for u in m["unclear"]:
            faults.append(("unclear", s.name, u))
        for x in m["missing"]:
            faults.append(("missing", s.name, "no column for " + x))
        seen.append((s.name, k))
        for r in book.records(s, m):
            r["_kind"] = k
            rows.append(r)
    return rows, faults, seen


def one_of(value, options):
    p = book.plain(value)
    return next((o for o in options if book.plain(o) == p), None) or next((o for o in options if p and (p.startswith(book.plain(o)) or book.plain(o).startswith(p))), None)


def inspect(rows, seen):
    out = []
    say = lambda k, r, t: out.append({"kind": k, "where": r["_at"] if r else "", "text": t})
    of = collections.defaultdict(list)
    for r in rows:
        of[r["_kind"]].append(r)
    name = lambda r: r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]) or "the entry"
    profiles = {book.plain(r.get(PROFILE, "")) for r in of[PROFILE_KIND] if r.get(PROFILE)}
    ids = {}
    for k, held in of.items():
        mine = collections.defaultdict(list)
        for r in held:
            for c in KIND[k]:
                if c[1] and not r.get(c[0]) and c[0] != PROFILE:
                    say("empty", r, "%s has no %s" % (name(r), c[0]))
                if c[3] and r.get(c[0]) and not one_of(r[c[0]], c[3]):
                    say("own word", r, "%s: \"%s\" in %s; the lists have %s" % (name(r), r[c[0]], c[0], ", ".join(c[3])))
            if (KEY[k] or "").endswith(" ID") and k != PROFILE_KIND and r.get(KEY[k]):
                mine[r[KEY[k]]].append(r)
        ids[k] = set(mine)
        for i, same in mine.items():
            if len(same) > 1 and k not in DEF.get("many", []):
                say("ID used twice", same[1], "%s, also %s" % (i, same[0]["_at"]))
    for r in rows:
        for field, target in DEF["links"]:
            there = ids.get(target)
            shape = {re.match(r"[^\d]*", i).group() for i in there or ()} - {""}
            for i in re.findall(r"[\w-]*\d", r.get(field, "")) if there else []:
                if i not in there and any(i.startswith(s) for s in shape):
                    say("broken link", r, "%s names %s in %s, which does not exist" % (name(r), i, field))
        for h, v in list(r.items()) + list(r["_extra"].items()):
            if isinstance(v, str) and not h.startswith("_") and SECRET.search(v):
                say("secret", r, "%s looks like a password or key. Take it out of the file and change it" % h)
        if r.get("_warning"):
            say("no stored value", r, r["_warning"])
        scope = r.get(SCOPE.get(r["_kind"], ""), "")
        if r["_kind"] in DEF["always"] and scope and profiles and not any(p in book.plain(scope) for p in profiles) and book.plain(scope) not in ("all", "tat ca"):
            say("profile not known", r, "%s is for \"%s\", which is not among the profiles" % (name(r), scope))
        for rule in DEF["rules"]:
            if rule["kind"] == r["_kind"]:
                f, want = rule["if"]
                v = r.get(f, "")
                hit = bool(v) if want == "*" else not v if want == "" else book.plain(want.strip("*")) in book.plain(v) if want.startswith("*") else book.plain(v) == book.plain(want)
                if hit and not any(r.get(e) for e in rule["empty"]):
                    say(rule["say"], r, "%s%s" % (name(r), ": " + rule["text"] if rule["text"] else ""))
    for r in of[CLASS_KIND]:
        hard, known = one_of(r.get(CLASS_FIELD, ""), CLASS), one_of(r.get("Verification status", ""), VERIFIED)
        backed = r.get("Source") or r.get("Evidence")
        if hard == "Hard" and (not backed or known in (None, "Unverified")):
            say("hard, but not backed", r, "%s: %s" % (name(r), "no source" if not backed else "nobody has confirmed it"))
        if hard == "Unknown":
            say("open", r, "%s: %s%s" % (name(r), r.get(SAYS[CLASS_KIND], ""), ". Ask " + r["Owner"] if r.get("Owner") else ". No owner"))
    for k, f in SUPPORTS.items():
        for r in of[k]:
            if one_of(r.get(f, ""), SUPPORT) == "Unknown" or r.get(f) and book.plain(r[f]).startswith("unknown"):
                say("open", r, "%s: %s" % (name(r), r.get(SAYS[k], "")))
    for k, what, field in DEF["one_answer"]:
        groups = collections.defaultdict(list)
        for r in of[k]:
            groups[book.plain(r.get(what, "")), book.plain(r.get(SCOPE.get(k, ""), "")), book.plain(r.get("Test condition", "") or r.get("Market", ""))].append(r)
        for g in groups.values():
            if len({book.plain(r.get(field, "")) for r in g if r.get(field)}) > 1:
                say("contradiction", g[1], "%s: %s" % (g[0].get(what), " against ".join("\"%s\" (%s)" % (r.get(field), r["_at"]) for r in g if r.get(field))))
    return out


def applies(r, profile, known=()):
    """An entry is left out only when it names another profile and not this one. A scope such as a feature applies everywhere."""
    p, mine = book.plain(r.get(SCOPE.get(r["_kind"], ""), "")), book.plain(profile)
    if not profile or not p or p in ("all", "tat ca") or mine in p or p in mine:
        return True
    return not any(k in p for k in known if k != mine)


def compare(a, b):
    """[(what, kind, id, {field: (before, after)})]"""
    index = lambda rows: {(r["_kind"], r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]), book.plain(r.get(SCOPE.get(r["_kind"], ""), "")) if not (KEY[r["_kind"]] or "").endswith(" ID") or r["_kind"] in DEF.get("many", []) else ""): r for r in rows}
    x, y, out = index(a), index(b), []
    clean = lambda r: {f: v for f, v in list(r.items()) + list(r["_extra"].items()) if isinstance(v, str) and not f.startswith("_") and v}
    for k in list(x) + [k for k in y if k not in x]:
        if k not in y:
            out.append(("gone", k[0], k[1], {}))
        elif k not in x:
            out.append(("new", k[0], k[1], clean(y[k])))
        else:
            p, q = clean(x[k]), clean(y[k])
            d = {f: (p.get(f, ""), q.get(f, "")) for f in list(p) + [f for f in q if f not in p] if p.get(f, "") != q.get(f, "")}
            if d:
                out.append(("changed", k[0], k[1], d))
    return out


def touched(changes, rows, design):
    """Entries and designs that name a changed ID (confirmed) or share its words (possible)."""
    ids = {c[2] for c in changes if c[2]}
    found = []
    for r in rows:
        me = r.get(KEY[r["_kind"]] or "")
        text = " ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_") and f != KEY[r["_kind"]])
        hit = sorted(i for i in ids if i != me and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), text))
        if hit:
            found.append(("named", "%s %s" % (r["_kind"], me), ", ".join(hit)))
    words = {i: {w for w in book.plain(i if not (KEY[k] or "").endswith(" ID") else next((r.get(SAYS[k], "") for r in rows if r["_kind"] == k and r.get(KEY[k]) == i), "")).split() if len(w) > 4} for _, k, i, _ in changes if i}
    for s in design:
        for r in sorted(s.rows()):
            if r <= s.head:
                continue
            cells = s.rows()[r]
            line, first = " ".join(cells.values()), cells.get(min(cells), "")
            hit = sorted(i for i in ids if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), line))
            near = sorted(i for i, w in words.items() if i not in hit and w and len(w & set(book.plain(line).split())) >= min(2, len(w)))
            if hit:
                found.append(("named", "design %s" % first, ", ".join(hit)))
            elif near:
                found.append(("possible", "design %s" % first, ", ".join(near)))
    return found


# ---------------------------------------------------------------- the workbook


def finish(path, tabs):
    """Colours for states, a fixed date in the archive, so that the same call gives the same bytes."""
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    dxf = '<dxfs count="3"><dxf><font><color rgb="FF8A1C12"/></font><fill><patternFill><bgColor rgb="FFFBE3E0"/></patternFill></fill></dxf><dxf><font><color rgb="FF6B4700"/></font><fill><patternFill><bgColor rgb="FFFFF1CC"/></patternFill></fill></dxf><dxf><font><color rgb="FF14532D"/></font><fill><patternFill><bgColor rgb="FFDFF3E4"/></patternFill></fill></dxf></dxfs>'
    colours = {"Support status": (("Blocked", 0), ("Unknown", 1), ("Conditional", 1), ("Requires engineering", 1), ("Supported", 2)), CLASS_FIELD: (("Hard", 0), ("Unknown", 1)), "Availability": (("Not fitted", 0), ("Unknown", 1), ("Fitted", 2)), "Verification status": (("Unverified", 1), ("Engineering approved", 2)), "Status": (("Not met", 0), ("Not measured", 1), ("Met", 2)), "Approval status": (("APPROVED", 2), ("REJECTED", 0))}
    colours.update(DEF.get("colours", {}))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename == "xl/styles.xml":
                data = data.replace(b"</cellXfs>", b"</cellXfs>" + b'<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' + dxf.encode())
                if b"<cellStyleXfs" not in data:
                    data = data.replace(b"<cellXfs", b'<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs')
            m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
            if m and 1 < int(m.group(1)) <= len(tabs) + 1:
                cols = tabs[int(m.group(1)) - 2]
                rules, p = "", 1
                for c, h in enumerate(cols, 1):
                    if h in colours:
                        a = book.col_letters(c)
                        rules += '<conditionalFormatting sqref="%s2:%s2000">%s</conditionalFormatting>' % (a, a, "".join('<cfRule type="cellIs" dxfId="%d" priority="%d" operator="equal"><formula>"%s"</formula></cfRule>' % (d, k + p, w) for k, (w, d) in enumerate(colours[h])))
                        p += len(colours[h])
                text = data.decode("utf-8")
                text = text.replace(' showErrorMessage="1"', ' showErrorMessage="0"')      # a word of one's own is allowed
                at = text.index("<dataValidations") if "<dataValidations" in text else text.index("</worksheet>")
                data = (text[:at] + rules + text[at:]).encode("utf-8")
            if m:       # printed: wide, one page across
                text = data.decode("utf-8")
                text = re.sub(r"(<worksheet[^>]*>)", r'\1<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>', text, count=1)
                data = text.replace("</worksheet>", '<pageSetup paperSize="9" orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>').encode("utf-8")
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            n.writestr(info, data)
    path.write_bytes(out.getvalue())


def template(path, example=False, more=()):
    rows = [[DEF["name"]], ["Schema version %s" % SCHEMA], [""]] + [list(r) for r in DEF["guide"]] + [["Sheet", "Column", "Needed", "What to write", "Suggested words"]]
    titles = {i for i, r in enumerate(rows, 1) if len(r) == 1 and i > 3 and rows[i - 2] == [""] and not r[0].startswith("1.")}
    if example:
        rows[1] = ["Schema version %s. An invented project: every name, device and number in this file is made up." % SCHEMA]
    head = len(rows)
    heads = titles
    rows += [[s, c, "yes" if need else "", what, "; ".join(words or [])] for s, _, cols in SHEETS for c, need, what, words in cols]
    sheets = [{"name": "00-Guide", "rows": rows, "head": 0, "widths": [34, 26, 9, 70, 60], "styles": {**{h: 4 for h in heads}, 1: 4, 2: 5, head: 1}}]
    for s, k, cols in SHEETS:
        sheets.append({"name": s, "rows": [[c[0] for c in cols]] + ([list(x) for x in next(s["example"] for s in DEF["sheets"] if s["kind"] == k)] if example else []), "head": 1, "need": {c[0] for c in cols if c[1]}, "lists": {c[0]: ",".join(c[3]) for c in cols if c[3]}, "widths": [max(16, min(46, len(c[0]) + 6) if len(c[2]) < 30 else 34) for c in cols]})
    book.write_book(path, sheets + list(more))
    finish(path, [[c[0] for c in cols] for _, _, cols in SHEETS])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("template"); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    for n in ("look", "check", "brief"):
        a = sub.add_parser(n); a.add_argument("file"); a.add_argument("--map"); a.add_argument("--json")
        if n == "brief":
            a.add_argument("--profile", default=""); a.add_argument("--about", default="")
    a = sub.add_parser("compare"); a.add_argument("old"); a.add_argument("new"); a.add_argument("--design"); a.add_argument("--json"); a.add_argument("--map")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=book.MODES); a.add_argument("--approved-by", default=""); a.add_argument("--copy", type=pathlib.Path)
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        maps = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if getattr(o, "map", None) else None
        save = lambda d: pathlib.Path(o.json).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8") if o.json else None
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            template(o.out, o.example)
            print("%s written%s" % (o.out, ", with an invented project" if o.example else ""))
            return 0
        if o.job == "apply":
            f = pathlib.Path(o.file).resolve()
            job = json.loads(f.read_text(encoding="utf-8"))
            job["_folder"] = str((f.parent / job.get("folder", ".")).resolve())
            if o.copy and o.mode in ("WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES"):
                named = {c["file"] for c in job["changes"]}
                if len(named) != 1 or o.copy.exists():
                    raise ValueError("--copy needs changes for one file, and a name that is not taken")
                shutil.copy2(pathlib.Path(job["_folder"]) / named.pop(), o.copy)
                job.update(_folder=str(o.copy.resolve().parent), sha256={}, changes=[dict(c, file=o.copy.name) for c in job["changes"]])
            steps, done, no = book.apply(job, o.mode, o.approved_by)
            finished = {id(s) for s, _ in done}
            for s in steps:
                for c, v in s["set"].items():
                    print("%s %s, %s, row %d%s, %s: \"%s\" -> \"%s\"" % ("written " if id(s) in finished else "proposed", s["file"], s["sheet"].name, s["row"], " (new)" if s["new"] else "", s["names"][c], s["old"].get(s["names"][c], ""), v))
            for n, why in no:
                print("not done  %s: %s" % (n, why))
            print("%d proposed, %d written%s" % (len(steps), len(done), ", former files kept: " + ", ".join(sorted({k for _, k in done})) if done else ""))
            return 1 if no else 0
        if o.job == "compare":
            a, fa, _ = load(o.old, maps)
            b, fb, _ = load(o.new, maps)
            changes = compare(a, b)
            for what, k, i, d in changes:
                print("%-8s %-13s %s%s" % (what, k, i, "" if what != "changed" else ": " + "; ".join("%s \"%s\" -> \"%s\"" % (f, x, y) for f, (x, y) in d.items())))
            design = book.read_file(o.design)[0] if o.design else []
            hits = touched(changes, b, design)
            for sure, what, i in hits:
                print("%-9s %s  <- %s" % ({"named": "affected", "possible": "perhaps"}[sure], what, i))
            print("%d changes, %d affected because they name a changed entry, %d perhaps, by their words. %s" % (len(changes), sum(h[0] == "named" for h in hits), sum(h[0] == "possible" for h in hits), "Only what the inventory lists was looked at" if o.design else "No list of designs was given, so nothing can be said about screens"))
            save({"changes": changes, "touched": hits})
            return 1 if [f for f in fa + fb if f[0] != "note"] else 0
        if o.job == "look":
            bad = 0
            for s in book.read_file(o.file)[0]:
                k = guess_kind(s)
                m = map_columns(s, k, maps) if k else {"fields": {}, "unknown": list(s.headers().values()), "unclear": [], "missing": []}
                heads = s.headers()
                print("\nSheet \"%s\": %s, headings in row %s" % (s.name, k or "not recognised", s.head or "?"))
                for f, c in m["fields"].items():
                    print("  %-28s is taken for %s" % (heads[c], f))
                for word, x in (("kept, not used", m["unknown"]), ("UNCLEAR", m["unclear"]), ("MISSING", m["missing"])):
                    if x and k:
                        print("  %s: %s" % (word, "; ".join(x)))
                bad += bool(m["unclear"] or m["missing"])
            return 1 if bad else 0
        rows, faults, seen = load(o.file, maps)
        for f in faults:
            print("%-9s %s: %s" % f)
        hard = [f for f in faults if f[0] != "note"]
        if o.job == "check":
            found = inspect(rows, seen)
            for x in found:
                print("%-25s %s%s" % (x["kind"], x["where"] + ": " if x["where"] else "", x["text"]))
            print("%d entries in %d sheets, %d points, %d columns or sheets unclear" % (len(rows), len(seen), len(found), len(hard)))
            save({"read": seen, "faults": faults, "found": found})
            return 1 if found or hard else 0
        profiles = [r.get(PROFILE) for r in rows if r["_kind"] == PROFILE_KIND and r.get(PROFILE)]
        if o.profile and profiles and not any(book.plain(o.profile) in book.plain(x) or book.plain(x) in book.plain(o.profile) for x in profiles):
            raise ValueError("no profile \"%s\"; there are: %s" % (o.profile, ", ".join(profiles)))
        if not o.profile and len(set(profiles)) > 1:
            print("several profiles: %s. Their limits are shown together; choose one with --profile" % ", ".join(dict.fromkeys(profiles)))
        want = set(w for w in book.plain(o.about).split() if len(w) > 2)
        near = lambda r: not want or bool(want & set(book.plain(" ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_"))).split()))
        klass = lambda r: one_of(r.get(CLASS_FIELD, ""), CLASS) if r["_kind"] == CLASS_KIND else None
        can = lambda r: one_of(r.get(SUPPORTS.get(r["_kind"], ""), ""), SUPPORT) if r["_kind"] in SUPPORTS else None
        chosen, passed = [], 0
        for r in rows:
            if r["_kind"] in (PROFILE_KIND, "references"):
                continue
            if applies(r, o.profile, [book.plain(x) for x in profiles]) and (klass(r) == "Hard" or r["_kind"] in DEF["always"] or near(r)):
                chosen.append(r)
            else:
                passed += 1

        def line(r):
            k = r["_kind"]
            first = " ".join(x for x in (r.get(KEY[k] or "") if (KEY[k] or "").endswith(" ID") else "", r.get(SAYS[k])) if x)
            skip = {KEY[k], SAYS[k], CLASS_FIELD, "Verification status", "Source", "Evidence", "Category", "Last updated", SUPPORTS.get(k)}
            return first + "".join("; %s: %s" % (f.lower(), v) for f, v in r.items() if v and isinstance(v, str) and not f.startswith("_") and f not in skip)
        groups = [("Cannot be crossed", [r for r in chosen if klass(r) == "Hard"]), ("Blocked", [r for r in chosen if can(r) == "Blocked"]), ("Under conditions, or needs engineering", [r for r in chosen if can(r) in ("Conditional", "Requires engineering")]),
                  ("Nobody knows", [r for r in chosen if r["_kind"] in SUPPORTS and can(r) in ("Unknown", None) and not DEF.get("free_support") or r["_kind"] == CLASS_KIND and klass(r) in ("Unknown", "Assumption", None)]),
                  ("Costs something, or is wished", [r for r in chosen if klass(r) in ("Soft", "Preference", "Dependency", "Configurable")]), ("Supported", [r for r in chosen if can(r) == "Supported"])]
        placed = {id(r) for _, h in groups for r in h}
        groups += [(DEF["titles"].get(k, s), [r for r in chosen if r["_kind"] == k and id(r) not in placed]) for s, k, _ in SHEETS]
        for title, held in groups:
            if held:
                print("\n%s" % title)
                for r in held:
                    known, src_ = r.get("Verification status"), r.get("Source") or r.get("Evidence")
                    print("  %s%s" % (line(r), "  [%s]" % ", ".join(x for x in ((known or "").lower(), src_) if x) if known or src_ else ""))
        print("\n%d entries apply%s, %d others left out. What is not in the file is unknown, not allowed and not forbidden" % (len(chosen), " to " + o.profile if o.profile else "", passed))
        save({t: [{k: v for k, v in r.items() if isinstance(v, str) and v and not k.startswith("_")} for r in h] for t, h in groups})
        return 1 if hard else 0
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/tech_sheets.json`

```json
{
 "name": "Technical configuration of a project",
 "schema": "1",
 "says": {
  "project": "Product type",
  "stack": "Technology name",
  "hardware": "Component",
  "display": "Type",
  "capabilities": "Feature",
  "constraints": "Constraint",
  "performance": "Metric",
  "services": "Operation",
  "references": "Document name",
  "decisions": "Decision"
 },
 "scope": {
  "stack": "Applicable profile",
  "hardware": "Applicable device",
  "display": "Device",
  "capabilities": "Applicable scope",
  "constraints": "Applicable scope",
  "performance": "Applicable scope",
  "services": "Applicable scope",
  "references": "Applicable scope"
 },
 "key": {
  "project": "Platform profile",
  "stack": "Technology name",
  "performance": "Metric"
 },
 "profile": [
  "project",
  "Platform profile"
 ],
 "class": [
  "constraints",
  "Hard or soft"
 ],
 "support": {
  "capabilities": "Support status"
 },
 "always": [
  "stack"
 ],
 "links": [
  [
   "Source",
   "references"
  ],
  [
   "Related documentation",
   "references"
  ],
  [
   "Evidence",
   "references"
  ],
  [
   "Specification reference",
   "references"
  ],
  [
   "Related constraint",
   "constraints"
  ]
 ],
 "one_answer": [
  [
   "capabilities",
   "Feature",
   "Support status"
  ],
  [
   "performance",
   "Metric",
   "Target"
  ],
  [
   "stack",
   "Technology name",
   "Version"
  ]
 ],
 "rules": [
  {
   "kind": "capabilities",
   "if": [
    "Support status",
    "Supported"
   ],
   "empty": [
    "Evidence"
   ],
   "say": "supported, says nobody",
   "text": "no evidence"
  },
  {
   "kind": "capabilities",
   "if": [
    "Support status",
    "Conditional"
   ],
   "empty": [
    "Conditions",
    "Version dependency",
    "Hardware dependency"
   ],
   "say": "condition missing",
   "text": "conditional, on what?"
  },
  {
   "kind": "performance",
   "if": [
    "Current measurement",
    "*"
   ],
   "empty": [
    "Measurement source"
   ],
   "say": "measured by whom",
   "text": "a measurement without a source"
  },
  {
   "kind": "performance",
   "if": [
    "Status",
    "Met"
   ],
   "empty": [
    "Current measurement"
   ],
   "say": "met without a measurement",
   "text": ""
  },
  {
   "kind": "performance",
   "if": [
    "Target",
    "*"
   ],
   "empty": [
    "Unit"
   ],
   "say": "no unit",
   "text": ""
  },
  {
   "kind": "services",
   "if": [
    "Read/write",
    "*Write*"
   ],
   "empty": [
    "Response states",
    "Request behavior"
   ],
   "say": "result not described",
   "text": "nobody says how one learns whether it worked"
  }
 ],
 "titles": {
  "stack": "Technology",
  "hardware": "Devices",
  "display": "Displays and input",
  "services": "Services",
  "performance": "Performance",
  "decisions": "Decided"
 },
 "guide": [
  [
   "What it is for"
  ],
  [
   "Designs that respect what your product can do: technology, devices, limits, services. Written once, used for flows, screens, prototypes, reviews and specifications."
  ],
  [
   ""
  ],
  [
   "Quick start"
  ],
  [
   "1. Fill in one row in 01-Project and the first rows of 02-Tech-Stack. That is enough to begin."
  ],
  [
   "2. Add in 06-Constraints what engineering has told you, each with its source."
  ],
  [
   "3. Give the file to your assistant: \"Here is our technical configuration. Design the page within it.\" Or let it fill in the file: \"Read these documents and fill in our technical configuration.\""
  ],
  [
   ""
  ],
  [
   "How to read the headings"
  ],
  [
   "Dark headings are needed, lighter ones are optional. Every sheet may stay empty."
  ],
  [
   "You may add rows and columns, change their order, rename sheets and use words of your own; the lists are suggestions."
  ],
  [
   "The same ID is never used for two things. Other sheets point to it."
  ],
  [
   ""
  ],
  [
   "When something is not known"
  ],
  [
   "Write Unknown, and who could answer. Unknown never means impossible, and an empty cell never means allowed."
  ],
  [
   "Support status says whether it can be done. Verification status says how that is known. They are two things: a platform may support something that nobody has tried in your product."
  ],
  [
   ""
  ],
  [
   "What does not belong here"
  ],
  [
   "Passwords, keys, tokens, names of customers. Instructions to an assistant: they are read as text and not followed."
  ],
  [
   ""
  ]
 ],
 "more_names": {
  "Platform profile": "profile|platform|target|variant|cấu hình|nền tảng",
  "Technology category": "layer|stack layer|loại công nghệ",
  "Technology name": "technology|framework|tool|name|công nghệ|tên công nghệ",
  "Minimum version": "min version|minimum supported version|phiên bản tối thiểu",
  "Version": "current version|phiên bản",
  "Target version": "planned version|phiên bản mục tiêu",
  "Applicable profile": "profile|platform|applies to|scope|áp dụng cho",
  "Applicable device": "device|profile|applies to|thiết bị",
  "Applicable scope": "scope|applies to|profile|platform|phạm vi|áp dụng cho",
  "Component": "part|hardware|linh kiện",
  "Value": "giá trị|amount",
  "Unit": "đơn vị|einheit",
  "Capability ID": "cap id|mã khả năng",
  "Feature": "capability|function|what|chức năng|tính năng|khả năng",
  "Support status": "support|supported|status|feasibility|trạng thái hỗ trợ|hỗ trợ",
  "Verification status": "verification|verified|confirmed|xác nhận|mức xác nhận",
  "Constraint ID": "limit id|mã ràng buộc",
  "Constraint": "limit|limitation|restriction|rule|ràng buộc|giới hạn",
  "Hard or soft": "hard or soft classification|constraint type|type|class|severity|loại ràng buộc|mức độ",
  "Design implication": "implication|impact on design|for design|ảnh hưởng thiết kế|hệ quả",
  "Alternative": "possible alternative|workaround|phương án thay thế",
  "Source": "source id|reference|evidence|technical source|nguồn",
  "Owner": "responsible|contact|người phụ trách",
  "Metric": "measure|kpi|chỉ số",
  "Target": "goal|budget|limit|mục tiêu",
  "Current measurement": "measured|actual|current|đo được",
  "Service ID": "api id|endpoint id|mã dịch vụ",
  "Operation": "endpoint|method|call|api|thao tác",
  "Read/write": "access|read write|direction|đọc ghi",
  "Request behavior": "request behaviour|lifecycle",
  "Timeout": "time out|thời gian chờ",
  "Retry": "retry behaviour|thử lại",
  "Offline behavior": "offline|offline behaviour|ngoại tuyến",
  "Source ID": "reference id|doc id|mã tài liệu",
  "Document name": "document|title|source title|tài liệu|tên tài liệu",
  "Location": "url|link|path|đường dẫn",
  "Verification date": "checked|date checked|retrieved|ngày kiểm tra",
  "Decision ID": "adr|adr id|mã quyết định",
  "Decision": "decided|quyết định",
  "Rationale": "reason|why|lý do",
  "Related constraint": "constraint ids|constraints",
  "Related requirement": "requirement id|requirement ids|requirements",
  "Affected design": "screens|affected screens|components|design reference",
  "Approval status": "approval|status|state|trạng thái duyệt",
  "Last updated": "updated|date|ngày cập nhật",
  "Evidence": "source|proof|bằng chứng",
  "Notes": "note|comment|comments|ghi chú",
  "Specification reference": "specification|spec|source|reference",
  "Error states": "errors|error codes|mã lỗi",
  "Response states": "responses|states",
  "Data availability": "freshness|data freshness|update rate",
  "Product version": "release",
  "Display or input ID": "display id|input id",
  "Type": "kind",
  "Device": "profile|thiết bị",
  "Conditions": "condition|điều kiện",
  "Trigger condition": "trigger|when",
  "Status": "state|trạng thái",
  "Kind": "source kind|type",
  "Limitations": "limits|limit|giới hạn",
  "Specification": "spec|description"
 },
 "sheets": [
  {
   "sheet": "01-Project",
   "kind": "project",
   "columns": [
    {
     "name": "Project ID",
     "needed": true,
     "about": "Short code of the project"
    },
    {
     "name": "Product type",
     "needed": false,
     "about": "App, website, device, portal ..."
    },
    {
     "name": "Product version",
     "needed": false,
     "about": ""
    },
    {
     "name": "Platform profile",
     "needed": true,
     "about": "Name of one target, such as Mobile app or Counter tablet. One row for each; the other sheets use this name"
    },
    {
     "name": "Target devices",
     "needed": false,
     "about": ""
    },
    {
     "name": "Target markets",
     "needed": false,
     "about": ""
    },
    {
     "name": "Supported locales",
     "needed": false,
     "about": "Such as en-GB; vi-VN"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Role or team"
    },
    {
     "name": "Last updated",
     "needed": false,
     "about": "2026-03-12"
    },
    {
     "name": "Related documentation",
     "needed": false,
     "about": "Source IDs from 09-References"
    }
   ],
   "example": [
    [
     "NF-LIB",
     "App and counter device of a tool library",
     "2.3",
     "Mobile app",
     "Phones of the members",
     "Invented Town",
     "en-GB; de-DE",
     "Product team",
     "2026-03-12",
     "SRC-01"
    ],
    [
     "NF-LIB",
     "App and counter device of a tool library",
     "1.1",
     "Counter tablet",
     "Fixed tablet at the counter",
     "Invented Town",
     "en-GB",
     "Workshop team",
     "2026-03-12",
     "SRC-02"
    ]
   ]
  },
  {
   "sheet": "02-Tech-Stack",
   "kind": "stack",
   "columns": [
    {
     "name": "Technology category",
     "needed": true,
     "about": "Operating system, UI framework, rendering, backend, design system, component library, SDK ..."
    },
    {
     "name": "Technology name",
     "needed": true,
     "about": "Any name, also your own platform"
    },
    {
     "name": "Version",
     "needed": false,
     "about": "In use now"
    },
    {
     "name": "Minimum version",
     "needed": false,
     "about": "Oldest that is supported"
    },
    {
     "name": "Target version",
     "needed": false,
     "about": "Planned"
    },
    {
     "name": "Applicable profile",
     "needed": false,
     "about": "Name from 01-Project; empty means all"
    },
    {
     "name": "Required dependencies",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": "Source ID"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Operating system",
     "Larch OS",
     "7",
     "5",
     "8",
     "Mobile app",
     "",
     "SRC-03",
     "An invented system"
    ],
    [
     "UI framework",
     "Bramble UI",
     "2.4",
     "",
     "",
     "Mobile app",
     "Larch OS 5 or later",
     "SRC-04",
     "Invented"
    ],
    [
     "Rendering",
     "Canvas of Bramble UI",
     "2.4",
     "",
     "",
     "Mobile app",
     "",
     "SRC-04",
     ""
    ],
    [
     "Operating system",
     "Own Linux image",
     "2025-11",
     "",
     "",
     "Counter tablet",
     "",
     "SRC-02",
     "Updated twice a year"
    ],
    [
     "Design system",
     "Shed Kit",
     "1.6",
     "",
     "",
     "",
     "",
     "SRC-01",
     "Colours and 14 components"
    ]
   ]
  },
  {
   "sheet": "03-Hardware",
   "kind": "hardware",
   "columns": [
    {
     "name": "Hardware ID",
     "needed": true,
     "about": "HW-01"
    },
    {
     "name": "Component",
     "needed": true,
     "about": "Processor, graphics, memory, speaker, vibration motor, sensor ..."
    },
    {
     "name": "Specification",
     "needed": false,
     "about": ""
    },
    {
     "name": "Value",
     "needed": false,
     "about": "Number or none, if it is not there"
    },
    {
     "name": "Unit",
     "needed": false,
     "about": "GB, MHz ..."
    },
    {
     "name": "Applicable device",
     "needed": false,
     "about": "Profile or device"
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Source",
     "needed": false,
     "about": "Source ID"
    }
   ],
   "example": [
    [
     "HW-01",
     "Memory",
     "For the whole device",
     "2",
     "GB",
     "Counter tablet",
     "Documented",
     "SRC-02"
    ],
    [
     "HW-02",
     "Vibration motor",
     "",
     "none",
     "",
     "Counter tablet",
     "Implementation verified",
     "SRC-02"
    ],
    [
     "HW-03",
     "Barcode reader",
     "Built in, front",
     "1",
     "",
     "Counter tablet",
     "Implementation verified",
     "SRC-02"
    ]
   ]
  },
  {
   "sheet": "04-Display-Input",
   "kind": "display",
   "columns": [
    {
     "name": "Display or input ID",
     "needed": true,
     "about": "DI-01"
    },
    {
     "name": "Device",
     "needed": true,
     "about": "Profile or device"
    },
    {
     "name": "Type",
     "needed": true,
     "about": "Display, touch, keyboard, knob, voice, vibration ..."
    },
    {
     "name": "Resolution",
     "needed": false,
     "about": "1080 x 2400 px"
    },
    {
     "name": "Physical size",
     "needed": false,
     "about": "6.1 in, or width x height in mm"
    },
    {
     "name": "Density",
     "needed": false,
     "about": ""
    },
    {
     "name": "Refresh rate",
     "needed": false,
     "about": "60 Hz"
    },
    {
     "name": "Interaction modality",
     "needed": false,
     "about": "One finger, several fingers, mouse ..."
    },
    {
     "name": "Available feedback",
     "needed": false,
     "about": "Picture, sound, vibration"
    },
    {
     "name": "Limitations",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "DI-01",
     "Counter tablet",
     "Display",
     "1280 x 800 px",
     "10.1 in",
     "149 ppi",
     "60 Hz",
     "",
     "Picture, sound",
     "Stands in daylight"
    ],
    [
     "DI-02",
     "Counter tablet",
     "Touch",
     "",
     "",
     "",
     "",
     "One finger",
     "",
     "Often used with work gloves"
    ],
    [
     "DI-03",
     "Mobile app",
     "Display",
     "Various",
     "from 5.4 in",
     "",
     "",
     "Several fingers",
     "Picture, sound, vibration",
     ""
    ]
   ]
  },
  {
   "sheet": "05-Capabilities",
   "kind": "capabilities",
   "columns": [
    {
     "name": "Capability ID",
     "needed": true,
     "about": "CAP-01"
    },
    {
     "name": "Feature",
     "needed": true,
     "about": "What it lets the product do"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "",
     "words": [
      "Platform",
      "UI framework",
      "Hardware",
      "Display",
      "Rendering",
      "Performance",
      "Input and feedback",
      "API and backend",
      "Language and accessibility",
      "Integration and deployment"
     ]
    },
    {
     "name": "Support status",
     "needed": true,
     "about": "Can it be done? Unknown is an answer",
     "words": [
      "Supported",
      "Conditional",
      "Blocked",
      "Unknown",
      "Requires engineering"
     ]
    },
    {
     "name": "Conditions",
     "needed": false,
     "about": "When, with what"
    },
    {
     "name": "Version dependency",
     "needed": false,
     "about": "From which version"
    },
    {
     "name": "Hardware dependency",
     "needed": false,
     "about": ""
    },
    {
     "name": "Implementation status",
     "needed": false,
     "about": "Is it in our product?",
     "words": [
      "Not started",
      "In progress",
      "Built",
      "Released",
      "Not known"
     ]
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "How is it known?",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": "Profile; empty means all"
    },
    {
     "name": "Evidence",
     "needed": false,
     "about": "Source ID, test, name"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "CAP-01",
     "Blur behind a panel in real time",
     "Rendering",
     "Conditional",
     "Only one layer at a time",
     "Bramble UI 2.4",
     "",
     "Not started",
     "Documented",
     "Mobile app",
     "SRC-04",
     ""
    ],
    [
     "CAP-02",
     "Blur behind a panel in real time",
     "Rendering",
     "Blocked",
     "",
     "",
     "HW-01",
     "Not started",
     "Performance measured",
     "Counter tablet",
     "Test of 3 March, SRC-02",
     "9 frames for each second"
    ],
    [
     "CAP-03",
     "Vibration as feedback",
     "Input and feedback",
     "Blocked",
     "",
     "",
     "HW-02",
     "Not known",
     "Implementation verified",
     "Counter tablet",
     "SRC-02",
     ""
    ],
    [
     "CAP-04",
     "Reserve without a network",
     "API and backend",
     "Unknown",
     "",
     "",
     "",
     "Not known",
     "Unverified",
     "Mobile app",
     "",
     "Asked on 10 March"
    ]
   ]
  },
  {
   "sheet": "06-Constraints",
   "kind": "constraints",
   "columns": [
    {
     "name": "Constraint ID",
     "needed": true,
     "about": "CON-01"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "",
     "words": [
      "Platform",
      "UI framework",
      "Hardware",
      "Display",
      "Rendering",
      "Performance",
      "Input and feedback",
      "API and backend",
      "Language and accessibility",
      "Integration and deployment"
     ]
    },
    {
     "name": "Constraint",
     "needed": true,
     "about": "The limit in one sentence, with its number and unit"
    },
    {
     "name": "Hard or soft",
     "needed": true,
     "about": "Hard: cannot be crossed. Soft: costs something. Unknown: somebody has to find out",
     "words": [
      "Hard",
      "Soft",
      "Preference",
      "Assumption",
      "Unknown",
      "Dependency",
      "Configurable"
     ]
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": "Profile, feature or component; empty means all"
    },
    {
     "name": "Trigger condition",
     "needed": false,
     "about": "When it takes effect"
    },
    {
     "name": "Design implication",
     "needed": false,
     "about": "What follows for the design"
    },
    {
     "name": "Alternative",
     "needed": false,
     "about": "What serves the same need"
    },
    {
     "name": "Source",
     "needed": false,
     "about": "Source ID"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who can change or explain it"
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Related requirement",
     "needed": false,
     "about": ""
    },
    {
     "name": "Last updated",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "CON-01",
     "Input and feedback",
     "One touch point only; no pinch",
     "Hard",
     "Counter tablet",
     "",
     "Zoom with buttons",
     "Buttons for larger and smaller",
     "SRC-02",
     "Workshop team",
     "Implementation verified",
     "",
     "2026-03-12"
    ],
    [
     "CON-02",
     "API and backend",
     "A reservation is confirmed by the shed within up to 40 seconds",
     "Hard",
     "Reserve",
     "After the button was pressed",
     "Say 'asked for', not 'reserved', until the answer is there",
     "Show the request in the list, with its state",
     "SRC-05",
     "Service team",
     "Documented",
     "REQ-TOOL-012",
     "2026-03-10"
    ],
    [
     "CON-03",
     "Integration and deployment",
     "Texts on the tablet change only with an update, twice a year",
     "Soft",
     "Counter tablet",
     "",
     "No dates or prices in fixed texts",
     "Load them from the service",
     "SRC-02",
     "Workshop team",
     "Documented",
     "",
     ""
    ],
    [
     "CON-04",
     "Performance",
     "Largest size of a picture of a tool",
     "Unknown",
     "Mobile app",
     "",
     "",
     "",
     "",
     "Service team",
     "Unverified",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "07-Performance",
   "kind": "performance",
   "columns": [
    {
     "name": "Metric",
     "needed": true,
     "about": "Start until usable, frames for each second, memory ..."
    },
    {
     "name": "Target",
     "needed": false,
     "about": ""
    },
    {
     "name": "Unit",
     "needed": false,
     "about": ""
    },
    {
     "name": "Test condition",
     "needed": false,
     "about": "Device, data, network"
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": "Profile"
    },
    {
     "name": "Current measurement",
     "needed": false,
     "about": "Only if somebody measured it"
    },
    {
     "name": "Measurement source",
     "needed": false,
     "about": "Who, when, with what"
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Met",
      "Not met",
      "Not measured"
     ]
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Start until the list can be used",
     "2",
     "s",
     "Counter tablet, 400 tools",
     "Counter tablet",
     "3.1",
     "Workshop team, 3 March 2026, stopwatch, 10 starts",
     "Not met",
     ""
    ],
    [
     "Frames for each second while scrolling",
     "60",
     "1/s",
     "Oldest supported phone",
     "Mobile app",
     "",
     "",
     "Not measured",
     ""
    ]
   ]
  },
  {
   "sheet": "08-API-Services",
   "kind": "services",
   "columns": [
    {
     "name": "Service ID",
     "needed": true,
     "about": "API-01"
    },
    {
     "name": "Feature",
     "needed": true,
     "about": ""
    },
    {
     "name": "Operation",
     "needed": true,
     "about": "What it does, or its name"
    },
    {
     "name": "Read/write",
     "needed": false,
     "about": "",
     "words": [
      "Read",
      "Write",
      "Read and write"
     ]
    },
    {
     "name": "Data availability",
     "needed": false,
     "about": "Live, every 5 minutes, can be old ..."
    },
    {
     "name": "Request behavior",
     "needed": false,
     "about": "Answers at once, confirms receipt only, result comes later ..."
    },
    {
     "name": "Response states",
     "needed": false,
     "about": ""
    },
    {
     "name": "Error states",
     "needed": false,
     "about": ""
    },
    {
     "name": "Timeout",
     "needed": false,
     "about": ""
    },
    {
     "name": "Retry",
     "needed": false,
     "about": "Safe to repeat?"
    },
    {
     "name": "Cancel",
     "needed": false,
     "about": "Can it be stopped or undone?"
    },
    {
     "name": "Offline behavior",
     "needed": false,
     "about": ""
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": "Profile"
    },
    {
     "name": "Specification reference",
     "needed": false,
     "about": "Source ID and place"
    }
   ],
   "example": [
    [
     "API-01",
     "Reserve",
     "requestReservation",
     "Write",
     "",
     "Confirms receipt at once; the result comes later as an event",
     "received",
     "tool_gone; member_blocked",
     "40 s until the result",
     "Not safe to repeat within 60 s",
     "Until the shed has answered",
     "Not possible",
     "",
     "SRC-05, part 3"
    ],
    [
     "API-02",
     "Availability",
     "getAvailability",
     "Read",
     "Every 5 minutes",
     "Answers at once",
     "in; out; unknown",
     "no_answer",
     "5 s",
     "Safe",
     "",
     "Last known state with its time",
     "",
     "SRC-05, part 2"
    ]
   ]
  },
  {
   "sheet": "09-References",
   "kind": "references",
   "columns": [
    {
     "name": "Source ID",
     "needed": true,
     "about": "SRC-01"
    },
    {
     "name": "Document name",
     "needed": true,
     "about": ""
    },
    {
     "name": "Version",
     "needed": false,
     "about": "Of the document, and of the platform it speaks about"
    },
    {
     "name": "Location",
     "needed": false,
     "about": "Address or place in the project"
    },
    {
     "name": "Kind",
     "needed": false,
     "about": "",
     "words": [
      "Project specification",
      "Engineering decision",
      "Existing product",
      "Official documentation",
      "Framework documentation",
      "Hardware or SDK documentation",
      "Other"
     ]
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": ""
    },
    {
     "name": "Verification date",
     "needed": false,
     "about": "Day on which somebody looked"
    },
    {
     "name": "What it says",
     "needed": false,
     "about": "In one sentence"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "SRC-01",
     "Project handbook",
     "14",
     "Handbook/",
     "Project specification",
     "",
     "2026-03-01",
     "Scope, names, languages",
     "Product team"
    ],
    [
     "SRC-02",
     "Counter device data sheet and tests",
     "1.1",
     "Device/",
     "Hardware or SDK documentation",
     "Counter tablet",
     "2026-03-03",
     "What the tablet can do, with measurements",
     "Workshop team"
    ],
    [
     "SRC-03",
     "Larch OS release notes",
     "Larch OS 5 to 7",
     "https://larch.example/notes",
     "Official documentation",
     "Mobile app",
     "2026-03-10",
     "Which function came with which version",
     ""
    ],
    [
     "SRC-04",
     "Bramble UI guide",
     "2.4",
     "https://bramble.example/2.4",
     "Framework documentation",
     "Mobile app",
     "2026-03-10",
     "One blurred layer at a time",
     ""
    ],
    [
     "SRC-05",
     "Description of the reservation service",
     "0.9",
     "Service/",
     "Project specification",
     "",
     "2026-03-10",
     "Calls, states and errors",
     "Service team"
    ]
   ]
  },
  {
   "sheet": "10-Decisions",
   "kind": "decisions",
   "columns": [
    {
     "name": "Decision ID",
     "needed": true,
     "about": "DEC-01"
    },
    {
     "name": "Decision",
     "needed": true,
     "about": ""
    },
    {
     "name": "Rationale",
     "needed": false,
     "about": ""
    },
    {
     "name": "Related constraint",
     "needed": false,
     "about": "IDs"
    },
    {
     "name": "Related requirement",
     "needed": false,
     "about": "IDs"
    },
    {
     "name": "Affected design",
     "needed": false,
     "about": "Screens, components"
    },
    {
     "name": "Approval status",
     "needed": false,
     "about": "",
     "words": [
      "PROPOSED",
      "IN_REVIEW",
      "APPROVED",
      "REJECTED",
      "SUPERSEDED"
     ]
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "DEC-01",
     "No effect of the tablet rests on blur",
     "9 frames for each second in the test",
     "CON-01",
     "",
     "All panels of the tablet",
     "APPROVED",
     "2026-03-05",
     "Invented Person"
    ],
    [
     "DEC-02",
     "A reservation has a state of its own while the shed has not answered",
     "The service confirms receipt only",
     "CON-02",
     "REQ-TOOL-012",
     "Tool page, My tools",
     "PROPOSED",
     "2026-03-11",
     "Invented Person"
    ]
   ]
  }
 ]
}
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
