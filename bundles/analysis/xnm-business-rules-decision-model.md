# xnm-business-rules-decision-model

> Find, write and test business rules, and model decisions as decision tables. Use when behaviour depends on policy: who is eligible, what is allowed, how a price or limit is set. Not for requirements in general (use xnm-requirements-analysis) or the error and edge situations of a flow (use xnm-abnormal-case-finder).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Business Rules and Decision Model

Use when what the product must do depends on policy. A rule is a statement the business would keep even if the process or the software changed. Keeping rules out of process diagrams and screens, in one catalogue, is what lets them change without redrawing everything.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-business-rules-decision-model.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- Sources that hold rules: policies, terms, procedures, contracts, the decision steps of a process model, validations in an existing product, what experienced staff say.
- The decisions the team needs to get right.

## Method
1. **Harvest.** Read the sources and mark every statement that constrains or decides something: "must", "may not", "only if", "at most", "is calculated as", "is considered". In a process model, every decision diamond and every "check" step hides at least one rule.
2. **Sort each rule** into a kind:

   | Kind | What it does | Example |
   |---|---|---|
   | Definition | Says what a term means | "An order is late when it is not delivered by the promised date." |
   | Constraint | Says what must or must not be true | "A refund must not exceed the amount paid." |
   | Derivation | Says how a value is worked out | "The refund amount is the price of the returned items less any discount used." |
   | Decision | Gives an outcome from several conditions | "Whether a refund is approved automatically, by an agent, or refused." |
   | Authorisation | Says who may do what | "Only a team lead may approve a refund above the agent limit." |

3. **Write each rule** as one sentence that is: about one thing; stated in business terms from the `xnm-domain-model`; testable with a yes or no; free of how it is enforced (no screen, button or system name). Give it an ID `BR-<AREA>-<nn>`, its source, its owner (who may change it) and what happens when it is broken, if the source says.
4. **Model each decision as a table.** For a decision with two or more conditions:
   - list the conditions (inputs), each with its possible values, covering every case without overlap ("0–30 days", "31 days or more");
   - list the outcomes;
   - write one row per combination that matters; use "–" for "any" to merge rows with the same outcome;
   - state the hit policy: exactly one row applies (unique), or the first matching row applies (ordered).
5. **Test the table.**
   - Complete: count the combinations (the product of the number of values of each condition) and check each is covered by a row. A missing combination is a question for the owner, never a row you fill in.
   - Consistent: no two rows match the same case with different outcomes, unless the table is ordered.
   - Boundaries: each limit says which side the limit itself falls on ("30 days or fewer").
6. **Find the conflicts** between rules from different sources, and rules that no one owns. List them with who decides.
7. **Link** each rule to the process step, use case or requirement that applies it, so that a change of rule shows what it touches.

## Example of a decision table
Decision: how a refund request is handled. Hit policy: unique.

| # | Days since delivery | Amount | Item returned | Outcome |
|---|---|---|---|---|
| 1 | 0–30 | up to the agent limit | yes | Approve automatically |
| 2 | 0–30 | up to the agent limit | no | Agent decides |
| 3 | 0–30 | above the agent limit | – | Team lead decides |
| 4 | 31 or more | – | – | Refuse, offer support |

Completeness: 2 × 2 × 2 = 8 combinations; rows 1 and 2 cover one each, row 3 covers two, row 4 covers four: 8 of 8. Open boundary: is day 30 counted from delivery or from dispatch? (owner: head of operations).

## Checks
| Code | Check | Level |
|---|---|---|
| BRL-01 | Every rule is one testable sentence in business terms, with an ID, a kind, a source and an owner | M |
| BRL-02 | No rule describes how it is enforced (a screen, a field, a system) | m |
| BRL-03 | Every decision with two or more conditions has a decision table with a stated hit policy | M |
| BRL-04 | Every table is complete: the count of combinations is shown, and each is covered or listed as a question | C |
| BRL-05 | No two rows of a unique table match the same case | C |
| BRL-06 | Every limit says on which side the limit value falls, and in what unit | M |
| BRL-07 | Conflicts between sources are listed with who decides, not resolved by the analyst | C |
| BRL-08 | No rule or row was invented to fill a gap | C |
| BRL-09 | Each rule is linked to where it is applied | m |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Rule | "Refunds are handled according to policy." | "BR-RFD-03 A refund must not exceed the amount paid for the returned items. Source: refund policy §2. Owner: finance lead." |
| Enforcement mixed in | "The Refund button is disabled after 30 days." | "BR-RFD-01 A refund may be requested up to 30 days after delivery." The button is a design decision that applies it. |
| Decision | A paragraph of "if … unless … except when …" | The four-row table above, with 8 of 8 combinations covered |
| Boundary | "within 30 days" | "30 days or fewer after the delivery date, in the customer's time zone: not decided, question 2" |
| Gap | A row added for "amount above the limit and item not returned" from common sense | "Row missing for … Who decides? Until then the outcome is not defined." |

## Output
```
# Business rules – <area> – v<n> – <date>
Sources read: …

## Rule catalogue
| ID | Kind | Rule | Source | Owner | When broken | Applied in (process step, UC, REQ) |

## Decision tables
### <Decision name> – hit policy: <unique | ordered>
| # | <condition 1> | <condition 2> | … | Outcome |
Completeness: <n of n combinations> · Boundaries checked: …

## Conflicts, gaps and open questions
| # | Type | What | Who decides |
```
Rules feed the validations and messages of `xnm-spec-writer`, the wording of errors in `xnm-ux-writing`, and the test cases of the team.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
