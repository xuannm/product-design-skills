#!/usr/bin/env python3
"""Build a report as a website that opens on one overview, then figures as charts, then the problems in short, and only then the detail. For a design
review, an audit, a study, a comparison, an analysis, a plan, a state of a project. One file, standard library only, no network.

  python report_site.py kinds                                          the kinds of report and the order of their sections
  python report_site.py start folder --kind audit --lang en,de         a report.json with that order; what is to be written says TODO
  python report_site.py check folder/report.json                       gaps and faults (codes RPT-01 to RPT-12)
  python report_site.py build folder/report.json --one-file page.html  one file to send
  python report_site.py build folder/report.json --out out-folder      index.html with its pictures beside it
  python report_site.py example folder                                 an invented report, where one lies beside this script

Every text is a string, or one string for each language: {"en": "...", "de": "..."}; the first of "languages" is that of the reader. The brand is a file of
its own (--brand FILE, else brand.json beside the content). Figures about problems are counted from the list "findings", never typed. The form of the
file stands in references/report.md. Exit code: 0 good, 1 findings (built all the same), 2 wrong call or unreadable file.
"""
import argparse, base64, collections, html, json, pathlib, re, shutil, sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
UI = {"author": "Author", "version": "Version", "confidential": "Confidential", "before": "Before", "after": "After", "menu": "Contents", "appendix": "Appendix", "previous": "Back", "following": "Next", "source": "Source",
      "who": "Who", "by": "By when", "advice": "Our advice", "larger": "Show larger", "close": "Close", "language": "Language", "critical": "Critical", "major": "Major", "minor": "Minor", "best": "Best practice", "problem": "Problem",
      "evidence": "Evidence", "effect": "Effect", "fix": "Proposed change", "where": "Where", "confidence": "How sure", "code": "Rule", "level": "Level", "all": "All", "search": "Search", "table": "As a table", "detail": "See the detail",
      "findings": "Findings", "none": "Nothing fits this choice.", "download": "Download the list (CSV)", "counted": "counted from the list of findings", "other": "Not named", "done": "Alone", "helped": "With help", "failed": "Not done", "of": "of",
      "effort": "Effort", "gain": "Effect on people", "low": "low", "middle": "middle", "high": "high", "first": "Do first", "expand": "Open all", "light": "Light", "dark": "Dark", "theme": "Appearance", "rows": "rows", "reading": "How to read it", "later": "Later", "plan": "Plan it",
      "read_bars": "Each bar is one group. The longer the bar, the higher the number beside it.", "read_stack": "Each bar is one group; its length is the total. The colours split the total; what they mean stands beside the dots.",
      "read_share": "The whole bar is everything that was counted. Each part shows how much of it belongs to one group.", "read_line": "From left to right: time. The higher the line, the higher the value.",
      "read_heat": "One field for each pair of row and column. The darker the field, the higher the number.", "read_change": "Grey dot: before. Coloured dot: now. The line between them is the change.",
      "read_priority": "Each card is one change. The higher it stands, the more it helps people; the further right, the more work it is. Top left comes first."}
LEVELS = {"critical": "#c0324b", "major": "#dd7f2a", "minor": "#3f74c9", "best": "#a3aebd"}
NIGHT = {"critical": "#e2657a", "major": "#e59a55", "minor": "#7ba6ec", "best": "#7f8b9b", "done": "#35ad92", "helped": "#e59a55", "failed": "#e2657a"}
RESULTS = {"done": "#0f8a70", "helped": "#dd7f2a", "failed": "#c0324b"}
SERIES = ("#2b5fd9", "#d97b2f", "#0e9c8a", "#8a5cd0", "#c99a1a", "#d2557e")
SERIES_NIGHT = ("#5b8af0", "#cf7a34", "#2aa794", "#a078e0", "#b8902c", "#dd6c93")
CHARTS = ("bars", "stack", "share", "line", "heat", "change")
KINDS = ("text", "picture", "compare", "flow", "cards", "quote", "table", "decisions", "note", "stats", "charts", "issues", "findings", "facts", "outcomes", "priority") + CHARTS
DEVICES = ("phone", "tablet", "laptop", "monitor", "browser", "display")                  # what a screen runs on; display: built in, such as in a vehicle or a kiosk
SEEN = ("picture", "compare", "flow", "stats", "charts", "outcomes", "priority") + CHARTS
FIGURES = ("charts", "outcomes") + CHARTS
TYPES = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif", ".woff2": "font/woff2"}
BRAND = {"accent": "#1857c9", "ink": "#12151c", "paper": "#ffffff", "band": "#12151c", "on_band": "#ffffff"}
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]", re.I)
TODO = re.compile(r"\b(?:TODO|lorem ipsum|TBD)\b", re.I)
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.4 5 12.6 0 18M12 3c-5 5.4-5 12.6 0 18"/></svg>'
ICON = {"light": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7"/></svg>',
        "dark": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.2A8.2 8.2 0 0 1 9.8 4a8.2 8.2 0 1 0 10.2 10.2z"/></svg>'}
COMMA = {"vi", "de", "fr", "es", "it", "pt", "nl", "ru", "pl", "cs", "da", "sv", "nb", "fi", "tr", "id", "uk", "el", "hu", "ro"}

# The order of each kind of report: overview, figures, problems in short, then the detail. (id, name in the menu, group, what belongs there, blocks)
FRONT = [("overview", "Overview", "", "the answer in one sentence", ["stats", "picture"]), ("figures", "Figures", "", "what the figures show, as a sentence", ["charts"]), ("problems", "Problems in short", "", "what lies behind most of it", ["issues", "priority"])]
BACK = [("next", "What next", "Decide", "what has to be decided, and by whom", ["decisions"]), ("all", "All findings", "Appendix", "every finding", ["findings"]), ("method", "How it was done", "Appendix", "what was looked at, how, and what could not be judged", ["facts"])]
OUTLINES = {
    "review": ("a design review", FRONT + [("detail-1", "First problem", "Detail", "the first large problem, as a sentence", ["compare"])] + BACK),
    "audit": ("a check against rules, item by item", FRONT + [("detail-1", "First problem", "Detail", "the first large problem, as a sentence", ["picture"])] + BACK),
    "study": ("results of a test, interviews or a survey", FRONT[:1] + [("figures", "Figures", "", "who managed what, as a sentence", ["outcomes", "charts"])] + FRONT[2:] + [("detail-1", "First insight", "Detail", "the first insight, as a sentence", ["quote", "picture"])] + BACK),
    "benchmark": ("a comparison with other products", [FRONT[0], ("figures", "Figures", "", "who does what, as a sentence", ["heat", "charts"]), ("problems", "What we learn", "", "patterns to take, to leave, and gaps", ["cards"]), ("detail-1", "First moment", "Detail", "the same moment in each product, as a sentence", ["flow"])] + BACK[:1] + [("all", "Matrix", "Appendix", "every product and criterion", ["table"]), BACK[2]]),
    "analysis": ("an analysis of data, a risk or a process", FRONT + [("detail-1", "First point", "Detail", "the first large point, as a sentence", ["bars"])] + BACK),
    "plan": ("a plan of a study, a roadmap, a strategy", [("overview", "Overview", "", "what is decided at the end, and why now", ["facts"]), ("figures", "At a glance", "", "what is known today", ["charts"]), ("problems", "Questions", "", "what we do not know yet", ["cards"]), ("detail-1", "How", "Detail", "the way, step by step", ["facts"])] + BACK[:1] + BACK[2:]),
    "status": ("where a project stands", FRONT + [("detail-1", "First blocker", "Detail", "what holds the most up, as a sentence", ["text"])] + BACK),
}
MARK = 'body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


class Wrong(Exception):
    pass


def many(x):
    return [] if x in (None, "") else x if isinstance(x, list) else [x]


def load(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def light(c):
    return sum(k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for k, v in zip((.2126, .7152, .0722), (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))))


def contrast(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)


e = lambda x: html.escape(str(x), quote=True)


def initials(name):
    w = re.sub(r"\(.*?\)", "", name).split() or ["?"]
    return (w[0][0] + (w[-1][0] if len(w) > 1 else "")).upper()


def mark(name):
    """No logo given: the first letter of the name, folded from three planes. It stands for the paper and is never shown as the logo of a company."""
    i = initials(name)[0]
    head = '<svg class="logo" viewBox="0 0 48 48" role="img" aria-label="%s">' % e(i)
    if i in "Xx":
        return head + '<path d="M3 5h15l12 19-12 19H3l12-19z" fill="var(--mark-1)"/><path d="M46.200 4.400H32.700l-8 12.600 6.200 9.900z" fill="var(--mark-2)"/><path d="M46.200 43.600H32.700l-8-12.600 6.200-9.900z" fill="var(--mark-3)"/></svg>'
    wide = ' textLength="46" lengthAdjust="spacingAndGlyphs"' if i in "MW" else ""
    return head + ('<defs><clipPath id="glyph"><text x="24" y="41" text-anchor="middle" font-size="49" font-weight="900"%s font-family="Inter,-apple-system,Segoe UI,Roboto,Noto Sans,sans-serif">%s</text></clipPath></defs><g clip-path="url(#glyph)">'
                   '<path d="M0 0h48v48H0z" fill="var(--mark-1)"/><path d="M25 24 34 0H50V24z" fill="var(--mark-2)"/><path d="M25 24H50V50H34z" fill="var(--mark-3)"/></g></svg>') % (wide, e(i))


class Report:
    def __init__(self, path, brand=None):
        self.dir, self.d = pathlib.Path(path).resolve().parent, load(path)
        if not isinstance(self.d, dict) or not self.d.get("title"):
            raise Wrong('the report needs "title"')
        self.langs = self.d.get("languages") or ["en"]
        if not isinstance(self.langs, list) or not all(isinstance(x, str) and re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", x) for x in self.langs):
            raise Wrong('"languages" is a list of codes such as ["vi", "en"]; the first one is that of the reader')
        b = pathlib.Path(brand).resolve() if brand else self.dir / self.d.get("brand", "brand.json")
        if brand and not b.exists():
            raise Wrong("no brand file at %s" % b)
        self.brand_dir, self.b = b.parent, load(b) if b.exists() else {}
        self.colours = dict(BRAND, **self.b.get("colours", {}))
        for k, v in self.colours.items():
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
                raise Wrong('brand: colour "%s" must be written like #2447d8' % k)
        self.words, self.missing = {x: [] for x in self.langs}, []
        self.found = many(self.d.get("findings"))
        for i, f in enumerate(self.found, 1):
            if not isinstance(f, dict) or not f.get("id") or not f.get("title"):
                raise Wrong('finding number %d needs "id" and "title"' % i)
            if f.get("level") not in LEVELS:
                raise Wrong('finding "%s": level is one of %s' % (f["id"], ", ".join(LEVELS)))
        self.parts = many(self.d.get("sections"))
        if not self.parts:
            raise Wrong('the report needs "sections"')
        for i, s in enumerate(self.parts, 1):
            if not isinstance(s, dict) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", str(s.get("id", ""))) or not s.get("title"):
                raise Wrong('section %d needs "title" and an "id" of small letters, digits and hyphens' % i)
            for b in blocks(s):
                if not isinstance(b, dict) or b.get("kind") not in KINDS:
                    raise Wrong('section "%s": kind must be one of %s' % (s["id"], ", ".join(KINDS)))

    # texts: the page carries the reader's language; the others lie in a list and are put in by script
    def text(self, x, where=""):
        if x is None:
            x = ""
        if not isinstance(x, dict):
            return [str(x)] * len(self.langs)
        for lang in self.langs:
            if not x.get(lang) and (lang, where) not in self.missing:
                self.missing.append((lang, where))
        first = next((x[k] for k in self.langs if x.get(k)), "")
        return [str(x.get(k) or first) for k in self.langs]

    def keep(self, v):
        for k, lang in enumerate(self.langs):
            self.words[lang].append(v[k])
        return len(self.words[self.langs[0]]) - 1

    def t(self, x, tag="span", cls="", where=""):
        v = x if isinstance(x, tuple) else self.text(x, where)
        attr = ' class="%s"' % cls if cls else ""
        if len(set(v)) > 1:
            attr += ' data-t="%d"' % self.keep(v)
        return "<%s%s>%s</%s>" % (tag, attr, e(v[0]), tag)

    def ui(self, key):
        mine = self.d.get("labels", {})
        return {x: mine.get(x, {}).get(key) or UI[key] for x in self.langs}

    def u(self, key, tag="span", cls=""):
        return self.t(self.ui(key), tag, cls)

    def num(self, v, unit=""):
        """A number as people of each language write it."""
        out = []
        for lang in self.langs:
            s = "{:,.10g}".format(v) if isinstance(v, (int, float)) else str(v)
            if lang.split("-")[0] in COMMA:
                s = s.replace(",", "\u2009").replace(".", ",")
            out.append(s + unit)
        return tuple(out)

    def join(self, *parts, sep=" "):
        """Parts in every language, put together; each a text, a number from num(), or a plain string."""
        rows = [p if isinstance(p, tuple) else self.text(p) for p in parts]
        return tuple(sep.join(r[i] for r in rows if r[i]) for i in range(len(self.langs)))


def blocks(s):
    return many(s.get("blocks"))


def inner(b):
    """A block and the charts inside it."""
    return [b] + (many(b.get("items")) if b["kind"] == "charts" else [])


def shots(b):
    k = b["kind"]
    return [b] if k == "picture" else [b["before"], b["after"]] if k == "compare" else many(b.get("items")) if k in ("flow", "cards") else []


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False) if isinstance(x, dict) else str(x)


def counted(r, by="area", split=True):
    """Problems counted by one of their fields, most serious first: [(name, {level: number})]."""
    names, n = {}, collections.defaultdict(collections.Counter)
    for f in r.found:
        x = f.get(by) or r.ui("other")
        names[key(x)] = x
        n[key(x)][f["level"]] += 1
    order = sorted(n, key=lambda k: tuple(-n[k][lv] for lv in LEVELS))
    return [(names[k], n[k]) for k in order]


def behind(r, issue):
    """The findings of an issue."""
    ids = {str(x) for x in many(issue.get("findings"))}
    return [f for f in r.found if str(f["id"]) in ids]


def findings(r):
    out, d = [], r.d
    say = lambda c, l, w, t: out.append({"code": c, "level": l, "where": str(w), "finding": t})
    if not d.get("purpose"):
        say("RPT-01", "M", "report", '"purpose" is missing: who reads this, and what do they know or decide afterwards')
    for k in ("author", "version", "released", "company", "department"):
        if not d.get(k):
            say("RPT-02", "M", "footer", '"%s" is missing' % k)
    if not r.b.get("logo") and not r.d.get("company"):
        say("RPT-02", "m", "brand", "no logo and no company: a mark from the initials of the author stands in its place")
    ids = [s["id"] for s in r.parts]
    for x in sorted({i for i in ids if ids.count(i) > 1}):
        say("RPT-03", "C", x, "this id is there twice")
    main = [s for s in r.parts if not s.get("appendix")]
    kinds = lambda s: [b["kind"] for b in blocks(s)]
    if main and not set(kinds(main[0])) & set(SEEN + ("facts",)):
        say("RPT-04", "M", main[0]["id"], "the overview shows no figure and no picture")
    bare = [s["id"] for s in main if not set(kinds(s)) & set(SEEN + ("issues", "decisions", "facts", "findings"))]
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
        for b in blocks(s):
            for x in shots(b):
                if b["kind"] != "cards" and not x.get("file"):
                    say("RPT-06", "M", s["id"], "a picture is missing: %s" % r.text(x.get("caption") or x.get("title"))[0])
                if x.get("file") and not (r.dir / x["file"]).is_file():
                    say("RPT-06", "C", s["id"], "%s is not there" % x["file"])
                if x.get("file") and not (x.get("alt") or x.get("caption") or x.get("title")):
                    say("RPT-06", "M", s["id"], "%s has no words that say what it shows" % x["file"])
            for c in inner(b):
                if (c.get("kind") in CHARTS + ("quote", "outcomes") or c.get("kind") == "stats") and c.get("from") != "findings" and not (c.get("source") or b.get("source")):
                    say("RPT-08", "M", s["id"], "figures or a quote without a source")
                if c.get("kind") in CHARTS and not c.get("title") and b["kind"] == "charts":
                    say("RPT-08", "M", s["id"], "a chart without a title that says what it shows")
                if c.get("from") == "findings" and not r.found:
                    say("RPT-12", "M", s["id"], 'counts "findings", and there are none')
            if b["kind"] not in ("table", "findings") and not s.get("appendix"):
                hit = LOOK_UP.search(json.dumps({k: v for k, v in b.items() if k != "items" or b["kind"] != "issues"}, ensure_ascii=False))
                if hit:
                    say("RPT-09", "M", s["id"], "'%s' has to be looked up; say and show the thing itself" % hit.group(0))
    left = len(TODO.findall(json.dumps(d, ensure_ascii=False)))
    if left:
        say("RPT-10", "C", "report", "%d places are still to be written (TODO)" % left)
    # overview, figures, problems in short, detail
    pos = lambda want: next((i for i, s in enumerate(main) if set(kinds(s)) & set(want)), None)
    figures, short, full = pos(FIGURES), pos(("issues",)), pos(("findings",))
    if figures is None and not d.get("no_figures"):
        say("RPT-11", "M", "report", 'no figures as charts; if there is nothing to count, say why in "no_figures"')
    elif figures is not None and figures > 2:
        say("RPT-11", "M", main[figures]["id"], "the figures come after the detail; they belong right after the overview")
    if r.found:
        if short is None:
            say("RPT-11", "M", "report", '%d findings and no "issues" block that says in short what lies behind them' % len(r.found))
        elif short > 3 or full is not None and full < short:
            say("RPT-11", "M", main[short]["id"], "the problems in short belong before the detail")
        if not any("findings" in kinds(s) for s in r.parts):
            say("RPT-12", "M", "report", "the list of findings is shown nowhere")
        known = {str(f["id"]) for f in r.found}
        seen = [str(f["id"]) for f in r.found]
        for x in sorted({i for i in seen if seen.count(i) > 1}):
            say("RPT-12", "C", x, "this finding is there twice")
        told = set()
        for s in r.parts:
            for b in blocks(s):
                for i in many(b.get("items")) if b["kind"] == "issues" else []:
                    mine = {str(x) for x in many(i.get("findings"))}
                    told |= mine
                    for x in sorted(mine - known):
                        say("RPT-12", "C", s["id"], 'names the finding "%s", which is not in the list' % x)
                    if i.get("section") and i["section"] not in ids:
                        say("RPT-12", "C", s["id"], 'leads to the section "%s", which is not there' % i["section"])
        for f in r.found:
            lacks = [k for k in ("where", "evidence", "fix") if not f.get(k)]
            if lacks:
                say("RPT-12", "M", f["id"], "not said: " + ", ".join(lacks))
            if short is not None and f["level"] in ("critical", "major") and str(f["id"]) not in told:
                say("RPT-12", "M", f["id"], "a %s finding that no problem in short names" % f["level"])
    page(r, lambda f: "")
    for lang, where in r.missing:
        say("RPT-07", "M", where or "text", "no text in '%s'" % lang)
    for x in r.langs:
        gap = [k for k in UI if x != "en" and not d.get("labels", {}).get(x, {}).get(k)]
        if gap:
            say("RPT-07", "m", "labels", "%s: still in English: %s" % (x, ", ".join(gap)))
    for a, b in (("accent", "paper"), ("ink", "paper")):
        c = contrast(r.colours[a], r.colours[b])
        if c < 4.5:
            say("RPT-02", "M", "brand", "%s on %s: contrast %.1f to 1, below 4.5" % (a, b, c))
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


# ---- figures. Bars and tables are HTML, so that they can be read, printed and scaled; only a line is a drawing
def tip(r, *parts):
    """Words shown when a mark is pointed at."""
    return ' data-tip="%d"' % r.keep(r.join(*parts, sep="\n"))


def legend(r, names, colours, w):
    return '<ul class="legend">%s</ul>' % "".join('<li><i style="background:%s"></i>%s</li>' % (c, r.t(n, where=w)) for n, c in zip(names, colours)) if len(names) > 1 else ""


def as_table(r, head, rows, w):
    cell = lambda x, tag: r.t(x, tag, where=w) if not isinstance(x, (int, float)) else r.t(r.num(x), tag)
    return '<details class="astable"><summary>%s</summary><div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></details>' % (
        r.u("table"), "".join(cell(x, "th") for x in head), "".join("<tr>%s</tr>" % "".join(cell(x, "td") for x in row) for row in rows))


def data_of(r, c):
    """Rows and series of a chart: given, or counted from the findings by area, theme or level."""
    if c.get("from") != "findings":
        return many(c.get("items")), many(c.get("series")), many(c.get("colours"))
    if c["kind"] in ("share",) or c.get("by") == "level":
        n = collections.Counter(f["level"] for f in r.found)
        return [{"label": r.ui(k), "value": n[k], "colour": "var(--%s)" % k, "plain": LEVELS[k]} for k in LEVELS if n[k]], [], []
    rows, used = counted(r, c.get("by", "area")), [k for k in LEVELS if any(f["level"] == k for f in r.found)]
    if c["kind"] == "bars":
        return sorted(({"label": a, "value": sum(n.values())} for a, n in rows), key=lambda x: -x["value"]), [], []
    return [{"label": a, "values": [n[k] for k in used]} for a, n in rows], [r.ui(k) for k in used], ["var(--%s)" % k for k in used]


def chart(r, c, w):
    k, unit = c["kind"], str(c.get("unit", ""))
    items, series, colours = data_of(r, c)
    colours = colours or ["var(--s%d)" % i for i in range(len(SERIES))]
    if len(series) > len(colours):
        raise Wrong('section "%s": a chart takes at most %d series; put the rest together as "other" or make several charts' % (w, len(colours)))
    val = lambda v: r.num(v, unit)
    if k == "bars":
        top = c.get("top") or max([x.get("high", x["value"]) for x in items] + [0]) or 1
        any_on = any(x.get("mark") for x in items)
        row = lambda x: '<li%s tabindex="0"%s>%s<span class="track"><i style="width:%.2f%%%s"></i>%s</span>%s</li>' % (
            ' class="on"' if x.get("mark") or not any_on else "", tip(r, x["label"], val(x["value"]), x.get("note", "")), r.t(x["label"], "span", "lbl", w), 100 * x["value"] / top, ";background:" + x["colour"] if x.get("colour") else "",
            '<u style="left:%.2f%%;width:%.2f%%"></u>' % (100 * x["low"] / top, 100 * (x["high"] - x["low"]) / top) if "low" in x and "high" in x else "", r.t(val(x["value"]), "b"))
        goal = '<p class="goal">%s</p>' % r.t(r.join(c["goal"].get("label", ""), val(c["goal"]["value"]))) if c.get("goal") else ""
        line = ' style="--goal:%.4f"' % (c["goal"]["value"] / top) if c.get("goal") else ""
        body = '<ul class="bars%s"%s>%s</ul>%s' % (" aim" if c.get("goal") else "", line, "".join(row(x) for x in items), goal)
        table = as_table(r, [c.get("name", ""), c.get("measure", unit)], [[x["label"], val(x["value"])] for x in items], w)
    elif k == "stack":
        full = max([sum(x["values"]) for x in items] + [0]) or 1
        body = legend(r, series, colours, w) + '<ul class="bars stack">%s</ul>' % "".join('<li>%s<span class="track">%s</span>%s</li>' % (r.t(x["label"], "span", "lbl", w), "".join(
            '<i tabindex="0" style="width:%.2f%%;background:%s"%s></i>' % (100 * v / full, colours[i], tip(r, x["label"], r.join(series[i], val(v)))) for i, v in enumerate(x["values"]) if v), r.t(val(sum(x["values"])), "b")) for x in items)
        table = as_table(r, [c.get("name", "")] + series, [[x["label"]] + [val(v) for v in x["values"]] for x in items], w)
    elif k == "share":
        total = sum(x["value"] for x in items) or 1
        tone = lambda i, x: x.get("colour") or colours[i % len(colours)]
        known = {"var(--%s)" % q: v for q, v in {**LEVELS, **RESULTS}.items()}
        ground = lambda i, x: x.get("plain") or known.get(x.get("colour")) or x.get("colour") or SERIES[i % len(SERIES)]
        ink = lambda q: "#fff" if q.startswith("#") and contrast(q, "#ffffff") >= 3.6 else "#12151c"
        body = '<div class="share">%s</div><ul class="legend wide">%s</ul>' % ("".join('<i tabindex="0" style="flex:%s;background:%s;color:%s"%s>%s</i>' % (x["value"], tone(i, x), ink(ground(i, x)), tip(r, x["label"], r.join(val(x["value"]), r.num(round(100 * x["value"] / total), "%"), sep=" · ")),
            r.t(r.num(round(100 * x["value"] / total), "%")) if x["value"] / total > .08 else "") for i, x in enumerate(items) if x["value"]),
            "".join('<li><i style="background:%s"></i>%s<b>%s</b></li>' % (tone(i, x), r.t(x["label"], where=w), r.t(val(x["value"]))) for i, x in enumerate(items)))
        table = ""
    elif k == "heat":
        low, high = 0, max([v for x in items for v in x["values"] if isinstance(v, (int, float))] + [0]) or 1
        high = c.get("top") or high
        cell = lambda x, i, v: '<td tabindex="0"%s style="%s">%s</td>' % (tip(r, x["label"], r.join(series[i], val(v) if isinstance(v, (int, float)) else v)), "--p:%d%%;color:%s" % (round(8 + 84 * v / high), "#fff" if v / high > .55 else "var(--ink)") if isinstance(v, (int, float)) else "--p:0%", r.t(val(v) if isinstance(v, (int, float)) else v or "–"))
        body = '<div class="scroll"><table class="heat"><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join(r.t(s, "th", where=w) for s in series), "".join("<tr%s>%s%s</tr>" % (' class="on"' if x.get("mark") else "", r.t(x["label"], "th", where=w), "".join(cell(x, i, v) for i, v in enumerate(x["values"]))) for x in items))
        table = ""
    elif k == "change":
        top = c.get("top") or max([max(x["before"], x["after"]) for x in items] + [0]) or 1
        body = legend(r, [c.get("was") or r.ui("before"), c.get("now") or r.ui("after")], ["var(--was)", "var(--fill)"], w) + '<ul class="bars dumb">%s</ul>' % "".join(
            '<li tabindex="0"%s>%s<span class="track"><s style="left:%.2f%%;width:%.2f%%"></s><em style="left:%.2f%%"></em><em class="now" style="left:%.2f%%"></em></span>%s</li>' % (tip(r, x["label"], r.join(val(x["before"]), "→", val(x["after"]))), r.t(x["label"], "span", "lbl", w),
            100 * min(x["before"], x["after"]) / top, 100 * abs(x["after"] - x["before"]) / top, 100 * x["before"] / top, 100 * x["after"] / top, r.t(val(x["after"]), "b")) for x in items)
        table = as_table(r, [c.get("name", ""), c.get("was") or r.ui("before"), c.get("now") or r.ui("after")], [[x["label"], val(x["before"]), val(x["after"])] for x in items], w)
    else:                                                                   # line: items are the points in time, series the lines
        if not series:
            series, items = [c.get("title", "")], [dict(x, values=[x["value"]]) for x in items]
        nums = [v for x in items for v in x["values"] if v is not None]
        top, W, H, L, R, B = nice(max(nums + [0]) or 1), 1000 if c.get("wide") else 480, 260, 40, 48, 28
        X = lambda i: L + (W - L - R) * (i / max(1, len(items) - 1))
        Y = lambda v: 12 + (H - 12 - B) * (1 - v / top)
        tint = ["var(--accent)"] if len(series) == 1 else colours
        grid = "".join('<path d="M%d %.1fH%d" class="grid"/>%s' % (L, Y(top * q / 4), W - R, svg(r, r.num(round(top * q / 4, 6), unit), L - 8, Y(top * q / 4) + 4, "end")) for q in range(0, 5, 2 if top < 4 else 1))
        step = max(1, -(-len(items) // 7))
        names = "".join(svg(r, x["label"], X(i), H - 6, "middle") for i, x in enumerate(items) if i % step == 0 or i == len(items) - 1)
        lines = ""
        for s in range(len(series)):
            at = [(X(i), Y(x["values"][s]), x["values"][s]) for i, x in enumerate(items) if x["values"][s] is not None]
            if at:
                lines += '<path d="M%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="var(--paper)" stroke-width="2"/>' % ("L".join("%.1f %.1f" % p[:2] for p in at), tint[s], at[-1][0], at[-1][1], tint[s])
                lines += svg(r, val(at[-1][2]), at[-1][0] + 10, at[-1][1] + 4, "start", "end") if len(series) == 1 else ""
        half = (W - L - R) / max(1, len(items) - 1) / 2
        hits = "".join('<g class="hit" tabindex="0"%s><rect x="%.1f" y="0" width="%.1f" height="%d"/><path d="M%.1f 12V%d"/></g>' % (tip(r, x["label"], *[r.join(n if len(series) > 1 else "", val(x["values"][s])) for s, n in enumerate(series) if x["values"][s] is not None]), X(i) - half, 2 * half, H - B, X(i), H - B) for i, x in enumerate(items))
        body = legend(r, series, tint, w) + '<div class="scroll"><svg class="line" viewBox="0 0 %d %d" role="img" aria-label="%s">%s%s%s%s</svg></div>' % (W, H, e(r.text(c.get("title", ""))[0]), grid, names, lines, hits)
        table = as_table(r, [c.get("name", "")] + series, [[x["label"]] + ["–" if v is None else val(v) for v in x["values"]] for x in items], w)
    said = r.join(c["source"]) if c.get("source") else r.join(r.ui("counted")) if c.get("from") == "findings" else None
    return '<figure class="chart%s">%s%s%s%s%s%s</figure>' % (" full" if c.get("wide") else "", r.t(c["title"], "h3", where=w) if c.get("title") else "", r.t(c["note"], "p", "sub", w) if c.get("note") else "", explained(r, c, w), body, table, '<p class="src">%s: %s</p>' % (r.u("source"), r.t(said)) if said else "")


def nice(v):
    """The next round number above, for an axis."""
    p = 10 ** (len(str(int(v))) - 1) if v >= 1 else 1
    return next(q * p for q in (1, 2, 4, 5, 8, 10, 20) if q * p >= v)


def svg(r, x, X, Y, anchor, cls=""):
    v = x if isinstance(x, tuple) else r.text(x)
    return '<text x="%.1f" y="%.1f" text-anchor="%s"%s%s>%s</text>' % (X, Y, anchor, ' class="%s"' % cls if cls else "", ' data-t="%d"' % r.keep(v) if len(set(v)) > 1 else "", e(v[0]))


def tag(r, level):
    return '<span class="tag %s"><i></i>%s</span>' % (level, r.u(level))


def explained(r, c, w):
    """What a reader who has never seen such a chart needs: how to read it, and what the things in it are."""
    own = c.get("read")
    return '<p class="read"><b>%s</b> %s%s</p>' % (r.u("reading"), r.u("read_" + c["kind"]), " " + r.t(own, where=w) if own else "")


def stats(r, b, w):
    if b.get("from") == "findings":
        n = collections.Counter(f["level"] for f in r.found)
        items = [{"value": len(r.found), "label": r.ui("findings")}] + [{"value": n[k], "label": r.ui(k), "level": k} for k in LEVELS if n[k] or k in ("critical", "major")] + many(b.get("items"))
    else:
        items = many(b["items"])
    one = lambda i, x: '<div class="%s%s">%s%s%s</div>' % (x["level"] if x.get("level") in LEVELS or x.get("level") == "done" else "sum" if not i else "", " none" if x["value"] == 0 else "", r.t(x["value"] if isinstance(x["value"], (str, dict)) else r.num(x["value"], str(x.get("unit", ""))), "b"), '<p class="label">%s%s</p>' % ('<i class="dot %s"></i>' % x["level"] if x.get("level") in LEVELS else "", r.t(x["label"], where=w)), (r.t(x["note"], "p", "sub", w) if x.get("note") else "") + ('<span class="meter"><i style="width:%d%%"></i></span>' % max(0, min(100, x["value"])) if not i and x.get("unit") == "%" and isinstance(x["value"], (int, float)) else ""))
    src = '<p class="src">%s: %s</p>' % (r.u("source"), r.t(b["source"], where=w)) if b.get("source") else ""
    return '<div class="stats">%s</div>%s' % ("".join(one(i, x) for i, x in enumerate(items)), src)


def issues(r, b, w):
    """The problems in short: what it is, how serious, how many findings stand behind it, and the way to the detail."""
    out = []
    for x in many(b["items"]):
        mine = behind(r, x)
        level = x.get("level") or next((k for k in LEVELS if any(f["level"] == k for f in mine)), None)
        size = r.join(r.num(len(mine)), r.ui("findings"), sep=" ") if mine else None
        out.append('<li>%s<div>%s%s</div><p class="meta">%s%s%s</p></li>' % (tag(r, level) if level else "<span></span>", r.t(x["title"], "h3", where=w), r.t(x.get("text", ""), "p", where=w), r.t(size, "span") if size else "", " · " if size and x.get("section") else "", '<a href="#%s">%s</a>' % (e(x["section"]), r.u("detail")) if x.get("section") else ""))
    return '<ol class="issues">%s</ol>' % "".join(out)


def listed(r, b, w, shot):
    """Every finding, closed, with a choice of level and place, a search and a table to take away."""
    want = {str(x) for x in many(b.get("only"))}
    items = sorted((f for f in r.found if not want or str(f["id"]) in want), key=lambda f: list(LEVELS).index(f["level"]))
    used = [k for k in LEVELS if any(f["level"] == k for f in items)]
    places = [a for a, _ in counted(r, "area")] if any(f.get("area") for f in items) else []
    rows = ""
    for f in items:
        facts = "".join('<div>%s%s</div>' % (r.u(k, "dt"), r.t(f[k], "dd", where=f["id"])) for k in ("problem", "evidence", "effect", "fix", "confidence", "code") if f.get(k))
        rows += '<details class="finding" data-level="%s" data-area="%d"><summary>%s<span class="what">%s</span>%s</summary><div class="body">%s<dl>%s</dl></div></details>' % (f["level"], [key(a) for a in places].index(key(f.get("area") or r.ui("other"))) if places else 0, tag(r, f["level"]), r.t(f["title"], where=f["id"]), r.t(f.get("where", ""), "span", "at", f["id"]), shot(f, "") if f.get("file") else "", facts)
    chips = '<div class="chips" role="group"><button data-level="" aria-pressed="true">%s <b>%d</b></button>%s</div>' % (r.u("all"), len(items), "".join('<button data-level="%s" aria-pressed="false"><i class="dot %s"></i>%s <b>%d</b></button>' % (k, k, r.u(k), sum(f["level"] == k for f in items)) for k in used))
    pick = '<label>%s<select><option value="">–</option>%s</select></label>' % (r.u("where"), "".join('<option value="%d"%s>%s</option>' % (i, ' data-t="%d"' % r.keep(r.join(a)) if len(set(r.join(a))) > 1 else "", e(r.join(a)[0])) for i, a in enumerate(places))) if len(places) > 1 else ""
    sheet = [[r.join(r.ui(k)) for k in ("level", "where", "problem", "evidence", "effect", "fix", "confidence", "code")]] + [[r.join(r.ui(f["level"])), r.join(f.get("where", "")), r.join(f["title"], f.get("problem", ""), sep=". ")] + [r.join(f.get(k, "")) for k in ("evidence", "effect", "fix", "confidence", "code")] for f in items]
    csv = [[[c[i] for c in row] for row in sheet] for i in range(len(r.langs))]
    return '<div class="filter">%s%s<label>%s<input type="search"></label><button class="plain" data-open>%s</button><button class="plain" data-csv>%s</button></div><div class="list">%s</div><p class="empty" hidden>%s</p><script type="application/json" class="sheet">%s</script>' % (
        chips, pick, r.u("search"), r.u("expand"), r.u("download"), rows, r.u("none"), json.dumps(csv, ensure_ascii=False).replace("<", "\\u003c"))


def outcomes(r, b, w):
    """Who managed what: one mark for each person, so that a small number is never shown as a percentage."""
    rows = ""
    for x in many(b["items"]):
        got = [v if isinstance(v, dict) else {"result": v} for v in x["results"]]
        ok = sum(v["result"] == "done" for v in got)
        rows += '<li>%s<span class="marks">%s</span><b>%s</b>%s</li>' % (r.t(x["label"], "span", "lbl", w), "".join('<i tabindex="0" class="%s"%s></i>' % (v["result"], tip(r, v.get("who", ""), r.ui(v["result"]), v.get("note", ""))) for v in got), r.t(r.join(r.num(ok), r.ui("of"), r.num(len(got)))), r.t(x["note"], "p", "sub", w) if x.get("note") else "")
    return '<figure class="chart full">%s%s<ul class="outcomes">%s</ul>%s</figure>' % (r.t(b["title"], "h3", where=w) if b.get("title") else "", legend(r, [r.ui(k) for k in RESULTS], ["var(--%s)" % k for k in RESULTS], w), rows, '<p class="src">%s: %s</p>' % (r.u("source"), r.t(b["source"], where=w)) if b.get("source") else "")


def priority(r, b, w):
    """Effect against effort in nine fields; what to do first stands at the top left."""
    names, cells = ("low", "middle", "high"), collections.defaultdict(list)
    for x in many(b["items"]):
        cells[(x["effect"], x["effort"])].append(x)
    rank = lambda a, q: names.index(a) + 2 - names.index(q)                                      # 0 to 4: much help for little work is 4
    zone = {("high", "low"): "first", ("high", "high"): "plan", ("low", "high"): "later"}
    field = lambda a, q: '<div class="cell z%d%s">%s%s</div>' % (rank(a, q), " best" if rank(a, q) == 4 else "", r.u(zone[(a, q)], "p", "hint") if (a, q) in zone else "", "".join(r.t(x["label"], "span", "chip", w) for x in cells[(a, q)]))
    grid = "".join('<div class="axis">%s</div>%s' % (r.u(a), "".join(field(a, q) for q in names)) for a in reversed(names))
    return '<figure class="chart full">%s%s<div class="prio"><p class="up">%s \u2192</p><div class="nine">%s<div></div>%s</div><p class="right">%s \u2192</p></div></figure>' % (r.t(b["title"], "h3", where=w) if b.get("title") else "", explained(r, b, w), r.u("gain"), grid, "".join('<div class="axis x">%s</div>' % r.u(q) for q in names), r.u("effort"))


def page(r, src):
    d, t, u = r.d, r.t, r.u
    r.words = {x: [] for x in r.langs}
    pic = lambda f, cls: '<img class="logo%s" src="%s" alt="%s">' % (cls, e(src(r.brand_dir / f)), e(r.b.get("name", "")))
    day, night_ = r.b.get("logo"), r.b.get("logo_on_band")                  # the second one is for dark ground
    logo = (pic(day, " day") + pic(night_, " night") if day and night_ else pic(day or night_, " plate" if day else "")) if day or night_ else mark(r.text(d.get("company") or d.get("author") or d["title"])[0]) + (t(d["company"], "span", "firm", "company") if d.get("company") else "")

    def shot(x, w, cls=""):
        words = r.text(x.get("alt") or x.get("caption") or x.get("title"))[0]
        marks = "".join('<i style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%"></i>' % tuple(100 * float(m[k]) for k in "xywh") for m in many(x.get("marks")))
        on = x.get("device", d.get("device", "")) if x.get("file") else ""
        if on and on not in DEVICES:
            raise Wrong('device "%s": it is one of %s' % (on, ", ".join(DEVICES)))
        case = ('<span class="device %s"><span class="screen"><span class="strip"></span>' % on, '<span class="strip end"></span><span class="edge"><span></span></span></span></span>') if on else ("", "")
        inside = '<button class="shot%s" title="%s">%s<span class="pic"><img src="%s" alt="%s">%s</span>%s</button>' % (" on" if on else "", UI["larger"], case[0], e(src(r.dir / x["file"])), e(words), marks, case[1]) if x.get("file") else '<div class="shot none">%s</div>' % e(words)
        return '<figure class="%s">%s%s</figure>' % (cls, inside, w)

    def data_table(head, rows, w, cls="", sift=(), levels=None):
        """A table people can read and use: head that stays, stripes, sorted by a press on its head, a search where it is long, and a choice for the columns named in sift."""
        pick = ""
        for i in sift:
            words = {}
            for row in rows:
                words.setdefault(r.text(row[i], w)[0], row[i])
            if len(words) > 1:
                pick += '<label>%s<select data-col="%d"><option value="">–</option>%s</select></label>' % (t(head[i], where=w), i, "".join('<option value="%s"%s>%s</option>' % (e(k), (lambda v: ' data-t="%d"' % r.keep(v) if len(set(v)) > 1 else "")(r.text(x, w)), e(k)) for k, x in sorted(words.items())))
        search = '<div class="find">%s<label>%s<input type="search"></label><span><b>%d</b> %s</span></div>' % (pick, u("search"), len(rows), u("rows")) if len(rows) > 8 or pick else ""
        shown = lambda x: '<td><span class="lvl %s">%s</span></td>' % (levels[x], t(x, where=w)) if levels and isinstance(x, str) and levels.get(x) in LEVELS else t(x, "td", "nb" if all(len(v) < 13 for v in r.text(x, w)) else "", w)
        return '<div class="data">%s<div class="scroll"><table class="grid-lines"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div>' % (search, "".join('<th aria-sort="none"><button>%s</button></th>' % t(x, where=w) for x in head), "".join("<tr>%s</tr>" % "".join(shown(x) for x in row) for row in rows))

    def source(b, w):
        return '<p class="src">%s: %s</p>' % (u("source"), t(b["source"], where=w)) if b.get("source") else ""

    def block(b, w):
        k = b["kind"]
        points = lambda: '<ul class="points">%s</ul>' % "".join(t(x, "li", where=w) for x in many(b.get("points"))) if b.get("points") else ""
        if k in CHARTS:
            return chart(r, b, w)
        if k == "charts":
            return '<div class="grid">%s</div>' % "".join(chart(r, c, w) for c in many(b["items"]))
        if k in ("stats", "issues", "outcomes", "priority"):
            return {"stats": stats, "issues": issues, "outcomes": outcomes, "priority": priority}[k](r, b, w)
        if k == "findings":
            return listed(r, b, w, shot)
        if k == "facts":
            return '<div class="facts">%s</div>' % "".join('<div%s>%s%s%s</div>' % (' class="full"' if x.get("wide") else "", t(x["title"], "h3", where=w), "".join(t(y, "p", where=w) for y in many(x.get("text"))), '<ul class="points">%s</ul>' % "".join(t(y, "li", where=w) for y in many(x["points"])) if x.get("points") else "") for x in many(b["items"]))
        if k == "text":
            return '<div class="text">%s%s</div>' % ("".join(t(x, "p", where=w) for x in many(b.get("text"))), points())
        if k == "note":
            return '<aside class="note%s">%s%s</aside>' % (" danger" if b.get("tone") == "danger" else "", t(b["title"], "h3", where=w) if b.get("title") else "", "".join(t(x, "p", where=w) for x in many(b["text"])))
        if k == "picture":
            return '<div class="one">%s<div>%s%s</div></div>' % (shot(b, ""), t(b.get("caption", ""), "p", "cap", w), points()) if b.get("points") else shot(b, t(b.get("caption", ""), "figcaption", where=w), "full")
        if k == "compare":
            half = lambda x: '<div class="half %s"><p class="flag"><i></i>%s</p>%s%s</div>' % (x, u(x), t(b[x].get("caption", ""), "p", "cap", w), shot(b[x], ""))
            return '<div class="versus">%s<span class="turn" aria-hidden="true"></span>%s</div>%s' % (half("before"), half("after"), points())
        if k == "flow":
            return '<ol class="flow">%s</ol>' % "".join("<li>%s</li>" % shot(x, "<figcaption>%s %s</figcaption>" % (t(x.get("title", ""), "b", where=w), t(x.get("text", ""), where=w))) for x in many(b["items"]))
        if k == "cards":
            return '<div class="cards">%s</div>' % "".join("<div>%s%s%s</div>" % (shot(x, "") if x.get("file") else "", t(x["title"], "h3", where=w), t(x.get("text", ""), "p", where=w)) for x in many(b["items"]))
        if k == "quote":
            return '<blockquote>%s<footer>%s</footer></blockquote>%s' % (t(b["text"], "p", where=w), t(b.get("who", ""), where=w), source(b, w))
        if k == "decisions":
            return '<div class="decide">%s</div>' % "".join('<div>%s<dl>%s</dl></div>' % (t(x["what"], "h3", where=w), "".join("<div>%s%s</div>" % (u(a, "dt"), t(x[a], "dd", where=w)) for a in ("advice", "who", "by") if x.get(a))) for x in many(b["items"]))
        return data_table(b["head"], b["rows"], w, sift=many(b.get("filter")), levels=b.get("levels")) + source(b, w)

    menu, body, late, group = [], [], False, None
    for i, s in enumerate(r.parts):
        if s.get("appendix") and not late:
            late = True
            menu.append(u("appendix", "p", "group"))
        elif s.get("group") and key(s["group"]) != group:
            menu.append(t(s["group"], "p", "group", s["id"]))
        group = key(s["group"]) if s.get("group") else group
        menu.append('<a href="#%s">%s</a>' % (s["id"], t(s.get("menu") or s["title"], where=s["id"])))
        lead = t(s["lead"], "p", "lead", s["id"]) if s.get("lead") else ""
        if i:
            head = "<header>%s%s</header>" % (t(s["title"], "h2", where=s["id"]), lead)
        else:
            head = '<header class="open">%s%s%s</header>' % (t(d["status"], "p", "status", "status") if d.get("status") else "", t(s["title"], "h1", where=s["id"]), lead or t(d.get("purpose", ""), "p", "lead", "purpose"))
        body.append('<section id="%s"%s>%s%s</section>' % (s["id"], "" if i else ' class="first"', head, "".join(block(b, s["id"]) for b in blocks(s))))
    langs = '<label class="tongue">%s<select aria-label="%s">%s</select></label>' % (GLOBE, UI["language"], "".join('<option value="%d" data-lang="%d" lang="%s">%s</option>' % (i, i, x, x.upper()) for i, x in enumerate(r.langs))) if len(r.langs) > 1 else ""  # the script writes the names out
    pair = '<div class="theme" role="group" aria-label="%s">%s</div>' % (UI["theme"], "".join('<button data-theme-to="%s" aria-label="%s" title="%s" aria-pressed="%s">%s</button>' % (k, UI[k], UI[k], "true" if k == "light" else "false", ICON[k]) for k in ("light", "dark")))
    LOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="1.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
    who = ", ".join(x for x in (t(d["company"], "b", where="company") if d.get("company") else "", t(d["department"], where="department") if d.get("department") else "") if x)
    facts = ("<span>%s</span>" % who if who else "") + ("<span>%s <b>%s</b></span>" % (u("author"), t(d["author"], where="author")) if d.get("author") else "")
    facts += "<span>%s <b>%s</b>%s</span>" % (u("version"), t(d.get("version", ""), where="version"), ", " + t(d["released"], where="released") if d.get("released") else "")
    face = "".join('@font-face{font-family:"%s";src:url("%s") format("woff2");font-weight:%s}' % (e(f.get("family", r.b.get("font", "Brand"))), src(r.brand_dir / f["file"]), e(f.get("weight", "100 900"))) for f in many(r.b.get("font_files")))
    night = "[data-theme=dark]{" + "".join("--%s:%s;" % x for x in list(NIGHT.items()) + [("s%d" % i, c) for i, c in enumerate(SERIES_NIGHT)]) + "}"
    look = face + ":root{" + "".join("--%s:%s;" % (k.replace("_", "-"), v) for k, v in r.colours.items()) + "--accent0:%s;" % r.colours["accent"] + "".join("--%s:%s;" % x for x in list(LEVELS.items()) + list(RESULTS.items()) + [("s%d" % i, c) for i, c in enumerate(SERIES)]) + '--font:%svar(--sans);--head:%svar(--font)}' % tuple('"%s",' % re.sub(r'["<>;{}]', "", r.b[k]) if r.b.get(k) else "" for k in ("font", "font_head"))
    near = '<div class="near"><button data-near="-1">%s</button><button data-near="1">%s</button></div>' % (u("previous"), u("following"))
    cut = [re.split(r"[,:\uff1a\u3001\u060c]\s*", x, maxsplit=1) for x in r.text(d["title"], "title")]                  # "Name, what it is": the name large, the rest small below
    title = t(tuple(x[0] for x in cut), "b") + t(tuple(x[1] for x in cut), "small") if all(len(x) == 2 and x[0] and x[1] for x in cut) else t(d["title"], "b", where="title")
    name, more, notice, close = '<span class="name">%s</span>' % title, u("menu"), LOCK + (t(d["classification"], "b", where="classification") if d.get("classification") else u("confidential", "b")), u("close")
    data = json.dumps({"langs": r.langs, "words": r.words, "title": r.text(d["title"])}, ensure_ascii=False).replace("<", "\\u003c")
    # the list of words is complete only now: nothing that calls t() may stand below
    return ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s\n%s</style></head><body>'
            '<header id="bar"><button id="menu" aria-expanded="false" aria-controls="side">%s</button><a class="home" href="#%s">%s</a>%s%s%s</header><nav id="side" aria-label="%s">%s</nav><main>%s%s</main>'
            '<footer id="foot">%s<span class="last">%s</span></footer><dialog id="big"><button>%s</button><div></div></dialog><div id="tip" hidden></div><script type="application/json" id="data">%s</script><script>%s</script></body></html>') % (
        r.langs[0], "rtl" if re.match(r"(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)", r.langs[0], re.I) else "ltr", e(r.text(d["title"])[0]), look + night, CSS + (MARK if d.get("watermark", True) else ""), more, r.parts[0]["id"], logo, name, langs, pair, UI["menu"], "".join(menu), "".join(body), near, facts, notice, close, data, JS)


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
            return "data:%s;base64,%s" % (TYPES.get(f.suffix.lower(), "application/octet-stream"), base64.b64encode(content(f)).decode()) if f.is_file() else ""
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


def start(kind, langs):
    """A report.json with the order of its kind. Everything that has to be written says TODO, and the check does not let it pass."""
    say = lambda x: "TODO " + x if len(langs) == 1 else {k: "TODO " + x for k in langs}
    name = lambda x: x if langs == ["en"] else {k: x if k == "en" else "TODO " + x for k in langs}
    body = {"stats": {"from": "findings"}, "picture": {"file": "TODO.png", "caption": say("what it shows")}, "charts": {"items": [{"kind": "stack", "title": say("where the problems are, as a sentence"), "from": "findings", "by": "area", "wide": True}, {"kind": "share", "title": say("how serious they are, as a sentence"), "from": "findings"}, {"kind": "bars", "title": say("what they are about, as a sentence"), "from": "findings", "by": "theme"}]},
            "issues": {"items": [{"title": say("one problem, as a sentence"), "text": say("whom it hits and why"), "findings": ["1"], "section": "detail-1"}]}, "priority": {"items": [{"label": say("a change"), "effect": "high", "effort": "low"}]},
            "compare": {"before": {"file": "TODO.png", "caption": say("what is wrong here")}, "after": {"file": "TODO.png", "caption": say("what is better")}}, "decisions": {"items": [{"what": say("what has to be decided"), "advice": say("our advice"), "who": say("who decides"), "by": "TODO"}]},
            "findings": {}, "facts": {"items": [{"title": say("a question of the plan or the method"), "text": say("the answer; what nobody decided is called open")}]}, "outcomes": {"items": [{"label": say("a task"), "results": ["done", "helped", "failed"]}], "source": say("test, date, number of people")},
            "quote": {"text": say("what somebody said, word by word"), "who": "P01", "source": say("session, date")}, "heat": {"title": say("who does what, as a sentence"), "series": [say("a criterion")], "items": [{"label": say("a product"), "values": [0]}], "source": say("where it was seen, and when")},
            "cards": {"items": [{"title": say("one point"), "text": say("in two sentences")}]}, "flow": {"items": [{"file": "TODO.png", "title": say("a product"), "text": say("what it does here")}]}, "table": {"head": [say("a column")], "rows": [[say("a value")]]},
            "bars": {"title": say("the figure, as a sentence"), "items": [{"label": say("a group"), "value": 0}], "source": say("where the figures come from")}, "text": {"text": [say("what is known, and what it rests on")]}}
    parts = []
    for i, menu, group, point, kinds in OUTLINES[kind][1]:
        s = {"id": i, "menu": name(menu), "title": say(point), "lead": say("one or two sentences")}
        s.update({"appendix": True} if group == "Appendix" else {"group": name(group)} if group else {})
        parts.append(dict(s, blocks=[dict({"kind": k}, **json.loads(json.dumps(body[k]))) for k in kinds]))
    listed_too = any(k in ("issues", "findings") for p in parts for k in (b["kind"] for b in p["blocks"]))
    d = {"about": kind, "languages": langs, "title": say("name of the report"), "status": say("draft, or for decision"), "purpose": say("who reads this, and what they decide afterwards"), "author": "TODO", "version": "0.1", "released": "TODO", "company": "TODO", "department": "TODO", "labels": {k: {x: "TODO " + UI[x] for x in UI} for k in langs if k != "en"}, "sections": parts}
    if listed_too:
        d["findings"] = [{"id": "1", "level": "major", "title": say("the problem, as a sentence"), "area": say("screen or part"), "theme": say("what it is about"), "where": say("the exact place"), "evidence": say("what was seen or measured"), "effect": say("whom it hits, and how"), "fix": say("the change"), "confidence": say("measured, or judged")}]
    elif any(b.get("from") == "findings" or any(c.get("from") == "findings" for c in b.get("items", []) if isinstance(c, dict)) for p in parts for b in p["blocks"]):
        for p in parts:
            for b in p["blocks"]:
                if b["kind"] == "stats":
                    b.pop("from", None)
                    b.update(items=[{"value": 0, "label": say("a figure that matters")}], source=say("where the figures come from"))
                if b["kind"] == "charts":
                    b["items"] = [dict({"kind": "bars"}, **json.loads(json.dumps(body["bars"])))]
    return d


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("kinds", "start", "example", "check", "build"))
    ap.add_argument("path", nargs="?")
    for x in ("--brand", "--out", "--one-file", "--kind"):
        ap.add_argument(x)
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    try:
        if a.job == "kinds":
            for k, (what, parts) in OUTLINES.items():
                print("%-10s %s: %s" % (k, what, " > ".join(p[1] for p in parts)))
            return 0
        if not a.path:
            raise Wrong("say which folder or file")
        if a.job in ("example", "start"):
            to = pathlib.Path(a.path)
            if to.exists():
                raise Wrong("%s is there already; nothing is replaced" % to)
            if a.job == "example":
                if not (HERE / "example-report").is_dir():
                    raise Wrong('no example lies beside this script; use "start"')
                shutil.copytree(HERE / "example-report", to)
            else:
                if a.kind not in OUTLINES:
                    raise Wrong("--kind is one of %s" % ", ".join(OUTLINES))
                to.mkdir(parents=True)
                (to / "report.json").write_text(json.dumps(start(a.kind, a.lang.split(",")), ensure_ascii=False, indent=1), encoding="utf-8")
            print("Wrote %s" % to)
            return 0
        r = Report(a.path, a.brand)
        found = findings(r)
        for x in found:
            print("%s  %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        print("%d sections, %d findings listed, languages %s: %s" % (len(r.parts), len(r.found), ", ".join(r.langs), "%d faults in the report" % len(found) if found else "no fault in the report"))
        if a.job == "build":
            if not a.out and not a.one_file:
                raise Wrong("say where to: --out FOLDER or --one-file FILE")
            made = build(r, a.out, a.one_file)
            print("Wrote %s (%.1f MB)" % (made, made.stat().st_size / 1e6))
        return 1 if found else 0
    except (Wrong, OSError, KeyError, TypeError, AttributeError, ValueError, IndexError) as x:
        print("Stopped: %s" % (x if isinstance(x, (Wrong, OSError)) else "the file does not have the expected form (%s: %s); see references/report.md" % (type(x).__name__, x)), file=sys.stderr)
        return 2


# ---- the look and the behaviour of the page. Colours, font and logo come from the brand file; nothing of a brand stands here
CSS = r"""/* A report as a website. Colours, font and logo come from the brand file; nothing of a brand stands here. */
/* one typeface for everything: the one of the device, which knows its scripts; the language of the page chooses the forms for its own script */
:root{--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,system-ui,sans-serif}:root:lang(ja){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,"Noto Sans JP","Noto Sans CJK JP",system-ui,sans-serif}:root:lang(ko){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR","Noto Sans CJK KR",system-ui,sans-serif}:root:lang(zh){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei UI","Microsoft YaHei","Noto Sans SC","Noto Sans CJK SC",system-ui,sans-serif}:root:lang(zh-TW),:root:lang(zh-Hant),:root:lang(zh-HK){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"PingFang TC","Microsoft JhengHei UI","Microsoft JhengHei","Noto Sans TC","Noto Sans CJK TC",system-ui,sans-serif}:root:lang(th){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Leelawadee UI",Thonburi,"Noto Sans Thai",system-ui,sans-serif}:root:lang(ar),:root:lang(fa),:root:lang(ur){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Geeza Pro","Noto Sans Arabic",Tahoma,system-ui,sans-serif}:root:lang(he){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Segoe UI","Arial Hebrew","Noto Sans Hebrew",system-ui,sans-serif}:root:lang(hi),:root:lang(mr),:root:lang(ne){--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Helvetica Neue",Arial,"Nirmala UI","Kohinoor Devanagari","Noto Sans Devanagari",system-ui,sans-serif}:root:is(:lang(th),:lang(ar),:lang(fa),:lang(ur),:lang(hi),:lang(mr),:lang(ne)) body{line-height:1.8}:root:is(:lang(ja),:lang(zh),:lang(ko)) body{line-height:1.7}:root:lang(ko) body{word-break:keep-all}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}body{--soft:color-mix(in srgb,var(--ink) 78%,var(--paper));--line:color-mix(in srgb,var(--ink) 13%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--edge:color-mix(in srgb,var(--accent) 14%,#fff);--edge-line:color-mix(in srgb,var(--accent) 34%,#fff);--on:color-mix(in srgb,var(--accent) 50%,#0b1622);--fill:var(--accent);--was:#a9b3be;margin:0;height:100vh;height:100dvh;overflow:hidden;display:grid;grid-template:56px minmax(0,1fr) 34px / 264px minmax(0,1fr);background:var(--paper);color:var(--ink);font:15px/1.6 var(--font)}
h1,h2,h3,p,ul,ol,dl,dd,figure,blockquote{margin:0;padding:0}h1{font-family:var(--head);font-size:clamp(24px,2.3vw,32px);line-height:1.25;font-weight:700;text-wrap:balance}h2{font-family:var(--head);font-size:22px;line-height:1.35;font-weight:700;text-wrap:balance}h3{font-size:16px;line-height:1.45;font-weight:600}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#bar{grid-column:1/-1;display:flex;align-items:center;gap:20px;padding:0 28px;border-bottom:1px solid var(--edge-line);background:var(--edge)}.home{flex:none;width:236px;margin-inline-end:36px;min-height:36px;display:flex;align-items:center;color:inherit;text-decoration:none}.logo{height:28px;width:auto;max-width:180px;display:block}.name{font-family:var(--head);font-weight:700;font-size:17px;padding-inline-start:0;margin-inline-end:auto;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tongue,.theme button{height:36px;border:1px solid transparent;border-radius:18px;color:var(--ink);background:none}.tongue:hover,.theme button:hover{background:color-mix(in srgb,var(--paper) 70%,transparent);border-color:var(--edge-line)}.tongue{flex:none;position:relative;display:flex;align-items:center;font-size:14px}.tongue svg,.theme svg{width:18px;height:18px;flex:none;display:block;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.tongue svg{position:absolute;inset-inline-start:11px;pointer-events:none}.tongue::after{content:"";position:absolute;inset-inline-end:14px;width:6px;height:6px;border:solid currentColor;border-width:0 1.5px 1.5px 0;transform:translateY(-2px) rotate(45deg);pointer-events:none}.tongue select{appearance:none;-webkit-appearance:none;border:0;background:none;font:inherit;font-weight:500;color:inherit;height:34px;padding:0 30px;padding-inline-start:36px;border-radius:18px;cursor:pointer}.tongue option{background:var(--paper);color:var(--ink)}.theme{flex:none;display:flex}.theme button{width:36px;padding:0;display:grid;place-items:center}.theme [aria-pressed=true]{display:none}
#menu{display:none;flex:none;border:1px solid var(--line);background:none;border-radius:4px;min-height:40px;padding:0 14px;font-size:14px}
#side{overflow:auto;padding:24px 0;border-inline-end:1px solid var(--line);font-size:14px;line-height:1.4}#side a{display:block;padding:9px 20px;padding-inline-start:28px;color:color-mix(in srgb,var(--ink) 90%,var(--paper));font-weight:500;text-decoration:none;border-inline-start:3px solid transparent}#side a:hover{color:var(--ink);background:var(--wash)}#side [aria-current]{color:var(--accent);font-weight:700;border-inline-start-color:var(--accent);background:var(--tint)}.group{margin:16px 0 4px;padding:18px 28px 6px;border-top:1px solid var(--line);font-size:12px;line-height:1.35;font-weight:700;letter-spacing:.02em;color:var(--accent);cursor:default;user-select:none}.group~a{padding-inline-start:40px}.group:first-child{margin-top:0;padding-top:0;border:0}
main{overflow:auto;position:relative}section{display:none;padding:44px 56px 40px;max-width:1240px}section.now{display:block}section>header{margin-bottom:32px}.lead{margin-top:10px;font-size:16px;line-height:1.55;color:var(--soft);max-width:44em}.status{font-size:14px;color:var(--soft);margin-bottom:14px}section.first{max-width:none;padding-top:0}.open{margin:0 -56px 36px!important;padding:40px 56px 32px;border-bottom:1px solid var(--line)}.open>*{max-width:30em}.open .lead{max-width:40em}
section>*+*{margin-top:32px}.text p+p{margin-top:12px}.text,.note{max-width:44em}.points{padding-inline-start:18px;max-width:46em}.points li+li{margin-top:6px}.note{padding:16px 20px;background:var(--wash);border-radius:4px}figcaption,.cap{font-size:14px;line-height:1.5;margin-top:12px}figcaption b{display:block}.before>figcaption .before{color:var(--critical)}.after>figcaption .after{color:var(--done)}
.shot{position:relative;display:block;width:100%;padding:0;border:1px solid var(--line);border-radius:6px;background:var(--wash);overflow:hidden;cursor:zoom-in}.pic{position:relative;display:table;margin:0 auto}.shot img{display:block;max-width:100%;width:auto;height:auto;max-height:min(560px,62vh)}.one ul{margin-top:12px}.shot i{position:absolute;border:3px solid var(--accent);border-radius:6px}.shot.none{display:grid;place-items:center;min-height:240px;color:var(--soft);border-style:dashed;cursor:default}.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px}.one{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:36px;align-items:start}
.flow{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px;counter-reset:s}.flow li{counter-increment:s}.flow figcaption b::before{content:counter(s) ". "}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:32px}.cards h3{margin:14px 0 4px}.cards p{color:var(--soft);font-size:14px}
.src{font-size:13px;color:var(--soft);margin-top:12px!important}blockquote p{font-size:16px;line-height:1.45;max-width:34em}blockquote footer{margin-top:8px;color:var(--soft);font-size:14px}
.decide{display:grid;gap:0;border-top:1px solid var(--line)}.decide>div{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:8px 40px;padding:20px 0;border-bottom:1px solid var(--line)}.decide dl{display:grid;gap:8px;font-size:14px}.decide dl div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px}dt{color:var(--soft)}.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}th{text-align:start;font-weight:500;font-size:13px;color:var(--soft);padding:0 18px 8px 0}td{padding:12px 18px 12px 0;border-top:1px solid var(--line);vertical-align:top}
.near{display:flex;justify-content:space-between;gap:12px;padding:8px 56px 48px;max-width:1240px}.near button{min-height:44px;padding:0 20px;border-radius:4px;border:1px solid var(--line);background:none;font-size:14px}.near button:last-child{background:var(--fill);border-color:var(--fill);color:#fff;font-weight:600;margin-inline-start:auto}.near button[hidden]{display:none}
#foot{grid-column:1/-1;display:flex;align-items:center;gap:28px;padding:0 28px;border-top:1px solid var(--edge-line);background:var(--edge);font-size:13px;color:var(--soft);white-space:nowrap;overflow-x:auto;scrollbar-width:none}#foot span{flex:none}#foot b{font-weight:500;color:var(--ink)}.last{margin-inline-start:auto}
#big{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none;background:rgba(12,16,22,.92)}#big>div{width:100%;height:100%;display:grid;place-items:center;padding:56px 24px 24px}#big img{max-width:100%;max-height:calc(100vh - 80px);display:block}#big button{position:absolute;right:20px;top:12px;min-height:40px;padding:0 16px;border-radius:4px;border:1px solid #fff;background:none;color:#fff;z-index:1}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(126px,1fr));gap:24px 0;border:1px solid var(--line);border-radius:8px;padding:22px 0}.stats>div{padding:0 24px;border-inline-start:1px solid var(--line)}.stats>div:first-child{border-inline-start:0}.stats b{display:block;font-family:var(--head);font-size:30px;line-height:1.1;font-weight:700;}.stats .label{margin-top:6px;font-size:14px;line-height:1.4}.sub{font-size:14px;line-height:1.5;color:var(--soft)}
.dot,.legend i,.tag i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:8px;flex:none}.critical.dot,.critical>i{background:var(--critical)}.major.dot,.major>i{background:var(--major)}.minor.dot,.minor>i{background:var(--minor)}.best.dot,.best>i{background:var(--best)}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.chart{border:1px solid var(--line);border-radius:8px;padding:22px 24px 18px}.chart.full{grid-column:1/-1}.chart>.sub{margin-top:4px}.chart>h3+*,.chart>.sub+*{margin-top:18px}.chart>h3+.sub{margin-top:4px}
.legend{list-style:none;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--soft)}.legend li{display:flex;align-items:center}.legend+*{margin-top:16px}.legend.wide{margin-top:16px;display:grid;gap:8px;font-size:14px}.legend.wide b{margin-inline-start:auto;color:var(--ink);font-weight:600;font-variant-numeric:tabular-nums}
.bars{list-style:none;display:grid;gap:12px;position:relative}.bars li{display:grid;grid-template-columns:minmax(90px,32%) minmax(0,1fr) minmax(36px,auto);align-items:center;gap:14px;font-size:14px;line-height:1.35}.bars b{font-weight:600;font-variant-numeric:tabular-nums}.track{position:relative;display:flex;gap:2px;height:20px}.track i{display:block;height:100%;background:color-mix(in srgb,var(--ink) 22%,var(--paper));border-radius:0 4px 4px 0}.bars .on .track i{background:var(--fill)}.stack .track i{border-radius:0}.stack .track i:last-child{border-radius:0 4px 4px 0}.track u{position:absolute;top:50%;height:2px;background:var(--ink);transform:translateY(-1px)}.track u::before,.track u::after{content:"";position:absolute;top:-4px;height:10px;width:2px;background:var(--ink)}.track u::before{left:0}.track u::after{right:0}
.aim .track::after{content:"";position:absolute;left:calc(var(--goal)*100%);top:-6px;bottom:-6px;border-inline-start:1.5px dashed var(--soft)}.goal{font-size:13px;color:var(--soft);margin-top:10px!important}.goal::before{content:"";display:inline-block;width:18px;border-top:1.5px dashed var(--soft);margin-inline-end:8px;vertical-align:middle}
.dumb .track{align-items:center;background:linear-gradient(var(--line),var(--line)) center/100% 1px no-repeat}.dumb s{position:absolute;height:4px;background:color-mix(in srgb,var(--accent) 35%,var(--paper))}.dumb em{position:absolute;width:14px;height:14px;margin-inline-start:-7px;border-radius:50%;background:var(--was);border:2px solid var(--paper)}.dumb em.now{background:var(--fill)}
.share{display:flex;gap:2px;height:36px}.share i{display:flex;align-items:center;padding:0 10px;font:600 14px/1 var(--font);border-radius:4px;min-width:4px;overflow:hidden}
.heat{font-size:14px;table-layout:fixed}.heat thead th:first-child{width:24%}.heat thead th{text-align:center}.heat th{color:var(--ink);font-size:13px;vertical-align:bottom;padding:0 8px 8px}.heat tbody th{font-size:14px;text-align:start;vertical-align:middle;padding:0 14px 0 0}.heat td{border:2px solid var(--paper);border-radius:6px;padding:10px 8px;text-align:center;font-variant-numeric:tabular-nums;background:color-mix(in srgb,var(--fill) var(--p),var(--paper))}.heat .on th{font-weight:700}
.line{display:block;width:100%;height:auto;overflow:visible}.line text{font:12px var(--font);fill:var(--soft)}.line .end{font-weight:600;font-size:13px;fill:var(--ink)}.line .grid{display:inline;stroke:var(--line);fill:none}.hit rect{fill:transparent}.hit path{stroke:var(--soft);opacity:0}.hit:hover path,.hit:focus path{opacity:.6}.hit{outline:0}
.astable{margin-top:16px;font-size:13px}.astable summary{cursor:pointer;color:var(--soft);width:max-content}.astable .scroll{margin-top:10px}.astable table{font-size:14px}.astable th,.astable td{padding:7px 12px;border-inline-end:1px solid var(--line)}.astable table{border:1px solid var(--line)}.astable tr:nth-child(even) td{background:var(--wash)}.chart .src{margin-top:10px!important}
.issues{list-style:none;border-top:1px solid var(--line)}.issues li{display:grid;grid-template-columns:112px minmax(0,1fr) auto;gap:6px 24px;padding:18px 0;border-bottom:1px solid var(--line);align-items:baseline}.issues p{color:var(--soft);font-size:14px;max-width:46em;margin-top:3px}.issues .meta{font-size:14px;white-space:nowrap;margin:0}.issues a{color:var(--accent);font-weight:600;text-decoration:none}.issues a:hover{text-decoration:underline}.tag{display:inline-flex;align-items:center;font-size:13px;font-weight:600;white-space:nowrap}
.filter{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;font-size:14px}.chips{display:flex;flex-wrap:wrap;gap:6px}.chips button,.plain{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border:1px solid var(--line);border-radius:5px;background:none;font-size:14px}.chips b{margin-inline-start:6px;font-weight:600}.chips [aria-pressed=true]{border-color:var(--accent);background:var(--tint);font-weight:600}.filter label{display:flex;align-items:center;gap:8px;color:var(--soft)}.filter input,.filter select{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper);max-width:220px}.filter .chips{flex-basis:100%}.filter [data-open]{margin-inline-start:auto}.filter{gap:12px 12px}.filter+.list{margin-top:18px}
.list{border-top:1px solid var(--line)}.finding.even{background:var(--wash)}.finding{border-bottom:1px solid var(--line)}.finding summary{display:grid;grid-template-columns:112px minmax(0,1fr) minmax(0,240px) 16px;gap:4px 24px;align-items:baseline;padding:13px 12px;cursor:pointer;list-style:none;font-size:14px}.finding summary::-webkit-details-marker{display:none}.finding summary::after{content:"+";color:var(--soft);font-size:16px;line-height:1}.finding[open] summary::after{content:"–"}.finding summary:hover{background:var(--wash)}.what{font-weight:600}.at{color:var(--soft);font-size:14px}.finding .body{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:24px;padding:4px 12px 24px 148px}.finding dl{display:grid;gap:10px;align-content:start;font-size:14px}.finding dl div{display:grid;grid-template-columns:128px minmax(0,1fr);gap:12px}.empty{color:var(--soft)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:28px 56px}.facts .full{grid-column:1/-1}.facts p,.facts ul{margin-top:4px;color:color-mix(in srgb,var(--ink) 86%,var(--paper));font-size:14px}
.outcomes{list-style:none;display:grid;gap:0}.outcomes li{display:grid;grid-template-columns:minmax(120px,34%) minmax(0,1fr) auto;gap:4px 16px;align-items:center;padding:12px 0;border-top:1px solid var(--line);font-size:14px}.outcomes li:first-child{border-top:0}.outcomes .sub{grid-column:2/-1}.marks{display:flex;flex-wrap:wrap;gap:6px}.marks i{width:20px;height:20px;border-radius:50%;background:var(--done)}.marks .helped{background:linear-gradient(90deg,var(--helped) 50%,color-mix(in srgb,var(--helped) 28%,var(--paper)) 50%)}.marks .failed{background:none;border:3px solid var(--failed)}
.prio{display:grid;grid-template-columns:24px minmax(0,1fr);gap:6px 10px}.up{writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;font-size:13px;color:var(--soft)}.right{grid-column:2;text-align:center;font-size:13px;color:var(--soft)}.nine{display:grid;grid-template-columns:auto repeat(3,minmax(0,1fr));gap:4px}.axis{font-size:13px;color:var(--soft);align-self:center;padding-inline-end:8px}.axis.x{text-align:center;padding:4px 0 0}.cell{min-height:84px;background:var(--wash);border-radius:5px;padding:10px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start}.cell.best{background:var(--tint);box-shadow:inset 0 0 0 1.5px var(--accent)}.hint{width:100%;font-size:13px;font-weight:600;color:var(--accent)}.chip{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:4px 9px;font-size:14px;line-height:1.35}
#tip{position:fixed;z-index:20;max-width:300px;padding:8px 12px;border-radius:6px;background:var(--ink);color:var(--paper);font-size:13px;line-height:1.5;white-space:pre-line;pointer-events:none}#tip[hidden]{display:none}
@media(max-width:1000px){body{grid-template-columns:minmax(0,1fr)}#menu{display:block}#side{display:none;position:fixed;z-index:9;inset-inline-start:0;top:56px;bottom:34px;width:min(320px,88vw);background:var(--paper);box-shadow:16px 0 40px rgba(0,0,0,.18)}#side.on{display:block}section{padding:36px 32px 28px}.open{margin:0 -32px 32px!important;padding:40px 32px}.near{padding:8px 32px 40px}}
.grid-lines{border:1px solid var(--line)}.data .scroll{max-height:70vh;overflow:auto;border-radius:8px}.grid-lines th{position:sticky;top:0;z-index:1;background:var(--tint);text-align:start;padding:0;border-bottom:1px solid var(--line);border-inline-end:1px solid var(--line)}.grid-lines th button{width:100%;border:0;background:none;text-align:start;font-size:14px;font-weight:600;padding:11px 26px 11px 14px;position:relative}.grid-lines th button::after{content:"";position:absolute;right:11px;top:50%;width:7px;height:7px;border:solid var(--soft);border-width:0 1.5px 1.5px 0;transform:translateY(-70%) rotate(45deg);opacity:.4}.grid-lines [aria-sort=ascending] button::after{transform:translateY(-20%) rotate(225deg);opacity:1}.grid-lines [aria-sort=descending] button::after{opacity:1}.grid-lines td{padding:11px 14px;vertical-align:top;border-inline-end:1px solid var(--line)}.grid-lines .even{background:var(--wash)}.find{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:12px;font-size:14px;color:var(--soft)}.find label{display:flex;align-items:center;gap:10px}
/* dark: the same page on another ground; the brand's accent is lifted so that it can be read */
html{color-scheme:light}html[data-theme=dark]{color-scheme:dark;--paper:#161b21;--ink:#e7ebef;--accent:color-mix(in srgb,var(--accent0) 50%,#fff)}[data-theme=dark] body{--fill:color-mix(in srgb,var(--accent0) 82%,#fff);--was:#6b7682;--tint:color-mix(in srgb,var(--accent) 13%,var(--paper));--edge:color-mix(in srgb,var(--accent) 9%,#29333d);--edge-line:#4a5866;--on:color-mix(in srgb,var(--accent) 30%,#fff)}.night{display:none}[data-theme=dark] .day{display:none}[data-theme=dark] .night{display:block}[data-theme=dark] .plate{background:#fff;border-radius:4px;padding:3px 7px}
input[type=search]{font:inherit;color:var(--ink);min-height:36px;border:1px solid var(--line);border-radius:5px;padding:0 10px;background:var(--paper)}
[dir=rtl] .track{direction:ltr;transform:scaleX(-1)}[dir=rtl] .line{direction:ltr}
#bar,#foot,#foot b,.tongue,.theme button,#menu{color:var(--on)}#foot b{font-weight:600}#menu{border-color:var(--edge-line)}
.home{gap:10px}.firm{font-size:16px;font-weight:700;color:var(--on);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#foot svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;vertical-align:-2px;margin-inline-end:6px}
.tongue,.theme button{border-radius:6px}.tongue select{border-radius:6px;outline-offset:-2px}.tongue:has(:focus-visible){background:var(--paper)}
.stats{border:0;padding:0;gap:14px;grid-template-columns:repeat(auto-fit,minmax(136px,1fr))}.stats>div,.stats>div:first-child{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:12px;padding:22px 20px 18px;--c:var(--fill);background:var(--paper);box-shadow:0 1px 2px rgba(12,22,40,.05),0 10px 24px -18px rgba(12,22,40,.35)}.stats>div::before{content:"";position:absolute;inset-inline-start:20px;top:0;width:32px;height:4px;border-radius:0 0 4px 4px;background:var(--c)}.stats b{font-size:36px;line-height:1;font-weight:700;letter-spacing:-.02em;color:var(--ink)}.stats .label{margin-top:12px;font-weight:600;color:var(--ink)}.stats .dot{display:none}
.stats .critical{--c:var(--critical)}.stats .major{--c:var(--major)}.stats .minor{--c:var(--minor)}.stats .best{--c:var(--best)}.stats .done{--c:var(--done)}.stats>div.sum.sum{border-color:transparent;background:linear-gradient(135deg,color-mix(in srgb,var(--accent0) 62%,#0a1430),#0a1430 130%);color:#fff;box-shadow:0 16px 32px -20px color-mix(in srgb,var(--accent0) 70%,#0a1430)}.stats>.sum::before{display:none}.stats>.sum b,.stats>.sum .label{color:#fff}.stats>.sum .sub{color:#d3dcee}.meter{display:block;height:4px;margin-top:14px;border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden}.meter i{display:block;height:100%;border-radius:4px;background:#fff}.stats>div.none:not(.sum){box-shadow:none;--c:var(--line)}.stats>.none:not(.sum) b,.stats>.none:not(.sum) .label{color:var(--soft)}
.read{font-size:13px;line-height:1.55;color:var(--soft);max-width:60em;margin-top:6px!important}.read b{color:var(--ink);font-weight:600;margin-inline-end:4px}.chart>.read+*{margin-top:18px}
.cell{--k:6%;background:color-mix(in srgb,var(--accent) var(--k),var(--paper));min-height:92px;border-radius:8px}.z0{--k:5%}.z1{--k:10%}.z2{--k:18%}.z3{--k:32%}.cell.best{background:var(--fill);box-shadow:none}.hint{color:var(--soft)}.best .hint{color:#fff}.z3 .hint,.z2 .hint{color:var(--ink)}.chip{border-color:transparent;font-weight:500;box-shadow:0 1px 3px rgba(12,22,40,.16)}.up,.right{font-weight:600;color:var(--ink)}
.shot{width:fit-content;max-width:100%;margin-inline:auto;background:var(--paper)}.shot.none{width:100%}.shot>.pic{margin:0}.one{grid-template-columns:auto minmax(0,1fr)}.one>figure{max-width:min(560px,58vw)}
.versus{display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr);align-items:stretch}.half{--c:var(--critical);border-radius:12px;padding:20px 24px 28px;background:color-mix(in srgb,var(--c) 7%,var(--paper));display:flex;flex-direction:column}.half.after{--c:var(--done)}.half figure{margin-top:20px}.half .shot{border:0;box-shadow:0 0 0 1px color-mix(in srgb,var(--c) 30%,var(--paper)),0 14px 34px -16px rgba(12,22,40,.38)}.half .shot i{border-color:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 22%,transparent)}
.flag{display:flex;align-items:center;gap:10px;font:700 18px/1.3 var(--head);color:color-mix(in srgb,var(--c) 82%,var(--ink))}.flag i{width:26px;height:26px;border-radius:50%;background:var(--c);position:relative;flex:none}.flag i::before,.flag i::after{content:"";position:absolute;left:12px;top:7px;width:2px;height:12px;background:#fff;transform:rotate(45deg)}.flag i::after{transform:rotate(-45deg)}.after .flag i::before{left:10px;top:6px;width:5px;height:10px;background:none;border:solid #fff;border-width:0 2px 2px 0}.after .flag i::after{display:none}.half .cap{margin-top:8px;font-size:15px}
.turn{align-self:center;justify-self:center;z-index:1;width:44px;height:44px;margin-inline:-2px;border-radius:50%;background:var(--paper);box-shadow:0 0 0 1px var(--line),0 6px 18px -8px rgba(12,22,40,.4);position:relative}.turn::before{content:"";position:absolute;left:14px;top:16px;width:10px;height:10px;border:solid var(--ink);border-width:2px 2px 0 0;transform:rotate(45deg)}[dir=rtl] .turn{transform:scaleX(-1)}
.shot.on,.half .shot.on{border:0;overflow:visible;background:none;border-radius:0;box-shadow:none;color:inherit}
td.nb{white-space:nowrap}.lvl{display:inline-block;padding:2px 9px;border-radius:6px;font-weight:600;white-space:nowrap;--c:var(--minor);background:color-mix(in srgb,var(--c) 16%,var(--paper));color:color-mix(in srgb,var(--c) 70%,var(--ink))}.lvl.critical{--c:var(--critical)}.lvl.major{--c:var(--major)}.lvl.best{--c:var(--best)}.find{flex-wrap:wrap;gap:12px 20px}.find select{font:inherit;color:var(--ink);min-height:36px;max-width:220px;margin-inline-start:8px;border:1px solid var(--line);border-radius:5px;padding:0 8px;background:var(--paper)}.note.danger{border-inline-start:5px solid var(--critical);background:color-mix(in srgb,var(--critical) 9%,var(--paper));max-width:none}.note h3{margin:0 0 6px}.note p+p{margin-top:8px}@media(max-width:1000px){.find select{min-height:44px}}@media print{.find{display:none!important}.data .scroll{max-height:none!important;overflow:visible!important}.facts,.facts>div,.issues li{break-inside:avoid}thead{display:table-header-group}.shot img{max-height:380px}}
/* devices: the same text as in device-frames.html */
.device{--rim:#8d96a3;--rim2:#4d5561;--glass:#0b0d11;--bar:#fff;--bar-ink:#1b222b;display:block;position:relative;width:fit-content;max-width:100%;margin-inline:auto;padding:20px}.device .screen{display:block;position:relative;background:var(--bar)}.device .screen img{display:block}.device .edge{position:absolute;inset:0;container-type:inline-size;pointer-events:none;z-index:3}.device .edge>span{position:absolute;box-sizing:border-box}.device .edge>span::before,.device .edge>span::after{content:"";position:absolute}.device .strip{display:none;position:relative;background:var(--bar);color:var(--bar-ink)}.device .strip::before,.device .strip::after{content:"";position:absolute}
.device:is(.phone,.tablet) .strip{display:block}.device.full .strip{display:none!important}.device.phone .strip{aspect-ratio:390/44}.device.tablet .strip{aspect-ratio:820/26}.device:is(.phone,.tablet) .strip::after{inset:0;background:currentColor;-webkit-mask:var(--status) center/100% 100% no-repeat;mask:var(--status) center/100% 100% no-repeat}
.device.phone{--status:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 390 44'%3E%3Ctext x='36' y='28' font-family='system-ui,sans-serif' font-size='15' font-weight='600'%3E10:24%3C/text%3E%3Cpath d='M292 27h3v-4h-3zm5 0h3v-7h-3zm5 0h3V17h-3zm5 0h3V14h-3z'/%3E%3Cpath d='M318 18.500a11 11 0 0 1 15 0M321 22a6.500 6.500 0 0 1 9 0' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round'/%3E%3Ccircle cx='325.500' cy='25.500' r='1.700'/%3E%3Crect x='341' y='14.500' width='23' height='12' rx='3.500' fill='none' stroke='%23000' stroke-width='1.300'/%3E%3Crect x='343.200' y='16.700' width='15' height='7.600' rx='1.700'/%3E%3Cpath d='M366 18.500v4q2-.6 2-2t-2-2z'/%3E%3C/svg%3E")}
.device.tablet{--status:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 820 26'%3E%3Ctext x='22' y='18' font-family='system-ui,sans-serif' font-size='13' font-weight='600'%3E10:24%3C/text%3E%3Cpath d='M734 17.500a8 8 0 0 1 11.500 0M730.500 13.500a13 13 0 0 1 18.500 0' transform='translate(0 -3)' fill='none' stroke='%23000' stroke-width='1.800' stroke-linecap='round'/%3E%3Ccircle cx='739.800' cy='17.500' r='1.500'/%3E%3Crect x='764' y='7.500' width='22' height='11' rx='3' fill='none' stroke='%23000' stroke-width='1.200'/%3E%3Crect x='766' y='9.500' width='15' height='7' rx='1.500'/%3E%3C/svg%3E")}
.device.phone .strip:not(.end)::before{z-index:1;left:50%;top:27%;height:46%;aspect-ratio:1;border-radius:50%;transform:translateX(-50%);background:radial-gradient(circle at 42% 40%,#33465f 0 16%,#0a0d12 40%);box-shadow:0 0 0 1px rgba(0,0,0,.35)}.device:is(.phone,.tablet) .strip.end::after{inset:auto;left:33%;width:34%;top:42%;height:22%;border-radius:9px;-webkit-mask:none;mask:none}.device.phone .strip.end{aspect-ratio:390/24}.device.tablet .strip.end{aspect-ratio:820/20}
.device.phone .edge>span{inset:-3.9cqw;border:3.9cqw solid var(--glass);border-radius:13cqw;box-shadow:inset 0 0 0 .3cqw #23272e,0 0 0 .55cqw var(--rim2),0 0 0 1.05cqw var(--rim),0 0 0 1.25cqw #59616d,0 7cqw 12cqw -5cqw rgba(12,22,40,.5)}.device.phone .edge>span::after{z-index:-1;inset:-3.9cqw -5.9cqw;background:linear-gradient(var(--rim2),var(--rim)) 0 28%/1.1cqw 12cqw no-repeat,linear-gradient(var(--rim2),var(--rim)) 0 38%/1.1cqw 12cqw no-repeat,linear-gradient(var(--rim2),var(--rim)) 100% 33%/1.1cqw 18cqw no-repeat;border-radius:.6cqw}
.device.tablet .edge>span{inset:-3.4cqw;border:3.4cqw solid var(--glass);border-radius:6cqw;box-shadow:inset 0 0 0 .15cqw #23272e,0 0 0 .3cqw var(--rim2),0 0 0 .65cqw var(--rim),0 0 0 .75cqw #59616d,0 4cqw 8cqw -4cqw rgba(12,22,40,.5)}.device.tablet .edge>span::before{left:50%;top:-2.2cqw;width:1cqw;height:1cqw;margin-left:-.5cqw;border-radius:50%;background:radial-gradient(circle at 42% 40%,#3a4f6c 0 22%,#151a21 55%)}
.device.laptop{padding:14px 9% 5%}.device.laptop .edge>span{inset:-1.5cqw -1.3cqw -1.7cqw;border:solid var(--glass);border-width:1.5cqw 1.3cqw 1.7cqw;border-radius:2.2cqw 2.2cqw .4cqw .4cqw;box-shadow:0 0 0 .14cqw var(--rim2),0 0 0 .34cqw var(--rim)}.device.laptop .edge>span::before{left:-9cqw;right:-9cqw;bottom:-4.2cqw;height:2.3cqw;border-radius:.3cqw .3cqw 2.2cqw 2.2cqw/.3cqw .3cqw 1.7cqw 1.7cqw;background:radial-gradient(ellipse 7.5cqw .9cqw at 50% 0,#7d8793 96%,transparent),linear-gradient(#eef1f4,#c3cad2 32%,#a3acb7 60%,#6c7683);box-shadow:0 1.6cqw 2.4cqw -.9cqw rgba(12,22,40,.5)}.device.laptop .edge>span::after{left:50%;top:-1.05cqw;width:.6cqw;height:.6cqw;margin-left:-.3cqw;border-radius:50%;background:radial-gradient(circle at 42% 40%,#46607f 0 25%,#171c23 60%)}
.device.monitor{padding:12px 12px 17%}.device.monitor .edge>span{inset:-1cqw -1cqw -1.8cqw;border:solid var(--glass);border-width:1cqw 1cqw 1.8cqw;border-radius:1cqw;box-shadow:0 0 0 .25cqw var(--rim2)}.device.monitor .edge>span::before{z-index:-1;left:42%;right:42%;bottom:-11.6cqw;height:10cqw;background:linear-gradient(#5c6570,#aab2bc 24%,#d5dae0)}.device.monitor .edge>span::after{left:33%;right:33%;bottom:-12.6cqw;height:1.3cqw;border-radius:.8cqw .8cqw .2cqw .2cqw;background:linear-gradient(#e6eaee,#98a2ad);box-shadow:0 1.4cqw 2.4cqw -.4cqw rgba(12,22,40,.45)}
.device.browser{padding:4px 4px 22px}.device.browser .screen{padding:0;border-radius:0 0 9px 9px}.device.browser .strip:not(.end){display:block;height:40px;border-radius:10px 10px 0 0;background:#e4e8ed}.device.browser .strip::before{inset:0;background:radial-gradient(circle at 20px 20px,#ec6a5e 5px,transparent 5.6px),radial-gradient(circle at 37px 20px,#f0b23f 5px,transparent 5.6px),radial-gradient(circle at 54px 20px,#5dbb55 5px,transparent 5.6px)}.device.browser .strip::after{inset:7px 14px 7px 78px;border-radius:13px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='150' height='26' fill='none' stroke='%236b7683' stroke-width='1.500'%3E%3Crect x='13' y='11.500' width='9' height='7' rx='1.500'/%3E%3Cpath d='M15 11.500V9.700a2.500 2.500 0 0 1 5 0v1.800'/%3E%3Cpath d='M32 13.500h96' stroke='%23c3cad2' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E") left center no-repeat #fff}.device.browser .edge>span{inset:0;border-radius:10px;box-shadow:0 0 0 1px rgba(25,34,44,.2),0 22px 44px -20px rgba(12,22,40,.45)}
.device:is(.display,.laptop,.monitor) .screen{background:var(--glass)}.device.display .edge>span{inset:-1.5cqw;border:1.5cqw solid var(--glass);border-radius:2.6cqw;box-shadow:inset 0 0 0 .1cqw #2a3038,inset 0 .5cqw .5cqw -.3cqw rgba(255,255,255,.16),0 0 0 .16cqw #343b45,0 0 0 .42cqw var(--rim),0 0 0 .55cqw #59616d,0 3cqw 6cqw -2.4cqw rgba(12,22,40,.6)}.device.display .edge>span::before{inset:-1.5cqw;border-radius:2.6cqw;border:1.5cqw solid transparent;background:linear-gradient(112deg,rgba(255,255,255,.13),transparent 24%) border-box;-webkit-mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) padding-box exclude,linear-gradient(#000 0 0)}
[data-theme=dark] .device{--rim:#77818e;--rim2:#3b434d}@media print{.device *{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
/* end of devices */
@media(min-width:1001px){.near{display:none}section.now{padding-bottom:64px}}
@media(max-width:760px){.stats{gap:10px}.stats>div,.stats>div:first-child,.stats>div:nth-child(odd){padding:20px 18px 14px}.stats b{font-size:32px}.stats>.sum{grid-column:1/-1}.versus{grid-template-columns:minmax(0,1fr)}.turn{margin-block:-8px;transform:rotate(90deg)!important}.one{grid-template-columns:minmax(0,1fr)}.one>figure{max-width:none}.half{padding:16px 14px 20px}}
html{--mark-1:var(--accent0);--mark-2:color-mix(in srgb,var(--accent0) 48%,#7fe0ff);--mark-3:color-mix(in srgb,var(--accent0) 78%,#04122a)}html[data-theme=dark]{--mark-1:color-mix(in srgb,var(--accent0) 62%,#bfe4ff);--mark-2:color-mix(in srgb,var(--accent0) 22%,#c9f0ff);--mark-3:color-mix(in srgb,var(--accent0) 80%,#9fd0ff)}
.name{padding-block:2px;display:flex;align-items:center}.name b{font:800 19px/1.25 var(--head);overflow:hidden;text-overflow:ellipsis}.name small{font:500 14px/1.35 var(--font);overflow:hidden;text-overflow:ellipsis;margin-inline-start:14px;padding-inline-start:14px;border-inline-start:1px solid color-mix(in srgb,var(--on) 35%,transparent)}@media(max-width:860px){.name{display:block}.name b{display:block}.name small{display:block;margin:0;padding:0;border:0;font-size:12.5px}}.logo:not(img){height:32px}
@media(max-width:1180px){.grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){.line text{font-size:17px}.line .end{font-size:18px}#bar .logo{max-width:112px}.issues li,.finding summary{grid-template-columns:minmax(0,1fr) auto}.issues li>div,.issues .meta,.finding .what,.finding .at{grid-column:1/-1}.finding summary::after{grid-row:1;grid-column:2}.finding .body{padding-inline-start:0}.finding dl div{grid-template-columns:minmax(0,1fr);gap:0}.chart{padding:18px 16px 14px}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.outcomes li{grid-template-columns:minmax(0,1fr) auto}.outcomes .marks{grid-column:1/-1;grid-row:2}.outcomes .sub{grid-column:1/-1}.axis{font-size:12px;padding-inline-end:2px}.cell{padding:6px}.chip{font-size:12px;padding:3px 6px}#bar{padding:0 14px;gap:10px}.name{visibility:hidden;width:0;flex:1}section{padding:28px 18px 24px}.open{margin:0 -18px 28px!important;padding:32px 18px}.two,.one,.decide>div{grid-template-columns:minmax(0,1fr)}.near{padding:8px 18px 32px}#foot{padding:0 14px;gap:18px}h2{font-size:21px}}
[data-csv],[data-open],[data-near],#menu{display:inline-flex;align-items:center;justify-content:center;gap:8px}#menu{display:none}[data-csv]::before,[data-open]::before,[data-near="-1"]::before,[data-near="1"]::after,#menu::before{content:"";flex:none;width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}:root{--i-csv:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M12 3v12M7 10l5 5 5-5M4 20h16%22/%3E%3C/svg%3E")}[data-csv]{--i:var(--i-csv)}[data-open]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 10l5 5 5-5%22/%3E%3C/svg%3E")}[data-near="-1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M19 12H5M11 6l-6 6 6 6%22/%3E%3C/svg%3E")}[data-near="1"]{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M5 12h14M13 6l6 6-6 6%22/%3E%3C/svg%3E")}#menu{--i:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%23000%22 stroke-width=%221.8%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M4 7h16M4 12h16M4 17h16%22/%3E%3C/svg%3E")}[dir=rtl] [data-near]::before,[dir=rtl] [data-near]::after{transform:scaleX(-1)}th,td{overflow-wrap:break-word;hyphens:auto}@media(max-width:760px){table.many,table.many tbody,table.many tr{display:block;border:0;min-width:0}table.many thead{display:none}table.many tr{border:1px solid var(--line);border-radius:8px;padding:8px 14px;margin-bottom:10px}table.many td{display:grid;grid-template-columns:minmax(90px,34%) minmax(0,1fr);gap:12px;padding:6px 0;border:0;white-space:normal;min-width:0;background:none}table.many td::before{content:attr(data-h);color:var(--soft);font-size:13px}table.many td:empty{display:none}}
@media(max-width:1000px){#menu{display:inline-flex;width:44px;height:44px;min-height:0;padding:0;margin-inline:-10px 0;border:0}#menu::before{width:20px;height:20px}#menu span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#bar{gap:8px;padding-inline:16px}}
@media(max-width:1000px){.home{width:auto;margin-inline-end:0}.tongue{width:44px;height:44px}.tongue select{position:absolute;inset:0;width:100%;height:100%;padding:0;color:transparent}.tongue svg{position:static;margin:auto}.tongue::after{display:none}.theme button{width:44px;height:44px}.name{font-size:16px}#bar{gap:14px}#side a{padding-block:12px}.issues a{display:inline-block;padding:8px 0}.chips button,.plain,.filter select,.filter input{min-height:44px}}
@media(max-width:350px){.firm{display:none}#bar .logo{max-width:84px}}
@media(max-width:640px){#bar{gap:4px}.stats b{font-size:26px}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) 26px}#side{top:46px!important;bottom:26px!important}.logo{height:24px}section{padding-top:24px}.open{padding-top:24px!important}}
@media(min-width:1800px){main{padding-inline:max(0px,calc((100% - 1500px)/2))}section,.near{max-width:1500px}.open{border-bottom-color:var(--line)}}
/* small windows: everything is still there, only arranged another way */
@media(max-width:1000px){body{grid-template-rows:56px minmax(0,1fr) auto!important}#foot{flex-wrap:wrap;white-space:normal;gap:0 16px;padding:6px 16px;overflow:visible;font-size:12px;line-height:1.55}#side{bottom:0!important;z-index:9}}
@media(max-width:640px){.name{visibility:visible!important;width:auto!important;flex:1;min-width:0}.name b{font-size:16px}#bar .home{flex:none}.firm{display:none}}
@media(max-height:500px){body{grid-template-rows:46px minmax(0,1fr) auto!important}#foot{padding-block:2px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}@media print{.filter,.astable{display:none!important}.chart,.issues li,.finding{break-inside:avoid}@page{size:A4 landscape;margin:12mm}body{display:block;height:auto;overflow:visible}#side,.near,#menu,.tongue,.theme,#big{display:none!important}main{overflow:visible}section{display:block;break-before:page;padding:0}section.first{break-before:auto}.open{margin:0!important}figure,.decide>div,tr{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
"""
JS = r"""// One section at a time with its own address, two languages, pictures that open large.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = s => [...document.querySelectorAll(s)], side = document.getElementById('side'), main = document.querySelector('main'), big = document.getElementById('big'), menu = document.getElementById('menu'), parts = all('section');
  let lang = 0; const store = {get() { try { return localStorage.getItem('report-lang'); } catch { return null; } }, set(v) { try { localStorage.setItem('report-lang', v); } catch { /* private window */ } }};
  const at = () => Math.max(0, parts.findIndex(p => p.id === location.hash.slice(1))), shut = () => { side.classList.remove('on'); menu.setAttribute('aria-expanded', 'false'); };
  function show() { const i = at(); parts.forEach((p, k) => p.classList.toggle('now', k === i)); all('#side a').forEach(a => { if (a.hash.slice(1) === parts[i].id) { a.setAttribute('aria-current', 'page'); a.scrollIntoView({block: 'nearest'}); } else a.removeAttribute('aria-current'); }); all('[data-near]').forEach(b => { b.hidden = !parts[i + +b.dataset.near]; }); main.scrollTo({top: 0, behavior: 'instant'}); shut(); }
  const tongue = document.querySelector('.tongue select');
  if (tongue) { all('option', tongue).forEach(o => { try { const x = new Intl.DisplayNames([o.lang], {type: 'language'}).of(o.lang); o.textContent = x[0].toLocaleUpperCase(o.lang) + x.slice(1); } catch { /* the code stays */ } }); tongue.addEventListener('change', () => { speak(+tongue.value); show(); }); }
  function heads(root) { root.querySelectorAll('table').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent.trim()); if (h.length < 4 || t.matches('.heat')) return; t.classList.add('many'); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => { c.dataset.h = h[i] || ''; })); }); }
  function speak(n) { lang = n; store.set(D.langs[n]); document.documentElement.lang = D.langs[n]; document.documentElement.dir = /^(ar|he|fa|ur|yi|ps|ckb|dv)(-|$)/i.test(D.langs[n]) ? 'rtl' : 'ltr'; document.title = D.title[n]; hide(); const w = D.words[D.langs[n]]; all('[data-t]').forEach(x => { x.textContent = w[+x.dataset.t]; }); tongue.value = n; heads(document); }
  const root = document.documentElement, paint = k => { root.dataset.theme = k; all('[data-theme-to]').forEach(b => b.setAttribute('aria-pressed', b.dataset.themeTo === k)); };
  const tint = rows => { let n = 0; rows.forEach(x => { if (!x.hidden) x.classList.toggle('even', n++ % 2 === 1); }); };
  addEventListener('hashchange', show);
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) { if (!side.contains(e.target)) shut(); return; } if (b.dataset.themeTo) { paint(b.dataset.themeTo); document.querySelector('[data-theme-to][aria-pressed=false]').focus(); try { localStorage.setItem('report-theme', b.dataset.themeTo); } catch { /* private window */ } } else if (b.dataset.near) location.hash = parts[at() + +b.dataset.near].id; else if (b === menu) menu.setAttribute('aria-expanded', side.classList.toggle('on')); else if (b.matches('.shot')) { big.querySelector('div').replaceChildren(b.querySelector('img').cloneNode()); big.showModal(); } else if (big.contains(b)) big.close(); });
  // the bar of a phone takes the colour of the picture under it; a picture that is a whole screen already keeps its own bar
  for (const d of all('.device')) { const im = d.querySelector('.pic img'), go = () => { const w = im.naturalWidth, h = im.naturalHeight; if (d.matches('.phone') && h / w > 1.95) d.classList.add('full'); try { const c = document.createElement('canvas').getContext('2d'); c.canvas.width = c.canvas.height = 40; c.drawImage(im, 0, 0, 40, 40); const [r, g, b, a] = c.getImageData(20, 0, 1, 1).data; if (a > 250) { d.style.setProperty('--bar', `rgb(${r},${g},${b})`); d.style.setProperty('--bar-ink', r * .3 + g * .59 + b * .11 < 130 ? '#fff' : '#1b222b'); } } catch { /* a picture from another place cannot be read */ } }; if (im) im.complete && im.naturalWidth ? go() : im.addEventListener('load', go); }
  big.addEventListener('click', e => { if (e.target.tagName !== 'IMG') big.close(); });
  addEventListener('keydown', e => { if (e.target.closest('input,textarea,select') || big.open || e.ctrlKey || e.metaKey || e.altKey) return; const s = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (s && parts[at() + s]) location.hash = parts[at() + s].id; });
  // a word on every mark that is pointed at or reached with the keyboard
  const tip = document.getElementById('tip'); function hide() { tip.hidden = true; }
  const point = (x, X, Y) => { tip.textContent = D.words[D.langs[lang]][+x.dataset.tip]; tip.hidden = false; const b = tip.getBoundingClientRect(); tip.style.left = Math.max(8, Math.min(innerWidth - b.width - 8, X + 14)) + 'px'; tip.style.top = (Y + 18 + b.height > innerHeight ? Y - b.height - 12 : Y + 18) + 'px'; };
  addEventListener('pointermove', e => { const x = e.target.closest && e.target.closest('[data-tip]'); if (x) point(x, e.clientX, e.clientY); else hide(); });
  addEventListener('focusin', e => { const x = e.target.closest('[data-tip]'); if (x && x.matches(':focus-visible')) { const b = x.getBoundingClientRect(); point(x, b.left + b.width / 2, b.bottom - 8); } else hide(); }); main.addEventListener('scroll', hide);
  // the list of findings: level, place, search, open all, take away
  all('.filter').forEach(f => { const list = f.nextElementSibling, rows = [...list.children], chips = [...f.querySelectorAll('[data-level]')], area = f.querySelector('select'), find = f.querySelector('input'); let level = '';
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(r => { const on = (!level || r.dataset.level === level) && (!area || !area.value || r.dataset.area === area.value) && (!w || r.textContent.toLowerCase().includes(w)); r.hidden = !on; n += on; }); tint(rows); list.nextElementSibling.hidden = n > 0; };
    f.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if ('level' in b.dataset) { level = b.dataset.level; chips.forEach(c => c.setAttribute('aria-pressed', c === b)); sift(); } else if ('open' in b.dataset) { const some = rows.some(r => !r.hidden && !r.open); rows.forEach(r => { if (!r.hidden) r.open = some; }); } else if ('csv' in b.dataset) { const s = JSON.parse(f.parentNode.querySelector('.sheet').textContent)[lang], a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + s.map(r => r.map(c => '"' + c.replace(/^([=+@-])/, "'$1").replace(/"/g, '""') + '"').join(',')).join('\r\n')], {type: 'text/csv'})); a.download = 'findings.csv'; a.click(); } });
    tint(rows); find.addEventListener('input', sift); if (area) area.addEventListener('change', sift); });
  // tables: stripes that hold while somebody searches, order by a press on the head
  all('.data').forEach(d => { const body = d.querySelector('tbody'), rows = [...body.rows], heads = [...d.querySelectorAll('th')], find = d.querySelector('input'), many = d.querySelector('.find b'), picks = [...d.querySelectorAll('.find select')]; for (const s of picks) for (const o of s.options) if (o.value) o.keep = new Set(rows.filter(x => x.cells[+s.dataset.col].textContent.trim() === o.textContent.trim())); tint(rows); const value = (x, i) => { const s = x.cells[i].textContent.trim(), n = parseFloat(s.replace(/[\s\u2009]/g, '').replace(',', '.')); return /^[-+]?[\d.,\s\u2009]+\D{0,4}$/.test(s) && !isNaN(n) ? n : s; };
    heads.forEach((h, i) => h.firstChild.addEventListener('click', () => { const up = h.getAttribute('aria-sort') !== 'ascending'; heads.forEach(x => x.setAttribute('aria-sort', 'none')); h.setAttribute('aria-sort', up ? 'ascending' : 'descending'); rows.sort((a, b) => { const x = value(a, i), y = value(b, i); return (typeof x === 'number' && typeof y === 'number' ? x - y : String(x).localeCompare(String(y), D.langs[lang], {numeric: true})) * (up ? 1 : -1); }); body.append(...rows); tint(rows); }));
    const sift = () => { const w = find.value.trim().toLowerCase(); let n = 0; rows.forEach(x => { x.hidden = !!(w && !x.textContent.toLowerCase().includes(w)) || picks.some(s => s.value && !s.selectedOptions[0].keep.has(x)); n += !x.hidden; }); many.textContent = n; tint(rows); }; if (find) { find.addEventListener('input', sift); picks.forEach(s => s.addEventListener('change', sift)); } });
  let old = null; try { old = localStorage.getItem('report-theme'); } catch { /* private window */ } paint(old === 'dark' ? 'dark' : 'light');
  addEventListener('beforeprint', () => paint('light')); addEventListener('beforeprint', () => all('.finding').forEach(x => { x.open = true; }));
  const wish = D.langs.indexOf(store.get()); if (wish > 0) speak(wish); else heads(document); show();
}
"""


if __name__ == "__main__":
    sys.exit(main())
