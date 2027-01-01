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

## File: `scripts/flow_check.py`

```python
#!/usr/bin/env python3
"""Check a state machine for gaps, from the same JSON file that state_diagram.py draws.

Usage:  python flow_check.py machine.json            (exit code 1 when a problem of level "error" is found)

It reads "states", "initial" and "transitions". A transition label is read as  event [guard]  : the text before the bracket
is the event, the text inside is the guard. Optional fields make the check stricter:

  "events": ["connection lost", "session times out"]     events every state must answer; a state answers an event by a
                                                          transition for it, or by naming it in  "ignores": [...]
  on a state:   "waits": true          the state waits for a person: it needs a transition for a timeout or no response
                "ignores": ["..."]     events that are deliberately ignored in this state
                "not_possible": ["..."]  events that cannot happen in this state
  on a transition:  "feedback": "chime + banner"         what tells the user that the state changed
                    "timeout": true                      the transition fires when time runs out or nobody responds; this is
                                                         the reliable way to mark it. Without it the label is read: words such
                                                         as "times out" or "does not respond", or "after <number>" followed by
                                                         a unit of time, in the event or in the guard
  at the top:   "require_feedback": true                 every change of state must name its feedback

What it reports:
  error    a state that cannot be reached; a state with no way out that is not final; a state from which no final state
           can be reached; a failure state with no way back; two transitions for one event that can both apply;
           a transition without an event; a waiting state with no timeout; a silent change where feedback is required
  review   guards on one event that must be checked to exclude each other and to cover every case; a required event that
           a state neither answers nor ignores nor calls not possible
After the findings it prints ONE state-by-event table: states as rows, events as columns, each cell the next state,
"ignored", "not possible" or "?". Final states are named below it. The summary gives the number of "?" cells. A transition from a state to itself does not end a wait.
Last, it lists every transition that it took for a timeout because of its wording, so that a wrong reading can be seen.
A check that could not run is listed under "Not checked", with the reason.
The script checks structure. Whether a guard is right, or a missing transition matters, is for people to decide.
Only the Python standard library is used.
"""
import json
import re
import sys

# Words that mark a timeout, and "after <number> <time unit>". A number with no unit of time ("after 2 taps") is not a timeout.
TIMEOUT = re.compile(r"time\s?out|times out|timed out|no response|does not respond|no answer|no reply|expires?\b|expired|"
                     r"after\s+\d+(?:[.,]\d+)?\s*(?:ms|milliseconds?|s|secs?|seconds?|mins?|minutes?|h|hrs?|hours?|days?)\b", re.I)


def is_timeout(t):
    """A transition marks a timeout by "timeout": true (reliable) or by its event or guard text (a reading of words)."""
    return t.get("timeout") is True or bool(TIMEOUT.search(t.get("label", "") or ""))


def parse(label):
    m = re.match(r"\s*(.*?)\s*(?:\[(.*)\])?\s*$", label or "")
    return (m.group(1) or "").strip().lower(), (m.group(2) or "").strip().lower()


def reach(start, edges):
    seen, todo = set(), [start]
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        todo.extend(edges.get(s, ()))
    return seen


def check(spec):
    out = []

    def add(level, kind, where, text):
        out.append({"level": level, "kind": kind, "where": where, "text": text})
    states = {s["id"]: s for s in spec["states"]}
    name = lambda i: states[i].get("name", i) if i in states else i
    trans = spec.get("transitions", [])
    initial = spec.get("initial") or spec["states"][0]["id"]
    for t in trans:
        for end in ("from", "to"):
            if t[end] not in states:
                sys.exit("transition %s -> %s names a state that does not exist" % (t["from"], t["to"]))
    fwd, back = {}, {}
    for t in trans:
        fwd.setdefault(t["from"], set()).add(t["to"])
        back.setdefault(t["to"], set()).add(t["from"])
    finals = {i for i, s in states.items() if s.get("final")}
    reached = reach(initial, fwd)
    for i in states:
        if i not in reached:
            add("error", "unreachable", name(i), "No path from the initial state '%s' leads here." % name(initial))
    for i, s in states.items():
        leaving = [t for t in trans if t["from"] == i and t["to"] != i]
        if not leaving and not s.get("final"):
            add("error", "no way out", name(i), "No transition leaves this state and it is not marked final.")
    if finals:
        can_end = set()
        for f in finals:
            can_end |= reach(f, back)
        for i in states:
            if i in reached and i not in can_end and any(t["from"] == i and t["to"] != i for t in trans):
                add("error", "never ends", name(i), "No final state can be reached from here: the object can circle for ever.")
    normal = {i for i, s in states.items() if not s.get("exception")}
    for i, s in states.items():
        if s.get("exception") and not s.get("final") and not (reach(i, fwd) - {i}) & normal:
            add("error", "failure with no way back", name(i),
                "From this failure state no normal state can be reached and it is not a named end: the user is stuck.")
    by_state = {}
    for t in trans:
        event, guard = parse(t.get("label", ""))
        if not event:
            add("error", "no event", "%s → %s" % (name(t["from"]), name(t["to"])), "The transition has no event: nothing says what causes it.")
            continue
        by_state.setdefault(t["from"], {}).setdefault(event, []).append((guard, t["to"]))
    for i, events in by_state.items():
        for event, options in events.items():
            if len(options) < 2:
                continue
            guards = [g for g, _ in options]
            targets = ", ".join(sorted({name(to) for _, to in options}))
            if "" in guards or len(set(guards)) < len(guards):
                add("error", "conflict", name(i), "Event '%s' has %d transitions that can apply at once (to %s): give each a guard that excludes the others."
                    % (event, len(options), targets))
            else:
                add("review", "guards", name(i), "Event '%s' is split by guards [%s]: check that they exclude each other and cover every case."
                    % (event, "] [".join(guards)))
    all_events = sorted({e for ev in by_state.values() for e in ev})
    required = [e.lower() for e in spec.get("events", [])]
    for i, s in states.items():
        if s.get("final") or i not in reached:
            continue
        handled = set(by_state.get(i, {}))
        ignored = {e.lower() for e in s.get("ignores", [])}
        never = {e.lower() for e in s.get("not_possible", [])}
        for e in required:
            if e not in handled and e not in ignored and e not in never:
                add("review", "event not handled", name(i), "Required event '%s' has no transition here and is not listed as ignored." % e)
        for e in sorted(never & (handled | ignored)):
            add("review", "said twice", name(i), "Event '%s' is called not possible here, and is also answered or ignored." % e)
        if s.get("waits") and not any(is_timeout(t) for t in trans if t["from"] == i and t["to"] != i):
            add("error", "waits for ever", name(i), "The state waits for a person and has no transition for a timeout or no response.")
    if spec.get("require_feedback"):
        for t in trans:
            if t["from"] != t["to"] and not str(t.get("feedback", "")).strip():
                add("error", "silent change", "%s → %s" % (name(t["from"]), name(t["to"])),
                    "The state changes on '%s' and nothing is specified to tell the user." % parse(t.get("label", ""))[0])
    # one state-by-event table: every state that is not final, against every event that occurs or is required
    columns = sorted(set(all_events) | set(required))
    rows, unknown = [], 0
    for i, s in states.items():
        if s.get("final"):
            continue
        ignored = {e.lower() for e in s.get("ignores", [])}
        never = {e.lower() for e in s.get("not_possible", [])}
        cells = []
        for e in columns:
            targets = sorted({name(to) for _, to in by_state.get(i, {}).get(e, [])})
            cells.append(" / ".join(targets) if targets else "ignored" if e in ignored else "not possible" if e in never else "?")
        unknown += cells.count("?")
        rows.append((name(i), cells))
    worded = ["%s → %s: %s" % (name(t["from"]), name(t["to"]), t.get("label", "")) for t in trans
              if t.get("timeout") is not True and TIMEOUT.search(t.get("label", "") or "")]
    return out, (columns, rows, unknown, worded)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    found, (columns, rows, unknown, worded) = check(spec)
    errors = [f for f in found if f["level"] == "error"]
    unchecked = []
    if not any(s.get("final") for s in spec["states"]):
        unchecked.append("never ends: no state is marked \"final\": true")
    if not any(s.get("exception") for s in spec["states"]):
        unchecked.append("failure with no way back: no state is marked \"exception\": true")
    if not any(s.get("waits") for s in spec["states"]):
        unchecked.append("waits for ever: no state is marked \"waits\": true")
    if not spec.get("events"):
        unchecked.append("event not handled: no \"events\" list says which events every state must answer")
    if not spec.get("require_feedback"):
        unchecked.append("silent change: \"require_feedback\" is not set")
    print("# Flow check: %s\n" % spec.get("title", sys.argv[1]))
    print("%d states, %d transitions: %d errors, %d points to review, %d undecided cells in the state-by-event table.\n"
          % (len(spec["states"]), len(spec.get("transitions", [])), len(errors), len(found) - len(errors), unknown))
    if found:
        print("| # | Level | Kind | Where | Finding |\n|---|---|---|---|---|")
        for n, f in enumerate(sorted(found, key=lambda f: f["level"] != "error"), 1):
            print("| %d | %s | %s | %s | %s |" % (n, f["level"], f["kind"], f["where"], f["text"]))
    if columns and rows:
        print("\n## State-by-event table\n")
        print("Each `?` is a case nobody has decided: fill it as a next state, ignored (\"ignores\") or not possible (\"not_possible\"). Final states are left out.\n")
        print("| State | %s |\n|---|%s" % (" | ".join(columns), "---|" * len(columns)))
        for state, cells in rows:
            print("| %s | %s |" % (state, " | ".join(cells)))
        ends = [s.get("name", s["id"]) for s in spec["states"] if s.get("final")]
        if ends:
            print("\nFinal states, not in the table: %s. Ask of each event what happens when it comes then." % ", ".join(ends))
    if worded:
        print("\n## Read as a timeout from the wording\n")
        print("These transitions were taken for timeouts because of their words. Check each; mark the real ones with \"timeout\": true.\n")
        for line in worded:
            print("- " + line)
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if errors else 0


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    try:
        sys.exit(main())
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
    except (KeyError, TypeError, AttributeError) as why:
        print("The file does not have the expected form: %r" % why)
        sys.exit(2)
```

---

## File: `scripts/state_diagram.py`

```python
#!/usr/bin/env python3
"""Draw a UML state machine diagram as SVG from a small JSON description.

Usage:  python state_diagram.py machine.json machine.svg

The JSON file:
{
  "title": "Refund: life cycle",
  "subtitle": "Business view · v0.2 · 2026-01-15",              (optional)
  "states": [
    {"id": "requested", "name": "Requested"},
    {"id": "approved",  "name": "Approved"},
    {"id": "paid",      "name": "Paid", "final": true},
    {"id": "refused",   "name": "Refused", "final": true, "exception": true}
  ],
  "initial": "requested",
  "transitions": [
    {"from": "requested", "to": "approved", "label": "agent approves [within 30 days]"},
    {"from": "requested", "to": "refused",  "label": "agent refuses [outside policy]"},
    {"from": "approved",  "to": "paid",     "label": "payment confirmed"}
  ]
}
"initial" names the state the object starts in (the start dot is drawn before it); "final": true marks an end state (an end
marker is drawn after it, so a final state should have no transition leaving to the right);
"exception": true draws a state with a dashed red outline. A transition whose "from" and "to" are the same is drawn as a loop.

Layout: by default the diagram is portrait and reads from top to bottom, so that a long life cycle stays readable on a tall
page or a phone screen instead of stretching sideways; add "orientation": "landscape" to read from left to right. A state's
place along the reading direction is the length of the longest path that reaches it. List the transitions of the normal path
first: a state is placed in line with the first transition that reaches it, so the normal path stays on one straight line and
the exceptions branch off to its side. Lines are routed at right angles around the states.
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
Only the Python standard library is used.
"""
import heapq
import json
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#1B2538", "#5A6678", "#475467"
FILL, STROKE, AINK = "#EAF2FF", "#4A7BD0", "#17305C"
EFILL, ESTROKE, EINK = "#E2F5ED", "#1F8062", "#0F4A39"     # a final state that is not a failure
XFILL, XSTROKE, XINK = "#FDECEB", "#C5352B", "#7F1D1D"
NODE_W, NODE_H, GAP, ROW_H, PAD, TOP = 136, 50, 200, 112, 28, 70
KV, KH = 3, 2          # routing channels in each gap between columns, and between rows


def wrap(text, width_px, size=13):
    """Break text into lines that fit width_px, estimating the width of a character."""
    per = max(4, int(width_px / (size * 0.54)))
    lines, cur = [], ""
    for word in str(text).split():
        if cur and len(cur) + 1 + len(word) > per:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines or [""]


def text_block(x, y, lines, size=13, weight=400, fill=INK, anchor="middle"):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2
    return "".join('<text x="%.1f" y="%.1f" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s" dominant-baseline="central">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, anchor, escape(t)) for i, t in enumerate(lines))


def ranks(nodes, edges):
    """Column of each node: longest path from a source, ignoring edges that go back (loops)."""
    out = {n["id"]: [] for n in nodes}
    for e in edges:
        out[e["from"]].append(e["to"])
    back, state = set(), {}

    def visit(u):
        state[u] = 1
        for v in out[u]:
            if state.get(v) == 1:
                back.add((u, v))
            elif v not in state:
                visit(v)
        state[u] = 2
    indeg = {n["id"]: 0 for n in nodes}
    for e in edges:
        indeg[e["to"]] += 1
    for n in nodes:                                   # sources first, then anything a loop hides
        if indeg[n["id"]] == 0 and n["id"] not in state:
            visit(n["id"])
    for n in nodes:
        if n["id"] not in state:
            visit(n["id"])
    rank = {n["id"]: 0 for n in nodes}
    for _ in range(len(nodes)):
        changed = False
        for e in edges:
            if (e["from"], e["to"]) in back:
                continue
            if rank[e["to"]] < rank[e["from"]] + 1:
                rank[e["to"]] = rank[e["from"]] + 1
                changed = True
        if not changed:
            break
    return rank, back


def a_star(grid_w, grid_h, blocked, used, crossed, src, dst, exits, entries):
    """Search on the routing grid. A state is (point, direction); the goal is dst entered in an allowed direction.
    Sharing a segment with another line costs most, crossing one costs less, a bend costs a little."""
    DIRS = {"R": (1, 0), "L": (-1, 0), "D": (0, 1), "U": (0, -1)}
    allowed_in = dict(entries)
    heap, seen, count = [], {}, 0
    for d, pen in exits:
        heapq.heappush(heap, (pen, count, src, d, [src]))
        count += 1
    while heap:
        cost, _, p, d, path = heapq.heappop(heap)
        if p == dst and len(path) > 1:
            return path
        if seen.get((p, d), 1e9) <= cost:
            continue
        seen[(p, d)] = cost
        first = len(path) == 1
        for nd, (dx, dy) in DIRS.items():
            if first and nd != d:
                continue                               # leave the node in the chosen direction
            if not first and (dx, dy) == (-DIRS[d][0], -DIRS[d][1]):
                continue
            q = (p[0] + dx, p[1] + dy)
            if not (0 <= q[0] < grid_w and 0 <= q[1] < grid_h):
                continue
            step = 1 + (0 if (first or nd == d) else 3)
            if q == dst:
                if nd not in allowed_in:
                    continue
                step += allowed_in[nd]
            elif q in blocked:
                continue
            seg = (min(p, q), max(p, q))
            stub = p == src or q == dst                # the short piece that touches a state may be shared
            step += (2 if stub else SHARE) * used.get(seg, 0) + (4 if q in crossed and q != dst else 0)
            heapq.heappush(heap, (cost + step, count, q, nd, path + [q]))
            count += 1
    return None


SHARE = 40             # cost of running along a segment another line already uses


def draw(spec):
    states = {s["id"]: s for s in spec["states"]}
    trans = spec["transitions"]
    for t in trans:
        if t["from"] not in states or t["to"] not in states:
            sys.exit("transition %s -> %s names a state that does not exist" % (t["from"], t["to"]))
    initial = spec.get("initial") or spec["states"][0]["id"]
    if initial not in states:
        sys.exit("initial state '%s' does not exist" % initial)
    # the start dot and the end markers are drawn beside their states, outside the routing grid
    nodes = [dict(s, type="state") for s in spec["states"]]
    nodes.sort(key=lambda n: n["id"] != initial)
    edges = [t for t in trans if t["from"] != t["to"]]
    loops = [t for t in trans if t["from"] == t["to"]]
    rank, back = ranks(nodes, edges)
    # rows: a node takes the row of the first edge that reaches it, or the nearest free row below
    row, taken = {initial: 0}, {(rank[initial], 0)}
    order = [n["id"] for n in sorted(nodes, key=lambda n: rank[n["id"]])]
    first_pred = {}
    for e in edges:
        if (e["from"], e["to"]) not in back:
            first_pred.setdefault(e["to"], e["from"])
    for i in order:
        if i in row:
            continue
        want = row.get(first_pred.get(i), 0)
        r = want
        while (rank[i], r) in taken:
            r += 1
        row[i] = r
        taken.add((rank[i], r))
    n_cols, n_rows = max(rank.values()) + 1, max(row.values()) + 1
    # Orientation. Portrait (the default) reads top to bottom, so that a long life cycle fits a tall page or a phone screen;
    # landscape reads left to right. In both, "rank" is the place of a state along the reading direction.
    portrait = spec.get("orientation", "portrait") != "landscape"
    # a machine with many transitions for its states gets more room between the states, so that every label finds a free place
    busy = len([x for x in spec["transitions"] if x["from"] != x["to"]]) >= 1.5 * len(spec["states"])
    unit, gap_r, band = (NODE_H, 140 if busy else 108, NODE_W + (176 if busy else 116)) if portrait else (NODE_W, GAP, ROW_H)
    sp = 16 if portrait else 9                         # half the distance between the two channels that separate rows
    lead_in = 64                                       # room for the start dot before the first state

    def along(i, base):                                # a state position, or one of the KV channels in the gap before it
        c, k = divmod(i, KV + 1)
        start = base + lead_in + c * (unit + gap_r)
        if k == KV:
            return start + unit / 2
        if c == 0:
            return start - 14 * (KV - k)
        if c == n_cols:
            return start - gap_r + 62 + 14 * k
        return start - gap_r + gap_r * (k + 1) / (KV + 1)

    def across(j, base):                               # a row of states, or one of the KH channels before it
        rw, k = divmod(j, KH + 1)
        edge = base + rw * band
        if k == KH:
            return edge + band / 2
        if rw == 0:
            return edge + 6 + (sp + 3) * k
        if rw == n_rows:
            return edge - 9 - sp + (sp + 3) * k
        return edge - sp + 2 * sp * k
    x0, y0 = PAD, TOP + (26 if loops else 0)
    if portrait:
        gw, gh = n_rows * (KH + 1) + KH, n_cols * (KV + 1) + KV
        gp = {i: (row[i] * (KH + 1) + KH, rank[i] * (KV + 1) + KV) for i in row}
        x0, y0 = PAD + 26, TOP - 20
    else:
        gw, gh = n_cols * (KV + 1) + KV, n_rows * (KH + 1) + KH
        gp = {i: (rank[i] * (KV + 1) + KV, row[i] * (KH + 1) + KH) for i in row}

    def col_x(i):
        return across(i, x0) if portrait else along(i, x0)

    def gy(j):
        return along(j, y0) if portrait else across(j, y0)
    ra, aa = (1, 0) if portrait else (0, 1)            # index of the reading axis and of the other axis in a grid point
    step_ = (0, 1) if portrait else (1, 0)             # one grid step along the reading direction
    turn = {"R": "D", "L": "U", "D": "R", "U": "L"} if portrait else {"R": "R", "L": "L", "D": "D", "U": "U"}
    blocked = set(gp.values())
    for s in spec["states"]:                           # keep lines off the start dot and the end markers
        gx_, gy_ = gp[s["id"]]
        if s.get("final"):
            blocked.add((gx_ + step_[0], gy_ + step_[1]))
        if s["id"] == initial:
            blocked.update((gx_ - k * step_[0], gy_ - k * step_[1]) for k in range(1, KV + 1))
    long_side = lead_in + n_cols * (unit + gap_r) - gap_r + 62 + 14 * KV
    if portrait:
        width, height = int(x0 + n_rows * band + PAD + (150 if loops else 0)), int(y0 + long_side + PAD)
        width = max(width, int(len(spec.get("title", "")) * 9.5 + 2 * PAD))
    else:
        width, height = int(x0 + long_side + PAD), int(y0 + n_rows * band + PAD + 10)

    def half(i):
        return NODE_W / 2, NODE_H / 2
    used, crossed, paths = {}, set(), []
    for e in sorted(edges, key=lambda e: (abs(gp[e["to"]][0] - gp[e["from"]][0]) + abs(gp[e["to"]][1] - gp[e["from"]][1]))):
        a, b = gp[e["from"]], gp[e["to"]]
        down, up = (1, 6) if b[aa] > a[aa] else (6, 1) if b[aa] < a[aa] else (3, 3)   # leave towards the row of the target
        if b[ra] > a[ra]:
            exits, entries = [("R", 0), ("D", down), ("U", up)], [("R", 0), ("D", 1), ("U", 1)]
        elif b[ra] == a[ra]:
            exits, entries = [("D", down - 1), ("U", up - 1), ("R", 4)], [("D", 0), ("U", 0), ("L", 4)]
        else:
            exits, entries = [("D", 0), ("U", 0), ("L", 2)], [("U", 0), ("D", 0), ("L", 1)]
        exits = [(turn[d], c) for d, c in exits]       # written for left-to-right, turned for top-to-bottom
        entries = [(turn[d], c) for d, c in entries]
        path = a_star(gw, gh, blocked, used, crossed, a, b, exits, entries) or [a, b]
        for p, q in zip(path, path[1:]):
            seg = (min(p, q), max(p, q))
            used[seg] = used.get(seg, 0) + 1
        crossed.update(path[1:-1])
        paths.append((e, path))

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0.5 1L9.5 5L0.5 9z" fill="%s"/></marker></defs>' % LINE,
           '<rect width="100%" height="100%" fill="#FFFFFF"/>',
           '<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", "")))]
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))

    def side(p, q):
        return "R" if q[0] > p[0] else "L" if q[0] < p[0] else "D" if q[1] > p[1] else "U"

    def point(i, d, leaving):
        cx, cy = col_x(gp[i][0]), gy(gp[i][1])
        hw, hh = half(i)
        if d in "RL":
            return (cx + hw if (d == "R") == leaving else cx - hw, cy)
        return (cx, cy + hh if (d == "D") == leaving else cy - hh)
    # 1. where each line leaves and enters: one port per line on a side, so that two lines never share an end
    raw = []
    for e, path in paths:
        pts = [(col_x(p[0]), gy(p[1])) for p in path]
        raw.append([e, pts, side(path[0], path[1]), side(path[-2], path[-1])])
    ports = {}
    for k, (e, pts, d0, d1) in enumerate(raw):
        far0 = pts[-1][0] if d0 in "UD" else pts[-1][1]
        far1 = pts[0][0] if d1 in "UD" else pts[0][1]
        ports.setdefault((e["from"], d0), []).append((far0, k, "out"))
        enter = {"R": "L", "L": "R", "D": "U", "U": "D"}[d1]          # the side of the target that the line reaches
        ports.setdefault((e["to"], enter), []).append((far1, k, "in"))
    offset = {}
    for (node, sd), items in ports.items():
        span = (NODE_W - 44) if sd in "UD" else (NODE_H - 18)
        step = min(20, span / max(len(items) - 1, 1))
        for n, (_, k, end) in enumerate(sorted(items)):
            offset[(k, end)] = (n - (len(items) - 1) / 2) * step
    labels, drawn = [], []
    for k, (e, pts, d0, d1) in enumerate(raw):
        o0, o1 = offset[(k, "out")], offset[(k, "in")]
        ax0 = 0 if d0 in "UD" else 1                  # the coordinate that the port offset moves
        ax1 = 0 if d1 in "UD" else 1
        lead = 0
        while lead + 1 < len(pts) and abs(pts[lead + 1][ax0] - pts[0][ax0]) < 0.1:
            lead += 1
        trail = len(pts) - 1
        while trail - 1 >= 0 and abs(pts[trail - 1][ax1] - pts[-1][ax1]) < 0.1:
            trail -= 1
        if lead >= trail and ax0 == ax1:              # one straight run: both ends move together
            o1 = o0
        pts = [list(p) for p in pts]
        for n in range(0, lead + 1):
            pts[n][ax0] += o0
        for n in range(trail, len(pts)):
            if not (n <= lead and ax0 == ax1):
                pts[n][ax1] += o1
        pts = [tuple(p) for p in pts]
        sx, sy = point(e["from"], d0, True)
        ex, ey = point(e["to"], d1, False)
        pts[0] = (sx + o0, sy) if ax0 == 0 else (sx, sy + o0)
        pts[-1] = (ex + o1, ey) if ax1 == 0 else (ex, ey + o1)
        keep = [pts[0]]
        for i in range(1, len(pts) - 1):
            (ax, ay), (bx, by), (cx, cy) = keep[-1], pts[i], pts[i + 1]
            if not ((abs(ax - bx) < 0.1 and abs(bx - cx) < 0.1) or (abs(ay - by) < 0.1 and abs(by - cy) < 0.1)):
                keep.append(pts[i])
        keep.append(pts[-1])
        d = "M%.1f %.1f" % keep[0]
        for i in range(1, len(keep) - 1):
            (ax, ay), (bx, by), (cx, cy) = keep[i - 1], keep[i], keep[i + 1]
            r1 = min(8, (abs(bx - ax) + abs(by - ay)) / 2, (abs(cx - bx) + abs(cy - by)) / 2)
            ux, uy, vx, vy = bx - ax, by - ay, cx - bx, cy - by
            n1, n2 = max(abs(ux) + abs(uy), 0.01), max(abs(vx) + abs(vy), 0.01)
            d += " L%.1f %.1f Q%.1f %.1f %.1f %.1f" % (bx - ux / n1 * r1, by - uy / n1 * r1, bx, by, bx + vx / n2 * r1, by + vy / n2 * r1)
        d += " L%.1f %.1f" % keep[-1]
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linecap="round" marker-end="url(#arrow)"/>' % (d, LINE))
        drawn.append((e, keep))
    # 2. labels: every candidate place is scored; a label never sits on a state, on another label or on another line if a free place exists
    M = 4
    boxes = [(col_x(gp[i][0]) - NODE_W / 2 - M, gy(gp[i][1]) - NODE_H / 2 - M, col_x(gp[i][0]) + NODE_W / 2 + M, gy(gp[i][1]) + NODE_H / 2 + M) for i in gp]
    for s in spec["states"]:                           # the start dot and the end markers count as obstacles too
        cx, cy = col_x(gp[s["id"]][0]), gy(gp[s["id"]][1])
        if s["id"] == initial:
            boxes.append((cx - 12, cy - NODE_H / 2 - 56, cx + 12, cy - NODE_H / 2) if portrait else (cx - NODE_W / 2 - 56, cy - 12, cx - NODE_W / 2, cy + 12))
        if s.get("final"):
            boxes.append((cx - 14, cy + NODE_H / 2, cx + 14, cy + NODE_H / 2 + 56) if portrait else (cx + NODE_W / 2, cy - 14, cx + NODE_W / 2 + 56, cy + 14))
    for t in loops:                                    # the loop above a state and its label are obstacles as well
        cx, cy = col_x(gp[t["from"]][0]), gy(gp[t["from"]][1])
        boxes.append((cx + NODE_W / 2, cy - NODE_H / 2 - 30, cx + NODE_W / 2 + 170, cy + 4) if portrait else (cx - 33 - 90, cy - NODE_H / 2 - 44, cx - 33 + 90, cy - NODE_H / 2))
    vertical = [(p[0], min(p[1], q[1]), max(p[1], q[1]), id(keep)) for _, keep in drawn for p, q in zip(keep, keep[1:]) if abs(p[0] - q[0]) < 0.1]
    horizontal = [(p[1], min(p[0], q[0]), max(p[0], q[0]), id(keep)) for _, keep in drawn for p, q in zip(keep, keep[1:]) if abs(p[1] - q[1]) < 0.1]

    def cost(box, own):
        x1, y1, x2, y2 = box
        c = 100 * sum(1 for b in boxes if x1 < b[2] and b[0] < x2 and y1 < b[3] and b[1] < y2)
        c += 30 * sum(1 for x, lo, hi, owner in vertical if x1 < x < x2 and lo < y2 and y1 < hi)
        c += 30 * sum(1 for y, lo, hi, owner in horizontal if owner != own and y1 < y < y2 and lo < x2 and x1 < hi)
        if x1 < 4 or x2 > width - 4 or y1 < TOP - 14 or y2 > height - 14:
            c += 300
        return c
    undecided = 0
    for e, keep in sorted(drawn, key=lambda ek: -len(ek[0].get("label", ""))):
        if not e.get("label"):
            continue
        best = None
        runs = sorted(((abs(q[0] - p[0]) + abs(q[1] - p[1]), p, q) for p, q in zip(keep, keep[1:])), key=lambda s: -s[0])
        for rank_, (length, p, q) in enumerate(runs):
            flat = abs(p[1] - q[1]) < 0.1
            for wrap_w in ((max(length - 8, 100), 150, 100) if flat else (150, 100)):
                lines = wrap(e["label"], wrap_w, 11.5)
                w, h = max(len(s) for s in lines) * 6.3 + 10, 15 * len(lines) + 2
                for f in ((0.5, 0.35, 0.65, 0.2, 0.8) if flat else (0.5, 0.4, 0.6, 0.3, 0.7, 0.2, 0.8, 0.1, 0.9)):
                    for sgn in (-1, 1):
                        if flat:
                            lx, ly = p[0] + (q[0] - p[0]) * f, p[1] + sgn * (h / 2 + 3)
                        else:
                            lx, ly = p[0] + sgn * (w / 2 + 5), p[1] + (q[1] - p[1]) * f
                        c = cost((lx - w / 2, ly - h / 2, lx + w / 2, ly + h / 2), id(keep)) + 2 * rank_ + (0 if f == 0.5 else 1) + (len(lines) - 1) * 3
                        if best is None or c < best[0]:
                            best = (c, lx, ly, lines, w, h)
        c, lx, ly, lines, w, h = best
        undecided += c >= 30
        labels.append((lx, ly, lines, "middle", c >= 30))
        boxes.append((lx - w / 2, ly - h / 2, lx + w / 2, ly + h / 2))
    if undecided:
        sys.stderr.write("warning: %d label(s) could not be placed clear of everything; shorten the labels or split the diagram\n" % undecided)
    for t in loops:                                    # a transition from a state to itself: a loop above the state
        cx, cy = col_x(gp[t["from"]][0]), gy(gp[t["from"]][1])
        top = cy - NODE_H / 2
        if portrait:                                   # the loop sits on the top right corner, clear of the line coming in from above
            right = cx + NODE_W / 2
            out.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (right - 26, top, right - 26, top - 28, right + 30, top - 22, right, cy - 6, LINE))
            labels.append((right + 16, top - 12, wrap(t.get("label", ""), 150, 11.5), "start", False))
            continue
        out.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                   % (cx - 52, top, cx - 60, top - 30, cx - 6, top - 30, cx - 14, top, LINE))
        labels.append((cx - 33, top - 31, wrap(t.get("label", ""), 170, 11.5), "middle", False))
    for n in nodes:
        i = n["id"]
        cx, cy = col_x(gp[i][0]), gy(gp[i][1])
        exc = n.get("exception")
        fill, stroke, ink = (XFILL, XSTROKE, XINK) if exc else (EFILL, ESTROKE, EINK) if n.get("final") else (FILL, STROKE, AINK)
        out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="1.5"%s/>'
                   % (cx - NODE_W / 2, cy - NODE_H / 2, NODE_W, NODE_H, fill, stroke, ' stroke-dasharray="5 3"' if exc else ""))
        name = wrap(n.get("name", i), NODE_W - 18)
        size = 13
        if len(name) > 2:                              # a long name gets smaller type on three lines; longer than that is refused, never cut
            name, size = wrap(n.get("name", i), NODE_W - 12, 11), 11
        if len(name) > 3:
            sys.exit("state '%s': the name is too long to fit (about 55 characters at most); shorten it" % i)
        out.append(text_block(cx, cy, name, size, 600, ink))
        if i == initial and portrait:                  # start dot, just above the first state
            y = cy - NODE_H / 2
            out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/><path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (cx, y - 44, INK, cx, y - 36, y, LINE))
        elif i == initial:                             # start dot, just before the first state
            x = cx - NODE_W / 2
            out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/><path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (x - 44, cy, INK, x - 36, cy, x, LINE))
        if n.get("final") and portrait:                # end marker, just below a final state
            y = cy + NODE_H / 2
            out.append('<path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>' % (cx, y, y + 30, LINE))
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>'
                       % (cx, y + 41, INK, cx, y + 41, INK))
        elif n.get("final"):                           # end marker, just after a final state
            x = cx + NODE_W / 2
            out.append('<path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>' % (x, cy, x + 30, LINE))
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>'
                       % (x + 41, cy, INK, x + 41, cy, INK))
    for lx, ly, lines, anchor, backed in labels:
        w = max(len(s) for s in lines) * 6.3 + 10
        h = 15 * len(lines) + 2
        bx = lx - w / 2 if anchor == "middle" else lx - 4
        # every label is a small chip, so that it reads as a label and stays legible where it has to sit on a line
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="#FFFFFF" fill-opacity="0.88"/>' % (bx - 2, ly - h / 2 - 1, w + 4, h + 2))
        out.append(text_block(lx, ly, lines, 11.5, 500, INK, anchor) if anchor == "middle" else
                   "".join('<text x="%.1f" y="%.1f" font-size="11.5" font-weight="500" fill="%s" dominant-baseline="central">%s</text>'
                           % (lx, ly - 7.5 * (len(lines) - 1) + 15 * k, INK, escape(s)) for k, s in enumerate(lines)))
    if spec.get("mark"):                              # opt-in: "mark": true in the description
        out.append('<text x="%d" y="%d" font-size="10" font-weight="600" letter-spacing="0.6" fill="#94A3B8" fill-opacity="0.75" text-anchor="end">xnm</text>' % (width - PAD, height - 9))
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        svg = draw(json.load(fh))
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(svg)
    print("wrote", sys.argv[2])
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
