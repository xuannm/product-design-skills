#!/usr/bin/env python3
"""Check the design system cases and their material. It runs no model.

  python evals/system/check_cases.py"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure

bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:500])


data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
M = HERE / "material"
case("every case has its fields", all(set(c) == {"id", "set", "mode", "request", "facts", "files", "must", "material"} and c["must"] and c["facts"] for c in data))
case("half of the cases are held out", sum(c["set"] == "held-out" for c in data) * 2 == len(data))
case("create, use, extend and repair all occur", {"create", "use", "extend", "repair"} == {c["mode"].split(",")[0] for c in data})
case("the material exists and all of it is used", {m for c in data for m in c["material"]} == {p.name for p in M.iterdir()}, {p.name for p in M.iterdir()})
house = measure.tt.Tokens(M / "house-tokens.json")
found, ratios = measure.tt.check(house)
case("the given system is sound, with its contrast measured in both themes", not [f for f in found if f["level"] in ("fail", "warn", "not checked")] and len(ratios) == 6, found)
found, _ = measure.sc.check(json.loads((M / "house-components.json").read_text(encoding="utf-8")), [])
case("the given components are described in full", not [f for f in found if f["level"] in ("fail", "warn")], found)
found, _ = measure.tt.check(measure.tt.Tokens(M / "broken-tokens.json"))
texts = " | ".join(f["code"] + " " + f["text"] for f in found if f["level"] == "fail")
case("the broken file holds the faults the case speaks of", all(x in texts for x in ("circle", "no value for dark", "does not exist", "past the semantic", "Keep one")), texts)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
