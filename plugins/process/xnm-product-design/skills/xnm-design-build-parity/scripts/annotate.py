#!/usr/bin/env python3
"""Mark findings on pictures of an interface. The pictures themselves are never changed.

  python annotate.py findings.json --out review/            an SVG for each picture, and review.html with pictures and findings side by side
  python annotate.py findings.json --out review/ --png      also PNG of the marked pictures (needs playwright with Chromium)
  python annotate.py --size picture.png                     width and height, to know what the numbers of a region mean

findings.json: {"title": "...", "pictures": {"now": "shop.png", "design": "shop-design.png"},
 "findings": [{"id": "V1", "level": "major", "picture": "now", "region": [x, y, width, height], "basis": "measured",
               "seen": "...", "effect": "...", "change": "...", "check": "...", "node": "12:345", "expected": "...", "actual": "...", "also": [[x, y, w, h]]}]}

region: points of the picture as it is stored, from the upper left corner. basis says where the region comes from: "measured" (from the page, a design file or a
comparison of pictures) or "estimated" (placed by eye; drawn with a broken line). Without region the finding is listed and not marked. also: further places of the same
cause in the same picture; they get the same number. level: critical, major, minor,
refinement; or S0 to S4. node only if it was read from a file: a picture holds none. A region outside the picture is an error and nothing is written.
Exit code: 0 done, 2 the file is wrong, 3 --png wanted and no browser there (SVG and HTML are written all the same).
"""
import argparse, base64, html, json, pathlib, struct, sys

COLOURS = {"critical": "#b00020", "major": "#c2410c", "minor": "#1d4ed8", "refinement": "#4b5563", "S0": "#b00020", "S1": "#c2410c", "S2": "#a16207", "S3": "#1d4ed8", "S4": "#4b5563"}
FIELDS = (("seen", "Seen"), ("expected", "Expected"), ("actual", "Actual"), ("effect", "Effect"), ("change", "Change"), ("trade_off", "Costs"), ("check", "Check afterwards"), ("node", "Node"))


def size(path):
    """(width, height) of a PNG or JPEG, without any library."""
    data = pathlib.Path(path).read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            mark = data[i + 1]
            if mark in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 if mark in (0x01, 0xFF) or 0xD0 <= mark <= 0xD9 else 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("%s is neither PNG nor JPEG" % path)


def load(path):
    path = pathlib.Path(path)
    d = json.loads(path.read_text(encoding="utf-8"))
    pictures = {k: (path.parent / v).resolve() for k, v in d.get("pictures", {}).items()}
    for k, p in pictures.items():
        if not p.is_file():
            raise ValueError("the picture %s (%s) is not there" % (k, p.name))
    sizes, seen = {k: size(p) for k, p in pictures.items()}, set()
    for f in d.get("findings", []):
        i = f.get("id")
        if not i or i in seen:
            raise ValueError("a finding without id, or %r twice" % i)
        seen.add(i)
        if f.get("level") not in COLOURS:
            raise ValueError("%s: level %r is not one of %s" % (i, f.get("level"), ", ".join(COLOURS)))
        if not str(f.get("seen") or f.get("actual") or "").strip():
            raise ValueError("%s says nothing about what was seen" % i)
        if f.get("region") is None:
            continue
        if f.get("picture") not in pictures:
            raise ValueError("%s has a region, but its picture %r is not listed" % (i, f.get("picture")))
        for r in [f["region"]] + list(f.get("also") or []):
            if not isinstance(r, list) or len(r) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in r) or r[2] <= 0 or r[3] <= 0:
                raise ValueError("%s: region is [x, y, width, height]" % i)
            w, h = sizes[f["picture"]]
            if r[0] < 0 or r[1] < 0 or r[0] + r[2] > w + 1 or r[1] + r[3] > h + 1:
                raise ValueError("%s: region %s lies outside the picture of %d x %d" % (i, r, w, h))
        if f.get("basis") not in ("measured", "estimated"):
            raise ValueError("%s: say in 'basis' whether the region is measured or estimated" % i)
    if not d.get("findings"):
        raise ValueError("no findings")
    return d, pictures, sizes


def svg(name, d, pictures, sizes):
    (w, h), out = sizes[name], []
    kind = "png" if pictures[name].read_bytes()[:4] == b"\x89PNG" else "jpeg"
    data = base64.b64encode(pictures[name].read_bytes()).decode()
    big = max(1.0, w / 1200)
    out.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif">' % (w, h, w, h))
    out.append('<image href="data:image/%s;base64,%s" width="%d" height="%d"/><g id="marks">' % (kind, data, w, h))
    placed = []
    for n, f in enumerate(d["findings"], 1):
        if f.get("picture") != name or f.get("region") is None:
            continue
        r, c = 13 * big, COLOURS[f["level"]]
        dash = ' stroke-dasharray="%g %g"' % (7 * big, 5 * big) if f["basis"] == "estimated" else ""
        out.append('<g id="%s"><title>%s</title>' % (html.escape(f["id"], True), html.escape("%s: %s" % (f["id"], f.get("seen") or f.get("actual")))))
        for x, y, rw, rh in [f["region"]] + list(f.get("also") or []):
            gap = 4 * big                                             # the frame stands beside the thing, the number beside the frame
            x, y, rw, rh = x - gap, y - gap, rw + 2 * gap, rh + 2 * gap
            spots = [(x - r, y), (x + rw + r, y), (x + r, y - r), (x + r, y + rh + r)]
            spots = [p for p in spots if r <= p[0] <= w - r and r <= p[1] <= h - r] or [(min(max(x, r), w - r), min(max(y, r), h - r))]
            cx, cy = next((p for p in spots if not any(abs(p[0] - a) < 2 * r and abs(p[1] - b) < 2 * r for a, b in placed)), spots[0])
            while any(abs(cx - a) < 2 * r and abs(cy - b) < 2 * r for a, b in placed) and cx + 2.2 * r < w:       # numbers do not cover each other
                cx += 2.2 * r
            placed.append((cx, cy))
            out.append('<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="#fff" stroke-width="%g"/><rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="%s" stroke-width="%g"%s/>'
                       % (x, y, rw, rh, 5 * big, x, y, rw, rh, c, 2.5 * big, dash))
            out.append('<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="#fff" stroke-width="%g"/><text x="%g" y="%g" fill="#fff" font-size="%g" font-weight="700" text-anchor="middle">%d</text>' % (cx, cy, r, c, 2 * big, cx, cy + 5 * big, 14 * big, n))
        out.append("</g>")
    return "\n".join(out) + "\n</g></svg>\n"


def report(d, names):
    e = lambda s: html.escape(str(s))
    rows = []
    for n, f in enumerate(d["findings"], 1):
        parts = "".join("<dt>%s</dt><dd>%s</dd>" % (t, e(f[k])) for k, t in FIELDS if f.get(k))
        where = "not marked: no place in a picture was given" if f.get("region") is None else "place %s in “%s”%s" % (f["basis"], e(f["picture"]), "; %d places, one cause" % (1 + len(f["also"])) if f.get("also") else "")
        rows.append('<li><h3><b style="background:%s">%d</b> %s · %s%s</h3><dl>%s</dl><p>%s</p></li>' % (COLOURS[f["level"]], n, e(f["id"]), e(f["level"]), " · " + e(f["where"]) if f.get("where") else "", parts, where))
    figures = "".join('<figure><figcaption>%s</figcaption><img src="%s.svg" alt="%s, with marks"></figure>' % (e(k), e(k), e(k)) for k in names)
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>%s</title><style>body{font:16px/1.5 sans-serif;margin:32px;color:#1a1a1a;background:#fff}
h1{font-size:24px}main{display:grid;grid-template-columns:minmax(0,3fr) minmax(320px,2fr);gap:32px;align-items:start}figure{margin:0 0 24px}figcaption{margin-bottom:6px;color:#555}img{max-width:100%%;border:1px solid #ccc}ol{list-style:none;padding:0;margin:0}
li{padding:14px 0;border-top:1px solid #ccc}h3{font-size:16px;margin:0 0 6px}h3 b{color:#fff;border-radius:99px;padding:2px 9px}dl{display:grid;grid-template-columns:120px 1fr;margin:0;gap:2px 12px}dt{color:#555}dd{margin:0}p{color:#555;margin:6px 0 0;font-size:14px}@media(max-width:900px){main{display:block}}</style>
<h1>%s</h1><p>Broken lines were placed by eye. The original pictures are unchanged.</p><main><div>%s</div><ol>%s</ol></main></html>
""" % (e(d.get("title", "Review")), e(d.get("title", "Review")), figures, "".join(rows))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("findings", nargs="?")
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--size")
    a = ap.parse_args(argv)
    try:
        if a.size:
            print("%d x %d" % size(a.size))
            return 0
        if not a.findings or not a.out:
            ap.error("give findings.json and --out")
        d, pictures, sizes = load(a.findings)
        a.out.mkdir(parents=True, exist_ok=True)
        if any((a.out / (k + ".svg")).resolve() == p for k, p in pictures.items()):
            raise ValueError("the output folder would overwrite a picture")
        for k in pictures:
            (a.out / (k + ".svg")).write_text(svg(k, d, pictures, sizes), encoding="utf-8")
        (a.out / "review.html").write_text(report(d, list(pictures)), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    marked = sum(f.get("region") is not None for f in d["findings"])
    print("%d findings, %d marked on %d pictures: %s" % (len(d["findings"]), marked, len(pictures), a.out / "review.html"))
    if a.png:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch()
                for k in pictures:
                    tab = browser.new_page(viewport={"width": sizes[k][0], "height": sizes[k][1]})
                    tab.goto((a.out / (k + ".svg")).resolve().as_uri())
                    tab.screenshot(path=str(a.out / (k + "-marked.png")))
                browser.close()
        except Exception as why:                                    # no browser is no reason to lose the review
            print("No PNG: %s. The SVG opens in every browser" % str(why).split("\n")[0])
            return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
