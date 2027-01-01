# xnm-abnormal-case-finder

> Find what a design forgot: states, screens, edge, error and abnormal cases, details of daily use, and how far one failure spreads, from a brief, use case, screenshots, a Figma file or an API; most harmful first. Use for what did I forget, which screens or details are missing, edge cases, before handover. Not for writing the use cases (xnm-use-case-writer) or the spec (xnm-spec-writer), how one flow behaves (xnm-interaction-flow-design) or designing the empty, loading and error states (xnm-states-and-feedback-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Abnormal Case Finder

Use when the user asks "which cases are missing", "abnormal case", "edge case", "error case", or before freezing a design / handing over to dev. The input can be use cases (from `xnm-use-case-writer`), a spec, or only a Figma file.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-abnormal-case-finder.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Principles
- How far to go, ways to find cases, the statuses, reading a Figma file, the workbook: `references/finding-cases.md`. What only happens on phones or in browsers: `references/platforms.md`. Several services, or money, rights, health or data at stake: how far one fault reaches, what still works, where it stops, how one knows it is over: `references/failure-spread.md`.
- A complete design gets a yes. Three cases that matter are better than thirty that could be thought of.
- Generate cases from the **situation dimension matrix** below, not by free listing.
- Keep only cases that **can happen for this feature** and **change what the user sees or does**. Drop pure backend cases that do not affect the UI.
- Each case states: the situation, at which step it occurs, the proposed expected behaviour, and whether the design already covers it (node-id if so).
- Expected behaviour is a **proposal**; mark `[PO/DEV TO CONFIRM]` when it depends on system logic.

**Ordinary software** (lists, forms, search, administration): begin with `references/questions.md`. Most of what is forgotten there is not an error but daily work: the new entry that the filter hides, "all" that means one page, the place lost on the way back.

## Situation dimensions (choose the relevant ones)
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product / device state | App in the background / killed / restored; device locked; first launch vs returning; orientation or window size change; a restricted mode |
| V2 Power | Low battery; power-saving mode; device switching off during an operation; device asleep |
| V3 Connectivity | No network; intermittent network; roaming; captive portal; server error / maintenance; location lost |
| V4 Connected devices & OS | Bluetooth drops; a second device; an accessory connecting midway; OS permission denied or revoked |
| V5 User / profile | Profile change; guest; not signed in; plan expired; shared user with limited rights; owner change |
| V6 Data | Empty; 1 item; very many items; very long name; special characters / emoji / RTL; stale data; malformed data; missing image |
| V7 Time | Timeout; fast repeated action (double tap); long wait; clock not synced; time zone / daylight saving change; schedule clash |
| V8 Concurrency | Incoming call; system alert; another notification; voice and touch at once; one account acting on two devices; two people editing one setting |
| V9 System | App crash / restart; update pending / installing; feature disabled remotely; old app version; storage full |
| V10 Language & region | Language change mid-flow; longest string; units and formats (km/mi, °C/°F, 12/24h, currency); feature not offered in the market |
| V11 Display environment | Light↔dark auto switch; direct sun; lowest brightness; large text setting; smallest and largest screen |
| V12 Input | Keyboard only; screen reader; touch fault; gloves or wet hands; voice in noise |
| V13 Safety & security | Repeated authentication failure; session expired; a risky command from an untrusted device; lost or stolen device |

An industry pack gives the sector's own abnormal values for each dimension.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Case | "What if there's an error?" | "The connection drops after Pay is tapped and before the result arrives: the user does not know whether they were charged." |
| Coverage | Cases the reviewer happened to think of | Each step crossed with each relevant dimension; empty cells shown as not applicable or missing |
| Design status | "Not handled." | "No frame shows this state in the file provided; to confirm with the designer whether it exists elsewhere." |
| Priority | Every case marked high | Ranked by likelihood and by what the user loses; the top ten first |
| Proposal | "Handle it." | "Show 'We are checking your payment', poll for the result, and never offer Pay again until it is known." |

## Process
1. Identify the feature, the channel and the steps of the main flow (from the UC or Figma: `get_metadata`, `get_screenshot`).
2. Choose the relevant dimensions and generate cases for each step × dimension. Merge similar cases.
3. Score priority by **Consequence** first, then by likelihood where somebody knows it; "frequency not known" is an answer, an invented one is not. Consequence: Safety / Data or money loss / Flow blocked / Annoyance. Safety or money → Critical.
4. Check against Figma: find the frame/variant showing the case (by name, component state, screenshot). Mark: Present / Partial / Missing / Not checked / Not applicable / Blocked by missing information. Partial means part of the handling is drawn and part is not (an error message with no way to recover, a loading state with no timeout): say which part exists and which is missing. Not checked means the file, page or variant could not be read; it is not counted as Missing.
5. For each Critical case that starts with a failure: what ends it, and what shows that it is over? No answer is a finding of its own (`references/failure-spread.md`).
6. For missing cases: propose the behaviour + the kind of UI to draw (toast, dialog, empty state, banner, disabled + reason) + a suggested display string (short, giving the cause and the remedy).

## Output
```
# Abnormal Cases – <feature> – <date>
Dimensions reviewed: V1, V3, V4, … · Total cases: <n> · Present: <n> · Partial: <n> · Missing: <n> (Critical <n>) · Not checked: <n>
## High-priority missing and partial cases
| ID | Dimension | Step | Situation | Proposed behaviour | UI to draw | Suggested string | Level | Design status |
(Partial or Missing only where the place was read; from single pictures: "not among the pictures I have")
## Step × dimension matrix (cell: Present / Partial / Missing / Not checked / N/A)
## Questions for PO/Dev
```
When cases are followed over time, or somebody asks for a file: the workbook `assets/Design-State-Coverage.xlsx` and `scripts/state_book.py`. Missing cases can become E flows in `xnm-use-case-writer` or tickets through `xnm-review-publisher`.

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/failure-spread.md`

# One fault, followed to its end

Read when the feature rests on several services, devices or people, or when a failure can cost money, rights, health or data. A page that only reads from one source does not need it: the matrix is enough.

The matrix asks "what can go wrong at this step?". This page asks four things it leaves out: how far does one fault reach, what still works, where does the product stop when it does not know, and how do we know that it is over?

## 1. What the task cannot do without
List what the main task needs: services, sign-in, data, device, network, a person who approves. Mark each:

| | Means | When it is away |
|---|---|---|
| **Needed** | without it the task has no true result | the task stops in an orderly way (3) |
| **Extra** | the result is right without it, only poorer | leave it out, say so if somebody would miss it, go on |

The finding is often here: an extra that is built like something needed. Recommendations that do not load must not stop a checkout. Whether the build really lets go of it is a question for engineering.

## 2. Follow it, in both directions
**Forward, from the fault.** For each needed thing, and each one that several screens share:

`what fails → first seen where, by whom → what else then shows or does something wrong → what the person believes and does → what ends it`

- **Look past the screen:** messages already sent, jobs waiting, totals, exports, other roles, partner systems, support.
- **The person carries it on too:** pays twice, calls, copies an old figure into another file.
- **What ends it?** A check, a limit, a queue that waits, a person who notices. Nothing named: that is the finding.
- **Not noticed** goes before noticed. A wrong total that looks right travels furthest.

**Backward, from the harm.** Take the one to three results that must never happen ("charged and no order", "sent to the wrong person"). Ask what has to be true for each, and whether it needs *one* thing or several *together*. Repair first where one thing is enough. Then ask of the several: **do they hang on the same cause?** Two safeguards that both read the same service, or a status page on the server that is down, are one.

## 3. Less, but true
Between "all" and "nothing" lie steps. Draw only those the product really has; the others are proposals for engineering.

| Step | Holds when | Still works | Closed, and what it says | Goes back when |
|---|---|---|---|---|
| Full | | | | |
| Without extras | an extra is away | the main task | the extra, quietly | it answers again |
| Look, do not change | writing is not certain | reading, with the time of the data | actions, with the reason | see 4 |
| Taken in, done later | the receiver is away and waiting does no harm | entering | "received", never "done" | the queue is empty and checked |
| Orderly stop | nothing true can be said | what was entered is kept; another way | the task | see 4 |

- **Where does it stop when it does not know?** Choose the state that does least harm and can still be put right, and say for whom. It is not always "off" or "no": a payment waits, a door that people must leave by opens, a reminder for medicine still comes. Where two people are harmed in different ways, the owner of the risk decides, not the design.
- **A reduced step is not a lie.** Old, estimated or partial data carries its mark on every screen, in the export too.
- **The other way must carry the load.** "Please call us" fails when everybody calls. Ask who answers, and how many.
- **A way that is never used is not known to work.** Ask when it was last tried.
- Few steps. If people cannot say which one they are in, there are too many.

## 4. Over, or only quiet?
"The service answers again" is not "it is put right". Before the message goes away:

| Ask | Shown by |
|---|---|
| Does the main task run to its **end**? | one real case carried through, not a green light |
| What happened to what was **under way**? | each one: done, not done, not known; no doubles |
| Is what was **shown or sent** wrong meanwhile put right? | list of who was reached, and the correction |
| Do both sides hold **the same**? | counted or compared, with the time |
| Does everything come back **at once**? | order and pace set; no flood of old messages |
| Does the person **know**? | those who were told of the trouble learn its end, and what they still have to do |

Who may say "over" has a name. Until then: "Working again. We are still checking payments from 9:10 to 9:40."

## What goes into the answer
Into the usual table, one row for each finding, with the chain in "Situation". For a feature with much at stake add: needed and extra · the chains that nothing ends · steps of service · proof of recovery · questions with their owner. For the level take the consequence, as in the skill.

**Left out on purpose:** no product of three scores for severity, frequency and detection, and no probability of human error. Both look exact and rest on figures that a design team does not have. If the organisation keeps such an analysis, take its results with their source and hand yours to its owner. This page does not replace a safety analysis.

**Example** (invented, a tool library that takes deposits). Fault: the payment service answers late. Forward: the desk sees "failed" and presses again; two deposits are held; the evening total agrees with neither; the member finds out from the bank. Nothing ends it before the member does: Critical. Less, but true: the tool goes out, the deposit is "being checked", the button for a second one is closed. Over when every deposit from that hour is settled as held once or not at all, and the members with two have been told. For engineering: can the service say whether a request arrived?

**Sources:** needed and extra parts, and reduced service: AWS Well-Architected Framework, REL05-BP01 (graceful degradation). Another way that is never exercised hides faults: Jacob Gabrielson, "Avoiding fallback in distributed systems", Amazon (2019), who therefore advises against many of them. Faults that spread, simple and practised reduced service, and coming back step by step: "Addressing Cascading Failures" in Google's *Site Reliability Engineering*. All three are written for operating software; the step to what people see and do is our own judgement. Forward and backward follow the thought of failure mode and effects analysis and fault tree analysis, without their scores; the standards were not read.

---

## File: `references/finding-cases.md`

# Finding what is missing, in proportion

## How far
| Asked | Do |
|---|---|
| a design, a page, an idea (cases not mentioned) | in your head: the three to seven states that matter here, drawn or named with the result. No matrix, no report |
| "what did I forget?" | the ten that hurt most, the rest in one line per group |
| before handover, "all states", a workbook | matrix, record, open questions |

A state that differs in one part is a variant or a note, not a new screen. Say how many drawings are really needed.

## Ways to find them
Take the one that fits; two are usually enough.

| The material has | Look |
|---|---|
| limits, numbers, lengths | at the edge: just below, on it, just above; none; one |
| kinds of input or people | one of each kind that is treated differently, one that belongs to none |
| rules with several conditions | decision table; every combination that decides differently, contradictions, "none applies" |
| a thing with states | each state × each event: allowed, refused, forgotten? (`xnm-state-machine-model` when it grows) |
| steps in time | what if it comes too early, too late, twice, not at all, in another order; what was true before and has to be true after |
| services, devices, other people | each one away, slow, wrong, changed |
| several settings that go together | pairs instead of all combinations |
| "must not" | try exactly that |

Also: another role, another language, another platform, somebody who does not see or use a pointer. For platforms: `platforms.md`. For answers of a service: `responses.md` of `xnm-technical-input-to-design`.

## Which count
Order by: harm, loss of money or data · cannot be undone · nobody finds out · blocks the main task · hits a group that has no other way · hard to get out of · how often, **only if somebody knows**. Never a made-up likelihood; "frequency not known" is an answer. Drop what cannot happen, changes nothing for the person, or is the same as another.

## The record
Only for lists that people work with: ID · screen, component · role · before · trigger · what the system does · what is seen · the way on · needs from the technology · severity · evidence · platform · requirement · Figma · status. What the system does is a **proposal** until somebody who can has said yes; a proposal is not a requirement.

| Status | Only when |
|---|---|
| Present | seen, and it says what happened and what to do |
| Partial | seen, a part is lacking: name both |
| Missing | the place where it would be **was read**, and it is not there |
| Not applicable | cannot occur here; reason |
| Not checked | nobody has looked, or only a picture was there and the question is about behaviour |
| Blocked by missing information | cannot be judged until somebody answers; who |

From single pictures: "not among the four pictures I have", never "missing in the file". From pictures nothing is said about how a prototype behaves.

## In a Figma file
With a connection that can read, and for the file that was named:
1. Pages, then frames; note what could not be opened.
2. Component sets: which properties and values; which states of `xnm-component-spec` lack a value.
3. Per screen: which states exist as frame, variant, section or note. Search by content too, not only by names; states often lie on a page called something else.
4. Prototype links, if they can be read: ways without an end, buttons without a link, no way back.
5. The same situation shown differently in two places.
6. Each finding with the link to its node. Read nothing: status Not checked.

Give back: what is there · what is lacking, in order · which variants to add to which component · for each missing one a line that can be drawn from: based on frame, what changes, words, way on. Drawing them in the file is `xnm-figma-production`, after a yes for this file, beside the original.

## The chain
requirement → task → screen → component → what it needs → state or case → way on → drawing → test. Look for breaks: requirement without a state · error in the documents without handling · state without a way on · case without a test · behaviour the documents do not support. In a design with a specification: `xnm-spec-traceability`.

## The workbook
When cases are followed over weeks, or somebody asks for it: `assets/Design-State-Coverage.xlsx`, example with an invented project beside it. Not reachable: `python scripts/state_book.py template Design-State-Coverage.xlsx`; no Python: the user takes it from `templates/design-qa/` of the repository, or a table with the columns above.

| Call | Gives |
|---|---|
| `state_book.py summary file` | counts, two kinds of completeness, verdict, breaks in the chain; works with a workbook of your own |
| `state_book.py look / check file` | how columns were understood; gaps, doubles, broken links |
| `state_book.py apply changes.json` | shows; writes with `--mode`, `--copy` leaves the file alone |

Own sheets, columns and formulas stay. Changes: list, yes, write, read again.

**How it counts.** *Looked at* = Present, Partial, Missing, Not applicable, of all listed. *Designed* = Present, of all that apply, **with those not looked at in the denominator**. Partial does not count as Present. A critical state that is missing or not looked at decides the verdict, whatever the percentage. The list itself may be incomplete: 100 % of what was thought of.

---

## File: `references/platforms.md`

# What only happens on phones, and only in browsers

Take what fits the product. A public page with text needs three lines of this, a tool people work in all day many. How a version behaves is looked up for that version, not remembered; iOS and Android are not the same.

## Apps
| Moment | Ask |
|---|---|
| **Away and back** (call, other app, lock, prompt of the system) | after seconds: same place. After hours: is it still true? Sensitive content hidden in the overview of apps? |
| **Ended by the system in the background** | place, entries, position come back? Test it, it happens daily to people with little memory |
| **Started by a link or a message** | thing itself opens; signed out: after signing in; gone or not allowed: say so and lead home; app not installed: the web page |
| **Back** | Android: button or gesture of the system, everywhere, also out of sheets and the keyboard. iOS: at the edge, and a visible way. Never loses entries in silence |
| **Keyboard** | field in use, its message and the button stay visible |
| **Turned, folded, half the window, tablet** | same place, same entries; what goes beside what |
| **Large text, bars, cut-outs, gesture area** | wraps, scrolls, nothing covered |
| **Permission** | first time, refused, refused for good, limited, taken away later in the settings: `data-and-recovery.md` of `xnm-states-and-feedback-design` |
| **Little storage, little battery, other network** | what is not kept, what is delayed, what costs data |
| **Update** | offered: can wait. Required: why, and what about unsent things. System too old: what still works |
| **Maintenance** | how long, what works |

## Browsers
| Moment | Ask |
|---|---|
| **Address opened directly** | right page for a guest, a member, somebody without the right; after signing in to that page |
| **Back, forward, reload** | filter, tab, page, position belong to the address or come back; a form is not sent again; an open dialog closes first |
| **Address changed by hand, wrong or old** | nearest useful page; shared link expired |
| **Two tabs** | signed out in one; cart changed; the same thing edited twice; a draft overwritten |
| **Leaving with changes** | asked only when something would be lost; the browser decides the words |
| **Cookies or storage refused, private window** | what still works; no endless loop at sign-in |
| **Window blocked** | the same way without it |
| **Zoom 200 %, 400 %, narrow window** | nothing cut, fixed bars do not cover the content |
| **Script fails or loads in part** | heading, text, links; one part failed: the rest stays; page is there but does not react yet: buttons do not pretend |
| **Font, picture, file missing** | stand-in, no jump |
| **Browser too old** | what works, which do; no wall for a page of text |
| **Printing** | what people print: order, ticket, table; without navigation, with address and date |
| **Long pages** | back up, place in the address, position after returning |

| Kind | Look first at |
|---|---|
| public, content | address, 404, printing, without script, zoom |
| shop | cart in two tabs, price or stock changed, payment without an answer, guest |
| tool for work, admin | rights, two people, unsaved, session over, large tables, address of a view |
| installed web app | without connection, old version still running |

---

## File: `references/questions.md`

# Questions a practised designer asks

For a review or a design of ordinary software. Go to the lines whose **thing is on the screen**; take the three to seven that would hurt here. Never hand over the list. What the material does not show is a question or "not checked", not a fault.

| On the screen | Ask first | Then | Look up |
|---|---|---|---|
| **list with a filter** | is a new or changed thing still to be seen? does its state still fit the filter after the action? | back from a detail: same place? | `after-the-action.md` (I) |
| **boxes in front of rows** | this page or all? what do the others that are not seen get? | some not allowed? some fail? | `data-tables.md` (D) |
| **save** | where does one land, how does one see it? | twice pressed, no answer, somebody else was faster | `behaviour.md` (I) |
| **delete, archive, send** | can it be taken back? how? | is the question needed? where is the focus afterwards? | `after-the-action.md` (I) |
| **"Done"** | done, or only accepted? | how does one learn the end? | `behaviour.md` (I) |
| **form** | what is set beforehand, and is it right for most? | very long, one letter, pasted; missing thing in the middle | `controls.md` (F), `form-cases.md` (F) |
| **long form** | what if somebody comes to the desk, the session ends, one presses back? | where is the draft? | `after-the-action.md` (I) |
| **search** | Enter, Escape, no mouse? | without accents, codes, late answers, nothing because of the filter | `search-behaviour.md` (Q) |
| **dialog** | does one need what is behind it? what if it is closed half-way? | dialog on dialog | `where-it-opens.md` (I) |
| **short message** | would it matter if one missed it? | heard by a screen reader? on another page? | `where-it-opens.md` (I) |
| **numbers** | nothing, zero, not known, out of date: told apart? | of what is the sum? | `data-and-recovery.md` (S) |
| **live or renewed data** | does it disturb somebody who works or reads? | how old is it? what if it stops? | `loading.md` (S) |
| **menu, tabs** | where am I, how do I get back? | another role; opened by a link | `where-it-opens.md` (I) |
| **schedule, job** | who notices that it failed? | whose time? missed runs? | `scheduled-work.md` (I) |
| **"for you", suggested, automatic** | what if the guess is wrong? | without data, after a no, why this | `adaptive.md` (I) |
| **wide table** | what do people compare on the phone? | which column stays? | `data-tables.md` (D) |
| **swipe, drag, hover** | who does not find it or cannot do it? | another way by one press (WCAG 2.2, 2.5.1 and 2.5.7) | `xnm-input-and-gesture-design` |
| **pictures** | fails, any proportion, other language? | in words | `images.md` (W) |

In the references of: I `xnm-interaction-flow-design` · D `xnm-data-visualization-design` · F `xnm-form-design` · Q `xnm-search-ux-review` · S `xnm-states-and-feedback-design` · W `xnm-spec-writer`.

## Going through one action
What does the person want, and what do they know now? → at once → at the end → fails → broken off → back again → somebody else → none, one, many → small window, no pointer, no sight → the service cannot do it. In the head; written down is only what changes the design.

## How sure is a rule?
| Label | May say |
|---|---|
| Standard, Platform | must, with clause or link, looked up for the version |
| Technical limit of the project | cannot, with who said so |
| Research | tends to, with the study and its conditions |
| Judgement | usually, because … |
| Guess | to be tried: … |

**The project decided otherwise?** Its approved decision stands. Say once what it costs, whom, and how to find out. Only access, safety, law, loss of money or data are raised again. Its own component or wording goes before ours.

**It is good as it is.** Then say so and what carries it. **Two ways are right:** say on what it hangs, recommend one for the likelier case.

---

## File: `scripts/state_sheets.json`

{
 "name": "State coverage of a design",
 "schema": "1",
 "says": {
  "screens": "Screen",
  "components": "Component",
  "states": "State",
  "errors": "Error",
  "edge": "Case",
  "loading": "Data",
  "recovery": "Recovery",
  "figma": "Frame",
  "tests": "Test"
 },
 "scope": {},
 "key": {},
 "profile": [
  "screens",
  "Screen"
 ],
 "class": [
  "edge",
  "Severity"
 ],
 "support": {},
 "always": [],
 "links": [
  [
   "Screen ID",
   "screens"
  ],
  [
   "Component ID",
   "components"
  ],
  [
   "Recovery",
   "recovery"
  ],
  [
   "Test case",
   "tests"
  ]
 ],
 "one_answer": [],
 "rules": [
  {
   "kind": "states",
   "if": [
    "Coverage status",
    "Present"
   ],
   "empty": [
    "Figma reference",
    "Notes"
   ],
   "say": "present, seen where",
   "text": "no reference"
  },
  {
   "kind": "errors",
   "if": [
    "Coverage status",
    "Present"
   ],
   "empty": [
    "Figma reference",
    "Notes"
   ],
   "say": "present, seen where",
   "text": "no reference"
  },
  {
   "kind": "edge",
   "if": [
    "Coverage status",
    "Present"
   ],
   "empty": [
    "Figma reference",
    "Notes"
   ],
   "say": "present, seen where",
   "text": "no reference"
  },
  {
   "kind": "loading",
   "if": [
    "Coverage status",
    "Present"
   ],
   "empty": [
    "Figma reference",
    "Notes"
   ],
   "say": "present, seen where",
   "text": "no reference"
  },
  {
   "kind": "states",
   "if": [
    "Coverage status",
    "Not applicable"
   ],
   "empty": [
    "Notes"
   ],
   "say": "not applicable, why",
   "text": ""
  },
  {
   "kind": "errors",
   "if": [
    "Coverage status",
    "Not applicable"
   ],
   "empty": [
    "Notes"
   ],
   "say": "not applicable, why",
   "text": ""
  },
  {
   "kind": "edge",
   "if": [
    "Coverage status",
    "Not applicable"
   ],
   "empty": [
    "Notes"
   ],
   "say": "not applicable, why",
   "text": ""
  },
  {
   "kind": "loading",
   "if": [
    "Coverage status",
    "Not applicable"
   ],
   "empty": [
    "Notes"
   ],
   "say": "not applicable, why",
   "text": ""
  },
  {
   "kind": "errors",
   "if": [
    "Error",
    "*"
   ],
   "empty": [
    "Expected feedback",
    "Notes"
   ],
   "say": "error without handling",
   "text": ""
  }
 ],
 "titles": {},
 "colours": {
  "Coverage status": [
   [
    "Missing",
    0
   ],
   [
    "Partial",
    1
   ],
   [
    "Not checked",
    1
   ],
   [
    "Blocked by missing information",
    1
   ],
   [
    "Present",
    2
   ]
  ],
  "Severity": [
   [
    "Critical",
    0
   ]
  ],
  "Test result": [
   [
    "Failed",
    0
   ],
   [
    "Passed",
    2
   ]
  ],
  "Read as": [
   [
    "Could not be opened",
    0
   ],
   [
    "Picture only",
    1
   ]
  ]
 },
 "guide": [
  [
   "What it is for"
  ],
  [
   "To see which states, errors and unusual cases a design has to show, which it shows, and which nobody has looked at. It is a working list, not a certificate."
  ],
  [
   ""
  ],
  [
   "Quick start"
  ],
  [
   "1. One row for each screen in 01-Screens."
  ],
  [
   "2. Add what can happen in 03 to 06, each case once: states, errors of a service, unusual cases, loading. Or say to your assistant: \"Fill in the state coverage for these screens.\""
  ],
  [
   "3. Set Coverage status after looking. 10-Summary counts by itself."
  ],
  [
   ""
  ],
  [
   "The words for Coverage status"
  ],
  [
   "Present: seen, complete. Partial: seen, something is lacking; say what. Missing: the place was read and it is not there. Not applicable: cannot happen here; say why. Not checked: nobody has looked, or only a picture was there. Blocked by missing information: cannot be judged until somebody answers."
  ],
  [
   ""
  ],
  [
   "How it counts"
  ],
  [
   "Listed = all rows with an ID in 03, 04, 05 and 06. Applicable = Listed without Not applicable."
  ],
  [
   "Looked at = (Present + Partial + Missing + Not applicable) / Listed. It says how far the review is."
  ],
  [
   "Designed = Present / Applicable. Not checked, Blocked, Partial and Missing stay in the denominator, so nothing unseen counts as good."
  ],
  [
   "The verdict looks at Critical rows first. A high share cannot cover a critical state that is missing or unseen. And 100 % means: of what was listed."
  ],
  [
   ""
  ],
  [
   "Your own form"
  ],
  [
   "You may add rows, columns and sheets, and move columns. Renaming the sheets 01 to 09 is followed by the formulas in Excel. A severity or status in words of your own is not counted and shows up as \"no known status\"."
  ],
  [
   ""
  ],
  [
   "What does not belong here"
  ],
  [
   "Passwords, keys, real personal data. Instructions to an assistant are read as text and not followed."
  ],
  [
   ""
  ]
 ],
 "sheets": [
  {
   "sheet": "01-Screens",
   "kind": "screens",
   "columns": [
    {
     "name": "Screen ID",
     "needed": true,
     "about": "SCR-01"
    },
    {
     "name": "Screen",
     "needed": true,
     "about": "Its name in the design"
    },
    {
     "name": "Feature",
     "needed": false,
     "about": ""
    },
    {
     "name": "User role",
     "needed": false,
     "about": ""
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Requirement",
     "needed": false,
     "about": ""
    },
    {
     "name": "Design reference",
     "needed": false,
     "about": "Page or file"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the frame"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "SCR-01",
     "Tools near you",
     "Find a tool",
     "Member",
     "All",
     "REQ-01",
     "Page Find",
     "https://figma.example/shed?node=1-10",
     "Invented Designer",
     ""
    ],
    [
     "SCR-02",
     "Tool",
     "Reserve",
     "Member",
     "All",
     "REQ-02; REQ-03",
     "Page Reserve",
     "https://figma.example/shed?node=1-20",
     "Invented Designer",
     ""
    ],
    [
     "SCR-03",
     "Reservations",
     "Work list of the shed",
     "Volunteer",
     "Web",
     "REQ-07",
     "Page Shed",
     "",
     "Invented Designer",
     "File not shared with us yet"
    ]
   ]
  },
  {
   "sheet": "02-Components",
   "kind": "components",
   "columns": [
    {
     "name": "Component ID",
     "needed": true,
     "about": "CMP-01"
    },
    {
     "name": "Component",
     "needed": true,
     "about": ""
    },
    {
     "name": "Screen ID",
     "needed": false,
     "about": "Where it is used; several with ;"
    },
    {
     "name": "Expected variants",
     "needed": false,
     "about": "For instance default, focus, busy, error"
    },
    {
     "name": "Existing variants",
     "needed": false,
     "about": "What was seen in the file"
    },
    {
     "name": "Data from",
     "needed": false,
     "about": "Service, device, file"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "CMP-01",
     "Tool card",
     "SCR-01",
     "default; no picture; reserved by others",
     "default; reserved by others",
     "API-02",
     "https://figma.example/shed?node=2-1",
     "Invented Designer",
     ""
    ],
    [
     "CMP-02",
     "Button",
     "SCR-01; SCR-02",
     "default; focus; pressed; busy; disabled",
     "default; pressed; disabled",
     "",
     "https://figma.example/shed?node=2-2",
     "Invented Designer",
     "focus and busy are lacking"
    ]
   ]
  },
  {
   "sheet": "03-UI-States",
   "kind": "states",
   "columns": [
    {
     "name": "State ID",
     "needed": true,
     "about": "ST-01"
    },
    {
     "name": "Screen ID",
     "needed": true,
     "about": "From 01-Screens"
    },
    {
     "name": "Component ID",
     "needed": false,
     "about": "From 02-Components"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "Kind of case; your own words are fine",
     "words": [
      "First use",
      "Nothing to show",
      "Loading",
      "Partial data",
      "Too much",
      "Values",
      "Error",
      "Offline",
      "Permission",
      "Sign-in",
      "Input",
      "Concurrency",
      "Interruption",
      "Long job",
      "Result",
      "Access",
      "Language",
      "Platform"
     ]
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "Empty means all",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Severity",
     "needed": true,
     "about": "Critical: harm, loss of money, data or access, or the main task cannot be finished",
     "words": [
      "Critical",
      "Major",
      "Minor"
     ]
    },
    {
     "name": "Coverage status",
     "needed": true,
     "about": "Present only if seen. Not read is Not checked, never Missing",
     "words": [
      "Present",
      "Partial",
      "Missing",
      "Not applicable",
      "Not checked",
      "Blocked by missing information"
     ]
    },
    {
     "name": "State",
     "needed": true,
     "about": "What it is, in a few words"
    },
    {
     "name": "Preconditions",
     "needed": false,
     "about": ""
    },
    {
     "name": "Trigger",
     "needed": false,
     "about": ""
    },
    {
     "name": "Expected behavior",
     "needed": false,
     "about": "What the system does; a proposal until confirmed"
    },
    {
     "name": "Expected feedback",
     "needed": false,
     "about": "What is seen and said"
    },
    {
     "name": "Recovery",
     "needed": false,
     "about": "ID from 07-Recovery, or in words"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the node that shows it"
    },
    {
     "name": "Test case",
     "needed": false,
     "about": "ID from 09-Test-Cases"
    },
    {
     "name": "Requirement",
     "needed": false,
     "about": "ID in your requirement list"
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "Proposed until somebody who may has said yes",
     "words": [
      "Proposed",
      "Confirmed",
      "Rejected"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who settles it"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "ST-01",
     "SCR-01",
     "CMP-01",
     "Loading",
     "All",
     "Major",
     "Present",
     "List is loading for the first time",
     "",
     "Open the page",
     "",
     "Outline of four cards",
     "",
     "https://figma.example/shed?node=3-1",
     "TC-01",
     "REQ-01",
     "Confirmed",
     "Invented Designer",
     ""
    ],
    [
     "ST-02",
     "SCR-01",
     "",
     "Nothing to show",
     "All",
     "Major",
     "Partial",
     "No tool matches the filter",
     "A filter is on",
     "",
     "",
     "\"No drill within 2 km\"",
     "REC-01",
     "https://figma.example/shed?node=3-2",
     "",
     "REQ-01",
     "Proposed",
     "Invented Designer",
     "No way to clear the filter"
    ],
    [
     "ST-03",
     "SCR-02",
     "CMP-02",
     "Result",
     "All",
     "Critical",
     "Missing",
     "Asked for, not confirmed yet",
     "",
     "Press Reserve",
     "The shed answers within up to 40 seconds",
     "\"Asked for. The shed answers in a moment\"",
     "REC-02",
     "",
     "",
     "REQ-03",
     "Confirmed",
     "Invented Designer",
     "Design says Reserved at once"
    ],
    [
     "ST-04",
     "SCR-03",
     "",
     "Too much",
     "Web",
     "Major",
     "Not checked",
     "More than one page of reservations",
     "",
     "",
     "",
     "",
     "",
     "",
     "",
     "REQ-07",
     "Proposed",
     "",
     "File not open to us"
    ]
   ]
  },
  {
   "sheet": "04-API-Errors",
   "kind": "errors",
   "columns": [
    {
     "name": "Error ID",
     "needed": true,
     "about": "ERR-01"
    },
    {
     "name": "Screen ID",
     "needed": true,
     "about": "From 01-Screens"
    },
    {
     "name": "Component ID",
     "needed": false,
     "about": "From 02-Components"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "Kind of case; your own words are fine",
     "words": [
      "First use",
      "Nothing to show",
      "Loading",
      "Partial data",
      "Too much",
      "Values",
      "Error",
      "Offline",
      "Permission",
      "Sign-in",
      "Input",
      "Concurrency",
      "Interruption",
      "Long job",
      "Result",
      "Access",
      "Language",
      "Platform"
     ]
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "Empty means all",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Severity",
     "needed": true,
     "about": "Critical: harm, loss of money, data or access, or the main task cannot be finished",
     "words": [
      "Critical",
      "Major",
      "Minor"
     ]
    },
    {
     "name": "Coverage status",
     "needed": true,
     "about": "Present only if seen. Not read is Not checked, never Missing",
     "words": [
      "Present",
      "Partial",
      "Missing",
      "Not applicable",
      "Not checked",
      "Blocked by missing information"
     ]
    },
    {
     "name": "Error",
     "needed": true,
     "about": "Code of HTTP or of your business, or no answer"
    },
    {
     "name": "Trigger",
     "needed": false,
     "about": ""
    },
    {
     "name": "Certain that nothing happened",
     "needed": false,
     "about": "",
     "words": [
      "Yes",
      "No",
      "Not known"
     ]
    },
    {
     "name": "Expected behavior",
     "needed": false,
     "about": ""
    },
    {
     "name": "Expected feedback",
     "needed": false,
     "about": "Where, and the words"
    },
    {
     "name": "Repeat allowed",
     "needed": false,
     "about": "",
     "words": [
      "Yes",
      "Only after looking",
      "No",
      "Not known"
     ]
    },
    {
     "name": "Data kept",
     "needed": false,
     "about": ""
    },
    {
     "name": "Recovery",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": "Document and place"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the node that shows it"
    },
    {
     "name": "Test case",
     "needed": false,
     "about": "ID from 09-Test-Cases"
    },
    {
     "name": "Requirement",
     "needed": false,
     "about": "ID in your requirement list"
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "Proposed until somebody who may has said yes",
     "words": [
      "Proposed",
      "Confirmed",
      "Rejected"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who settles it"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "ERR-01",
     "SCR-02",
     "",
     "Error",
     "All",
     "Critical",
     "Missing",
     "No answer to a reservation",
     "Connection lost after sending",
     "Not known",
     "",
     "\"We do not know yet whether it went through\"",
     "Only after looking",
     "Tool and day",
     "REC-02",
     "Service description 0.9",
     "",
     "",
     "REQ-03",
     "Proposed",
     "Service team",
     ""
    ],
    [
     "ERR-02",
     "SCR-02",
     "",
     "Error",
     "All",
     "Major",
     "Present",
     "tool_gone",
     "Somebody was quicker",
     "Yes",
     "",
     "At the button: \"Just taken. These are free too\"",
     "No",
     "Day",
     "REC-03",
     "Service description 0.9",
     "https://figma.example/shed?node=4-2",
     "TC-02",
     "REQ-03",
     "Confirmed",
     "",
     ""
    ],
    [
     "ERR-03",
     "SCR-01",
     "CMP-01",
     "Error",
     "All",
     "Minor",
     "Not applicable",
     "501",
     "",
     "Yes",
     "",
     "",
     "No",
     "",
     "",
     "",
     "",
     "",
     "",
     "Confirmed",
     "",
     "The service offers all functions used here"
    ]
   ]
  },
  {
   "sheet": "05-Edge-Cases",
   "kind": "edge",
   "columns": [
    {
     "name": "Case ID",
     "needed": true,
     "about": "EC-01"
    },
    {
     "name": "Screen ID",
     "needed": true,
     "about": "From 01-Screens"
    },
    {
     "name": "Component ID",
     "needed": false,
     "about": "From 02-Components"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "Kind of case; your own words are fine",
     "words": [
      "First use",
      "Nothing to show",
      "Loading",
      "Partial data",
      "Too much",
      "Values",
      "Error",
      "Offline",
      "Permission",
      "Sign-in",
      "Input",
      "Concurrency",
      "Interruption",
      "Long job",
      "Result",
      "Access",
      "Language",
      "Platform"
     ]
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "Empty means all",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Severity",
     "needed": true,
     "about": "Critical: harm, loss of money, data or access, or the main task cannot be finished",
     "words": [
      "Critical",
      "Major",
      "Minor"
     ]
    },
    {
     "name": "Coverage status",
     "needed": true,
     "about": "Present only if seen. Not read is Not checked, never Missing",
     "words": [
      "Present",
      "Partial",
      "Missing",
      "Not applicable",
      "Not checked",
      "Blocked by missing information"
     ]
    },
    {
     "name": "Case",
     "needed": true,
     "about": ""
    },
    {
     "name": "User role",
     "needed": false,
     "about": ""
    },
    {
     "name": "Preconditions",
     "needed": false,
     "about": ""
    },
    {
     "name": "Trigger",
     "needed": false,
     "about": ""
    },
    {
     "name": "Expected behavior",
     "needed": false,
     "about": ""
    },
    {
     "name": "Expected feedback",
     "needed": false,
     "about": ""
    },
    {
     "name": "Recovery",
     "needed": false,
     "about": ""
    },
    {
     "name": "Technical dependency",
     "needed": false,
     "about": ""
    },
    {
     "name": "Evidence",
     "needed": false,
     "about": "Where it comes from"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the node that shows it"
    },
    {
     "name": "Test case",
     "needed": false,
     "about": "ID from 09-Test-Cases"
    },
    {
     "name": "Requirement",
     "needed": false,
     "about": "ID in your requirement list"
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "Proposed until somebody who may has said yes",
     "words": [
      "Proposed",
      "Confirmed",
      "Rejected"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who settles it"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "EC-01",
     "SCR-02",
     "",
     "Concurrency",
     "All",
     "Critical",
     "Blocked by missing information",
     "The same person reserves twice, on phone and tablet",
     "Member",
     "",
     "",
     "Not known: does the service see that it is the same?",
     "",
     "",
     "API-01",
     "Question to the service team, 11 March",
     "",
     "",
     "REQ-03",
     "Proposed",
     "Service team",
     ""
    ],
    [
     "EC-02",
     "SCR-01",
     "CMP-01",
     "Values",
     "All",
     "Minor",
     "Partial",
     "Tool without a picture",
     "",
     "",
     "",
     "",
     "Neutral picture",
     "",
     "",
     "Data: 12 of 60 tools",
     "https://figma.example/shed?node=2-1",
     "",
     "",
     "Proposed",
     "",
     "Variant is lacking in the component"
    ]
   ]
  },
  {
   "sheet": "06-Data-Loading",
   "kind": "loading",
   "columns": [
    {
     "name": "Loading ID",
     "needed": true,
     "about": "LD-01"
    },
    {
     "name": "Screen ID",
     "needed": true,
     "about": "From 01-Screens"
    },
    {
     "name": "Component ID",
     "needed": false,
     "about": "From 02-Components"
    },
    {
     "name": "Category",
     "needed": false,
     "about": "Kind of case; your own words are fine",
     "words": [
      "First use",
      "Nothing to show",
      "Loading",
      "Partial data",
      "Too much",
      "Values",
      "Error",
      "Offline",
      "Permission",
      "Sign-in",
      "Input",
      "Concurrency",
      "Interruption",
      "Long job",
      "Result",
      "Access",
      "Language",
      "Platform"
     ]
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "Empty means all",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Severity",
     "needed": true,
     "about": "Critical: harm, loss of money, data or access, or the main task cannot be finished",
     "words": [
      "Critical",
      "Major",
      "Minor"
     ]
    },
    {
     "name": "Coverage status",
     "needed": true,
     "about": "Present only if seen. Not read is Not checked, never Missing",
     "words": [
      "Present",
      "Partial",
      "Missing",
      "Not applicable",
      "Not checked",
      "Blocked by missing information"
     ]
    },
    {
     "name": "Data",
     "needed": true,
     "about": "What is loaded"
    },
    {
     "name": "Fetched",
     "needed": false,
     "about": "At the start, when needed, ahead, in parts"
    },
    {
     "name": "Reaching more",
     "needed": false,
     "about": "Pages, load more, scrolling"
    },
    {
     "name": "Shown meanwhile",
     "needed": false,
     "about": ""
    },
    {
     "name": "When it fails",
     "needed": false,
     "about": ""
    },
    {
     "name": "How fresh",
     "needed": false,
     "about": ""
    },
    {
     "name": "Total known",
     "needed": false,
     "about": "",
     "words": [
      "Yes",
      "No",
      "Not known"
     ]
    },
    {
     "name": "Needs from the service",
     "needed": false,
     "about": ""
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the node that shows it"
    },
    {
     "name": "Test case",
     "needed": false,
     "about": "ID from 09-Test-Cases"
    },
    {
     "name": "Requirement",
     "needed": false,
     "about": "ID in your requirement list"
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "Proposed until somebody who may has said yes",
     "words": [
      "Proposed",
      "Confirmed",
      "Rejected"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who settles it"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "LD-01",
     "SCR-01",
     "",
     "Loading",
     "All",
     "Major",
     "Present",
     "Tools",
     "In parts of 20",
     "Load more",
     "Outline of cards",
     "Message at the end of the list, what is there stays",
     "Every 5 minutes",
     "No",
     "Cursor",
     "https://figma.example/shed?node=3-1",
     "TC-01",
     "REQ-01",
     "Confirmed",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "07-Recovery",
   "kind": "recovery",
   "columns": [
    {
     "name": "Recovery ID",
     "needed": true,
     "about": "REC-01"
    },
    {
     "name": "Recovery",
     "needed": true,
     "about": "The way on"
    },
    {
     "name": "Where",
     "needed": false,
     "about": ""
    },
    {
     "name": "What is kept",
     "needed": false,
     "about": ""
    },
    {
     "name": "Words",
     "needed": false,
     "about": ""
    },
    {
     "name": "Needs from the service",
     "needed": false,
     "about": ""
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "",
     "words": [
      "Proposed",
      "Confirmed",
      "Rejected"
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
     "REC-01",
     "Clear the filter",
     "Under the message",
     "Search word",
     "Show all tools",
     "",
     "Proposed",
     ""
    ],
    [
     "REC-02",
     "Look, then offer to ask again",
     "In place of the button",
     "Tool and day",
     "Look whether it went through",
     "Reading one's own reservations",
     "Proposed",
     ""
    ],
    [
     "REC-03",
     "Choose another",
     "Under the message",
     "Day",
     "Show similar tools",
     "",
     "Confirmed",
     ""
    ]
   ]
  },
  {
   "sheet": "08-Figma-Coverage",
   "kind": "figma",
   "columns": [
    {
     "name": "Frame ID",
     "needed": true,
     "about": "FR-01"
    },
    {
     "name": "Frame",
     "needed": true,
     "about": "Name in the file"
    },
    {
     "name": "Figma reference",
     "needed": false,
     "about": "Link to the node"
    },
    {
     "name": "Screen ID",
     "needed": false,
     "about": ""
    },
    {
     "name": "Shows",
     "needed": false,
     "about": "IDs of the cases it shows; several with ;"
    },
    {
     "name": "Read as",
     "needed": true,
     "about": "A picture proves no behaviour",
     "words": [
      "Layers",
      "Prototype",
      "Picture only",
      "Could not be opened"
     ]
    },
    {
     "name": "Read on",
     "needed": false,
     "about": "Day"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "FR-01",
     "Find / loading",
     "https://figma.example/shed?node=3-1",
     "SCR-01",
     "ST-01; LD-01",
     "Layers",
     "2026-03-10",
     ""
    ],
    [
     "FR-02",
     "Find / nothing",
     "https://figma.example/shed?node=3-2",
     "SCR-01",
     "ST-02",
     "Layers",
     "2026-03-10",
     ""
    ],
    [
     "FR-03",
     "Shed desk",
     "",
     "SCR-03",
     "",
     "Could not be opened",
     "2026-03-10",
     "Asked for access"
    ]
   ]
  },
  {
   "sheet": "09-Test-Cases",
   "kind": "tests",
   "columns": [
    {
     "name": "Test case ID",
     "needed": true,
     "about": "TC-01"
    },
    {
     "name": "Test",
     "needed": true,
     "about": "What is tried"
    },
    {
     "name": "Case IDs",
     "needed": false,
     "about": "IDs from 03 to 06; several with ;"
    },
    {
     "name": "Platform",
     "needed": false,
     "about": "",
     "words": [
      "All",
      "Web",
      "iOS",
      "Android",
      "Desktop app",
      "Other"
     ]
    },
    {
     "name": "Steps",
     "needed": false,
     "about": ""
    },
    {
     "name": "Expected result",
     "needed": false,
     "about": ""
    },
    {
     "name": "Test result",
     "needed": false,
     "about": "Empty: nobody has run it",
     "words": [
      "Not run",
      "Passed",
      "Failed"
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
     "TC-01",
     "Slow connection when opening the list",
     "ST-01; LD-01",
     "All",
     "Slow network, open the page",
     "Outline, then cards; nothing jumps",
     "Not run",
     ""
    ],
    [
     "TC-02",
     "Tool taken by somebody else",
     "ERR-02",
     "All",
     "Two people, one tool",
     "Second one sees other tools",
     "Not run",
     ""
    ]
   ]
  }
 ],
 "more_names": {
  "Coverage status": "Coverage|Status|Design status|Trạng thái thiết kế|Độ phủ|Trạng thái|Abdeckung",
  "Severity": "Level|Priority|Mức độ|Mức độ nghiêm trọng|Schweregrad",
  "Screen": "Page|View|Màn hình|Seite",
  "Screen ID": "Screen|Page|Màn hình|Seite",
  "State": "UI state|Trạng thái giao diện|Zustand",
  "Case": "Edge case|Situation|Tình huống|Trường hợp|Fall",
  "Error": "Code|Error code|HTTP|Mã lỗi|Lỗi|Fehler",
  "Figma reference": "Figma|Node|Link Figma|Frame link",
  "Expected feedback": "UI|Feedback|Message|Hiển thị|Phản hồi",
  "Expected behavior": "Behaviour|Behavior|Expected behaviour|Hành vi mong đợi|Verhalten",
  "Recovery": "Way on|Next action|Cách khắc phục|Ausweg",
  "Platform": "Nền tảng|Plattform",
  "Owner": "Responsible|Người phụ trách|Zuständig",
  "Notes": "Note|Ghi chú|Notiz|Comment",
  "Category": "Type|Group|Loại|Nhóm|Art",
  "Trigger": "When|Khi nào|Auslöser",
  "Test case": "Test|Ca kiểm thử",
  "Requirement": "REQ|Requirement ID|Yêu cầu|Anforderung"
 }
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
