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
    files[0].write_text("{", encoding="utf-8")
    case("a broken file is no result", run("check", files[0]).returncode == 2)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
