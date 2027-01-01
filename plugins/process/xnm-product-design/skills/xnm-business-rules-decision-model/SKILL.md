---
name: xnm-business-rules-decision-model
description: "Find, write and test business rules, and model decisions as decision tables or in DMN. Use when behaviour depends on policy: who is eligible, what is allowed, how a price or limit is set. Not for requirements in general (xnm-requirements-analysis) or the error and edge situations of a flow (xnm-abnormal-case-finder)."
user-invocable: false
---

# Business Rules and Decision Model

Use when what the product must do depends on policy. A rule is a statement the business would keep even if the process or the software changed. Keeping rules out of process diagrams and screens, in one catalogue, is what lets them change without redrawing everything.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-business-rules-decision-model.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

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

3. **Write each rule** as one sentence that is: about one thing; stated in business terms from the `xnm-domain-model`; testable with a yes or no; free of how it is enforced (no screen, button or system name). Give it an ID `BR-<AREA>-<nn>`, its source, its owner (who may change it), what happens when it is broken, if the source says, and from when it holds. A changed rule keeps its ID and gets a new line with its own dates: old cases are still judged by the old one, unless its owner says otherwise.
4. **Model each decision as a table.** For a decision with two or more conditions:
   - list the conditions (inputs), each with its possible values, covering every case without overlap ("0–30 days", "31 days or more");
   - list the outcomes;
   - write one row per combination that matters; use "–" for "any" to merge rows with the same outcome;
   - state the hit policy: exactly one row applies (unique), or the first matching row applies (ordered).
5. **Test the table.**
   - Complete: count the combinations (the product of the number of values of each condition) and check each is covered by a row. A missing combination is a question for the owner, with the outcome you propose; in the table it is marked `proposed`, never given as a rule.
   - Consistent: no two rows match the same case with different outcomes, unless the table is ordered.
   - Boundaries: each limit says which side the limit itself falls on ("30 days or fewer").
   - Where code can run, let `scripts/decision_table.py` find gaps and overlaps (form of the file: `references/dmn.md`); by hand only for a small table.
   DMN is asked for, one decision needs another, several rows may apply, an input can be unknown, or rules change while cases run: `references/dmn.md`.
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
| BRL-08 | No rule or row was invented to fill a gap; a proposed one is marked | C |
| BRL-09 | Each rule is linked to where it is applied | m |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Rule | "Refunds are handled according to policy." | "BR-RFD-03 A refund must not exceed the amount paid for the returned items. Source: refund policy §2. Owner: finance lead." |
| Enforcement mixed in | "The Refund button is disabled after 30 days." | "BR-RFD-01 A refund may be requested up to 30 days after delivery." The button is a design decision that applies it. |
| Decision | A paragraph of "if … unless … except when …" | The four-row table above, with 8 of 8 combinations covered |
| Boundary | "within 30 days" | "30 days or fewer after the delivery date, in the customer's time zone: not decided, question 2" |
| Gap | A row added for "amount above the limit and item not returned" from common sense | "Row 5, `proposed`: agent decides. No source covers it; head of operations confirms." |

## Output
```
# Business rules – <area> – v<n> – <date>
Sources read: …

## Rule catalogue
| ID | Kind | Rule | Source, or proposed | Owner | When broken | Applied in (process step, UC, REQ) |
A rule that changes: also valid from – to, by which date of the case.

## Decision tables
### <Decision name> – hit policy: <unique | ordered>
| # | <condition 1> | <condition 2> | … | Outcome |
Owner: … · only if it changes: valid from – to, by which date of the case (event, application, decision)
Completeness: <n of n combinations> · Boundaries checked: …

## Conflicts, gaps and open questions
| # | Type | What | Proposed | Who decides | Until |
```
Rules feed the validations and messages of `xnm-spec-writer`, the wording of errors in `xnm-ux-writing`, and the test cases of the team.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
