#!/usr/bin/env python3
"""Check the material for behaviour: form of the cases, and that interaction_check.py names in each model what was planted and nothing else. No model is asked.

  python evals/interaction/check_cases.py"""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("interaction_check", next(HERE.parents[1].glob("plugins/*/*/skills/xnm-interaction-flow-design/scripts/interaction_check.py")))
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


def run(d, *args, what="check"):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t) / "x.json"
        p.write_text(d if isinstance(d, str) else json.dumps(d))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            return ic.main([what, str(p), *args]), out.getvalue()


cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
FIELDS = {"id", "set", "group", "kind", "request", "context", "facts", "outcome", "must", "must_not", "exceptions", "evidence", "critical", "method"}
case("every case has exactly its fields, filled", all(set(c) == FIELDS and all(c[f] for f in FIELDS - {"exceptions"}) for c in cases), [c["id"] for c in cases if set(c) != FIELDS or not all(c[f] for f in FIELDS - {"exceptions"})])
case("at least 36, half of them held out, no code twice", len(cases) >= 36 and sum(c["set"] == "held-out" for c in cases) * 2 >= len(cases) and len({c["id"] for c in cases}) == len(cases))
case("basic, feature, complex and advanced ones", all(sum(c["group"] == g for c in cases) >= 8 for g in ("basic", "feature", "complex", "advanced")))
models = json.loads((HERE / "models/index.json").read_text(encoding="utf-8"))["models"]
seen = set()
for m in models:
    d = json.loads((HERE / "models" / m["file"]).read_text(encoding="utf-8"))
    got = sorted({x["code"] for x in ic.check(d) if x["kind"] != "ALLOWED"})
    seen |= set(got)
    case("%s: %s" % (m["file"], ", ".join(m["find"]) or "nothing"), got == sorted(m["find"]), got)
    code = run(d)[0]
    case("%s: exit code" % m["file"], code == int(any(ic.SAY[c][0] == "FAULT" for c in m["find"])), code)
case("sound and faulty models, both", sum(not m["find"] for m in models) >= 5 and sum(bool(m["find"]) for m in models) >= 8)
case("every check was seen at work at least once", set(ic.SAY) - {"IXC-21"} <= seen, sorted(set(ic.SAY) - seen))
good = json.loads((HERE / "models/payment-valid.json").read_text())
code, out = run(good, what="table")
case("the table for people", code == 0 and "| P-1 | Pay | presses Pay |" in out and "look at my orders" in out, out)
open_ = json.loads(json.dumps(good))
open_["interactions"][0].update(status="open", open="who keeps the seats?")
case("an open question is a missing fact, and a fault only in a specification", run(open_)[0] == 0 and "IXC-21" in run(open_)[1] and run(open_, "--strict")[0] == 1)
case("a reason that is empty allows nothing", any(x["kind"] == "LOOK" for x in ic.check(dict(good, interactions=[dict(good["interactions"][0], wait={"takes": "x", "shows": "y"}, allow={"IXC-13": " "})]))))
for name, d in (("no interaction", {"interactions": []}), ("an unknown effect", dict(good, interactions=[dict(good["interactions"][0], effect="big")])), ("an unknown outcome", dict(good, interactions=[dict(good["interactions"][0], outcomes={"ok": {}})])), ("a broken file", "{"), ("no trigger", {"interactions": [{"id": "a"}]})):
    case("refused: " + name, run(d)[0] == 2)
rated = {"reviewer": "separate session", "scores": {k: {"value": 3, "seen": "x"} for k in ic.WEIGHTS}}
case("weights add up to 100, three everywhere is 3.00", sum(ic.WEIGHTS.values()) == 100 and "3.00 of 4" in run(rated, what="rate")[1])
less = json.loads(json.dumps(rated))
less["scores"]["continuity"] = {"value": None, "why": "one press"}
less["scores"]["task"]["value"] = 4
case("what does not apply is left out with its reason, not counted as nothing", "does not apply: continuity (one press)" in run(less, what="rate")[1] and "3.16 of 4" in run(less, what="rate")[1], run(less, what="rate"))
del less["scores"]["continuity"]["why"]
case("without a reason it cannot be left out", run(less, what="rate")[0] == 2)
code, out = run(dict(rated, critical=["paid twice"]), what="rate")
case("a critical failure comes first and is not made up for", code == 1 and out.startswith("CRITICAL: paid twice") and "not ready" in out, out)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
