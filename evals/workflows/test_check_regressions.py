#!/usr/bin/env python3
"""Tests of check_regressions.py. No model, no network. Run: python evals/workflows/test_check_regressions.py"""
import copy
import importlib.util
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_regressions", HERE / "check_regressions.py")
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)
results = []
SOUND = {"misses": [{"case": "Q1", "checks": {"C2": "AB"}, "missing": True, "cause": "x", "why": "y", "stands": [{"file": "s/SKILL.md", "rule": "ABC-01"}]}]}
CASES, MISSES, TEXTS = {"Q1": {"C1", "C2"}}, {"Q1": {"C2": "BA"}}, {"s/SKILL.md": "| Code | Rule |\n|---|---|\n| `ABC-01` | In any words |\n"}


def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


def fault(name, words, change=lambda r: None, cases=CASES, misses=MISSES, texts=TEXTS):
    record = copy.deepcopy(SOUND)
    change(record["misses"][0])
    case(name, any(words in p for p in cr.check(record, cases, misses, texts)))


case("a sound record passes, in any order of the markers", cr.check(SOUND, CASES, MISSES, TEXTS) == [])
case("other words of the rule do no harm", cr.check(SOUND, CASES, MISSES, {"s/SKILL.md": TEXTS["s/SKILL.md"].replace("In any words", "Quite differently")}) == [])
fault("the rule was removed", "'ABC-01' is gone", texts={"s/SKILL.md": "| `ABC-02` | Rule |"})
fault("the file was removed", "does not exist", texts={})
fault("the stored marks were improved", "the stored marks show {}", misses={})
fault("a further miss was left out of the record", "the stored marks show", misses={"Q1": {"C1": "A", "C2": "AB"}})
fault("the check of the case was removed", "its check C2 does not exist", cases={"Q1": {"C1"}})
fault("no rule stands against it", "no rule stands", lambda r: r.update(stands=[]))
fault("a field is missing", "the field why", lambda r: r.pop("why"))
case("an empty record is no pass", cr.check({"misses": []}, {}, {}, {}) != [])
with tempfile.TemporaryDirectory() as t:
    for d, x in (("marks", {"Q1": {"X": {"met": {"C1": True, "C2": False}}, "Y": {"met": {"C1": False, "C2": True}}}}), ("keys", {"Q1": {"X": "workflows", "Y": "native"}})):
        (pathlib.Path(t) / d).mkdir()
        (pathlib.Path(t) / d / "development_A.json").write_text(json.dumps(x))
    case("the misses are read through the key, for one configuration", cr.misses_of(pathlib.Path(t), "workflows") == {"Q1": {"C2": "A"}} and cr.misses_of(pathlib.Path(t), "native") == {"Q1": {"C1": "A"}})
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
