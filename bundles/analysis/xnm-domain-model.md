# xnm-domain-model

> Build the domain model of a product: its business entities and how they relate, as a UML class diagram with a glossary. Use when one word means two things, or before designing screens, forms or an API. Not for the menu and page structure (xnm-information-architecture) or the states an object passes through (xnm-state-machine-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Domain Model

Use to fix what the business things are and how they relate, in the language of the business. This is a model of the problem, not a database design: no keys, no tables, no technical types.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-domain-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Inputs
- Requirements, a process model, use cases, existing screens or forms, sample records, a glossary if one exists.
- The scope: which part of the business this model covers.

## Method
1. **Collect the nouns** from the sources: every thing the business names, counts, tracks or decides about. Keep the source of each.
2. **Sort them.** For each noun decide: an entity (has its own identity and life: "Order"), an attribute of an entity (a fact about it: "order date"), a role an entity plays ("Buyer" is a Customer in an order), a state ("cancelled order" is an Order in a state: `xnm-state-machine-model`), a synonym of another noun, or outside the scope.
3. **Define each entity** in one sentence a business person would accept, with an example and a counter-example. If two people define it differently, that is a finding: record both and who decides.
4. **Relate the entities.** For each pair that belongs together, name the relation with a verb read in one direction ("Customer places Order") and give the multiplicity at both ends by asking two questions: can an A exist with no B? can an A have more than one B? Write `1`, `0..1`, `1..*` or `0..*`.
5. **Choose the kind of relation** only where it matters:
   - association: the default;
   - composition (filled diamond): the part cannot exist without the whole and is removed with it (Order and its lines);
   - generalisation (hollow triangle): "is a kind of"; use it only when the kinds share attributes and differ in others or in behaviour;
   - an association that carries its own facts becomes an entity ("Enrolment" between Student and Course).
6. **List the attributes** the business needs, by business name. Mark the ones that identify the entity for a person ("order number"). Leave out technical IDs and derived values, or mark the derived ones with `/`.
7. **Check the model against the use cases**: every use case can be told using these entities, and every entity is created, read, changed and ended by some use case. An entity nobody creates or nobody uses is a gap or does not belong.
8. **Draw**, look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first. Use a Mermaid class diagram with the shared theme:
```mermaid
classDiagram
  direction TB
  class Customer {
    name
    email
  }
  class Order {
    orderNumber
    placedOn
    /total
  }
  class OrderLine {
    quantity
    unitPrice
  }
  class Product {
    sku
    name
  }
  class Refund {
    amount
    reason
  }
  Customer "1" --> "0..*" Order : places
  Order "1" *-- "1..*" OrderLine : contains
  OrderLine "0..*" --> "1" Product : refers to
  Order "1" --> "0..*" Refund : may have
```
- Entity names are singular nouns in the business's own words; attributes are business names with no types unless the type is a business fact (a currency, a date).
- Every relation has a verb and a multiplicity at both ends. Lay the diagram out top to bottom (`direction TB`), so that it fits a tall page or a phone screen.
- No operations, visibility signs or technical classes (managers, controllers, tables).
- At most about 12 entities per diagram; a larger domain gets one overview of the main entities and one diagram per area.

## Checks
| Code | Check | Level |
|---|---|---|
| DOM-01 | Every entity has a one-sentence definition, an example and a source | M |
| DOM-02 | One name per concept and one concept per name; synonyms are listed in the glossary and point to the chosen term | M |
| DOM-03 | Every relation has a verb and a multiplicity at both ends, each confirmed by the two questions | M |
| DOM-04 | No state, role or attribute is drawn as an entity; no entity hides inside an attribute (an address used as free text where it has parts the business needs) | M |
| DOM-05 | Generalisation is used only for "is a kind of", never for "has a" or "is in state" | M |
| DOM-06 | The model holds no technical design: no keys, tables, types of a programming language or classes that only exist in code | m |
| DOM-07 | Every entity is created, used and ended by some use case or process step | M |
| DOM-08 | Disagreements about a definition are recorded with who decides, not settled by the analyst | C |
| DOM-09 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Definition | "Order: an order." | "Order: a customer's request to buy one or more products at agreed prices. Example: #10482 with two lines. Not an order: a basket that was never checked out." |
| Multiplicity | A line between Order and Refund | "Order 1 → 0..* Refund: an order may have several partial refunds (source: finance lead); a refund belongs to exactly one order." |
| State as entity | Entities "PendingOrder", "PaidOrder", "CancelledOrder" | One entity "Order" with a status; the states are in `xnm-state-machine-model` |
| Technical | "tbl_order", "order_id: int", "OrderManager" | "Order", identified by "order number" |
| Synonyms | "Client", "Customer", "Buyer" and "Account" used freely | Glossary: "Customer (chosen). Client: synonym, used by sales. Buyer: the role a Customer plays in an Order. Account: a different thing, see its entry." |

## Output
```
# Domain model – <area> – v<n> – <date>
## Diagram
<Mermaid source, and the rendered image where a renderer exists>

## Glossary
| Term | Definition | Example · counter-example | Synonyms | Source |

## Data dictionary
| Entity | Attribute | Meaning | Format or allowed values | Required | Identifies the entity | Source |

## Relations
| From | Verb | To | Multiplicity (from · to) | Rule or note |

## Disagreements and open questions
| # | What | Views | Who decides |
```
The glossary feeds the terminology work in `xnm-ux-writing`; the entities and their attributes feed forms and lists in the design, and `xnm-spec-writer`.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
