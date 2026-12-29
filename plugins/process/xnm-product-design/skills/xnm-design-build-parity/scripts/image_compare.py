#!/usr/bin/env python3
"""Compare a picture of the approved design with a picture of the build, and say where they differ.

  python image_compare.py design.png build.png --out diff/ [--mask masks.json] [--tolerance 24] [--align 4] [--conditions conditions.json]

Writes diff/regions.json (places that differ, in points of the design picture), diff/diff.png (build in grey, differences framed) and diff/findings.json, a draft for
annotate.py of xnm-visual-design-review with "expected" and "actual" still to be filled in by somebody who looked. A difference is a place to look at, not a defect.

masks.json        [{"region": [x, y, w, h], "why": "clock"}]      left out of the comparison and told
conditions.json   {"design": {"viewport": "390x844", "theme": "light", "language": "de", "state": "empty", "version": "v12"}, "build": {...}}      both given and different:
                  no comparison (exit 3), except "version" and "build", which are only told
Sizes: the same, or one a whole multiple of the other (2x, 3x screens; the larger is brought down). Otherwise no comparison. --align finds a shift of both pictures by up to N points.
A light blur takes out most differences of font smoothing; single thin lines below the tolerance can be missed. No percentage of "pixel perfect" is given.
Pictures of another density are compared more coarsely (blur 2, tolerance 64 at least): small shifts and near colours can be missed there.
Needs Pillow. Exit code: 0 nothing differs, 1 places differ, 2 wrong call or file, 3 not comparable, 4 Pillow is missing.
"""
import argparse, collections, json, pathlib, sys

CELL = 8


def comparable(c):
    d, b = c.get("design", {}), c.get("build", {})
    return ["%s: design %s, build %s" % (k, d[k], b[k]) for k in d if k in b and k not in ("version", "build") and str(d[k]).strip().lower() != str(b[k]).strip().lower()]


def bring(a, b):
    """(a, b, note) in one size, or (None, None, reason)"""
    if a.size == b.size:
        return a, b, ""
    big, small = (a, b) if a.width >= b.width else (b, a)
    n = big.width / small.width
    if n == int(n) and big.height == small.height * int(n):
        from PIL import Image
        less = big.resize(small.size, Image.LANCZOS)
        return (less, b, "design brought down %d to 1" % n) if big is a else (a, less, "build brought down %d to 1" % n)
    return None, None, "sizes do not fit: design %d x %d, build %d x %d" % (*a.size, *b.size)


def shift_of(a, b, most):
    """The shift of b against a, in points, that leaves the least difference."""
    from PIL import ImageChops, ImageStat
    best = (None, 0, 0)
    g, h = a.convert("L"), b.convert("L")
    w, t = g.size
    for dy in range(-most, most + 1):
        for dx in range(-most, most + 1):
            box = (most, most, w - most, t - most)
            m = ImageStat.Stat(ImageChops.difference(g.crop(box), h.crop((box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)))).sum[0]
            if best[0] is None or m < best[0] * 0.999 or (m <= best[0] and abs(dx) + abs(dy) < abs(best[1]) + abs(best[2])):
                best = (m, dx, dy)
    return best[1], best[2]


def regions(a, b, masks, tolerance, least=6, blur=1):
    from PIL import ImageChops, ImageDraw, ImageFilter
    soft = ImageFilter.BoxBlur(blur)
    bands = ImageChops.difference(a.filter(soft), b.filter(soft)).split()
    d = ImageChops.lighter(ImageChops.lighter(bands[0], bands[1]), bands[2]).point(lambda v: 255 if v > tolerance else 0)
    draw = ImageDraw.Draw(d)
    for m in masks:
        x, y, w, h = m["region"]
        draw.rectangle((x, y, x + w - 1, y + h - 1), fill=0)
    w, h = d.size
    data, hits = d.tobytes(), {}
    for y in range(h):
        line = data[y * w:(y + 1) * w]
        x = line.find(b"\xff")
        while x >= 0:
            hits.setdefault((x // CELL, y // CELL), []).append((x, y))
            x = line.find(b"\xff", x + 1)
    out, left = [], set(hits)
    while left:                                                   # cells that touch, also over a gap of one cell, are one place
        todo, group = collections.deque([left.pop()]), []
        while todo:
            c = todo.popleft()
            group.append(c)
            for dx in (-2, -1, 0, 1, 2):
                for dy in (-1, 0, 1):
                    n = (c[0] + dx, c[1] + dy)
                    if n in left:
                        left.discard(n)
                        todo.append(n)
        pts = [p for c in group for p in hits[c]]
        if len(pts) < least:
            continue
        x0, y0, x1, y1 = min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)
        box = (x0, y0, x1 + 1, y1 + 1)
        common = lambda im: "#%02x%02x%02x" % max(im.crop(box).getcolors(1 << 24))[1]
        out.append({"region": [x0, y0, x1 - x0 + 1, y1 - y0 + 1], "points": len(pts), "most_common_colour": {"design": common(a), "build": common(b)}})
    return sorted(out, key=lambda r: (r["region"][1], r["region"][0]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("design"), ap.add_argument("build")
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--mask"), ap.add_argument("--conditions")
    ap.add_argument("--tolerance", type=int, default=24), ap.add_argument("--align", type=int, default=0)
    o = ap.parse_args(argv)
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow is not installed: compare by eye, side by side, and say so", file=sys.stderr)
        return 4
    try:
        if o.conditions:
            wrong = comparable(json.loads(pathlib.Path(o.conditions).read_text(encoding="utf-8")))
            if wrong:
                print("Not comparable. " + "; ".join(wrong))
                return 3
        masks = json.loads(pathlib.Path(o.mask).read_text(encoding="utf-8")) if o.mask else []
        if any(len(m["region"]) != 4 or not str(m.get("why", "")).strip() for m in masks):
            raise ValueError("each mask needs a region and a reason")
        a, b = Image.open(o.design).convert("RGB"), Image.open(o.build).convert("RGB")
        a, b, note = bring(a, b)
        if a is None:
            print("Not comparable. %s. Take the build picture in the window of the design" % note)
            return 3
        dx, dy = shift_of(a, b, min(o.align, 12, a.width // 4, a.height // 4)) if o.align else (0, 0)
        if dx or dy:
            moved = Image.new("RGB", b.size, b.getpixel((0, 0)))
            moved.paste(b, (-dx, -dy))
            b = moved
        if note:                                                # letters drawn at another density differ at every edge
            o.tolerance = max(o.tolerance, 64)
        found = regions(a, b, masks, o.tolerance, blur=2 if note else 1)
        o.out.mkdir(parents=True, exist_ok=True)
        pic = b.convert("L").convert("RGB")
        draw = ImageDraw.Draw(pic)
        for m in masks:
            x, y, w, h = m["region"]
            draw.rectangle((x, y, x + w, y + h), fill=(210, 210, 210))
        for n, r in enumerate(found, 1):
            x, y, w, h = r["region"]
            draw.rectangle((x - 3, y - 3, x + w + 2, y + h + 2), outline=(194, 65, 12), width=2)
            draw.text((x, max(0, y - 15)), str(n), fill=(194, 65, 12))
        pic.save(o.out / "diff.png")
        a.save(o.out / "design.png"), b.save(o.out / "build.png")
        told = {"size": list(a.size), "note": note, "shift": [dx, dy], "tolerance": o.tolerance, "masks": masks, "regions": found, "method": "difference of each colour after a blur of %d, more than the tolerance; touching places joined" % (2 if note else 1)}
        (o.out / "regions.json").write_text(json.dumps(told, indent=1) + "\n", encoding="utf-8")
        draft = {"title": "Design and build", "pictures": {"design": "design.png", "build": "build.png"},
                 "findings": [{"id": "D%d" % n, "level": "S4", "picture": "build", "region": r["region"], "basis": "measured", "seen": "differs here; to be looked at", "expected": "", "actual": ""} for n, r in enumerate(found, 1)]}
        (o.out / "findings.json").write_text(json.dumps(draft, indent=1) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    print("%d places differ%s%s%s. Look at each one: rendering, content and approved deviations are no defects" % (len(found), "; " + note if note else "", "; build shifted by %d, %d" % (dx, dy) if dx or dy else "", "; %d places masked" % len(masks) if masks else ""))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
