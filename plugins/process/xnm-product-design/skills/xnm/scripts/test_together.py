#!/usr/bin/env python3
"""Tests of together.py with invented handovers, and of the two examples in references/together.md. Must print ALL PASSED."""
import copy, json, pathlib, re, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import together as t

bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[-400:])


def finding(i, level="Minor", **more):
    return dict({"id": i, "level": level, "where": "PAY-030", "problem": "x", "evidence": "row " + i}, **more)


ASK = {"contract": "handoff/1", "id": "H1", "goal": "g", "parts": [{"id": "P1", "want": "a"}, {"id": "P2", "want": "b"}],
       "facts": [{"text": "f", "kind": "given", "source": "M1"}]}
ONE = {"contract": "handoff-result/1", "for": "H1", "parts": [{"id": "P1", "outcome": "done"}], "findings": [finding("P1-1", code="AB-01"), finding("P1-2")],
       "open": [{"question": "q", "who": "w"}], "not_checked": ["n"]}
TWO = {"contract": "handoff-result/1", "for": "H1", "parts": [{"id": "P2", "outcome": "done"}], "findings": [finding("P2-1", "Major", code="CD-02", same_as=["P1-1"])],
       "open": [{"question": "q", "who": "w"}]}


def changed(d, change):
    d = copy.deepcopy(d)
    change(d)
    return d


page = (HERE.parent / "references" / "together.md").read_text(encoding="utf-8")
examples = [json.loads(x) for x in re.findall(r"```json\n(.*?)```", page, re.S)]
case("both examples of the page are sound and belong together", len(examples) == 2 and not any(map(t.faults, examples)) and t.join(examples[0], examples[1:])[1] == [], [t.faults(x) for x in examples])
case("a sound handover and sound results", not t.faults(ASK) and not t.faults(ONE) and not t.faults(TWO), t.faults(ONE))
for name, d, change, word in (
        ("an unknown contract", ASK, lambda d: d.update(contract="handoff/9"), "contract"), ("no goal", ASK, lambda d: d.pop("goal"), "goal"),
        ("a given fact without a source", ASK, lambda d: d["facts"][0].pop("source"), "no source"), ("a part that wants nothing", ASK, lambda d: d["parts"][0].pop("want"), "wanted"),
        ("two parts of one name", ASK, lambda d: d["parts"][1].update(id="P1"), "twice"), ("a list that is none", ASK, lambda d: d.update(parts="P1"), "not a list"),
        ("a part that is blocked without a reason", ONE, lambda d: d["parts"][0].update(outcome="blocked"), "no reason"), ("a finding without evidence", ONE, lambda d: d["findings"][0].pop("evidence"), "evidence"),
        ("a level nobody knows", ONE, lambda d: d["findings"][0].update(level="High"), "level"), ("an ID without its part", ONE, lambda d: d["findings"][0].update(id="7"), "begin"),
        ("a decision by nobody", ONE, lambda d: d.update(decisions=[{"text": "approved"}]), "who decided")):
    found = t.faults(changed(d, change))
    case("found: " + name, any(word in x for x in found), found)
case("a field nobody knows is no fault", not t.faults(dict(ASK, extensions={"a": 1}, colour="red")))

j, wrong = t.join(ASK, [ONE, TWO])
case("the same problem stands once, with the highest level, all codes and all evidence", not wrong and len(j["findings"]) == 2 and j["findings"][0]["level"] == "Major"
     and set(j["findings"][0]["ids"]) == {"P1-1", "P2-1"} and j["findings"][0]["code"] == "CD-02, AB-01" and j["findings"][0]["evidence"] == "row P2-1; row P1-1", j)
case("nothing is lost, and one question asked twice stands once", j["count"] == {"findings given": 3, "findings joined": 2} and len(j["open"]) == 1 and j["not_checked"] == ["n"], j)
case("all parts done: the whole is done", j["whole"] == "done")
j, wrong = t.join(ASK, [ONE, changed(TWO, lambda d: d["findings"][0].update(condition="offline"))])
case("another condition keeps two findings apart", not wrong and len(j["findings"]) == 3, j)
j, wrong = t.join(ASK, [ONE, changed(TWO, lambda d: d["findings"][0].update(same_as=[], contradicts="P1-2"))])
case("a contradiction is shown, not settled", not wrong and j["contradictions"] == [["P1-2", "P2-1"]] and len(j["findings"]) == 3, j)
j, wrong = t.join(ASK, [ONE])
case("a part without an answer is found, and the whole is not done", wrong == ["part P2 has no answer"] and j["whole"] == "partial", wrong)
j, wrong = t.join(ASK, [ONE, changed(TWO, lambda d: d["parts"][0].update(outcome="partial", reason="r"))])
case("the whole is no better than its weakest part", not wrong and j["whole"] == "partial", j["whole"])
case("no approval appears by joining", j["decisions"] == [])
for name, results, word in (("a result for another handover", [ONE, dict(TWO, **{"for": "H2"})], "belongs to"), ("a part answered twice", [ONE, TWO, TWO], "twice"),
                            ("a part nobody asked for", [ONE, TWO, changed(ONE, lambda d: d.update(parts=[{"id": "P9", "outcome": "done"}], findings=[]))], "not asked"),
                            ("a twin that is not there", [ONE, changed(TWO, lambda d: d["findings"][0].update(same_as=["P1-9"]))], "in no result")):
    wrong = t.join(ASK, results)[1]
    case("found: " + name, any(word in x for x in wrong), wrong)

# requirements from the first file to the last
REQ = changed(ASK, lambda d: d.update(requirements=[{"id": "REQ-1", "text": "Says that nothing was booked", "version": "2"}, {"id": "REQ-2", "text": "Works offline"}],
                                      parts=[{"id": "P1", "want": "flow", "requirements": ["REQ-1@2", "REQ-2"]}, {"id": "P2", "want": "texts", "needs": ["P1"]}, {"id": "P3", "want": "icon"}]))
R1 = {"contract": "handoff-result/1", "for": "H1", "parts": [{"id": "P1", "outcome": "done", "requirements": ["REQ-1@2", "REQ-2"], "checked": "all paths end", "checked_by": "design lead", "owner": "design"}],
      "tests": [{"id": "T-1", "requirements": ["REQ-1@2"], "check": "refuse a payment"}]}
R2 = {"contract": "handoff-result/1", "for": "H1", "parts": [{"id": "P2", "outcome": "done", "checked_by": "AI", "owner": "language"}, {"id": "P3", "outcome": "left out", "reason": "nobody here for it"}]}
j, wrong = t.join(REQ, [R1, R2])
case("requirements are traced to parts and tests, and one without a test is named", not wrong and j["requirements"][0]["tests"] == ["T-1"] and j["without_test"] == ["REQ-2"], (j, wrong))
rep = t.report(REQ, j)
case("one table: passed says what was checked, AI alone is no pass, a part without an owner stands in it, nothing is approved",
     "passed: all paths end" in rep and "| checked by AI only | language |" in rep and "left out: nobody here for it" in rep and "2 of 3 parts hold it up" in rep, rep)
case("a serious finding makes its part fail in the table, whatever the outcome says", "failed: x" in t.report(REQ, t.join(REQ, [changed(R1, lambda d: d.update(findings=[finding("P1-1", "Major")])), R2])[0]))

# who checked, and what was not checked: nothing passes by a spelling or by silence
SOLO = {"contract": "handoff/1", "id": "H1", "goal": "g", "parts": [{"id": "P1", "want": "flow"}]}


def solo(gaps=(), **part):
    d = {"contract": "handoff-result/1", "for": "H1", "parts": [dict({"id": "P1", "outcome": "done", "checked": "all paths end"}, **part)], "not_checked": list(gaps)}
    j, wrong = t.join(SOLO, [d])
    return t.faults(d) + wrong, j, t.report(SOLO, j)


for by in ("AI", "ai", " Ai ", "A.I.", "AI assistant", "AI_CHECKED", "Claude", "claude-opus", "GPT4", "ChatGPT", "a script", "automated check", ["AI", "Claude"]):
    wrong, j, rep = solo(checked_by=by)
    case("AI alone is no pass, however it is written: %s" % by, not wrong and "| checked by AI only |" in rep and "passed" not in rep and "1 of 1 parts hold it up" in rep, rep)
case("the same with a person who still has to confirm", "checked by AI only, needs confirmation" in solo(checked_by="Claude", confirm_by="design lead")[2])
for by in (None, "", "  ", "-", "?", "n/a", "unknown", "not known", "nobody", "TBD", [], ["", "none"]):
    wrong, j, rep = solo(checked_by=by)
    case("without a checker it does not pass: %r" % (by,), not wrong and "not passed: it is not said who checked it" in rep and "ready for a decision" not in rep, rep)
case("the field missing altogether does not pass either", "not passed: it is not said who checked it" in solo()[2])
for by in ("Mai", "design lead", "Aisha, usability", ["AI", "design lead"]):
    wrong, j, rep = solo(checked_by=by)
    case("a named person passes it, and stands in the table: %s" % by, not wrong and "passed: all paths end (checked by " in rep and "ready for a decision" in rep, rep)
case("a checker that is no text is found", any("checked_by" in x for x in solo(checked_by={"name": "Mai"})[0]))

PERSON = {"checked_by": "design lead"}
wrong, j, rep = solo([{"text": "contrast in sunlight", "required": True, "part": "P1", "who": "lab"}], **PERSON)
case("a required check that was not done holds up its part, and the whole is not done", not wrong and "required check not done: contrast in sunlight" in rep and "passed" not in rep and "1 of 1 parts hold it up" in rep and j["whole"] == "partial", rep)
wrong, j, rep = solo([{"text": "contrast in sunlight", "required": True, "who": "lab"}], **PERSON)
case("without a part it holds up the whole", not wrong and "| required, holds up the whole | lab |" in rep and "1 required check is not done" in rep and "ready for a decision" not in rep, rep)
wrong, j, rep = solo([{"text": "a dark theme", "required": False, "part": "P1"}], **PERSON)
case("an optional one is shown and holds nothing up", not wrong and "| Not checked: a dark theme | optional, holds nothing up |" in rep and "ready for a decision" in rep and j["whole"] == "done", rep)
for gap in ("contrast in sunlight", {"text": "contrast in sunlight"}):
    wrong, j, rep = solo([gap], **PERSON)
    case("an older file is still read, and what is not marked counts as required: %s" % type(gap).__name__, not wrong and "(not said whether required)" in rep and "ready for a decision" not in rep and j["not_checked"] == [gap], rep)
rep = solo([{"text": "contrast", "required": True, "part": "P1"}], checked_by="AI", confirm_by="design lead")[2]
case("a missing check does not hide that a person has to confirm", "required check not done: contrast; checked by AI only, needs confirmation" in rep, rep)
for gap, word in (({"required": True}, "no text"), ({"text": "x", "required": "yes"}, "neither true nor false"), ({"text": "x", "required": 1}, "neither true nor false"), ({"text": "x", "part": "P7"}, "not in this result"), (3, "texts or objects")):
    found = t.faults({"contract": "handoff-result/1", "for": "H1", "parts": [{"id": "P1", "outcome": "done"}], "not_checked": [gap]})
    case("found: something not checked that is %s" % json.dumps(gap), any(word in x for x in found), found)
hit = t.impact(REQ, [R1, R2], ["REQ-1"])
case("a changed requirement reaches its part, the part that needs it and its test, and nothing else", hit["parts"] == ["P1"] and hit["through"] == ["P2"] and hit["tests"] == ["T-1"], hit)
for name, change, word in (("a reworded requirement", lambda d: d.update(requirements=[{"id": "REQ-1", "text": "Says sorry"}]), "other words"),
                           ("a requirement nobody handed over", lambda d: d["parts"][0].update(requirements=["REQ-1@2", "REQ-2", "REQ-9"]), "not handed over"),
                           ("a result on an old version", lambda d: d["parts"][0].update(requirements=["REQ-1@1", "REQ-2"]), "look at it again"),
                           ("a requirement that got lost", lambda d: d["parts"][0].update(requirements=["REQ-1@2"]), "no part of a result names it")):
    wrong = t.join(REQ, [changed(R1, change), R2])[1]
    case("found: " + name, any(word in x for x in wrong), wrong)
for name, d, change, word in (("a test without a requirement", R1, lambda d: d["tests"][0].pop("requirements"), "names no requirement"),
                              ("texts without their situation", REQ, lambda d: d["parts"][1].update(kind="texts"), "no context of use"),
                              ("a situation with a gap", REQ, lambda d: d.update(context=[{"part": "P2", "place": "phone"}]), "time_to_read"),
                              ("an approval by an assistant", R1, lambda d: d.update(decisions=[{"text": "approved", "by": "AI assistant", "where_said": "chat"}]), "no decision of a person")):
    found = t.faults(changed(d, change))
    case("found: " + name, any(word in x for x in found), found)

with tempfile.TemporaryDirectory() as tmp:
    files = []
    for n, d in enumerate((ASK, ONE, TWO)):
        files.append(pathlib.Path(tmp) / ("%d.json" % n))
        files[-1].write_text(json.dumps(d), encoding="utf-8")
    run = lambda *a: subprocess.run([sys.executable, "-B", str(HERE / "together.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
    out = pathlib.Path(tmp) / "joined.json"
    r = run("join", *files, "--markdown", "--out", out)
    case("from the command line: the table, the file and the count", r.returncode == 0 and "| 1 | CD-02, AB-01 | Major |" in r.stdout and "3 findings became 2" in r.stdout and json.loads(out.read_text(encoding="utf-8"))["whole"] == "done", r.stdout + r.stderr)
    case("results in the wrong order are refused", run("join", files[1], files[0]).returncode == 1)
    for n, d in enumerate((REQ, R1, R2)):
        files[n].write_text(json.dumps(d), encoding="utf-8")
    r = run("impact", *files, "--changed", "REQ-1")
    case("from the command line: what a change reaches, and the report", r.returncode == 0 and "Tests to run again: T-1" in r.stdout and "Not touched, as far as the files say: P3" in r.stdout
         and "| Part | State |" in run("join", *files, "--report").stdout, r.stdout + r.stderr)
    case("a change of an unknown requirement is refused", run("impact", *files, "--changed", "REQ-7").returncode == 1)
    files[0].write_text("{", encoding="utf-8")
    case("a broken file is no result", run("check", files[0]).returncode == 2)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
