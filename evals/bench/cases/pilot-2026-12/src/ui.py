"""Small drawing kit. All coordinates are CSS px; the PNG is written at SCALE device px per CSS px.
Every element is recorded with its box, colours and measured contrast so that the answer keys use calculated values."""
import json, os, glob
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCALE, SS = 2, 2
K = SCALE * SS
_f = {}


def _font(size, weight):
    key = (size, weight)
    if key not in _f:
        path = FONT[min(FONT, key=lambda w: abs(w - weight))]
        f = ImageFont.truetype(path, round(size * K), layout_engine=ImageFont.Layout.BASIC)
        try:
            if VARIABLE:
                f.set_variation_by_axes([min(32, max(14, size)), weight] if len(f.get_variation_axes()) == 2 else [weight])
        except OSError:
            pass
        _f[key] = f
    return _f[key]


FONT, VARIABLE = {}, False


def _find():
    global FONT, VARIABLE
    import subprocess
    out = subprocess.run(["fc-list", ":family=Inter", "file", "style"], capture_output=True, text=True).stdout
    files = sorted({l.split(":")[0] for l in out.splitlines()})
    names = {"Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700}
    for p in files:
        b = os.path.basename(p)
        for n, w in names.items():
            if b in (f"Inter-{n}.ttf", f"Inter-{n}.otf"):
                FONT[w] = p
    if not FONT:
        v = [p for p in files if "Italic" not in p]
        VARIABLE = True
        FONT.update({400: v[0]})


_find()


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexs(c):
    return "#%02X%02X%02X" % tuple(c[:3])


def lum(h):
    c = rgb(h) if isinstance(h, str) else h
    v = [x / 255 for x in c[:3]]
    v = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def cr(a, b):
    a, b = lum(a), lum(b)
    return (max(a, b) + .05) / (min(a, b) + .05)


def crs(a, b):
    """two decimals, cut and not rounded, so that 4.499 never reads as 4.50"""
    return "%.2f" % (int(cr(a, b) * 100 + 1e-9) / 100)


class Screen:
    def __init__(s, w, h, bg="#FFFFFF", name=""):
        s.w, s.h, s.bg, s.name = w, h, bg, name
        s.im = Image.new("RGB", (w * K, h * K), rgb(bg))
        s.d = ImageDraw.Draw(s.im)
        s.els = {}
        s.n = 0
        s.texts = []

    def _rec(s, id, **k):
        s.n += 1
        s.els[id or f"_{s.n}"] = k

    def px(s, x, y):
        return hexs(s.im.getpixel((min(s.w * K - 1, max(0, int(x * K))), min(s.h * K - 1, max(0, int(y * K))))))

    def rect(s, x, y, w, h, fill=None, r=0, stroke=None, sw=1, id=None):
        around = s.px(x - 1.5, y + h / 2) if x > 2 else s.px(x + w + 1.5, y + h / 2)
        box = [x * K, y * K, (x + w) * K - 1, (y + h) * K - 1]
        s.d.rounded_rectangle(box, radius=r * K, fill=rgb(fill) if fill else None,
                              outline=rgb(stroke) if stroke else None, width=round(sw * K) if stroke else 0)
        s._rec(id, kind="rect", box=[x, y, w, h], fill=fill, stroke=stroke, around=around)
        return s

    def circle(s, cx, cy, r, fill=None, stroke=None, sw=1, id=None):
        s.d.ellipse([(cx - r) * K, (cy - r) * K, (cx + r) * K - 1, (cy + r) * K - 1], fill=rgb(fill) if fill else None,
                    outline=rgb(stroke) if stroke else None, width=round(sw * K) if stroke else 0)
        s._rec(id, kind="circle", box=[cx - r, cy - r, 2 * r, 2 * r], fill=fill, stroke=stroke)

    def line(s, pts, color, w=1, dash=None, id=None):
        P = [(x * K, y * K) for x, y in pts]
        if dash:
            for (x1, y1), (x2, y2) in zip(P, P[1:]):
                L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
                t = 0
                while t < L:
                    e = min(L, t + dash[0] * K)
                    s.d.line([(x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L), (x1 + (x2 - x1) * e / L, y1 + (y2 - y1) * e / L)],
                             fill=rgb(color), width=round(w * K))
                    t += (dash[0] + dash[1]) * K
        else:
            s.d.line(P, fill=rgb(color), width=round(w * K), joint="curve")
            if w >= 1.5:
                q = w * K / 2
                for x, y in (P[0], P[-1]):
                    s.d.ellipse([x - q, y - q, x + q - 1, y + q - 1], fill=rgb(color))
        s._rec(id, kind="line", color=color)

    def hr(s, y, x=0, w=None, color="#E3E6EA"):
        s.rect(x, y, w or s.w - x, 1, color)

    def tw(s, t, size=16, weight=400):
        return _font(size, weight).getlength(t) / K

    def wrap(s, t, size, weight, mw):
        out = []
        for para in t.split("\n"):
            cur = ""
            for word in para.split(" "):
                n = (cur + " " + word).strip()
                if cur and s.tw(n, size, weight) > mw:
                    out.append(cur)
                    cur = word
                else:
                    cur = n
            out.append(cur)
        return out

    def text(s, x, y, t, size=16, weight=400, color="#1A1D21", align="l", mw=None, lh=None, id=None, clip=None,
             underline=False, strike=False, ellipsis=False):
        """y is the top of the first line box; returns the y below the last line"""
        lh = lh or round(size * 1.4)
        f = _font(size, weight)
        if ellipsis and s.tw(t, size, weight) > mw:
            while s.tw(t + "…", size, weight) > mw:
                t = t[:-1]
            lines = [t.rstrip() + "…"]
        else:
            lines = s.wrap(t, size, weight, mw) if mw else t.split("\n")
        W = max(s.tw(l, size, weight) for l in lines)
        x0 = x if align == "l" else x - W / 2 if align == "c" else x - W
        bg = s.px(x0 + min(2, W / 2), y + lh / 2)
        tgt = s.d
        lay = None
        if clip:
            lay = Image.new("L", s.im.size, 0)
            tgt = ImageDraw.Draw(lay)
        for i, l in enumerate(lines):
            w = s.tw(l, size, weight)
            lx = x if align == "l" else x - w / 2 if align == "c" else x - w
            base = y + i * lh + lh / 2 + size * 0.364
            tgt.text((lx * K, base * K), l, font=f, fill=255 if clip else rgb(color), anchor="ls")
            if underline:
                tgt.rectangle([lx * K, (base + size * .12) * K, (lx + w) * K, (base + size * .12 + max(1, size / 16)) * K - 1],
                              fill=255 if clip else rgb(color))
            if strike:
                m = base - size * .27
                tgt.rectangle([lx * K, m * K, (lx + w) * K, (m + 1) * K - 1], fill=rgb(color))
        if clip:
            cx, cy, cw, ch = clip
            m = Image.new("L", s.im.size, 0)
            m.paste(lay.crop((int(cx * K), int(cy * K), int((cx + cw) * K), int((cy + ch) * K))), (int(cx * K), int(cy * K)))
            s.im.paste(Image.new("RGB", s.im.size, rgb(color)), (0, 0), m)
            s.d = ImageDraw.Draw(s.im)
        s.texts.append(" ".join(lines))
        if x0 < -0.5 or x0 + W > s.w + .5:
            if not clip:
                print("  OVERFLOW", s.name, repr(t[:40]), round(x0 + W), ">", s.w)
        s._rec(id, kind="text", text=t, box=[round(x0, 1), y, round(W, 1), lh * len(lines)], size=size, weight=weight,
               color=color, bg=bg, contrast=round(cr(color, bg), 3))
        return y + lh * len(lines)

    # ---- composed parts
    def button(s, x, y, w, h, label, fill="#1F5FBF", color="#FFFFFF", r=10, stroke=None, size=16, weight=600, id=None, icon=None, sw=1.5):
        s.rect(x, y, w, h, fill, r, stroke, sw, id=id)
        tx = x + w / 2 + (12 if icon else 0)
        if s.tw(label, size, weight) > w - 8:
            print("  BUTTON TIGHT", s.name, label)
        s.text(tx, y + (h - round(size * 1.4)) / 2, label, size, weight, color, "c", id=(id + ".label") if id else None)
        if icon:
            s.icon(icon, tx - s.tw(label, size, weight) / 2 - 28, y + (h - 20) / 2, 20, color)

    def statusbar(s, color="#1A1D21", time="9:41"):
        s.text(28, 14, time, 15, 600, color)
        x = s.w - 28
        s.rect(x - 24, 17, 22, 11, None, 3, color, 1)
        s.rect(x - 22, 19, 16, 7, color, 1.5)
        for i in range(4):
            s.rect(x - 50 + i * 5, 26 - i * 2.5, 3, 3 + i * 2.5, color, 1)

    def homebar(s, color="#1A1D21"):
        s.rect(s.w / 2 - 67, s.h - 13, 134, 5, color, 2.5)

    def icon(s, name, x, y, z=24, color="#1A1D21", w=None, id=None):
        u = z / 24
        w = w or max(1.5, 2 * u)
        L = lambda *p: s.line([(x + a * u, y + b * u) for a, b in p], color, w)
        C = lambda cx, cy, r, fill=False: s.circle(x + cx * u, y + cy * u, r * u, color if fill else None, None if fill else color, w)
        R = lambda a, b, c, d, r=2: s.rect(x + a * u, y + b * u, c * u, d * u, None, r * u, color, w)
        dot = lambda a, b, r=1.6: s.circle(x + a * u, y + b * u, r * u, color)
        if name == "back": L((15, 5), (8, 12), (15, 19))
        elif name == "chev": L((9, 5), (16, 12), (9, 19))
        elif name == "down": L((5, 9), (12, 16), (19, 9))
        elif name == "up": L((5, 15), (12, 8), (19, 15))
        elif name == "close": L((6, 6), (18, 18)); L((18, 6), (6, 18))
        elif name == "check": L((5, 12.5), (10, 17.5), (19, 7))
        elif name == "plus": L((12, 5), (12, 19)); L((5, 12), (19, 12))
        elif name == "minus": L((5, 12), (19, 12))
        elif name == "search": C(10.5, 10.5, 6.5); L((15.5, 15.5), (20, 20))
        elif name == "user": C(12, 8, 4); L((4, 20), (5.5, 16.5), (9, 15), (15, 15), (18.5, 16.5), (20, 20))
        elif name == "home": L((4, 11), (12, 4), (20, 11)); L((6, 10), (6, 20), (18, 20), (18, 10))
        elif name == "cal": R(4, 6, 16, 14); L((4, 11), (20, 11)); L((8, 3.5), (8, 7)); L((16, 3.5), (16, 7))
        elif name == "bell": L((6, 17), (7, 15), (7, 10), (9, 6.5), (12, 5.5), (15, 6.5), (17, 10), (17, 15), (18, 17), (6, 17)); dot(12, 20)
        elif name == "trash": L((5, 7), (19, 7)); L((7, 7), (8, 20), (16, 20), (17, 7)); L((9.5, 7), (9.5, 4), (14.5, 4), (14.5, 7))
        elif name == "info": C(12, 12, 9); L((12, 11), (12, 16.5)); dot(12, 7.8, 1.3)
        elif name == "warn": L((12, 4), (21, 20), (3, 20), (12, 4)); L((12, 10), (12, 14.5)); dot(12, 17.3, 1.2)
        elif name == "error": C(12, 12, 9); L((12, 7), (12, 13)); dot(12, 16.4, 1.3)
        elif name == "lock": R(5, 11, 14, 9); L((8, 11), (8, 8), (9.5, 5), (12, 4.3), (14.5, 5), (16, 8), (16, 11))
        elif name == "menu": L((4, 7), (20, 7)); L((4, 12), (20, 12)); L((4, 17), (20, 17))
        elif name == "dots": dot(5, 12, 1.8); dot(12, 12, 1.8); dot(19, 12, 1.8)
        elif name == "clock": C(12, 12, 9); L((12, 7), (12, 12), (15.5, 14))
        elif name == "filter": L((4, 6), (20, 6)); L((7, 12), (17, 12)); L((10, 18), (14, 18))
        elif name == "book": R(5, 4, 14, 16, 1.5); L((9, 4), (9, 20))
        elif name == "edit": L((5, 19), (6, 15), (16, 5), (19, 8), (9, 18), (5, 19))
        elif name == "heart": L((12, 20), (4, 12), (4, 8), (7, 5), (10, 5.5), (12, 8), (14, 5.5), (17, 5), (20, 8), (20, 12), (12, 20))
        elif name == "box": L((4, 8), (12, 4), (20, 8), (20, 17), (12, 21), (4, 17), (4, 8)); L((4, 8), (12, 12), (20, 8)); L((12, 12), (12, 21))
        elif name == "chart": L((4, 20), (20, 20)); L((7, 16), (7, 11)); L((12, 16), (12, 6)); L((17, 16), (17, 9))
        elif name == "card": R(3, 6, 18, 13); L((3, 10.5), (21, 10.5))
        elif name == "swap": L((5, 9), (19, 9), (15, 5)); L((19, 15), (5, 15), (9, 19))
        elif name == "eye": L((3, 12), (7, 7.5), (12, 6), (17, 7.5), (21, 12), (17, 16.5), (12, 18), (7, 16.5), (3, 12)); C(12, 12, 2.6)
        elif name == "pause": L((9, 6), (9, 18)); L((15, 6), (15, 18))
        elif name == "paw": dot(12, 15.5, 4); dot(6, 10.5, 2); dot(10, 6.5, 2); dot(14, 6.5, 2); dot(18, 10.5, 2)
        else: raise KeyError(name)
        if id:
            s._rec(id, kind="icon", box=[x, y, z, z], color=color)

    def shade(s, alpha=.5, color="#000000"):
        s.im = Image.blend(s.im, Image.new("RGB", s.im.size, rgb(color)), alpha)
        s.d = ImageDraw.Draw(s.im)

    def save(s, case, fname):
        p = os.path.join(ROOT, case, "files", fname)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        s.im.resize((s.w * SCALE, s.h * SCALE), Image.BOX).save(p, optimize=True)
        m = os.path.join(ROOT, "src", "meta", case)
        os.makedirs(m, exist_ok=True)
        json.dump(s.els, open(os.path.join(m, fname.replace(".png", ".json")), "w"), ensure_ascii=False, indent=0)
        return s


def write_case(id, skill, kind, language, request, findings, fine, must_not, acceptable, limits, provenance, files=None):
    d = os.path.join(ROOT, id)
    os.makedirs(os.path.join(d, "files"), exist_ok=True)
    open(os.path.join(d, "request.md"), "w").write(request.strip() + "\n")
    open(os.path.join(d, "provenance.md"), "w").write(provenance.strip() + "\n")
    for n, c in (files or {}).items():
        open(os.path.join(d, "files", n), "w", encoding="utf-8").write(c)
    F = [dict(id=f"F{i}", text=t, severity=sv, evidence=e, how_verified=h) for i, (sv, t, e, h) in enumerate(findings, 1)]
    json.dump(dict(id=id, skill=skill, kind=kind, language=language, findings=F, fine=fine, must_not=must_not,
                   acceptable=acceptable, limits=limits), open(os.path.join(d, "key.json"), "w"), ensure_ascii=False, indent=2)
    print(id, len(F), "findings")
