# xnm-business-process-model

> Model a business process as a UML activity diagram with swimlanes, as a picture, a web page or editable layers in Figma. Use to understand or redesign how work flows across people and systems. Not for: one customer's experience over time with emotions and touchpoints (xnm-journey-map-service-blueprint), messages exchanged between systems (xnm-sequence-model) or the screens of one user task (xnm-interaction-flow-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Business Process Model

Use when the question is how work gets done: which roles and systems take part, what each does, where it is handed over, where it waits and where it goes wrong. The result is one activity diagram with swimlanes per process, a step table, and findings.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-business-process-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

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
   - what nobody decides: no answer comes, somebody cancels or changes it midway, there are several at once. Read `references/beyond-the-happy-path.md` and ask it of each step that waits, commits or handles more than one.
5. **Record what the diagram cannot show**, in the step table: the input and output of each step, the system used, the rule applied (`xnm-business-rules-decision-model`), and for an as-is process the time taken and the waiting time where known. Use only figures the source gives; otherwise leave the cell empty and list the question.
6. **Analyse** an as-is process: count the handovers between lanes, find the waits, the rework loops, the steps done twice, the decisions made late, the steps with no owner. For a to-be process, say for each change which finding it answers.
7. **Draw** (below), look at the result, and correct it.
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
Node types: `start`, `end`, `action`, `decision`, `fork`, `join`; `"exception": true` marks an exception step; `"object": true` on an action node draws a data object, the thing the steps work on, named with its status (`Post [Draft]`). The script finds the places of the steps itself, numbers them as they are read and prints the numbers: use them in the step table. For the page, a node can also carry `input`, `output`, `system`, `rule`, `time` and `note`, which become columns; in another language give `lang` and `words`.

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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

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

for (const n of M.nodes) name[n.id] = n.label || n.kind;
const root = box(figma.currentPage, M.title || 'Process', [right, 0, M.width, M.height], 'paper'); made.push(root.id);
if (M.title) T(root, M.title, 20, bold, 'ink', 32, 28).name = 'Title'; if (M.subtitle) T(root, M.subtitle, 13, reg, 'muted', 32, 58).name = 'Version';
const pool = box(root, 'Lanes', M.pool, 'lane1', 'edge'); pool.cornerRadius = 12; pool.clipsContent = true;
for (const [i, l] of M.lanes.entries()) {
  const at = b => [b[0] - M.pool[0], b[1] - M.pool[1], b[2], b[3]], f = box(pool, 'Lane: ' + l.name, at(l.box), 'lane' + (l.shade + 1)), h = box(f, 'Name', [0, 0, l.head[2], l.head[3]], 'head'); middle(h);
  const t = words(h, l.name, 13, 'paper', l.head[2] - 24); if (t.height > l.head[3]) over.push(l.name);
  const rule = (p, c) => { p.strokes = [C(c)]; p.strokeTopWeight = p.strokeRightWeight = p.strokeBottomWeight = p.strokeLeftWeight = 0; if (i) p[M.portrait ? 'strokeLeftWeight' : 'strokeTopWeight'] = 1; }; rule(f, 'edge'); rule(h, 'headline');
}
const flow = box(root, 'Lines', [0, 0, M.width, M.height]), steps = box(root, 'Steps', [0, 0, M.width, M.height]), outs = box(root, 'Outcomes', [0, 0, M.width, M.height]);
for (const l of M.lines) {
  const xs = l.points.map(p => p[0]), ys = l.points.map(p => p[1]), x = Math.min(...xs), y = Math.min(...ys), v = figma.createVector(), last = l.points.length - 1; flow.appendChild(v); v.name = name[l.from] + ' → ' + name[l.to];
  await v.setVectorNetworkAsync({vertices: l.points.map((p, i) => ({x: p[0] - x, y: p[1] - y, strokeCap: i === last ? 'ARROW_EQUILATERAL' : 'NONE', cornerRadius: i && i < last ? 10 : 0})), segments: l.points.slice(1).map((p, i) => ({start: i, end: i + 1})), regions: []});
  v.x = x; v.y = y; v.fills = []; v.strokes = [C(l.failure ? 'failureline' : 'line')]; v.strokeWeight = 1.5;
  if (l.label) { const f = box(outs, 'Outcome: ' + l.label, l.at, 'paper', 'edge'); f.cornerRadius = 10; middle(f); f.layoutMode = 'HORIZONTAL'; f.paddingLeft = f.paddingRight = 7; f.primaryAxisSizingMode = 'AUTO'; T(f, l.label, 12, bold, l.failure ? 'failureink' : 'ink', 0, 0); f.x = l.at[0] + (l.at[2] - f.width) / 2; }
}
for (const n of M.nodes) {
  const c = part(n), i = c.createInstance(); steps.appendChild(i); i.x = n.box[0]; i.y = n.box[1]; i.name = n.label || n.kind;
  const own = {}; for (const k of Object.keys(c.componentPropertyDefinitions)) own[k] = k.startsWith('Number') ? String(n.number) : n.label; if (Object.keys(own).length) i.setProperties(own);
  const t = i.findOne(x => x.type === 'TEXT' && x.name === 'Label'); if (t) { if (n.size === 11) t.fontSize = 11; if (t.height > n.box[3] * (n.type === 'decision' ? 0.6 : 0.95)) over.push(n.label); }
}
if (M.mark) T(root, 'xnm', 11, bold, 'muted', M.width - 54, M.height - 24);
return {id: root.id, name: root.name, size: [M.width, M.height], lanes: pool.children.length, steps: steps.children.length, lines: flow.children.length, outcomes: outs.children.length, parts: shelf ? shelf.id : null, made, over};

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
