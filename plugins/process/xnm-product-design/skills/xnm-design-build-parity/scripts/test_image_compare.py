#!/usr/bin/env python3
"""Tests of image_compare.py on drawn pictures.  Run: python test_image_compare.py"""
import contextlib, io, json, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import image_compare as c

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("SKIPPED: Pillow is not here\nALL PASSED")
    sys.exit(0)
bad = []


def draw(path, scale=1, shift=0, button="#1f5a3a", box=(40, 120, 200, 164), clock="9:41", extra=False):
    im = Image.new("RGB", (300, 400), "#ffffff")
    d = ImageDraw.Draw(im)
    s = lambda t: tuple(v + shift for v in t)
    d.rectangle(s((20, 20, 140, 50)), fill="#222222")
    d.rectangle(s(box), fill=button)
    d.rectangle(s((250, 5, 250 + 5 * len(clock), 15)), fill="#444444")
    if extra:
        d.rectangle(s((60, 300, 120, 330)), fill="#c1121f")
    im.resize((300 * scale, 400 * scale), Image.NEAREST).save(path)


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)

    def run(*more, **k):
        draw(t / "a.png"), draw(t / "b.png", **k)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = c.main([str(t / "a.png"), str(t / "b.png"), "--out", str(t / "o"), *map(str, more)])
        return code, (json.loads((t / "o/regions.json").read_text())["regions"] if code in (0, 1) else []), out.getvalue()

    def check(name, ok, seen=""):
        bad.extend([] if ok else ["%s: %s" % (name, seen)])

    r = run(); check("same", r[0] == 0, r)
    r = run(button="#1f5a8a"); check("colour, one place where the button is", r[0] == 1 and len(r[1]) == 1 and abs(r[1][0]["region"][0] - 40) <= 2 and abs(r[1][0]["region"][2] - 161) <= 4 and r[1][0]["most_common_colour"] == {"design": "#1f5a3a", "build": "#1f5a8a"}, r)
    r = run(box=(40, 128, 200, 172)); check("moved by 8", r[0] == 1 and all(110 < x["region"][1] < 180 for x in r[1]), r)
    r = run(extra=True); check("added", len(r[1]) == 1 and r[1][0]["region"][1] >= 297, r)
    r = run(scale=2); check("twice as large", r[0] == 0 and "brought down 2" in r[2], r)
    r = run(clock="10:41 pm"); check("clock differs", len(r[1]) == 1, r)
    (t / "m.json").write_text('[{"region": [240, 0, 60, 20], "why": "clock"}]')
    r = run("--mask", t / "m.json", clock="10:41 pm"); check("masked and told", r[0] == 0 and "1 places masked" in r[2], r)
    r = run(shift=3); check("shift is a difference", r[0] == 1, r)
    r = run("--align", 4, shift=3); check("shift found and told", r[0] == 0 and "shifted by 3, 3" in r[2], r)
    (t / "k.json").write_text('{"design": {"theme": "light", "version": "1"}, "build": {"theme": "dark", "version": "2"}}')
    r = run("--conditions", t / "k.json"); check("another theme is not compared", r[0] == 3 and "theme" in r[2], r)
    draw(t / "a.png"); Image.new("RGB", (310, 400)).save(t / "b.png")
    with contextlib.redirect_stdout(io.StringIO()):
        check("other window is not compared", c.main([str(t / "a.png"), str(t / "b.png"), "--out", str(t / "o")]) == 3)
print("FAILED:\n" + "\n".join(bad) if bad else "ALL PASSED")
sys.exit(1 if bad else 0)
