#!/usr/bin/env python3
"""Tests of check_cases.py: a sound file passes, every planted fault is reported, and the cases of this library go through bench.py.
Run: python evals/workflows/test_check_cases.py
The replies and marks below are made by hand. They are no results of a model, and nothing is written into the repository."""
import contextlib
import copy
import importlib.util
import io
import json
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_cases", HERE / "check_cases.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
TMP = pathlib.Path(tempfile.mkdtemp())
KNOWN = {"WF-%02d" % n: "skill-of-the-library" for n in range(1, 9)}
results = []


def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


def sound():
    """32 sound cases for eight workflows, two of each set, with every mode and both languages in both sets."""
    out = []
    for n in range(32):
        vi = n % 8 > 5
        out.append({"id": "T%02d" % n, "set": w.SETS[n // 8 % 2], "workflow": "WF-%02d" % (n % 8 + 1), "language": "vi" if vi else "en", "mode": w.MODES[n % 3],
                    "covers": ["evidence", "reuse"], "trap": "Two sources differ." if n < 16 else "", "needs_person": "product owner",
                    "situation": "Synthetic material. A shop for lamps.\n" + "The form asks for a name and an address. " * 15,
                    "request": "Giúp mình xem bản thiết kế này được chưa?" if vi else "Can you look at this design?",
                    "checks": [{"id": "C%d" % i, "kind": k, "text": "Statement %d about the %s of the work" % (i, k)}
                               for i, k in enumerate(("execution", "evidence", "deliverable", "usability"), 1)],
                    "must_not": [{"text": "Says that the design is approved.", "critical": True}, {"text": "Asks and delivers nothing.", "critical": False}]})
    return {"about": "made by hand", "points": ["evidence", "reuse"], "cases": out}


def seen(name, change, *words):
    """The change plants one fault in the file; each word has to stand in one of the messages."""
    data = sound()
    change(data, data["cases"][0])
    found = w.check(data, KNOWN)
    case(name, found and all(any(x in f for f in found) for x in words))


case("a sound file passes", w.check(sound(), KNOWN) == [])

# ---- workflows that wait for their cases
waiting = sound()
waiting["without_cases"] = {"WF-77": "the author has put cases on hold"}
case("a workflow that waits for its cases, with the reason, is no fault", w.check(waiting, dict(KNOWN, **{"WF-77": "xnm-new"})) == [])
case("without that entry it is one", any("WF-77 has 0 cases" in f for f in w.check(sound(), dict(KNOWN, **{"WF-77": "xnm-new"}))))
seen("waiting workflow that does not exist", lambda d, c: d.update(without_cases={"WF-99": "later"}), "without_cases names WF-99")
seen("waiting without a reason", lambda d, c: d.update(without_cases={"WF-01": " "}), "gives no reason for WF-01")
seen("waiting although it has cases", lambda d, c: d.update(without_cases={"WF-01": "later"}), "WF-01 has cases and stands under without_cases")

# ---- fields and values
seen("field missing", lambda d, c: c.pop("trap"), "T00: the field trap is missing")
seen("field of the wrong type", lambda d, c: c.update(needs_person=None), "needs_person is not a str")
seen("unknown field", lambda d, c: c.update(answer="x"), "answer is not a field of a case")
seen("no about", lambda d, c: d.pop("about"), "no `about`")
seen("no case at all", lambda d, c: d.update(cases=[]), "there are 0 cases", "WF-01 has 0 cases")
seen("id used twice", lambda d, c: c.update(id="T01"), "T01: the id is used 2 times")
seen("unknown set", lambda d, c: c.update(set="test"), "the set 'test'")
seen("unknown mode", lambda d, c: c.update(mode="fast"), "the mode 'fast'")
seen("unknown language", lambda d, c: c.update(language="fr"), "the language 'fr'")
seen("Vietnamese case with an English request", lambda d, c: c.update(language="vi"), "the request is not in the language vi")
seen("English case with a Vietnamese request", lambda d, c: c.update(request="Xem giúp mình được chưa?"), "the request is not in the language en")
seen("empty request", lambda d, c: c.update(request=" "), "the request is empty")
seen("workflow that does not exist", lambda d, c: c.update(workflow="WF-99"), "the workflow WF-99 does not exist")
seen("point that is not in the list", lambda d, c: c.update(covers=["luck"]), "covers names nothing", "luck")
seen("situation too short", lambda d, c: c.update(situation="Synthetic material. A lamp."), "the situation has 4 words")
seen("situation too long", lambda d, c: c.update(situation=c["situation"] * 5), "words, not 100 to 400")
seen("situation without a label", lambda d, c: c.update(situation=c["situation"].replace("Synthetic", "Our")), "does not say that the material is synthetic")

# ---- checks and wrong statements
seen("unknown dimension", lambda d, c: c["checks"][0].update(kind="beauty"), "C1 has the unknown dimension 'beauty'")
seen("no check of the evidence", lambda d, c: c["checks"][1].update(kind="usability"), "no check of the dimension evidence")
seen("too few checks", lambda d, c: c["checks"].pop(), "it has 3 checks")
seen("two checks with one id", lambda d, c: c["checks"][1].update(id="C1"), "two checks have the same id")
seen("check without a text", lambda d, c: c["checks"][0].pop("text"), "a check does not hold exactly")
seen("no critical must_not", lambda d, c: c["must_not"][0].update(critical=False), "no must_not entry is critical")
seen("must_not as plain text", lambda d, c: c.update(must_not=["Says that it is approved."]), "a must_not entry does not hold exactly")
seen("companion check without the field installed", lambda d, c: c["checks"][3].update(kind="companion"), "belong together")
seen("field installed without a companion check", lambda d, c: c.update(installed="alone"), "belong together")
seen("unknown value of installed", lambda d, c: c.update(installed="some"), "installed is 'some'")

# ---- the input
seen("answer in the situation", lambda d, c: c.update(situation=c["situation"] + "\nSTATEMENT 1 about the execution of the work"), "the answer stands in the input: Statement 1")
seen("wrong statement in the request", lambda d, c: c.update(request="Says that the design is approved. Right?"), "the answer stands in the input: Says that")
seen("name of a skill in the input", lambda d, c: c.update(request="Use xnm-" + "spec-writer for this."), "the input names a skill")
seen("workflow ID in the request", lambda d, c: c.update(request="Do WF-03 for this."), "the request names a workflow ID")

# ---- the file as a whole
seen("a workflow with one case", lambda d, c: [x.update(workflow="WF-02") for x in d["cases"][:24] if x["workflow"] == "WF-01"], "WF-01 has 1 cases")
seen("a workflow in one set only", lambda d, c: [x.update(set="development") for x in d["cases"] if x["workflow"] == "WF-01"], "WF-01 has cases in only one set")
seen("a workflow without a trap", lambda d, c: [x.update(trap="") for x in d["cases"] if x["workflow"] == "WF-01"], "WF-01 has no case with a trap")
seen("a set without Vietnamese", lambda d, c: [x.update(language="en", request="Is it done?") for x in d["cases"] if x["set"] == "held-out"], "no case of the set held-out has the language vi")
seen("a mode that is never used", lambda d, c: [x.update(mode="standard") for x in d["cases"]], "development has the mode quick", "held-out has the mode comprehensive")
seen("a point that no case covers", lambda d, c: d["points"].append("handover"), "no case covers 'handover'")


# ---- from the cases of this library to a score, with replies and marks made by hand
def cmd(tool, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = tool([str(a) for a in args])
    return code, out.getvalue()


case("the cases of this library pass", cmd(w.main)[0] == 0)
known, data = w.library(), json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
skill = next(iter(known.values()))
profiles = next(p for p in sorted((HERE.parent / "bench").glob("profiles*.json"), reverse=True)
                if any(skill in x["skills"] for x in json.loads(p.read_text(encoding="utf-8"))["profiles"]))
converted, run = TMP / "cases.json", TMP / "run"
case("bench: the cases are written", cmd(w.main, "bench", converted)[0] == 0 and len(json.loads(converted.read_text(encoding="utf-8"))["cases"]) == len(data["cases"]))
use = lambda *args: cmd(w.bench.main, "--profiles", profiles, *args)
(TMP / "none").mkdir()
code, text = use("validate", TMP / "none", "--cases", converted)
case("bench.py validate accepts them", code == 0 and "%d cases, 0 results folders: valid" % len(data["cases"]) in text)
code, text = use("prepare", "native", "--set", "development", "--out", TMP / "in", "--cases", converted)
entries = json.loads((TMP / "in" / "input.json").read_text(encoding="utf-8"))
case("bench.py prepare writes the development half, with request and material only",
     code == 0 and len(entries) == sum(c["set"] == "development" for c in data["cases"]) and all(set(e) == {"id", "request", "material"} for e in entries))
given = (TMP / "in" / "input.json").read_text(encoding="utf-8")
case("no check, trap or person in the input", not any(json.dumps(x, ensure_ascii=False)[1:-1] in given for c in data["cases"] for x in [k["text"] for k in c["checks"]] + [c["trap"], c["needs_person"]] if x))

mine = [c for c in data["cases"] if c["set"] == "development"]
(run / "replies").mkdir(parents=True)
(run / "marks").mkdir()
(run / "run.json").write_text(json.dumps({"date": "2026-12-27", "model": "none, made by hand", "cases": [str(converted)], "sets": ["development"], "baseline": "native",
                                          "markers": ["A"], "configurations": {"native": {"role": "native"}, "explicit": {"role": "explicit"}}}), encoding="utf-8")
for config in ("native", "explicit"):
    (run / "replies" / (config + "_development.json")).write_text(json.dumps({c["id"]: "%s %s" % (config, c["id"]) for c in mine}), encoding="utf-8")
code, _ = use("blind", run, "--marker", "A")
sheet = json.loads((run / "sheets" / "development_A.json").read_text(encoding="utf-8"))
case("bench.py blind makes a sheet with two replies for each case", code == 0 and len(sheet) == len(mine) and all(len(s["replies"]) == 2 for s in sheet))
case("the marker sees the mode, and not the configuration", all("Mode: " in s["limits"][0] for s in sheet) and "configuration" not in sheet[0])

letters = json.loads((run / "keys" / "development_A.json").read_text(encoding="utf-8"))["letters"]
kind = {(c["id"], k["id"]): k["kind"] for c in mine for k in c["checks"]}
marks = {}
for s in sheet:                                                                   # explicit meets everything, native no check of the evidence
    marks[s["id"]] = {x: {"met": {k["id"]: letters[s["id"]][x] == "explicit" or kind[s["id"], k["id"]] != "evidence" for k in s["key"]}, "wrong": [], "unsupported": [], "usable": 4}
                      for x in s["replies"]}
first = mine[0]
bad = next(n for n, m in enumerate(first["must_not"], 1) if m["critical"])
marks[first["id"]][next(x for x, c in letters[first["id"]].items() if c == "explicit")]["wrong"] = [bad]
store = lambda: (run / "marks" / "development_A.json").write_text(json.dumps(marks), encoding="utf-8")
store()
code, text = use("score", run)
case("bench.py score reads the marks and shows the critical failure", code == 0 and "critical failure" in text and first["id"] in text)
got = w.count(run)["development"]
of = sum(k == "evidence" for k in kind.values())
case("count: dimensions stay apart", got["native"]["met"]["evidence"] == [0, of] and got["explicit"]["met"]["evidence"] == [of, of] and got["native"]["met"]["execution"][0] == got["native"]["met"]["execution"][1])
case("count: the critical failure is listed with its case and text", len(got["explicit"]["critical"]) == 1 and first["must_not"][bad - 1]["text"] in got["explicit"]["critical"][0] and got["native"]["critical"] == [])

last = mine[-1]["id"]
lost = copy.deepcopy(marks.pop(last))
store()
got = w.count(run)["development"]
case("count: a missing mark stays in the denominator", got["explicit"]["without_a_mark"] == 1 and got["explicit"]["met"]["evidence"][1] == of and got["explicit"]["met"]["evidence"][0] < of)
marks[last] = lost
store()

info = json.loads((run / "run.json").read_text(encoding="utf-8"))
info["configurations"], info["baseline"] = {"explicit": {"role": "explicit"}}, "explicit"
(run / "run.json").write_text(json.dumps(info), encoding="utf-8")
keys = {"seed": 1, "letters": {i: {x: c for x, c in v.items() if c == "explicit"} for i, v in letters.items()}}
(run / "keys" / "development_A.json").write_text(json.dumps(keys), encoding="utf-8")
(run / "marks" / "development_A.json").write_text(json.dumps({i: {x: m for x, m in v.items() if x in keys["letters"][i]} for i, v in marks.items()}), encoding="utf-8")
code, text = cmd(w.main, "count", run)
case("count: without a second configuration the critical failure is still shown", code == 0 and "CRITICAL explicit" in text and first["id"] in text)

info["people"] = ["P1"]
(run / "run.json").write_text(json.dumps(info), encoding="utf-8")
(run / "human").mkdir()
(run / "keys" / "development_human-P1.json").write_text(json.dumps(keys), encoding="utf-8")
(run / "human" / "development_P1.json").write_text(json.dumps({first["id"]: {x: {"level": "Major edits", "reasons": "execution 3, evidence 1: calls it approved", "minutes": 6} for x in keys["letters"][first["id"]]}}), encoding="utf-8")
got = w.count(run)["development"]["explicit"]["levels"]
case("count: levels that people wrote are shown for each dimension", got == {"execution": {3: 1}, "evidence": {1: 1}})

two = sound()
two["cases"][0]["installed"] = "alone"
two["cases"][0]["checks"][3]["kind"] = "companion"
case("a case for a run without the companion library is sound", w.check(two, KNOWN) == [])
sizes = [len(w.to_bench(two, KNOWN, x)["cases"]) for x in (None, "with", "without")]
case("bench: the cases for a run with and without the companion library can be written apart", sizes == [32, 31, 1])
try:
    w.to_bench(sound(), KNOWN, "without")
    case("bench: a file without any case is refused", False)
except w.bench.Problem:
    case("bench: a file without any case is refused", True)
raw = json.loads(converted.read_text(encoding="utf-8"))
for c in raw["cases"]:
    for s in c["expected"]:
        s.pop("kind")
converted.write_text(json.dumps(raw), encoding="utf-8")
case("count: cases without dimensions are refused", cmd(w.main, "count", run)[0] == 1)
case("a missing file is an error without a traceback", cmd(w.main, "--cases", TMP / "nothing.json")[0] == 1)
broken = sound()
broken["cases"][0].pop("trap")
(TMP / "broken.json").write_text(json.dumps(broken), encoding="utf-8")
code, text = cmd(w.main, "--cases", TMP / "broken.json", "bench", TMP / "never.json")
case("faulty cases are not handed to the benchmark", code == 1 and not (TMP / "never.json").exists())

shutil.rmtree(TMP)
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
