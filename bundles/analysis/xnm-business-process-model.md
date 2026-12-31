# xnm-business-process-model

> Model a business process as a UML activity diagram with swimlanes or in BPMN, as a picture, a web page or editable layers in Figma. Use to understand or redesign how work flows across people and systems, to find the gaps between today and the goal, or to start from events. Not for: one customer's experience over time with emotions and touchpoints (xnm-journey-map-service-blueprint), messages exchanged between systems (xnm-sequence-model) or the screens of one user task (xnm-interaction-flow-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Business Process Model

Use when the question is how work gets done: which roles and systems take part, what each does, where it is handed over, where it waits and where it goes wrong. The result is one activity diagram with swimlanes per process, a step table, and findings.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-business-process-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- A description of the process from any source: interview notes, a procedure document, tickets, a walkthrough by someone who does the work.
- Which version is wanted: **as-is** (what happens today, including workarounds) or **to-be** (the proposed process). Never mix them in one diagram.
- Where the process starts (the trigger) and where it ends (the result that matters to the business).

## Method
1. **Name the process** with a verb and an object ("Refund an order") and fix its trigger and its end results, including the unsuccessful ones.
2. **List the participants**: roles, not people's names; systems that act by themselves count as participants. Each becomes a lane.
3. **Write the steps** in a table before drawing. One row is one action by one participant: verb + object, at the same level of detail throughout. If a step needs "and", it is two steps.
4. **Add the control flow**:
   - decision: a question with named outcomes; every outcome leads somewhere;
   - parallel work: a fork where work splits and a join where it comes together again;
   - exceptions: what happens when a step fails or an outcome is "no"; they are part of the process, not noise;
   - loops: where work goes back, and what stops the loop;
   - what nobody decides: no answer comes, somebody cancels or changes it midway, there are several at once. Read `references/beyond-the-happy-path.md` and ask it of each step that waits, commits or handles more than one;
   - messages, deadlines or changes of data drive the process, or BPMN is asked for: `references/events-and-bpmn.md`, with the symbols the script draws.
5. **Record what the diagram cannot show**, in the step table: the input and output of each step, the system used, the rule applied (`xnm-business-rules-decision-model`), and for an as-is process the time taken and the waiting time where known. Use only figures the source gives; otherwise leave the cell empty and list the question.
6. **Analyse** an as-is process: count the handovers between lanes, find the waits, the rework loops, the steps done twice, the decisions made late, the steps with no owner. For a to-be process, say for each change which finding it answers. Today and the goal both there, or "what is missing": `references/gap-analysis.md`.
7. **Draw** (below), look at the result, and correct it. The script also walks every way through the process and prints lines with `flow:`: repair what is stuck, runs twice, has no way out, is cut off or never reached, or say why it is meant.
8. **Confirm** with someone who does the work. An as-is model built from documents alone is marked `Unconfirmed`.

## Drawing the diagram
Read `references/diagram-style.md` first: it holds the rules every diagram in this plugin follows.

**Where it goes.** What the user names; else a web page where somebody will read it, a picture for a document. All come from one file and one layout:

| Wanted | Command | Result |
|---|---|---|
| Web page | `python scripts/swimlane.py process.json process.html` | One file: the diagram, and the steps as a table. Pointing at a step shows only its lines |
| Picture | `… process.svg` | For a document, a slide or a report (`report.md` in the references of `xnm-presentation-website`) |
| Figma | `… process.js` | Code that builds the diagram in a design file: see below |

**Where code can run**, write the process as JSON and draw it with `scripts/swimlane.py`. By default it draws a portrait diagram that fits a tall page or a phone screen: the lanes are columns, time runs from top to bottom, and the lines are routed at right angles around the steps. Add `"orientation": "landscape"` for lanes as rows, when the user asks for it or for a slide:
```json
{
  "title": "Refund an order",
  "subtitle": "To-be · v0.2 · 2026-01-15",
  "lanes": ["Customer", "Support agent", "Finance system"],
  "nodes": [
    {"id": "start", "type": "start", "lane": "Customer"},
    {"id": "a1", "type": "action", "lane": "Customer", "label": "Request a refund"},
    {"id": "a2", "type": "action", "lane": "Support agent", "label": "Check the order"},
    {"id": "d1", "type": "decision", "lane": "Support agent", "label": "Within 30 days?"},
    {"id": "x1", "type": "action", "lane": "Support agent", "label": "Explain the refusal", "exception": true},
    {"id": "a3", "type": "action", "lane": "Finance system", "label": "Create the refund"},
    {"id": "a4", "type": "action", "lane": "Customer", "label": "Receive the outcome"},
    {"id": "end", "type": "end", "lane": "Customer"}
  ],
  "edges": [
    {"from": "start", "to": "a1"}, {"from": "a1", "to": "a2"}, {"from": "a2", "to": "d1"},
    {"from": "d1", "to": "a3", "label": "Yes"}, {"from": "d1", "to": "x1", "label": "No"},
    {"from": "a3", "to": "a4"}, {"from": "x1", "to": "a4"}, {"from": "a4", "to": "end"}
  ]
}
```
Node types: `start`, `end`, `action`, `decision`, `fork`, `join` (for BPMN also `event`, `gateway`: `references/events-and-bpmn.md`); `"exception": true` marks an exception step; `"object": true` on an action node draws a data object, the thing the steps work on, named with its status (`Post [Draft]`). The script finds the places of the steps itself, numbers them as they are read and prints the numbers: use them in the step table. For the page, a node can also carry `input`, `output`, `system`, `rule`, `time` and `note`, which become columns; in another language give `lang` and `words`.

Look at the result, as a picture, before delivering: no label cut, every outcome beside its line, reading order top to bottom. A label too long for its shape stops the script with a message: shorten it. It warns when an outcome has no clear place. If a line takes a confusing route, change the order of the lanes so that lanes which exchange most work are neighbours, or split the process in two.

**In Figma.** A link to a file with "draw it there" is a yes for that file; without a link, make a new one and say where it is. Run `process.js` unchanged with the tool that runs code in the file; it needs a connection that writes (`connection.md` in the references of `xnm-figma-production`).
- It adds one frame beside what is there: steps are instances of components with their text as a property, colours are variables, lines and outcomes are named layers. A second diagram on the page uses the same parts.
- Read the answer: numbers of lanes, steps and lines as in the file, `over` empty (texts that do not fit). Then look at a picture of the frame.
- **Lines are drawn and do not follow a step that is moved.** Texts and colours are changed in Figma; for another order or a new step change the JSON and build again beside the old one, which is removed only after a yes. Say this when handing over.
- No connection that writes: deliver the page or the picture, and say that nothing is in Figma.

**Where no code can run**, give the same model as a Mermaid flowchart with one subgraph per lane, using the theme in `references/diagram-style.md`, and say that lanes drawn this way are not aligned as bands.

**Limits per diagram**: at most 4 lanes in portrait (5 in landscape) and about 15 steps. A longer process is drawn as one overview (each step a sub-process) and one diagram per sub-process.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-01 | One start trigger; every path reaches an end; no step is a dead end | C |
| BPM-02 | Every step is in the lane of the participant who does it; no step sits on a line between lanes | M |
| BPM-03 | Every decision is a question, and each outgoing line carries its outcome; the outcomes cover every case | C |
| BPM-04 | Every fork has its join, or the model says why the branches never meet | M |
| BPM-05 | Steps are verb + object, at one level of detail; no step hides a decision ("check and approve") | M |
| BPM-06 | Failure and refusal paths are drawn, not left out | M |
| BPM-07 | Every loop has a condition that ends it | M |
| BPM-08 | As-is and to-be are separate diagrams, each labelled with version and date | M |
| BPM-09 | Times, volumes and rates come from a source; none is estimated without saying so | C |
| BPM-10 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |
| BPM-11 | Every step that waits for somebody or for another system says how long and what happens then, or stands under the open questions | M |
| BPM-12 | It is said who may cancel or change it, up to which step, and what is undone and by whom | M |
| BPM-13 | Where several things or people take part, it is said whether all are needed and what happens when only some succeed | M |

BPM-14 to 18 stand in `gap-analysis.md`, BPM-19 to 23 in `events-and-bpmn.md`; they count only when that page was used.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Step | "Refund handling" | "Check the order", "Create the refund", "Notify the customer": three steps in two lanes |
| Decision | A diamond labelled "Check" with two unlabelled lines | "Within 30 days?" with lines "Yes" and "No", both leading to a step |
| Happy path only | The diagram ends at "Refund paid" | A "Payment rejected" outcome leads back to the agent, with the limit on retries |
| Lanes | Lanes named after people or departments' nicknames | "Customer", "Support agent", "Finance system": roles and systems |
| Analysis | "The process is slow." | "Four handovers; the refund waits for the daily finance batch (source: ops lead). The to-be process removes two handovers by creating the refund at approval." |

## Output
```
# Process model – <process name> – <as-is | to-be> – v<n> – <date>
Trigger: … · End results: … · Participants: … · Confirmed by: <name, date> | Unconfirmed

## Diagram
<the page, the picture, the link to the Figma frame, or the Mermaid source>

## Steps
| # | Lane | Step | Input | Output | System | Rule | Time / wait (source) |

## Findings (as-is) or changes (to-be)
| # | Where (step) | Finding or change | Evidence | Effect |

## Open questions
```
The steps feed `xnm-use-case-model` (each step a system supports is a candidate use case), `xnm-requirements-analysis` and `xnm-abnormal-case-finder`.

---

## File: `references/beyond-the-happy-path.md`

# What a process forgets

Yes, no and "goes wrong" are usually drawn. What is missing is what nobody decides: silence, a change of mind, and more than one of something. Open this page for every to-be process, and for an as-is process where people say "that depends" or "we sort it out by phone".

Go through the steps and ask only what can really happen there and changes who does what. Three cases that matter are better than a full list. **The answer comes from the people who own the process:** a period, a limit or a right that no source gives is an open question, never a number of your own.

## Nobody answers
Ask at every step that waits for a person, another organisation or a system.

| Ask | Then in the model |
|---|---|
| How long is waited, from which moment, in calendar or working days? | A decision "Answer in 2 days?" with both outcomes. The period stands in the step table with its source |
| What happens first: a reminder, somebody else, or the end? How many times? | The loop with what stops it ("Already reminded once?") |
| Who takes over when the person is away or has left? | A step in the lane of the role that takes over |
| Does silence mean yes, no, or nothing? | An outcome of its own. Silence is not drawn as a yes unless a rule says so |
| What is held meanwhile (a room, an amount, a place), and when is it let go? | A step "Release …" on the way out |
| What if the answer comes after the time is over? | A line in the table: accepted, refused, or starts anew |
| A system does not answer: did it do the work or not? | "Outcome known?" before a second try, so that nothing is paid or sent twice |

## Somebody stops or changes it midway
| Ask | Then in the model |
|---|---|
| Who may cancel, and up to which step? | The step after which it is no longer possible is named in the table: the point of no return |
| What has been done by then and must be undone, by whom, in which order? | One step for each thing to be undone: give the money back, release the place, tell the supplier. What cannot be undone is said |
| Who has to hear of it? | A step for each party that has begun to work |
| Something is changed after it was approved: does the approval still hold? | A decision "Still within the approval?"; the no leads back to the approval |
| Is there a cost, and who bears it? | A rule, by `xnm-business-rules-decision-model` |

**Draw it once.** Cancelling is possible at many steps; a line from each of them hides the process. Make it a diagram of its own ("Cancel a booking") with its own start, and say in the step table from which steps it can begin and what each has to undo.

## More than one at a time
| Ask | Then in the model |
|---|---|
| One request holds several things: are they handled together or each for itself? | The step says so: "Check each item". What happens to one item is a diagram of its own if it has more than two steps |
| Several people decide: is the first answer enough, all of them, or a number? What if they disagree? | "All answered?" or "Two approvals?" as a decision, and the outcome when they disagree |
| Some succeed and some fail: does the rest go on, wait, or stop? | An outcome "Some" beside "All" and "None" |
| The same request comes twice, or two people work on one case | A decision "Already open?" near the start; who has the case is written down in a step |
| Is the number known at the start, or can more be added on the way? | Until which step more can be added |

## In the diagram or beside it
- **In the diagram:** what happens often, or costs money, rights, safety or trust when it is forgotten.
- **In the step table or as an open question:** the rest, in one line each.
- More than about 15 steps: take a branch out as a diagram of its own rather than drawing smaller.
- State what was asked and does not apply, in one line. Nobody can see otherwise that it was looked at.

The states an object can be in while it waits or is cancelled belong to `xnm-state-machine-model`; what a person sees on the screen then, to `xnm-abnormal-case-finder`.

## Weak and strong
| Weak | Strong |
|---|---|
| "Wait for approval" | "Ask for approval", then "Answer in 2 days?": yes, on to the decision; no, one reminder; still nothing, the room is released (period: office manager, 12 May) |
| "The order can be cancelled at any time" | Up to "Hand over to the carrier"; before it the payment is returned, after it the order becomes a return |
| "Managers approve" | Both managers approve; if one refuses, the request goes back with the reason |

## Sources
That a deadline that passes, work that fails, somebody who is not available, a signal from outside and a broken rule each need their own answer, planned when the process is designed: [N. Russell, W. van der Aalst, A. ter Hofstede, Workflow Exception Patterns](https://www.vdaalst.com/publications/p325.pdf). Several instances of one step, cancelling a step or the whole case, and the milestone after which something is no longer possible: [the workflow patterns, overview](https://en.wikipedia.org/wiki/Workflow_pattern). The questions and the ways of drawing are this library's own.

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

## File: `references/events-and-bpmn.md`

# Events, and the meaning of BPMN

Read when a process is driven by what happens (messages, deadlines, changes of data) and not only by one step after another, or when BPMN is asked for. How waits, withdrawals and many items at once are handled: `beyond-the-happy-path.md`.

## Working from the events
1. **Collect the events** first, before the steps: facts the business cares about, in the past tense ("payment received", "deadline passed"). A **command** ("pay") can be refused; an **event** has happened and cannot. A wrong one is corrected by a further event, not erased.
2. **Sort them:** message from outside · time (a date, a period, a rhythm) · data reaching a value · broadcast to whoever listens · failure of a step · result of a step.
3. **Write the reaction** as "whenever … [if …], … does …". An event nobody reacts to is noise or a gap. A step that follows from no event and no step is a gap too. Two reactions to one event: does their order matter? Reactions that set each other off need an end.
4. **Which case does it belong to?** Name the fact that joins event and case (order number and not the name). Then: no case fits, several fit, the case is closed.
5. **Four questions for each event from outside:** never, late, twice, in the wrong order. Twice must not pay twice.
6. **Two at the same moment:** the customer cancels while the agent approves. Say which counts, by what (arrival, time of the act), and what the loser is told.
7. **Undoing:** for each effect outside (money, goods, a message sent) who takes it back, and how. Name the point after which it cannot be undone. Undoing is a step of its own that can fail too.
8. **Hold it against the life cycle** (`xnm-state-machine-model`): each event has an answer in each state of the object.

`| Event | Kind | From | Joins the case by | Whenever … then … | Never / late / twice / wrong order | Source |`
What no source settles is "not decided", with who decides.

## BPMN: what each means
Notation does not repair an unclear process: events and rules first. By default draw the activity diagram; take BPMN when asked, or when messages between organisations, deadlines and interruptions are the point.

| The business says | BPMN | Common mistake |
|---|---|---|
| Another organisation, or a party whose steps we do not know | A pool of its own, closed; only messages (dashed) go to it | Departments of one process as pools; a sequence flow across pools; a message flow inside one |
| A role in our process | A lane; it says who, nothing about order | A lane for a system that only stores |
| It starts by a message, at a time, when a value is reached | Message, timer or conditional start | A plain start that hides the trigger |
| Our data decide | Exclusive gateway (one), inclusive (one or more), parallel (all, no condition) | A gateway that does the checking: the task or rule before it finds the answer, the gateway only routes |
| Whatever happens first decides | Event-based gateway, followed directly by the awaited events | An exclusive gateway "Answered?" with nobody there to ask |
| Remind after 3 days, the work goes on | Timer on the edge of the task, not interrupting (dashed) | An interrupting one: the reminder ends the task |
| After 10 days it is over | Timer on the edge, interrupting (solid) | No path after it |
| It cannot be completed | Error on the edge; always interrupts | An error for an ordinary "no": that is an outcome with a gateway |
| Somebody must know, the work may go on | Escalation | An error, which stops it |
| It may happen at any time in this part | Event on the edge of a sub-process, or an event sub-process | The same line drawn from every step |
| Take back what was done | Compensation; reaches only completed steps | Expected to undo the step that has just failed |
| A person does it, a system does it, a table of rules decides it | User task, service task, business rule task (the table: `xnm-business-rules-decision-model`) | One task in which a person and a system act: two tasks |
| Several processes use the same part | Call activity: a process of its own, kept once | Copied into each diagram, or a sub-process, which belongs to one process only |
| Once for each item | Multi-instance, one after another or side by side, with when it is enough | A loop with no count |
| This path is finished | Plain end: other paths go on | A terminate end where others still work: it stops all of them, in this process or sub-process |

**Splits and joins.** Exclusive split and parallel join: waits for ever. Parallel split and exclusive merge: what follows runs twice. An inclusive split needs an inclusive join. One gateway splits or joins, never both.

**Sub-process:** its different ends have names, and the gateway after it has the same ones.

**Naming:** task verb and object; event what has happened; message a noun; end the state reached; gateway for data a question with its answers on the lines; parallel and event-based gateways none.

## Drawing it
`scripts/swimlane.py` draws the symbols in the same file format as the other processes. This is the part that is new:
```json
{
  "title": "Handle a warranty claim",
  "lanes": ["Service desk", "Manufacturer"],
  "outside": ["Manufacturer"],
  "nodes": [
    {"id": "s", "type": "start", "event": "message", "label": "Claim received", "lane": "Service desk"},
    {"id": "a", "type": "action", "label": "Ask the manufacturer", "lane": "Service desk"},
    {"id": "m", "type": "action", "label": "Examine the claim", "lane": "Manufacturer"},
    {"id": "g", "type": "gateway", "gate": "event", "lane": "Service desk"},
    {"id": "e", "type": "event", "event": "message", "label": "Answer received", "lane": "Service desk"},
    {"id": "t", "type": "event", "event": "timer", "label": "Deadline passed", "lane": "Service desk"},
    {"id": "r", "type": "action", "label": "Repair the device", "lane": "Service desk"},
    {"id": "x", "type": "event", "event": "error", "on": "r", "label": "No spare part", "lane": "Service desk"},
    {"id": "o", "type": "action", "label": "Offer a replacement", "exception": true, "lane": "Service desk"},
    {"id": "n", "type": "end", "event": "none", "label": "Claim closed", "lane": "Service desk"}
  ],
  "edges": [
    {"from": "s", "to": "a"}, {"from": "a", "to": "m"}, {"from": "a", "to": "g"}, {"from": "g", "to": "e"},
    {"from": "g", "to": "t"}, {"from": "m", "to": "e"}, {"from": "e", "to": "r"}, {"from": "t", "to": "r"},
    {"from": "r", "to": "n"}, {"from": "x", "to": "o"}, {"from": "o", "to": "n"}
  ]
}
```
- `event`: `message`, `timer`, `error`, `signal`, `escalation`, `condition`, `compensation`, `none`; `"send": true` for one we send. A `start` or `end` takes the same, an end also `terminate`.
- `"on": "<step>"` sets an event on the edge of a step, with one line out; `"goes_on": true` when the step goes on.
- `gate`: `event`, `parallel`, `inclusive`. One way out of several stays a `decision`.
- `outside`: lanes that are pools of their own; lines to and from them become messages. A party whose steps nobody knows gets no lane: name it in the event ("Answer of the bank received").
- Not drawn: the small marks of the task types (say it in `system` or `rule`), sub-processes with events on their edge, event sub-processes, multi-instance. Put them in the step table, and give a sub-process a diagram of its own.

## Walk it with a marker
`swimlane.py` does this for the lines when it draws, and `python scripts/process_check.py process.json` alone: every way, for each organisation by itself, with the choices that lead to a fault. It takes messages to arrive and knows no times, so the worst moment, a message that never comes and two facts that exclude each other stay yours. Where no code runs, by hand: put one marker at the start and move it: split doubles it, join waits for all. Do it for the normal case, each refusal, each deadline, and an event at the worst moment. Sound means: from everywhere the end can be reached, at the end no marker is left behind, and no step is never reached.

The result is a diagram with its tables for people to agree on, not a file that a process engine runs. Say so when somebody means to execute it.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-19 | Every event names what joins it to its case, and what happens when it is missing, late, repeated or out of order, or is listed as not decided | M; C for money, rights or safety |
| BPM-20 | Events that can compete have a stated winner and an answer for the loser | M |
| BPM-21 | Every effect outside has a way back or a named point of no return | M; C for money, rights or safety |
| BPM-22 | Splits and joins match; the walk leaves no marker waiting or behind | C |
| BPM-23 | In BPMN: pools, message flows, interrupting and not interrupting events mean what the table says | M |

**Sources:** OMG, BPMN 2.0.2, for the meaning of the symbols; B. Silver, BPMN Method and Style, for named end states; A. Brandolini, EventStorming, for events and "whenever"; W. van der Aalst for soundness. The wording and the checks are our own.

---

## File: `references/gap-analysis.md`

# From today to tomorrow: gap analysis of a process

Read when an as-is and a to-be process are compared, or when somebody asks what has to change to reach a target.

## Before comparing
- **Comparable:** both models have the same trigger, the same end results, the same kind of case and the same level of detail. Otherwise the differences come from the drawing.
- **True today:** follow a few real cases from start to end, one that went wrong among them. Where the procedure, what people say and the cases differ, all three are noted; the as-is model shows what the cases show.
- **A target:** the result that is to improve, its measure, today's value and the wanted one, and what must not get worse (errors, control, load on another team). No target: it is a list of differences, and the first question is what better means.

## Method
1. **Pair the steps by the result they give,** not by their names. Every step of both models gets one row and one word: keep, change, move (another role), merge, split, automate, remove, add. A step of today without a partner is removed on purpose or was forgotten: say which.
2. **Look for what a removed or moved step carried** besides its work: a check, a second pair of eyes, evidence for an audit, a record another team reads, the only moment somebody noticed an error. It is placed elsewhere, or its loss is accepted by a named owner.
3. **Compare beyond the steps:** results and measures · roles and who may decide · rules · data and its quality · systems · events and waits · exceptions · controls · volume at peak. Skip a line with no difference.
4. **Find the cause before the remedy.** Ask why until you reach something that can be changed, with evidence for each link; where the evidence ends, write "assumed" and how to check it. Several causes may hold at once. Name the kind: rule, role, information, system, skill, capacity, incentive. Test: if only the tool changed, would the gap come back?
5. **Find the constraint.** Faster work in front of the slowest point only makes its queue longer. Say which step limits the whole today, and which would limit it after the change.
6. **Write each gap** so that it can be closed: today, tomorrow, evidence, cause, effect, what closes it, what it depends on, how one sees that it is closed. The remedy may be a rule, a role or training; software is one of several.
7. **Decide: close, close in part, accept.** An accepted gap has an owner and a reason. Rank with `xnm-prioritization`; what other gaps depend on goes first.
8. **The time between.** Not everything changes at once: say which mixed state runs meanwhile, whether it works on its own, and what happens to cases already running (`change-impact.md` of `xnm-requirements-analysis`).

## Reading the figures
- Part **working time** from **waiting time**. Mostly the wait is the larger part, and a faster step then changes little.
- Give the median and a high value (nine of ten cases), not only the average: people complain about the slow tail.
- **Right first time:** the share that passes without going back. For steps in a row the shares multiply: four steps at 90 % leave about 66 %.
- Plausible? Open cases ≈ cases finished per day × days each takes, if the load is steady. Figures far from it have another scope or period.
- Same period, same kind of case, and the source, for both sides. The to-be value is a target or an estimate and is called so.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-14 | As-is and to-be have the same trigger, results, kind of case and level of detail | C |
| BPM-15 | Every step of both models is paired or marked removed or added, on purpose | M |
| BPM-16 | What a removed or moved step controlled or recorded has a new place, or an owner who accepts the loss | C |
| BPM-17 | Every gap has evidence, a cause marked shown or assumed, and a sign that it is closed | M |
| BPM-18 | Remedies answer causes; "a new system" is not the answer to a missing rule or owner | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Gap | "Manual today, automated tomorrow." | "Refunds wait 2 to 3 days for the second signature (12 of 15 cases, March). Cause, shown: the limit for one signature dates from when orders were smaller. Closed by: a new limit, finance lead decides. Seen closed: median wait under 4 hours." |
| Removed step | "Second check dropped." | "The second check also caught wrong account numbers (3 of 15). It moves to the entry of the account." |

## Output
`| # | Today (step) | Tomorrow (step) | Word | Gap | Evidence | Cause (shown / assumed) | Closed by | Depends on | Seen closed when | Decision, owner |`
First the verdict in two sentences: what holds the process back, and which few gaps reach the target. Then the table, controls that moved, the time between, open questions.

---

## File: `scripts/figma_swimlane.js`

// Builds a swimlane diagram in a Figma design file as layers that can be edited: steps are instances of components, colours are variables, texts are text.
// swimlane.py puts the drawing in place of MODEL; run the result with a tool that runs code in the file and may write.
// Adds one new frame beside what is there, and the parts it needs; changes nothing else. Lines are drawn: they do not follow a step that is moved.
const M = /*MODEL*/null, HEX = M.colors, SET = 'Process diagram';
if (figma.editorType !== 'figma') throw new Error('This code is for a design file, not for a board or slides. Nothing was changed.');
const have = (await figma.listAvailableFontsAsync()).filter(f => f.fontName.family === M.font).map(f => f.fontName.style), pick = (...s) => s.find(x => have.includes(x));
const R = pick('Regular', 'Book', 'Roman'), B = pick('Semi Bold', 'SemiBold', 'Bold', 'Medium');
if (!R || !B) throw new Error('The font ' + M.font + ' is not here in regular and bold. Name another in "font". Nothing was changed.');
const reg = {family: M.font, style: R}, bold = {family: M.font, style: B}; await figma.loadFontAsync(reg); await figma.loadFontAsync(bold);
const cols = await figma.variables.getLocalVariableCollectionsAsync(), V = {}, made = [], over = [], name = {};
let col = cols.find(c => c.name === SET); if (!col) col = figma.variables.createVariableCollection(SET);
for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
for (const k in HEX) if (!V[k]) { V[k] = figma.variables.createVariable(k, col, 'COLOR'); V[k].scopes = ['ALL_FILLS', 'STROKE_COLOR']; V[k].setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); }
const C = k => figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[k])}, 'color', V[k]);
const right = figma.currentPage.children.reduce((m, n) => Math.max(m, n.x + n.width), -120) + 120;
const box = (p, title, b, fill, line) => { const f = figma.createFrame(); f.name = title; f.resize(b[2], b[3]); p.appendChild(f); f.x = b[0]; f.y = b[1]; f.fills = fill ? [C(fill)] : []; f.clipsContent = false; if (line) { f.strokes = [C(line)]; f.strokeWeight = 1; } return f; };
const T = (p, s, size, font, c, x, y) => { const t = figma.createText(); t.fontName = font; t.fontSize = size; t.characters = s; t.fills = [C(c)]; t.name = s.slice(0, 40); p.appendChild(t); t.x = x; t.y = y; return t; };
const middle = f => { f.layoutMode = 'VERTICAL'; f.primaryAxisSizingMode = f.counterAxisSizingMode = 'FIXED'; f.primaryAxisAlignItems = f.counterAxisAlignItems = 'CENTER'; };
const words = (f, s, size, c, w) => { const t = T(f, s, size, bold, c, 0, 0); t.textAlignHorizontal = 'CENTER'; t.lineHeight = {unit: 'PERCENT', value: 130}; t.textAutoResize = 'HEIGHT'; t.resize(w, t.height); return t; };

// one component for each kind of shape on this page; a later diagram on the page takes the same ones
let shelf = figma.currentPage.children.find(n => n.type === 'FRAME' && n.name === SET + ' parts'); const PART = {};
if (shelf) for (const c of shelf.children) if (c.type === 'COMPONENT') PART[c.name] = c;
function part(n) {
  const [, , w, h] = n.box, bar = n.kind === 'fork' || n.kind === 'join', diamond = n.type === 'decision', failed = n.kind === 'failure', plain = !n.number && !bar && n.kind !== 'start' && n.kind !== 'end';
  const title = bar ? (w > h ? 'Bar' : 'Bar upright') : (failed && diamond ? 'Failure decision' : n.kind[0].toUpperCase() + n.kind.slice(1)) + (plain ? ' without number' : ''); if (PART[title]) return PART[title];
  if (!shelf) { shelf = figma.createAutoLayout('VERTICAL'); shelf.name = SET + ' parts'; shelf.itemSpacing = 16; shelf.paddingTop = shelf.paddingBottom = shelf.paddingLeft = shelf.paddingRight = 24; shelf.cornerRadius = 12; shelf.fills = [C('paper')]; figma.currentPage.appendChild(shelf); shelf.x = right + M.width + 80; shelf.y = 0; }
  const c = figma.createComponent(); c.name = title; c.resize(w, h); shelf.appendChild(c); PART[title] = c; c.fills = []; c.clipsContent = false;
  if (bar) { c.fills = [C('ink')]; c.cornerRadius = 3; return c; }
  if (n.kind === 'start' || n.kind === 'end') { const ring = (d, fill, line) => { const e = figma.createEllipse(); e.resize(d, d); e.fills = [C(fill)]; if (line) { e.strokes = [C('ink')]; e.strokeWeight = 1.6; } c.appendChild(e); e.x = e.y = (w - d) / 2; e.name = line ? 'Ring' : 'Dot'; }; if (n.kind === 'start') ring(20, 'ink'); else { ring(22, 'paper', true); ring(12, 'ink'); } return c; }
  let on = c; middle(c);
  if (diamond) { on = figma.createVector(); on.name = 'Diamond'; on.vectorPaths = [{windingRule: 'NONZERO', data: `M 0 ${h / 2} L ${w / 2} 0 L ${w} ${h / 2} L ${w / 2} ${h} Z`}]; c.appendChild(on); on.layoutPositioning = 'ABSOLUTE'; on.x = on.y = 0; on.strokeJoin = 'ROUND'; } else c.cornerRadius = n.kind === 'object' ? 3 : 10;
  on.fills = [C(n.kind)]; on.strokes = [C(n.kind + 'line')]; on.strokeWeight = 1.5; if (failed) on.dashPattern = [5, 3];
  const own = (t, k) => { t.name = k; t.componentPropertyReferences = {characters: c.addComponentProperty(k, 'TEXT', k === 'Number' ? '1' : k)}; };
  own(words(c, 'Label', diamond ? 12 : 13, n.kind + 'ink', diamond ? 104 : w - 40), 'Label');
  if (!plain) { const t = T(c, '1', 11, bold, n.kind + 'ink', 0, 0); t.layoutPositioning = 'ABSOLUTE'; t.x = diamond ? 30 : 9; t.y = diamond ? 3 : 4; own(t, 'Number'); }
  return c;
}

// an event or a gateway of BPMN, drawn as layers of one frame
const sign = (p, s, title) => {
  const pts = [...s.circles.flatMap(c => [[c[0] - c[2], c[1] - c[2]], [c[0] + c[2], c[1] + c[2]]]), ...s.shapes.flatMap(q => q[0])], x0 = Math.min(...pts.map(q => q[0])), y0 = Math.min(...pts.map(q => q[1])), ink = s.red ? 'failureline' : 'ink';
  const f = box(p, title, [x0, y0, Math.max(...pts.map(q => q[0])) - x0, Math.max(...pts.map(q => q[1])) - y0]);
  const rings = () => { for (const [x, y, r, w, dash, full] of s.circles) { const e = figma.createEllipse(); f.appendChild(e); e.resize(2 * r, 2 * r); e.x = x - r - x0; e.y = y - r - y0; e.fills = [C(full ? ink : 'paper')]; e.strokes = [C(ink)]; e.strokeWeight = w; e.strokeAlign = 'CENTER'; if (dash) e.dashPattern = [4, 2.5]; e.name = 'Ring'; } };
  const gate = title.startsWith('Gateway'); if (!gate) rings();
  s.shapes.forEach(([q, closed, full], i) => { const a = Math.min(...q.map(z => z[0])), b = Math.min(...q.map(z => z[1])), v = figma.createVector(); f.appendChild(v); v.vectorPaths = [{windingRule: closed ? 'NONZERO' : 'NONE', data: 'M ' + q.map(z => (z[0] - a) + ' ' + (z[1] - b)).join(' L ') + (closed ? ' Z' : '')}]; v.x = a - x0; v.y = b - y0; v.fills = closed ? [C(full === true ? ink : 'paper')] : []; v.strokes = [C(full === 'paper' ? 'paper' : ink)]; v.strokeWeight = 1.2; v.strokeJoin = 'ROUND'; v.name = 'Mark'; if (gate && !i) rings(); });
  return f;
};

for (const n of M.nodes) name[n.id] = n.label || n.kind;
const root = box(figma.currentPage, M.title || 'Process', [right, 0, M.width, M.height], 'paper'); made.push(root.id);
if (M.title) T(root, M.title, 20, bold, 'ink', 32, 28).name = 'Title'; if (M.subtitle) T(root, M.subtitle, 13, reg, 'muted', 32, 58).name = 'Version';
const pool = box(root, 'Lanes', M.pool, 'lane1', 'edge'); pool.cornerRadius = 12; pool.clipsContent = true;
for (const [i, l] of M.lanes.entries()) {
  const at = b => [b[0] - M.pool[0], b[1] - M.pool[1], b[2], b[3]], f = box(pool, 'Lane: ' + l.name, at(l.box), 'lane' + (l.shade + 1)), h = box(f, 'Name', [0, 0, l.head[2], l.head[3]], l.outside ? 'muted' : 'head'); middle(h);
  const t = words(h, l.name, 13, 'paper', l.head[2] - 24); if (t.height > l.head[3]) over.push(l.name);
  const rule = (p, c) => { p.strokes = [C(c)]; p.strokeTopWeight = p.strokeRightWeight = p.strokeBottomWeight = p.strokeLeftWeight = 0; if (i) p[M.portrait ? 'strokeLeftWeight' : 'strokeTopWeight'] = 1; }; rule(f, 'edge'); rule(h, 'headline');
  if (l.apart) box(root, 'Between two pools', M.portrait ? [l.box[0] - 4, l.box[1], 8, l.box[3]] : [l.box[0], l.box[1] - 4, l.box[2], 8], 'edge');
}
const flow = box(root, 'Lines', [0, 0, M.width, M.height]), steps = box(root, 'Steps', [0, 0, M.width, M.height]), outs = box(root, 'Outcomes', [0, 0, M.width, M.height]);
for (const l of M.lines) {
  const xs = l.points.map(p => p[0]), ys = l.points.map(p => p[1]), x = Math.min(...xs), y = Math.min(...ys), v = figma.createVector(), last = l.points.length - 1; flow.appendChild(v); v.name = name[l.from] + ' → ' + name[l.to];
  await v.setVectorNetworkAsync({vertices: l.points.map((p, i) => ({x: p[0] - x, y: p[1] - y, strokeCap: i === last ? (l.message ? 'ARROW_LINES' : 'ARROW_EQUILATERAL') : 'NONE', cornerRadius: i && i < last ? 10 : 0})), segments: l.points.slice(1).map((p, i) => ({start: i, end: i + 1})), regions: []});
  v.x = x; v.y = y; v.fills = []; v.strokes = [C(l.failure ? 'failureline' : 'line')]; v.strokeWeight = 1.5; if (l.message) { v.dashPattern = [6, 4]; v.name = 'Message: ' + v.name; }
  if (l.label) { const f = box(outs, 'Outcome: ' + l.label, l.at, 'paper', 'edge'); f.cornerRadius = 10; middle(f); f.layoutMode = 'HORIZONTAL'; f.paddingLeft = f.paddingRight = 7; f.primaryAxisSizingMode = 'AUTO'; T(f, l.label, 12, bold, l.failure ? 'failureink' : 'ink', 0, 0); f.x = l.at[0] + (l.at[2] - f.width) / 2; }
}
for (const n of M.nodes) {
  if (n.symbol) { sign(steps, n.symbol, (n.kind === 'gateway' ? 'Gateway' : 'Event') + (n.label ? ': ' + n.label : '')); if (n.words) { const t = T(steps, n.symbol.text.join('\n'), 12, bold, 'ink', n.words[0], n.words[1]); t.name = 'Words: ' + n.label; if (!M.portrait) { t.textAlignHorizontal = 'CENTER'; t.x = n.box[0] + n.box[2] / 2 - t.width / 2; } } continue; }
  const c = part(n), i = c.createInstance(); steps.appendChild(i); i.x = n.box[0]; i.y = n.box[1]; i.name = n.label || n.kind;
  const own = {}; for (const k of Object.keys(c.componentPropertyDefinitions)) own[k] = k.startsWith('Number') ? String(n.number) : n.label; if (Object.keys(own).length) i.setProperties(own);
  const t = i.findOne(x => x.type === 'TEXT' && x.name === 'Label'); if (t) { if (n.size === 11) t.fontSize = 11; if (t.height > n.box[3] * (n.type === 'decision' ? 0.6 : 0.95)) over.push(n.label); }
}
for (const s of M.attached) sign(steps, s, 'Event on the edge: ' + s.label);
if (M.mark) T(root, 'xnm', 11, bold, 'muted', M.width - 54, M.height - 24);
return {id: root.id, name: root.name, size: [M.width, M.height], lanes: pool.children.length, steps: M.nodes.length, lines: flow.children.length, outcomes: outs.children.length, parts: shelf ? shelf.id : null, made, over};

---

## File: `scripts/process_check.py`

```python
#!/usr/bin/env python3
"""Walk a process through every way it can go and say where it goes wrong.

Usage:  python process_check.py process.json        the same file that swimlane.py draws; swimlane.py calls this by itself

Finds:  stuck      a join waits for a line that cannot come any more
        twice      a step can run twice at the same time for one case, since two lines that are both alive meet without a join
        no way out a loop that nothing leaves
        cut off    the process ends while another line is still at work
        never      a step that no way leads to
        dead end   a step that is no end and that no line leaves

Reading of the file: a step with several lines in runs for each of them; one with several lines out starts them all. A decision and
an event-based gateway take one line, an inclusive gateway one or more. A fork starts all lines, a join and a parallel gateway wait for all.
"end" without "event", and "terminate", stop everything; an end with another "event" ends only its own line.
Each organisation is walked for itself. Messages are taken to arrive, and any outcome to be possible after any other: a
finding that facts outside the file rule out is no error, but the facts belong into the model.

Exit: 0 nothing found, 1 something found, 2 the file cannot be read or has too many ways to walk them all.
"""
import itertools
import json
import sys
from collections import deque

LIMIT = 40000                                         # situations looked at for each organisation


def graph(spec):
    """Nodes by id, the lines of the flow [from, to, label, event on the edge], and who is reached by a message."""
    nodes = {n["id"]: n for n in spec["nodes"]}
    lines = [(e["from"], e["to"], e.get("label", ""), e.get("attached")) for e in spec["edges"] if not e.get("message")]
    told = {e["to"] for e in spec["edges"] if e.get("message")}
    for i, n in nodes.items():                        # a data object beside the flow carries no work
        if n.get("object"):
            ins, outs = [l for l in lines if l[1] == i], [l for l in lines if l[0] == i]
            if all(any(m[0] == l[0] and m[1] != i for m in lines) for l in ins) and all(any(m[1] == l[1] and m[0] != i for m in lines) for l in outs):
                lines = [l for l in lines if i not in l[:2]]
    linked = {i for l in lines for i in l[:2]}
    return {i: n for i, n in nodes.items() if not n.get("object") or i in linked}, lines, told


def walk(nodes, lines, told, outside):
    """Findings [kind, text] for one organisation. A situation is the set of lines on which work is waiting to go on."""
    found, kind = [], {i: n.get("type", "action") for i, n in nodes.items()}
    name = lambda i: "'%s'" % nodes[i]["label"] if nodes[i].get("label") else "%s %s" % (nodes[i].get("gate", "") + " gateway" if kind[i] == "gateway" else kind[i], i)
    names = lambda ids: ", ".join(name(i) for i in nodes if i in ids)
    into, out = {i: [] for i in nodes}, {i: [] for i in nodes}
    for k, l in enumerate(lines):
        out[l[0]].append(k)
        into[l[1]].append(k)
    undo = [k for k, l in enumerate(lines) if l[3] and l[3]["event"] == "compensation"]      # runs only later, when something is taken back
    waits = {i for i in nodes if kind[i] == "join" or (kind[i] == "gateway" and nodes[i]["gate"] == "parallel")}
    some = {i for i in nodes if kind[i] == "gateway" and nodes[i]["gate"] == "inclusive"}
    stops = {i for i in nodes if kind[i] == "end" and nodes[i].get("event", "terminate") == "terminate"}

    for i in nodes:
        if kind[i] != "end" and not out[i] and not outside and not (into[i] and all(k in undo for k in into[i])):
            found.append(("dead end", "no line leaves %s, and it is no end" % name(i)))
    begin = [i for i in nodes if kind[i] == "start"]
    if not outside and not begin:
        found.append(("never", "the process has no start"))
    for i in nodes:
        if kind[i] != "start" and not into[i] and (i in told or not begin):
            begin.append(i)
            if not outside and i in told:
                found.append(("never", "only a message leads to %s: no line of our own process goes there, so nothing waits for the message" % name(i)))
    near, todo = set(begin) | {lines[k][1] for k in undo}, deque(begin + [lines[k][1] for k in undo])
    while todo:
        for k in out[todo.popleft()]:
            if lines[k][1] not in near:
                near.add(lines[k][1])
                todo.append(lines[k][1])
    if set(nodes) - near:
        found.append(("never", "no way leads to %s" % names(set(nodes) - near)))

    def ahead(k, gate):
        """The lines that work on line k can still come to without passing the gate."""
        seen, todo = {k}, [k]
        while todo:
            to = lines[todo.pop()][1]
            for m in out[to] if to != gate else ():
                if m not in seen:
                    seen.add(m)
                    todo.append(m)
        return seen
    reach = {(k, g): ahead(k, g) for g in some if len(into[g]) > 1 for k in range(len(lines))}

    def leave(i):
        """The sets of lines on which work goes on after i, each with the choice that was made."""
        flow = [k for k in out[i] if not lines[k][3]]
        said = lambda k: lines[k][2] or name(lines[k][1])
        if kind[i] == "decision" or (kind[i] == "gateway" and nodes[i]["gate"] == "event"):
            return [((k,), "%s: %s" % (name(i), said(k)) if len(flow) > 1 else "") for k in flow] or [((), "")]
        if i in some and len(flow) > 1:
            return [(ks, "%s: %s" % (name(i), " and ".join(map(said, ks)))) for n in range(1, len(flow) + 1) for ks in itertools.combinations(flow, n)]
        ways = [(tuple(flow), "")]
        for k in out[i]:
            if lines[k][3] and k not in undo:
                add = lines[k][3].get("goes_on")
                ways += [(ks + (k,), (said_ + "; " if said_ else "") + "%s: %s" % (name(i), lines[k][2])) for ks, said_ in list(ways) if ks == tuple(flow) or add] if add else [((k,), "%s: %s" % (name(i), lines[k][2]))]
        return ways

    def fires(state, i):
        """The lines that i takes its work from, one set for each way it can run now."""
        here = [k for k in into[i] if k in state]
        if i in waits:
            return [here] if here and len(here) == len(into[i]) else []
        if i in some and len(into[i]) > 1:
            empty = [k for k in into[i] if k not in state]
            late = here and any(f in reach[k, i] and not any(h in reach[k, i] for h in here) for f in empty for k in state if k not in into[i])
            return [here] if here and not late else []
        return [[k] for k in here]

    ran, twice, stuck, cut = set(begin), {}, {}, {}
    seen, back, after, done, queue, whole = {}, {}, {}, set(), deque(), True

    def meet(new, before, choice):
        """Take note of a new situation."""
        if new not in seen:
            seen[new] = (before, choice)
            queue.append(new)
        if before is not None:
            back.setdefault(new, set()).add(before)
            after.setdefault(before, set()).add(new)

    def told_by(state, last=""):
        """The choices that led to a situation."""
        said = [last] if last else []
        while state is not None:
            state, choice = seen[state]
            if choice:
                said.append(choice)
        return " (when %s)" % "; ".join(reversed(said)) if said else ""

    def go(state, i, taken):
        for ks, choice in leave(i):
            rest = state - set(taken)
            for k in ks:
                to = lines[k][1]
                both = [m for m in ([k] if to in waits or (to in some and len(into[to]) > 1) else into[to]) if m in rest or (m != k and m in ks)]
                if both and kind[to] != "end" and to not in twice:
                    twice[to] = "%s can run twice for one case: lines from %s are alive at the same time and meet without a join%s" % (
                        name(to), " and ".join(sorted({name(lines[m][0]) for m in both + [k]})), told_by(state if state in seen else None, choice))
                    if both == [k]:
                        twice[to] = "%s gets the line from %s twice for one case%s" % (name(to), name(lines[k][0]), told_by(state if state in seen else None, choice))
            new = set(rest | set(ks))
            for to in {lines[k][1] for k in ks}:      # go on as if it ran once: what follows from the first fault is not a second one
                if to not in waits and to not in some and kind[to] != "end":
                    alive = [k for k in into[to] if k in new]
                    new -= set(alive[1:])
            yield frozenset(new), choice

    empty = frozenset()
    for i in begin:
        for new, choice in go(empty, i, []):
            meet(new, None, choice)
    for k in undo:
        meet(frozenset([k]), None, "")
    while queue:
        if len(seen) > LIMIT:
            whole = False
            break
        state = queue.popleft()
        moved = False
        for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
            for taken in fires(state, i):
                moved = True
                ran.add(i)
                if i in stops:
                    rest = state - set(taken)
                    if rest and i not in cut:
                        cut[i] = "%s ends everything while work is still under way before %s%s" % (name(i), names({lines[k][1] for k in rest}), told_by(state))
                    meet(empty, state, "")
                else:
                    for new, choice in go(state, i, taken):
                        meet(new, state, choice)
        if not state:
            done.add(state)
        elif not moved:
            done.add(state)                           # reported here, so it does not count as a loop as well
            for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
                if i not in stuck:
                    come, gone = [lines[k][0] for k in into[i] if k in state], [lines[k][0] for k in into[i] if k not in state]
                    stuck[i] = "%s waits for ever: the line from %s has come, the one from %s cannot come any more%s" % (name(i), " and ".join(map(name, come)), " and ".join(map(name, gone)), told_by(state))
    found += [("twice", t) for t in twice.values()] + [("stuck", t) for t in stuck.values()]
    for i, t in cut.items():
        found.append(("cut off", t + (". This may only follow from the step that runs twice: repair that and look again" if twice else ". Join the lines first, or give the end \"event\": \"none\" if the others go on" if "event" not in nodes[i] else ". Say in the model that this is meant")))
    if whole:
        ends, todo = set(done), list(done)            # from where an end can be reached
        while todo:
            for s in back.get(todo.pop(), ()):
                if s not in ends:
                    ends.add(s)
                    todo.append(s)
        lost = [s for s in seen if s not in ends]
        while lost:                                   # follow one to the loop that it stays in
            here, todo = {lost[0]}, [lost[0]]
            while todo:
                for s in after.get(todo.pop(), ()):
                    if s not in here:
                        here.add(s)
                        todo.append(s)
            loop = {lines[k][1] for s in here for k in s} - {i for i in waits if i in stuck}
            found.append(("no way out", "once there, nothing leaves the loop of %s%s" % (names(loop), told_by(lost[0]))))
            lost = [s for s in lost if s not in here and not (after.get(s, set()) & here) and not {lines[k][1] for k in s} & loop]
        idle = near - ran
        if idle:
            found.append(("never", "%s cannot run in any case%s" % (names(idle), ": it follows from what is said above" if stuck else "")))
    return found, whole


def check(spec):
    """All findings for a file that swimlane.prepare has read, and whether every way was walked."""
    nodes, lines, told = graph(spec)
    apart = spec.get("outside", [])
    found, whole = [], True
    for pool in [None] + list(apart):
        part = {i: n for i, n in nodes.items() if (n["lane"] == pool if pool else n["lane"] not in apart)}
        if part:
            f, w = walk(part, [l for l in lines if l[0] in part and l[1] in part], told, pool is not None)
            found += f
            whole = whole and w
    return found, whole


def report(spec):
    """The lines to print."""
    found, whole = check(spec)
    out = ["flow: %s: %s" % f for f in found]
    if not whole:
        out.append("flow: not all ways were walked, there are too many; split the process and check the parts")
    return out or ["flow: every way was walked: nothing stuck, doubled, endless, cut off or never reached"]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    from swimlane import prepare
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            process = json.load(fh)
        ids = [n["id"] for n in process["nodes"]]
        wrong = [i for e in process["edges"] for i in (e["from"], e["to"]) if i not in ids] + [i for i in ids if ids.count(i) > 1]
        if wrong:
            raise ValueError("a line names a node that does not exist, or two nodes share a name: %s" % ", ".join(sorted(set(wrong))))
        process = prepare(process)
        result = report(process)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("cannot read the process: %r" % error)
        sys.exit(2)
    except SystemExit as error:
        print(error)
        sys.exit(2)
    print("\n".join(result))
    sys.exit(2 if "not all ways" in result[-1] else 0 if "every way was walked" in result[0] else 1)
```

---

## File: `scripts/swimlane.py`

```python
#!/usr/bin/env python3
"""Draw a swimlane activity diagram from a small JSON description: as a picture, as a web page, or as layers in a Figma design file.

Usage:  python swimlane.py process.json process.svg       a picture
        python swimlane.py process.json process.html      a page: the diagram with its steps as a table, one file, nothing loaded from outside
        python swimlane.py process.json process.js        code that builds the diagram in a Figma design file: run it with the tool that
                                                          runs code in the file
All three come from the same layout.

The JSON file:
{
  "title": "Refund an order",
  "subtitle": "To-be · v0.2 · 2026-01-15",            (optional)
  "lanes": ["Customer", "Support agent", "Finance system"],
  "nodes": [
    {"id": "start", "type": "start",    "lane": "Customer"},
    {"id": "a1",    "type": "action",   "lane": "Customer", "label": "Request a refund"},
    {"id": "d1",    "type": "decision", "lane": "Support agent", "label": "Within 30 days?"},
    {"id": "x1",    "type": "action",   "lane": "Support agent", "label": "Explain the refusal", "exception": true},
    {"id": "end",   "type": "end",      "lane": "Customer"}
  ],
  "edges": [{"from": "start", "to": "a1"}, {"from": "d1", "to": "x1", "label": "No"}]
}
Node types: start, end, action, decision, fork, join. "exception": true draws a node as an exception path
(dashed red outline as well as colour, so that it does not depend on colour alone). "object": true on an action node draws it as a
data object (green, square corners, bold): the thing the steps work on, with its status in brackets, such as "Post [Draft]".
Steps and decisions, not objects, are numbered as they are read, from the start on; the script prints the numbers for the step table.
"numbers": false leaves them out.
For the page a node can also carry "input", "output", "system", "rule", "time", "note": they become columns of the table.
"words" replaces the fixed words of the page (see WORDS), "lang" names its language, "font" another typeface.
BPMN, on top of the types above (decision is the exclusive gateway):
  {"type": "event", "event": "timer", "label": "3 days over"}    in the flow: message, timer, error, signal, escalation, condition,
      compensation or none; "send": true for one that is sent and not awaited. start and end take "event" and "label" too, end also "terminate"
  {"type": "gateway", "gate": "event"}                           parallel, event or inclusive
  {"type": "event", "event": "timer", "label": "10 days over", "on": "a2"}   on the edge of step a2, with one line of its own that leaves
      there; "goes_on": true when the step is not interrupted
  "outside": ["Manufacturer"] at the top names the lanes that are pools of their own: lines to and from them are message flows
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
A label that does not fit its shape stops the script with a message; text is never cut silently.

Layout: by default the diagram is portrait: lanes are columns and time runs from top to bottom, so that a long process
stays readable on a tall page or a phone screen instead of stretching sideways. Add "orientation": "landscape" for lanes as
rows with time running left to right. Every step stands after the steps that lead to it; within that, places are tried until lines
bend and cross as little as possible. Lines run at right angles around the steps; lines to the same step join.
Only the Python standard library is used.
"""
import heapq
import itertools
import json
import pathlib
import re
import sys
from html import escape

COLORS = {"ink": "#1B2538", "muted": "#5A6678", "line": "#475467", "paper": "#FFFFFF", "head": "#26334A", "headline": "#46556F", "edge": "#D3DAE4",
          "lane1": "#FFFFFF", "lane2": "#F5F7FA", "step": "#EAF2FF", "stepline": "#4A7BD0", "stepink": "#17305C",
          "object": "#E2F5ED", "objectline": "#1F8062", "objectink": "#0F4A39", "decision": "#FFF2D9", "decisionline": "#B7751A", "decisionink": "#573706",
          "failure": "#FDECEB", "failureline": "#C5352B", "failureink": "#7F1D1D"}
C = COLORS
WORDS = {"steps": "Steps", "no": "No.", "who": "Who", "step": "Step", "next": "Then", "end": "End", "input": "Input", "output": "Output", "system": "System",
         "rule": "Rule", "time": "Time or wait", "note": "Note", "hint": "Point at a step to follow its lines; select it to go to its row."}
DETAILS = ("input", "output", "system", "rule", "time", "note")
EVENTS = ("message", "timer", "error", "signal", "escalation", "condition", "compensation", "none")
GATES = ("parallel", "event", "inclusive")
RING, GATE = 16, 22                                   # half the size of an event and of a gateway
NODE_W, NODE_H, DEC_W, DEC_H = 168, 56, 164, 88
PAD, HEAD, SIDE = 32, 44, 132                         # margin of the picture; the lane names as a row on top, or as a column on the left
GAP, TRACK, EDGE = 48, 16, 28                         # between two steps; between two lines side by side; between a step and the rim
LABEL_H = 20


def stop(text):
    sys.exit(text)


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


def round_one(n):
    """Drawn as a BPMN circle: an event, or a start or end that says which."""
    return n.get("type") == "event" or (n.get("type") in ("start", "end") and "event" in n)


def prepare(spec):
    """Check the BPMN parts. An event on the edge of a step has no place of its own: its line leaves the step, and it sits where the line begins."""
    for n in spec["nodes"]:
        t = n.get("type", "action")
        if t not in ("start", "end", "action", "decision", "fork", "join", "event", "gateway"):
            stop("node %s: there is no type '%s'" % (n["id"], t))
        if t == "gateway" and n.get("gate") not in GATES:
            stop("gateway %s: \"gate\" is one of %s; for one way out of several use a decision" % (n["id"], ", ".join(GATES)))
        if round_one(n) and n.get("event") not in EVENTS + (("terminate",) if t == "end" else ()):
            stop("event %s: \"event\" is one of %s" % (n["id"], ", ".join(EVENTS)))
    on = {n["id"]: n for n in spec["nodes"] if "on" in n}
    host = {n["id"]: n for n in spec["nodes"] if n.get("type", "action") == "action" and not n.get("object")}
    edges = []
    for i, n in on.items():
        if n.get("type") != "event" or n["on"] not in host or not n.get("label"):
            stop("%s: only an event with a label can sit on the edge, and only on a step" % i)
        if n["event"] == "none" or (n["event"] == "error" and n.get("goes_on")):
            stop("%s: %s" % (i, "an error always interrupts the step" if n["event"] == "error" else "an event on the edge needs a kind"))
        if sum(e["from"] == i for e in spec["edges"]) != 1 or any(e["to"] == i for e in spec["edges"]):
            stop("%s: an event on the edge has one line out and none in" % i)
    lane, apart = {n["id"]: n["lane"] for n in spec["nodes"]}, spec.get("outside", [])
    for e in spec["edges"]:
        a, b = lane.get(e["from"]), lane.get(e["to"])
        if a != b and (a in apart or b in apart):
            e = dict(e, message=True)
        edges.append(dict(e, label=on[e["from"]]["label"], attached=on[e["from"]], **{"from": on[e["from"]]["on"]}) if e["from"] in on else e)
    return dict(spec, nodes=[n for n in spec["nodes"] if n["id"] not in on], edges=edges)


def symbol(cx, cy, n, at="flow"):
    """Circles [x, y, radius, line, dashed, filled] and shapes [points, closed, filled] of an event or a gateway."""
    if n.get("type") == "gateway":
        g, r = n["gate"], GATE
        out = {"circles": [], "shapes": [[[[-r, 0], [0, -r], [r, 0], [0, r]], True, False]]}
        if g == "parallel":
            out["shapes"] += [[[[-9, 0], [9, 0]], False, False], [[[0, -9], [0, 9]], False, False]]
        else:
            out["circles"] = [[0, 0, 11 if g == "event" else 9, 1.5 if g == "event" else 2.5, False, False]]
            if g == "event":
                out["shapes"].append([[[0, -6.5], [6.2, -2], [3.8, 5.3], [-3.8, 5.3], [-6.2, -2]], True, False])
    else:
        k, r, dash = n["event"], RING if at != "edge" else 14, bool(n.get("goes_on"))
        end, full = n.get("type") == "end", n.get("type") == "end" or bool(n.get("send"))
        out = {"circles": [[0, 0, r, 3.2 if end else 1.5, dash, False]], "shapes": []}
        if n.get("type") == "event":
            out["circles"].append([0, 0, r - 3, 1.2, dash, False])
        if k == "timer":
            out["circles"].append([0, 0, 7, 1.2, False, False])
        if k == "terminate":
            out["circles"].append([0, 0, 9, 1, False, True])
        out["shapes"] += {
            "message": [[[[-7, -5], [7, -5], [7, 5], [-7, 5]], True, full], [[[-7, -5], [0, 1], [7, -5]], False, "paper" if full else False]],
            "timer": [[[[0, -4.5], [0, 0], [3.5, 1.5]], False, False]],
            "error": [[[[-6, 6], [-3, -6], [2, 0.5], [6, -6], [3, 6], [-2, -0.5]], True, full]],
            "signal": [[[[0, -7], [6.5, 5], [-6.5, 5]], True, full]],
            "escalation": [[[[0, -7], [5.5, 6], [0, 0.5], [-5.5, 6]], True, full]],
            "condition": [[[[-5, -6.5], [5, -6.5], [5, 6.5], [-5, 6.5]], True, False]] + [[[[-3, y], [3, y]], False, False] for y in (-3.5, 0, 3.5)],
            "compensation": [[[[0, -5], [0, 5], [-7, 0]], True, full], [[[7, -5], [7, 5], [0, 0]], True, full]]}.get(k, [])
    move = lambda x, y: [round(cx + x, 1), round(cy + y, 1)]
    return {"id": n["id"], "red": bool(n.get("exception")), "circles": [move(x, y) + rest for x, y, *rest in out["circles"]],
            "shapes": [[[move(*p) for p in points], closed, full] for points, closed, full in out["shapes"]]}


def ranks(nodes, edges):
    """Row of each node: longest path from a source, ignoring edges that go back (loops)."""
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
    into = {e["to"] for e in edges}
    for n in [n for n in nodes if n["id"] not in into] + nodes:       # sources first, then anything a loop hides
        if n["id"] not in state:
            visit(n["id"])
    rank = {n["id"]: 0 for n in nodes}
    for _ in nodes:
        for e in edges:
            if (e["from"], e["to"]) not in back:
                rank[e["to"]] = max(rank[e["to"]], rank[e["from"]] + 1)
    return rank, back


# Everything up to the drawing works on two axes: "along" (time) and "across" (the lanes). Points of the routing grid are
# (across, along): odd numbers are places for steps, even numbers the channels between them. Directions: F forward in time, B back,
# P to a higher lane, M to a lower one.
STEP = {"F": (0, 1), "B": (0, -1), "P": (1, 0), "M": (-1, 0)}
OPPOSITE = {"F": "B", "B": "F", "P": "M", "M": "P"}


def route(size, blocked, used, sides, edge, src, dst, forward, kinds, message=False):
    """The cheapest way from src to dst. Joining a line that goes to the same step is cheap, sharing a way with any other line is dear."""
    a, b = edge
    heap, seen, count = [], {}, itertools.count()
    for d in "FPMB":
        side = 1 if kinds[0] == "decision" else 3
        cost = {"F": 0, "P": side, "M": side, "B": 9}[d] if forward else {"F": 6, "P": 0, "M": 0, "B": 4}[d]
        taken = sides.get((a, d), set())
        if kinds[0] in ("fork", "join"):              # a bar is left on its far side, by all lines
            cost += 0 if d == "F" else 200
        else:
            cost += 200 * (kinds[0] == "event" and d == "P")   # its words stand there
            cost += 60 * ("out" in taken) + 30 * ("in" in taken)
        heapq.heappush(heap, (cost, next(count), src, d, (src,)))
    while heap:
        cost, _, p, d, path = heapq.heappop(heap)
        if p == dst and len(path) > 1:
            return path
        if seen.get((p, d), 1e9) <= cost:
            continue
        seen[(p, d)] = cost
        for nd in ("FBPM" if len(path) > 1 else d):
            if len(path) > 1 and nd == OPPOSITE[d]:
                continue
            q = (p[0] + STEP[nd][0], p[1] + STEP[nd][1])
            if not (0 <= q[0] < size[0] and 0 <= q[1] < size[1]) or (q in blocked and q != dst):
                continue
            add = 1 + (0 if nd == d else 3)
            if q == dst:
                side = OPPOSITE[nd]
                add += {"B": 0, "P": 1, "M": 1, "F": 25}[side] if forward else {"B": 3, "P": 0, "M": 0, "F": 8}[side]
                add += 200 * ((kinds[1] in ("fork", "join") and side != "B") or (kinds[1] == "event" and side == "P")) + 30 * ("out" in sides.get((b, side), ()))
            others = used.get((min(p, q), max(p, q)), ())
            mine = (b, message)
            if mine in others:
                add -= 0.5
            channel = (p[0] % 2 == 0 and p[0] == q[0]) or (p[1] % 2 == 0 and p[1] == q[1])
            last = (p[0] == q[0] == dst[0]) or (p[1] == q[1] == dst[1])      # a message and another line may run in side by side
            add += sum(3 if channel or (last and x[0] == b) else 40 for x in others if x != mine and not (kinds[0] == "fork" and p == src))
            heapq.heappush(heap, (cost + add, next(count), q, nd, path + (q,)))
    return None


class Plan:
    """One way to place the steps, with its lines routed and measured."""

    def __init__(self, spec, col, row, first, n_cols, back, portrait, best=False):
        self.nodes = {n["id"]: n for n in spec["nodes"]}
        self.col, self.row, self.first, self.back, self.portrait = col, row, first, back, portrait
        n_rows = max(row.values()) + 1
        self.size = (2 * n_cols + 1, 2 * n_rows + 1)
        self.at = {i: (2 * col[i] + 1, 2 * row[i] + 1) for i in self.nodes}
        self.ok = self.lay(spec["edges"])
        if self.ok:
            self.measure(best)

    def half(self, i):
        """Half the size of a shape: across, along."""
        t = self.nodes[i].get("type", "action")
        if t == "gateway" or round_one(self.nodes[i]):
            return (GATE, GATE) if t == "gateway" else (RING, RING)
        if t in ("start", "end"):
            return 11, 11
        if t in ("fork", "join"):
            return 60 if self.portrait else 34, 3
        w, h = (DEC_W, DEC_H) if t == "decision" else (NODE_W, NODE_H)
        return (w / 2, h / 2) if self.portrait else (h / 2, w / 2)

    def room(self, i, ax):
        """What a shape takes with its words, along one axis."""
        words = round_one(self.nodes[i]) and self.nodes[i].get("label")
        return max(2 * self.half(i)[ax], (48 if ax else 0) if self.portrait else (max(map(len, wrap(words, 120, 12))) * 6.48 + 14 if ax else 134)) if words else 2 * self.half(i)[ax]

    def lay(self, edges):
        blocked, used, sides, self.paths = set(self.at.values()), {}, {}, []
        near = sorted(edges, key=lambda e: ((e["from"], e["to"]) in self.back, abs(self.at[e["from"]][0] - self.at[e["to"]][0]) + abs(self.at[e["from"]][1] - self.at[e["to"]][1])))
        for e in near:
            a, b = e["from"], e["to"]
            path = route(self.size, blocked, used, sides, (a, b), self.at[a], self.at[b], self.at[b][1] > self.at[a][1], ["event" if round_one(self.nodes[i]) else self.nodes[i].get("type", "action") for i in (a, b)], bool(e.get("message")))
            if path is None:
                return False
            way = lambda p, q: next(d for d, v in STEP.items() if v == (q[0] - p[0], q[1] - p[1]))
            d0, d1 = way(*path[:2]), OPPOSITE[way(*path[-2:])]
            sides.setdefault((a, d0), set()).add("out")
            sides.setdefault((b, d1), set()).add("in")
            for p, q in zip(path, path[1:]):
                used.setdefault((min(p, q), max(p, q)), []).append((b, bool(e.get("message"))))
            turns = [path[0]] + [q for p, q, r in zip(path, path[1:], path[2:]) if (p[0] == q[0]) != (q[0] == r[0])] + [path[-1]]
            self.paths.append({"edge": e, "turns": turns, "sides": (d0, d1)})
        self.sides = sides
        # where a message and another line come in at one side of a step, one of them moves aside
        ends = {}
        for k, p in enumerate(self.paths):
            ends.setdefault((p["edge"]["to"], p["sides"][1]), []).append(k)
        self.aside = set()
        for ks in ends.values():
            kinds = [[k for k in ks if bool(self.paths[k]["edge"].get("message")) == m] for m in (True, False)]
            if all(kinds):
                self.aside.update(next((g for g in kinds if all(len(self.paths[k]["turns"]) > 2 for k in g)), ()))
        return True

    def measure(self, best):
        # lines that share a channel get a track each; those that go to the same step share one
        channels = {}
        for k, p in enumerate(self.paths):
            for n, (a, b) in enumerate(zip(p["turns"], p["turns"][1:])):
                ax = 0 if a[0] == b[0] else 1         # the axis on which this piece stands still
                if a[ax] % 2 == 0:
                    lo, hi = sorted((a[1 - ax], b[1 - ax]))
                    channels.setdefault((ax, a[ax]), []).append([lo, hi, (p["edge"]["to"], bool(p["edge"].get("message"))), [(k, n)]])
        self.track, groups_of = {}, {}
        for key, pieces in channels.items():
            groups = []
            for lo, hi, to, who in sorted(pieces, key=lambda x: x[:3]):
                same = next((g for g in groups if g[2] == to and lo <= g[1] and hi >= g[0]), None)
                if same:
                    same[0], same[1] = min(lo, same[0]), max(hi, same[1])
                    same[3] += who
                else:
                    groups.append([lo, hi, to, list(who)])
            tracks = []
            for g in groups:
                free = next((t for t in tracks if all(g[0] > o[1] or g[1] < o[0] for o in t)), None)
                if free is None:
                    tracks.append(free := [])
                free.append(g)
            groups_of[key] = tracks
        self.tracks = groups_of
        self.place()
        if best:                                      # the order of the tracks decides which lines cross
            for key, tracks in groups_of.items():
                if 1 < len(tracks) <= 5:
                    options = []
                    for order in itertools.permutations(tracks):
                        groups_of[key] = list(order)
                        self.place()
                        options.append((self.cost, len(options), list(order)))
                    groups_of[key] = min(options)[2]
            self.place()

    def place(self):
        tracks = {k: len(t) for k, t in self.tracks.items()}
        self.mid = []
        for ax in (0, 1):
            pos, mid = 0.0, []
            extent = {}
            for i, p in self.at.items():
                extent[p[ax]] = max(extent.get(p[ax], 0), self.room(i, ax))
            decides = {self.at[i][1] for i, n in self.nodes.items() if n.get("type") == "decision"}
            says = {}                                 # the longest words on a line that leaves this row
            for p in self.paths:
                if "attached" in p["edge"] or self.at[p["edge"]["from"]][1] in decides:
                    r = self.at[p["edge"]["from"]][1]
                    says[r] = max(says.get(r, 0), len(p["edge"].get("label", "")))
            for g in range(self.size[ax]):
                if g % 2:
                    s = extent.get(g, 0) if ax else max(extent.get(g, 0), NODE_W if self.portrait else NODE_H)
                else:
                    t = tracks.get((ax, g), 0)
                    s = EDGE + TRACK * t if g in (0, self.size[ax] - 1) else GAP + TRACK * max(0, t - 1)
                    if ax and g - 1 in decides:
                        s += 12 if self.portrait else max(24, says.get(g - 1, 0) * 6.7 + 40 - GAP)
                    elif ax and g - 1 in says:        # an event sits on the edge there, with its words after it
                        s += 24 if self.portrait else says[g - 1] * 6.7 + 56 - GAP
                mid.append((pos, pos + s))
                pos += s
            self.mid.append(mid)
        self.total = (self.mid[0][-1][1], self.mid[1][-1][1])
        self.shift = {}
        for (ax, g), ts in self.tracks.items():
            lane_line = ax == 0 and g // 2 in self.first and 0 < g < self.size[0] - 1
            for n, t in enumerate(ts):                # never on the line between two lanes
                off = (n - (len(ts) - 1) / 2) * TRACK + (TRACK / 2 if lane_line and len(ts) % 2 else 0)
                for group in t:
                    for who in group[3]:
                        self.shift[who] = off
        centre = lambda ax, g: sum(self.mid[ax][g]) / 2
        rows_of = lambda p, ax: centre(ax, p["turns"][-3][ax])
        self.centre = {i: (centre(0, p[0]), centre(1, p[1])) for i, p in self.at.items()}
        for k, p in enumerate(self.paths):
            t, pts = p["turns"], []
            a, b = p["edge"]["from"], p["edge"]["to"]
            still = []
            for n, (u, v) in enumerate(zip(t, t[1:])):
                ax = 0 if u[0] == v[0] else 1
                still.append([ax, centre(ax, u[ax]) + self.shift.get((k, n), 0)])
            # a line in and a line out at the same side of a step stand beside each other
            for n, node, side, part in ((0, a, p["sides"][0], 1), (len(still) - 1, b, p["sides"][1], -1)):
                if len(self.sides[(node, side)]) > 1 and len(still) > 1 and self.nodes[node].get("type", "action") == "action":
                    still[n][1] += part * 12
                if len(still) > 1 and side in "FB" and self.nodes[node].get("type") in ("fork", "join"):
                    other = self.centre[a if node == b else b][0] - self.centre[node][0]
                    still[n][1] += (other > 1) * 36 - (other < -1) * 36 if self.portrait else (other > 1) * 20 - (other < -1) * 20
            slip = 0
            if k in self.aside:                       # towards the side it comes from, so that the two do not cross
                ax, was = still[-1]
                slip = 9 if len(still) < 2 or rows_of(p, ax) >= was else -9
                still[-1][1] += slip
            def end(i, d):
                h, c = self.half(i), self.centre[i]
                if slip and i == b and d == p["sides"][1] and round_one(self.nodes[i]):
                    h = [(RING ** 2 - slip ** 2) ** 0.5] * 2
                return {"F": (1, c[1] + h[1]), "B": (1, c[1] - h[1]), "P": (0, c[0] + h[0]), "M": (0, c[0] - h[0])}[d]
            rows = [end(a, p["sides"][0])] + still + [end(b, p["sides"][1])]
            for u, v in zip(rows, rows[1:]):
                pts.append((u[1], v[1]) if u[0] == 0 else (v[1], u[1]))
            p["points"] = pts
        self.score()

    def score(self):
        segs = [(k, p["edge"]["to"], a, b) for k, p in enumerate(self.paths) for a, b in zip(p["points"], p["points"][1:])]
        cross = 0
        for (k, to, a, b), (m, other, c, d) in itertools.combinations(segs, 2):
            if k == m or to == other or (a[0] == b[0]) == (c[0] == d[0]):
                continue
            if a[0] != b[0]:
                a, b, c, d = c, d, a, b               # a-b stands still across, c-d along
            if min(c[0], d[0]) < a[0] < max(c[0], d[0]) and min(a[1], b[1]) < c[1] < max(a[1], b[1]):
                cross += 1
        bends = sum(len(p["points"]) - 2 for p in self.paths)
        length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for _, _, a, b in segs)
        clash = sum(30 for s in self.sides.values() if len(s) > 1)
        uneven = sum(4 for i, n in self.nodes.items() if n.get("exception") and self.col[i] in self.first and self.col[i] + 1 not in self.first and self.col[i] + 1 < self.size[0] // 2)
        self.crossings = cross
        self.cost = 14 * cross + 4 * bends + length / 60 + clash + uneven + self.total[1] / 40 + self.total[0] / 30


def search(spec, portrait):
    """Start from the earliest row for each step, then move single steps to other places of their lane or later rows while that helps."""
    nodes, edges, lanes = spec["nodes"], spec["edges"], spec["lanes"]
    row, back = ranks(nodes, edges)
    lane = {n["id"]: lanes.index(n["lane"]) for n in nodes}
    ahead = [(e["from"], e["to"]) for e in edges if (e["from"], e["to"]) not in back]
    best = None

    def spread(most):
        """Rows so that no lane has more than `most` steps side by side: what is too many comes later, with all that follows it."""
        r2 = dict(row)
        for _ in range(len(nodes) ** 2):
            for a, b in ahead * 2:
                r2[b] = max(r2[b], r2[a] + 1)
            seen, late = {}, None
            for n in sorted(nodes, key=lambda n: bool(n.get("exception"))):
                key = (lane[n["id"]], r2[n["id"]])
                seen[key] = seen.get(key, 0) + 1
                if seen[key] > most:
                    late = n["id"]
                    break
            if late is None and all(r2[a] < r2[b] for a, b in ahead):
                return r2
            if late:
                r2[late] += 1
        return None

    def plan(col, row, wide, final=False):
        first = [sum(wide[:k]) for k in range(len(wide))]
        return Plan(spec, {i: first[lane[i]] + c for i, c in col.items()}, row, first, sum(wide), back, portrait, final)
    starts = []
    for most in (99, 2, 1):
        rows = spread(most)
        if rows is None:
            continue
        taken = {}
        for n in nodes:
            taken.setdefault((lane[n["id"]], rows[n["id"]]), []).append(n["id"])
        wide = [max([len(v) for (l, _), v in taken.items() if l == k] or [1]) for k in range(len(lanes))]
        if (rows, wide) not in [x[:2] for x in starts]:
            starts.append((rows, wide, {i: v.index(i) for v in taken.values() for i in v}))
    if all(w == 1 for w in starts[-1][1]):            # a second place in the busiest lane, if it saves crossings
        rows, wide, col = starts[-1]
        busy = max(range(len(lanes)), key=lambda k: sum(v == k for v in lane.values()))
        starts.append((rows, [w + (k == busy) for k, w in enumerate(wide)], col))
    for rows, w, col in starts:
        budget, rows, col = 500, dict(rows), dict(col)
        now, moved = plan(col, rows, w), True
        while moved and budget > 0:
            moved = False
            for n in nodes:
                i = n["id"]
                for dc, dr in itertools.product(range(w[lane[i]]), (-1, 0, 1)):
                    c2, r2 = dict(col), dict(rows)
                    c2[i], r2[i] = dc, rows[i] + dr
                    if (dc, dr) == (col[i], 0) or r2[i] < 0:
                        continue
                    other = next((j for j in col if j != i and lane[j] == lane[i] and c2[j] == dc and r2[j] == r2[i]), None)
                    if other:                         # change places
                        c2[other], r2[other] = col[i], rows[i]
                    if any(r2[a] >= r2[b] for a, b in ahead) or set(r2.values()) != set(range(max(r2.values()) + 1)):
                        continue
                    budget -= 1
                    new = plan(c2, r2, w)
                    if new.ok and (not now.ok or new.cost < now.cost - 0.01):
                        col, rows, now, moved = c2, r2, new, True
        if now.ok:
            done = plan(col, rows, w, True)
            if best is None or done.cost < best.cost:
                best = done
    if best is None:
        stop("no route for the lines; put lanes that exchange work next to each other, or split the process")
    return best


def layout(spec):
    """The finished drawing as numbers: lanes, steps, lines with their labels. The three outputs only draw it."""
    spec = prepare(spec)
    outside = spec.get("outside", [])
    for name in outside:
        if name not in spec["lanes"]:
            stop("outside: '%s' is not in lanes" % name)
    lanes, nodes, edges = spec["lanes"], spec["nodes"], spec["edges"]
    ids = {n["id"] for n in nodes}
    for n in nodes:
        if n["lane"] not in lanes:
            stop("node %s: lane '%s' is not in lanes" % (n["id"], n["lane"]))
    for e in edges:
        if e["from"] not in ids or e["to"] not in ids:
            stop("edge %s -> %s names a node that does not exist" % (e["from"], e["to"]))
    portrait = spec.get("orientation", "portrait") != "landscape"
    plan = search(spec, portrait)
    top = PAD + (64 if spec.get("subtitle") else 44 if spec.get("title") else 0)
    x0, y0 = (PAD, top + HEAD) if portrait else (PAD + SIDE, top)
    place = (lambda c, t: (round(x0 + c, 1), round(y0 + t, 1))) if portrait else (lambda c, t: (round(x0 + t, 1), round(y0 + c, 1)))
    right, bottom = place(*plan.total)
    out = {"title": spec.get("title", ""), "subtitle": spec.get("subtitle", ""), "font": spec.get("font", "Inter"), "mark": bool(spec.get("mark")), "width": right + PAD, "height": bottom + PAD,
           "pool": [PAD, top, right - PAD, bottom - top], "portrait": portrait, "lanes": [], "nodes": [], "attached": [], "lines": [], "crossings": plan.crossings}
    edge = [0] + [sum(plan.mid[0][2 * c]) / 2 for c in plan.first[1:]] + [plan.total[0]]
    for k, name in enumerate(lanes):
        a, b = edge[k], edge[k + 1]
        box = [x0 + a, top, b - a, bottom - top] if portrait else [PAD, y0 + a, right - PAD, b - a]
        head = [box[0], top, box[2], HEAD] if portrait else [PAD, box[1], SIDE, box[3]]
        text = wrap(name, head[2] - 24)
        if len(text) > (2 if portrait else 4):
            stop("lane '%s': the name is too long to fit; shorten it" % name)
        out["lanes"].append({"name": name, "text": text, "box": [round(v, 1) for v in box], "head": [round(v, 1) for v in head], "shade": k % 2,
                             "outside": name in outside, "apart": k > 0 and name != lanes[k - 1] and (name in outside or lanes[k - 1] in outside)})
    number = 0
    for n in sorted(nodes, key=lambda n: (round(plan.centre[n["id"]][1]), plan.centre[n["id"]][0])):
        t, i = n.get("type", "action"), n["id"]
        kind = t if t in ("start", "end", "fork", "join") else "failure" if n.get("exception") else "decision" if t == "decision" else "object" if n.get("object") else "step"
        cx, cy = place(*plan.centre[i])
        hc, ht = plan.half(i)
        hw, hh = (hc, ht) if portrait else (ht, hc)
        item = {"id": i, "type": t, "kind": kind, "label": n.get("label", ""), "lane": n["lane"], "box": [round(cx - hw, 1), round(cy - hh, 1), 2 * hw, 2 * hh]}
        if t == "gateway" or round_one(n):
            item["kind"], item["symbol"] = t, symbol(cx, cy, n)
            if item["label"] and t != "gateway":
                text = wrap(item["label"], 84 if portrait else 120, 12)
                if len(text) > 3 or max(map(len, text)) * 6.48 > (96 if portrait else 130):
                    stop("event '%s': the label is too long to fit (3 lines of about 13 characters); shorten it" % i)
                w = max(map(len, text)) * 6.48
                item["words"] = [round(v, 1) for v in ([cx + RING + 6, cy - 8 * len(text), w, 16 * len(text)] if portrait else [cx - w / 2, cy + RING + 5, w, 16 * len(text)])]
                item["symbol"]["text"] = text
        if t in ("action", "decision"):
            number += kind != "object"                # an object is no step
            item["number"] = number if kind != "object" and spec.get("numbers", True) else 0
            size, width, most = (12, 98, 3) if t == "decision" else (13, NODE_W - 44, 2)
            text = wrap(item["label"], width, size)
            if len(text) > most and t == "action":    # a long label gets smaller type; longer than that is refused, never cut
                size, most, text = 11, 3, wrap(item["label"], NODE_W - 40, 11)
            if len(text) > most or max(map(len, text)) * size * 0.54 > width + 24:
                stop("%s '%s': the label is too long to fit (about %d characters at most); shorten it" % ("decision" if t == "decision" else "step", i, 40 if t == "decision" else 60))
            item["text"], item["size"] = text, size
        out["nodes"].append(item)
    failed = {n["id"] for n in out["nodes"] if n["kind"] == "failure"}
    lane_of = {n["id"]: n["lane"] for n in nodes}
    for p in plan.paths:
        e = p["edge"]
        if "attached" in e:
            out["attached"].append(dict(symbol(*place(*p["points"][0]), e["attached"], "edge"), host=e["from"], label=e["label"]))
        a, b = lane_of[e["from"]], lane_of[e["to"]]
        out["lines"].append({"message": bool(e.get("message")), "from": e["from"], "to": e["to"], "label": e.get("label", ""), "failure": e["to"] in failed, "points": [list(place(*q)) for q in p["points"]]})
    labels(out)
    return out


def labels(d):
    """Put each outcome on its own line, near the decision, clear of steps, other lines and other outcomes."""
    hit = lambda a, b, m=0: a[0] < b[0] + b[2] + m and b[0] < a[0] + a[2] + m and a[1] < b[1] + b[3] + m and b[1] < a[1] + a[3] + m
    boxes = [n["box"] for n in d["nodes"]] + [n["words"] for n in d["nodes"] if "words" in n] + [[s["circles"][0][0] - 14, s["circles"][0][1] - 14, 28, 28] for s in d["attached"]]
    segs = [(k, [min(a[0], b[0]), min(a[1], b[1]), abs(a[0] - b[0]), abs(a[1] - b[1])]) for k, l in enumerate(d["lines"]) for a, b in zip(l["points"], l["points"][1:])]
    put = []
    for k, l in enumerate(d["lines"]):
        if not l["label"]:
            continue
        w, spots, gone = len(l["label"]) * 6.7 + 16, [], 0
        pts = l["points"]
        for n, (a, b) in enumerate(zip(pts, pts[1:])):
            long = abs(a[0] - b[0]) + abs(a[1] - b[1])
            need = (w if a[1] == b[1] else LABEL_H) / 2
            s = need + 6
            stop_at = long - need - (12 if n == len(pts) - 2 else 6)
            while s <= stop_at + 0.1:
                f = s / long
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                spots.append((gone + s, [round(x - w / 2, 1), round(y - LABEL_H / 2, 1), round(w, 1), LABEL_H]))
                s += 4
            gone += long + 10
        def bad(b):
            return 100 * sum(hit(b, x, 2) for x in boxes) + 60 * sum(hit(b, x, 4) for x in put) + 20 * sum(m != k and hit(b, s, 2) for m, s in segs)
        if not spots:
            a, b = pts[0], pts[1]
            spots = [(0, [round((a[0] + b[0]) / 2 + 6, 1), round((a[1] + b[1]) / 2 - LABEL_H / 2, 1), round(w, 1), LABEL_H])]
        gone, box = min(spots, key=lambda s: (bad(s[1]) + s[0] / 10, s[0]))
        if bad(box):
            sys.stderr.write("warning: the outcome '%s' of %s has no clear place; look at it\n" % (l["label"], l["from"]))
        l["at"] = box
        put.append(box)


def text_block(x, y, lines, size=13, weight=400, fill="", anchor="middle"):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2 + size * 0.36
    return "".join('<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="%s">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, anchor, escape(t)) for i, t in enumerate(lines))


def bend(points, r=10):
    """A path with rounded corners."""
    d = "M%.1f %.1f" % tuple(points[0])
    for (ax, ay), (bx, by), (cx, cy) in zip(points, points[1:], points[2:]):
        l1, l2 = max(abs(bx - ax) + abs(by - ay), 0.01), max(abs(cx - bx) + abs(cy - by), 0.01)
        q = min(r, l1 / 2, l2 / 2)
        d += "L%.1f %.1fQ%.1f %.1f %.1f %.1f" % (bx - (bx - ax) / l1 * q, by - (by - ay) / l1 * q, bx, by, bx + (cx - bx) / l2 * q, by + (cy - by) / l2 * q)
    return d + "L%.1f %.1f" % tuple(points[-1])


def drawn(s):
    """An event or a gateway as SVG."""
    ink = C["failureline" if s["red"] else "ink"]
    paint = lambda full: C["paper"] if full == "paper" else ink
    circle = lambda c: '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (c[0], c[1], c[2], ink if c[5] else C["paper"], ink, c[3], ' stroke-dasharray="4 2.5"' if c[4] else "")
    shape = lambda p, closed, full: '<path d="M%s%s" fill="%s" stroke="%s" stroke-width="1.2" stroke-linejoin="round"/>' % (
        "L".join("%s %s" % tuple(q) for q in p), "z" if closed else "", (ink if full else C["paper"]) if closed else "none", paint(full))
    parts = [shape(*x) for x in s["shapes"]]
    if s["circles"] and len(s["shapes"]) and len(s["shapes"][0][0]) == 4 and s["shapes"][0][0][0][0] == s["circles"][0][0] - GATE:
        return parts[0] + "".join(map(circle, s["circles"])) + "".join(parts[1:])
    return "".join(map(circle, s["circles"])) + "".join(parts)


def svg(d, on_page=False):
    w, h = d["width"], d["height"]
    font = "%s, 'Helvetica Neue', Arial, sans-serif" % d["font"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s" role="img" aria-label="%s">' % (w, h, w, h, escape(font), escape(d["title"] or "Process")),
           "<defs>%s<clipPath id=\"pool\"><rect x=\"%s\" y=\"%s\" width=\"%s\" height=\"%s\" rx=\"12\"/></clipPath></defs>" % ("".join(
               '<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 .8L10 5L0 9.2z" fill="%s"/></marker>' % (i, c)
               for i, c in (("arrow", C["line"]), ("arrow-failure", C["failureline"]))) + ("" if not any(l["message"] for l in d["lines"]) else
               '<marker id="message-end" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1L9 5L1 9z" fill="%s" stroke="%s"/></marker>'
               '<marker id="message-start" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><circle cx="5" cy="5" r="4" fill="%s" stroke="%s"/></marker>'
               % (C["paper"], C["line"], C["paper"], C["line"])), *d["pool"]),
           "" if on_page else '<rect width="100%%" height="100%%" fill="%s"/>' % C["paper"]]
    if d["title"]:
        out.append('<text x="%d" y="%d" font-size="20" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, PAD + 16, C["ink"], escape(d["title"])))
    if d["subtitle"]:
        out.append('<text x="%d" y="%d" font-size="13" fill="%s">%s</text>' % (PAD, PAD + 38, C["muted"], escape(d["subtitle"])))
    out.append('<g clip-path="url(#pool)">')
    rect = lambda b, fill: '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (*b, fill)
    for l in d["lanes"]:
        out += [rect(l["box"], C["lane%d" % (l["shade"] + 1)]), rect(l["head"], C["muted" if l["outside"] else "head"])]
    for l in d["lanes"][1:]:
        x, y, bw, bh = l["box"]
        hx, hy, hw, hh = l["head"]
        for end, color in (((x, y + bh) if d["portrait"] else (x + bw, y), C["edge"]), ((hx, hy + hh) if d["portrait"] else (hx + hw, hy), C["headline"])):
            out.append('<path d="M%s %sL%s %s" stroke="%s"/>' % (x, y, *end, color))
        if l["apart"]:                                # two pools, not two lanes of one
            out.append(rect([x - 4, y, 8, bh] if d["portrait"] else [x, y - 4, bw, 8], C["edge"]))
    out.append("</g>")
    out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="12" fill="none" stroke="%s"/>' % (*d["pool"], C["edge"]))
    for l in d["lanes"]:
        x, y, bw, bh = l["head"]
        out.append(text_block(x + bw / 2, y + bh / 2, l["text"], 13, 600, C["paper"]))
    for l in d["lines"]:
        if l["message"]:
            out.append('<path class="line" data-from="%s" data-to="%s" d="%s" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="6 4" marker-start="url(#message-start)" marker-end="url(#message-end)"/>'
                       % (escape(l["from"]), escape(l["to"]), bend(l["points"]), C["line"]))
            continue
        out.append('<path class="line" data-from="%s" data-to="%s" d="%s" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#%s)"/>'
                   % (escape(l["from"]), escape(l["to"]), bend(l["points"]), C["failureline" if l["failure"] else "line"], "arrow-failure" if l["failure"] else "arrow"))
    for n in d["nodes"]:
        x, y, bw, bh = n["box"]
        cx, cy, k = x + bw / 2, y + bh / 2, n["kind"]
        out.append('<g class="node" data-id="%s">' % escape(n["id"]))
        if "symbol" in n:
            out.append(drawn(n["symbol"]))
            if "words" in n:
                wx, wy, ww, wh = n["words"]
                out.append(text_block(wx if d["portrait"] else cx, wy + wh / 2, n["symbol"]["text"], 12, 600, C["ink"], "start" if d["portrait"] else "middle"))
        elif k == "start":
            out.append('<circle cx="%s" cy="%s" r="10" fill="%s"/>' % (cx, cy, C["ink"]))
        elif k == "end":
            out.append('<circle cx="%s" cy="%s" r="10.2" fill="%s" stroke="%s" stroke-width="1.6"/><circle cx="%s" cy="%s" r="6" fill="%s"/>' % (cx, cy, C["paper"], C["ink"], cx, cy, C["ink"]))
        elif k in ("fork", "join"):
            out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="%s"/>' % (x, y, bw, bh, C["ink"]))
        else:
            look = 'fill="%s" stroke="%s" stroke-width="1.5"%s' % (C[k], C[k + "line"], ' stroke-dasharray="5 3"' if k == "failure" else "")
            if on_page and n["number"]:
                out.append('<a href="#step-%d">' % n["number"])
            if n["type"] == "decision":
                out.append('<path d="M%s %sL%s %sL%s %sL%s %sz" stroke-linejoin="round" %s/>' % (x, cy, cx, y, x + bw, cy, cx, y + bh, look))
            else:
                out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%d" %s/>' % (x, y, bw, bh, 3 if k == "object" else 10, look))
            out.append(text_block(cx, cy, n["text"], n["size"], 700 if k == "object" else 600, C[k + "ink"]))
            if n["number"]:
                nx, ny = (x + 30, y + 14) if n["type"] == "decision" else (x + 9, y + 15)
                out.append('<text x="%s" y="%s" font-size="11" font-weight="600" fill="%s">%d</text>' % (nx, ny, C[k + "ink"], n["number"]))
            if on_page and n["number"]:
                out.append("</a>")
        out.append("</g>")
    for s in d["attached"]:
        out.append('<g class="node" data-id="%s"><title>%s</title>%s</g>' % (escape(s["host"]), escape(s["label"]), drawn(s)))
    for l in d["lines"]:
        if l["label"]:
            x, y, bw, bh = l["at"]
            out.append('<g class="line" data-from="%s" data-to="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="%s" stroke="%s"/>' % (escape(l["from"]), escape(l["to"]), x, y, bw, bh, C["paper"], C["edge"])
                       + text_block(x + bw / 2, y + bh / 2, [l["label"]], 12, 600, C["failureink" if l["failure"] else "ink"]) + "</g>")
    if d["mark"]:                                     # opt-in: "mark": true in the description
        out.append('<text x="%d" y="%d" font-size="11" font-weight="600" letter-spacing="0.6" fill="%s" text-anchor="end">xnm</text>' % (w - PAD, h - 11, C["muted"]))
    return "\n".join(out + ["</svg>"])


def draw(spec):
    return svg(layout(spec))


def page(spec):
    """One HTML file: the diagram, and its steps as a table that says the same in words."""
    spec = prepare(spec)
    d, words, given = layout(spec), dict(WORDS, **spec.get("words", {})), {n["id"]: n for n in spec["nodes"]}
    d["title"], title, d["subtitle"], sub = "", d["title"], "", d["subtitle"]
    cut = d["pool"][1] - 1                            # the page carries the title, so the picture begins with the lanes
    picture = svg(d, True).replace('height="%d" viewBox="0 0 %d %d"' % (d["height"], d["width"], d["height"]), 'height="%d" viewBox="%d %d %d %d"' % (d["pool"][3] + 2, PAD - 1, cut, d["pool"][2] + 2, d["pool"][3] + 2), 1)
    picture = picture.replace('width="%d"' % d["width"], 'width="%d"' % (d["pool"][2] + 2), 1).replace('aria-label="Process"', 'aria-label="%s"' % escape(title or "Process"), 1)
    names = {n["id"]: n for n in d["nodes"]}

    def then(i, seen=()):
        found = []
        for e in spec["edges"]:
            if e["from"] != i:
                continue
            t, before = names[e["to"]], escape(e["label"]) + ": " if e.get("label") else ""
            if t.get("number"):
                found.append('<span class="then">%s<a href="#step-%d">%d</a></span>' % (before, t["number"], t["number"]))
            elif t["kind"] == "object" and e["to"] not in seen:
                found.append(before + escape(t["label"]) + ", " + then(e["to"], (*seen, i)))
            elif t["type"] == "end":
                found.append(before + escape(t["label"] or words["end"]))
            elif t["kind"] == "event" and t["label"] and e["to"] not in seen:
                found.append(before + escape(t["label"]) + ", " + then(e["to"], (*seen, i)))
            elif e["to"] not in seen:                 # a bar has no row: name what comes after it
                found.append(before + then(e["to"], (*seen, i)))
        return " ".join(found)
    more = [k for k in DETAILS if any(n.get(k) for n in spec["nodes"])]
    rows = []
    for n in d["nodes"]:
        if n.get("number"):
            cells = [str(n["number"]), escape(n["lane"]), '<span class="kind %s"></span>%s' % (n["kind"], escape(n["label"])), then(n["id"])] + [escape(str(given[n["id"]].get(k, ""))) for k in more]
            heads = [words["no"], words["who"], words["step"], words["next"]] + [words[k] for k in more]
            rows.append('<tr id="step-%d">%s</tr>' % (n["number"], "".join('<td data-head="%s">%s</td>' % (escape(h), c) for h, c in zip(heads, cells) if c or h != words["next"])))
    table = '<h2>%s</h2>\n<table><thead><tr>%s</tr></thead>\n<tbody>%s</tbody></table>' % (escape(words["steps"]), "".join("<th scope=\"col\">%s</th>" % escape(h) for h in heads), "\n".join(rows)) if rows else ""
    code = (pathlib.Path(__file__).resolve().parent / "swimlane_page.html").read_text(encoding="utf-8")
    fill = dict(C, lang=escape(spec.get("lang", "en")), title=escape(title or "Process"), subtitle=escape(sub), font=escape(d["font"]), hint=escape(words["hint"]) if rows else "", picture=picture, table=table)
    return re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)], code)


def figma(spec):
    """The code for a Figma design file: figma_swimlane.js with this drawing in it."""
    code = (pathlib.Path(__file__).resolve().parent / "figma_swimlane.js").read_text(encoding="utf-8")
    d = layout(spec)
    for item in d["nodes"] + d["lanes"]:              # Figma breaks the lines itself
        item.pop("text", None)
        item.pop("lane", None)
    model = json.dumps(dict(d, colors=C), ensure_ascii=False, separators=(",", ":"))
    code = code.replace("/*MODEL*/null", re.sub(r"(?<=\d)\.0(?=[,\]}])", "", model), 1)
    if len(code) > 50000:
        stop("the code is too long for one call (50 000 characters); split the process")
    return code


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        process = json.load(fh)
    made = {".js": figma, ".html": page}.get(pathlib.Path(sys.argv[2]).suffix, draw)(process)
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(made)
    print("wrote", sys.argv[2])
    for item in layout(process)["nodes"]:
        if item.get("number"):
            print("%d\t%s\t%s" % (item["number"], item["lane"], item["label"]))
    try:                                              # the drawing is done; this only says what is wrong with the flow
        from process_check import report
        print("\n".join(report(prepare(process))))
    except ImportError:
        print("flow: not checked, process_check.py is not beside this script")
```

---

## File: `scripts/swimlane_page.html`

<!DOCTYPE html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<style>
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; background: {{lane2}}; color: {{ink}}; font: 16px/1.5 {{font}}, "Helvetica Neue", Arial, sans-serif; }
main { max-width: 1240px; margin: 0 auto; padding: 48px 32px 80px; }
h1 { margin: 0; font-size: 32px; line-height: 1.25; letter-spacing: -.01em; text-wrap: balance; }
h2 { margin: 56px 0 16px; font-size: 20px; }
p { margin: 6px 0 0; color: {{muted}}; }
.picture { margin-top: 32px; overflow-x: auto; }
.picture svg { display: block; height: auto; max-width: 100%; margin: 0 auto; }
.hint { font-size: 14px; margin-top: 14px; text-align: center; }
.node, .line { transition: opacity .15s; }
.quiet .node:not(.on), .quiet .line:not(.on) { opacity: .22; }
svg a { cursor: pointer; outline: none; }
svg a:focus-visible > :first-child { stroke-width: 3.5; }
table { width: 100%; border-collapse: separate; border-spacing: 0; background: {{paper}}; border: 1px solid {{edge}}; border-radius: 12px; overflow: hidden; font-size: 15px; }
th { text-align: left; font-size: 13px; font-weight: 600; background: {{head}}; color: {{paper}}; padding: 12px 16px; }
td { padding: 12px 16px; border-top: 1px solid {{edge}}; vertical-align: top; overflow-wrap: break-word; }
td:first-child { font-variant-numeric: tabular-nums; color: {{muted}}; }
td:nth-child(3) { font-weight: 600; }
.then { white-space: nowrap; margin-right: 10px; }
td a { color: {{stepline}}; font-weight: 600; }
tr:target td { background: {{step}}; }
tr { scroll-margin-top: 24px; }
.kind { display: inline-block; width: 11px; height: 11px; margin-right: 10px; border: 1.5px solid; border-radius: 3px; }
.kind.step { background: {{step}}; border-color: {{stepline}}; }
.kind.object { background: {{object}}; border-color: {{objectline}}; border-radius: 0; }
.kind.decision { background: {{decision}}; border-color: {{decisionline}}; transform: rotate(45deg) scale(.86); border-radius: 0; }
.kind.failure { background: {{failure}}; border-color: {{failureline}}; border-style: dashed; }
@media (max-width: 720px) {
  main { padding: 28px 16px 56px; }
  h1 { font-size: 26px; }
  .picture { margin-inline: -16px; padding-inline: 16px; }
  .picture svg { max-width: none; width: auto; margin: 0; }
  thead { display: none; }
  table, tbody, tr, td { display: block; }
  tr { border-top: 1px solid {{edge}}; padding: 10px 16px; }
  tr:first-child { border-top: 0; }
  td { border: 0; padding: 3px 0; }
  td:empty { display: none; }
  td:nth-child(n+4)::before, td:nth-child(2)::before { content: attr(data-head) ": "; color: {{muted}}; }
}
@media (prefers-reduced-motion: reduce) { .node, .line { transition: none; } }
@media print { body { background: none; } main { max-width: none; padding: 0; } .hint { display: none; } .picture { overflow: visible; } .picture svg { max-width: 100%; max-height: 92vh; } tr { break-inside: avoid; } }
</style>
</head>
<body>
<main>
<h1>{{title}}</h1>
<p>{{subtitle}}</p>
<div class="picture" tabindex="0" role="region" aria-label="{{title}}">
{{picture}}
</div>
<p class="hint">{{hint}}</p>
{{table}}
</main>
<script>
// pointing at a step, or reaching it with the keyboard, leaves only its own lines and their other ends in full colour
const svg = document.querySelector('.picture svg');
const show = id => { const keep = new Set([id]); for (const l of svg.querySelectorAll('.line')) { const on = l.dataset.from === id || l.dataset.to === id; l.classList.toggle('on', on); if (on) keep.add(l.dataset.from).add(l.dataset.to); } for (const n of svg.querySelectorAll('.node')) n.classList.toggle('on', keep.has(n.dataset.id)); svg.classList.toggle('quiet', !!id); };
for (const n of svg.querySelectorAll('.node')) { n.addEventListener('mouseenter', () => show(n.dataset.id)); n.addEventListener('mouseleave', () => show('')); n.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) show(n.dataset.id); }); n.addEventListener('focusout', () => show('')); }
</script>
</body>
</html>

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
