---
name: xnm-domain-model
description: "Build the domain model of a product: its business entities and how they relate, as a UML class diagram with a glossary, and an ERD when asked; also the quality, origin and move of data. Use when one word means two things, or before designing screens, forms or an API. Not for the menu and page structure (xnm-information-architecture) or the states an object passes through (xnm-state-machine-model)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
