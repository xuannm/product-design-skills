# xnm-state-machine-model

> Model the life cycle of one business object (an order, a request, an account) as a UML state machine with a state-by-event table. Use when an object has statuses or people disagree about what can happen when. Not for what the object is (xnm-domain-model), the order of steps across roles (xnm-business-process-model) or the states of a screen in a spec (xnm-spec-writer).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# State-Machine Model

Use when one kind of object moves through statuses and the rules about what may happen in each status are scattered or disputed. One object, one diagram, one table.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-state-machine-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The object to model, from the `xnm-domain-model` or named by the user.
- Sources that mention its statuses: requirements, the process model, existing status fields, screens, support cases.

## Method
1. **Choose one object** and say whose point of view the states take (the business's view of an order, not each system's).
2. **Find the states.** A state is a condition the object stays in for some time, in which it reacts differently to events than in other states. Name each with an adjective or past participle ("Requested", "Approved", "Paid"). Test: can you finish the sentence "the refund is …"? An activity ("Checking") is a state only if the object waits in it.
3. **Mark the start and the ends.** One initial state. Final states are those from which nothing more happens; name each ("Paid", "Refused"), since a business usually cares which end was reached.
4. **Find the events**: what makes the object change state. An event is something that happens at a moment: an action by an actor, a message from a system, a time passing ("14 days without an answer"). Name it from the outside ("customer cancels"), not as a button label.
5. **Write each transition** as `event [guard] / action`:
   - guard: a condition that must be true for this transition to fire; two transitions for the same event from the same state must have guards that cannot both be true;
   - action: what happens because of the transition (a message sent, an amount released).
6. **Fill the state-by-event table**: rows are states, columns are events, each cell is the next state, "ignored", "not possible" or "not decided". This table is the point of the exercise: the empty cells are the questions nobody has asked. Never pass an assumption off as decided: write `proposed: <next state>` where the sources or common practice point to an answer, "not decided" where they do not, and list both. Somebody builds from this: for each open point say what may be built now and what the answer would change.
7. **Look at every state in which the object waits.** For whom: the customer, the counter, a supplier? Waiting for two different people is two states, or the list shows the wrong one as late. Each has a way out when nobody answers (after how long, who does what) and when the work turns out to be impossible, also early on. Parts ordered or money taken changes what cancelling costs: look at it before and after.
8. **Check with the process and the use cases**: each transition is caused by a step or a use case, and each use case that changes the object appears as an event.
9. **Draw**, look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first.

**Where code can run**, write the machine as JSON and draw it with `scripts/state_diagram.py`. By default it draws a portrait diagram that fits a tall page or a phone screen: the normal path runs in one straight line from top to bottom, exceptions branch off to its side, and the lines are routed at right angles. Add `"orientation": "landscape"` to read from left to right, when the user asks for it or for a slide:
```json
{
  "title": "Refund: life cycle",
  "subtitle": "Business view · v0.2 · 2026-01-15",
  "states": [
    {"id": "requested", "name": "Requested"},
    {"id": "approved", "name": "Approved"},
    {"id": "paid", "name": "Paid", "final": true},
    {"id": "failed", "name": "Failed", "exception": true},
    {"id": "byhand", "name": "To settle by hand", "exception": true},
    {"id": "refused", "name": "Refused", "final": true, "exception": true}
  ],
  "initial": "requested",
  "transitions": [
    {"from": "requested", "to": "approved", "label": "agent approves [within 30 days]"},
    {"from": "approved", "to": "paid", "label": "payment confirmed"},
    {"from": "requested", "to": "refused", "label": "agent refuses [outside policy]"},
    {"from": "approved", "to": "failed", "label": "payment fails"},
    {"from": "failed", "to": "approved", "label": "agent retries [fewer than 3 attempts]"},
    {"from": "failed", "to": "byhand", "label": "agent gives up"},
    {"from": "byhand", "to": "paid", "label": "paid another way"},
    {"from": "requested", "to": "requested", "label": "5 days open / remind", "timeout": true}
  ]
}
```
`python scripts/state_diagram.py machine.json machine.svg`. List the transitions of the normal path first: they set the straight line. `"final": true` adds the end marker after a state; `"exception": true` draws a failure state with a dashed red outline; a transition from a state to itself is drawn as a loop. Each line has its own point on the side of a state, so a line going in and a line going out are never drawn as one. A name too long for its state stops the script with a message, and the script warns when a label could not be placed clear of everything: shorten the labels or split the diagram. Open the SVG (or convert it to PNG) and look at it before delivering: no label may sit on a line it does not belong to, and the normal path must read top to bottom.

**Where no code can run**, give the same machine as a Mermaid state diagram with the shared theme:
```mermaid
stateDiagram-v2
  direction TB
  state "To settle by hand" as ByHand
  [*] --> Requested : customer asks for a refund
  Requested --> Requested : 5 days open / remind
  Requested --> Approved : agent approves [within 30 days]
  Requested --> Refused : agent refuses [outside policy]
  Approved --> Paid : payment confirmed
  Approved --> Failed : payment fails
  Failed --> Approved : agent retries [fewer than 3 attempts]
  Failed --> ByHand : agent gives up
  ByHand --> Paid : paid another way
  Paid --> [*]
  Refused --> [*]
```
- Every arrow carries its event; a guard goes in square brackets; keep labels to a few words and put long conditions in the table.
- At most about 10 states. Where a group of states shares the same exits (for example every open state can be cancelled), say so in a note and in the table instead of drawing one arrow per state.

## Check the machine
The same JSON file can be checked before anyone reviews the picture: `python scripts/flow_check.py machine.json`. It reports, as errors, a state that cannot be reached, a state with no way out that is not final, a state from which no end can be reached, a failure state with no way back, two transitions for one event that can both apply, and a transition without an event; and, as points to review, guards that must be checked to exclude each other and listed events that a state neither answers nor ignores. After the findings it prints one state-by-event table (states as rows, events as columns, each cell the next state, `ignored`, `not possible` or `?`) and gives the number of `?` cells: those are the cases nobody has decided (STM-06). Final states are not in this table and are named below it: ask each event of them too (a paid refund is cancelled). Last, it lists every transition it took for a timeout because of its wording, so that a wrong reading can be seen and corrected with `"timeout": true`. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. Optional fields make it stricter:

| Field | Where | Effect |
|---|---|---|
| `"events": ["connection lost"]` | top level | Every state must answer each of these events, or list it in its `"ignores"` |
| `"ignores": [...]`, `"not_possible": [...]` | a state | Events that change nothing here, and events that cannot happen here: two different answers, both decided |
| `"waits": true` | a state | The state waits for a person, so it needs a transition to another state for a timeout or no response |
| `"timeout": true` | a transition | Marks the transition as the timeout. This is the reliable way. Without it the label is read: words such as "times out" or "does not respond", or "after 10 s" with a unit of time, in the event or the guard; "after 2 taps" is not a timeout |
| `"feedback": "banner + chime"` | a transition | What tells the user that the state changed |
| `"require_feedback": true` | top level | Every change of state must name its feedback; a silent change is an error |

The script checks structure only. It cannot know whether a guard is right, whether two guards really exclude each other, whether a missing transition matters, or whether a timeout written in other words is one (mark it with `"timeout": true`): go through each line with the people who know the object. Without a tool that runs code, do the same checks by hand on the state-by-event table.

## Checks
| Code | Check | Level |
|---|---|---|
| STM-01 | The diagram models one object from one point of view, and says which | M |
| STM-02 | Every state is a condition the object rests in, named with an adjective or past participle; no state is an action or a screen | M |
| STM-03 | Exactly one initial state; every state can be reached from it | C |
| STM-04 | Every state has a way out or is marked as final; final states are named | C |
| STM-05 | Every transition has an event; two transitions for one event from one state have guards that exclude each other and together cover every case | C |
| STM-06 | The state-by-event table is complete: every cell is a next state, "ignored", "not possible", "proposed" or "not decided" | M |
| STM-07 | No assumption stands there as decided: proposed and undecided cells are marked and listed with who decides | C |
| STM-08 | Time-based events are included (expiry, reminders, timeouts) | M |
| STM-09 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| State | "Check refund", "Refund screen" | "Requested", "Approved", "Paid" |
| Transition | An arrow with no label | "payment fails" from Approved to Failed, action: notify the agent |
| Guards | Two arrows "agent decides" from Requested | "agent approves [within 30 days]" and "agent refuses [outside policy]"; what if the agent approves outside 30 days is listed as not decided |
| Dead end | "Failed" with no arrow out | "Failed → Approved: agent retries [fewer than 3 attempts]" and "Failed → To settle by hand: agent gives up". Not "Refused": the refund was approved, and the money is still owed |
| Table | No table | Cell (Paid, customer cancels) = "proposed: not possible, a new payment instead. Finance lead confirms" |

## Output
```
# State machine – <object> – v<n> – <date>
Point of view: … · Sources: …

## Diagram
<the SVG or PNG file, or the Mermaid source>

## States
| State | Meaning | Who can see it and under what label | Final? |

## Transitions
| From | Event | Who | Guard | Action | To | Source or proposed |

## Not allowed
<what nobody may do, by state or for the whole life, with the reason>

## Not decided
| # | State · event | Question | Proposed | Who decides |
```
The full state-by-event table is the tool that finds the gaps. Hand it over only when asked for or as a file beside the document: its findings stand in Transitions, Not allowed and Not decided, and a grid of codes makes people look everything up twice.
The states and transitions feed the state section of `xnm-spec-writer`, the status wording in `xnm-ux-writing`, and the cases of `xnm-abnormal-case-finder`.

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/diagram-style.md`

# Diagram style

One style for every diagram this library draws, so that a set of models reads as one document. This file is generated from `docs/diagram-style.md` of the library; it is the same in every skill that draws diagrams.

**Contents:** What a good diagram does · Naming · Colour and line · Title block · Mark · Mermaid theme · Choosing the format · Before delivering

## What a good diagram does
- **One question per diagram.** State it in the title ("Refund an order: to-be process"). If the diagram answers two questions, draw two.
- **Small enough to read at once.** About 15 shapes at most. Past that, draw an overview and one detail diagram per part.
- **Portrait first.** Diagrams are drawn to fit a tall page or a phone screen (about 9:16): the flow runs from top to bottom and the picture grows downwards, not sideways. A diagram that would be wider than it is tall is turned, split, or cut down. Use landscape only when the user asks, for a slide, or where real screens stand side by side (a wireflow: main path from left to right, one board for each use case).
- **One direction of reading.** Top to bottom for processes, state machines and class diagrams; sequence diagrams read downwards by nature, so keep their participants few (about four) to stay narrow. The normal path is a straight line; exceptions branch off to its side.
- **Few crossings.** Reorder lanes, participants or classes until lines that cross are the exception. If a crossing cannot be avoided, the diagram is probably two diagrams.
- **The words carry the meaning.** Every shape and every line is labelled in the language of the business. A reader should not need the text beside the diagram to understand it.

## Naming
| Element | Form | Example |
|---|---|---|
| Process step, use case | Verb + object, sentence case | Check the order |
| Decision | A question | Within 30 days? |
| Outcome on a line | The answer | Yes · No · Rejected |
| State | Adjective or past participle | Approved |
| Event | Who does what, or what happens | payment confirmed |
| Entity | Singular noun | Order line |
| Relation | Verb, read in one direction | places |
| Lane, actor, participant | A role or a system, never a person's name | Support agent |

Keep a label to four words where possible. Use one term for one thing in every diagram of a set, taken from the glossary.

## Colour and line
Colour is used sparingly and never alone: whatever colour says, a label, a line style or a shape says too, so the diagram still reads in greyscale and for people who do not tell colours apart.

| Use | Fill | Outline | Text |
|---|---|---|---|
| Step, state, use case | blue `#EAF2FF` | `#4A7BD0`, 1.5 px, rounded corners (10 px) | `#17305C`, semibold |
| Data object (the thing the steps work on, with its status: `Post [Draft]`) | green `#E2F5ED` | `#1F8062`, 1.5 px, nearly square corners (3 px) | `#0F4A39`, bold |
| Good end (a final state that is not a failure) | green `#E2F5ED` | `#1F8062` | `#0F4A39` |
| Decision | orange `#FFF2D9` | `#B7751A` | `#573706` |
| Exception or failure path | red `#FDECEB` | `#C5352B`, dashed | `#7F1D1D` |
| Lane or system header | dark `#26334A` | – | white, semibold |
| Lane body | white and `#F5F7FA` in turn | `#D3DAE4` | – |
| Lines and arrows | – | `#475467`, 1.5 px, rounded corners, solid filled arrowhead; `#C5352B` where a process line leads into a failure step | – |
| Label on a line | white | `#D3DAE4` in a process, none elsewhere | `#1B2538` |
| Start and end | `#1B2538` dot; ring with a dot | – | – |
| Notes and open questions | `#FFFBEB` | `#D97706` | `#1B2538` |

- Typeface: Inter, or the nearest sans-serif available; title 18 to 20 px bold, shape names 13 px semibold, labels 11.5 to 12 px; never below 11 px at the size it will be read.
- Shapes are flat, filled with colour and outlined: no shadows, no gradients, no glow, no decorative curves. The lanes stay behind; the outlined shapes carry the content.
- Lines are darker than anything behind them, so that the eye can follow the flow; they run straight or at right angles with rounded corners and end in a solid arrowhead. Lines to the same step may join; other lines never share a way.
- One colour, one meaning: blue is something done or a state, green is an object or a good end, orange is a decision, red (always dashed) is a failure.
- Text contrast is at least 4.5:1 against its fill; every outline of a shape is at least 3:1 against the lane behind it.

## Title block
Every diagram carries, in or directly under the picture: a title, what kind of model it is (as-is or to-be; business or system level), a version and a date. A diagram built from documents alone and not yet confirmed by the people who know says `Unconfirmed`.

## Mark
Diagrams carry no mark by default. When the user asks for one, add `"mark": true` to the description given to a drawing script: it draws the small visible mark `xnm` in the bottom right corner, in grey. Under a Mermaid diagram, end the caption line with `· xnm` on the same request. Nothing is ever hidden in metadata.

## Mermaid theme
Where a diagram is written in Mermaid, start it with this block so that all diagrams share the style:
```
---
config:
  theme: base
  fontFamily: "Inter, Arial, sans-serif"
  themeVariables:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 14px
    primaryColor: "#EAF2FF"
    primaryBorderColor: "#4A7BD0"
    primaryTextColor: "#17305C"
    lineColor: "#475467"
    secondaryColor: "#E2F5ED"
    secondaryBorderColor: "#1F8062"
    secondaryTextColor: "#0F4A39"
    tertiaryColor: "#F5F7FA"
    tertiaryBorderColor: "#D3DAE4"
    clusterBkg: "#F5F7FA"
    clusterBorder: "#D3DAE4"
    edgeLabelBackground: "#FFFFFF"
    noteBkgColor: "#FFFBEB"
    noteBorderColor: "#D97706"
    noteTextColor: "#1B2538"
    actorBkg: "#EAF2FF"
    actorBorder: "#4A7BD0"
    actorTextColor: "#17305C"
    actorLineColor: "#5A6678"
    signalColor: "#475467"
    signalTextColor: "#1B2538"
    labelBoxBkgColor: "#26334A"
    labelBoxBorderColor: "#26334A"
    labelTextColor: "#FFFFFF"
    activationBkgColor: "#FFF2D9"
    activationBorderColor: "#B7751A"
    classText: "#17305C"
  sequence:
    mirrorActors: false
---
```
For an exception shape in a Mermaid flowchart add `classDef exception fill:#FDECEB,stroke:#C5352B,color:#7F1D1D,stroke-dasharray:4 3;` and apply it with `:::exception`; for an object or a good end, `classDef object fill:#E2F5ED,stroke:#1F8062,color:#0F4A39,font-weight:bold;`; for a decision, `classDef decision fill:#FFF2D9,stroke:#B7751A,color:#573706;`.

## Choosing the format
| Situation | Use |
|---|---|
| Code can run, and the diagram is a swimlane process, a use-case diagram or a state machine | The skill's own script, which writes an SVG with a controlled layout |
| A process is wanted as a web page or as layers in Figma | The same script of `xnm-business-process-model`: it writes the page, or the code that builds the layers |
| Class and sequence diagrams, and any diagram where no code can run | Mermaid with the theme above |
| No code can run and no renderer is available | Mermaid source in a code block, plus the model as tables, and a note that the picture was not rendered |
| The team works on a whiteboard tool and a connection to it exists | Build the diagram there, after the user approves what will be written |

## Before delivering
Render the diagram where a renderer exists and look at the picture, not only at the source. Check:
1. No label is cut off or overlaps a line or another label.
2. No line passes through a shape it does not belong to.
3. The picture is taller than it is wide (unless landscape was asked for or real screens stand side by side), the start is at the top, and the eye can follow the normal path without turning back.
4. Every decision has a labelled line for each outcome; every line has an arrowhead where direction matters.
5. Exceptions are marked by line style or label as well as colour.
6. The title block is present.

If the picture could not be rendered and looked at, say so in the delivery; do not describe a diagram as checked when only its source was written.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
