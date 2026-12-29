#!/usr/bin/env python3
"""Measure how alike several reports on the same material are. Rules: evals/consistency/README.md

Usage: python evals/scripts/consistency.py <folder with marks> <codebook.json>

The folder holds one JSON file per case and marker, named <anything>.json:
{"case": "skill/case", "marker": "A", "answers": [
   {"id": "x1", "arm": "with", "file": "path of the answer",
    "first3": [{"topic": "F01", "quote": "..."}, ...],
    "findings": [{"topic": "F01", "severity": "Major" or null, "quote": "..."}, ...],
    "parts": {"R1": true, ...}}]}
Prints one table per case and marker, and the decisions. Only the Python standard library is used.
"""
import itertools
import json
import pathlib
import re
import sys

RANK = {}
for value, words in ((3, "critical blocker blocking severe serious high must catastrophe p0 p1 4"),
                     (2, "major medium moderate should p2 3"), (1, "minor low could cosmetic p3 1 2")):
    for w in words.split():
        RANK[w] = value
RANK["nice to have"] = 1
LETTER = {"C": 3, "M": 2, "m": 1}   # single letters are read with their case
PARTS = ["R%d" % i for i in range(1, 8)]
MIN_DIFF = {"M1": 0.10, "M2": 0.10, "M3": 1.0}


def rank(word):
    """Rank of a severity word, or None."""
    w = str(word or "").strip()
    return LETTER.get(w) or RANK.get(w.lower())


def overlap(a, b):
    return len({x["topic"] for x in a["first3"]} & {x["topic"] for x in b["first3"]}) / 3


def severities(a):
    out = {}
    for f in a["findings"]:
        r = rank(f.get("severity"))
        if r and f["topic"] not in out:
            out[f["topic"]] = r
    return out


def change(a, b):
    x, y = severities(a), severities(b)
    both = set(x) & set(y)
    return sum(x[t] != y[t] for t in both) / len(both) if both else None


def pair_mean(matrix, group):
    v = [matrix[i][j] for i, j in itertools.combinations(sorted(group), 2) if matrix[i][j] is not None]
    return (sum(v) / len(v) if v else None), len(v)


def measure(answers, name):
    """Value with, value without, difference, p (exact permutation, two-sided); None where not measurable."""
    n = len(answers)
    idx = [i for i in range(n) if answers[i]["arm"] == "with"]
    if name == "M3":
        parts = [sum(bool(a["parts"].get(p)) for p in PARTS) for a in answers]
        value = lambda g: (sum(parts[i] for i in g) / len(g), 99)
    else:
        fn = overlap if name == "M1" else change
        m = [[fn(answers[i], answers[j]) if i < j else None for j in range(n)] for i in range(n)]
        value = lambda g: pair_mean(m, g)
    rest = lambda g: [i for i in range(n) if i not in g]
    (w, nw), (o, no) = value(idx), value(rest(idx))
    if w is None or o is None or min(nw, no) < 3:
        return w, o, None, None
    diff, hits, total = w - o, 0, 0
    for g in itertools.combinations(range(n), len(idx)):
        (a, _), (b, _) = value(list(g)), value(rest(g))
        if a is None or b is None:
            continue
        total += 1
        hits += abs(a - b) >= abs(diff) - 1e-9
    return w, o, diff, hits / total


def verdict(name, results):
    """results: one (with, without, diff, p) per marker."""
    if any(r[2] is None for r in results):
        return "not measurable"
    good = [(-r[2] if name == "M2" else r[2]) for r in results]
    sure = all(r[3] <= 0.05 for r in results)
    if sure and all(g >= MIN_DIFF[name] - 1e-9 for g in good):
        return "better"
    if sure and all(g <= -MIN_DIFF[name] + 1e-9 for g in good):
        return "worse"
    return "tie"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    codebook = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
    cases, problems = {}, []
    norm = lambda s: re.sub(r"\s+", " ", s)
    for f in sorted(pathlib.Path(sys.argv[1]).glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for a in d["answers"]:
            text = norm(pathlib.Path(a["file"]).read_text(encoding="utf-8"))
            if len({x["topic"] for x in a["first3"]}) != 3:
                problems.append("%s %s: the first three findings are not three different ones" % (f.name, a["id"]))
            for x in a["first3"] + a["findings"]:
                if norm(x["quote"]) not in text:
                    problems.append("%s %s: quote not in the answer: %s" % (f.name, a["id"], x["quote"][:60]))
                if x["topic"] not in codebook[d["case"]] and not re.fullmatch(r"N\d+", x["topic"]):
                    problems.append("%s %s: unknown topic %s" % (f.name, a["id"], x["topic"]))
            for x in a["findings"]:
                if x.get("severity") is not None and rank(x["severity"]) is None:
                    problems.append("%s %s: severity without a rank: %s" % (f.name, a["id"], x["severity"]))
        cases.setdefault(d["case"], {})[d["marker"]] = d["answers"]
    fmt = lambda v: "–" if v is None else "%.2f" % v
    better = worse = 0
    print("| Case | Measure | Marker | With | Without | Difference | p | Decision |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
    for case, markers in cases.items():
        for name in ("M1", "M2", "M3"):
            res = {k: measure(v, name) for k, v in sorted(markers.items())}
            dec = verdict(name, list(res.values()))
            if name == "M1":
                better, worse = better + (dec == "better"), worse + (dec == "worse")
            for k, r in res.items():
                print("| %s | %s | %s | %s | %s | %s | %s | %s |" % ((case, name, k) + tuple(fmt(x) for x in r) + (dec,)))
    print("\nReports are more consistent with the library: %s" % ("yes" if better >= 2 and not worse else "not shown"))
    for p in problems:
        print("- check: " + p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
