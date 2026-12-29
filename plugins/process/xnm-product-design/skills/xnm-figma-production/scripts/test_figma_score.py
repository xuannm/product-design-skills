#!/usr/bin/env python3
"""Tests of figma_score.py on readings made by hand. No Figma file was opened for them."""
import copy, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import figma_score as s

bad = []
n = lambda i, name, kind, parent, **m: dict({"id": i, "name": name, "type": kind, "parent": parent, "box": [0, 0, 100, 40]}, **m)
D = {"nodes": [n("0:1", "Screens", "PAGE", None), n("1:1", "Orders", "FRAME", "0:1", layout="VERTICAL", bound=["fills"], links=["1:9"]), n("1:2", "Title", "TEXT", "1:1", text="Orders", resize="HEIGHT", bound=["fills"], textStyle=True),
               n("1:3", "Row", "INSTANCE", "1:1", main="Row"), n("1:9", "Detail", "FRAME", "0:1", layout="VERTICAL"), n("1:10", "Name", "TEXT", "1:9", text="Anna", resize="HEIGHT", bound=["fills"], textStyle=True), n("1:11", "Sum", "TEXT", "1:9", text="4", resize="WIDTH_AND_HEIGHT", bound=["fills"], textStyle=True)]}


def check(name, ok, seen=""):
    bad.extend([] if ok else ["%s: %s" % (name, seen)])


r = s.score(D)
check("sound file", r["points"] == 100 and r["areas"]["system"]["state"] == "not looked at" and r["looked_at"] == 71, r)
x = copy.deepcopy(D)
x["nodes"][4].pop("layout"); x["nodes"][5]["rawFill"] = ["#111111"]; x["nodes"][6]["resize"] = "NONE"
q = s.score(x)
check("faults lower their areas only", q["areas"]["layout"]["good"] == 1 and q["areas"]["variables"]["good"] == 3 and q["areas"]["content"]["good"] == 2 and q["areas"]["components"]["good"] == 1 and q["points"] < 100, q)
check("meant is not counted", s.score(x, meant={"1:9": "map", "1:10": "x", "1:11": "x"})["points"] == 100)
y = copy.deepcopy(D); y["nodes"][3]["type"] = "FRAME"; y["nodes"][3]["detached"] = True
check("detached", s.score(y)["areas"]["components"]["good"] == 0, s.score(y))
z = copy.deepcopy(D); z["nodes"][1]["links"] = ["gone"]
check("a dead link", s.score(z)["areas"]["interaction"]["good"] == 0 and s.score(z)["failed"])
r = s.score(D, also={"system": {"good": 1, "of": 2, "seen": "x"}, "interaction": {"skip": "not applicable", "why": "no prototype"}})
check("by hand and left out", r["areas"]["system"]["state"] == "by hand" and r["areas"]["interaction"]["state"] == "not applicable" and r["points"] < 100, r)
only = {"nodes": [n("1:1", "A", "FRAME", None), n("1:2", "B", "TEXT", "1:1", resize="HEIGHT")]}
check("too little for a sum", s.score(only)["points"] is None, s.score(only))
for name, call in (("by hand without what was seen", lambda: s.score(D, also={"system": {"good": 1, "of": 2}})), ("unknown area", lambda: s.score(D, also={"beauty": {}})), ("weights", lambda: s.score(D, weights={"files": 100}))):
    try:
        call(); check(name, False)
    except ValueError:
        pass
print("FAILED:\n" + "\n".join(bad) if bad else "ALL PASSED")
sys.exit(1 if bad else 0)
