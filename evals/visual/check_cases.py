#!/usr/bin/env python3
"""Check the material for visual work: form of the cases, the weak and corrected pairs, the three concepts that are one, and stored results.

  python evals/visual/check_cases.py             form, and the concept check
  python evals/visual/check_cases.py --render    also open the pairs in a browser and measure them (needs playwright with Chromium)

It runs no model and judges no look."""
import contextlib, importlib.util, io, json, pathlib, re, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


def load(skill, script):
    path = next(ROOT.glob("plugins/*/*/skills/%s/scripts/%s.py" % (skill, script)))
    spec = importlib.util.spec_from_file_location(script, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
FIELDS = {"id", "set", "domain", "mode", "explore", "views", "request", "facts", "must", "material"}
case("every case has exactly its fields", all(set(c) == FIELDS and c["facts"] and c["must"] and c["request"] for c in data), [c.get("id") for c in data])
case("at least twelve interfaces of twelve kinds, half of them held out", len(data) >= 12 and len({c["domain"] for c in data}) == len(data) and sum(c["set"] == "held-out" for c in data) * 2 >= len(data))
case("all three modes and the choice of three concepts occur", {"brief", "reference", "existing"} <= {c["mode"].split()[0] for c in data} and sum(c["explore"] for c in data) >= 2)
case("windows are sizes, and the material exists", all(re.fullmatch(r"\d+x\d+", v) for c in data for v in c["views"]) and all((HERE / "material" / m).is_file() for c in data for m in c["material"]))
more = json.loads((HERE / "cases-2.json").read_text(encoding="utf-8"))["cases"]
case("the second set has the same form", all(set(c) == FIELDS and c["facts"] and len(c["must"]) == 3 and c["request"] for c in more), [c.get("id") for c in more])
case("at least twenty-four, half of them held out, no code twice", len(more) >= 24 and sum(c["set"] == "held-out" for c in more) * 2 >= len(more) and len({c["id"] for c in data + more}) == len(data) + len(more))
case("the kinds that have to occur do occur", all(any(w in c["domain"] or w in c["mode"] for c in more) for w in ("typography", "dense", "very little", "nothing there", "wrong emphasis", "fixed brand", "several languages", "light and dark", "existing system", "concept", "older", "many windows")))
case("its windows are sizes, and its material exists", all(re.fullmatch(r"\d+x\d+", v) for c in more for v in c["views"]) and all((HERE / "material" / m).is_file() for c in more for m in c["material"]))
pairs = json.loads((HERE / "pairs" / "pairs.json").read_text(encoding="utf-8"))
codes = set(re.findall(r"GEN-\d\d", next(ROOT.glob("plugins/*/*/skills/xnm-visual-design-review/references/generic-patterns.md")).read_text(encoding="utf-8")))
case("the codes that a reviewer should name exist", all(set(p["by_eye"]) <= codes for p in pairs["pairs"]))
check, out = load("xnm-art-direction", "concept_check"), io.StringIO()
with contextlib.redirect_stdout(out):
    code = check.main([str(HERE / "pairs" / f) for f in pairs["colour_only"]])
case("three concepts that differ in colour and corners only are called one design", code == 1 and out.getvalue().count("ONE DESIGN") == 3, out.getvalue())
for f in sorted((ROOT / "evals" / "results").glob("*visual*/votes*.json")):
    v = json.loads(f.read_text(encoding="utf-8"))
    ids = {c["id"] for c in data + more}
    good = all(x["case"] in ids and x["left"] in ("before", "after") and x["right"] in ("before", "after") and x["left"] != x["right"] and x["choice"] in ("left", "right", "none") and x["reason"].strip() for x in v["votes"])
    case("%s/%s: every vote names case, sides, choice and reason" % (f.parent.name, f.name), good)
if "--render" in sys.argv:
    pc = load("xnm-browser-check", "page_check")
    for p in pairs["pairs"]:
        for side in ("weak", "corrected"):
            with tempfile.TemporaryDirectory() as t:
                with contextlib.redirect_stdout(io.StringIO()) as o:
                    code = pc.main([str(HERE / "pairs" / p[side]), "--view", "desktop,mobile", "--out", t])
                if code == 3:
                    case("%s, %s: opened in a browser" % (p["id"], side), False, o.getvalue())
                    continue
                r = json.loads((pathlib.Path(t) / "report.json").read_text(encoding="utf-8"))
            seen = {f["check"] for f in r["findings"] if f["status"] in ("fail", "warning")}
            case("%s, %s: %s" % (p["id"], side, "the planted faults are measured" if side == "weak" else "none of them is left, and no new one"), set(p["measured"]) <= seen if side == "weak" else not seen, sorted(seen))
else:
    print("not run: the pairs were not opened in a browser (--render)")
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
