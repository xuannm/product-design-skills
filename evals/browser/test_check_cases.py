#!/usr/bin/env python3
"""Tests of check_cases.py: each planted fault is found, and the stored file has none.  Run: python evals/browser/test_check_cases.py"""
import copy, importlib.util, json, pathlib, shutil, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cases", HERE / "check_cases.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
DATA = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
SKILLS = {f.parent.name for f in m.ROOT.glob("plugins/*/*/skills/*/SKILL.md")}
bad = count = 0


def test(name, words, change=None):
    global bad, count
    data = copy.deepcopy(DATA)
    if change:
        change(data["cases"])
    found = m.check(data, SKILLS)
    ok = any(words in f for f in found) if words else not found
    count, bad = count + 1, bad + (not ok)
    print("%s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "  <- %s" % found[:3]))


test("the stored cases are right", "")
test("an ID used twice", "the ID stands twice", lambda c: c[1].update(id=c[0]["id"]))
test("the same request twice", "the request stands twice", lambda c: c[1].update(request=c[0]["request"]))
test("a field is missing", "the field mode is missing", lambda c: c[0].pop("mode"))
test("a field that does not exist", "is no field", lambda c: c[0].update(result="passed"))
test("a word that does not exist", "is not one of", lambda c: c[0].update(here="somewhere"))
test("a skill that does not exist", "does not exist", lambda c: c[0].update(expect=["xnm-nothing"]))
test("material that is not marked as invented", "invented", lambda c: c[0].update(material="Notes of a customer"))
test("the request names a skill", "names a skill", lambda c: c[0].update(request="Use xnm-browser-check"))
test("the wrong language", "not in the language", lambda c: c[0].update(language="vi"))
test("no check", "not numbered", lambda c: c[0].update(checks=[]))
test("nothing is forbidden", "must not happen", lambda c: c[0].update(must_not=[]))
test("a review that may change the file", "does not forbid", lambda c: next(x for x in c if "review only" in x["covers"]).update(must_not=["Too long"]))
test("too few cases", "at least 24", lambda c: c.__delitem__(slice(0, 5)))
test("a topic without a case", "no visual case covers: retest", lambda c: c.__setitem__(slice(None), [x for x in c if "retest" not in x["covers"]]))
with tempfile.TemporaryDirectory() as tmp:
    kept = pathlib.Path(tmp) / "examples"
    shutil.copytree(m.ROOT / "docs" / "examples" / "prototypes", kept)
    fine = m.stale(kept)
    (kept / "settings" / "index.html").write_text("<p>changed</p>", encoding="utf-8")
    for name, ok in (("the stored evidence fits the examples", not fine), ("a page that was changed after its run", any("another version" in f for f in m.stale(kept)))):
        count, bad = count + 1, bad + (not ok)
        print("%s  %s" % ("PASS" if ok else "FAIL", name))
print("\n%d tests: %s" % (count, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
