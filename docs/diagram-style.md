# Diagram style

One style for every diagram this library draws, so that a set of models reads as one document. This file is the single source: `tools/sync_skills.py` copies it into the `references/` folder of each skill that draws diagrams. Edit it here, never in a skill.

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
