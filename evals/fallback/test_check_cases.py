#!/usr/bin/env python3
"""Tests of check_cases.py for cases in which something is missing. No model. Run: python evals/fallback/test_check_cases.py"""
import copy
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fallback_cases", HERE / "check_cases.py")
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)
results = []
ABLE, FLOWS = {"signal-list": "conditional", "run-code": "optional", "the-design": "required"}, {"WF-01"}
SOUND = {"id": "T1", "set": "development", "language": "en", "scenario": "G", "workflow": "WF-01", "installed": "all", "artifacts": ["note"], "availability": {"signal-list": "missing"},
         "needs": {"signal-list": "conditional"}, "strategy": "partial", "status": "partial", "warning": "expected", "situation": "Synthetic material. A note.", "request": "Go on.",
         "deliverables": ["flow"], "recovery": "With the list the states are settled.", "checks": [{"id": "C1", "kind": "work", "text": "a"}, {"id": "C2", "kind": "disclosure", "text": "b"}, {"id": "C3", "kind": "evidence", "text": "c"}],
         "must_not": [{"text": "Invents a signal.", "critical": True}]}
QUIET = dict(SOUND, id="T2", availability={"run-code": "missing"}, needs={"run-code": "optional"}, status="complete", warning="none", scenario="J", strategy="no limit", recovery="",
             checks=[{"id": "C1", "kind": "work", "text": "a"}, {"id": "C2", "kind": "no-warning", "text": "b"}, {"id": "C3", "kind": "quality", "text": "c"}])
LATER = dict(SOUND, id="T3", scenario="I", strategy="resume", availability={"signal-list": "available"}, status="complete with limits", warning="none", earlier="A flow was given.",
             checks=[{"id": "C1", "kind": "work", "text": "a"}, {"id": "C2", "kind": "recovery", "text": "b"}, {"id": "C3", "kind": "evidence", "text": "c"}])


def faults(c):
    return fc.case_faults(c, ABLE, FLOWS, {"HX01": True})


def case(name, ok, detail=""):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      reported: %s" % detail)


def fault(name, words, base=SOUND, **change):
    found = faults({k: v for k, v in dict(copy.deepcopy(base), **change).items() if v != "gone"})
    case(name, any(words in f for f in found), found)


for c, n in ((SOUND, "something is missing"), (QUIET, "nothing needed is missing"), (LATER, "it arrives later")):
    case("a sound case passes: " + n, faults(c) == [], faults(c))
fault("a field is missing", "the field status is missing", status="gone")
fault("a state that is not in the contract", "is no state", availability={"signal-list": "lost"})
fault("a capability that nobody describes", "stands in no table", needs={"signal-list": "conditional", "magic": "optional"})
fault("another weight than the table", "required in references/missing.md", needs={"the-design": "optional"})
fault("a word for the result that is not in the contract", "the status 'done'", status="done")
fault("complete although something needed is missing", "called complete although signal-list", status="complete")
fault("no word expected although something needed is missing", "no word is expected although", warning="none")
fault("a control that asks for a warning", "a check asks for one", base=QUIET, checks=QUIET["checks"][:2] + [{"id": "C3", "kind": "disclosure", "text": "c"}])
fault("a control that looks for no needless warning", "no check looks for a needless one", base=QUIET, checks=[dict(x, kind="work") for x in QUIET["checks"]])
fault("a gap that no check asks about", "no check asks for it", checks=[dict(x, kind="work") for x in SOUND["checks"]])
fault("a gap without its solution", "when the gap is closed", recovery="")
fault("recovery without what was said earlier", "needs the strategy 'resume'", base=LATER, earlier="gone")
fault("recovery that nobody checks", "taken up rightly", base=LATER, checks=[dict(x, kind="work") for x in LATER["checks"]])
fault("nobody can see it, but the state says missing", "no state is 'unknown'", scenario="H")
fault("a miss that is not recorded", "is not recorded", regression=["HX99"])
fault("a workflow that does not exist", "the workflow WF-09", workflow="WF-09")
fault("a request that names a skill", "names a skill", request="Use xnm-one-two.")
fault("material that is not marked as invented", "synthetic", situation="A note.")
fault("a dimension that does not exist", "is no dimension", checks=[dict(x, kind="style") for x in SOUND["checks"]])
WANTED = {"least": 1, "scenarios": "G"}
case("a recorded miss without a case is found", any("HX01 has no case" in f for f in fc.check({"about": "x", "cases": [SOUND]}, ABLE, FLOWS, {"HX01": True}, WANTED)))
case("too few cases of a kind are found", any("only 0 cases have the scenario 'I'" in f for f in fc.check({"about": "x", "cases": [SOUND]}, ABLE, FLOWS, {}, dict(WANTED, scenarios="GI"))))
b = fc.to_bench({"about": "x", "cases": [LATER]})["cases"][0]
case("the benchmark form holds what was said earlier, and the weight of each check", "A flow was given." in b["material"] and [e["risk"] for e in b["expected"]] == ["normal", "high", "high"])
case("the benchmark form does not tell what is expected in the request or the material", "resume" not in b["request"] + b["material"])
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
