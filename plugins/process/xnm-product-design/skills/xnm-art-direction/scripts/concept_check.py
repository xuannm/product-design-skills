#!/usr/bin/env python3
"""Are several concepts really different, or one design in other colours? Compares HTML files with their colours taken away. Standard library only.

  python concept_check.py concept-1.html concept-2.html concept-3.html [--json result.json]

For each pair it says "same" or "different" for: order of elements, layout rules, letters (families), sizes of letters, corners, distances, lines and
shadows. And whether the words are the same, because concepts are compared with the same content.
Result of a pair:
  one design     order and layout are the same, or fewer than three of the seven differ. A copy in another dress
  look at it     three or four differ, or the layout rules are nearly the same
  different      at least five differ, among them order or layout
Exit code 0: every pair is different. 1: a pair is one design, or the words differ much. 3: only "look at it". 2: the call is wrong.

It reads the code of the page and not the picture: styles set by a script, pictures and drawings are not seen, and it cannot say which concept is
good, or whether two different arrangements have the same idea. That is judged on the pictures.
"""
import collections, difflib, html.parser, itertools, json, pathlib, re, sys

COLOUR = re.compile(r"#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|hwb|oklch|oklab|lab|lch|color|color-mix)\([^()]*(?:\([^()]*\)[^()]*)*\)", re.I)
PAINT = re.compile(r"^(?:color|background(?:-color|-image)?|fill|stroke|border(?:-\w+)?-color|outline-color|caret-color|accent-color|text-decoration-color|color-scheme|filter|opacity)$")
LAYOUT = re.compile(r"^(?:display|grid-(?:template|auto|column|row|area)[\w-]*|flex(?:-\w+)?|position|columns|column-count|float|order|align-\w+|justify-\w+|place-\w+|writing-mode)$")
SPACE = re.compile(r"^(?:margin|padding|gap|row-gap|column-gap|inset)(?:-\w+)*$")
SKIP = {"script", "style", "template", "noscript", "head", "title"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
NAMES = ("order of elements", "layout rules", "letters", "sizes of letters", "corners", "distances", "lines and shadows")


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.order, self.words, self.css, self.inline = [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if not any(t in SKIP or t == "svg" for t in self.stack) and tag not in SKIP | {"html", "body", "meta", "link"}:
            self.order.append(tag)
            if d.get("style"):
                self.inline.append(d["style"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "style":
            self.css.append(data)
        elif not any(t in SKIP for t in self.stack):
            self.words += re.findall(r"[^\W_]+", data.lower())


def declarations(css):
    """[(property, value)] in order, variables filled in, colours taken out."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    values = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;{}]+)", css))
    for _ in range(5):
        css = re.sub(r"var\(\s*(--[\w-]+)\s*(?:,[^()]*)?\)", lambda m: values.get(m.group(1), m.group(0)).strip(), css)
    out = []
    for prop, value in re.findall(r"(?:^|[;{\s])([a-z-]+)\s*:\s*([^;{}]+)", css, re.I):
        prop, value = prop.lower(), re.sub(r"\s+", " ", COLOUR.sub("", value).replace("!important", "")).strip().lower()
        if value and not prop.startswith("--") and not PAINT.match(prop):
            out.append((prop, value))
    return out


def facts(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    p = Page()
    p.feed(text)
    rules = declarations("\n".join(p.css) + "\n" + "\n".join("{%s;}" % s for s in p.inline))
    family = set()
    for prop, value in rules:
        if prop == "font-family":
            family.add(value.split(",")[0].strip("\"' "))
        elif prop == "font":
            m = re.search(r"\d(?:px|rem|em|pt|%|vw)?(?:\s*/\s*[\d.]+\w*)?\s+([^,]+)", value)
            family |= {m.group(1).strip("\"' ")} if m else set()
    size = {m for prop, v in rules if prop in ("font-size", "font") for m in re.findall(r"(?<![/\w.])\d*\.?\d+(?:px|rem|em|pt|vw)", v.split("/")[0])}
    pick = lambda test: collections.Counter((a, b) for a, b in rules if test(a))
    return {"order": p.order, "words": collections.Counter(p.words), "layout": pick(lambda a: LAYOUT.match(a)), "letters": family - {"inherit", ""}, "sizes": size,
            "corners": {b for a, b in rules if "radius" in a and b not in ("0", "0px")}, "distances": pick(lambda a: SPACE.match(a)),
            "lines": pick(lambda a: a.startswith("border") and "radius" not in a or a.endswith("shadow") or a.startswith("outline"))}


def alike(a, b):
    """Share of what two sets or counters have in common, 0 to 1. Two empty ones are alike."""
    a, b = (x if isinstance(x, collections.Counter) else collections.Counter(x) for x in (a, b))
    whole = sum((a | b).values())
    return sum((a & b).values()) / whole if whole else 1.0


def compare(a, b):
    share = {"order of elements": difflib.SequenceMatcher(None, a["order"], b["order"], autojunk=False).ratio(), "layout rules": alike(a["layout"], b["layout"]),
             "letters": alike(a["letters"], b["letters"]), "sizes of letters": alike(a["sizes"], b["sizes"]), "corners": alike(a["corners"], b["corners"]),
             "distances": alike(a["distances"], b["distances"]), "lines and shadows": alike(a["lines"], b["lines"])}
    limit = {"order of elements": 0.85, "layout rules": 0.7}
    differ = [n for n in NAMES if share[n] < limit.get(n, 0.6)]
    words = alike(a["words"], b["words"])
    frame = "order of elements" in differ, "layout rules" in differ
    if not any(frame) or len(differ) < 3:
        verdict = "one design"
    elif len(differ) >= 5 and share["layout rules"] < 0.6:
        verdict = "different"
    else:
        verdict = "look at it"
    return {"verdict": verdict, "different": differ, "same": [n for n in NAMES if n not in differ], "share": {k: round(v, 2) for k, v in share.items()}, "same_words": round(words, 2)}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out = None
    if "--json" in argv and argv.index("--json") + 1 < len(argv):
        i = argv.index("--json")
        out = argv[i + 1]
        del argv[i:i + 2]
    if len(argv) < 2 or any(a.startswith("-") for a in argv):
        print(__doc__)
        return 2
    try:
        pages = {a: facts(a) for a in argv}
    except (OSError, UnicodeDecodeError) as why:
        print("Not done: %s" % why)
        return 2
    empty = [a for a, f in pages.items() if not f["order"]]
    if empty:
        print("Not done: no elements in the code of %s; a page that a script builds cannot be compared here" % ", ".join(empty))
        return 2
    pairs, code = [], 0
    for a, b in itertools.combinations(argv, 2):
        r = compare(pages[a], pages[b])
        pairs.append(dict(r, pair=[a, b]))
        print("%-11s %s and %s\n            different: %s\n            same: %s" % (r["verdict"].upper(), pathlib.Path(a).name, pathlib.Path(b).name, ", ".join(r["different"]) or "nothing", ", ".join(r["same"]) or "nothing"))
        if r["same_words"] < 0.6:
            print("            WORDS DIFFER: only %d%% are the same, so the concepts are not compared with the same content" % (100 * r["same_words"]))
        code = 1 if r["verdict"] == "one design" or r["same_words"] < 0.6 else code or (3 if r["verdict"] == "look at it" else 0)
    print("Compared without colours, in the code only. Whether a concept is good, and whether it has an idea of its own, is judged on the pictures.")
    if out:
        pathlib.Path(out).write_text(json.dumps({"pairs": pairs}, indent=1) + "\n", encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
