# xnm-business-rules-decision-model

> Find, write and test business rules, and model decisions as decision tables or in DMN. Use when behaviour depends on policy: who is eligible, what is allowed, how a price or limit is set. Not for requirements in general (xnm-requirements-analysis) or the error and edge situations of a flow (xnm-abnormal-case-finder).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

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

## File: `references/dmn.md`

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

---

## File: `scripts/decision_table.py`

```python
#!/usr/bin/env python3
"""Check a decision table: cases with no row, rows that contradict the hit policy, rows never reached.

Usage: python decision_table.py table.json
The form of the file stands in references/dmn.md. Exit code: 0 nothing found, 1 errors, 2 the file cannot be read.
It checks the form of the table, not whether the policy is right.
"""
import itertools
import json
import re
import sys

LIMIT = 200000
NUM = r"-?\d+(?:\.\d+)?"
HITS = {"U": "unique", "A": "any", "P": "priority", "F": "first", "C": "collect", "C+": "collect, sum",
        "C<": "collect, smallest", "C>": "collect, largest", "C#": "collect, number"}
INF = float("inf")


class Bad(Exception):
    pass


def interval(text, name):
    """(low, low included, high, high included)"""
    s = str(text).strip().replace("≤", "<=").replace("≥", ">=")
    m = re.fullmatch(r"(<=|>=|<|>)\s*(%s)" % NUM, s)
    if m:
        v = float(m.group(2))
        return (-INF, False, v, m.group(1) == "<=") if m.group(1)[0] == "<" else (v, m.group(1) == ">=", INF, False)
    m = re.fullmatch(r"([\[(])\s*(%s)\s*\.\.\s*(%s)\s*([\])])" % (NUM, NUM), s)
    if m:
        low, high = float(m.group(2)), float(m.group(3))
        closed = m.group(1) == "[" and m.group(4) == "]"
        if low > high or (low == high and not closed):
            raise Bad('input "%s": "%s" holds no number' % (name, text))
        return low, m.group(1) == "[", high, m.group(4) == "]"
    if re.fullmatch(NUM, s):
        return float(s), True, float(s), True
    raise Bad('input "%s": "%s" is not a number or a range such as "<= 30" or "[31..60]"' % (name, text))


def inside(cell, iv):
    """cell: (v, v) is the number v, (a, b) the open space between a and b"""
    a, b = cell
    low, low_in, high, high_in = iv
    if a == b:
        return (a > low or (a == low and low_in)) and (a < high or (a == high and high_in))
    return a >= low and b <= high


def fmt(v):
    return str(int(v)) if v == int(v) else str(v)


class Input:
    def __init__(self, raw, tests):
        self.name = raw["name"]
        self.unknown = raw.get("unknown")
        self.words = "values" in raw
        self.outside = []
        if self.words:
            self.cells = [str(v) for v in raw["values"]]
            if len(set(self.cells)) != len(self.cells) or not self.cells:
                raise Bad('input "%s": "values" is empty or names one twice' % self.name)
            return
        self.whole = bool(raw.get("whole"))
        low, high = float(raw.get("min", -INF)), float(raw.get("max", INF))
        if low > high:
            raise Bad('input "%s": "min" is larger than "max"' % self.name)
        points = {low, high}
        for t in tests:
            iv = interval(t, self.name)
            points |= {iv[0], iv[2]}
            if iv[2] < low or iv[0] > high or (iv[2] == low and not iv[3]) or (iv[0] == high and not iv[1]):
                self.outside.append(t)
        points = sorted(p for p in points if low <= p <= high)
        self.cells = []
        for i, p in enumerate(points):
            if abs(p) != INF and (not self.whole or p == int(p)):
                self.cells.append((p, p))
            if i + 1 < len(points):
                q = points[i + 1]
                if not self.whole or abs(p) == INF or abs(q) == INF or -(-q // 1) - 1 >= p // 1 + 1:
                    self.cells.append((p, q))

    def match(self, test):
        """the cells a test takes, as a set of positions"""
        if test is None or test == "-":
            return frozenset(range(len(self.cells)))
        tests = test if isinstance(test, list) else [test]
        if self.words:
            wrong = [t for t in tests if str(t) not in self.cells]
            if wrong:
                raise Bad('input "%s": "%s" is not among its values' % (self.name, wrong[0]))
            return frozenset(self.cells.index(str(t)) for t in tests)
        ivs = [interval(t, self.name) for t in tests]
        return frozenset(i for i, c in enumerate(self.cells) if any(inside(c, iv) for iv in ivs))

    def show(self, positions):
        if len(positions) == len(self.cells):
            return None
        chosen = sorted(positions)
        if self.words:
            return "%s = %s" % (self.name, " or ".join(self.cells[i] for i in chosen))
        parts = []
        for _, run in itertools.groupby(enumerate(chosen), lambda x: x[1] - x[0]):
            run = [self.cells[i] for _, i in run]
            (a, a2), (b0, b) = run[0], run[-1]
            if a == b:
                parts.append(fmt(a))
            elif a == -INF:
                parts.append("%s %s" % ("<=" if b0 == b else "<", fmt(b)))
            elif b == INF:
                parts.append("%s %s" % (">=" if a == a2 else ">", fmt(a)))
            else:
                parts.append("%s%s..%s%s" % ("[" if a == a2 else "(", fmt(a), fmt(b), "]" if b0 == b else ")"))
        return "%s %s" % (self.name, " or ".join(parts))


def describe(inputs, box):
    return ", ".join(s for s in (i.show(b) for i, b in zip(inputs, box)) if s) or "every case"


def merge(cells, n):
    """join single cases that differ in one input only, so that a gap reads as one line"""
    boxes = [tuple(frozenset([c]) for c in cell) for cell in cells]
    for dim in reversed(range(n)):
        groups = {}
        for b in boxes:
            groups.setdefault(b[:dim] + b[dim + 1:], set()).update(b[dim])
        boxes = [k[:dim] + (frozenset(v),) + k[dim:] for k, v in groups.items()]
    return boxes


def check(table):
    errors, review = [], []
    hit = str(table.get("hit", "U")).upper()
    if hit not in HITS:
        raise Bad('"hit" is "%s"; it is one of %s' % (hit, ", ".join(HITS)))
    rows, raw_inputs = table.get("rows") or [], table.get("inputs") or []
    if not rows or not raw_inputs:
        raise Bad('the file needs "inputs" and "rows"')
    names = [i["name"] for i in raw_inputs]
    if len(set(names)) != len(names):
        raise Bad("two inputs have the same name")
    inputs = []
    for raw in raw_inputs:
        tests = []
        for r in rows:
            t = r.get("when", {}).get(raw["name"])
            tests += [x for x in (t if isinstance(t, list) else [t]) if x is not None and x != "-"]
        inputs.append(Input(raw, tests))
    boxes = []
    for n, r in enumerate(rows, 1):
        extra = [k for k in r.get("when", {}) if k not in names]
        if extra:
            raise Bad('row %d uses "%s", which is no input' % (n, extra[0]))
        if "then" not in r:
            raise Bad('row %d has no "then"' % n)
        boxes.append(tuple(i.match(r.get("when", {}).get(i.name)) for i in inputs))
        for i, b in zip(inputs, boxes[-1]):
            if not b:
                errors.append('Row %d can never apply: no value of "%s" fits' % (n, i.name))
    for i in inputs:
        errors += ['Input "%s": "%s" lies outside its range' % (i.name, t) for t in i.outside]
        if i.unknown is None:
            review.append('Input "%s" does not say what happens when it is unknown' % i.name)
    then = [r["then"] for r in rows]
    answers = table.get("answers")
    if answers:
        errors += ['Row %d gives "%s", which is not among the answers' % (n, t) for n, t in enumerate(then, 1) if t not in answers]
        given = then + [i.unknown for i in inputs]
        review += ['No row gives the answer "%s"' % a for a in answers if a not in given]
    elif hit == "P":
        raise Bad('hit policy P needs "answers", the highest first')

    for a, b in itertools.combinations(range(len(rows)), 2):
        both = tuple(x & y for x, y in zip(boxes[a], boxes[b]))
        if not all(both):
            continue
        where = "Rows %d and %d both apply to: %s" % (a + 1, b + 1, describe(inputs, both))
        if hit == "U":
            errors.append(where + (" (same answer)" if then[a] == then[b] else " (different answers)"))
        elif hit == "A" and then[a] != then[b]:
            errors.append(where + ", with different answers")
        elif hit == "F" and then[a] != then[b]:
            review.append(where + "; row %d wins by its place" % (a + 1))
        elif hit == "P" and then[a] != then[b]:
            review.append(where + "; the answer higher in the order wins")

    total = 1
    for i in inputs:
        total *= len(i.cells)
    if total > LIMIT:
        return errors, review, None, "%d combinations are more than %d: cases with no row and rows never reached were not looked for. Split the decision" % (total, LIMIT)
    missing, first = [], set()
    for cell in itertools.product(*(range(len(i.cells)) for i in inputs)):
        hits = [n for n, b in enumerate(boxes) if all(c in x for c, x in zip(cell, b))]
        if hits:
            first.add(hits[0])
        else:
            missing.append(cell)
    if hit == "F":
        errors += ["Row %d is never reached: the rows above take all its cases" % (n + 1)
                   for n in range(len(rows)) if n not in first and all(boxes[n])]
    errors += ["No row for: " + describe(inputs, b) for b in merge(missing, len(inputs))]
    return errors, review, (total - len(missing), total), None


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            table = json.load(f)
        errors, review, covered, skipped = check(table)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, Bad) as e:
        print("Cannot check the table: %s" % (("missing " + str(e)) if isinstance(e, KeyError) else e))
        return 2
    print("%s (hit policy: %s)" % (table.get("name", "Decision table"), HITS[str(table.get("hit", "U")).upper()]))
    if covered:
        print("Combinations with a row: %d of %d" % covered)
    for title, lines in (("Errors", errors), ("To review", review), ("Not checked", [skipped] if skipped else [])):
        if lines:
            print("\n%s (%d)" % (title, len(lines)))
            for line in lines:
                print("- " + line)
    if not errors and not skipped:
        print("\nNo errors of form. Whether the policy is right is for its owner to say.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
