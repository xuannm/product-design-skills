#!/usr/bin/env python3
"""Tests of visual_score.py. The last line must be ALL PASSED."""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

spec = importlib.util.spec_from_file_location("visual_score", pathlib.Path(__file__).with_name("visual_score.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
bad = done = 0


def check(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:500])


def review(version, value=3, gates="pass", major=(), **k):
    x = {"version": version, "reviewer": "separate session", "pictures": ["a.png"], "gates": [{"key": k, "result": gates if k == "readable" else "pass", "evidence": "seen"} for k in v.GATES],
         "scores": {c: {"value": value, "seen": "something"} for c in v.WEIGHTS}, "findings": [{"id": m, "level": "major", "where": "top", "seen": "x"} for m in major]}
    x.update(k)
    return x


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    (t / "a.png").write_bytes(b"x")

    def run(*reviews, options=()):
        names = []
        for i, r in enumerate(reviews):
            (t / ("%d.json" % i)).write_text(json.dumps(r))
            names.append(str(t / ("%d.json" % i)))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = v.main((["compare"] if len(names) > 1 else []) + names + list(options))
        return code, out.getvalue()

    code, out = run(review("r1"))
    check("three everywhere gives 75", code == 0 and "75.0 of 100" in out and "an estimate" in out, out)
    code, out = run(review("r1", 4, "fail"))
    check("full points do not make up for a failed gate", code == 1 and "GATE FAILED: readable" in out and "not ready" in out, out)
    code, out = run(review("r1", 4, findings=[{"id": "F1", "level": "critical", "where": "x", "seen": "y"}]))
    check("nor for a critical finding", code == 1 and "not ready" in out, out)
    code, out = run(review("r1", pictures=[]))
    check("without a picture there are no points", code == 3 and "static review" in out and "of 100" not in out, out)
    check("a picture that does not exist is no evidence", run(review("r1", pictures=["b.png"]))[0] == 3)
    check("a gate that was not checked is not passed", run(review("r1", gates="not checked"))[0] == 3)
    old = {c: {"value": 3, "seen": "x"} for c in v.EARLIER}
    code, out = run(review("r1", scores=old))
    check("a review with the nine earlier criteria is still added up", code == 0 and "75.0 of 100" in out, out)
    code, out = run(review("r1", scores=old), review("r2"))
    check("points of the two kinds are not compared", code == 2 and "not compared" in out, out)
    check("the ten criteria add up to 100", sum(v.WEIGHTS.values()) == 100 and len(v.WEIGHTS) == 10)
    def without(x, *keys):
        return dict(x, gates=[g for g in x["gates"] if g["key"] not in keys])

    def level(out):
        return next((l for l in out.split("\n") if "level:" in l), "")

    for left in list(v.GATES):
        code, out = run(without(review("r1", 4), left))
        check("left out: %s, so no level and no exit code 0" % left, code == 3 and "not in the file, so not checked: %s" % left in out and "level: open" in level(out) and left in level(out) and "distinctive" not in level(out), out)
    code, out = run(dict(review("r1", 4), gates=[]))
    check("no gates at all: all nine are missing", code == 3 and "level: open" in out and all(k in out for k in v.GATES), out)
    code, out = run(dict(review("r1", 4), gates=[{"name": "text readable", "result": "pass", "evidence": "x"}, {"name": "pretty", "result": "pass", "evidence": "x"}]))
    check("a gate worded another way does not pass for a required one", code == 3 and "readable" in level(out), out)
    code, out = run(without(review("r1", 4, "fail"), "task"))
    check("a failed gate counts, also when another is missing", code == 1 and "not yet correct" in level(out), out)
    code, out = run(review("r1", 2, major=["F1"]), without(review("r2", 4), "input"))
    check("goal reached with a gate missing: no stop, and the gate is named", code == 3 and "Stop" not in out and "first check input" in out, out)
    code, out = run(review("r1", 3, "fail"), without(review("r2", 3), "readable"))
    check("a failed gate is not repaired by leaving it out", "Keep: r1" in out and "not checked again for: readable" in out and code == 1, out)
    one_window = review("r1", 4)
    one_window["gates"][3] = {"key": "windows", "result": "not applicable", "why": "a screen on one device"}
    code, out = run(one_window)
    check("a gate that does not apply, with its reason, holds nothing up", code == 0 and "does not apply: windows" in out and "level: distinctive" in out, out)
    for name, g in (("without a reason", {"key": "windows", "result": "not applicable"}), ("that holds for every design", {"key": "readable", "result": "not applicable", "why": "x"})):
        check("not applicable is refused for a gate " + name, run(dict(without(review("r1"), g["key"]), gates=without(review("r1"), g["key"])["gates"] + [g]))[0] == 2)
    twice = review("r1")
    check("the same gate twice is refused", run(dict(twice, gates=twice["gates"] + [{"key": "Readable", "result": "fail", "evidence": "x"}]))[0] == 2)
    check("a gate without key and name is refused", run(dict(twice, gates=twice["gates"] + [{"result": "pass", "evidence": "x"}]))[0] == 2)
    (t / "own.json").write_text('["no web fonts"]')
    own = ("--gates", str(t / "own.json"))
    check("a gate of the project is required too", run(review("r1", 4), options=own)[0] == 3)
    code, out = run(dict(twice, gates=twice["gates"] + [{"name": "No web fonts", "result": "pass", "evidence": "x"}]), options=own)
    check("and passes when it was checked", code == 0, out)
    assets = pathlib.Path(v.__file__).resolve().parent.parent / "assets"
    code, out = run(twice, options=("--gates", str(assets / "Visual-Review-Config.example.xlsx")))
    check("gates of the project's workbook", code == 3 and "GAT-01, GAT-02" in out, out)
    check("an empty workbook adds none", run(twice, options=("--gates", str(assets / "Visual-Review-Config.xlsx")))[0] == 0)
    check("a workbook that is not there is said", run(twice, options=("--gates", str(t / "no.xlsx")))[0] == 2)
    for name, change in (("a value of 5", {"scores": dict(review("x")["scores"], colour={"value": 5, "seen": "x"})}), ("points without what was seen", {"scores": dict(review("x")["scores"], colour={"value": 3, "seen": " "})}),
                         ("an unknown criterion", {"scores": {"wow": {"value": 3, "seen": "x"}}}), ("a reviewer nobody knows", {"reviewer": "an expert panel"}), ("a gate without evidence", {"gates": [{"name": "a", "result": "pass"}]})):
        check(name + " is refused", run(dict(review("r1"), **change))[0] == 2)
    check("a criterion left out: no sum", "not judged: colour" in run(dict(review("r1"), scores={k: s for k, s in review("x")["scores"].items() if k != "colour"}))[1])
    check("a self-review is called so", "a self-review" in run(review("r1", reviewer="self"))[1])
    code, out = run(review("r1", 2, major=["F1"]), review("r2", 3))
    check("a better round is kept", "Keep: r2" in out and "Another round may help" in out, out)
    code, out = run(review("r1", 3), review("r2", 3.1))
    check("a small gain is noise, the earlier one stays", "Keep: r1" in out and "noise" in out and "did not help" in out, out)
    code, out = run(review("r1", 2.5), review("r2", 4, "fail"))
    check("a round that breaks a gate is a step back, whatever its points", "Keep: r1" in out and "step back" in out, out)
    code, out = run(review("r1", 2, major=["F1"]), review("r2", 3.5))
    check("goal reached: stop", "Stop: the goal" in out, out)
    code, out = run(*[review("r%d" % i, 1.5 + i / 2, major=["F1"]) for i in range(4)])
    check("after three rounds it ends", "Stop: 3 rounds" in out and "Keep: r3" in out, out)
    (t / "w.json").write_text(json.dumps(dict(v.WEIGHTS, usability=15, finish=1)))
    check("other weights", run(review("r1"), options=("--weights", str(t / "w.json")))[0] == 0)
    (t / "w.json").write_text(json.dumps(dict(v.WEIGHTS, usability=25)))
    check("weights that do not add up are refused", run(review("r1"), options=("--weights", str(t / "w.json")))[0] == 2)
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    (t / "a.png").write_bytes(b"x")

    def one(name, change):
        x = review(name)
        change(x["scores"])
        (t / (name + ".json")).write_text(json.dumps(x))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = v.main([str(t / (name + ".json"))])
        return code, out.getvalue()

    code, out = one("na", lambda s: s.update(originality={"skip": "not applicable", "why": "a form of an authority"}))
    check("what does not apply takes its weight out", code == 0 and "75.0 of 100" in out and "seen: 100 %" in out, out)
    code, out = one("nc", lambda s: s.update(rhythm={"skip": "not checked", "why": "no phone picture"}))
    check("what was not seen lowers the share and earns nothing", "seen: 90 %" in out and "rhythm (not checked)" in out, out)
    code, out = one("few", lambda s: s.update({k: {"skip": "not checked", "why": "x"} for k in ("composition", "typography")}))
    check("too little seen, no points", code == 3 and "only 68 %" in out, out)
    check("left out without a reason", one("bad", lambda s: s.update(rhythm={"skip": "not checked"}))[0] == 2)
    for name, change, want in (("three everywhere", {}, "level: distinctive"), ("no idea", {"originality": 2}, "level: polished; to distinctive, where the screen needs it: originality"),
                               ("one weak craft line", {"rhythm": 2, "originality": 2}, "level: one line short of polished: rhythm"), ("an idea with one weak line", {"usability": 2}, "level: one line short of distinctive: usability"), ("an idea with weak craft", {"finish": 1, "rhythm": 2}, "level: correct, with an idea of its own, held back by: rhythm, finish"),
                               ("no idea and weak craft", {"direction": 1, "finish": 2, "rhythm": 2}, "to polished: rhythm, finish; if it is to be distinctive, the idea comes first"),
                               ("the main task is hidden", {"usability": 1}, "level: not yet correct")):
        code, out = one("lv", lambda s: s.update({k: {"value": x, "seen": "x"} for k, x in change.items()}))
        check("level: " + name, want in out, out)
    out = one("lv", lambda s: s.update(finish={"skip": "not checked", "why": "x"}))[1]
    check("level: what was not looked at is not claimed", "level: correct at least; for polished not checked: finish" in out, out)
    out = one("lv", lambda s: s.update(rhythm={"value": 2, "seen": "x"}, finish={"skip": "not checked", "why": "x"}))[1]
    check("level: one weak line and one not looked at is not 'one line short'", "one line short" not in out and "level: correct" in out, out)
    out = one("lv", lambda s: s.update(originality={"skip": "not applicable", "why": "a payment page"}))[1]
    check("level: originality left out gives polished", "level: polished" in out and "originality (not applicable)" in out, out)
r = {"points": 90, "left": {}, "scores": {c: 4 for c in v.WEIGHTS}, "open": {l: [] for l in v.LEVELS}, "missing": [], "gates": {"pass": ["a"], "fail": ["b"], "not checked": []}}
check("level: a failed gate is not yet correct", v.level(r) == "not yet correct")
r["gates"].update(fail=[], **{"not checked": ["b"]})
check("level: an unchecked gate leaves it open", v.level(r).startswith("open"))
r["gates"]["not checked"], r["open"]["major"] = [], ["F1"]
check("level: an open major is not polished", v.level(r).startswith("correct"))
r["scores"] = {c: 3 for c in v.EARLIER}
check("level: none for the nine earlier criteria", v.level(r) == "")
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
