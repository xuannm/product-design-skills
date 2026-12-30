#!/usr/bin/env python3
"""Tests of figma_qa.py on readings made by hand. No Figma file was opened for them; a reading of a real one is judged in evals/figma."""
import contextlib, copy, importlib.util, io, json, pathlib, shutil, sys, tempfile

spec = importlib.util.spec_from_file_location("figma_qa", pathlib.Path(__file__).resolve().with_name("figma_qa.py"))
fq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fq)
TMP = pathlib.Path(tempfile.mkdtemp())
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = fq.main([str(a) for a in args])
    return code, out.getvalue()


def save(name, d):
    (TMP / name).write_text(json.dumps(d))
    return TMP / name


def n(i, name, kind, parent, box, **more):
    return dict({"id": i, "name": name, "type": kind, "parent": parent, "box": box}, **more)


GOOD = {"reader": 1, "pages": [{"id": "0:1", "name": "Screens"}], "roots": ["0:1"], "cut": 0, "nodes": [
    n("0:1", "Screens", "PAGE", None, None),
    n("1:1", "Orders", "FRAME", "0:1", [0, 0, 390, 844], layout="VERTICAL", clips=True, bound=["fills"], links=["1:9"]),
    n("1:2", "Title", "TEXT", "1:1", [20, 20, 200, 40], text="Orders of today", textStyle=True, bound=["fills"]),
    n("1:3", "Row", "INSTANCE", "1:1", [20, 80, 350, 60], main="Row", layout="HORIZONTAL"),
    n("I1:3;2:2", "Name", "TEXT", "1:3", [30, 90, 200, 20], text="Anna", inInstance=True, rawFill=["#111111"]),
    n("1:9", "Order", "FRAME", "0:1", [450, 0, 390, 844], layout="VERTICAL", bound=["fills"]),
    n("1:10", "Heading", "TEXT", "1:9", [470, 20, 200, 40], text="Order 14", textStyle=True, bound=["fills"]),
    n("2:1", "Row", "COMPONENT", "0:1", [900, 0, 350, 60], layout="HORIZONTAL", description="One order", properties=["Name:TEXT"], bound=["fills"]),
    n("2:2", "Name", "TEXT", "2:1", [910, 10, 200, 20], text="Name", textStyle=True, bound=["fills"])]}
code, out = run("check", save("good.json", GOOD), "--wants", "frames=2,components=1")
case("sound screens are silent", code == 0 and "0 failed, 0 warnings, 0 not checked, 0 notes" in out, out)
case("what lies in an instance is judged with its component", "FGQ-04" not in out, out)


def fault(name, code_wanted, words, change, level="FAIL", args=()):
    d = copy.deepcopy(GOOD)
    change({x["id"]: x for x in d["nodes"]}, d)
    code, out = run("check", save("x.json", d), *args)
    case(name, any(l.startswith(level) and code_wanted in l and words in l for l in out.splitlines()) and code == (1 if level == "FAIL" else 0), out)


def flat(i, d):
    d["nodes"] = [i["0:1"], i["1:1"], n("1:5", "shot", "RECTANGLE", "1:1", [0, 0, 390, 844], image=True)]


fault("a screenshot in a frame is no screen", "FGQ-01", "a picture of a screen", flat)
fault("parts without automatic layout", "FGQ-02", "without automatic layout", lambda i, d: i["1:1"].update(layout="NONE"), "WARN")
fault("a group that holds text", "FGQ-02", "group", lambda i, d: d["nodes"].extend([n("1:6", "Total", "GROUP", "1:1", [0, 0, 9, 9]), n("1:7", "Sum", "TEXT", "1:6", [0, 0, 9, 9], text="12", textStyle=True)]), "WARN")
fault("names nobody gave", "FGQ-03", "born with", lambda i, d: i["1:1"].update(name="Frame 12"), "WARN")
fault("colours outside of the system", "FGQ-04", "#ff0000", lambda i, d: i["1:2"].update(rawFill=["#ff0000"]), "WARN")
fault("texts without style", "FGQ-05", "1 of 3 texts", lambda i, d: i["1:2"].pop("textStyle"), "WARN")
fault("a font that is not there", "FGQ-06", "font", lambda i, d: i["1:2"].update(missingFont=True))
fault("text that is cut", "FGQ-07", "px of the text", lambda i, d: i["1:2"].update(box=[20, 20, 500, 40]))
fault("text that shortens itself on purpose is a note", "FGQ-07", "px", lambda i, d: i["1:2"].update(box=[20, 20, 500, 40], truncates=True), "NOTE")
fault("a link to a frame that is gone", "FGQ-09", "not there", lambda i, d: i["1:1"].update(links=["gone"]))
fault("three frames alike that are no component", "FGQ-08", "3 frames", lambda i, d: d["nodes"].extend(x for k in range(3) for x in (n("5:%d" % k, "Card", "FRAME", "1:1", [0, 0, 9, 9], layout="VERTICAL"), n("6:%d" % k, "A", "TEXT", "5:%d" % k, [0, 0, 9, 9], text="A", textStyle=True), n("7:%d" % k, "B", "TEXT", "5:%d" % k, [0, 0, 9, 9], text="B", textStyle=True))), "WARN")
fault("variants without property names", "FGQ-08", "property=value", lambda i, d: d["nodes"].extend([n("8:1", "Button", "COMPONENT_SET", "0:1", [0, 0, 9, 9], description="x", properties=[]), n("8:2", "Button big", "COMPONENT", "8:1", [0, 0, 9, 9])]))
fault("two equal variants", "FGQ-08", "the same", lambda i, d: d["nodes"].extend([n("8:1", "Button", "COMPONENT_SET", "0:1", [0, 0, 9, 9], description="x", properties=[]), n("8:2", "Size=M", "COMPONENT", "8:1", [0, 0, 9, 9]), n("8:3", "Size=M", "COMPONENT", "8:1", [0, 0, 9, 9])]))
fault("an instance without its component", "FGQ-08", "gone", lambda i, d: i["1:3"].update(main=None))
fault("sample text", "FGQ-10", "sample", lambda i, d: i["1:2"].update(text="Lorem ipsum dolor"), "WARN")
fault("a mark of unfinished work", "FGQ-10", "worked on", lambda i, d: i["1:1"].update(placeholder=True))
fault("fewer screens than announced", "FGQ-11", "2 found, 4 announced", lambda i, d: None, args=("--wants", "frames=4"))
fault("a reading that was cut is not called complete", "FGQ-00", "was cut", lambda i, d: d.update(cut=50), "NOT CHECKED")

b = copy.deepcopy(GOOD)
i = {x["id"]: x for x in b["nodes"]}
i["1:2"].update(text="Orders", box=[20, 20, 90, 40])
i["1:3"].update(box=[20, 70, 350, 60])
i["I1:3;2:2"].update(box=[30, 80, 200, 20])
code, out = run("compare", save("a.json", GOOD), save("b.json", b), "--allowed", "1:2")
r = json.loads(out)
case("the change that was allowed, and what only moved with it", code == 0 and r["changed"]["1:2"]["what"]["text"] == ["Orders of today", "Orders"] and [x["how"] for x in r["outside"]] == ["moved or resized with the rest"], out)
i["1:10"].update(text="Changed too")
b["nodes"] = [x for x in b["nodes"] if x["id"] != "2:2"]
code, out = run("compare", TMP / "a.json", save("b.json", b), "--allowed", "1:2")
r = json.loads(out)
case("a change elsewhere and a removed layer are found", code == 1 and {(x["node"], x["how"]) for x in r["outside"]} >= {("1:10", "changed"), ("2:2", "removed")}, out)
code, out = run("compare", TMP / "a.json", save("cut.json", dict(GOOD, cut=3)))
case("two readings of which one was cut prove nothing", code == 1 and json.loads(out)["cut"], out)
case("no reading, no result", run("check", TMP / "none.json")[0] == 2 and run("check", save("e.json", {"nodes": []}))[0] == 2 and run("check", TMP / "a.json", "--wants", "beauty=3")[0] == 2)
code_js = pathlib.Path(__file__).resolve().with_name("figma_read.js").read_text()
import re
case("the reader holds no call that changes a file", not re.search(r"\.(create\w*|set(?!CurrentPageAsync)\w+|append\w*|insert\w*|remove|resize\w*|detach\w*|combineAs\w+|import\w+|delete\w*)\(", code_js) and not re.search(r"\bn\.\w+\s*=[^=]", code_js))
d = copy.deepcopy(GOOD)
d["nodes"][3].update(type="FRAME", detached=True)
d["nodes"][2].update(resize="NONE", sizing=["FIXED", "FIXED"])
d["nodes"].append(n("1:80", "Button", "COMPONENT_SET", "0:1", [0, 900, 400, 400], variants=96, description="x", properties=["size:VARIANT"]))
code, out = run("check", save("more.json", d))
case("detached, a text that cannot grow, very many variants", all(c in out for c in ("FGQ-12", "FGQ-13", "FGQ-14")), out)

# ---- what the second reader gives: instances in one row, faults measured in the file, several answers
R2 = {"reader": 2, "cut": 0, "next": [], "nodes": [n("0:1", "Page", "PAGE", None, None), n("1:1", "Orders / Default", "FRAME", "0:1", [0, 0, 390, 800], layout="VERTICAL"),
      n("1:2", "Title", "TEXT", "1:1", [20, 20, 200, 30], text="Orders of today", textStyle="Title"), n("1:3", "Order row", "INSTANCE", "1:1", [20, 60, 350, 60], main="Order row", words=["Soup", "€ 6"])]}
code, out = run("check", save("r2.json", R2))
case("a sound reading of the second reader has no warning", code == 0 and "WARN" not in out and "FAIL" not in out, out)


def second(name, rule, words, change, level="FAIL"):
    d = copy.deepcopy(R2)
    change({x["id"]: x for x in d["nodes"]}, d)
    out = run("check", save("s.json", d))[1]
    case(name, any(x.startswith(level) and rule in x and words in x for x in out.splitlines()), out)


second("words higher than their box", "FGQ-07", "18 px higher", lambda i, d: i["1:2"].update(spills=18))
second("text outside of the card that cuts it", "FGQ-07", "outside of Card", lambda i, d: i["1:2"].update(outside=[206, "Card"]))
second("changed by hand on the instance", "FGQ-15", "fills", lambda i, d: i["1:3"].update(byHand=["fills"]), "WARN")
second("sample text in an instance", "FGQ-10", "Label", lambda i, d: i["1:3"].update(words=["Label"]), "WARN")
second("a hidden layer left in a screen", "FGQ-16", "hidden", lambda i, d: i["1:2"].update(hidden=True), "NOTE")
second("one careless screen among good ones", "FGQ-03", "2 of 2", lambda i, d: d["nodes"].extend([n("9:1", "Frame 12", "FRAME", "0:1", [900, 0, 390, 800], layout="VERTICAL"), n("9:2", "Rectangle 4", "RECTANGLE", "9:1", [900, 0, 9, 9])] + [n("8:%d" % k, "Line of order", "RECTANGLE", "1:1", [0, k, 9, 9]) for k in range(40)]), "WARN")
first, rest = dict(R2, nodes=R2["nodes"][:3], next=[["1:3", "1:1"]], cut=1), dict(R2, nodes=[R2["nodes"][0], R2["nodes"][3]])
code, out = run("check", save("p1.json", first))
case("one part alone is not complete", "NOT CHECKED" in out and "FGQ-00" in out, out)
code, out = run("check", TMP / "p1.json", save("p2.json", rest))
case("both parts together are", code == 0 and "FGQ-00" not in out, out)
code, out = run("join", TMP / "whole.json", TMP / "p1.json", TMP / "p2.json")
case("joined, they compare as equal with one reading", code == 0 and json.loads(run("compare", TMP / "whole.json", TMP / "r2.json", "--allowed", "1:2")[1])["changed"] == {})
d = copy.deepcopy(R2)
for x in d["nodes"][1:]:
    x["box"][0] += 500
code, out = run("compare", TMP / "r2.json", save("moved.json", d))
case("a screen moved on the canvas: only itself, nothing inside", set(json.loads(out)["changed"]) == {"1:1"}, out)
case("readings of two readers are not mixed", run("compare", TMP / "a.json", TMP / "r2.json")[0] == 2 and run("check", TMP / "a.json", TMP / "p2.json")[0] == 2)
shutil.rmtree(TMP)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
