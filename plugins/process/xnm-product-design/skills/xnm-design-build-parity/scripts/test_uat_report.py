#!/usr/bin/env python3
"""Tests of uat_report.py: classes, the recommendation in page and workbook, a possible danger, builds, wrong files. All material is invented."""
import copy, json, pathlib, re, sys, tempfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qa_book as qa
import uat_report as u

bad = done = 0


def check(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


def codes(d, level="CM"):
    return {(x["code"], x["where"]) for x in u.check(d) if x["level"] in level}


SCENE = {"id": "S-01", "title": "Order", "screen": "Cart", "expected": "A summary", "source": "Specification 2.1", "result": "passed", "build": "b2", "evidence": "Recording 1"}
SEEN = {"id": "O-01", "scenario": "S-01", "title": "The total is missing", "time": "2026-01-01 10:00", "screen": "Cart", "build": "b2", "device": "Tablet", "role": "Buyer", "expected": "The total", "source": "Specification 2.2", "happened": "No total", "effect": "People guess", "frequency": "Once", "evidence": "Picture 1", "class": "build defect", "severity": "S2", "status": "New", "action": "Show it", "owner": "Team", "due": "2026-01-09", "done_when": "It is shown"}
BASE = {"product": "Shop", "purpose": "Go or not", "design": "v2", "build": "b2", "accepted_by": "Lead", "company": "Orderly", "department": "Design", "author": "Mai Keller", "version": "1", "released": "2026-01-02", "scenarios": [dict(SCENE, id="S-0%d" % i, must=i == 1) for i in range(1, 6)], "observations": []}
case = lambda *obs, **more: {**copy.deepcopy(BASE), "observations": [dict(SEEN, **o) for o in obs], **more}
word = lambda d: u.judged(d)["recommendation"]

check("nothing to put right", not u.check(BASE), u.check(BASE))
check("all tested, nothing open: ready", word(BASE) == "Ready for acceptance", u.judged(BASE))
check("an open defect: conditional", word(case({})) == "Conditionally ready")
check("an open S1: not ready", word(case({"severity": "S1"})) == "Not ready")
check("agreed S1 are counted", word(case({"severity": "S1"}, s1_allowed=1)) == "Conditionally ready")
check("a verified defect with proof is closed", word(case({"status": "Verified", "fixed_in": "b2", "retest": {"result": "passed", "evidence": "Recording 2"}})) == "Ready for acceptance")
check("a verified defect without proof is told", ("UAT-10", "entries") in codes(case({"status": "Verified"})))
few = copy.deepcopy(BASE)
for s in few["scenarios"][:3]:
    s.update(result="not tested", reason="No time")
check("too little tested", word(few) == "Insufficient evidence")
other = copy.deepcopy(BASE)
for s in other["scenarios"]:
    s["build"] = "b1"
check("results of another build say nothing", word(other) == "Insufficient evidence" and ("UAT-04", "S-01") in codes(other))

no_source = case({"source": "", "severity": "S2"})
check("no source: only a possible defect", u.kind(no_source["observations"][0]) == "possible build defect" and ("UAT-06", "O-01") in codes(no_source))
check("one class each", ("UAT-06", "O-01") in codes(case({"class": ["opinion", "unclear"]})))
check("an unknown class is refused", ("UAT-06", "O-01") in codes(case({"class": "bug"})))
for c in ("design improvement", "missing requirement", "data or environment", "opinion"):
    check("%s stops nothing" % c, word(case({"class": c, "severity": ""})) == "Ready for acceptance", u.judged(case({"class": c, "severity": ""})))
check("an idea keeps its place in the plan", "Show it" in json.dumps(next(s for s in u.report(case({"class": "design improvement"}), HERE)["sections"] if s["id"] == "actions")))
check("an opinion asks for nothing", not any(s["id"] == "actions" for s in u.report(case({"class": "opinion"}), HERE)["sections"]))
vague = copy.deepcopy(BASE)
vague["scenarios"][0].update(expected="", source="not specified", result="blocked", reason="No rule")
check("not specified needs a question and an owner", ("UAT-03", "S-01") in codes(vague))
vague["scenarios"][0].update(question="What is the rule?", owner="Lead")
check("with both it is in order", ("UAT-03", "S-01") not in codes(vague), codes(vague))
check("no plan is told", ("UAT-08", "O-01") in codes(case({"owner": ""})))

danger = case({"danger": True, "severity": "", "store": "North", "shift": "night"}, also={"store": "Store", "shift": "Shift"})
page = u.report(danger, HERE)
check("a possible danger never stands under ready", word(danger) != "Ready for acceptance")
check("it is the first thing on the page", page["sections"][0]["blocks"][0].get("tone") == "danger", page["sections"][0]["blocks"][0])
check("it gets no severity here", ("UAT-07", "O-01") in codes(dict(danger, observations=[dict(danger["observations"][0], severity="S1")])))
check("facts this product needs are asked for", ("UAT-09", "O-01") in codes(case({}, also={"store": "Store"})) and ("UAT-09", "O-01") not in codes(danger))

check("a possible danger waits, whatever its class", all(word(case({"danger": True, "severity": "", "class": c})) == "Safety decision open" for c in u.CLASSES))
check("a severity beside it makes nothing milder", word(case({"danger": True, "severity": "S0"})) == "Safety decision open")
proof = {"fixed_in": "b2", "retest": {"result": "passed", "evidence": "Recording 2"}}
said = lambda result, **more: case({"danger": True, "severity": "", "decided": {"by": "Safety lead", "on": "2026-01-03", "evidence": "Minutes 4", "result": result}, **more})
closed = case({"danger": True, "severity": "", "status": "Closed", **proof})
check("closing is no decision", word(closed) == "Safety decision open" and ("UAT-07", "O-01") in codes(closed))
check("a decision without a name counts for nothing", word(case({"danger": True, "severity": "", "decided": {"result": "no danger"}})) == "Safety decision open")
check("a confirmed danger is an S0", word(said("danger")) == "Not ready" and u.judged(said("danger"))["open_by_severity"] == {"S0": 1})
check("mended and decided: closed", word(said("danger", status="Verified", **proof)) == "Ready for acceptance")
check("no danger: an ordinary defect", word(said("no danger", severity="S2")) == "Conditionally ready")


def one(**change):
    d = copy.deepcopy(BASE)
    d["scenarios"][0].update(change)
    return d


check("a main scenario not tested weighs more than the share", word(one(result="not tested", reason="No time")) == "Insufficient evidence")
check("another one does not", word(one(result="not tested", reason="No time", must=False)) == "Conditionally ready")
check("a failed main scenario: not ready", word(one(result="failed")) == "Not ready")
check("not applicable needs a reason", word(one(result="not applicable", must=False)) == "Conditionally ready" and word(one(result="not applicable", must=False, reason="Not sold here")) == "Ready for acceptance")
check("passed against nothing is not tested", word(one(source="not specified", must=False)) == "Conditionally ready")
cover = dict(copy.deepcopy(BASE), cover={"requirements": ["Specification 2.1", "PU-2"], "roles": ["Buyer"], "states": ["offline"]})
cover["scenarios"][1].update(source="PU-20", role="Buyer")
check("what was agreed and not tried is named", u.gaps(cover) == ["PU-2", "offline"] and word(cover) == "Conditionally ready" and "PU-2, offline" in u.report(cover, HERE)["sections"][0]["lead"], u.gaps(cover))
check("a tried scenario also says the facts of this product", ("UAT-09", "S-01") in codes(dict(BASE, also={"store": "Store"})))

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    put = lambda name, d, **more: (t / name).write_text(json.dumps(dict(d, **more)), encoding="utf-8")
    put("b1.json", case({"danger": True, "severity": ""}), build="b1")
    put("b2.json", BASE, earlier=["b1.json"])
    d = u.load(t / "b2.json")
    check("a danger follows into the next build", word(d) == "Safety decision open" and ("UAT-07", "O-01") in codes(d))
    put("b2.json", said("no danger", status="Closed", **proof), earlier=["b1.json"])
    put("b3.json", BASE, earlier=["b1.json", "b2.json"])
    check("the latest word on it counts", word(u.load(t / "b3.json")) == "Ready for acceptance", u.judged(u.load(t / "b3.json")))
    put("b2.json", said("danger"), earlier=["b1.json"])
    check("a confirmed one that is still open follows too", word(u.load(t / "b3.json")) == "Not ready")
    for name, d in (("danger", case({"danger": True, "severity": "", "class": "opinion"})), ("failed", one(result="failed")), ("open", one(result="blocked", reason="x")), ("gap", cover)):
        u.book(d, t / (name + ".xlsx"))
        check("workbook as page: " + name, qa.summary(qa.rows_of(t / (name + ".xlsx")))["recommendation"] == word(d))

EX = HERE / "example-uat"
data = u.load(EX / "uat-data.json")
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    check("the example has nothing to put right", not any(codes(u.load(f)) for f in EX.glob("*.json")), codes(data))
    for name in sorted(f.stem for f in EX.glob("*.json")):
        x = u.load(EX / (name + ".json"))
        u.book(x, t / (name + ".xlsx"))
        s = qa.summary(qa.rows_of(t / (name + ".xlsx")))
        check("%s: workbook and page recommend the same" % name, s["recommendation"] == word(x) and s["open_by_severity"] == u.judged(x)["open_by_severity"], s)
    if (t / "uat-b1.xlsx").exists():
        r = qa.retest(qa.rows_of(t / "uat-b1.xlsx"), qa.rows_of(t / "uat-data.xlsx"))
        check("the workbooks of two builds can be compared", "O-09" in r["resolved"] and "O-02" in r["still open"], r)
    try:
        u.builder()
        there = True
    except u.Wrong:
        there = False
    if there:
        out = t / "uat.html"
        check("page is made", u.main(["page", str(EX / "uat-data.json"), "--out", str(out)]) == 0)
        text = out.read_text(encoding="utf-8")
        check("defects and ideas stand apart", 'id="defects"' in text and 'id="improvements"' in text)
        check("nothing from the network", not re.search(r'(?:src|href)="https?:', text))
        check("nothing is left beside the data", not (EX / ".uat-report.json").exists())
        loc = dict(copy.deepcopy(data), language="de", words={"accept": "Empfehlung: {word}", "not_ready": "Noch nicht", "danger": "Zuerst"}, earlier=[])
        (t / "de.json").write_text(json.dumps(loc), encoding="utf-8")
        for f in EX.glob("*.svg"):
            (t / f.name).write_bytes(f.read_bytes())
        u.main(["page", str(t / "de.json"), "--out", str(t / "de.html")])
        check("words of another language are used", "Empfehlung: Noch nicht" in (t / "de.html").read_text(encoding="utf-8"))
    check("start writes a file and does not overwrite", u.main(["start", str(t / "new.json")]) == 0 and u.main(["start", str(t / "new.json")]) == 2)
    check("an unfinished file is told", u.main(["check", str(t / "new.json")]) == 1)
    for n, wrong in enumerate(("{", "[]", '{"scenarios": {}}', '{"observations": [{"title": "x"}]}')):
        (t / "w.json").write_text(wrong, encoding="utf-8")
        check("wrong file %d" % n, u.main(["check", str(t / "w.json")]) == 2)
print("%d checks, %d wrong" % (done, bad))
print("ALL PASSED" if not bad else "FAILED")
sys.exit(1 if bad else 0)
