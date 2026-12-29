#!/usr/bin/env python3
"""Evaluation with an answer key written by others. Rules: evals/external-key/README.md

  python evals/scripts/external_key.py prepare <clone of alphagov/accessibility-tool-audit> <folder> [rest]
      checks the version, removes what gives the answer away, draws the sample; writes input.md, key.json and excluded.csv;
      with "rest": takes the usable cases that were not drawn, in random order with the same seed
  python evals/scripts/external_key.py rows <results folder>
      reads the tables of all answers and writes rows.csv, one line per reported barrier, still without the matches
  python evals/scripts/external_key.py score <results folder> [<set-up> <set-up>]
      compares the answers with the key and prints the tables and the decision; the matches are the columns a and b of rows.csv;
      the two set-ups are names of subfolders (default: with-library without-library)
Only the Python standard library is used.
"""
import csv
import hashlib
import json
import math
import pathlib
import random
import re
import sys

SEED = 20261227
SIZE = 60
SHA256 = "abf3f28b86407bd2517f60fd58ebe0104f4fe52b37eb655cf870c05e0f5cbadb"   # tests.json, commit e9e46115caf55f07a9302a5ee187687870510a09
# words in the visible text, alt, title or legend that talk about the fault instead of being content of a page
TALKS = re.compile(r"accessib|disabilit|disabled user|screen ?reader|readab|unreadable|difficult|focus|contrast|tiny|fieldset|legend|heading|nested|parent|"
                   r"tabindex|accesskey|element|attribute|zoom|italic|justified|capital|horizontal|blink|marquee|inline|styled|alternative|dyslexi|"
                   r"cognitive|scroll|preceded|colour alone|expand|lightbox|line height|spaced|80 characters|font|centred|matching|animated gif|decorative", re.I)


def visible(code):
    """Text a reader of the page meets: text nodes, alt, title, value and placeholder."""
    code = re.sub(r"<!--.*?-->", "", code, flags=re.S)
    return " ".join(re.findall(r'(?:alt|title|value|placeholder)="([^"]*)"', code) + re.findall(r">([^<]+)<", ">" + code + "<"))


def rules_for(css, names):
    """The rules of the style sheet that mention one of the class or id names."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        used = lambda s: re.findall(r"[.#]([A-Za-z][\w-]*)", s)
        keep = [s.strip() for s in sel.split(",") if used(s) and all(n in names for n in used(s))]
        if keep and "@" not in sel:
            out.append("%s { %s }" % (", ".join(keep), re.sub(r"\s+", " ", body).strip()))
    return out


def prepare_case(name, code, css, js):
    """(code without clues, reason for exclusion or None)"""
    code = re.sub(r"<!--.*?-->", "", code, flags=re.S)
    names = sorted({n for v in re.findall(r'\bclass="([^"]*)"', code) for n in v.split()} | set(re.findall(r'\bid="([^"]*)"', code)), key=len, reverse=True)
    if "example-pages/" in code:
        return None, "the fault is in a linked page"
    if TALKS.search(visible(code)):
        return None, "the text talks about the fault"
    if any(re.search(r"[.#'\"]%s(?![\w-])" % re.escape(n), js) for n in names):
        return None, "the behaviour is in a script file"
    style = rules_for(css, names)
    # neutral names for classes and ids, the same in code and style
    new = {n: "n%d" % i for i, n in enumerate(names, 1)}
    def attr(m):
        return '%s="%s"' % (m.group(1), " ".join(new.get(w, w) for w in m.group(2).split()))
    code = re.sub(r'\b(class|id|for|headers|aria-labelledby)="([^"]*)"', attr, code)
    for i, s in enumerate(style):
        for n in names:
            s = re.sub(r"([.#])%s(?![\w-])" % re.escape(n), lambda m: m.group(1) + new[n], s)
        style[i] = s
    code = "\n".join(l.rstrip() for l in code.split("\n") if l.strip())
    return ("<style>\n%s\n</style>\n" % "\n".join(style) if style else "") + code, None


def prepare(clone, folder, rest=False):
    clone, folder = pathlib.Path(clone), pathlib.Path(folder)
    raw = (clone / "tests.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        sys.exit("tests.json is not the version the rules were written for: %s" % hashlib.sha256(raw).hexdigest())
    css = (clone / "assets" / "stylesheets" / "tests.css").read_text(encoding="utf-8")
    js = (clone / "assets" / "javascript" / "main.js").read_text(encoding="utf-8")
    usable, excluded = [], []
    for group, items in json.loads(raw).items():
        for name, item in items.items():
            code, why = prepare_case(name, item.get("example") or "", css, js)
            (excluded.append((group, name, why)) if why else usable.append((group, name, code)))
    picked = random.Random(SEED).sample(usable, min(SIZE, len(usable)))
    if rest:
        picked = [u for u in usable if u not in picked]
        random.Random(SEED).shuffle(picked)
    folder.mkdir(parents=True, exist_ok=True)
    text = ["# Fragments of web pages\n\nEach fragment comes from a different page. Images are not included.\n"]
    key = {}
    for n, (group, name, code) in enumerate(picked, 1):
        text.append("## S%02d\n```html\n%s\n```\n" % (n, code))
        key["S%02d" % n] = {"group": group, "name": name}
    (folder / "input.md").write_text("\n".join(text), encoding="utf-8")
    (folder / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    with open(folder / "excluded.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["group", "test case", "reason"])
        w.writerows(excluded)
    print("%d test cases, %d excluded, %d usable, %d taken with seed %d" % (len(usable) + len(excluded), len(excluded), len(usable), len(picked), SEED))


ARMS = ("with-library", "without-library")


def read_rows(folder):
    """One entry per table row of an answer: (arm, run, fragment, number within the fragment, text)."""
    out = []
    for arm in sorted({d.parent.name for d in folder.glob("*/run-*")}):
        for d in sorted((folder / arm).glob("run-*")):
            count = {}
            for line in (d / "answer.md").read_text(encoding="utf-8").split("\n"):
                m = re.match(r"\s*\|\s*\W*(S\d\d)\W*\|(.*)\|\s*$", line)
                if not m or re.match(r"\s*\W*(none found|no barrier|none\b|nothing found|–|-)", m.group(2), re.I):
                    continue
                count[m.group(1)] = count.get(m.group(1), 0) + 1
                out.append((arm, d.name, m.group(1), count[m.group(1)], re.sub(r"\s+", " ", m.group(2)).strip()))
    return out


def write_rows(folder):
    folder = pathlib.Path(folder)
    rows = read_rows(folder)
    with open(folder / "rows.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["set-up", "run", "fragment", "row", "text", "a", "b"])
        w.writerows([list(r) + ["", ""] for r in rows])
    print("%d rows" % len(rows))


def sign_test(plus, minus):
    """Exact two-sided sign test."""
    n = plus + minus
    if not n:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(plus, minus) + 1)) / 2 ** n)


def score(folder, first=ARMS[0], second=ARMS[1]):
    ARMS = (first, second)
    folder = pathlib.Path(folder)
    key = json.loads((folder / "key.json").read_text(encoding="utf-8"))
    with open(folder / "rows.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if [(r["set-up"], r["run"], r["fragment"], int(r["row"]), r["text"]) for r in rows] != read_rows(folder):
        sys.exit("rows.csv does not agree with the answers: run 'rows' again and repeat the matching")
    if any(r[x] not in ("0", "1") for r in rows for x in "ab"):
        sys.exit("rows.csv: a match is missing")
    runs = {arm: sorted(d.name for d in (folder / arm).glob("run-*")) for arm in ARMS}
    found, outside = {}, {}
    for r in rows:
        k = (r["set-up"], r["run"])
        if r["a"] == "1" and r["b"] == "1":
            found.setdefault(k, set()).add(r["fragment"])
        else:
            outside[k] = outside.get(k, 0) + 1
    n = len(key)
    print("| Set-up | Run | Found | Missed | Rows outside the key |\n| --- | --- | --- | --- | --- |")
    for arm in ARMS:
        for run in runs[arm]:
            f = len(found.get((arm, run), ()))
            print("| %s | %s | %d of %d | %d | %d |" % (arm, run, f, n, n - f, outside.get((arm, run), 0)))
    rate = {a: sum(len(found.get((a, x), ())) for x in runs[a]) / (n * len(runs[a])) for a in ARMS}
    out = {a: sum(outside.get((a, x), 0) for x in runs[a]) / len(runs[a]) for a in ARMS}
    hits = {s: [sum(s in found.get((a, x), ()) for x in runs[a]) / len(runs[a]) for a in ARMS] for s in key}
    plus = sum(w > o for w, o in hits.values())
    minus = sum(w < o for w, o in hits.values())
    p = sign_test(plus, minus)
    diff = 100 * (rate[ARMS[0]] - rate[ARMS[1]])
    print("\nFound: %.1f %% %s, %.1f %% %s, difference %.1f points" % (100 * rate[first], first, 100 * rate[second], second, diff))
    print("Test cases found more often: %s %d, %s %d, equal %d; sign test p = %.3f" % (first, plus, second, minus, n - plus - minus, p))
    print("Rows outside the key per run: %.1f %s, %.1f %s" % (out[first], first, out[second], second))
    print("The two matchers agree on %d of %d rows" % (sum(r["a"] == r["b"] for r in rows), len(rows)))
    more = lambda a, b: a > 1.2 * b
    if diff >= 5 and p <= 0.05:
        dec = "mixed: more found, but more than 20 % more rows outside the key" if more(out[ARMS[0]], out[ARMS[1]]) else "%s better" % first
    elif diff <= -5 and p <= 0.05:
        dec = "%s worse" % first
    else:
        dec = "tie"
    print("Decision: " + dec)
    print("\n| Test case | Group | %s | %s |\n| --- | --- | --- | --- |" % (first, second))
    for s, k in key.items():
        w, o = hits[s]
        print("| %s %s | %s | %d/%d | %d/%d |" % (s, k["name"].replace("|", "/"), k["group"], round(w * len(runs[ARMS[0]])), len(runs[ARMS[0]]), round(o * len(runs[ARMS[1]])), len(runs[ARMS[1]])))


if __name__ == "__main__":
    if len(sys.argv) in (4, 5) and sys.argv[1] == "prepare" and sys.argv[4:] in ([], ["rest"]):
        prepare(sys.argv[2], sys.argv[3], len(sys.argv) == 5)
    elif len(sys.argv) == 3 and sys.argv[1] == "rows":
        write_rows(sys.argv[2])
    elif len(sys.argv) in (3, 5) and sys.argv[1] == "score":
        score(*sys.argv[2:])
    else:
        sys.exit(__doc__)
