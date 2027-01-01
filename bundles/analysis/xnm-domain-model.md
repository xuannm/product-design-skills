# xnm-domain-model

> Build the domain model of a product: its business entities and how they relate, as a UML class diagram with a glossary, and an ERD when asked; also the quality, origin and move of data. Use when one word means two things, or before designing screens, forms or an API. Not for the menu and page structure (xnm-information-architecture) or the states an object passes through (xnm-state-machine-model).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Domain Model

Use to fix what the business things are and how they relate, in the language of the business. This is a model of the problem, not a database design: no keys, no tables, no technical types. An ERD or data model is asked for, or data are stored, moved, joined or reported: build this model first, then go on with `references/erd.md`, which adds keys, history and the end of life; DOM-06 then holds for the domain model only. Are existing data good enough, where do they come from, who owns them, can they be moved: `references/data-in-use.md`, without a model first.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-domain-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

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

## File: `references/data-in-use.md`

# Data: good enough for what, from where, whose?

Read when a decision, report, rule, move to a new system or AI feature rests on data that exist, when two lists show two figures, or when nobody knows where a value comes from. Structure and keys: `erd.md`. What the law allows: `xnm-privacy-pack`, where it is there.

## Method
1. **Use first.** Data are not good or bad, but good enough for a use or not. Name the use, the few fields it hangs on, and what a wrong, missing or late value does there. An address for a statistic and for a delivery need two standards.
2. **Ask on six sides,** only those that matter for the use, each as something that can be counted:

   | Side | Test, for example | Trap |
   |---|---|---|
   | There | Share of returns with a reason | Filled in with "other", "-", 01.01.1900 |
   | True | Compare a sample with the thing itself | Right form, wrong content: only the world shows it |
   | In the right form | Date, code, unit, range | Says nothing about true |
   | Once | Same person, two records | Merging two different people is worse than a double |
   | Agrees | Paid here, open there | Different moments or definitions, no fault at all |
   | In time | How old is it when it is used? | Date of entry taken for the date of the event |

   The line between good enough and not is set by the owner of the use, from what a mistake costs. A total over all sides hides the one that matters. Who is missing from the data as a group? That is a finding, not a percentage.
3. **Follow it back** for each field that matters: who enters it, when, why, what do they gain by doing it well → where it is changed, joined, rounded, shortened → where it is read. At each station: what may be lost or change its meaning? Two figures for one thing: compare definition, moment, filter and source, in that order, before anybody searches for a fault.
4. **One place that counts** for each fact; the others are copies with their age. If two places may change it: who wins, and who hears of it? Nobody decided: open question.
5. **Two owners:** one for the **meaning** (what the word and the values mean, who may change that) and one for the **content** (that it is right, and is put right). "IT" owns neither; it runs the store.
6. **Mend at the source.** Cleaning afterwards comes back every month. Usual causes: the field is mandatory at a moment when nobody can know it · no value for "not known" · the one who enters it has no use of it · two meanings in one field. Remedy in the form (`xnm-form-design`), rule or role, then clean once.
7. **Moving data:** which records, from when · each old value to a new one, and what has none · doubles, open cases, history · who may decide in doubt · counts and sums before and after, and a sample compared by those who know the cases · what happens to what fails, and the way back. A trial with real, permitted data comes before the day.
8. **Requirement:** field, use, test, limit, who sees it when it is missed, and what the system then does: refuse, mark, or go on. Example: "The delivery date is present in at least 98 of 100 closed orders each week. Missing: the order appears in the list of the shift lead and in no average." The figure comes from the owner.

## Checks
| Code | Check | Level |
|---|---|---|
| DOM-16 | Quality is judged for a named use and field, with a count or a sample; "good" and "poor" do not stand alone | M |
| DOM-17 | Form and truth are apart: nothing is called correct because it is valid | M; C for money, rights or safety |
| DOM-18 | For each fact that matters: where it arises, which place counts, who owns meaning and content, or an open question | M |
| DOM-19 | Before a move: every value has a target or a rule, and counts, sums and a sample are compared | C |

## Answer
Verdict: for this use good enough, on condition, not, or not known. Then `| Field | Used for | Side | Found (how many looked at) | Needed, by whom | Cause | Remedy, owner |`, the way of the data, what was not looked at. Never write a share nobody has counted.

**Sources:** the six sides follow the dimensions of DAMA UK as the UK Government Data Quality Hub explains them ("Meet the data quality dimensions", gov.uk), in our words. Tests, traps, owners and moving are our own.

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

## File: `references/erd.md`

# ERD: from the domain model to the logical data model

Read when an ERD or data model is asked for, or when data are stored, moved, joined or reported and it matters what identifies a thing and what happened when. The domain model comes first and stays free of keys. The ERD adds keys and rules of existence. Types, indexes and tables of a particular database are the work of engineering.

## Method
1. **Identity.** For each entity: by what does the business tell two of them apart? A business key is unique, known when the thing is created, never changes and is never given again. Email, phone and name fail this. If nothing passes: a neutral key, with the rule that finds doubles beside it.
2. **How many, and when.** Ask minimum and maximum at both ends, each twice: **at one moment, and over time.** "A customer has one address" is mostly one now and several over the years. Then the link carries from and to, or the loss of the past is decided by somebody.
3. **Many to many** becomes an entity of its own, with its facts and its own rule of uniqueness (may the same student enrol twice in one course?).
4. **One fact in one place.** Every fact depends on the key, the whole key and nothing but the key. Lists in a field, numbered fields (phone1, phone2) and a fact about another entity move out. A deliberate copy names its reason and who keeps it equal.
5. **Copy what was agreed.** Price, tax rate, address and terms on an order are facts of that order, taken at that time: they do not change with the product or the customer. Values that can be worked out are not stored, unless they must stay as they were.
6. **Kinds of a thing:** can one be two kinds at once? must it be one of them? can it change its kind? Kinds that differ only in a status are no kinds.
7. **Trees** (category in category, manager of a manager): how deep, one parent or several, no circle, what happens to the children when the parent goes.
8. **Why empty?** Not yet known, does not apply and not wanted to say are three things. One empty field for all three makes rules and reports wrong.
9. **End of life.** What happens to the parts when the whole goes: forbidden, go with it, stay without it? Archived or erased, after how long, on whose word? Mark personal data (`xnm-privacy-pack` where it is there). Something that others refer to is ended, not deleted; its personal data are still erased or made unrecognisable when their time is over. What must be kept, and how long: a question for whoever is responsible for privacy.
10. **Lists of codes:** who owns them, valid from and to; a withdrawn code stays readable in old records.
11. **Units:** an amount has its currency, a measure its unit, a moment its time zone; a day (a birthday) has none.

## Two traps
- **Fan:** one entity has two "many" sides (a branch has staff, a branch has customers). Joined through the branch, every member of staff seems to serve every customer. If the question matters, the direct relation is missing.
- **Gap in the chain:** a path runs over an optional relation (region, branch, order where an order may have no branch). Orders without a branch vanish from the total of the region.

## Try it with records
Write down some records, odd ones too: the correction, the return in parts, the merged customer, the thing that changed owner. Then ask the model the questions of the reports and rules it has to answer. A question it cannot answer is a finding.

## Drawing
Theme and rules: `diagram-style.md`. At most about 12 entities.
```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ ORDER_LINE : contains
  PRODUCT ||--o{ ORDER_LINE : "is sold as"
  CUSTOMER {
    string customerNumber PK
    string email "may change"
  }
  ORDER {
    string orderNumber PK
    string customerNumber FK
    datetime placedAt
    string currency
  }
  ORDER_LINE {
    string orderNumber PK, FK
    int lineNumber PK
    string sku FK
    int quantity
    decimal agreedUnitPrice "at the time of the order"
  }
  PRODUCT {
    string sku PK
    decimal listPrice "today"
  }
```
Ends of a line: `||` exactly one · `|o` none or one · `|{` one or more · `o{` none or more. The symbol stands beside the entity it counts.

## Checks
| Code | Check | Level |
|---|---|---|
| DOM-10 | Every entity has a key that passes the test of step 1, or a neutral key with a rule against doubles | C |
| DOM-11 | How many is stated at both ends, at one moment and over time | M |
| DOM-12 | No many-to-many is left without its entity; each fact stands in one place or the copy has a reason and a keeper | M |
| DOM-13 | What was agreed at a time is kept as it was then | C |
| DOM-14 | End of life is stated for every relation: forbidden, with it, stays | M |
| DOM-15 | Tried with records and with the questions of the reports; what fails is listed | M |

## Output
Diagram, then to the data dictionary the columns `Key`, `May be empty, why`, `History kept`, `Owner`, `Personal data`; then `| Relation | At one moment | Over time | When the parent ends | Source |`; copies on purpose; open questions.

**Sources:** P. Chen, the entity-relationship model; E. F. Codd and W. Kent for the normal forms; crow's foot notation. The method and the checks are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
