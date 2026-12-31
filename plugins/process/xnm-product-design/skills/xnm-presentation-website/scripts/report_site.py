#!/usr/bin/env python3
"""Build a report as a website: logo, fixed top bar, menu on the left, language switch at the top right, fixed footer with author, version and dates. For a design review, a benchmark, findings, a strategy on paper. Standard library only, no network.

  python report_site.py example folder                                an invented design review: report.json, brand.json, logo, pictures
  python report_site.py check folder/report.json                      gaps and faults (codes RPT-01 to RPT-09)
  python report_site.py build folder/report.json --one-file page.html one file to send
  python report_site.py build folder/report.json --out out-folder     index.html with its pictures beside it

Texts, languages and the brand file work as in presentation_site.py. The form of the file stands in references/report.md.
Exit code: 0 good, 1 findings (built all the same), 2 wrong call or unreadable file.
"""
import argparse, base64, html, json, pathlib, re, shutil, sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import presentation_site as p  # noqa: E402

UI = {"author": "Author", "version": "Version", "created": "Created", "changed": "Changed", "before": "Before", "after": "After", "menu": "Contents", "appendix": "Appendix", "previous": "Back", "following": "Next", "source": "Source", "decide": "To decide", "who": "Who", "by": "By when", "advice": "Our advice", "larger": "Show larger", "close": "Close", "language": "Language"}
KINDS = ("text", "picture", "compare", "flow", "cards", "bars", "quote", "table", "decisions", "note")
SEEN = ("picture", "compare", "flow", "bars")
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]", re.I)
many, e = p.many, lambda x: html.escape(str(x), quote=True)


def initials(name):
    w = re.sub(r"\(.*?\)", "", name).split() or ["?"]
    return (w[0][0] + (w[-1][0] if len(w) > 1 else "")).upper()


def mark(name):
    """No logo given: a mark from the initials of the author. It stands for the paper and is never shown as the logo of a company."""
    i = initials(name)
    return '<svg class="logo" viewBox="0 0 36 36" role="img" aria-label="%s"><path d="M0 0h36v26L26 36H0z" fill="var(--accent)"/><text x="18" y="23.5" text-anchor="middle" font-size="15" font-weight="700" fill="var(--paper)">%s</text></svg>' % (e(i), e(i))


class Report(p.Site):
    def __init__(self, path, brand=None):
        super().__init__(path, brand)
        self.parts = many(self.d.get("sections"))
        if not self.parts:
            raise p.Wrong('the report needs "sections"')
        for i, s in enumerate(self.parts, 1):
            if not isinstance(s, dict) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", str(s.get("id", ""))) or not s.get("title"):
                raise p.Wrong('section %d needs "title" and an "id" of small letters, digits and hyphens' % i)
            for b in many(s.get("blocks")):
                if not isinstance(b, dict) or b.get("kind") not in KINDS:
                    raise p.Wrong('section "%s": kind must be one of %s' % (s["id"], ", ".join(KINDS)))

    def ui(self, key):
        mine = self.d.get("labels", {})
        return {x: mine.get(x, {}).get(key) or UI[key] for x in self.langs}


def shots(b):
    k = b["kind"]
    return [b] if k == "picture" else [b["before"], b["after"]] if k == "compare" else many(b.get("items")) if k in ("flow", "cards") else []


def findings(r):
    out, d = [], r.d
    say = lambda c, l, w, t: out.append({"code": c, "level": l, "where": str(w), "finding": t})
    if not d.get("purpose"):
        say("RPT-01", "M", "report", '"purpose" is missing: who reads this, and what do they know or decide afterwards')
    for k in ("author", "version", "created"):
        if not d.get(k):
            say("RPT-02", "M", "footer", '"%s" is missing' % k)
    if not r.b.get("logo"):
        say("RPT-02", "m", "brand", "no logo: a mark from the initials of the author stands in its place")
    ids = [s["id"] for s in r.parts]
    for x in sorted({i for i in ids if ids.count(i) > 1}):
        say("RPT-03", "C", x, "this id is there twice")
    main = [s for s in r.parts if not s.get("appendix")]
    kinds = lambda s: [b["kind"] for b in many(s.get("blocks"))]
    if main and not set(kinds(main[0])) & set(SEEN):
        say("RPT-04", "M", main[0]["id"], "the first section shows no picture")
    bare = [s["id"] for s in main if not set(kinds(s)) & set(SEEN)]
    if len(bare) * 2 > len(main):
        say("RPT-04", "M", "report", "%d of %d sections show nothing to look at: %s" % (len(bare), len(main), ", ".join(bare)))
    tables = [s["id"] for s in main if "table" in kinds(s)]
    if len(tables) > 1 and len(tables) * 5 > len(main):
        say("RPT-05", "M", ", ".join(tables), "tables in %d of %d sections; full lists belong in the appendix" % (len(tables), len(main)))
    if d.get("about") == "review" and not any("compare" in kinds(s) for s in main):
        say("RPT-06", "M", "report", "a review without a screen before and after")
    for s in r.parts:
        if len(r.text(s["title"])[0].split()) > 16:
            say("RPT-07", "m", s["id"], "a title of more than 16 words")
        for b in many(s.get("blocks")):
            for x in shots(b):
                if b["kind"] != "cards" and not x.get("file"):
                    say("RPT-06", "M", s["id"], "a picture is missing: %s" % r.text(x.get("caption") or x.get("title"))[0])
                if x.get("file") and not (r.dir / x["file"]).is_file():
                    say("RPT-06", "C", s["id"], "%s is not there" % x["file"])
                if x.get("file") and not (x.get("alt") or x.get("caption") or x.get("title")):
                    say("RPT-06", "M", s["id"], "%s has no words that say what it shows" % x["file"])
            if b["kind"] in ("bars", "quote") and not b.get("source"):
                say("RPT-08", "M", s["id"], "numbers or a quote without a source")
            if b["kind"] != "table" and not s.get("appendix"):
                hit = LOOK_UP.search(json.dumps(b, ensure_ascii=False))
                if hit:
                    say("RPT-09", "M", s["id"], "'%s' has to be looked up; say and show the thing itself" % hit.group(0))
    page(r, lambda f: "")
    for lang, where in r.missing:
        say("RPT-07", "M", where or "text", "no text in '%s'" % lang)
    for x in r.langs:
        gap = [k for k in UI if x != "en" and not d.get("labels", {}).get(x, {}).get(k)]
        if gap:
            say("RPT-07", "m", "labels", "%s: still in English: %s" % (x, ", ".join(gap)))
    for a, b in (("accent", "paper"), ("ink", "paper")):
        c = p.contrast(r.colours[a], r.colours[b])
        if c < 4.5:
            say("RPT-02", "M", "brand", "%s on %s: contrast %.1f to 1, below 4.5" % (a, b, c))
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


def page(r, src):
    d, t, u = r.d, r.t, r.u
    r.words = {x: [] for x in r.langs}
    logo = '<img class="logo" src="%s" alt="%s">' % (e(src(r.brand_dir / r.b["logo"])), e(r.b.get("name", ""))) if r.b.get("logo") else mark(r.text(d.get("author") or d["title"])[0])

    def shot(x, w, cls=""):
        words = r.text(x.get("alt") or x.get("caption") or x.get("title"))[0]
        marks = "".join('<i style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%"></i>' % tuple(100 * float(m[k]) for k in "xywh") for m in many(x.get("marks")))
        inner = '<button class="shot" title="%s"><span><img src="%s" alt="%s">%s</span></button>' % (UI["larger"], e(src(r.dir / x["file"])), e(words), marks) if x.get("file") else '<div class="shot none">%s</div>' % e(words)
        return '<figure class="%s">%s%s</figure>' % (cls, inner, w)

    def source(b, w):
        return '<p class="src">%s: %s</p>' % (u("source"), t(b["source"], where=w)) if b.get("source") else ""

    def block(b, w):
        k = b["kind"]
        points = lambda: '<ul class="points">%s</ul>' % "".join(t(x, "li", where=w) for x in many(b.get("points"))) if b.get("points") else ""
        if k == "text":
            return '<div class="text">%s%s</div>' % ("".join(t(x, "p", where=w) for x in many(b.get("text"))), points())
        if k == "note":
            return '<aside class="note">%s</aside>' % t(b["text"], "p", where=w)
        if k == "picture":
            return '<div class="one">%s<div>%s%s</div></div>' % (shot(b, ""), t(b.get("caption", ""), "p", "cap", w), points()) if b.get("points") else shot(b, t(b.get("caption", ""), "figcaption", where=w), "full")
        if k == "compare":
            return '<div class="two">%s</div>%s' % ("".join(shot(b[x], '<figcaption>%s %s</figcaption>' % (u(x, "b", x), t(b[x].get("caption", ""), where=w)), x) for x in ("before", "after")), points())
        if k == "flow":
            return '<ol class="flow">%s</ol>' % "".join("<li>%s</li>" % shot(x, "<figcaption>%s %s</figcaption>" % (t(x.get("title", ""), "b", where=w), t(x.get("text", ""), where=w))) for x in many(b["items"]))
        if k == "cards":
            return '<div class="cards">%s</div>' % "".join("<div>%s%s%s</div>" % (shot(x, "") if x.get("file") else "", t(x["title"], "h3", where=w), t(x.get("text", ""), "p", where=w)) for x in many(b["items"]))
        if k == "bars":
            top = max([x["value"] for x in b["items"]] + [0]) or 1
            return '<div class="bars">%s</div>%s' % ("".join('<div%s>%s<i style="width:%.1f%%"></i><b>%s</b></div>' % (' class="on"' if x.get("mark") else "", t(x["label"], where=w), 62 * x["value"] / top, e("{:g}".format(x["value"])) + e(b.get("unit", ""))) for x in b["items"]), source(b, w))
        if k == "quote":
            return '<blockquote>%s<footer>%s</footer></blockquote>%s' % (t(b["text"], "p", where=w), t(b.get("who", ""), where=w), source(b, w))
        if k == "decisions":
            return '<div class="decide">%s</div>' % "".join('<div>%s<dl>%s</dl></div>' % (t(x["what"], "h3", where=w), "".join("<div>%s%s</div>" % (u(a, "dt"), t(x[a], "dd", where=w)) for a in ("advice", "who", "by") if x.get(a))) for x in many(b["items"]))
        return '<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>%s' % ("".join(t(x, "th", where=w) for x in b["head"]), "".join("<tr>%s</tr>" % "".join(t(x, "td", where=w) for x in row) for row in b["rows"]), source(b, w))

    menu, body, late = [], [], False
    for i, s in enumerate(r.parts):
        if s.get("appendix") and not late:
            late = True
            menu.append(u("appendix", "p", "group"))
        elif s.get("group"):
            menu.append(t(s["group"], "p", "group", s["id"]))
        menu.append('<a href="#%s">%s</a>' % (s["id"], t(s.get("menu") or s["title"], where=s["id"])))
        lead = t(s["lead"], "p", "lead", s["id"]) if s.get("lead") else ""
        if i:
            head = "<header>%s%s</header>" % (t(s["title"], "h2", where=s["id"]), lead)
        else:
            head = '<header class="open">%s%s%s</header>' % (t(d["status"], "p", "status", "status") if d.get("status") else "", t(s["title"], "h1", where=s["id"]), lead or t(d.get("purpose", ""), "p", "lead", "purpose"))
        body.append('<section id="%s"%s>%s%s</section>' % (s["id"], "" if i else ' class="first"', head, "".join(block(b, s["id"]) for b in many(s.get("blocks")))))
    langs = '<div class="langs" role="group" aria-label="%s">%s</div>' % (UI["language"], "".join('<button data-lang="%d" lang="%s" aria-pressed="%s">%s</button>' % (i, x, "false" if i else "true", x.upper()) for i, x in enumerate(r.langs))) if len(r.langs) > 1 else ""
    facts = "".join("<span>%s <b>%s</b></span>" % (u(k), t(d[k], where=k)) for k in ("author", "version", "created", "changed") if d.get(k))
    face = "".join('@font-face{font-family:"%s";src:url("%s") format("woff2");font-weight:%s}' % (e(f.get("family", r.b.get("font", "Brand"))), src(r.brand_dir / f["file"]), e(f.get("weight", "100 900"))) for f in many(r.b.get("font_files")))
    look = face + ":root{" + "".join("--%s:%s;" % (k.replace("_", "-"), v) for k, v in r.colours.items()) + '--font:%sInter,system-ui,"Segoe UI",Arial,sans-serif}' % ('"%s",' % re.sub(r'["<>;{}]', "", r.b["font"]) if r.b.get("font") else "")
    near = '<div class="near"><button data-near="-1">%s</button><button data-near="1">%s</button></div>' % (u("previous"), u("following"))
    name, more, notice, close = t(d["title"], "b", "name", "title"), u("menu"), t(r.b.get("copyright", "")) + " " + t(r.b.get("notice", "")), u("close")
    data = json.dumps({"langs": r.langs, "words": r.words, "title": r.text(d["title"]), "close": r.text(r.ui("close"))}, ensure_ascii=False).replace("<", "\\u003c")
    # the list of words is complete only now: nothing that calls t() may stand below
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s\n%s</style></head><body>'
            '<header id="bar"><a class="home" href="#%s">%s</a>%s<button id="menu" aria-expanded="false">%s</button>%s</header><nav id="side" aria-label="%s">%s</nav><main>%s%s</main>'
            '<footer id="foot">%s<span class="last">%s</span></footer><dialog id="big"><button>%s</button><div></div></dialog><script type="application/json" id="data">%s</script><script>%s</script></body></html>') % (
        r.langs[0], e(r.text(d["title"])[0]), look, (HERE / "report.css").read_text(encoding="utf-8"), r.parts[0]["id"], logo, name, more, langs, UI["menu"], "".join(menu), "".join(body), near, facts,
        notice, close, data, (HERE / "report.js").read_text(encoding="utf-8"))


def content(f):
    """The file. A drawing that names no size of its own gets one from its viewBox; without it a browser shows it with no width."""
    raw = f.read_bytes()
    if f.suffix.lower() == ".svg":
        s = raw.decode("utf-8", errors="replace")
        head, box = re.search(r"<svg\b[^>]*>", s), re.search(r'viewBox="[\d.+-]+[ ,]+[\d.+-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', s)
        if head and box and not re.search(r"\swidth=", head.group(0)):
            raw = (s[:head.start()] + head.group(0).replace("<svg", '<svg width="%s" height="%s"' % box.groups(), 1) + s[head.end():]).encode("utf-8")
    return raw


def build(r, out, one):
    if one:
        one = pathlib.Path(one)
        one.parent.mkdir(parents=True, exist_ok=True)

        def inside(f):
            f = pathlib.Path(f)
            return "data:%s;base64,%s" % (p.TYPES.get(f.suffix.lower(), "application/octet-stream"), base64.b64encode(content(f)).decode()) if f.is_file() else ""
        one.write_text(page(r, inside), encoding="utf-8")
        return one
    out, taken = pathlib.Path(out), {}
    (out / "media").mkdir(parents=True, exist_ok=True)

    def put(f):
        f = pathlib.Path(f).resolve()
        if f.is_file() and f not in taken:
            name = f.name
            while name in taken.values():
                name = "x-" + name
            (out / "media" / name).write_bytes(content(f))
            taken[f] = name
        return "media/" + taken[f] if f in taken else ""
    (out / "index.html").write_text(page(r, put), encoding="utf-8")
    return out / "index.html"


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("path")
    for x in ("--brand", "--out", "--one-file"):
        ap.add_argument(x)
    a = ap.parse_args()
    try:
        if a.job == "example":
            if pathlib.Path(a.path).exists():
                raise p.Wrong("%s is there already; nothing is replaced" % a.path)
            shutil.copytree(HERE / "example-report", a.path)
            for f in ("brand.json", "logo.svg", "logo-on-band.svg"):
                shutil.copyfile(HERE / "example" / f, pathlib.Path(a.path) / f)
            print("Wrote %s" % a.path)
            return 0
        r = Report(a.path, a.brand)
        found = findings(r)
        for x in found:
            print("%s  %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        print("%d sections, languages %s: %s" % (len(r.parts), ", ".join(r.langs), "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            if not a.out and not a.one_file:
                raise p.Wrong("say where to: --out FOLDER or --one-file FILE")
            made = build(r, a.out, a.one_file)
            print("Wrote %s (%.1f MB)" % (made, made.stat().st_size / 1e6))
        return 1 if found else 0
    except (p.Wrong, OSError, KeyError, TypeError, AttributeError, ValueError) as x:
        print("Stopped: %s" % (x if isinstance(x, (p.Wrong, OSError)) else "the file does not have the expected form (%s: %s); see references/report.md" % (type(x).__name__, x)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
