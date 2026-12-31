# DMN: decisions that hang together

Read when DMN is asked for, when one decision needs the answer of another, when several rows may apply at once, or when rules change while cases are running. For one table with two or three conditions `SKILL.md` is enough.

## What needs what
Work backwards from the decision that matters.
1. **Name it as a question with its allowed answers:** "How is this claim handled? pay, examine, refuse". No closed set of answers: it is not yet a decision.
2. **What must be known to answer it?** Each item is given (input), or decided itself (a decision below it). Go on until everything is given.
3. **Split** where owner, pace of change or reuse differ; not to make the picture nicer. Merge a decision that only passes a value on.
4. **On what authority?** Policy, law, contract, an expert: the source of knowledge, with its owner.
5. No circles. The lines say what is needed, never what comes first: the order of the steps stands in the process.

```mermaid
flowchart BT
  A([Date of purchase]) --> W[Is it under warranty?]
  T([Type of product]) --> W
  W --> H[How is the claim handled?]
  D([Kind of damage]) --> H
  P[/Warranty policy/] -.-> W
```
Rounded: input · box: decision · slanted, dotted line: authority.

For each decision: question, answers, owner, step of the process that asks it, made by rule, by a person or by a rule with a person above it, how one sees that it was good.

## When several rows apply
| Hit policy | Means | Take it for |
|---|---|---|
| **U** unique | One row at most | The first choice: easy to read and to check |
| **A** any | Several, all with the same answer | Several sufficient reasons for one answer |
| **P** priority | The answer highest in the order of the answers | "The strictest wins" |
| **F** first | The first row from the top | Exceptions before the rule. The order carries meaning and is easily broken by a new row |
| **C** collect | All answers; or sum `C+`, smallest `C<`, largest `C>`, number `C#` | Reasons, documents to ask for, surcharges |

`ordered` in `SKILL.md` is F.

## What makes tables wrong
- **Unknown is a value.** For each input: can it be missing, and what then? A missing income is not an income of 0.
- **Limits** belong to one side: `<= 30` and `> 30`. Say the unit, the rounding and when it happens, whose calendar.
- **A last row "everything else"** hides the cases nobody has thought of. Keep it only if its owner wants it, and count what lands there.
- **Rule inside a gateway or a screen:** they use the answer, the table gives it.
- **Proxies:** an input that stands for something else (postcode for risk, age for skill) can treat people unfairly. Flag it for the owner and, where people are affected, a specialist.

## Change and exception
- Each version is valid from and to. **Which date picks the version:** of the event, the application or the decision? What holds for running cases? No source says: a question for the owner.
- **Departing from it:** who may, with which reason, where it is recorded. Many departures show that the table is wrong.
- **What the person concerned is told:** each answer against them has a reason in plain words that comes from the row that applied, and a way to have it looked at.

## Check by calculation
Where code can run: `python scripts/decision_table.py table.json`. It finds cases with no row, rows that contradict the hit policy, rows never reached, values outside the declared range and answers no row gives; it asks about inputs that do not say what happens when they are unknown.
```json
{
  "name": "How is the refund handled?", "hit": "U",
  "inputs": [
    {"name": "days", "min": 0, "whole": true, "unknown": "Agent decides"},
    {"name": "returned", "values": ["yes", "no"], "unknown": "not possible"}
  ],
  "answers": ["Approve", "Agent decides", "Refuse"],
  "rows": [
    {"when": {"days": "<= 30", "returned": "yes"}, "then": "Approve"},
    {"when": {"days": "<= 30", "returned": "no"}, "then": "Agent decides"},
    {"when": {"days": "> 30"}, "then": "Refuse"}
  ]
}
```
Numbers: `<= 30`, `> 30`, `[31..60]`, `(30..60]`, `30`. Words: `"yes"` or `["yes", "no"]`. Left out or `-`: any. For P the order of `answers` is the priority. It proves the form, not that the policy is right.

**Try it:** one case for each row, both sides of each limit, each unknown, and past cases with a known outcome. A past case with another outcome is a question: was the case wrong, or the table?

## Checks
| Code | Check | Level |
|---|---|---|
| BRL-10 | Each decision has a closed set of answers, an owner, and the step that asks it | M |
| BRL-11 | What it needs is traced to inputs that somebody supplies; no circle | C |
| BRL-12 | The hit policy fits: no overlap under U, no differing answers under A, order explained under F and P | C |
| BRL-13 | Each input says what happens when it is unknown | M; C for money, rights or safety |
| BRL-14 | Versions, the date that picks one, and running cases are settled or asked | M |
| BRL-15 | Departures and answers against a person have who, reason and record | M |

**Sources:** OMG, DMN, for requirements and hit policies; Calvanese and others, "Semantics and Analysis of DMN Decision Tables", for gaps and overlaps. The method and the checks are our own.
