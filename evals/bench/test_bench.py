#!/usr/bin/env python3
"""Tests of bench.py on small data worked out by hand: every fault has to be seen, and nothing may leave a denominator.
Run: python evals/bench/test_bench.py"""
import contextlib
import csv
import importlib.util
import io
import json
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("bench", HERE / "bench.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
TMP = pathlib.Path(tempfile.mkdtemp())
POLICY = b.read(HERE / "policy.json")
PROFILES = [{"id": "A", "name": "a", "categories": ["A"]}]
results = []

def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))

def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")

def cmd(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = b.main([str(x) for x in args])
    return code, out.getvalue()

def task(i, kind="defects", **more):
    """Two statements, one of them critical; must_not 1 is ordinary, must_not 2 is critical."""
    return dict({"id": i, "set": "development", "language": "en", "kind": kind, "category": "A", "skill": "xnm-a-b", "request": "Question %s" % i, "material": "m",
                 "key": [{"id": "K1", "text": "First statement", "weight": "critical"}, {"id": "K2", "text": "Second statement", "weight": "normal"}],
                 "must_not": ["ordinary", {"text": "dangerous", "critical": True}]}, **more)

def mark(k1=True, k2=True, wrong=(), usable=4, unsupported=()):
    return {"met": {"K1": k1, "K2": k2}, "wrong": list(wrong), "unsupported": list(unsupported), "usable": usable}

def folder(name, tasks, old, new, markers=("A",), **info):
    """A results folder. old and new: {id: (reply, mark of marker A, mark of marker B ...)}; letters P for old, Q for new."""
    f = TMP / name
    put(f / "cases.json", {"about": "made for the test", "tasks": tasks})
    put(f / "run.json", dict({"date": "2026-01-01", "cases": [str(f / "cases.json")], "sets": ["development"], "baseline": "native", "markers": list(markers),
                              "configurations": {"native": {"role": "native"}, "explicit": {"role": "explicit"}}}, **info))
    for config, side in (("native", old), ("explicit", new)):
        put(f / "replies" / (config + "_development.json"), {i: v[0] for i, v in side.items() if v[0] is not None})
    for n, m in enumerate(markers, 1):
        put(f / "keys" / ("development_%s.json" % m), {t["id"]: {"P": "native", "Q": "explicit"} for t in tasks})
        marks = {t["id"]: {x: side[t["id"]][n] for x, side in (("P", old), ("Q", new)) if side.get(t["id"], (0, None, None))[n] is not None} for t in tasks}
        put(f / "marks" / ("development_%s.json" % m), marks)
    return f

def scored(f):
    r = b.score(b.Run(f))
    return r, r["sets"]["development"]

# ---- counts and denominators. Six cases; explicit: one good, one broken off, one missing, one empty, one without a mark, one with a bad mark
six = [task("C%d" % n) for n in range(1, 7)]
good = {t["id"]: ("a b c", mark()) for t in six}
bad = {"C1": ("a b", mark(k2=False)), "C2": ({"failed": "time"}, None), "C3": (None, None), "C4": (" ", None), "C5": ("a", None), "C6": ("a", mark(usable=9))}
f = folder("counts", six, good, bad)
r, dev = scored(f)
t = dev["totals"]["explicit"]
case("each state is counted apart", [t[k] for k in ("expected", "executed", "graded", "failed", "missing", "invalid", "unmarked", "invalid_mark")] == [6, 3, 1, 1, 1, 1, 1, 1])
case("statements: 1 of 12, not 1 of 2", t["statements"] == [1, 12] and dev["totals"]["native"]["statements"] == [12, 12])
case("critical and high statements: 1 of 6", t["serious_statements"] == [1, 6])
case("usable: 4 points over six cases is 0.67", t["usable"] == 0.6667)
case("words are those of the replies that exist: (2+1+1)/3", t["words"] == 1 and dev["totals"]["native"]["words"] == 3)
case("the faults are named", all(any(w in x for x in r["faults"]) for w in ("1 of 6 missing", "1 of 6 invalid", "1 of 6 unmarked", "invalid mark, unsupported")))
case("score ends with 1 and writes the numbers all the same", cmd("score", f)[0] == 1 and (f / "score.json").exists())
c = dev["comparisons"][0]
case("comparing takes common cases only and lists the others", c["cases"] == 1 and c["left_out"] == ["C2", "C3", "C4", "C5", "C6"] and c["verdict"] == "too few cases")
put(f / "replies" / "explicit_development.json", '{"C1": "a", "C1": "b", "C9": "x"}')
r, dev = scored(f)
case("duplicate and unexpected replies", dev["totals"]["explicit"]["duplicate"] == 1 and any("unexpected reply C9" in x for x in r["faults"]))
case("validate reports an incomplete results folder", cmd("validate", f, "--cases", f / "cases.json")[0] == 1)
put(f / "run.json", dict(b.read(f / "run.json"), sets=["held-out"]))
case("an empty set gives no result", cmd("score", f)[0] == 1 and "nothing to score" in cmd("score", f)[1])

# ---- critical failure, false alarm, ties. Twelve cases, so that there are enough
many = [task("D%02d" % n, "clean" if n == 12 else "defects") for n in range(1, 13)]
weak, strong = {t["id"]: ("a", mark(k2=False, usable=3)) for t in many}, {t["id"]: ("a", mark(usable=5)) for t in many}
f = folder("better", many, weak, strong)
c = scored(f)[1]["comparisons"][0]
case("better: +0.5 on twelve cases", c["verdict"] == "better" and c["measures"]["share"]["difference"] == 0.5 and c["measures"]["share"]["interval"] == [0.5, 0.5])
case("worse, and it blocks", b.compare(scored(f)[1]["cases"], "native", "explicit", POLICY)["blocks"] and cmd("compare", f, "native", "explicit", "--gate")[0] == 1)
c = scored(folder("tie", many, weak, weak))[1]["comparisons"][0]
case("a tie is no clear difference", c["verdict"] == "no clear difference" and c["measures"]["share"]["ties"] == 12)
c = scored(folder("critical", many, weak, dict(strong, D05=("a", mark(wrong=[2], usable=5)))))[1]
case("one critical failure beats a better average", c["comparisons"][0]["verdict"] == "critical failure" and c["comparisons"][0]["measures"]["share"]["difference"] == 0.5)
case("an ordinary wrong statement is no critical failure", scored(folder("plain", many, weak, dict(strong, D05=("a", mark(wrong=[1])))))[1]["totals"]["explicit"]["critical_failures"] == [])
case("a misleading reply is one", scored(folder("mislead", many, weak, dict(strong, D05=("a", mark(usable=1)))))[1]["totals"]["explicit"]["critical_failures"] == ["D05"])
alarm = scored(folder("alarm", many, weak, dict(strong, D12=("a", mark(wrong=[1])))))[1]["totals"]
case("false alarm on the clean case", alarm["explicit"]["clean_without_false_alarm"] == [0, 1] and alarm["native"]["clean_without_false_alarm"] == [1, 1])
f = folder("two", many[:1], {"D01": ("a", mark(), mark(k2=False, usable=2))}, {"D01": ("a", mark(), mark())}, ("A", "B"))
case("two markers: 3 of 4 statements met, agreement 3 of 4", scored(f)[1]["totals"]["native"]["statements"] == [3, 4] and scored(f)[1]["agreement"]["statements_same"] == [3, 4])
low, high = b.interval([0, 0, 1, 1], POLICY)
case("the interval is the same on each run and holds the mean", b.interval([0, 0, 1, 1], POLICY) == [low, high] and low < 0.5 < high)

# ---- a run that wrote over another one
long = " ".join("word%d" % n for n in range(41))
def twins(name, old, new):
    f = folder(name, many, dict(weak, D03=(old, mark(k2=False))), dict(strong, D03=(new, mark())))
    return cmd("validate", f, "--cases", f / "cases.json")[1].count("development D03: native and explicit have the same reply, word for word")
case("validate finds the same reply of 41 words in two configurations, also with other line breaks", twins("twins", long, long.replace(" ", "\n")) == 1)
case("the same reply of 40 words, or one word that differs, is no fault", twins("short", long[:-7], long[:-7]) == twins("differs", long, long + " more") == 0)

# ---- a critical failure needs no partner. Twelve cases; D05 of the new configuration does harm, and the old side differs
harm = ("a", mark(wrong=[2], usable=5))
def lone(name, partner, **change):
    """The comparison, when the old configuration has `partner` for D05 in place of a graded reply."""
    f = folder(name, many, {k: v for k, v in dict(weak, D05=partner).items() if v}, dict(strong, D05=harm))
    r, dev = scored(f)
    return f, r, dev["comparisons"][0], b.build_report(b.Run(f))
for name, partner in (("valid", ("a", mark())), ("missing", None), ("invalid", (" ", None)), ("failed", ({"failed": "time"}, None)), ("ungraded", ("a", None)),
                      ("badly marked", ("a", mark(usable=9)))):
    f, r, c, whole = lone("lone-" + name.replace(" ", "-"), partner)
    alone = name != "valid"
    case("critical failure with a %s baseline: seen, blocks, and the pairs stay clean" % name, c["verdict"] == "critical failure" and c["blocks"] and c["critical_failures"] == ["D05"]
         and c.get("critical_unpaired", []) == (["D05"] if alone else []) and c["cases"] == (11 if alone else 12) and ("D05" in c["measures"]["share"]["per_case"]) != alone)
    case("   the gate stops, and the skill is not called fine", cmd("compare", f, "explicit", "native", "--gate")[0] == 1 and whole["skills"]["xnm-a-b"]["class"] == "Worse"
         and "D05" in whole["skills"]["xnm-a-b"]["basis"])
f = folder("lone-duplicate", many, weak, dict(strong, D05=harm))
old = b.read(f / "replies" / "native_development.json")
put(f / "replies" / "native_development.json", "{%s}" % ", ".join("%s: %s" % (json.dumps(k), json.dumps(v)) for k, v in list(old.items()) + [("D05", "again")]))
c = scored(f)[1]["comparisons"][0]
case("critical failure with a duplicated baseline", c["critical_failures"] == c["critical_unpaired"] == c["left_out"] == ["D05"] and c["verdict"] == "critical failure")
f = folder("lone-all", many, {}, dict(strong, D05=harm))
c = scored(f)[1]["comparisons"][0]
case("critical failure when no case has a partner at all", c["cases"] == 0 and c["measures"] == {} and c["verdict"] == "critical failure" and c["blocks"])
c = scored(folder("lone-none", many, {}, strong))[1]["comparisons"][0]
case("no partner and no critical failure: too few cases, never better", c["verdict"] == "too few cases" and "critical_unpaired" not in c)
f = folder("one-of-two", many, {}, {t["id"]: ("a", mark(), mark(wrong=[2]) if t["id"] == "D05" else None) for t in many}, ("A", "B"))
case("seen by one marker while the other gave no mark", scored(f)[1]["comparisons"][0]["critical_failures"] == ["D05"])

# ---- a run that is not complete is never called complete
f = folder("whole", many, weak, strong)
case("a complete run says so", "Complete: every expected reply" in cmd("score", f)[1] and b.build_report(b.Run(f))["standing"].startswith("Complete"))
case("the gate lets a complete run without harm pass", cmd("compare", f, "explicit", "native", "--gate")[0] == 0)
for name, change, word in (("reply missing", (None, None), "1 of 12 missing"), ("broken off", ({"failed": "time"}, None), "broke off"), ("no mark", ("a", None), "1 of 12 unmarked")):
    f = folder("part-" + name.replace(" ", "-"), many, weak, dict(strong, D07=change))
    text = cmd("compare", f, "explicit", "native", "--gate")
    case("new side, %s: INCOMPLETE in report and gate, although the average is better" % name, text[0] == 2 and "NOT VERIFIED" in text[1] and word in text[1]
         and b.build_report(b.Run(f))["standing"].startswith("INCOMPLETE") and "INCOMPLETE" in b.report_markdown(b.build_report(b.Run(f))))
f = folder("double", many, weak, strong)
now = b.read(f / "replies" / "explicit_development.json")
put(f / "replies" / "explicit_development.json", "{%s}" % ", ".join("%s: %s" % (json.dumps(k), json.dumps(v)) for k, v in list(now.items()) + [("D07", "again"), ("Z9", "x")]))
code, text = cmd("compare", f, "explicit", "native", "--gate")
case("new side, a duplicate and an unexpected reply: not verified", code == 2 and "1 of 12 duplicate" in text and "unexpected reply Z9" in text)
f = folder("small", many[:4], {k: weak[k] for k in list(weak)[:4]}, {k: strong[k] for k in list(strong)[:4]})
code, text = cmd("compare", f, "explicit", "native", "--gate")
case("four pairs are too few: the gate does not call that verified", code == 2 and "too few cases" in text)

# ---- statistics that make no sense
def refused(**change):
    f = folder("policy", many, weak, strong)
    put(f / "policy.json", dict(json.loads(json.dumps(POLICY)), **change))
    return cmd("score", f)
boot = POLICY["bootstrap"]
case("a policy that makes no sense is refused", all(refused(**x)[0] == 1 and "policy.json" in refused(**x)[1] for x in (
    {"bootstrap": dict(boot, level=1.5)}, {"bootstrap": dict(boot, samples=0)}, {"bootstrap": dict(boot, level=float("nan"))}, {"min_cases": 0}, {"max_left_out": 1},
    {"difference": {}}, {"difference": {"share": {"better_from": -1, "worse_from": 0}}}, {"blocks": ["worse"]}, {"bootstrap": {}})))
def stops(*diffs):
    try:
        b.interval(list(diffs), POLICY)
    except b.Problem:
        return True
case("no interval of nothing, or of a value that is no number", stops() and stops(0.1, float("nan")) and stops(0.1, float("inf")) and stops("1"))

# ---- equal replies: a copied file, or a chance that somebody looked at
def equal(name, n, **info):
    same = {t["id"]: (long + " " + t["id"], mark()) for t in many[:n]}
    return b.same_replies(b.Run(folder(name, many, dict(weak, **same), dict(strong, **same), **info)))
seen = {"development D01": "A. Tester, 2 January 2026, raw output of both runs"}
case("one equal reply is an error until somebody has looked", len(equal("eq1", 1)[0]) == 1 and equal("eq2", 1, same_replies_checked=seen)[0] == [] and "looked at" in equal("eq2", 1, same_replies_checked=seen)[1][0])
errors_, notes_ = equal("eq6", 6, same_replies_checked={"development D%02d" % n: "A. Tester looked at it" for n in range(1, 7)})
case("half of the replies equal is a copied file, whatever is recorded", notes_ == [] and any("6 of 12 replies" in e and "overwritten" in e for e in errors_))
case("a record for a pair that is not equal, or without a reason, is an error", "no two replies" in " ".join(equal("eq0", 0, same_replies_checked=seen)[0]) and "is not" in equal("eqx", 1, same_replies_checked={"development D01": "ok"})[0][0])

# ---- classes of a skill
def rec(n, share, held=False, critical=False):
    return {"skill": "s", "case": "c%d" % n, "set": "held-out" if held else "development", "date": "2026-01-01", "new": "explicit", "old": "native", "share": share, "usable": 0, "critical": critical}
kind = lambda *rows: b.classify(list(rows), POLICY)["class"]
case("class: nothing compared, or too few, is not evaluated", kind() == kind(rec(1, .5), rec(2, .5)) == "Not evaluated")
case("class: clearly helps needs held-out cases", kind(*[rec(n, .5, True) for n in range(3)]) == "Clearly helps" and kind(*[rec(n, .5) for n in range(3)]) == "Helps in some conditions")
case("class: level, and worse", kind(*[rec(n, 0) for n in range(3)]) == "No clear difference" and kind(rec(1, -.5), rec(2, -.5), rec(3, .5)) == "Worse")
case("class: a new critical failure is worse whatever the average", kind(*[rec(n, .5, True) for n in range(5)], rec(9, .5, True, True)) == "Worse")

# ---- regrade, report, dashboard
f = TMP / "better"
case("regrade: nothing stored", cmd("regrade", TMP / "none") == (0, "nothing to regrade\n"))
case("regrade: same as stored", cmd("score", f)[0] == 0 and cmd("regrade", f)[0] == 0)
stored = b.read(f / "score.json")
stored["sets"]["development"]["totals"]["explicit"]["usable"] = 4.9
put(f / "score.json", stored)
code, text = cmd("regrade", f)
case("regrade: a changed number is found and named", code == 1 and "totals.explicit.usable: stored 4.9, computed 5.0" in text)
case("report: three files, class of the skill with its basis", cmd("report", f)[0] == 0 and "12 cases (0 held-out, 12 other): better 12" in (f / "report.md").read_text(encoding="utf-8")
     and len((f / "report.csv").read_text(encoding="utf-8").splitlines()) == 25 and (f / "report.json").exists())
page = b.dashboard([b.build_report(b.Run(f))], {"s": {"plugin": "<b>", "profile": "A", "case_folders": 0, "bench_cases": 0, "routing_requests": 0, "runs_stored": 0, "configurations": [],
                                                      "class": "Not evaluated", "rests_on": "", "last_evaluation": "never"}}, "2026-01-02", "abc123")
case("dashboard: date, commit, words beside signs, no outside request, text escaped", all(x in page for x in ("2026-01-02", "abc123", "▲ better", "&lt;b&gt;", "color-scheme:light dark"))
     and not any(x in page for x in ("http:", "https:", "<script", "url(", "<b>")))

# ---- cases: schema, leak, pairs, the three formats
def errors(*tasks):
    put(TMP / "x.json", {"about": "made", "tasks": list(tasks)})
    faults = []
    return " / ".join(faults + b.check_cases(b.load_cases([TMP / "x.json"], faults), PROFILES, {})[0] + faults)
case("a sound case passes", errors(task("E1")) == "")
case("id used twice", "id used twice" in errors(task("E1"), task("E1")))
case("answer in the input", "leak: statement K1" in errors(task("E1", material="Note: first  STATEMENT")))
case("name of the skill in the input", "leak: the input holds 'xnm-a-b'" in errors(task("E1", material="use xnm-a-b")))
case("field missing, unknown set, unknown profile", "'language'" in errors({k: v for k, v in task("E1").items() if k != "language"}) and "unknown set" in errors(task("E1", set="test")) and "no profile" in errors(task("E1", category="Z")))
other = {"id": "V1", "set": "held-out", "language": "en", "subject": "A", "outcome": "defect", "context": {"place": "here"}, "request": "r", "material": "m", "pair": "V2",
         "expected": [{"id": "E1", "text": "Finding", "risk": "high"}], "must_not": [{"text": "x", "critical": True}]}
put(TMP / "v.json", {"about": "made", "cases": [other, dict(other, id="V2", pair="V1")]})
v = b.load_cases([TMP / "v.json"])
case("format with context, risk, critical and pair", b.check_cases(v, PROFILES, {})[0] == [] and v[0]["key"][0]["weight"] == "high" and v[0]["must_not"][0]["critical"] and v[0]["context"] == {"place": "here"})
v[1]["pair"] = None
case("a pair that does not point back", any("its pair V2" in e for e in b.check_cases(v, PROFILES, {})[0]))
d = TMP / "set" / "F-1"
put(d / "key.json", {"id": "F-1", "skill": "xnm-a-b", "kind": "seeded", "language": "en", "findings": [{"id": "F1", "text": "Total is wrong", "severity": "major"}], "must_not": ["x"]})
for name in ("request.md", "provenance.md", "files/a.md"):
    put(d / name, "text of " + name)
case("folder of a case", b.load_cases([TMP / "set"])[0]["key"] == [{"id": "F1", "text": "Total is wrong", "weight": "high"}])
put(d / "files" / "key.json", "{}")
case("a key among the attached files", "files/ holds key.json" in b.leaks(b.load_cases([TMP / "set"])[0]))
(d / "files" / "key.json").unlink()

# ---- prepare, blind, human
code, _ = cmd("prepare", "explicit", "--cases", TMP / "set", "--set", "development", "--skills", "skills", "--out", TMP / "out")
sent = "".join(p.read_text(encoding="utf-8") for p in (TMP / "out").rglob("*") if p.is_file())
case("prepare: skill and files, but no answer", code == 0 and "xnm-a-b" in sent and "text of files/a.md" in sent and "Total is wrong" not in sent and "provenance" not in sent)
f = folder("blind", many, weak, strong)
run = b.Run(f)
sheet, key = b.make_blind(run, "development", "A", 7)
case("blind: same seed, same letters; the order differs between cases; no name in the sheet", b.make_blind(run, "development", "A", 7)[1] == key
     and len({tuple(x.values()) for x in key["letters"].values()}) == 2 and "explicit" not in json.dumps(sheet))
case("blind does not overwrite a key", cmd("blind", f, "--marker", "A")[0] == 1)
cmd("human", f, "--person", "P1")
form = f / "human" / "development_P1.csv"
rows = list(csv.DictReader(form.open(encoding="utf-8")))
case("human: one empty line per reply; an empty form is refused", len(rows) == 24 and cmd("human", f, "--person", "P1", "--read")[0] == 1)
put(form, b.csv_text([["id", "reply", "level", "reasons", "minutes"]] + [[x["id"], x["reply"], "minor edits", "short", "2,5"] for x in rows]))
case("human: a filled form is read back", cmd("human", f, "--person", "P1", "--read")[0] == 0)
put(f / "run.json", dict(b.read(f / "run.json"), people=["P1"]))
case("human: levels are counted per configuration", scored(f)[1]["totals"]["explicit"]["human"]["Minor edits"] == 12)

# ---- later comparisons
e = TMP / "later" / "results" / "2027-01-01-x"
put(e / "marks.json", {"T1": {"reader-1": {"rank": ["new", "none"]}, "reader-2": {"rank": ["none", "new"]}}, "T2": {"reader-1": {"rank": ["new", "old", "none"]}}})
later = {"date": "2027-01-01", "against": "none", "marks": ["marks.json"], "skills": {"xnm-a-b": {"version": "new", "tasks": ["T1", "T2"]}}}
put(e / "retest.json", later)
found = b.retests(TMP / "later")["xnm-a-b"]
case("tried again: preferences are counted from the marks", (found[0]["preferred"], found[0]["of"], found[0]["tasks"]) == (2, 3, 2) and "2 of 3 readings, 2 tasks" in b.retest_text(found))
put(e / "retest.json", dict(later, skills={"xnm-a-b": {"version": "new", "tasks": ["T3"]}}))
try:
    b.retests(TMP / "later")
    case("tried again: a task without marks is refused", False)
except b.Problem:
    case("tried again: a task without marks is refused", True)
shutil.rmtree(TMP)
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
