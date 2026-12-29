#!/usr/bin/env python3
"""Judge the rows outside an external key. Rules: evals/demoted-findings/rows-outside.md   Standard library only.

Usage:
  python evals/scripts/rows_outside.py prepare <folder with rows.csv> <input.md of the sample> <new folder>
      writes task.md (the rows in random order, no set-up, no level) and codes.json (which code is which row)
  python evals/scripts/rows_outside.py score <folder>
      reads codes.json, a.json and b.json ({"Q001": "real"}) and prints shares, agreement and the decision
"""
import csv, json, pathlib, random, re, sys

SEED, RUNS = 20261228, 5      # runs of each set-up in part A
CLASSES = ["real", "duplicate", "not supported", "too small"]
LEVEL = re.compile(r"^(?:Critical|Major|Minor|Best practice|Advisory|Recommendation|Check|To confirm)\b(?:, (?=if))?(?:\s*\([^)]*\))?\s*[.:–-]?\s*", re.I)
VERDICT = re.compile(r"(?:[,;(]|(?<=[.!?])|^)[^,.;()]*\b(?:no(?:ne)? (?:criterion |criteria )?fail(?:s|ed|ure)?|not (?:a |an )?(?:level )?(?:A |AA )?failure|"
                     r"(?:do not|don't|doesn't|does not) (?:count|fail)|best practice|advisory|borderline)\b[^,.;()]*[).;]?", re.I)


def clean(text):
    """Problem and fix of a row, without the level, the criterion and remarks on whether it fails the standard."""
    parts = [p.strip() for p in text.replace("**", "").split(" | ")]
    problem = LEVEL.sub("", parts[0])
    problem = re.sub(r"\s+", " ", VERDICT.sub(" ", problem)).strip()
    return problem[:1].upper() + problem[1:], parts[-1] if len(parts) > 2 else ""


def prepare(folder, sample, out):
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((pathlib.Path(folder) / "rows.csv").open(encoding="utf-8-sig")))
    outside = [i for i, r in enumerate(rows) if r["a"] == "0" and r["b"] == "0"]
    random.Random(SEED).shuffle(outside)
    codes, text = {}, []
    for n, i in enumerate(outside, 1):
        r, code = rows[i], "Q%03d" % n
        codes[code] = {"set-up": r["set-up"], "run": r["run"], "fragment": r["fragment"], "row": r["row"]}
        problem, fix = clean(r["text"])
        others = [clean(x["text"])[0] for j, x in enumerate(rows)
                  if j != i and all(x[k] == r[k] for k in ("set-up", "run", "fragment"))]
        text.append("### %s · fragment %s\nProblem: %s\nFix: %s\nOther rows of the same answer for this fragment: %s\n"
                    % (code, r["fragment"], problem, fix, " // ".join(others) if others else "none"))
    (out / "task.md").write_text("# Fragments\n\n%s\n\n# Rows to judge\n\n%s" % (pathlib.Path(sample).read_text(encoding="utf-8").strip(), "\n".join(text)), encoding="utf-8")
    (out / "codes.json").write_text(json.dumps(codes, indent=1) + "\n", encoding="utf-8")
    print("%d rows outside the key" % len(outside))


def kappa(a, b):
    n = len(a)
    same = sum(x == y for x, y in zip(a, b)) / n
    chance = sum((a.count(c) / n) * (b.count(c) / n) for c in CLASSES)
    return same, (same - chance) / (1 - chance) if chance < 1 else 1.0


def score(folder):
    folder = pathlib.Path(folder)
    codes = json.loads((folder / "codes.json").read_text(encoding="utf-8"))
    marks = {x: json.loads((folder / (x + ".json")).read_text(encoding="utf-8")) for x in "ab"}
    for x, m in marks.items():
        if set(m) != set(codes) or any(v not in CLASSES for v in m.values()):
            sys.exit("%s.json does not hold one known class for every row" % x)
    arms = sorted({c["set-up"] for c in codes.values()})
    runs = {a: RUNS for a in arms}
    print("| Marker | Set-up | Rows per run | " + " | ".join(CLASSES) + " |\n| --- | --- | --- |" + " --- |" * len(CLASSES))
    share, per_run = {}, {}
    for x in "ab":
        for a in arms:
            got = [marks[x][c] for c in codes if codes[c]["set-up"] == a]
            share[x, a] = got.count("real") / len(got)
            per_run[x, a] = got.count("not supported") / runs[a]
            print("| %s | %s | %.1f | %s |" % (x.upper(), a, len(got) / runs[a],
                                               " | ".join("%d (%.0f %%)" % (got.count(c), 100 * got.count(c) / len(got)) for c in CLASSES)))
    order = sorted(codes)
    same, k = kappa([marks["a"][c] for c in order], [marks["b"][c] for c in order])
    print("\nThe markers agree on %.0f %% of the rows, kappa %.2f" % (100 * same, k))
    if "new" in arms and "none" in arms:
        ok = all(share[x, "new"] >= 0.8 and per_run[x, "new"] <= per_run[x, "none"] for x in "ab")
        print("Decision: %s" % ("extend the rule" if ok else "keep the rule in the tested skills only"))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "prepare":
        prepare(*sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "score":
        score(sys.argv[2])
    else:
        sys.exit(__doc__)
