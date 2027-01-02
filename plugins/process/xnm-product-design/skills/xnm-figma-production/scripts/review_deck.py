#!/usr/bin/env python3
"""Turn the results of a review into a deck for a Figma design file: checks the content and writes the code that builds the pages. Standard library only, no network.

  python review_deck.py example deck.json               an invented review in 17 pages, to begin from
  python review_deck.py check deck.json                 what is missing, too long or hard to understand
  python review_deck.py build deck.json --out parts/    1.js, 2.js ...: run them one after the other with the tool that runs code in a Figma file

Kinds of pages, form of the file and how the words are written: references/review-deck.md. It does not know whether a statement is true.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, re, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 48000                          # a tool takes about 50 000 letters of code in one call
NEEDS = {"cover": ("title", "sub"), "conclusion": ("label", "title", "total", "levels", "note", "points"), "overview": ("label", "title", "screen", "pins"), "part": ("no", "title", "text", "items"),
         "screen": ("label", "title", "screen", "side"), "screens": ("label", "title", "screens"), "table": ("label", "title", "table"), "contrast": ("label", "title", "rows"),
         "questions": ("label", "title", "groups"), "ideas": ("label", "title", "items"), "limits": ("label", "title", "intro", "items"), "list": ("label", "title", "table"), "priority": ("label", "title", "columns", "rows", "items", "first"), "beforeafter": ("label", "title", "before", "after", "changes"), "charts": ("label", "title", "items")}
MOST = {("priority", "first"): 4, ("beforeafter", "changes"): 3, ("charts", "items"): 4, ("conclusion", "points"): 4, ("conclusion", "levels"): 3, ("overview", "pins"): 6, ("part", "items"): 6, ("screens", "screens"): 3, ("contrast", "rows"): 5, ("ideas", "items"): 5, ("limits", "items"): 6}
SIDES, SKETCHES = ("gap", "steps", "list", "note", "table", "part"), ("change", "flow", "bars")
CHARTS = {"bars": ("items",), "stack": ("series", "items"), "share": ("items",), "line": ("x", "series"), "heat": ("columns", "rows"), "change": ("items",)}
DEVICES = ("display", "phone", "tablet", "laptop", "monitor", "browser", "none")
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|lỗi|mục)\s*#?\d+[^()\[\]]*[)\]]|\b[A-Z]{2,5}-\d{1,3}\b|\b\d{1,6}:\d{1,7}\b(?!\s*(?:am|pm|h|giờ|uhr)\b)", re.I)
CLOCK = re.compile(r"\b[0-2]?\d:[0-5]\d\b")
PLAN = re.compile(r"\b(?:sprint|week|tuần|Woche)\s*\d+|\b\d+\s*(?:person[- ]days?|man[- ]days?|ngày công|giờ công)\b", re.I)


class Wrong(Exception):
    pass


def valid(d):
    if not isinstance(d, dict) or not d.get("name") or not isinstance(d.get("pages"), list) or not d["pages"]:
        raise Wrong('the file needs "name" and a list "pages"')
    if d.get("device", "display") not in DEVICES:
        raise Wrong("device is one of %s" % ", ".join(DEVICES))
    for i, p in enumerate(d["pages"], 1):
        if not isinstance(p, dict) or p.get("kind") not in NEEDS:
            raise Wrong("page %d: kind is one of %s" % (i, ", ".join(NEEDS)))
        gone = [k for k in NEEDS[p["kind"]] if p.get(k) in (None, "", [])]
        if gone:
            raise Wrong("page %d (%s) needs %s" % (i, p["kind"], ", ".join(gone)))
        for s in p.get("side") or []:
            if s.get("kind") not in SIDES:
                raise Wrong("page %d: a part of side is one of %s" % (i, ", ".join(SIDES)))
        for s in p["items"] if p["kind"] == "ideas" else []:
            if s.get("sketch") and s["sketch"].get("kind") not in SKETCHES:
                raise Wrong("page %d: a sketch is one of %s" % (i, ", ".join(SKETCHES)))
        for c in p["items"] if p["kind"] == "charts" else []:
            if c.get("chart") not in CHARTS:
                raise Wrong("page %d: a chart is one of %s" % (i, ", ".join(CHARTS)))
            if not c.get("title") or any(not c.get(k) for k in CHARTS[c["chart"]]):
                raise Wrong("page %d: the chart %s needs title, %s" % (i, c["chart"], ", ".join(CHARTS[c["chart"]])))
            wide = len(c["series"]) if c["chart"] == "stack" else len(c["x"]) if c["chart"] == "line" else len(c["columns"]) if c["chart"] == "heat" else 0
            if wide and any(len(r["values"]) != wide for r in (c["series"] if c["chart"] == "line" else c["rows"] if c["chart"] == "heat" else c["items"])):
                raise Wrong("page %d: every row of the chart %s has as many values as it has names" % (i, c["chart"]))
        for t in [p.get("table")] + [s for s in p.get("side") or [] if s["kind"] == "table"]:
            if t and any(len(r) != len(t["head"]) for r in t["rows"]):
                raise Wrong("page %d: every row of the table has as many cells as its head" % i)
    return d


def load(path):
    try:
        return valid(json.loads(pathlib.Path(path).read_text(encoding="utf-8")))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def texts(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from texts(y)
    elif isinstance(x, dict):
        for k, y in x.items():
            if k not in ("kind", "node", "hash", "tone", "url"):
                yield from texts(y)


def check(d):
    out, pages, kinds = [], d["pages"], [p["kind"] for p in d["pages"]]
    say = lambda i, code, what: out.append({"page": i, "code": code, "what": what})
    if kinds[0] != "cover":
        say(1, "DECK-01", "the deck begins with a cover")
    for need, why in (("conclusion", "the conclusion stands on a page of its own, directly behind the cover"), ("limits", "nothing says what was not judged"), ("list", "the full list of findings is missing at the end")):
        if need not in kinds:
            say(0, "DECK-02", why)
    for i, p in enumerate(pages, 1):
        k = p["kind"]
        if k != "cover" and len(p["title"]) > 72:
            say(i, "DECK-03", "title of %d letters: one short sentence, 72 at most" % len(p["title"]))
        for (kind, key), most in MOST.items():
            if kind == k and len(p[key]) > most:
                say(i, "DECK-04", "%d %s, %d at most: divide or leave out" % (len(p[key]), key, most))
        if any(LOOK_UP.search(CLOCK.sub("", t)) for t in texts(p)):
            say(i, "DECK-05", "a code nobody can look up: say the thing itself, and give the place as a link with its name")
        if k in ("screen", "screens", "table") and not p.get("links"):
            say(i, "DECK-11", "no link to the place in the source: links with the name of page and frame")
        if k == "contrast" and any(not isinstance(r.get(s), dict) or not r[s].get("from") for r in p["rows"] for s in ("a", "b")):
            say(i, "DECK-11", "two statements said to differ, and not where each stands: text in the words of the source, from with name and url")
        if k == "list" and any(not any(isinstance(c, dict) and (c.get("url") or c.get("links")) for c in r) for r in p["table"]["rows"]):
            say(i, "DECK-11", "a finding in the list without a link that opens its place")
        if k != "list":
            long = [t for t in texts(p) if len(t.split()) > 45]
            if long:
                say(i, "DECK-06", "a text of more than 45 words: %s ..." % long[0][:40])
        if any(PLAN.search(t) for t in texts(p)):
            say(i, "DECK-07", "a week, a sprint or effort: only what the team gave, a review makes no project plan")
        if k in ("screen", "screens", "table", "contrast") and p.get("level") not in (0, 1, 2, 3):
            say(i, "DECK-12", "no level: 1 people cannot go on or are misled, 2 they lose time or make mistakes, 3 they notice it; 0 when the page is no finding")
        if k == "priority":
            if any(not (1 <= x.get("row", 0) <= len(p["rows"]) and 1 <= x.get("column", 0) <= len(p["columns"])) for x in p["items"]) or len(p["rows"]) != 3 or len(p["columns"]) != 3:
                say(i, "DECK-13", "three rows, three columns, and each finding in one of the nine fields: row and column from 1")
            if any(sum(1 for y in p["items"] if (y.get("row"), y.get("column")) == (x.get("row"), x.get("column"))) > 3 for x in p["items"]):
                say(i, "DECK-13", "more than three findings in one field: join them, the full list stands at the end")
        if k == "charts" and any(not c.get("source") for c in p["items"]):
            say(i, "DECK-14", "a chart without its source: where the numbers come from, and how many people or screens")
        if k == "beforeafter" and not p.get("links"):
            say(i, "DECK-11", "no link to the place in the source: links with the name of page and frame")
        if k == "beforeafter" and any(not (p[s].get("node") or p[s].get("hash")) for s in ("before", "after")):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture; for the proposal a copy of the frame, changed")
        if k == "questions":
            rows = [r for g in p["groups"] for r in g["rows"]]
            if any(len(r) < 2 or not r[1] for r in rows):
                say(i, "DECK-08", "a question without the department that can answer it")
            if any(not r[0].rstrip().endswith("?") for r in rows):
                say(i, "DECK-08", "a question that is no question: write it in full, with a question mark")
        if k in ("screen", "overview") and not (p["screen"].get("node") or p["screen"].get("hash")):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture")
        if k == "screens" and any(not (s.get("node") or s.get("hash")) for s in p["screens"]):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture")
    shape = [(p["kind"], tuple(s["kind"] for s in p.get("side") or [])) for p in pages]
    for i in range(1, len(shape)):
        if shape[i] == shape[i - 1]:
            say(i + 1, "DECK-10", "the same layout as the page before: say it in another form")
    return out


def parts(d):
    code = (HERE / "review_deck.js").read_text(encoding="utf-8")
    frame = {k: v for k, v in d.items() if k != "pages"}
    code = re.sub(r"(?m)^ *//.*\n", "", code)
    plain = re.sub(r"(?s)const CHART = \{.*?\}\};\n(?=const SIDE)", "const CHART = {};\n", code)            # a part without charts does not carry them
    write = lambda pages, first: (code if any(p["kind"] == "charts" for p in pages) else plain).replace("/*DECK*/null", json.dumps(dict(frame, pages=pages), ensure_ascii=False, separators=(",", ":"))).replace("FROM = 0;", "FROM = %d;" % first, 1)
    made, now, first = [], [], 0
    for i, p in enumerate(d["pages"]):
        if now and len(write(now + [p], first)) > SIZE:
            made.append(write(now, first))
            now, first = [], i
        now.append(p)
    made.append(write(now, first))
    if any(len(m) > SIZE for m in made):
        raise Wrong("one page alone is too long for one call: divide it")
    return made


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("example", "check", "build"))
    ap.add_argument("file")
    ap.add_argument("--out", default="parts")
    a = ap.parse_args()
    try:
        if a.do == "example":
            f = pathlib.Path(a.file)
            if f.exists():
                raise Wrong("%s is there already, nothing was changed" % f)
            f.write_text((HERE / "example-review-deck.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("wrote", f)
            return 0
        d = load(a.file)
        found = check(d)
        for x in found:
            print("%-8s %s %s" % ("page %d" % x["page"] if x["page"] else "deck", x["code"], x["what"]))
        if a.do == "build":
            out = pathlib.Path(a.out)
            out.mkdir(parents=True, exist_ok=True)
            made = parts(d)
            for i, m in enumerate(made, 1):
                (out / ("%d.js" % i)).write_text(m, encoding="utf-8")
            print("%d pages in %d parts: %s" % (len(d["pages"]), len(made), out))
        print("%d findings" % len(found))
        return 1 if found else 0
    except (Wrong, KeyError, TypeError, AttributeError) as x:
        print("WRONG:", x if isinstance(x, Wrong) else "the file is not in the right form: %r" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
