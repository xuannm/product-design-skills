#!/usr/bin/env python3
"""Turn a document into pages for a Figma design file: checks the content, divides what is too long, and writes the code that builds the pages. Standard library only, no network.

  python pages.py example strategy.json                an invented UX strategy in 14 pages, to begin from
  python pages.py check strategy.json                  what is too long, too small, without a picture or without a source
  python pages.py build strategy.json --out parts/     1.js, 2.js ...: run them one after the other with the tool that runs code in a Figma file

The kinds of pages and the form of the file stand in references/document-pages.md. It builds nothing itself and does not know whether a statement is true.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, re, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
NEEDS = {"cover": (), "statement": ("text",), "bars": ("items",), "line": ("x", "series"), "map": ("x", "y", "points"), "canvas": ("factors", "series"), "targets": ("items",), "tradeoffs": ("items",), "cards": ("items",),
         "choice": ("yes", "no"), "roadmap": ("lanes",), "tree": ("root", "branches"), "quote": ("text", "who"), "picture": ("caption", "points"), "compare": ("before", "after"), "table": ("head", "rows"), "journey": ("phases",), "blueprint": ("steps",)}
MOST = {"bars": ("items", 8, 12), "targets": ("items", 4, 6), "tradeoffs": ("items", 4, 6), "cards": ("items", 4, 4), "roadmap": ("lanes", 4, 3), "tree": ("branches", 5, 3), "table": ("rows", 6, 10), "journey": ("phases", 5, 3), "blueprint": ("steps", 5, 3)}   # list, most on a slide, most on an A4 page
ROOMY = {"table": 60, "bars": 12, "cards": 5}                                      # a report page grows with its content: a table stays whole
ROLES = ("finding", "question", "idea", "limit")                                  # the kinds of page that are told apart at a glance
FIELDS = {"bars": ("items", ("label", "value")), "targets": ("items", ("label", "from", "to")), "tradeoffs": ("items", ("left", "right", "at")), "cards": ("items", ("title",)), "roadmap": ("lanes", ("name", "items")), "tree": ("branches", ("label",)),
          "journey": ("phases", ("name", "feels")), "blueprint": ("steps", ("name",)), "map": ("points", ("name", "x", "y")), "line": ("series", ("name", "values")), "canvas": ("series", ("name", "values"))}
CELL = {"journey": 14, "blueprint": 11, "table": 12, "tree": 9, "roadmap": 14, "cards": 24}                             # most words in one cell
WORDS_IN = {"text", "title", "label", "does", "pain", "chance", "customer", "front", "back", "support", "why", "note", "caption", "name", "left", "right", "who", "root"}
BELOW = ("statement", "bars", "line", "map", "canvas", "targets", "tradeoffs", "cards", "choice", "roadmap", "tree", "quote", "table")         # may stand below another part on an A4 page
PICTURED = set(NEEDS) - {"cover", "statement", "quote", "table", "choice"}
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]|\b[A-Z]{2,5}-\d{1,3}\b", re.I)   # "(findings 6, 10)", "PAG-04": the reader has to look it up
FIGURE = re.compile(r"\d+(?:[.,]\d+)?\s?%|\b\d+ (?:of|in|von|trên) \d+\b", re.I)


class Wrong(Exception):
    pass


def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))
    return valid(d)


def valid(d):
    if not isinstance(d, dict) or not d.get("name") or not isinstance(d.get("pages"), list) or not d["pages"]:
        raise Wrong('the file needs "name" and a list "pages"')
    if d.setdefault("format", "report") not in ("report", "slide", "a4"):
        raise Wrong('format is "report" (1920 wide, at least 1080 high), "slide" (1920 x 1080, projected) or "a4" (1240 x 1754)')
    for i, p in enumerate(d["pages"], 1):
        more = p.get("also", []) if isinstance(p, dict) else []
        if more and (d["format"] != "a4" or not isinstance(more, list) or len(more) > 2 or p.get("kind") == "cover"):
            raise Wrong('page %d: "also" holds one or two further parts, on A4 pages only' % i)
        if any(not isinstance(x, dict) or x.get("kind") not in BELOW for x in more):
            raise Wrong("page %d: below another part may stand %s" % (i, ", ".join(BELOW)))
    for i, p in [(i, x) for i, p in enumerate(d["pages"], 1) for x in [p] + (p.get("also", []) if isinstance(p, dict) else [])]:
        kind = p.get("kind") if isinstance(p, dict) else None
        if kind not in NEEDS:
            raise Wrong("page %d: kind must be one of %s" % (i, ", ".join(NEEDS)))
        for k in ("title",) + NEEDS[kind]:
            if not p.get(k):
                raise Wrong('page %d (%s): "%s" is missing' % (i, kind, k))
        if p.get("role") not in (None,) + ROLES:
            raise Wrong('page %d: role is one of %s' % (i, ", ".join(ROLES)))
        if kind in FIELDS:
            name, need = FIELDS[kind]
            for x in p[name]:
                for k in need:
                    if not isinstance(x, dict) or x.get(k) is None:
                        raise Wrong('page %d (%s): every entry of "%s" needs "%s"' % (i, kind, name, k))
        if kind == "compare" and any(not isinstance(p[k], dict) or not p[k].get("caption") for k in ("before", "after")):
            raise Wrong('page %d (compare): "before" and "after" each need a "caption"' % i)
        if kind in ("picture", "compare"):
            for x in ([p] if kind == "picture" else [p["before"], p["after"]]):
                for m in x.get("marks", []):
                    if not isinstance(m, dict) or any(not isinstance(m.get(k), (int, float)) or not 0 <= m[k] <= 1 for k in "xywh"):
                        raise Wrong('page %d (%s): a mark needs "x", "y", "w" and "h" from 0 to 1' % (i, kind))
        if kind in ("line", "canvas"):
            n = len(p["x"] if kind == "line" else p["factors"])
            for x in p["series"]:
                if len(x["values"]) != n:
                    raise Wrong('page %d (%s): "%s" has %d values for %d places' % (i, kind, x["name"], len(x["values"]), n))
        if kind == "line" and len(p["x"]) < 2:
            raise Wrong("page %d (line): two points at least" % i)
        if kind == "table" and any(len(r) != len(p["head"]) for r in p["rows"]):
            raise Wrong("page %d (table): a row has not as many cells as the head" % i)
        if kind == "bars" and not max(x["value"] for x in p["items"]) > 0:
            raise Wrong("page %d (bars): one value above 0 at least" % i)
    return d


def divide(d):
    """The same document with long pages divided; nothing is made smaller."""
    d, out = copy.deepcopy(d), []
    for p in d["pages"]:
        if p["kind"] not in MOST or p.get("also"):
            out.append(p)
            continue
        name, slide, a4 = MOST[p["kind"]]
        most, rows = a4 if d["format"] == "a4" else ROOMY.get(p["kind"], slide) if d["format"] == "report" else slide, p[name]
        parts = -(-len(rows) // most)
        size, more, at = len(rows) // parts, len(rows) % parts, 0                       # evenly: 6 become 3 and 3, not 5 and 1
        for i in range(parts):
            n = size + (i < more)
            out.append(dict(p, **{name: rows[at:at + n]}, title=p["title"] + (" (%d/%d)" % (i + 1, parts) if parts > 1 else "")))
            at += n
    d["pages"] = out
    return d


def texts(x, key=""):
    """(name of the field, text) of everything that is read on a page"""
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in ("kind", "also", "source", "icon", "touch", "fail", "wait", "basis", "unit", "node", "role"):
                yield from texts(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from texts(v, key)
    elif isinstance(x, str):
        yield key, x


def check(d):
    out, count = [], lambda t: len(t.split())
    say = lambda i, code, text: out.append({"page": i, "code": code, "finding": text})
    pages = d["pages"]
    flat = [(i, x, p) for i, p in enumerate(pages, 1) for x in [p] + p.get("also", [])]
    for i, p, whole in flat:
        kind, all_text = p["kind"], list(texts(p))
        if count(p["title"]) > 16:
            say(i, "PAG-02", "title with %d words; 16 at most, one statement" % count(p["title"]))
        limit, total = {"journey": 170, "blueprint": 170, "table": 130, "tree": 110, "roadmap": 110}.get(kind, 85) * {"a4": 1.3, "report": 2.2}.get(d["format"], 1), sum(count(t) for k, t in all_text if t != p["title"])
        if total > limit and not (kind == "table" and d["format"] == "report"):
            say(i, "PAG-03", "%d words beside the title; about %d fit and are read" % (total, limit))
        cell = CELL.get(kind, 0) * (2 if d["format"] == "report" else 1)
        if cell:
            for k, t in all_text:
                if count(t) > cell and t not in (p["title"], p.get("note")):
                    say(i, "PAG-03", "'%s...' has %d words; %d at most in one field here" % (" ".join(t.split()[:4]), count(t), cell))
        if whole.get("also") and kind in MOST and len(p[MOST[kind][0]]) > MOST[kind][2]:
            say(i, "PAG-03", "%d entries in a part that shares its page; give it a page of its own" % len(p[MOST[kind][0]]))
        if kind == "table" and len(p["head"]) > (4 if d["format"] == "a4" else 6):
            say(i, "PAG-04", "%d columns: divide, or show what matters as a picture" % len(p["head"]))
        if kind == "map" and len(p["points"]) > 9:
            say(i, "PAG-03", "%d points; nine at most can be told apart" % len(p["points"]))
        if kind == "canvas" and (len(p["factors"]) > 8 or len(p["series"]) > 4):
            say(i, "PAG-03", "eight factors and four lines at most")
        if kind != "cover" and not (p.get("source") or whole.get("source")) and (kind in ("bars", "line", "targets", "map", "canvas", "quote") or any(FIGURE.search(t) for _, t in all_text)):
            say(i, "PAG-05", "a number, a comparison or a quote without source")
        if kind == "compare" and len(p.get("points", [])) > 3:
            say(i, "PAG-08", "%d points; three at most: what it does to people, what changed" % len(p["points"]))
        if kind != "table":
            for k, t in all_text:
                hit = LOOK_UP.search(t)
                if hit:
                    say(i, "PAG-10", "'%s' has to be looked up; say the thing itself, numbers and codes belong in the list at the end" % hit.group(0))
        if kind == "journey" and any(x.get("basis") not in ("researched", "assumed") for x in p["phases"]):
            say(i, "PAG-05", "a phase does not say whether it is researched or assumed")
    inner = [p for _, p, _ in flat if p["kind"] != "cover"]
    for i in range(2, len(pages)):
        if pages[i]["kind"] == pages[i - 1]["kind"] == pages[i - 2]["kind"]:
            say(i + 1, "PAG-12", "the third page in a row of the kind %s; show this one in another way" % pages[i]["kind"])
    if d.get("about") == "review":
        for i, p, _ in flat:
            if p["kind"] != "cover" and not (p.get("role") or p.get("label")):
                say(i, "PAG-11", "neither role nor label: nobody sees at once whether it is a finding, a question, an idea or a limit")
    tables, pictured = sum(p["kind"] == "table" for p in inner), sum(p["kind"] in PICTURED for p in inner)
    if tables > 1 and tables * 5 > len(inner):
        say(0, "PAG-04", "%d of %d pages are tables; one in five at most" % (tables, len(inner)))
    if len(inner) > 3 and pictured * 2 < len(inner):
        say(0, "PAG-04", "only %d of %d pages carry a chart, a map or a picture" % (pictured, len(inner)))
    if d.get("about") == "review":
        shown = [i for i, p, _ in flat if p["kind"] in ("compare", "picture")]
        if not any(p["kind"] == "compare" for p in inner):
            say(0, "PAG-08", "a review without a screen before and after")
        early = [i for i, p, _ in flat if p["kind"] == "table" and shown and i < max(shown)]
        if early:
            say(early[0], "PAG-04", "a table before the pictures; in a review the full list stands at the end")
    if d["format"] != "a4" and len(pages) > 20:
        say(0, "PAG-06", "%d pages: what is not needed for the decision goes into an appendix of its own" % len(pages))
    return out


def parts(d):
    """The code for Figma, in as many parts as the size of one call asks for."""
    code, pages, out, first = (HERE / "figma_pages.js").read_text(encoding="utf-8"), d["pages"], [], 0
    code = "\n".join(l for l in code.split("\n") if not l.startswith("//"))
    while first < len(pages):
        for last in range(len(pages), first, -1):
            some = dict(d, pages=[p if first <= i < last else {} for i, p in enumerate(pages)], upto=last)
            text = code.replace("/*DECK*/null", json.dumps(some, ensure_ascii=False, separators=(",", ":"))).replace("/*FROM*/0", str(first), 1)
            if len(text) <= SIZE and last - first <= 15:
                break
        else:
            raise Wrong("page %d alone is too large" % (first + 1))
        out.append(text)
        first = last
    return out


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    a = ap.parse_args()
    try:
        if a.job == "example":
            if a.file.exists():
                raise Wrong("%s is there already; it is not replaced" % a.file)
            a.file.write_text((HERE / "example-pages.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("Wrote %s" % a.file)
            return 0
        d = divide(load(a.file))
        found = check(d)
        for x in found:
            print("%s  %s  %s" % (x["code"], "page %d" % x["page"] if x["page"] else "document", x["finding"]))
        print("%d pages, %s: %s" % (len(d["pages"]), {"slide": "1920 x 1080, projected", "report": "1920 wide, report", "a4": "1240 x 1754"}[d["format"]], "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            folder = a.out or a.file.with_suffix("")
            folder.mkdir(parents=True, exist_ok=True)
            for i, text in enumerate(parts(d), 1):
                (folder / ("%d.js" % i)).write_text(text, encoding="utf-8")
                print("Wrote %s (%d letters)" % (folder / ("%d.js" % i), len(text)))
        return 1 if found else 0
    except (Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
