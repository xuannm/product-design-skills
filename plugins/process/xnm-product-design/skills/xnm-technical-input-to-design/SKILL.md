---
name: xnm-technical-input-to-design
description: "Design within what the product can really do: read engineering documents (API and signal lists, sequence and state logic, limits, error codes) into flows, states and questions for engineering; keep the project's technology and limits in an Excel workbook; check whether an idea can be built, with alternatives; say what a technical change touches. Use for set up or update our tech stack, what limits apply here, is this feasible. Not for business needs from stakeholders (xnm-requirements-analysis), the hand-over spec (xnm-spec-writer) or why a design choice was made (xnm-design-decision-record)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
