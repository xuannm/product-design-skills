# xnm-business-process-model

> Model a business process as a UML activity diagram with swimlanes. Use to understand or redesign how work flows across people and systems. Not for: one customer's experience over time with emotions and touchpoints (xnm-journey-map-service-blueprint), messages exchanged between systems (xnm-sequence-model) or the screens of one user task (xnm-interaction-flow-design).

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
   - loops: where work goes back, and what stops the loop.
5. **Record what the diagram cannot show**, in the step table: the input and output of each step, the system used, the rule applied (`xnm-business-rules-decision-model`), and for an as-is process the time taken and the waiting time where known. Use only figures the source gives; otherwise leave the cell empty and list the question.
6. **Analyse** an as-is process: count the handovers between lanes, find the waits, the rework loops, the steps done twice, the decisions made late, the steps with no owner. For a to-be process, say for each change which finding it answers.
7. **Draw** (below), look at the result, and correct it.
8. **Confirm** with someone who does the work. An as-is model built from documents alone is marked `Unconfirmed`.

## Drawing the diagram
Read `references/diagram-style.md` first: it holds the rules every diagram in this plugin follows.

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
`python scripts/swimlane.py process.json process.svg`. Node types: `start`, `end`, `action`, `decision`, `fork`, `join`; `"exception": true` marks an exception step; `"object": true` on an action node draws a data object, the thing the steps work on, named with its status (`Post [Draft]`). Open the SVG (or convert it to PNG) and look at it before delivering: check that no label is cut, that no line runs through a step, and that the reading order is top to bottom. A label too long for its shape stops the script with a message: shorten it. If a line takes a confusing route, change the order of the lanes so that lanes which exchange most work are neighbours, or split the process in two.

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
<the SVG or PNG file, or the Mermaid source>

## Steps
| # | Lane | Step | Input | Output | System | Rule | Time / wait (source) |

## Findings (as-is) or changes (to-be)
| # | Where (step) | Finding or change | Evidence | Effect |

## Open questions
```
The steps feed `xnm-use-case-model` (each step a system supports is a candidate use case), `xnm-requirements-analysis` and `xnm-abnormal-case-finder`.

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
| Step, state, use case | blue `#9BD3F7` | `#3E6E8E`, 1.6 px, rounded corners (10 px) | `#1F3B52`, semibold |
| Data object (the thing the steps work on, with its status: `Post [Draft]`) | green `#8FD6C4` | `#1F2937`, 2 px, nearly square corners (4 px) | `#111827`, bold |
| Good end (a final state that is not a failure) | green `#8FD6C4` | `#1F2937` | `#111827` |
| Decision | orange `#FDDCA9` | `#1F2937` | `#111827` |
| Exception or failure path | `#F9B9B7` | `#B91C1C`, dashed | `#7F1D1D` |
| Lane or system header | dark `#3B4048` | – | white, bold |
| Lane body | greys from `#D9DBDF` (first lane) to `#F8F9FA` (last), one step lighter per lane | `#9CA3AF` | – |
| Lines and arrows | – | `#1F2937`, 1.7 px, rounded corners, solid filled arrowhead | – |
| Label on a line | white at about 85 %, no outline | – | `#111827` |
| Start and end | `#111827` dot; ring with a dot | – | – |
| Notes and open questions | `#FFFBEB` | `#D97706` | `#111827` |

- Typeface: Inter, or the nearest sans-serif available; title 18 px bold, shape names 13 px semibold, labels 11.5 to 12 px; never below 11 px at the size it will be read.
- Shapes are flat, filled with colour and outlined: no shadows, no gradients, no glow, no decorative curves. The grey lanes stay behind; the coloured shapes carry the content.
- Lines are dark, so that the flow is the first thing the eye follows; they run straight or at right angles with 8 px rounded corners and end in a solid arrowhead.
- One colour, one meaning: blue is something done or a state, green is an object or a good end, orange is a decision, red (always dashed) is a failure.
- Text contrast is at least 4.5:1 against its fill; every outline is at least 3:1 against the lane behind it.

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
    primaryColor: "#9BD3F7"
    primaryBorderColor: "#3E6E8E"
    primaryTextColor: "#1F3B52"
    lineColor: "#1F2937"
    secondaryColor: "#8FD6C4"
    secondaryBorderColor: "#1F2937"
    secondaryTextColor: "#111827"
    tertiaryColor: "#F1F2F4"
    tertiaryBorderColor: "#9CA3AF"
    clusterBkg: "#F1F2F4"
    clusterBorder: "#9CA3AF"
    edgeLabelBackground: "#FFFFFF"
    noteBkgColor: "#FFFBEB"
    noteBorderColor: "#D97706"
    noteTextColor: "#111827"
    actorBkg: "#9BD3F7"
    actorBorder: "#3E6E8E"
    actorTextColor: "#1F3B52"
    actorLineColor: "#6B7280"
    signalColor: "#1F2937"
    signalTextColor: "#111827"
    labelBoxBkgColor: "#3B4048"
    labelBoxBorderColor: "#3B4048"
    labelTextColor: "#FFFFFF"
    activationBkgColor: "#FDDCA9"
    activationBorderColor: "#1F2937"
    classText: "#1F3B52"
  sequence:
    mirrorActors: false
---
```
For an exception shape in a Mermaid flowchart add `classDef exception fill:#F9B9B7,stroke:#B91C1C,color:#7F1D1D,stroke-dasharray:4 3;` and apply it with `:::exception`; for an object or a good end, `classDef object fill:#8FD6C4,stroke:#1F2937,color:#111827,font-weight:bold;`; for a decision, `classDef decision fill:#FDDCA9,stroke:#1F2937,color:#111827;`.

## Choosing the format
| Situation | Use |
|---|---|
| Code can run, and the diagram is a swimlane process, a use-case diagram or a state machine | The skill's own script, which writes an SVG with a controlled layout |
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

## File: `scripts/swimlane.py`

```python
#!/usr/bin/env python3
"""Draw a swimlane activity diagram as SVG from a small JSON description.

Usage:  python swimlane.py process.json process.svg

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
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
A label that does not fit its shape stops the script with a message; text is never cut silently.

Layout: by default the diagram is portrait: lanes are columns and time runs from top to bottom, so that a long process
stays readable on a tall page or a phone screen instead of stretching sideways. Add "orientation": "landscape" for lanes as
rows with time running left to right. A node's place along the time axis is the length of the longest path that reaches it,
so the order of the JSON does not matter. Lines are routed at right angles around the nodes.
Only the Python standard library is used.
"""
import heapq
import json
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#111827", "#4B5563", "#1F2937"
LANE_A, LANE_B, LANE_EDGE, HEAD = "#F1F2F4", "#E6E8EB", "#9CA3AF", "#3B4048"
# lanes are bands of grey, lighter from the first lane to the last, under one dark header
SHADES = ["#D9DBDF", "#E6E8EB", "#F1F2F4", "#F8F9FA"]
HEAD_BG, HEAD_INK = "#3B4048", "#FFFFFF"
OFILL, OSTROKE = "#8FD6C4", "#1F2937"                       # a data object: the thing the steps work on
DFILL, DSTROKE, DINK = "#FDDCA9", "#1F2937", "#111827"     # a decision
FILL, STROKE, AINK = "#9BD3F7", "#3E6E8E", "#1F3B52"      # an action: filled blue
XFILL, XSTROKE, XINK = "#F9B9B7", "#B91C1C", "#7F1D1D"
COL_W, GAP, ROW_H, HEAD_W, PAD, TOP = 152, 44, 104, 132, 24, 64
HEAD_H = 52            # height of the lane names when the lanes are columns
NODE_W, NODE_H = 148, 52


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
            stub = p == src or q == dst                # the short piece that touches a step may be shared; ports keep the ends apart
            step += (2 if stub else 40) * used.get(seg, 0) + (4 if q in crossed and q != dst else 0)
            heapq.heappush(heap, (cost + step, count, q, nd, path + [q]))
            count += 1
    return None


def draw(spec):
    lanes, nodes, edges = spec["lanes"], spec["nodes"], spec["edges"]
    ids = {n["id"] for n in nodes}
    for n in nodes:
        if n["lane"] not in lanes:
            sys.exit("node %s: lane '%s' is not in lanes" % (n["id"], n["lane"]))
    for e in edges:
        if e["from"] not in ids or e["to"] not in ids:
            sys.exit("edge %s -> %s names a node that does not exist" % (e["from"], e["to"]))
    rank, back = ranks(nodes, edges)
    # rows: one per lane, more when two nodes of a lane fall in the same column
    sub, lane_rows = {}, {l: 1 for l in lanes}
    taken = {}
    for n in nodes:
        key = (n["lane"], rank[n["id"]])
        sub[n["id"]] = taken.get(key, 0)
        taken[key] = sub[n["id"]] + 1
        lane_rows[n["lane"]] = max(lane_rows[n["lane"]], taken[key])
    row0, r = {}, 0
    for l in lanes:
        row0[l] = r
        r += lane_rows[l]
    n_rows, n_cols = r, max(rank.values()) + 1
    cell = {n["id"]: (rank[n["id"]], row0[n["lane"]] + sub[n["id"]]) for n in nodes}
    # Orientation. Portrait (the default) reads top to bottom with the lanes as columns, so that a process fits a tall page
    # or a phone screen; landscape reads left to right with the lanes as rows.
    portrait = spec.get("orientation", "portrait") != "landscape"
    unit, gap_r, band = (NODE_H, 52, NODE_W + 48) if portrait else (COL_W, GAP, ROW_H)
    n_bands = n_rows
    # routing grid: odd indexes are cells, even indexes are the channels between them
    if portrait:
        gw, gh = 2 * n_bands + 1, 2 * n_cols + 1
        gp = {i: (2 * rw + 1, 2 * c + 1) for i, (c, rw) in cell.items()}
        x0, y0 = PAD, TOP + HEAD_H
    else:
        gw, gh = 2 * n_cols + 1, 2 * n_bands + 1
        gp = {i: (2 * c + 1, 2 * rw + 1) for i, (c, rw) in cell.items()}
        x0, y0 = PAD + HEAD_W, TOP
    blocked = set(gp.values())

    def along(i, base):                               # the axis that time runs on
        return base + (i // 2) * (unit + gap_r) + (gap_r / 2 if i % 2 == 0 else gap_r + unit / 2)

    def across(j, base):                              # the axis the lanes are spread on
        if j % 2:
            return base + (j // 2) * band + band / 2
        # channels between bands run just inside a band, never on the line between two lanes
        return base + n_bands * band - 13 if j == 2 * n_bands else base + (j // 2) * band + 13

    def gx(i):
        return across(i, x0) if portrait else along(i, x0)

    def gy(j):
        return along(j, y0) if portrait else across(j, y0)
    long_side = n_cols * (unit + gap_r) + gap_r
    if portrait:
        width, height = x0 + n_bands * band + PAD, y0 + long_side + PAD + 8
    else:
        width, height = x0 + long_side + PAD, y0 + n_bands * band + PAD + 8
    ra = 1 if portrait else 0                         # index of the time axis in a grid point
    turn = {"R": "D", "L": "U", "D": "R", "U": "L"} if portrait else {"R": "R", "L": "L", "D": "D", "U": "U"}
    kind = {n["id"]: n.get("type", "action") for n in nodes}

    def half(i):
        t = kind[i]
        if t in ("start", "end"):
            return 11, 11
        if t == "decision":
            return 70, 38
        if t in ("fork", "join"):
            return (26, 4) if portrait else (4, 26)
        return NODE_W / 2, NODE_H / 2
    used, crossed, paths = {}, set(), []
    order = sorted(edges, key=lambda e: (abs(cell[e["to"]][0] - cell[e["from"]][0]) + abs(cell[e["to"]][1] - cell[e["from"]][1])))
    for e in order:
        a, b = gp[e["from"]], gp[e["to"]]
        fwd = b[ra] > a[ra]
        if kind[e["from"]] == "decision":
            exits = [("R", 0), ("D", 0), ("U", 0)] if fwd else [("D", 0), ("U", 0), ("L", 1)]
        else:
            exits = [("R", 0), ("D", 2), ("U", 2)] if b[ra] >= a[ra] else [("D", 0), ("U", 0), ("L", 2)]
        entries = [("R", 0), ("D", 1), ("U", 1)] if fwd else [("D", 0), ("U", 0), ("L", 1), ("R", 2)]
        exits = [(turn[d], c) for d, c in exits]      # written for left-to-right, turned for top-to-bottom
        entries = [(turn[d], c) for d, c in entries]
        # do not leave a decision by a side another edge already took
        taken_sides = {p[1] for p in paths if p[0]["from"] == e["from"]}
        exits = [x for x in exits if x[0] not in taken_sides] or exits
        path = a_star(gw, gh, blocked, used, crossed, a, b, exits, entries)
        if path is None:
            sys.exit("no route for the line %s -> %s; put lanes that exchange work next to each other, or split the process" % (e["from"], e["to"]))
        d0 = ("R" if path[1][0] > path[0][0] else "L" if path[1][0] < path[0][0] else "D" if path[1][1] > path[0][1] else "U")
        for p, q in zip(path, path[1:]):
            seg = (min(p, q), max(p, q))
            used[seg] = used.get(seg, 0) + 1
        crossed.update(path[1:-1])
        paths.append((e, d0, path))

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0.5 1L9.5 5L0.5 9z" fill="%s"/></marker></defs>' % LINE,
           '<rect width="100%" height="100%" fill="#FFFFFF"/>']
    out.append('<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", ""))))
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))
    for k, l in enumerate(lanes):
        if portrait:                                   # lanes as columns, with the lane name on top
            x, w = x0 + row0[l] * band, lane_rows[l] * band
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="%.1f" fill="%s" stroke="%s"/>' % (x, TOP, w, height - TOP - PAD, SHADES[min(k, len(SHADES) - 1)], LANE_EDGE))
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="%s"/>' % (x, TOP, w, HEAD_H - 14, HEAD_BG, HEAD_BG))
            out.append(text_block(x + w / 2, TOP + (HEAD_H - 14) / 2, wrap(l, w - 20)[:2], 13, 700, HEAD_INK))
            continue
        y = y0 + row0[l] * ROW_H
        h = lane_rows[l] * ROW_H
        out.append('<rect x="%d" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s"/>' % (PAD, y, width - 2 * PAD, h, SHADES[min(k, len(SHADES) - 1)], LANE_EDGE))
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s" stroke="%s"/>' % (PAD, y, HEAD_W - 16, h, HEAD_BG, HEAD_BG))
        out.append(text_block(PAD + (HEAD_W - 16) / 2, y + h / 2, wrap(l, HEAD_W - 36), 13, 700, HEAD_INK))

    def point(i, d, leaving):
        cx, cy = gx(gp[i][0]), gy(gp[i][1])
        hw, hh = half(i)
        if d == "R":
            return (cx + hw, cy) if leaving else (cx - hw, cy)
        if d == "L":
            return (cx - hw, cy) if leaving else (cx + hw, cy)
        if d == "D":
            return (cx, cy + hh) if leaving else (cx, cy - hh)
        return (cx, cy - hh) if leaving else (cx, cy + hh)
    labels = []
    # one port per line on each side of an action step, so that a line going in and a line going out never share an end
    ends, ports, offset = [], {}, {}
    for k, (e, d0, path) in enumerate(paths):
        last = path[-2], path[-1]
        d1 = ("R" if last[1][0] > last[0][0] else "L" if last[1][0] < last[0][0] else "D" if last[1][1] > last[0][1] else "U")
        ends.append(d1)
        far0 = gx(path[-1][0]) if d0 in "UD" else gy(path[-1][1])
        far1 = gx(path[0][0]) if d1 in "UD" else gy(path[0][1])
        if kind[e["from"]] == "action":
            ports.setdefault((e["from"], d0), []).append((far0, k, "out"))
        if kind[e["to"]] == "action":
            ports.setdefault((e["to"], {"R": "L", "L": "R", "D": "U", "U": "D"}[d1]), []).append((far1, k, "in"))
    for (node, sd), items in ports.items():
        span = (NODE_W - 48) if sd in "UD" else (NODE_H - 20)
        gap_ = min(20, span / max(len(items) - 1, 1))
        for n, (_, k, end) in enumerate(sorted(items)):
            offset[(k, end)] = (n - (len(items) - 1) / 2) * gap_
    for k, (e, d0, path) in enumerate(paths):
        pts = [(gx(p[0]), gy(p[1])) for p in path]
        d1 = ends[k]
        o0, o1 = offset.get((k, "out"), 0), offset.get((k, "in"), 0)
        ax0, ax1 = (0 if d0 in "UD" else 1), (0 if d1 in "UD" else 1)
        lead = 0
        while lead + 1 < len(pts) and abs(pts[lead + 1][ax0] - pts[0][ax0]) < 0.1:
            lead += 1
        trail = len(pts) - 1
        while trail - 1 >= 0 and abs(pts[trail - 1][ax1] - pts[-1][ax1]) < 0.1:
            trail -= 1
        straight = lead >= trail and ax0 == ax1
        if straight:                                   # one straight run: both ends move together, by an offset both ends can take
            o0 = o1 = o0 if kind[e["to"]] == "action" or not o1 else 0
            if kind[e["from"]] != "action" or kind[e["to"]] != "action":
                o0 = o1 = 0
        pts = [list(p) for p in pts]
        for n in range(0, lead + 1):
            pts[n][ax0] += o0
        if not straight:
            for n in range(trail, len(pts)):
                pts[n][ax1] += o1
        pts = [tuple(p) for p in pts]
        (sx, sy), (ex, ey) = point(e["from"], d0, True), point(e["to"], d1, False)
        pts[0] = (sx + o0, sy) if ax0 == 0 else (sx, sy + o0)
        pts[-1] = (ex + o1, ey) if ax1 == 0 else (ex, ey + o1)
        # drop points on a straight run, then round the corners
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
            ux, uy = (bx - ax, by - ay)
            n1 = max(abs(ux) + abs(uy), 0.01)
            vx, vy = (cx - bx, cy - by)
            n2 = max(abs(vx) + abs(vy), 0.01)
            d += " L%.1f %.1f Q%.1f %.1f %.1f %.1f" % (bx - ux / n1 * r1, by - uy / n1 * r1, bx, by, bx + vx / n2 * r1, by + vy / n2 * r1)
        d += " L%.1f %.1f" % keep[-1]
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linecap="round" marker-end="url(#arrow)"/>' % (d, LINE))
        if e.get("label"):
            (ax, ay), (bx, by) = keep[0], keep[1]
            if abs(ay - by) < 0.1:                     # leaves sideways
                lx, ly = ax + (14 if bx > ax else -14), ay - 10
                anchor = "start" if bx > ax else "end"
            else:
                lx, ly = ax + 8, ay + (14 if by > ay else -14)
                anchor = "start"
            labels.append((lx, ly, e["label"], anchor))
    for n in nodes:
        i, t = n["id"], kind[n["id"]]
        cx, cy = gx(gp[i][0]), gy(gp[i][1])
        exc = n.get("exception")
        obj = n.get("object")                          # "object": true draws a data object: the thing the steps work on
        fill, stroke, ink = (XFILL, XSTROKE, XINK) if exc else (OFILL, OSTROKE, INK) if obj else (FILL, STROKE, AINK)
        dash = ' stroke-dasharray="5 3"' if exc else ""
        if t == "start":
            out.append('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (cx, cy, INK))
        elif t == "end":
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>' % (cx, cy, INK, cx, cy, INK))
        elif t == "decision":
            out.append('<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fz" fill="%s" stroke="%s" stroke-width="1.6" stroke-linejoin="round"%s/>'
                       % (cx - 70, cy, cx, cy - 38, cx + 70, cy, cx, cy + 38, XFILL if exc else DFILL, stroke if exc else DSTROKE, dash))
            text = wrap(n.get("label", ""), 84, 12)
            if len(text) > 3:
                sys.exit("decision '%s': the question is too long to fit (about 40 characters at most); shorten it" % i)
            out.append(text_block(cx, cy, text, 12, 600, ink if exc else DINK))
        elif t in ("fork", "join"):
            bw, bh = (52, 8) if portrait else (8, 52)
            out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="2" fill="%s"/>' % (cx - bw / 2, cy - bh / 2, bw, bh, INK))
        else:
            out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%s"%s/>'
                       % (cx - NODE_W / 2, cy - NODE_H / 2, NODE_W, NODE_H, 4 if obj else 10, fill, stroke, "2" if obj else "1.6", dash))
            text, size = wrap(n.get("label", ""), NODE_W - 20), 13
            if len(text) > 3:                          # a long label gets smaller type; longer than that is refused, never cut
                text, size = wrap(n.get("label", ""), NODE_W - 12, 11), 11
            if len(text) > 3 + (size == 11):
                sys.exit("step '%s': the label is too long to fit (about 85 characters at most); shorten it" % i)
            out.append(text_block(cx, cy, text, size, 700 if obj else 600, ink))
    for lx, ly, label, anchor in labels:
        w = len(label) * 6.6 + 8
        bx = lx - 4 if anchor == "start" else lx - w + 4
        if bx + w > width - 6:                         # keep a label inside the picture
            lx -= bx + w - (width - 6)
            bx = width - 6 - w
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="4" fill="#FFFFFF" fill-opacity="0.82"/>' % (bx, ly - 9, w))
        out.append('<text x="%.1f" y="%.1f" font-size="11.5" font-weight="600" fill="%s" text-anchor="%s" dominant-baseline="central">%s</text>' % (lx, ly, INK, anchor, escape(label)))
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
