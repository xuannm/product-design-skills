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
