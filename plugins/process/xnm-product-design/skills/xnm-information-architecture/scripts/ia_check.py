#!/usr/bin/env python3
"""Count a sitemap.  Usage: python ia_check.py <sitemap.txt | sitemap.csv> [tasks.txt]

Sitemap as text: one item per line, children indented under their parent (spaces or tabs; "-", "*" or numbers in front are ignored).
Sitemap as CSV: columns id,label,parent. "parent" holds an id, or a label when there is no id column; empty means first level.
Tasks: one per line, "Task => Label" or "Task => Parent > Label" when a label occurs more than once.

It prints depth, items per level and per group, duplicate and near-duplicate labels, groups with one child, items without a parent
and the depth of each top task. The first level is level 1; the start page is level 0. Numbers and points to review only: whether a
structure works is shown by a tree test, not by a count. Only the Python standard library is used.
"""
import csv
import difflib
import re
import sys
import unicodedata

NEAR = 0.85   # similarity of two labels from which they are listed as near-duplicates; judgement


def plain(text):
    """The text without diacritics, so that "Cài đặt" and "Cai dat" meet."""
    return "".join(c for c in unicodedata.normalize("NFD", text.replace("đ", "d").replace("Đ", "D")) if not unicodedata.combining(c))


def norm(label):
    words = re.findall(r"\w+", label.lower())
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words)


def read_text(text):
    """Items as [label, index of the parent or None, problem or None]."""
    items, stack = [], []          # stack: (indent, index)
    for line in text.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        line = line.expandtabs(4)
        indent = len(line) - len(line.lstrip())
        label = re.sub(r"^(?:[-*•+]|\d+(?:\.\d+)*[.)]?)\s+", "", line.strip())
        while stack and stack[-1][0] >= indent:
            stack.pop()
        problem = "indented, but no line above it is less indented" if indent and not stack else None
        items.append([label, stack[-1][1] if stack else None, problem])
        stack.append((indent, len(items) - 1))
    return items


def read_csv(text):
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k is not None} for r in csv.DictReader(text.splitlines())]
    if not rows or "label" not in rows[0]:
        sys.exit("The CSV needs a column 'label', and 'parent' for the hierarchy.")
    rows = [r for r in rows if r["label"]]
    key = "id" if "id" in rows[0] else "label"
    index, items = {}, []
    for i, r in enumerate(rows):
        index.setdefault(r[key], i)
    for i, r in enumerate(rows):
        p = r.get("parent", "")
        if not p:
            items.append([r["label"], None, None])
        elif p not in index:
            items.append([r["label"], None, "its parent '%s' is not in the file" % p])
        else:
            items.append([r["label"], index[p], None])
    for i in range(len(items)):                       # a circle has no first level
        seen, j = set(), i
        while j is not None and j not in seen:
            seen.add(j)
            j = items[j][1]
        if j is not None:
            items[i][1], items[i][2] = None, "its parents form a circle"
    return items


def path(items, i):
    out = []
    while i is not None:
        out.append(items[i][0])
        i = items[i][1]
    return out[::-1]


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8-sig") as fh:
        text = fh.read()
    items = (read_csv if sys.argv[1].lower().endswith(".csv") else read_text)(text)
    if not items:
        sys.exit("The file holds no items.")
    orphans = [i for i, x in enumerate(items) if x[2]]
    depth = [len(path(items, i)) for i in range(len(items))]
    # what hangs below an item without a parent has no level either
    root = lambda i: i if items[i][1] is None else root(items[i][1])
    loose = {i for i in range(len(items)) if root(i) in orphans}
    children = {}
    for i, (_, p, problem) in enumerate(items):
        if not problem:
            children.setdefault(p, []).append(i)
    placed = [i for i in range(len(items)) if i not in loose]
    print("# Structure in numbers\n")
    print("%d items, %d placed, deepest level %d\n" % (len(items), len(placed), max([depth[i] for i in placed] or [0])))
    print("| Level | Items |\n| --- | --- |")
    for l in sorted({depth[i] for i in placed}):
        print("| %d | %d |" % (l, sum(depth[i] == l for i in placed)))
    name = lambda i: " > ".join(path(items, i)) if i is not None else "(first level)"
    print("\n| Group | Items |\n| --- | --- |")
    for p, c in sorted(children.items(), key=lambda kv: -len(kv[1])):
        print("| %s | %d |" % (name(p), len(c)))
    print("\n## Points to review\n")
    points = []
    for i in orphans:
        points.append(("item without a parent", name(i), items[i][2]))
    for p, c in children.items():
        if len(c) == 1 and p is not None:
            points.append(("group with one child", name(p), "only child: %s" % items[c[0]][0]))
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = norm(items[i][0]), norm(items[j][0])
            if a == b:
                points.append(("duplicate label", name(i), "also: %s" % name(j)))
            elif plain(a) == plain(b) or sorted(a.split()) == sorted(b.split()) or difflib.SequenceMatcher(None, a, b).ratio() >= NEAR:
                points.append(("near-duplicate label", name(i), "similar: %s" % name(j)))
    if points:
        print("| Point | Where | Detail |\n| --- | --- | --- |")
        for x in points:
            print("| %s | %s | %s |" % x)
    else:
        print("None found by the count.")
    missing = []
    if len(sys.argv) == 3:
        print("\n## Top tasks\n\n| Task | Home | Level |\n| --- | --- | --- |")
        with open(sys.argv[2], encoding="utf-8-sig") as fh:
            for line in fh:
                if "=>" not in line:
                    if line.strip():
                        missing.append("task without a target ('=>' is missing): %s" % line.strip())
                    continue
                task, target = (x.strip() for x in line.split("=>", 1))
                want = [norm(x) for x in target.split(">")]
                hits = [i for i in range(len(items)) if [norm(x) for x in path(items, i)][-len(want):] == want]
                if not hits:
                    print("| %s | %s: not in the structure | – |" % (task, target))
                for i in hits:
                    print("| %s | %s | %s |" % (task, name(i), depth[i] if i not in loose else "no level"))
    else:
        missing.append("depth of the top tasks: no list of tasks was given")
    missing.append("whether people find the items, and whether labels are understood: only a test with users shows it")
    print("\n## Not checked\n")
    for m in missing:
        print("- " + m)
    return 0


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    try:
        sys.exit(main())
    except (OSError, UnicodeDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
