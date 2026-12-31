#!/usr/bin/env python3
"""Tests of draw_figures.py.  Run: python tools/test_draw_figures.py"""
import contextlib, io, json, pathlib, sys, tempfile
import draw_figures as d

CSS = "%s { --ink:#111; --soft:#222; --line:#333; --hair:#444; --paper:#fff; --panel:#eee; --accent:#00f; --fill:#00f; --on:#fff; }\n"
ALT = "A box with a word and an arrow that leads to a second box."
GOOD = '== one 200 | %s\nt 20 30 "Title" b\nbox 20 60 100 40 "word" a\nline 124 80 150 80 >\nbox 154 60 100 40 "100" ow\n' % ALT


def run(text, page="![%s](figures/p/one.svg)\n" % ALT, argv=(), colours=None, twice=False):
    with tempfile.TemporaryDirectory() as t:
        root = pathlib.Path(t)
        (root / "docs/pictures").mkdir(parents=True)
        (root / "docs/skills/figures").mkdir(parents=True)
        (root / "docs/pictures/pictures.css").write_text(CSS % ":root" + CSS % ".dark", encoding="utf-8")
        (root / "docs/skills/figures/p.txt").write_text(text, encoding="utf-8")
        (root / "docs/skills/p.md").write_text(page, encoding="utf-8")
        if colours:
            (root / "docs/skills/figures/colours.json").write_text(json.dumps(colours), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            code = d.main(list(argv), root)
            if twice:
                code = d.main(["--check"], root)
        svg = root / "docs/skills/figures/p/one.svg"
        return bool(code), svg.read_text(encoding="utf-8") if svg.is_file() else ""


bad = []
for name, got in [
    ("a good figure is drawn", not run(GOOD)[0] and "<svg" in run(GOOD)[1]),
    ("drawn and checked again", not run(GOOD, twice=True)[0]),
    ("not drawn yet is a fault of the check", run(GOOD, argv=["--check"])[0]),
    ("a text wider than its box", run(GOOD.replace('"word"', '"a sentence far too long for this small box"'))[0]),
    ("no description", run(GOOD.replace(ALT, "short"))[0]),
    ("no page shows it", run(GOOD, page="nothing\n")[0]),
    ("a line through a text", run(GOOD + "line 10 84 190 84\n")[0]),
    ("an own accent is taken", "#0a7" in run(GOOD, colours={"light": {"accent": "#0a7"}, "dark": {}})[1]),
]:
    if not got:
        bad.append(name)
print("FAILED: %s" % bad if bad else "ALL PASSED (8)")
sys.exit(1 if bad else 0)
