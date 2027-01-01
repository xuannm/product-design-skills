# xnm-use-case-model

> Build the use-case model of a system. Use at the start of analysis to agree what the system does, for whom, and what is out of scope. Not for writing the steps of each use case with its flows and acceptance criteria (xnm-use-case-writer), and not for the order of work across roles (xnm-business-process-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Use-Case Model

Use to agree, on one page, who uses the system and what each of them comes to do. The model is the map; `xnm-use-case-writer` then writes each use case in full.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-use-case-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- A description of the system or feature and its users, a process model from `xnm-business-process-model`, or requirements from `xnm-requirements-analysis`.
- What is being built and what already exists around it.

## Method
1. **Draw the boundary.** Name the system under discussion. Everything inside is what the team builds; everything outside acts on it or is used by it.
2. **Find the actors.** An actor is a role played by a person, another system, a device or time (a schedule) that exchanges something with the system. List:
   - primary actors, who come to the system with a goal;
   - supporting actors, which the system calls to reach that goal (a payment provider, a mail service);
   - one actor per role, not per person or job title: one person can play several roles.
   Use generalisation only when one actor really does everything another does and more ("Premium customer" is a "Customer").
3. **Find the goals.** For each primary actor ask: what do they come to the system to get done? Each answer is a candidate use case, named verb + object from the actor's point of view ("Ask for a refund", not "Refund processing").
4. **Test each use case.** It is a use case if it gives the actor a result of value, can be done in one sitting, and can be named without "and". "Log in" and "Search" are steps of use cases, not goals. Create / read / update / delete of one object is usually one use case, "Manage …".
5. **Add relations, sparingly.**
   - «include»: a part that several use cases always share ("Check the order"). The base use case is not complete without it.
   - «extend»: optional or conditional behaviour added at a named point ("Pay by instalments" extends "Place an order"). The base is complete without it.
   - Do not use them to break a use case into steps: steps belong in the text.
6. **Record the scope.** List what was considered and left out, with the reason.
7. **Draw** (below), look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first.

**Where code can run**, write the model as JSON and draw it with `scripts/usecase_diagram.py`:
```json
{
  "title": "Shop: orders and refunds",
  "subtitle": "System use cases · v0.3",
  "system": "Online shop",
  "actors": [
    {"id": "cust", "name": "Customer"},
    {"id": "agent", "name": "Support agent"},
    {"id": "pay", "name": "Payment provider", "side": "right", "kind": "system"}
  ],
  "usecases": [
    {"id": "u1", "name": "Place an order"}, {"id": "u2", "name": "Track an order"},
    {"id": "u3", "name": "Ask for a refund"}, {"id": "u4", "name": "Decide a refund"},
    {"id": "u5", "name": "Check the order"}
  ],
  "links": [["cust", "u1"], ["cust", "u2"], ["cust", "u3"], ["agent", "u4"], ["pay", "u1"], ["pay", "u4"]],
  "relations": [{"from": "u3", "to": "u5", "type": "include"}, {"from": "u4", "to": "u5", "type": "include"}]
}
```
`python scripts/usecase_diagram.py model.json model.svg`. Primary actors go on the left, supporting actors and systems on the right (`"side": "right"`); an actor that is a system has `"kind": "system"`. List the use cases of one actor together, in the order the actor would meet them, so that lines do not cross. A line that would pass behind a use case is routed round it, and a name too long for its shape stops the script with a message: shorten it. Look at the SVG before delivering.

**Where no code can run**, give the actor-goal list as a table and, if a picture is asked for, a Mermaid flowchart (actors as rounded nodes outside a subgraph named after the system, use cases as stadium-shaped nodes inside it, dashed arrows labelled «include» or «extend»), with the theme in `references/diagram-style.md`.

The diagram is portrait by default: use cases are stacked in one column and actors stand at the sides (`"orientation": "landscape"` gives two columns). **Limits per diagram**: about 12 use cases and 6 actors. A larger system gets one overview diagram of packages (areas of the system) and one diagram per package.

## Checks
| Code | Check | Level |
|---|---|---|
| UCM-01 | Every actor is a role outside the system; no actor is a part of the system itself (a database, a screen) | M |
| UCM-02 | Every use case is a goal of an actor, named verb + object, and gives a result of value | M |
| UCM-03 | Every use case has at least one actor, and every actor has at least one use case. A use case reached only through «include» or «extend» needs no actor of its own: it is reached through the use case that refers to it | M |
| UCM-04 | Steps are not drawn as use cases ("Log in", "Enter the address", "Click save") | M |
| UCM-05 | «include» is used only for behaviour shared by two or more use cases; «extend» only for optional behaviour with a stated condition | m |
| UCM-06 | The system boundary is drawn and named; what is out of scope is listed | M |
| UCM-07 | Supporting systems the solution depends on are shown as actors | M |
| UCM-08 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Use case | "Refund processing" | "Ask for a refund" (Customer), "Decide a refund" (Support agent) |
| Steps as use cases | "Log in" → "Open the order" → "Click Refund" joined by arrows | One use case "Ask for a refund"; the steps are written in `xnm-use-case-writer` |
| Actor | "Database", "Admin screen" | "Support agent", "Payment provider" |
| Relations | Ten «include» arrows that cut every use case into its steps | One «include» to "Check the order", shared by two use cases |
| Scope | No boundary | Box "Online shop"; out of scope: "Changing the delivery address after dispatch (handled by the carrier)" |

## Output
```
# Use-case model – <system> – v<n> – <date>
## Diagram
<the SVG or PNG file, or the Mermaid source>

## Actors
| Actor | Kind (primary / supporting) | Person, system, device or time | What they are responsible for |

## Use cases
| ID | Use case | Primary actor | Goal in one sentence | Supporting actors | Priority (Must / Should / Could / Won't this time) | Related process step or requirement |

## Out of scope
## Open questions
```
Use IDs in the form `UC-<FEAT>-<nn>` so that `xnm-use-case-writer` and `xnm-spec-traceability` can refer to them.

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

## File: `scripts/usecase_diagram.py`

```python
#!/usr/bin/env python3
"""Draw a UML use-case diagram as SVG from a small JSON description.

Usage:  python usecase_diagram.py model.json model.svg

The JSON file:
{
  "title": "Shop: orders and refunds",
  "subtitle": "System use cases · v0.3",                         (optional)
  "system": "Online shop",
  "actors": [
    {"id": "cust", "name": "Customer"},                           side "left" by default
    {"id": "pay",  "name": "Payment provider", "side": "right", "kind": "system"}
  ],
  "usecases": [{"id": "uc1", "name": "Place an order"}, {"id": "uc5", "name": "Check the order"}],
  "links": [["cust", "uc1"], ["pay", "uc1"]],
  "relations": [{"from": "uc3", "to": "uc5", "type": "include"}, {"from": "uc6", "to": "uc3", "type": "extend"}],
  "generalizations": [["vip", "cust"]]                            (optional: child actor, parent actor)
}
People are drawn as stick figures; an actor with "kind": "system" is drawn as a box marked «system».
By default the diagram is portrait: the use cases are stacked in one column in the order given, so that it fits a tall page
or a phone screen; list a use case that others include just after the ones that include it. Add "orientation": "landscape"
to put the use cases reached only through «include» or «extend» in a second column. Put primary actors on the left and
supporting actors and systems on the right. Only the Python standard library is used.
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
"""
import json
import math
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#1B2538", "#5A6678", "#475467"
FILL, STROKE, BOX, BOX_EDGE = "#EAF2FF", "#4A7BD0", "#F5F7FA", "#D3DAE4"
ACTOR, SYS = "#1B2538", "#1F8062"
HEAD_BG, AINK = "#26334A", "#17305C"
RX, RY, VGAP, COL_GAP, ACTOR_W, PAD, TOP = 96, 28, 22, 96, 150, 24, 64
LANE = 70              # distance between two lanes of relations: wider than a label


def wrap(text, per):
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


def text_block(x, y, lines, size=13, weight=400, fill=INK):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2
    return "".join('<text x="%.1f" y="%.1f" font-size="%d" font-weight="%d" fill="%s" text-anchor="middle" dominant-baseline="central">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, escape(t)) for i, t in enumerate(lines))


def edge_of_ellipse(cx, cy, tx, ty):
    """Point on the ellipse (cx, cy, RX, RY) towards (tx, ty)."""
    dx, dy = tx - cx, ty - cy
    k = 1 / math.sqrt((dx / RX) ** 2 + (dy / RY) ** 2) if (dx or dy) else 0
    return cx + dx * k, cy + dy * k


def spread(wanted, gap, lo):
    """Place items near the y they want, at least gap apart, top to bottom."""
    order = sorted(wanted, key=lambda k: wanted[k])
    pos, y = {}, lo
    for k in order:
        pos[k] = max(wanted[k], y)
        y = pos[k] + gap
    return pos


def draw(spec):
    actors, ucs = spec.get("actors", []), spec["usecases"]
    links = [tuple(l) for l in spec.get("links", [])]
    rels = spec.get("relations", [])
    uc_ids, actor_ids = {u["id"] for u in ucs}, {a["id"] for a in actors}
    for a, u in links:
        if a not in actor_ids or u not in uc_ids:
            sys.exit("link %s - %s names something that does not exist" % (a, u))
    for r in rels:
        if r["from"] not in uc_ids or r["to"] not in uc_ids or r["type"] not in ("include", "extend"):
            sys.exit("relation %s -> %s (%s) is not valid" % (r["from"], r["to"], r.get("type")))
    linked = {u for _, u in links}
    # Portrait (the default): every use case in one column, so the picture grows downwards and fits a tall page or a phone
    # screen. Landscape: use cases reached only through «include» or «extend» go in a second column.
    if spec.get("orientation", "portrait") == "landscape":
        primary = [u for u in ucs if u["id"] in linked] or ucs
    else:
        primary = list(ucs)
    secondary = [u for u in ucs if u not in primary]
    step = 2 * RY + VGAP
    y_first = TOP + 56 + RY
    pos = {}
    x1 = PAD + ACTOR_W + 40 + RX
    for i, u in enumerate(primary):
        pos[u["id"]] = (x1, y_first + i * step)
    x2 = x1 + 2 * RX + COL_GAP
    wanted = {}
    for u in secondary:
        near = [pos[r["to"] if r["from"] == u["id"] else r["from"]][1] for r in rels
                if u["id"] in (r["from"], r["to"]) and (r["to"] if r["from"] == u["id"] else r["from"]) in pos]
        wanted[u["id"]] = sum(near) / len(near) if near else y_first
    for k, y in spread(wanted, step, y_first).items():
        pos[k] = (x2, y)
    # relations inside one column run down a lane beside the column; two relations share a lane when their spans do not meet,
    # and lanes are far enough apart for a label to sit on its own line without touching the next one
    lane_of, spans = {}, []
    for k, r in enumerate(rels):
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        if abs(fx - tx) > 0.1:
            continue
        lo, hi = min(fy, ty) - 12, max(fy, ty) + 12
        for n, used in enumerate(spans):
            if all(hi < a or lo > b for a, b in used):
                used.append((lo, hi)); lane_of[k] = n
                break
        else:
            spans.append([(lo, hi)]); lane_of[k] = len(spans) - 1
    right_edge = (x2 if secondary else x1) + RX + 40 + (LANE * len(spans) + 14 if spans else 0)
    bottom = max(y for _, y in pos.values()) + RY + 32 + (22 if secondary else 0)
    box = (PAD + ACTOR_W, TOP, right_edge - PAD - ACTOR_W, bottom - TOP)
    sides = {"left": PAD + ACTOR_W / 2 - 10, "right": right_edge + ACTOR_W / 2 + 10}
    apos = {}
    for side in ("left", "right"):
        want = {}
        for a in actors:
            if a.get("side", "left") != side:
                continue
            ys = [pos[u][1] for x, u in links if x == a["id"]]
            want[a["id"]] = sum(ys) / len(ys) if ys else y_first
        for k, y in spread(want, 104, TOP + 50).items():
            apos[k] = (sides[side], y)
    has_right = any(a.get("side", "left") == "right" for a in actors)
    width = right_edge + (ACTOR_W + 20 if has_right else 0) + PAD
    height = max([bottom] + [y + 62 for _, y in apos.values()]) + PAD

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="open" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="9" markerHeight="9" orient="auto">'
           '<path d="M1 1L11 6L1 11" fill="none" stroke="%s" stroke-width="1.5"/></marker>'
           '<marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto">'
           '<path d="M1 1L11 6L1 11z" fill="#FFFFFF" stroke="%s" stroke-width="1.2"/></marker>'
           '<filter id="lift" x="-12%%" y="-22%%" width="124%%" height="156%%"><feGaussianBlur in="SourceAlpha" stdDeviation="2.4"/><feOffset dy="1.6" result="b"/>'
           '<feComponentTransfer><feFuncA type="linear" slope="0.14"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>' % (LINE, LINE),
           '<rect width="100%" height="100%" fill="#FFFFFF"/>',
           '<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", "")))]
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s" stroke="%s" stroke-width="1.2"/>' % (box + (BOX, BOX_EDGE)))
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="38" fill="%s"/>' % (box[0], box[1], box[2], HEAD_BG))
    out.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="%s" text-anchor="middle">%s</text>'
               % (box[0] + box[2] / 2, TOP + 24, "#FFFFFF", escape(spec.get("system", "System"))))
    def gaps(ys):
        """Heights at which a line can cross a column of use cases without passing behind one."""
        ys = sorted(ys)
        if not ys:
            return []
        return [ys[0] - RY - 18, ys[-1] + RY + 18] + [(p + q) / 2 for p, q in zip(ys, ys[1:]) if q - p >= 2 * RY + 30]
    col_y = {x1: [pos[u["id"]][1] for u in primary], x2: [pos[u["id"]][1] for u in secondary]}
    segs = []
    for a, u in links:                                   # associations first, under the shapes
        ax, ay = apos[a]
        ux, uy = pos[u]
        sx = ax + (26 if ux > ax else -26)
        other = x2 if ux == x1 else x1                   # the column the line would have to cross to reach the far side
        crosses = secondary and ((ax > ux and ux == x1) or (ax < ux and ux == x2))
        if crosses and col_y[other]:
            natural = uy + (ay - uy) * (other - ux) / (sx - ux)
            yg = min(gaps(col_y[other]), key=lambda y: abs(y - natural))
            near, far = (other - RX - 6, other + RX + 6) if ax > ux else (other + RX + 6, other - RX - 6)
            p1, p2 = (near, yg), (far, yg)
            pts = [(ux + (RX if ax > ux else -RX), uy), p1, p2, (sx, ay)]
        else:                                            # reach the side of the ellipse by a short level stub, so the slanted part stays outside the column
            edge = ux + (RX if ax > ux else -RX)
            pts = [(edge, uy), (edge + (20 if ax > ux else -20), uy), (sx, ay)]
        out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), LINE))
        segs.extend(zip(pts, pts[1:]))
    chips = []
    for k, r in enumerate(rels):                         # the level parts of the relations are lines a label must keep off as well
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        if k in lane_of:
            bx = fx + RX + 44 + LANE * lane_of[k]
            segs.extend([((fx + RX, fy), (bx, fy)), ((bx, ty), (tx + RX, ty))])

    def clear(mx, my, hw):
        x1_, y1_, x2_, y2_ = mx - hw - 3, my - 12, mx + hw + 3, my + 12
        for (ax, ay), (bx_, by) in segs:
            steps = max(2, int((abs(bx_ - ax) + abs(by - ay)) / 4))
            if any(x1_ < ax + (bx_ - ax) * s / steps < x2_ and y1_ < ay + (by - ay) * s / steps < y2_ for s in range(steps + 1)):
                return False
        return not any(abs(mx - x) < hw + w + 2 and abs(my - y) < 21 for x, y, w, _ in chips)
    for k, r in enumerate(rels):
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        label = "«%s»" % r["type"]
        if abs(fx - tx) < 0.1:                           # same column: go round the right side, never behind the use cases between
            bx = fx + RX + 44 + LANE * lane_of[k]
            d = "M%.1f %.1f H%.1f V%.1f H%.1f" % (fx + RX, fy, bx, ty, tx + RX)
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="6 4" stroke-linejoin="round" marker-end="url(#open)"/>' % (d, LINE))
            mx, hw = bx, len(label) * 3.4 + 6               # the label sits on its own line, at a height where it covers no other line
            mid, lo, hi = (fy + ty) / 2, min(fy, ty) + 16, max(fy, ty) - 16
            places = sorted((y for y in range(int(lo), int(hi) + 1, 4)), key=lambda y: abs(y - mid)) or [mid]
            my = next((y for y in places if clear(mx, y, hw)), mid)
        else:
            sx, sy = edge_of_ellipse(fx, fy, tx, ty)
            ex, ey = edge_of_ellipse(tx, ty, fx, fy)
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#open)"/>' % (sx, sy, ex, ey, LINE))
            mx, my = (sx + ex) / 2, (sy + ey) / 2
        hw = len(label) * 3.4 + 6
        chips.append((mx, my, hw, label))
    for mx, my, hw, label in chips:                      # the chips go on top of every line
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="4" fill="#FFFFFF" fill-opacity="0.9"/>' % (mx - hw, my - 9, 2 * hw))
        out.append('<text x="%.1f" y="%.1f" font-size="11.5" fill="%s" text-anchor="middle" dominant-baseline="central">%s</text>' % (mx, my, INK, escape(label)))
    for child, parent in spec.get("generalizations", []):
        (cx, cy), (px, py) = apos[child], apos[parent]
        if abs(cx - px) < 1:                             # one above the other: go round the outer side, never through a figure or its name
            o = -1 if cx < box[0] + box[2] / 2 else 1
            reach = max(len(s) for a in actors if a["id"] in (child, parent) for s in wrap(a["name"], 18)) * 3.6 + 10
            ox = cx + o * max(34, reach)
            ox = max(8, ox) if o < 0 else min(width - 8, ox)
            d = "M%.1f %.1f H%.1f V%.1f H%.1f" % (cx + o * 16, cy - 6, ox, py - 6, px + o * 17)
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linejoin="round" marker-end="url(#tri)"/>' % (d, LINE))
        else:                                            # side by side: a level or slanted line between the two figures, at arm height
            o = 1 if px > cx else -1
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6" marker-end="url(#tri)"/>' % (cx + o * 16, cy - 6, px - o * 17, py - 6, LINE))
    for u in ucs:
        x, y = pos[u["id"]]
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x, y, RX, RY, FILL, STROKE))
        name, size = wrap(u["name"], 22), 13
        if len(name) > 2:                                # a long name gets smaller type on three lines; longer is refused, never cut
            name, size = wrap(u["name"], 26), 11
        if len(name) > 3:
            sys.exit("use case '%s': the name is too long to fit (about 70 characters at most); shorten it" % u["id"])
        out.append(text_block(x, y, name, size, 600, AINK))
    for a in actors:
        x, y = apos[a["id"]]
        if a.get("kind") == "system":
            out.append('<rect x="%.1f" y="%.1f" width="52" height="40" rx="4" fill="#E2F5ED" stroke="%s" stroke-width="1.6"/>' % (x - 26, y - 20, SYS))
            out.append('<text x="%.1f" y="%.1f" font-size="9.5" font-weight="600" fill="%s" text-anchor="middle" dominant-baseline="central">«system»</text>' % (x, y, INK))
            label_y = y + 36
        else:
            out.append('<g stroke="%s" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                       '<circle cx="%.1f" cy="%.1f" r="8" fill="#FFFFFF"/><path d="M%.1f %.1fv22M%.1f %.1fh24M%.1f %.1fl-10 16M%.1f %.1fl10 16"/></g>'
                       % (ACTOR, x, y - 24, x, y - 16, x - 12, y - 6, x, y + 6, x, y + 6))
            label_y = y + 38
        out.append(text_block(x, label_y + 6 * (len(wrap(a["name"], 18)) - 1), wrap(a["name"], 18), 12.5, 600))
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
