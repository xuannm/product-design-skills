#!/usr/bin/env python3
"""Build a presentation website from a content file and a brand file: strategy, use cases with IDs, their analysis, working prototypes, video. Standard library only, no network.

  python presentation_site.py example folder                                 an invented example: site.json, brand.json, logo, prototype
  python presentation_site.py check folder/site.json                         gaps and faults (codes PWS-01 to PWS-10)
  python presentation_site.py build folder/site.json --out out-folder        index.html with its prototypes, pictures and videos beside it
  python presentation_site.py build folder/site.json --one-file page.html    everything in one file, to send

Every text is a string, or one string for each language: {"en": "...", "fr": "..."}. The first entry of "languages" is the original. The brand is a file of its own
(--brand FILE, else "brand" in the content file, else brand.json beside it), so the same content can go out under another name, and no brand stands in the script.
The form of both files stands in references/files.md. Exit code: 0 good, 1 findings (built all the same), 2 wrong call or unreadable file.
"""
import argparse, base64, html, json, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
UI = {"home": "Overview", "strategy": "Strategy", "use_cases": "Use cases", "prototype": "Prototype", "next": "What comes next", "present": "Present", "leave": "Leave", "language": "Language", "author": "Author", "date": "Date", "version": "Version",
      "problem": "The problem", "direction": "Our direction", "audience": "For whom", "not": "What we do not do", "principles": "Principles", "measures": "How we will know", "today": "Today", "target": "Target", "measured": "Measured by",
      "actor": "Who", "goal": "Goal", "priority": "Priority", "trigger": "Starts when", "before": "Must be true before", "success": "Done when", "insight": "What we know", "flow": "How it runs", "person": "Person", "system": "System",
      "otherwise": "When it goes another way", "decisions": "Decisions", "instead": "Instead of", "open": "Still open", "from_start": "From the start", "previous": "Back", "following": "Next", "step": "Step", "video": "Video", "transcript": "What the video shows",
      "basis_research": "from research", "basis_data": "from data", "basis_complaint": "from complaints", "basis_assumed": "assumed, to be checked", "sources": "Sources", "try": "Try it", "all": "All use cases", "menu": "Menu", "keys": "Arrow keys move on, Escape leaves"}
BASIS = ("research", "data", "complaint", "assumed")
KINDS = {"phone": (390, 780), "tablet": (820, 1100), "desktop": (1280, 800), "wide": (1280, 720)}
TYPES = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".mp4": "video/mp4", ".webm": "video/webm", ".woff2": "font/woff2", ".vtt": "text/vtt"}
BRAND = {"accent": "#2447d8", "ink": "#12151c", "paper": "#ffffff", "band": "#12151c", "on_band": "#ffffff"}
MARK = 'body::after{content:"XNM";content:"XNM" / "";position:fixed;right:6px;bottom:2px;z-index:40;font:9px/1 system-ui,sans-serif;letter-spacing:.1em;color:#6b7280;opacity:.28;pointer-events:none}'     # small mark of the library in the corner; "watermark": false in the file leaves it out


class Wrong(Exception):
    pass


def many(x):
    return [] if x in (None, "") else x if isinstance(x, list) else [x]


def load(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as e:
        raise Wrong("cannot read %s: %s" % (path, e))
    except json.JSONDecodeError as e:
        raise Wrong("%s is no valid JSON: %s" % (path, e))


def light(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return sum(k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for k, v in ((.2126, r), (.7152, g), (.0722, b)))


def contrast(a, b):
    x, y = sorted((light(a), light(b)), reverse=True)
    return (x + .05) / (y + .05)


class Site:
    def __init__(self, path, brand=None):
        self.dir = pathlib.Path(path).resolve().parent
        self.d = load(path)
        if not isinstance(self.d, dict) or not self.d.get("title"):
            raise Wrong('the content file needs "title"')
        self.langs = self.d.get("languages") or ["en"]
        if not isinstance(self.langs, list) or not all(isinstance(x, str) and re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", x) for x in self.langs):
            raise Wrong('"languages" is a list of codes such as ["vi", "en"]; the first one is the original')
        b = pathlib.Path(brand).resolve() if brand else self.dir / self.d.get("brand", "brand.json")
        self.brand_dir, self.b = b.parent, load(b) if b.exists() else {}
        if brand and not b.exists():
            raise Wrong("no brand file at %s" % b)
        self.colours = dict(BRAND, **self.b.get("colours", {}))
        for k, v in self.colours.items():
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
                raise Wrong('brand: colour "%s" must be written like #2447d8' % k)
        self.protos = {}
        for p in many(self.d.get("prototypes")):
            if not isinstance(p, dict) or not p.get("id") or not p.get("file"):
                raise Wrong('every prototype needs "id" and "file"')
            if p.get("kind", "phone") not in KINDS:
                raise Wrong('prototype "%s": kind is one of %s' % (p["id"], ", ".join(KINDS)))
            self.protos[p["id"]] = p
        self.cases = many(self.d.get("use_cases"))
        for i, u in enumerate(self.cases, 1):
            if not isinstance(u, dict) or not u.get("id") or not u.get("name"):
                raise Wrong('use case number %d needs "id" and "name"' % i)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", str(u["id"])):
                raise Wrong('use case "%s": an ID has letters, digits and hyphens' % u["id"])
        self.words, self.missing = {x: [] for x in self.langs}, []

    # texts: the page carries the original; the other languages lie in a list and are put in by script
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

    def t(self, x, tag="span", cls="", where=""):
        v = self.text(x, where)
        attr = ' class="%s"' % cls if cls else ""
        if len(set(v)) > 1:
            attr += ' data-t="%d"' % len(self.words[self.langs[0]])
            for k, lang in enumerate(self.langs):
                self.words[lang].append(v[k])
        return "<%s%s>%s</%s>" % (tag, attr, html.escape(v[0]), tag)

    def ui(self, key):
        mine = self.d.get("labels", {})
        return {x: mine.get(x, {}).get(key) or UI[key] for x in self.langs}

    def u(self, key, tag="span", cls=""):
        return self.t(self.ui(key), tag, cls)

    def names(self, kind):
        """Files of a prototype, one or one for each language."""
        f = kind["file"]
        return [str(f.get(x) or f[next(iter(f))]) for x in self.langs] if isinstance(f, dict) else [str(f)] * len(self.langs)


def findings(s):
    out, d = [], s.d
    say = lambda code, level, where, text: out.append({"code": code, "level": level, "where": str(where), "finding": text})
    seen = [u["id"] for u in s.cases]
    if not seen:
        say("PWS-01", "C", "use cases", "there is none")
    for x in sorted({i for i in seen if seen.count(i) > 1}):
        say("PWS-01", "C", x, "this ID is there twice")
    for u in s.cases:
        w, flow = u["id"], many(u.get("flow"))
        lacks = [k for k in ("actor", "goal", "trigger", "success") if not u.get(k)]
        if lacks:
            say("PWS-02", "M", w, "not said: " + ", ".join(lacks))
        if len(flow) < 2:
            say("PWS-02", "M", w, "the flow has fewer than two steps")
        if not many(u.get("otherwise")):
            say("PWS-03", "M", w, "nothing says what happens when it goes another way")
        for x in many(u.get("decisions")):
            if not x.get("why") or not x.get("instead"):
                say("PWS-04", "M", w, "a decision without its reason or without the alternative it beat")
        if not many(u.get("decisions")):
            say("PWS-04", "m", w, "no design decision is named; the page describes, it does not argue")
        if u.get("basis") not in BASIS:
            say("PWS-05", "M", w, "basis must say what the use case rests on: " + ", ".join(BASIS))
        demo = u.get("demo") or {}
        if not demo and not u.get("video") and not u.get("picture"):
            say("PWS-06", "M", w, "nothing to see: no prototype, video or picture")
        if demo and demo.get("prototype") not in s.protos:
            say("PWS-06", "C", w, 'prototype "%s" is not listed' % demo.get("prototype"))
        elif demo:
            texts = [f.read_text(encoding="utf-8", errors="replace") for f in (s.dir / n for n in s.names(s.protos[demo["prototype"]])) if f.is_file()]
            for go in [demo.get("go")] + [x.get("go") for x in flow]:
                if go and texts and not all(str(go).split(":")[0] in t for t in texts):
                    say("PWS-06", "M", w, 'the prototype knows no place "%s"' % go)
        for x in many(u.get("video")):
            if not x.get("transcript"):
                say("PWS-07", "M", w, "a video without words that say what it shows")
    for m in many(d.get("strategy", {}).get("measures")):
        if m.get("target") in (None, "") or not m.get("how"):
            say("PWS-02", "m", s.text(m.get("name"))[0], "a measure needs a target and how it is measured")
    if not d.get("strategy", {}).get("direction"):
        say("PWS-02", "M", "strategy", "no direction: the page shows features without the choice behind them")
    for n, p in s.protos.items():
        for f in sorted(set(s.names(p))):
            if not (s.dir / f).is_file():
                say("PWS-06", "C", "prototype " + n, "%s is not there" % f)
                continue
            t = (s.dir / f).read_text(encoding="utf-8", errors="replace")
            if re.search(r"""<(?:script|img|iframe|video|source)\b[^>]*\bsrc=["']https?:|<link\b[^>]*\bhref=["']https?:|url\(["']?https?:""", t):
                say("PWS-08", "M", "prototype " + n, "%s loads something from the network; the demo fails without it" % f)
    for f in media(s):
        if not f.is_file():
            say("PWS-06", "C", f.name, "the file is not there")
        elif f.suffix.lower() not in TYPES:
            say("PWS-06", "M", f.name, "this kind of file is not shown by every browser; use " + ", ".join(sorted(TYPES)))
    b = s.b
    for k in ("name", "logo", "copyright"):
        if not b.get(k):
            say("PWS-09", "M", "brand", '"%s" is missing; the page goes without it' % k)
    for k in ("author", "date", "version"):
        if not d.get(k):
            say("PWS-09", "M", "content", '"%s" is missing' % k)
    for x, y, why in (("accent", "paper", "buttons and marks"), ("ink", "paper", "text"), ("on_band", "band", "text on the band")):
        c = contrast(s.colours[x], s.colours[y])
        if c < 4.5:
            say("PWS-10", "C" if c < 3 else "M", "brand", "%s %s on %s: contrast %.1f to 1, below 4.5 (%s)" % (x, s.colours[x], s.colours[y], c, why))
    if len(s.langs) > 1:
        for x in s.langs:
            if x != "en" and len([k for k in UI if not d.get("labels", {}).get(x, {}).get(k)]):
                say("PWS-05", "m", "labels", "%s: still in English: %s" % (x, ", ".join(k for k in UI if not d.get("labels", {}).get(x, {}).get(k))))
    page(s, lambda f: "", {})
    for lang, where in s.missing:
        say("PWS-05", "M", where or "text", "no text in '%s'" % lang)
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


def media(s):
    """Pictures, videos and captions the content names, and logo and fonts of the brand."""
    d, out = s.d, []
    for x in [d.get("hero") or {}] + s.cases:
        out += [s.dir / x["picture"]["file"]] if x.get("picture") else []
        for v in many(x.get("video")):
            out += [s.dir / v[k] for k in ("file", "poster", "captions") if v.get(k)]
    out += [s.brand_dir / s.b[k] for k in ("logo", "logo_on_band") if s.b.get(k)]
    return out + [s.brand_dir / f["file"] for f in many(s.b.get("font_files"))]


def page(s, src, frames):
    """The whole page. src(file) gives the address of a file, frames {prototype: [address or text for each language]}."""
    d, b, t, u = s.d, s.b, s.t, s.u
    s.words = {x: [] for x in s.langs}
    e = lambda x: html.escape(str(x), quote=True)
    st = d.get("strategy", {})
    logo = lambda k: '<img class="logo" src="%s" alt="%s">' % (e(src(s.brand_dir / b[k])), e(b.get("name", ""))) if b.get(k) else '<b class="logo">%s</b>' % e(b.get("name", ""))
    alt = lambda x: e(s.text(x)[0])

    def stage(ref, go="", cls=""):
        p = s.protos[ref]
        w, h = p.get("size") or KINDS[p.get("kind", "phone")]
        return '<div class="stage %s %s" data-p="%s" data-go="%s" data-w="%d" data-h="%d" data-title="%s"></div>' % (p.get("kind", "phone"), cls, e(ref), e(go or ""), w, h, alt(p.get("name", ref)))

    def film(v):
        cap = '<track kind="captions" src="%s" srclang="%s" default>' % (e(src(s.dir / v["captions"])), s.langs[0]) if v.get("captions") else ""
        return '<figure class="film"><video controls playsinline preload="metadata"%s src="%s">%s</video><figcaption>%s%s</figcaption></figure>' % (
            ' poster="%s"' % e(src(s.dir / v["poster"])) if v.get("poster") else "", e(src(s.dir / v["file"])), cap, t(v.get("name", ""), "b"), "<details><summary>%s</summary>%s</details>" % (u("transcript"), t(v["transcript"], "p")) if v.get("transcript") else "")

    def show(x):
        if x.get("demo", {}).get("prototype") in s.protos:
            return stage(x["demo"]["prototype"], x["demo"].get("go", ""))
        if x.get("video"):
            return "".join(film(v) for v in many(x["video"]))
        return '<figure class="film"><img src="%s" alt="%s"></figure>' % (e(src(s.dir / x["picture"]["file"])), alt(x["picture"].get("alt", ""))) if x.get("picture") else ""

    o, views = [], [("home", s.ui("home"))]
    facts = "".join("<div>%s%s</div>" % (u(k, "dt"), t(d[k], "dd")) for k in ("author", "date", "version") if d.get(k))
    nav = [("strategy", "strategy")] * bool(st) + [("use-cases", "use_cases")] * bool(s.cases) + [("prototype", "prototype")] * bool(s.protos) + [("next", "next")] * bool(d.get("next"))
    hero = show(d.get("hero") or {})
    o.append('<section class="view home" id="home"><div class="band"><div class="in%s"><div class="lead">%s%s%s<p class="go">%s%s</p><dl class="facts">%s</dl></div>%s</div></div>' % (
        " two" if hero else "", t(d["title"], "h1", where="title"), t(d.get("promise", ""), "p", "promise", "promise"), t(d["status"], "p", "status", "status") if d.get("status") else "",
        '<a class="btn" href="#use-cases">%s</a>' % u("use_cases") if s.cases else "", '<a class="btn line" href="#prototype">%s</a>' % u("try") if s.protos else "", facts, hero))
    if st.get("direction"):
        o.append('<div class="in say">%s%s</div>' % (t(st["direction"], "p", "big", "direction"), t(st.get("audience", ""), "p", "soft", "audience")))
    o.append("</section>")
    if st:
        views.append(("strategy", s.ui("strategy")))
        o.append('<section class="view" id="strategy"><div class="in">%s<div class="turn"><div>%s%s</div><div class="to">%s%s</div></div>' % (u("strategy", "h2"), u("problem", "h3"), t(st.get("problem", ""), "p", where="problem"), u("direction", "h3"), t(st.get("direction", ""), "p", where="direction")))
        if st.get("principles"):
            o.append('%s<div class="rules">%s</div>' % (u("principles", "h3"), "".join("<div>%s%s</div>" % (t(x["title"], "b", where="principle"), t(x.get("text", ""), "p", where="principle")) for x in st["principles"])))
        rows = []
        for m in many(st.get("measures")):
            now, aim, top = m.get("today"), m.get("target"), max([x for x in (m.get("today"), m.get("target"), m.get("scale")) if isinstance(x, (int, float))] or [0])
            bar = lambda v, c, k: '<div class="bar %s"><span>%s</span><i style="width:%.1f%%"></i><b>%s</b></div>' % (c, u(k), 100 * v / top * .68, e("{:g}".format(v)) + e(m.get("unit", ""))) if isinstance(v, (int, float)) and top else '<div class="bar %s"><span>%s</span>%s</div>' % (c, u(k), t(v if v not in (None, "") else "?", "b", where="measure"))
            rows.append('<div class="measure">%s%s%s<p class="soft">%s: %s</p></div>' % (t(m["name"], "h4", where="measure"), bar(now, "now", "today"), bar(aim, "aim", "target"), u("measured"), t(m.get("how", ""), where="measure")))
        if rows:
            o.append('%s<div class="measures">%s</div>' % (u("measures", "h3"), "".join(rows)))
        if st.get("not"):
            o.append('<div class="nots">%s<ul>%s</ul></div>' % (u("not", "h3"), "".join(t(x, "li", where="not") for x in many(st["not"]))))
        o.append("</div></section>")
    if s.cases:
        views.append(("use-cases", s.ui("use_cases")))
        o.append('<section class="view" id="use-cases"><div class="in">%s<ol class="cases">%s</ol></div></section>' % (u("use_cases", "h2"), "".join('<li><a href="#%s"><code>%s</code><div>%s%s</div>%s%s</a></li>' % (
            e(c["id"].lower()), e(c["id"]), t(c["name"], "b", where=c["id"]), t(c.get("goal", ""), "p", where=c["id"]), t(c.get("actor", ""), "span", "who", c["id"]), t(c.get("priority", ""), "span", "prio", c["id"])) for c in s.cases)))
    for i, c in enumerate(s.cases):
        w = c["id"]
        views.append((w.lower(), {x: w + "  " + s.text(c["name"])[k] for k, x in enumerate(s.langs)}))
        seen = show(c)
        kind = s.protos[c["demo"]["prototype"]].get("kind", "phone") if c.get("demo", {}).get("prototype") in s.protos else "film-side"
        top = '<header><a class="back" href="#use-cases">%s</a><p><code>%s</code>%s</p>%s%s</header>' % (u("all"), e(w), t(c.get("priority", ""), "span", "prio", w), t(c["name"], "h2", where=w), t(c.get("goal", ""), "p", "promise", w))
        beside = seen and kind in ("phone", "tablet")                                # a tall prototype begins at the top of the page
        o.append('<section class="view case" id="%s"><div class="in">%s<div class="%s"><div class="how">%s' % (e(w.lower()), "" if beside else top, "pair " + kind if seen else "alone", top if beside else ""))
        o.append('<dl class="brief">%s</dl>%s<ol class="flow">' % ("".join("<div>%s%s</div>" % (u(k, "dt"), t(c[k], "dd", where=w)) for k in ("actor", "trigger", "before", "success") if c.get(k)), u("flow", "h3")))
        for n, x in enumerate(many(c.get("flow")), 1):
            turns = "".join('<p class="turnoff"><b>%d%s</b> %s <span>%s</span></p>' % (n, "abcdef"[j % 6], t(y.get("when", ""), "em", where=w), t(y.get("then", ""), where=w)) for j, y in enumerate([y for y in many(c.get("otherwise")) if y.get("at") == n]))
            body = '<i>%d</i><span class="by">%s</span>%s' % (n, u("system" if x.get("by") == "system" else "person"), t(x.get("text", ""), "span", "do", w))
            o.append('<li class="%s">%s%s</li>' % ("system" if x.get("by") == "system" else "person", '<button data-step="%s">%s</button>' % (e(x["go"]), body) if x.get("go") else '<div class="st">%s</div>' % body, turns))
        o.append("</ol></div>%s</div>" % ('<div class="see">%s</div>' % seen if seen else ""))
        if c.get("demo") and c.get("video"):
            o.append('<div class="films">%s%s</div>' % (u("video", "h3"), "".join(film(v) for v in many(c["video"]))))
        o.append('<div class="why">')
        rest = [y for y in many(c.get("otherwise")) if not isinstance(y.get("at"), int) or not 1 <= y["at"] <= len(many(c.get("flow")))]
        if c.get("insight"):
            o.append('<div class="know">%s%s%s</div>' % (u("insight", "h3"), t(c["insight"], "p", where=w), u("basis_" + c["basis"], "span", "tag " + c["basis"]) if c.get("basis") in BASIS else ""))
        if rest:
            o.append("<div>%s%s</div>" % (u("otherwise", "h3"), "".join("<p>%s<br>%s</p>" % (t(y.get("when", ""), "b", where=w), t(y.get("then", ""), where=w)) for y in rest)))
        if c.get("decisions"):
            o.append('<div class="wide">%s<div class="decide">%s</div></div>' % (u("decisions", "h3"), "".join('<div>%s%s<p class="soft">%s: %s</p></div>' % (t(x["choice"], "b", where=w), t(x.get("why", ""), "p", where=w), u("instead"), t(x.get("instead", ""), where=w)) for x in many(c["decisions"]))))
        if c.get("measures"):
            o.append("<div>%s<ul>%s</ul></div>" % (u("measures", "h3"), "".join(t(x, "li", where=w) for x in many(c["measures"]))))
        if c.get("open"):
            o.append("<div>%s<ul>%s</ul></div>" % (u("open", "h3"), "".join(t(x, "li", where=w) for x in many(c["open"]))))
        near = lambda k, key: '<a class="btn line" href="#%s">%s: %s</a>' % (e(s.cases[k]["id"].lower()), u(key), e(s.cases[k]["id"])) if 0 <= k < len(s.cases) else "<span></span>"
        o.append('</div><p class="near">%s%s</p></div></section>' % (near(i - 1, "previous"), near(i + 1, "following")))
    if s.protos:
        views.append(("prototype", s.ui("prototype")))
        o.append('<section class="view" id="prototype"><div class="in">%s' % u("prototype", "h2"))
        for n, p in s.protos.items():
            starts = "".join('<button data-start="%s">%s</button>' % (e(c["demo"].get("go") or next((x["go"] for x in many(c.get("flow")) if x.get("go")), "")), '<code>%s</code> %s' % (e(c["id"]), t(c["name"], where=c["id"]))) for c in s.cases if c.get("demo", {}).get("prototype") == n)
            o.append('<div class="proto %s"><div>%s%s<div class="starts">%s</div></div>%s</div>' % (p.get("kind", "phone"), t(p.get("name", n), "h3", where=n), t(p.get("note", ""), "p", "soft", n), starts, stage(n, "", "full")))
        o.append("</div></section>")
    if d.get("next"):
        views.append(("next", s.ui("next")))
        o.append('<section class="view" id="next"><div class="in">%s<ol class="lane">%s</ol>%s</div></section>' % (u("next", "h2"), "".join("<li>%s%s%s</li>" % (t(x.get("when", ""), "span", "when", "next"), t(x["what"], "b", where="next"), t(x.get("result", ""), "p", where="next")) for x in d["next"]),
                 '<div class="nots">%s<ul>%s</ul></div>' % (u("sources", "h3"), "".join(t(x, "li") for x in many(d["sources"]))) if d.get("sources") else ""))
    links = "".join('<a href="#%s">%s</a>' % (a, u(k)) for a, k in nav)
    langs = '<div class="langs" role="group" aria-label="%s">%s</div>' % (UI["language"], "".join('<button data-lang="%s" lang="%s" aria-pressed="%s">%s</button>' % (x, x, "true" if x == s.langs[0] else "false", x.upper()) for x in s.langs)) if len(s.langs) > 1 else ""
    top = '<header class="top"><div class="in"><a class="home-link" href="#home" aria-label="%s">%s</a><nav>%s</nav>%s<button class="present">%s</button></div></header>' % (e(b.get("name") or UI["home"]), logo("logo"), links, langs, u("present"))
    foot = '<footer><div class="in"><div>%s<p>%s</p></div><p>%s</p><dl class="facts">%s</dl></div></footer>' % (logo("logo_on_band" if b.get("logo_on_band") else "logo") if b.get("logo_on_band") or not b.get("logo") else '<span class="chip">%s</span>' % logo("logo"), t(b.get("copyright", "")), t(b.get("notice", "")), facts)
    bar = '<div class="bar-present"><button class="prev" aria-label="%s">‹</button><span class="where"></span><button class="fwd" aria-label="%s">›</button>%s<button class="stop">%s</button></div>' % (UI["previous"], UI["following"], langs, u("leave"))
    face = "".join('@font-face{font-family:"%s";src:url("%s") format("woff2");font-weight:%s;font-display:swap}' % (e(f.get("family", b.get("font", "Brand"))), src(s.brand_dir / f["file"]), e(f.get("weight", "100 900"))) for f in many(b.get("font_files")))
    look = face + ":root{" + "".join("--%s:%s;" % (k.replace("_", "-"), v) for k, v in s.colours.items()) + "--font:%s;--radius:%dpx}" % (('"%s",' % re.sub(r'["<>;{}]', "", b["font"]) if b.get("font") else "") + 'system-ui,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif', int(b.get("radius", 14)))
    safe = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
    data = {"langs": s.langs, "words": s.words, "views": [[a, [n[x] for x in s.langs]] for a, n in views], "frames": frames, "title": s.text(d["title"]), "step": [s.ui("step")[x] for x in s.langs]}
    return '<!DOCTYPE html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><meta name="description" content="%s"><meta name="author" content="%s"><style>%s\n%s</style></head><body>\n%s<main>\n%s\n</main>%s%s\n<script type="application/json" id="data">%s</script>\n<script>%s</script></body></html>\n' % (
        s.langs[0], alt(d["title"]), alt(d.get("promise", "")), alt(d.get("author", "")), look, (HERE / "site.css").read_text(encoding="utf-8") + (MARK if d.get("watermark", True) else ""), top, "\n".join(o), foot, bar, safe(data), (HERE / "site.js").read_text(encoding="utf-8"))


def build(s, folder=None, one=None):
    if one:
        def src(f):
            f = pathlib.Path(f)
            return "data:%s;base64,%s" % (TYPES.get(f.suffix.lower(), "application/octet-stream"), base64.b64encode(f.read_bytes()).decode()) if f.is_file() else ""
        frames = {n: {"text": list(dict.fromkeys(s.names(p)))} for n, p in s.protos.items()}
        for n, x in frames.items():
            files = x["text"]
            frames[n] = {"which": [files.index(f) for f in s.names(s.protos[n])], "text": [(s.dir / f).read_text(encoding="utf-8") if (s.dir / f).is_file() else "" for f in files]}
        pathlib.Path(one).write_text(page(s, src, frames), encoding="utf-8")
        return pathlib.Path(one)
    out = pathlib.Path(folder)
    if out.resolve() in (s.dir, s.brand_dir):
        raise Wrong("give another folder than the one with the content")
    out.mkdir(parents=True, exist_ok=True)
    taken = {}

    def put(f, sub):
        f = pathlib.Path(f).resolve()
        if not f.is_file():
            return ""
        if f not in taken:
            name = f.name
            while "%s/%s" % (sub, name) in taken.values():
                name = "x-" + name
            (out / sub).mkdir(exist_ok=True)
            shutil.copyfile(f, out / sub / name)
            taken[f] = "%s/%s" % (sub, name)
        return taken[f]
    frames = {n: {"file": [put(s.dir / f, "prototypes") for f in s.names(p)]} for n, p in s.protos.items()}
    (out / "index.html").write_text(page(s, lambda f: put(f, "media"), frames), encoding="utf-8")
    return out / "index.html"


def main():
    for x in (sys.stdout, sys.stderr):
        x.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("path")
    ap.add_argument("--brand")
    ap.add_argument("--out")
    ap.add_argument("--one-file")
    a = ap.parse_args()
    try:
        if a.job == "example":
            if pathlib.Path(a.path).exists():
                raise Wrong("%s is there already; nothing is replaced" % a.path)
            shutil.copytree(HERE / "example", a.path)
            print("Wrote %s" % a.path)
            return 0
        s = Site(a.path, a.brand)
        found = findings(s)
        for x in found:
            print("%s  %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        print("%d use cases, %d prototypes, languages %s: %s" % (len(s.cases), len(s.protos), ", ".join(s.langs), "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            if not a.out and not a.one_file:
                raise Wrong("say where to: --out FOLDER or --one-file FILE")
            made = build(s, a.out, a.one_file)
            print("Wrote %s (%.1f MB)" % (made, made.stat().st_size / 1e6))
        return 1 if found else 0
    except (Wrong, OSError, KeyError, TypeError, AttributeError) as x:
        print("Stopped: %s" % (x if isinstance(x, (Wrong, OSError)) else "the content file does not have the expected form (%s: %s); see references/files.md" % (type(x).__name__, x)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
