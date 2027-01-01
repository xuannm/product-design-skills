# xnm-sequence-model

> Model one scenario as a UML sequence diagram with an interface list and failure handling. Use to see how a use case runs across an app, services and outside parties, and to find missing answers and error paths. Not for who does which step across roles (xnm-business-process-model) or the statuses of one object (xnm-state-machine-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Sequence Model

Use when one scenario crosses several parties and the team needs to see the exchanges in time order: who asks whom for what, what comes back, and what happens when it does not.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-sequence-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- One scenario: a use case flow from `xnm-use-case-writer`, a path through the process model, or a description of an integration.
- The parties involved, as far as known. Ask engineering for the real ones; do not invent services.

## Method
1. **Pick one scenario and one level.** Business level: the participants are people, the system as one box, and outside parties. System level: the system is opened into its main parts (app, back-end, each outside service). Do not mix levels in one diagram.
2. **List the participants** left to right in the order they first take part: the actor who starts it first, then the system, then the parties it calls.
3. **Write the main flow** as messages in time order. Each message is `sender → receiver: what is asked or told`, named by its meaning ("Create the refund"), not by a technical endpoint unless the diagram is for an interface agreement.
4. **Give every request its answer.** For each message ask: does the sender wait for a result (synchronous) or carry on (asynchronous)? What comes back on success?
5. **Add what can differ**, using frames:
   - `alt`: alternatives with a condition each (accepted / rejected);
   - `opt`: a part that happens only under a condition;
   - `loop`: repetition with its limit;
   - `par`: parts that run at the same time.
   Keep frames shallow: more than two levels of nesting means the scenario should be split.
6. **Ask the failure questions** of every message that crosses a boundary: what if there is no answer (timeout)? what if the answer is an error? what if it arrives twice or late? what does the person who started the scenario see meanwhile? Each answer is either in a source, or it goes to the open questions. Do not decide the behaviour yourself.
7. **Fill the interface list**: for each exchange between two parties, what data goes each way, and who owns the interface.
8. **Draw**, look at the result, and correct it.

## Drawing the diagram
Read `references/diagram-style.md` first. Use a Mermaid sequence diagram with the shared theme:
```mermaid
sequenceDiagram
  autonumber
  actor C as Customer
  participant A as Shop app
  participant O as Order service
  participant P as Payment provider
  C->>A: Ask for a refund
  A->>O: Check the order
  alt Not eligible
    O-->>A: Not eligible (reason)
    A-->>C: Explain why, offer support
  else Eligible
    O-->>A: Eligible
    A->>P: Create the refund
    alt Refund accepted
      P-->>A: Accepted
      A-->>C: Refund on its way
    else Refund rejected
      P-->>A: Rejected (reason)
      A-->>C: Explain, offer support
    else No answer within the time limit
      A-->>C: Refund pending, we will confirm
    end
  end
```
- Left out here to stay short: no answer from the order service. It stands in the failure table.
- Solid arrow for a request, dashed arrow for an answer; `actor` for people, `participant` for systems.
- Number the messages (`autonumber`) so that the text and the interface list can refer to them.
- At most about 4 participants in one diagram, so that it stays narrow enough for a tall page or a phone screen (6 when the user asks for a wide one), and about 15 messages. A longer scenario is cut at a natural hand-over into two diagrams.
- Message labels are a few words; details go in the interface list.

## Checks
| Code | Check | Level |
|---|---|---|
| SEQ-01 | One scenario, one level of detail, named in the title | M |
| SEQ-02 | Every participant is real: a role, or a system or service confirmed by a source or by engineering | C |
| SEQ-03 | Every request that expects a result has its answer, or is marked asynchronous | M |
| SEQ-04 | Every message crossing a boundary has its failure answers (no answer, error, late or repeated) from a source, or an open question | C |
| SEQ-05 | Every `alt` branch has a condition, and the conditions cover every case | M |
| SEQ-06 | Every `loop` has a limit | M |
| SEQ-07 | The person who started the scenario gets an outcome on every path | C |
| SEQ-08 | Each exchange is in the interface list with its data and its owner | M |
| SEQ-09 | The diagram has been looked at after drawing, and follows `references/diagram-style.md` | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Scope | "Refund sequence" mixing agents, services and database tables | "Customer asks for a refund: accepted and rejected (system level)" |
| Message | "POST /v2/rfd" or "data" | "Create the refund (order, amount, reason)" |
| Answer | Requests with no return arrows | "Accepted" and "Rejected (reason)" in an `alt` frame |
| Failure | Only the success path | A branch "No answer within the time limit", and the open question "How long is the limit, and who retries?" |
| Invented | A "Notification service" nobody mentioned | "Open question: which system sends the confirmation email?" |

## Output
```
# Sequence model – <scenario> – <business | system> level – v<n> – <date>
Source scenario: <UC or process step> · Confirmed by engineering: <name, date> | Unconfirmed

## Diagram
<Mermaid source, and the rendered image where a renderer exists>

## Interface list
| Msg # | From → To | Purpose | Data sent | Data returned | Sync / async | Owner |

## Failure handling
| Msg # | No answer | Error | Late or repeated | What the user sees | Source |

## Open questions
```
The failure rows feed `xnm-abnormal-case-finder` and the error states of `xnm-spec-writer`.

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
