#!/usr/bin/env python3
"""Check a token file, compare two states of it, count the values a product really uses, and write what design and code need.

  python token_tool.py check tokens.json [--pages a.html b.css ...] [--json report.json]
  python token_tool.py inventory a.html b.css ... [--tokens tokens.json]
  python token_tool.py diff old.json new.json [--pages a.html ...]
  python token_tool.py export tokens.json --to css|js|flat|figma [--out file]

The file is JSON in the form of the Design Tokens Community Group (format 2025.10, and the older short forms "#0066ff" and "16px"): groups, `$value`, `$type`, `$description`, references
"{semantic.color.text.default}". Three groups at the top are the tiers: primitive, semantic, component. Another file can say
which of its groups is which: --tier primitive=core,base --tier semantic=alias.
At the root, `$extensions` may hold  "xnm.modes": {"theme": ["light", "dark"], "density": ["comfortable", "compact"]}  (the first
is the default) and  "xnm.pairs": [{"text": "semantic.color.text.default", "on": "semantic.color.surface.page", "min": 4.5}].
A token holds its other values in `$extensions`: {"xnm.modes": {"dark": "{primitive.color.grey.100}"}}. A colour that is meant
to stay the same in every theme says {"xnm.same": true}.

Read of 2025.10: $value, $type (also from the group), $root, $deprecated, aliases in braces, colours in srgb. Not followed, and said so as TKN-13: $ref, $extends,
resolver files. Colours in other spaces are kept and called not checked. Files in another form, and code beside design: token_bridge.py.
CSS: a mode is a mark on any element, <html data-theme="dark"> or <section data-theme="dark" data-brand="b">. Areas may lie in each other in any order and depth, and
the first mode has its mark too (data-theme="light"), for a light area in a dark page. Names that begin with --_ are switches of the file: use none of them in a component.
It reads and writes files here and talks to no design tool: a plan for Figma is a file, not a change in Figma.
Exit code: 0 nothing failed, 1 something failed, 2 wrong call or file.
"""
import argparse, collections, json, pathlib, re, sys

REF = re.compile(r"^\{([^{}]+)\}$")
PART = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOOKS = {"red", "blue", "green", "yellow", "orange", "purple", "pink", "grey", "gray", "black", "white", "brown", "teal", "light", "dark", "bold", "big", "small"}
TIERS = ("primitive", "semantic", "component")
NAMED = {"white": "#ffffff", "black": "#000000", "transparent": "#00000000"}


def colour(value):
    """(r, g, b, a) or None when this script cannot read the notation."""
    if isinstance(value, dict):      # the form of 2025.10: {"colorSpace": "srgb", "components": [0, 0.4, 1], "alpha": 1, "hex": "#0066ff"}
        c = value.get("components")
        if value.get("colorSpace") != "srgb" or not isinstance(c, list) or len(c) != 3 or not all(isinstance(x, (int, float)) and 0 <= x <= 1 for x in c):
            return None
        return tuple(round(x * 255) for x in c) + (float(value.get("alpha", 1)),)
    v = NAMED.get(str(value).strip().lower(), str(value).strip())
    m = re.fullmatch(r"#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", v)
    if m:
        h = m.group(1)
        h = "".join(c * 2 for c in h) if len(h) < 5 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (int(h[6:8], 16) / 255 if len(h) == 8 else 1.0,)
    m = re.fullmatch(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)(?:[\s,/]+([\d.]+%?))?\s*\)", v)
    if m:
        a = m.group(4)
        return tuple(int(m.group(i)) for i in (1, 2, 3)) + (1.0 if a is None else float(a[:-1]) / 100 if a.endswith("%") else float(a),)
    return None


def contrast(text, ground):
    if text[3] < 1:
        text = tuple(text[i] * text[3] + ground[i] * (1 - text[3]) for i in range(3)) + (1.0,)
    def light(c):
        x = [v / 255 for v in c[:3]]
        x = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in x]
        return 0.2126 * x[0] + 0.7152 * x[1] + 0.0722 * x[2]
    a, b = sorted((light(text), light(ground)), reverse=True)
    return (a + 0.05) / (b + 0.05)


class Tokens:
    def __init__(self, path, tiers=()):
        def once(pairs):
            keys = [k for k, _ in pairs]
            twice = sorted({k for k in keys if keys.count(k) > 1})
            self.twice += twice
            return dict(pairs)
        self.twice, self.all, self.tier, self.left = [], {}, {}, []
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"), object_pairs_hook=once)
        if not isinstance(data, dict):
            raise ValueError("%s: the file does not hold an object" % path)
        ext = data.get("$extensions") or {}
        self.modes, self.pairs = ext.get("xnm.modes") or {}, ext.get("xnm.pairs") or []
        groups = {t: [t] for t in TIERS}
        for entry in tiers:
            name, _, values = entry.partition("=")
            if name not in groups or not values:
                raise ValueError("--tier %s: write primitive=, semantic= or component= and the group" % entry)
            groups[name] = values.split(",")
        for t, names in groups.items():
            for g in names:
                self.tier[g] = t
        self.walk(data, [], None)

    def walk(self, node, path, kind, old=None):
        kind, old = node.get("$type", kind), node.get("$deprecated", old)
        for k in ("$ref", "$extends"):
            if k in node:
                self.left.append((".".join(path) or "file", k))
        if "$value" in node:
            self.all[".".join(path)] = dict(node, **({"$type": kind} if kind else {}), **({"$deprecated": old} if old else {}))
            if "$ref" in json.dumps(node["$value"]):
                self.left.append((".".join(path), "$ref"))
            return
        for k, v in node.items():
            if (not k.startswith("$") or k == "$root") and isinstance(v, dict):
                self.walk(v, path + [k], kind, old)

    def tier_of(self, name):
        return self.tier.get(name.split(".")[0], "")

    def own(self, name, mode=None):
        t = self.all[name]
        other = (t.get("$extensions") or {}).get("xnm.modes") or {}
        return other.get(mode, t["$value"]) if mode else t["$value"]

    def dims(self, name):
        """The dimensions in which this token itself holds other values."""
        own = set((self.all[name].get("$extensions") or {}).get("xnm.modes") or {})
        return {d for d, ms in self.modes.items() if own & set(ms)}

    def chain(self, name, mode=None):
        """Names passed on the way to the raw value, and that value; raises LookupError with the reason."""
        seen = [name]
        value = self.own(name, mode)
        while isinstance(value, str) and REF.match(value):
            nxt = REF.match(value).group(1)
            if nxt in seen:
                raise LookupError("circle: " + " > ".join(seen + [nxt]))
            if nxt not in self.all:
                raise LookupError("%s points to {%s}, which does not exist" % (seen[-1], nxt))
            seen.append(nxt)
            value = self.own(nxt, mode)
        return seen, value

    def every_mode(self):
        return [None] + [m for ms in self.modes.values() for m in ms[1:]]


def inner_refs(value):
    if isinstance(value, dict):
        return [r for v in value.values() for r in inner_refs(v)]
    if isinstance(value, list):
        return [r for v in value for r in inner_refs(v)]
    m = REF.match(value) if isinstance(value, str) else None
    return [m.group(1)] if m else []


def reached(t):
    """{token: the dimensions that change it, itself or through what it points to in any mode}. A circle is caught by check before."""
    got = {}
    def of(n):
        if n not in got:
            got[n] = set(t.dims(n))
            other = (t.all[n].get("$extensions") or {}).get("xnm.modes") or {}
            for r in inner_refs([t.all[n]["$value"], *other.values()]):
                got[n] |= of(r) if r in t.all else set()
        return got[n]
    return {n: of(n) for n in t.all}


def css_blocks(t, order, lines):
    """[(selector, lines)]. A property with var() is worked out where it is declared and inherited as a result, so what depends on a mode is declared again at each mark.

    Changed by nothing: :root. Changed in one dimension and by nothing else: one block for each mode, the first one together with :root.
    Follows others: once, at every mark of the dimensions that reach it. Changes itself and follows another dimension: there too, with a switch for each mode, because
    an element that is marked for the brand only has to know the nearest theme, and no selector can say "nearest". A switch that is `initial` lets the fallback of its
    var() through, one that is empty gives nothing."""
    dims = reached(t)
    itself = {n: next((d for d in t.modes if d in t.dims(n)), None) for n in order}
    crossed = [n for n in order if itself[n] and len(dims[n]) > 1]
    pairs = lambda n, m=None: [l[:-1].split(": ", 1) for l in lines(n, t.own(n, m))]
    switch = lambda d, m: "--_" + re.sub(r"[^\w-]", "-", "%s-%s" % (d, m))
    first, rest, follow = [(":root", [l for n in order if not dims[n] for l in lines(n, t.own(n))])], [], {}
    for d, ms in t.modes.items():
        plain, needs = [n for n in order if itself[n] == d and n not in crossed], any(itself[n] == d for n in crossed)
        for i, m in enumerate(ms):
            part = ["%s: %s;" % (switch(d, x), "initial" if x == m else "") for x in ms] if needs else []
            part += [l for n in plain for l in lines(n, t.own(n, m if i else None))]
            (rest if i else first).append(((":root, " if not i else "") + '[data-%s="%s"]' % (d, m), part))
    for n in order:
        if not dims[n] or itself[n] and n not in crossed:
            continue
        if n in crossed:
            ms = t.modes[itself[n]]
            ways = [dict(pairs(n, m if i else None)) for i, m in enumerate(ms)]
            part = ["%s: %s;" % (p, " ".join("var(%s, %s)" % (switch(itself[n], m), w.get(p, ways[0].get(p, "initial"))) for m, w in zip(ms, ways))) for p in dict.fromkeys(p for w in ways for p in w)]
        else:
            part = lines(n, t.own(n))
        follow.setdefault(", ".join([":root"] + ["[data-%s]" % d for d in t.modes if d in dims[n]]), []).extend(part)
    return [b for b in first + rest + list(follow.items()) if b[1]]


def css_name(name, tiers):
    p = name.split(".")
    return "--" + "-".join(x for x in (p[1:] if p[0] in tiers else p) if x != "$root")


SIZE_PROPS = r"font-size|border-radius|gap|row-gap|column-gap|padding(?:-\w+)*|margin(?:-\w+)*"


def css_of(path):
    """(line, property, value) of the declarations of a CSS or HTML file; definitions of custom properties are left out."""
    text = pathlib.Path(path).read_text(encoding="utf-8")
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    if str(path).lower().endswith((".html", ".htm")):
        keep = [m.span(1) for m in re.finditer(r"(?is)<style[^>]*>(.*?)</style>", text)] + [m.span(1) for m in re.finditer(r'(?is)\sstyle="([^"]*)"', text)]
        out = [c if c == "\n" else " " for c in text]
        for a, b in keep:
            out[a:b] = text[a:b]
            if b < len(out) and out[b] == " ":
                out[b] = ";"
        text = "".join(out)
    text = re.sub(r"(?s)/\*.*?\*/", blank, text)
    for m in re.finditer(r"(?<![\w-])(--)?([a-zA-Z][a-zA-Z-]*)\s*:\s*([^;{}]+)(?=[;}])", text):
        if not m.group(1):
            yield text.count("\n", 0, m.start(2)) + 1, m.group(2).lower(), m.group(3).strip()


RAW_COLOUR = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgb|hsl|oklch|oklab)a?\([^)]*\)")


def raw_values(prop, value):
    bare = re.sub(r"var\([^()]*(?:\([^()]*\)[^()]*)*\)", " ", value)
    for m in RAW_COLOUR.finditer(bare):
        yield "color", m.group(0).lower()
    if re.fullmatch(SIZE_PROPS, prop):
        for m in re.finditer(r"(?<![\w.#-])-?(\d*\.?\d+)(px|rem|em)\b", bare):
            if float(m.group(1)):
                yield ("font-size" if prop == "font-size" else "radius" if prop == "border-radius" else "space"), m.group(1) + m.group(2)


def as_px(value):
    if isinstance(value, dict) and "value" in value:
        value = "%s%s" % (value["value"], value.get("unit", "px"))
    m = re.fullmatch(r"(-?\d*\.?\d+)(px|rem)?", str(value).strip())
    return None if not m else float(m.group(1)) * (16 if m.group(2) == "rem" else 1)


def wrong_form(kind, value):
    """What is certainly no value of this type. Older forms that tools still write, such as "16px" or "#0066ff", are let through."""
    if isinstance(value, str) and REF.match(value):
        return ""
    if kind == "dimension" and as_px(value) is None and not (isinstance(value, dict) and inner_refs(value)):
        return "is a dimension and holds %s: a number with px or rem is wanted" % json.dumps(value)
    if kind == "color" and not isinstance(value, (str, dict)):
        return "is a color and holds %s" % json.dumps(value)
    if kind == "number" and (isinstance(value, bool) or not isinstance(value, (int, float))):
        return "is a number and holds %s" % json.dumps(value)
    if kind == "duration" and not re.fullmatch(r"\d*\.?\d+(ms|s)", "%s%s" % (value.get("value"), value.get("unit")) if isinstance(value, dict) else str(value)):
        return "is a duration and holds %s: a number with ms or s is wanted" % json.dumps(value)
    if kind == "cubicBezier" and not (isinstance(value, list) and len(value) == 4 and all(isinstance(x, (int, float)) for x in value) and 0 <= value[0] <= 1 and 0 <= value[2] <= 1):
        return "is a cubicBezier and holds %s: four numbers, the first and third from 0 to 1" % json.dumps(value)
    return ""


def check(t, pages=()):
    found = []
    def say(code, level, where, text):
        found.append({"code": code, "level": level, "where": where, "text": text})
    for k in t.twice:
        say("TKN-01", "fail", k, "the key stands twice in one group; only the last one counts")
    for where, what in t.left:
        say("TKN-13", "fail", where, "uses %s, which this script does not follow: what hangs on it was neither checked nor written. Resolve it first with a tool that can" % what)
    if not t.all:
        say("TKN-01", "fail", "file", "no token: nothing holds a $value")
    known = {m for ms in t.modes.values() for m in ms}
    seen_css = {}
    values = {}
    for name, tok in t.all.items():
        tier, parts = t.tier_of(name), name.split(".")
        if not tier:
            say("TKN-02", "fail", name, "belongs to no tier: put it into primitive, semantic or component, or use --tier")
        if [p for p in parts if not PART.match(p) and p != "$root"]:
            say("TKN-03", "fail", name, "name: small letters, figures and hyphens only")
        if tier == "semantic" and LOOKS & {w for p in parts[1:] for w in p.split("-")}:
            say("TKN-03", "fail", name, "a semantic name says what it is for, not how it looks: " + ", ".join(sorted(LOOKS & {w for p in parts[1:] for w in p.split("-")})))
        c = css_name(name, t.tier)
        if c in seen_css:
            say("TKN-03", "fail", name, "has the same name in code as %s: %s" % (seen_css[c], c))
        seen_css.setdefault(c, name)
        own = (tok.get("$extensions") or {}).get("xnm.modes") or {}
        for m in own:
            if m not in known:
                say("TKN-05", "fail", name, "has a value for the mode %s, which the file does not declare" % m)
        if len(t.dims(name)) > 1:
            say("TKN-05", "fail", name, "changes in more than one dimension (%s): split it, or the combinations multiply" % ", ".join(sorted(t.dims(name))))
        if not tok.get("$type"):
            say("TKN-07", "fail", name, "has no $type")
        for value in [tok["$value"]] + list(own.values()):
            odd = wrong_form(tok.get("$type"), value)
            if odd:
                say("TKN-07", "fail", name, odd)
            refs = inner_refs(value)
            for r in refs:
                if r not in t.all:
                    say("TKN-04", "fail", name, "points to {%s}, which does not exist" % r)
                    continue
                to = t.tier_of(r)
                if t.all[r].get("$deprecated") and not tok.get("$deprecated"):
                    say("TKN-14", "warn", name, "points to %s, which is marked as deprecated%s" % (r, ": " + t.all[r]["$deprecated"] if isinstance(t.all[r]["$deprecated"], str) else ""))
                if tier == "component" and to == "primitive":
                    say("TKN-06", "fail", name, "goes past the semantic tier to {%s}" % r)
                if tier == "primitive" or tier == "semantic" and to == "component":
                    say("TKN-06", "fail", name, "points %s to {%s}" % ("from the lowest tier" if tier == "primitive" else "up", r))
                if isinstance(value, str) and t.all[r].get("$type") and tok.get("$type") and t.all[r]["$type"] != tok["$type"]:
                    say("TKN-07", "fail", name, "is %s and points to %s, which is %s" % (tok["$type"], r, t.all[r]["$type"]))
            if not refs and tier in ("semantic", "component") and tok.get("$type") in ("color", "dimension"):
                say("TKN-06", "warn", name, "holds a raw value (%s): give the value a primitive, or say why not" % json.dumps(value))
        if tier == "semantic" and not tok.get("$description"):
            say("TKN-08", "warn", name, "has no description of what it is for")
        for mode in t.every_mode():
            try:
                chain, raw = t.chain(name, mode)
                values[name, mode] = raw
                if tok.get("$type") == "color" and not colour(raw):
                    say("TKN-07", "warn", name, "colour not read by this script: %s. Contrast is not checked" % json.dumps(raw))
            except LookupError as x:
                if str(x).startswith("circle"):
                    say("TKN-04", "fail", name, str(x))
    themes = t.modes.get("theme", [])
    for mode in themes[1:]:
        for name, tok in t.all.items():
            if t.tier_of(name) == "semantic" and tok.get("$type") == "color":
                try:
                    chain, _ = t.chain(name, mode)
                except LookupError:
                    continue
                ext = [(t.all[n].get("$extensions") or {}) for n in chain]
                if not any(mode in (e.get("xnm.modes") or {}) for e in ext) and not ext[0].get("xnm.same"):
                    say("TKN-05", "fail", name, "has no value for %s. If it is meant to stay, say so: \"xnm.same\": true" % mode)
    same = collections.defaultdict(list)
    for name in t.all:
        if t.tier_of(name) == "semantic" and all((name, m) in values for m in t.every_mode()):
            same[t.all[name].get("$type"), name.split(".")[1] if "." in name else "", json.dumps([values[name, m] for m in t.every_mode()], sort_keys=True)].append(name)
    for names in same.values():
        if len(names) > 1:
            words = [str(t.all[n].get("$description", n)).strip().lower() for n in names]
            say("TKN-09", "fail" if len(set(words)) < len(words) else "note", names[0], "has the same value in every mode as %s%s" % (", ".join(names[1:]), ": and the same purpose. Keep one" if len(set(words)) < len(words) else ". Two purposes, or one"))
    used = {r for tok in t.all.values() for v in [tok["$value"]] + list(((tok.get("$extensions") or {}).get("xnm.modes") or {}).values()) for r in inner_refs(v)}
    idle = [n for n in t.all if t.tier_of(n) == "primitive" and n not in used]
    if idle:
        say("TKN-10", "note", "%d primitives" % len(idle), "nothing points to them: " + ", ".join(idle[:8]) + (" ..." if len(idle) > 8 else ""))
    ratios = []
    if not t.pairs and any(x.get("$type") == "color" for x in t.all.values()):
        say("TKN-11", "not checked", "contrast", "the file names no pairs of text and ground (xnm.pairs)")
    for p in t.pairs:
        a, b, least = p.get("text", ""), p.get("on", ""), p.get("min", 4.5)
        if a not in t.all or b not in t.all:
            say("TKN-11", "fail", "%s on %s" % (a, b), "a token of this pair does not exist")
            continue
        for mode in [None] + themes[1:]:
            ca, cb = colour(values.get((a, mode))), colour(values.get((b, mode)))
            label = mode or (themes[0] if themes else "default")
            if not ca or not cb or cb[3] < 1:
                say("TKN-11", "not checked", "%s on %s, %s" % (a, b, label), "a colour that cannot be read, or a ground that lets something through")
                continue
            r = contrast(ca, cb)
            ratios.append({"text": a, "on": b, "mode": label, "ratio": round(r, 2), "min": least})
            if r < least:
                say("TKN-11", "fail", "%s on %s, %s" % (a, b, label), "%.2f to 1, needs %s" % (r, least))
    names = set(seen_css)
    for page in pages:
        text = pathlib.Path(page).read_text(encoding="utf-8")
        local = set(re.findall(r"(--[\w-]+)\s*:", text))
        for line, prop, value in css_of(page):
            for kind, raw in raw_values(prop, value):
                say("TKN-12", "fail", "%s:%d" % (page, line), "%s: %s is written into the page%s" % (prop, raw, nearest(t, values, kind, raw)))
            for v in re.findall(r"var\(\s*(--[\w-]+)", value):
                if v not in names and v not in local:
                    say("TKN-12", "fail", "%s:%d" % (page, line), "%s is no token and is not defined in the page" % v)
                elif v in seen_css and t.tier_of(seen_css[v]) == "primitive":
                    say("TKN-12", "warn", "%s:%d" % (page, line), "%s uses the primitive %s directly" % (prop, v))
    return found, ratios


def nearest(t, values, kind, raw):
    """A token that already holds this value, or the closest one."""
    best = None
    for (name, mode), v in values.items():
        if mode or t.tier_of(name) != "semantic":
            continue
        if kind == "color" and t.all[name].get("$type") == "color" and colour(raw) and colour(v):
            d = max(abs(x - y) for x, y in zip(colour(raw)[:3], colour(v)[:3]))
        elif kind != "color" and t.all[name].get("$type") == "dimension" and as_px(raw) is not None and as_px(v) is not None and kind.split("-")[0] in name:
            d = abs(as_px(raw) - as_px(v))
        else:
            continue
        if best is None or d < best[0]:
            best = (d, name)
    return "" if best is None else "; %s holds it" % best[1] if best[0] == 0 else "; closest: %s" % best[1]


def inventory(pages, t=None):
    """How often each value stands in the files. Counting shows what is there, not what is right."""
    counts = collections.defaultdict(collections.Counter)
    for page in pages:
        for _, prop, value in css_of(page):
            for kind, raw in raw_values(prop, value):
                counts[kind]["#%02x%02x%02x" % colour(raw)[:3] if kind == "color" and colour(raw) and colour(raw)[3] == 1 else raw] += 1
            if prop == "font-family":
                counts["font-family"][re.split(r",", value)[0].strip("\"' ")] += 1
            if prop == "box-shadow" and value != "none" and not value.startswith("var("):
                counts["shadow"][value] += 1
    near, cs = [], [c for c in counts["color"] if colour(c)]
    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            if max(abs(x - y) for x, y in zip(colour(a)[:3], colour(b)[:3])) <= 8:
                near.append([a, b])
    result = {"files": len(pages), "values": {k: dict(v.most_common()) for k, v in counts.items() if v}, "nearly_equal_colours": near}
    if t:
        have = {}
        for name in t.all:
            try:
                have.setdefault(json.dumps(t.chain(name)[1]).strip('"').lower(), name)
            except LookupError:
                pass
        px = {as_px(json.loads(k)) if k.startswith("{") else as_px(k): n for k, n in have.items()}
        cols = {colour(k): n for k, n in have.items() if colour(k)}
        result["without_token"] = {k: [v for v in vs if not (colour(v) in cols if k == "color" else v.lower() in " ".join(have) if k in ("font-family", "shadow") else as_px(v) in px)] for k, vs in result["values"].items()}
    return result


def diff(a, b, pages=()):
    modes = a.every_mode()  # a dimension that is new in b, such as a second brand, changes nothing for those who do not use it
    fresh = [m for m in b.every_mode() if m not in modes]
    def end(t, n, modes=modes):
        try:
            return [t.chain(n, m)[1] for m in modes]
        except LookupError as x:
            return [str(x)]
    gone, new = [n for n in a.all if n not in b.all], [n for n in b.all if n not in a.all]
    renamed = {}
    for g in gone:
        like = [n for n in new if n not in renamed.values() and end(a, g) == end(b, n) and a.all[g].get("$type") == b.all[n].get("$type") and a.tier_of(g) == b.tier_of(n)]
        if len(like) == 1:
            renamed[g] = like[0]
    changed = {n: {"before": end(a, n), "after": end(b, n)} for n in a.all if n in b.all and end(a, n) != end(b, n)}
    lost = {css_name(n, a.tier): n for n in gone}
    moved = {css_name(n, a.tier): n for n in changed}
    places = collections.defaultdict(list)
    for page in pages:
        for line, prop, value in css_of(page):
            for v in re.findall(r"var\(\s*(--[\w-]+)", value):
                n = lost.get(v) or moved.get(v)
                if n:
                    places[n].append("%s:%d %s" % (page, line, prop))
    return {"added": [n for n in new if n not in renamed.values()], "removed": [g for g in gone if g not in renamed], "perhaps_renamed": renamed, "changed": changed, "other_value_in_new_modes": [n for n in a.all if n in b.all and n not in changed and fresh and len({json.dumps(v) for v in end(b, n, [None] + fresh)}) > 1], "places": dict(places),
            "breaking": bool(gone)}


def export(t, to):
    order = sorted(t.all, key=lambda n: TIERS.index(t.tier_of(n)) if t.tier_of(n) in TIERS else 9)
    def css(v):
        if isinstance(v, dict) and "colorSpace" in v:
            c = colour(v)
            return "color(%s %s / %s)" % (v["colorSpace"], " ".join(map(str, v.get("components", []))), v.get("alpha", 1)) if not c else "#%02x%02x%02x" % c[:3] if c[3] == 1 else "rgb(%d %d %d / %g)" % c
        if isinstance(v, dict) and "value" in v:
            return "%s%s" % (v["value"], v.get("unit", ""))
        if isinstance(v, list):
            return "cubic-bezier(%s)" % ", ".join(map(str, v)) if len(v) == 4 and all(isinstance(x, (int, float)) for x in v) else ", ".join('"%s"' % x if " " in str(x) else str(x) for x in v)
        m = REF.match(v) if isinstance(v, str) else None
        return "var(%s)" % css_name(m.group(1), t.tier) if m else str(v)
    def lines(name, value):
        c = css_name(name, t.tier)
        if isinstance(value, dict) and "value" not in value and "colorSpace" not in value:
            if t.all[name].get("$type") == "shadow":
                return ["%s: %s;" % (c, " ".join(css(value.get(k, "0")) for k in ("offsetX", "offsetY", "blur", "spread", "color")))]
            return ["%s-%s: %s;" % (c, re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), k), css(v)) for k, v in value.items()]
        return ["%s: %s;" % (c, css(value))]
    if to == "css":
        return "".join("%s {\n%s}\n" % (sel, "".join("  %s\n" % l for l in part)) for sel, part in css_blocks(t, order, lines))
    if to == "js":
        return "export const tokens = " + json.dumps({".".join(n.split(".")[1:]): "var(%s)" % css_name(n, t.tier) for n in order if t.tier_of(n) != "primitive"}, indent=2) + ";\n"
    if to == "flat":
        return json.dumps({(m or "default"): {n: t.chain(n, m)[1] for n in order} for m in t.every_mode()}, indent=1) + "\n"
    kinds = {"color": "COLOR", "dimension": "FLOAT", "number": "FLOAT", "fontWeight": "FLOAT", "duration": "FLOAT", "fontFamily": "STRING"}
    plan = {"note": "A plan. Nothing in Figma was changed by writing it.", "collections": [], "styles": [], "left_out": []}
    where = {}
    for n in order:
        kind, dims = t.all[n].get("$type"), t.dims(n)
        value = t.all[n]["$value"]
        if kind in ("typography", "shadow"):
            plan["styles"].append({"name": "/".join(n.split(".")[1:]), "kind": "TEXT" if kind == "typography" else "EFFECT", "value": value})
        elif kind not in kinds:
            plan["left_out"].append({"token": n, "why": "Figma variables have no type for %s" % kind})
        else:
            dim = sorted(dims)[0] if dims else None
            where[n] = (t.tier_of(n).capitalize() + (" " + dim if dim and t.tier_of(n) != "primitive" else ""), t.modes[dim] if dim else ["value"])
    def fig(n, mode):
        v = t.own(n, mode)
        m = REF.match(v) if isinstance(v, str) else None
        if m:
            return {"alias": "/".join(m.group(1).split(".")[1:]), "collection": where.get(m.group(1), ("",))[0]}
        if isinstance(v, dict) and "colorSpace" in v:
            return css(v)
        if kinds[t.all[n]["$type"]] == "FLOAT":
            return as_px(v) if as_px(v) is not None else float(re.sub(r"[^\d.]", "", css(v)) or 0)
        return v[0] if isinstance(v, list) else v
    for cname in dict.fromkeys(w[0] for w in where.values()):
        members = [n for n in where if where[n][0] == cname]
        modes = where[members[0]][1]
        plan["collections"].append({"name": cname, "modes": modes, "variables": [
            {"name": "/".join(n.split(".")[1:]), "type": kinds[t.all[n]["$type"]], "description": t.all[n].get("$description", ""), "codeSyntax": {"WEB": "var(%s)" % css_name(n, t.tier)},
             "hiddenFromPublishing": t.tier_of(n) == "primitive", "values": {m: fig(n, None if i == 0 else m) for i, m in enumerate(modes)}} for n in members]})
    return json.dumps(plan, indent=1) + "\n"


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    c = sub.add_parser("check"); c.add_argument("file"); c.add_argument("--pages", nargs="*", default=[]); c.add_argument("--json")
    i = sub.add_parser("inventory"); i.add_argument("pages", nargs="+"); i.add_argument("--tokens")
    d = sub.add_parser("diff"); d.add_argument("old"); d.add_argument("new"); d.add_argument("--pages", nargs="*", default=[])
    x = sub.add_parser("export"); x.add_argument("file"); x.add_argument("--to", choices=["css", "js", "flat", "figma"], required=True); x.add_argument("--out")
    for s in (c, i, d, x):
        s.add_argument("--tier", action="append", default=[])
    try:
        a = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if a.job == "check":
            t = Tokens(a.file, a.tier)
            found, ratios = check(t, a.pages)
            order = {"fail": 0, "warn": 1, "not checked": 2, "note": 3}
            for f in sorted(found, key=lambda f: (order[f["level"]], f["code"])):
                print("%-11s %s  %s: %s" % (f["level"].upper(), f["code"], f["where"], f["text"]))
            n = collections.Counter(f["level"] for f in found)
            print("%d tokens, %d modes, %d contrast pairs measured, %d pages. %d failed, %d warnings, %d not checked, %d notes" % (len(t.all), sum(map(len, t.modes.values())), len(ratios), len(a.pages), n["fail"], n["warn"], n["not checked"], n["note"]))
            if a.json:
                pathlib.Path(a.json).write_text(json.dumps({"file": a.file, "tokens": len(t.all), "findings": found, "contrast": ratios}, indent=1) + "\n", encoding="utf-8")
            return 1 if n["fail"] else 0
        if a.job == "inventory":
            print(json.dumps(inventory(a.pages, Tokens(a.tokens, a.tier) if a.tokens else None), indent=1, ensure_ascii=False))
            return 0
        if a.job == "diff":
            r = diff(Tokens(a.old, a.tier), Tokens(a.new, a.tier), a.pages)
            print(json.dumps(r, indent=1, ensure_ascii=False))
            return 1 if r["breaking"] else 0
        t = Tokens(a.file, a.tier)
        broken = [f for f in check(t)[0] if f["code"] in ("TKN-01", "TKN-02", "TKN-04", "TKN-05", "TKN-13") and f["level"] == "fail"]
        if broken:
            print("not written: %d faults that would go into every platform, such as %s: %s" % (len(broken), broken[0]["where"], broken[0]["text"]))
            return 1
        text = export(t, a.to)
        if a.out:
            pathlib.Path(a.out).write_text(text, encoding="utf-8")
            print("%s written: %d tokens%s" % (a.out, len(t.all), ". A plan, nothing in Figma was changed" if a.to == "figma" else ""))
        else:
            print(text, end="")
        return 0
    except (OSError, ValueError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
