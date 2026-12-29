#!/usr/bin/env python3
"""Tests of annotate.py.  Run: python test_annotate.py"""
import copy, json, pathlib, struct, sys, tempfile, xml.dom.minidom as dom, zlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import annotate as a

bad = []


def png(path, w, h):
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress((b"\0" + b"\xff" * w) * h)) + chunk(b"IEND", b""))


GOOD = {"title": "Invented <page>", "pictures": {"now": "p.png"}, "findings": [
    {"id": "V1", "level": "major", "picture": "now", "region": [10, 10, 80, 30], "basis": "measured", "seen": "total & rest have one size", "change": "28 px"},
    {"id": "V2", "level": "S3", "picture": "now", "region": [12, 12, 50, 20], "basis": "estimated", "seen": "x"},
    {"id": "V3", "level": "minor", "seen": "no place known"}]}
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    png(t / "p.png", 400, 200)
    before = (t / "p.png").read_bytes()

    def run(change=lambda d: None, *more):
        d = copy.deepcopy(GOOD)
        change(d)
        (t / "f.json").write_text(json.dumps(d), encoding="utf-8")
        return a.main([str(t / "f.json"), "--out", str(t / "out"), *more])

    def check(name, ok):
        bad.extend([] if ok else [name])

    check("size", a.size(t / "p.png") == (400, 200))
    check("works", run() == 0)
    text = (t / "out/now.svg").read_text()
    tree = dom.parseString(text)
    check("two marks", len(tree.getElementsByTagName("circle")) == 2 and text.count("stroke-dasharray") == 1)
    xs = [float(c.getAttribute("cx")) for c in tree.getElementsByTagName("circle")]
    check("numbers apart", abs(xs[0] - xs[1]) >= 26)
    page = (t / "out/review.html").read_text()
    check("listed, not marked", "not marked" in page and "&lt;page&gt;" in page and "total &amp; rest" in page)
    check("original untouched", (t / "p.png").read_bytes() == before)
    check("one cause, three places", run(lambda d: d["findings"][0].update(also=[[10, 80, 80, 20], [10, 120, 80, 20]])) == 0 and (t / "out/now.svg").read_text().count(">1</text>") == 3 and "3 places, one cause" in (t / "out/review.html").read_text())
    check("a further place outside", run(lambda d: d["findings"][0].update(also=[[10, 190, 80, 20]])) == 2)
    for name, change in (("outside", lambda d: d["findings"][0].update(region=[350, 10, 80, 30])), ("no basis", lambda d: d["findings"][0].pop("basis")), ("twice", lambda d: d["findings"][1].update(id="V1")),
                         ("level", lambda d: d["findings"][0].update(level="bad")), ("picture gone", lambda d: d["pictures"].update(now="q.png")), ("nothing seen", lambda d: d["findings"][0].pop("seen")), ("empty", lambda d: d.update(findings=[]))):
        check(name, run(change) == 2)
print("FAILED: " + ", ".join(bad) if bad else "ALL PASSED")
sys.exit(1 if bad else 0)
