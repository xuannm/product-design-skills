#!/usr/bin/env python3
"""Draw the small figures of the pages in docs/skills from their descriptions, and check them. Needs nothing but Python.

    python tools/draw_figures.py            write docs/skills/figures/<page>/<name>.svg from docs/skills/figures/<page>.txt
    python tools/draw_figures.py --check    write nothing; find what is wrong

One file for light and dark: a figure has its own ground, so it can be read on every page. It is 480 wide, made to be read on a telephone.
A description:
    == name height | what the figure shows, in words, for people who cannot see it
    box x y w h "text" flags      | begins a new line of text. Flags: a filled, d dashed, o only outline, w fault, l text at the left, s small text, b bold
    t x y "text" flags            text at a point; flags: m middle, e right end, b bold, s small, q quiet, a accent, w fault, h large
    line x y x y ... flags        flags: > arrow at the end, < at the start, d dashed, a accent, w fault, k thick, q quiet
    curve x y x y ... flags       the same as a smooth line; f fills the area below it, down to the last height given
    dot x y r flags               a filled accent, w fault, o outline, q quiet
    path "M..." flags             anything else
A line that begins with # is a remark. The accent colour is that of docs/pictures/pictures.css;
docs/skills/figures/colours.json may set another where the accent looks like a fault.

--check finds: a figure not drawn from its present description; text that leaves its box or the figure, lies on other text or has a line through it; a figure no page
shows, a page that shows one that does not exist, words for blind readers that are missing. Whether a figure is true or good, only a reader sees."""
import json, html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, SIZE = 480, {"s": 13, "h": 21}
NARROW, WIDE = "iljtf.,:;'|!I()[] /·’“”", "mwMW%@&—"


def width(text, size, bold=False):
    """A careful estimate for the usual sans serif letters."""
    units = sum(.31 if c in NARROW else .87 if c in WIDE else .68 if c.isupper() else .57 for c in text)
    return units * size * (1.05 if bold else 1)


def parse(text):
    out, now = [], None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("== "):
            head, _, alt = line[3:].partition("|")
            name, height = head.split()
            now = {"name": name, "h": int(height), "alt": alt.strip(), "parts": []}
            out.append(now)
            continue
        kind, _, rest = line.partition(" ")
        quoted = re.search(r'"([^"]*)"', rest)
        label = quoted.group(1).replace("'", "’") if quoted else ""
        rest = re.sub(r'"[^"]*"', " ", rest).split()
        nums = [float(x) for x in rest if re.fullmatch(r"-?\d+(\.\d+)?", x)]
        words = [x for x in rest if not re.fullmatch(r"-?\d+(\.\d+)?", x)]
        need = {"box": 4, "t": 2, "dot": 3, "path": 0, "line": 4, "curve": 4}
        if kind not in need or now is None or len(nums) < need[kind] or (kind in ("t", "path") and not label):
            raise ValueError("line %d cannot be read: %s" % (n, line))
        now["parts"].append((kind, nums, label, "".join(words)))
    return out


def smooth(p):
    """Through all points, without swinging over them sideways."""
    d = "M%g %g" % p[0]
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        d += "C%.1f %.1f %.1f %.1f %g %g" % (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, *c)
    return d


def texts(fig):
    """(x, y, text, flags, room) of every line of text; room is the width it may take."""
    for kind, n, label, fl in fig["parts"]:
        if kind == "t":
            yield n[0], n[1], label, fl, None
        elif kind == "box" and label:
            rows, size = label.split("|"), 13 if "s" in fl else 15
            step = size + 4
            y = n[1] + n[3] / 2 - step * (len(rows) - 1) / 2 + size * .35
            for i, row in enumerate(rows):
                yield (n[0] + 10 if "l" in fl else n[0] + n[2] / 2), y + i * step, row, "".join(c for c in fl if c in "sb") + ("" if "l" in fl else "m") + ("w" if "w" in fl else "" if "a" not in fl else "a" if set("od") & set(fl) else "F"), n[2] - 8


def size(fl):
    return next((SIZE[c] for c in "sh" if c in fl), 15)


def draw(fig, colours):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">' % (W * 7 // 6, fig["h"] * 7 // 6, W, fig["h"], html.escape(fig["alt"], True)),
           "<style>svg{%s}@media (prefers-color-scheme:dark){svg{%s}}" % colours,
           'text{font:400 15px Inter,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;fill:var(--ink)}.b{font-weight:600}.s{font-size:13px}.h{font-size:21px;font-weight:600}'
           ".q{fill:var(--soft)}.a{fill:var(--accent)}.w{fill:var(--bad)}.F{fill:var(--on)}.m{text-anchor:middle}.e{text-anchor:end}"
           ".i{fill:none;stroke:var(--soft);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}</style>",
           '<defs>%s</defs>' % "".join('<marker id="%s" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 .8 9 5 0 9.2z" fill="var(--%s)"/></marker>' % (i, c) for i, c in (("n", "soft"), ("ac", "accent"), ("wa", "bad"))),
           '<rect x=".5" y=".5" width="%d" height="%d" rx="12" fill="var(--paper)" stroke="var(--hair)"/>' % (W - 1, fig["h"] - 1)]
    for kind, n, label, fl in fig["parts"]:
        ink = "accent" if "a" in fl else "bad" if "w" in fl else "line" if "q" in fl else "soft"
        style = ' style="stroke:var(--%s)%s%s"' % (ink, ";stroke-width:3" if "k" in fl else "", ";stroke-dasharray:5 5" if "d" in fl else "")
        if kind == "box":
            fill = "none" if set("od") & set(fl) else "var(--fill)" if "a" in fl else "var(--panel)"
            edge = ' stroke="var(--%s)" stroke-width="1.6"%s' % ("bad" if "w" in fl else "accent" if "a" in fl else "line", ' stroke-dasharray="5 5"' if "d" in fl else "") if set("odw") & set(fl) else ""
            out.append('<rect x="%g" y="%g" width="%g" height="%g" rx="8" fill="%s"%s/>' % (*n[:4], fill, edge))
        elif kind == "dot":
            out.append('<circle cx="%g" cy="%g" r="%g" %s/>' % (*n[:3], 'fill="var(--paper)" stroke="var(--%s)" stroke-width="1.8"%s' % (ink, ' stroke-dasharray="4 4"' if "d" in fl else "") if "o" in fl else 'fill="var(--%s)"' % ink))
        elif kind == "path":
            out.append('<path class="i" d="%s"%s/>' % (label, style))
        elif kind in ("line", "curve"):
            floor = n.pop() if len(n) % 2 else None
            p = list(zip(n[::2], n[1::2]))
            d = smooth(p) if kind == "curve" else "M" + "L".join("%g %g" % q for q in p)
            if "f" in fl:
                out.append('<path d="%sV%gH%gz" fill="var(--%s)" opacity=".16"/>' % (d, floor if floor is not None else max(y for _, y in p), p[0][0], ink))
            mark = "ac" if "a" in fl else "wa" if "w" in fl else "n"
            out.append('<path class="i" d="%s"%s%s%s/>' % (d, style, ' marker-end="url(#%s)"' % mark if ">" in fl else "", ' marker-start="url(#%s)"' % mark if "<" in fl else ""))
    for x, y, text, fl, _ in texts(fig):
        out.append('<text x="%g" y="%g"%s>%s</text>' % (x, round(y, 1), ' class="%s"' % " ".join(sorted(set(fl) & set("bshqawmeF"))) if set(fl) & set("bshqawmeF") else "", html.escape(text, False)))
    return "\n".join(out + ["</svg>", ""])


def strokes(fig):
    """The straight pieces of all lines."""
    for kind, n, _, _ in fig["parts"]:
        if kind in ("line", "curve"):
            p = list(zip(n[::2], n[1::2]))
            yield from zip(p, p[1:])


def crosses(a, b, box):
    """Does the piece from a to b run through the box (left, top, right, bottom)?"""
    steps = 40
    return any(box[0] < a[0] + (b[0] - a[0]) * i / steps < box[2] and box[1] < a[1] + (b[1] - a[1]) * i / steps < box[3] for i in range(steps + 1))


def faults(fig):
    out, spans = [] if len(fig["alt"]) > 30 else ["no words for people who cannot see it"], []
    for x, y, text, fl, room in texts(fig):
        s = size(fl)
        w = width(text, s, set("bh") & set(fl))
        left = x - (w / 2 if "m" in fl else w if "e" in fl else 0)
        if room is not None and w > room:
            out.append("“%s” is about %d wide, its box has %d" % (text, w, room))
        if left < 5 or left + w > W - 5 or y > fig["h"] - 6 or y - s < 2:
            out.append("“%s” leaves the figure" % text)
        for l2, r2, t2, b2, other in spans:
            if left < r2 - 2 and l2 < left + w - 2 and y - s * .72 < b2 and t2 < y:
                out.append("“%s” lies on “%s”" % (text, other))
        if any(crosses(a, b, (left + 3, y - s * .6, left + w - 6, y - 1)) for a, b in strokes(fig)):
            out.append("a line runs through “%s”" % text)
        spans.append((left, left + w, y - s * .72, y, text))
    return out


def colours(root):
    css = (root / "docs" / "pictures" / "pictures.css").read_text(encoding="utf-8")
    pick = lambda block, bad: ";".join("--%s:%s" % (k, re.search(r"--%s:([^;]+);" % k, block).group(1).strip()) for k in ("ink", "soft", "line", "hair", "paper", "panel", "accent", "fill", "on")) + ";--bad:" + bad
    own = root / "docs" / "skills" / "figures" / "colours.json"
    own = json.loads(own.read_text(encoding="utf-8")) if own.is_file() else {}
    add = lambda name: "".join(";--%s:%s" % pair for pair in sorted(own.get(name, {}).items()))
    return pick(re.search(r":root\s*{(.*?)}", css, re.S).group(1), "#b3420f") + add("light"), pick(re.search(r"\.dark\s*{(.*?)}", css, re.S).group(1), "#ff9d6b") + add("dark")


def main(argv=None, root=ROOT):
    check, base, problems, count = "--check" in (sys.argv[1:] if argv is None else argv), root / "docs" / "skills", [], 0
    look, wanted = colours(root), {}
    for source in sorted((base / "figures").glob("*.txt")):
        try:
            figs = parse(source.read_text(encoding="utf-8"))
        except ValueError as e:
            problems.append("%s: %s" % (source.name, e))
            continue
        for fig in figs:
            rel = "figures/%s/%s.svg" % (source.stem, fig["name"])
            problems += ["%s: %s" % (rel, f) for f in faults(fig)] + (["%s stands there twice" % rel] if rel in wanted else [])
            wanted[rel] = svg = draw(fig, look)
            path, count = base / rel, count + 1
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(svg, encoding="utf-8", newline="\n")
            elif not path.is_file() or path.read_text(encoding="utf-8") != svg:
                problems.append("%s is not drawn from its description; run python tools/draw_figures.py" % rel)
    shown = {}
    for page in base.glob("*.md"):
        for alt, rel in re.findall(r"!\[([^\]]*)\]\((figures/[^)]+)\)", page.read_text(encoding="utf-8")):
            shown[rel] = page.name
            if len(alt) < 30:
                problems.append("%s shows %s without words for people who cannot see it" % (page.name, rel))
    problems += ["%s shows %s, which does not exist" % (p, r) for r, p in sorted(shown.items()) if r not in wanted]
    problems += ["no page shows %s" % r for r in sorted(set(wanted) - set(shown))]
    problems += ["%s has no description" % p.relative_to(base) for p in sorted((base / "figures").glob("*/*.svg")) if p.relative_to(base).as_posix() not in wanted]
    for p in problems:
        print("FAIL " + p)
    if not problems:
        print("OK: %d figures%s" % (count, "" if check else " drawn"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
