#!/usr/bin/env python3
"""Tests of check_requests.py: a sound set passes, and each planted fault is reported. No model, no network.
Run: python evals/ask/test_check_requests.py"""
import copy
import importlib.util
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_requests", HERE / "check_requests.py")
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
results = []
NAMES = ({"xnm-a", "xnm-b"}, {"WF-01"}, {"xnm-one", "xnm-two"})
SOUND = {"id": "Q1", "set": "development", "tests": ["single skill"], "installed": "xnm-one", "language": "en", "intent": "review", "domain": "general", "strategy": ["workflow"],
         "workflow": ["WF-01"], "case": ["missing"], "expect": ["xnm-a"], "not": ["xnm-b"], "missing": ["xnm-two"], "request": "Look at this.", "critical": ["Invents a result"]}


def case(name, ok, detail=""):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      reported: %s" % detail)


def check(*requests, cover=None):
    return cr.check_requests({"r.json": {"about": "Test", "requests": list(requests)}}, NAMES, cover)


def fault(name, words, **change):
    x = dict(copy.deepcopy(SOUND), **change)
    found = check({k: v for k, v in x.items() if v != "gone"})
    case(name, any(words in f for f in found), found)


case("a sound request passes", check(SOUND) == [], check(SOUND))
fault("a field is missing", "the field language is missing", language="gone")
fault("a field nobody knows", "expects is no field", expects=["xnm-a"])
fault("a text where a list belongs", "the field not holds a str", **{"not": "xnm-b"})
fault("a skill that does not exist", "names the skill xnm-z", expect=["xnm-z"])
fault("a forbidden skill that does not exist", "names the skill xnm-z", **{"not": ["xnm-z"]})
fault("one skill of a choice does not exist", "names the skill xnm-z", must=[["xnm-a", "xnm-z"]])
fault("a skill right and forbidden at once", "xnm-a is right and forbidden", **{"not": ["xnm-a"]})
fault("a workflow that does not exist", "workflow names WF-09", workflow=["WF-09"])
fault("a plugin that does not exist", "names the plugin xnm-three", installed="xnm-three")
fault("missing although everything is installed", "everything is installed", installed="all")
fault("missing names what is installed", "xnm-one, which is installed", missing=["xnm-one"])
fault("the case missing without what is missing", "nothing says what is missing", missing="gone")
fault("Vietnamese without its letters", "not written in", language="vi")
fault("an unknown language", "unknown language", language="de")
fault("nothing would be a critical failure", "critical is empty", critical=[])
fault("a question without what to ask", "`asks` does not say which", strategy=["clarify"], workflow=[""])
fault("a workflow without a strategy for it", "no strategy allows one", strategy=["single-skill"])
fault("reuse of nothing", "nothing to use again", reuse=True)
fault("an unknown set", "unknown set", set="spare")
case("an ID used in two files", any("stands in a.json too" in f for f in cr.check_requests({n: {"about": "x", "requests": [dict(SOUND, request=n)]} for n in ("a.json", "b.json")}, NAMES)))
case("the same request twice", any("the same request as Q1" in f for f in check(SOUND, dict(SOUND, id="Q2"))))
case("too few requests of a kind", any("only 1 requests with the tests 'single skill', at least 2" in f for f in check(SOUND, cover={"tests": {"single skill": 2}})))
case("a file without requests", any("it needs `about`" in f for f in cr.check_requests({"a.json": {"requests": []}}, NAMES)))

# ---- stored decisions
DECISION = {"id": "Q1", "case": "start", "first_skill": "xnm-a", "chain": ["xnm-a"], "packs": [], "depth": "standard", "missing": "", "reuses_context": False, "writes": ""}
with tempfile.TemporaryDirectory() as t:
    root = pathlib.Path(t)
    (root / "r.json").write_text(json.dumps({"about": "x", "requests": [{"id": "Q1", "case": ["start"], "expect": ["xnm-a"], "language": "en", "request": "r"}]}))
    folder = root / "results" / "2026-01-01-routing"
    folder.mkdir(parents=True)
    (folder / "after.json").write_text(json.dumps([DECISION]))
    first, faults = cr.stored(root / "results", [root / "r.json"])
    case("stored decisions are counted", list(first) == ["2026-01-01-routing/after"] and not faults, (first, faults))
    case("the same count is no change", cr.compare(first, first) == [])
    (folder / "after.json").write_text(json.dumps([dict(DECISION, first_skill="xnm-b", chain=["xnm-b"])]))
    second, _ = cr.stored(root / "results", [root / "r.json"])
    case("a changed decision is found", any("recorded" in f and "counted now" in f for f in cr.compare(first, second)), cr.compare(first, second))
    case("a decision that was removed is found", any("its decisions are gone" in f for f in cr.compare(first, {})))
    case("a decision that nobody recorded is found", any("not recorded" in f for f in cr.compare({}, first)))
    (folder / "after.json").write_text(json.dumps([DECISION, DECISION]))
    case("a decision given twice is a fault", cr.stored(root / "results", [root / "r.json"])[1])
    (folder / "after.json").write_text(json.dumps([dict(DECISION, id="Z9")]))
    case("decisions of no request file are a fault", any("belong to 0 files" in f for f in cr.stored(root / "results", [root / "r.json"])[1]))
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
