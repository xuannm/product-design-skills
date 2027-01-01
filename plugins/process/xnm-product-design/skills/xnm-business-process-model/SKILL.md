---
name: xnm-business-process-model
description: "Model a business process as a UML activity diagram with swimlanes or in BPMN, as a picture, a web page or editable layers in Figma. Use to understand or redesign how work flows across people and systems, to find the gaps between today and the goal, or to start from events. Not for: one customer's experience over time with emotions and touchpoints (xnm-journey-map-service-blueprint), messages exchanged between systems (xnm-sequence-model) or the screens of one user task (xnm-interaction-flow-design)."
user-invocable: false
---

# Business Process Model

Use when the question is how work gets done: which roles and systems take part, what each does, where it is handed over, where it waits and where it goes wrong. The result is one activity diagram with swimlanes per process, a step table, and findings.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-business-process-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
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
   - **two organisations, or anybody whose work is not ours to direct:** each side is a process of its own with its own start and end; what passes between them is a named message, never one line of work running through both. Read "Between organisations" in `references/bpmn-in-depth.md`, also when nobody asked for BPMN;
   - messages, deadlines or changes of data drive the process, or BPMN is asked for: `references/events-and-bpmn.md`, with the symbols the script draws.
5. **Record what the diagram cannot show**, in the step table: the input and output of each step, the system used, the rule applied (`xnm-business-rules-decision-model`), and for an as-is process the time taken and the waiting time where known. Use only figures the source gives; otherwise leave the cell empty and list the question.
6. **Analyse** an as-is process: count the handovers between lanes, find the waits, the rework loops, the steps done twice, the decisions made late, the steps with no owner. For a to-be process, say for each change which finding it answers. Today and the goal both there, or "what is missing": `references/gap-analysis.md`.
7. **Draw** (below), look at the result, and correct it. The script also walks every way through the process and prints lines with `flow:`: repair what is stuck, runs twice, has no way out, is cut off or never reached, or say why it is meant. That is the logic of the flow, no proof that the process or the BPMN is right: say so when you report it.
8. **Confirm** with someone who does the work. An as-is model built from documents alone is marked `Unconfirmed`.

## Drawing the diagram
Read `references/diagram-style.md` first: it holds the rules every diagram in this plugin follows.

**Where it goes.** What the user names; else a web page where somebody will read it, a picture for a document. All come from one file and one layout:

| Wanted | Command | Result |
|---|---|---|
| Web page | `python scripts/swimlane.py process.json process.html` | One file: the diagram, and the steps as a table. Pointing at a step shows only its lines |
| Picture | `… process.svg` | For a document, a slide or a report (`report.md` in the references of `xnm-presentation-website`) |
| Another BPMN tool | `… process.bpmn` | A BPMN 2.0 file with its picture: `references/bpmn-in-depth.md` |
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
| BPM-01 | One start trigger (in BPMN for each pool that is drawn open); every path reaches an end; no step is a dead end. As-is: a break that really happens stays in the picture and is a finding about the process, not a fault of the model | C |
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

BPM-14 to 18 stand in `gap-analysis.md`, BPM-19 to 23 in `events-and-bpmn.md`, BPM-24 to 29 in `bpmn-in-depth.md`; they count only when that page was used.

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

## Checked
Flow walked by the script: <result> · for BPMN also: notation, schema, opened in <tool>: <yes, no, not done>

## Findings (as-is) or changes (to-be)
| # | Where (step) | Finding or change | Evidence | Effect |

## Open questions
```
The steps feed `xnm-use-case-model` (each step a system supports is a candidate use case), `xnm-requirements-analysis` and `xnm-abnormal-case-finder`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
