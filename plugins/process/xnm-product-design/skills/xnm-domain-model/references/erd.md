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
