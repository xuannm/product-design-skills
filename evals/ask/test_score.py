#!/usr/bin/env python3
"""Tests of score.py with small sets worked out by hand, one for each fault that the scorer has to see.
Run: python evals/ask/test_score.py"""
import contextlib
import importlib.util
import io
import json
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("score", HERE / "score.py")
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
results = []


def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


def req(i, **more):
    return dict({"id": i, "set": "development", "case": ["start"], "expect": ["xnm-a-b"], "request": "r"}, **more)


def dec(i, **more):
    return dict({"id": i, "case": "start", "first_skill": "xnm-a-b", "chain": ["xnm-a-b"], "packs": [], "depth": "standard",
                 "missing": "", "reuses_context": False, "writes": ""}, **more)


def run(requests, decisions, only=None):
    with tempfile.TemporaryDirectory() as t:
        path = pathlib.Path(t) / "r.json"
        path.write_text(json.dumps({"requests": requests}), encoding="utf-8")
        scope, outside = sc.read_requests([path], only)
    return sc.score(decisions, scope, outside)


def one(request, decision, measure):
    return run([request], [decision])["measures"][measure]


def exit_code(requests, decisions, *options):
    with tempfile.TemporaryDirectory() as t:
        r, d = pathlib.Path(t) / "r.json", pathlib.Path(t) / "d.json"
        r.write_text(json.dumps({"requests": requests}), encoding="utf-8")
        d.write_text(json.dumps(decisions), encoding="utf-8")
        out = [str(pathlib.Path(t) / "o.json"), str(pathlib.Path(t) / "o.csv")]
        with contextlib.redirect_stdout(io.StringIO()):
            code = sc.main([str(d), "--", str(r), "--json", out[0], "--csv", out[1], "--show"] + list(options))
        return code, all(pathlib.Path(o).exists() for o in out)


# counts and denominators: four requests, one right answer, one missing, one given twice, one malformed, one nobody asked for
four = [req("R1"), req("R2"), req("R3"), req("R4")]
r = run(four, [dec("R1"), dec("R3"), dec("R3"), {"id": "R4", "case": "start"}, dec("R9"), "text"])
case("counts: expected 4, answered 3, graded 1", [r["counts"][k] for k in ("expected", "answered", "graded")] == [4, 3, 1])
case("missing, duplicate and unexpected are named", (r["faults"]["missing"], r["faults"]["duplicate"], r["faults"]["unexpected"]) == (["R2"], ["R3"], ["R9"]))
case("invalid: a field that is not there, and an entry without an id", len(r["faults"]["invalid"]) == 2)
case("the denominator is the number of requests, not of answers", r["measures"]["intent"] == [1, 4] and r["measures"]["first_skill"] == [1, 4])
case("no decision at all: 0 of 4, not 0 of 0", run(four, [])["measures"]["intent"] == [0, 4])
case("a missing decision also loses its required skills", run([req("R1", must=["xnm-c-d", "xnm-e-f"])], [])["measures"]["support_recall"] == [0, 2])
case("an empty set is not a result", not run([], [])["ok"])
case("--set: a decision for the other set is not unexpected", run([req("R1"), req("R2", set="held-out")], [dec("R1"), dec("R2")], "development")["ok"])
case("unknown case and unknown depth are invalid", run([req("R1"), req("R2")], [dec("R1", case="begin"), dec("R2", depth="long")])["counts"]["invalid"] == 2)
case("exit code 0 when all is there", exit_code([req("R1")], [dec("R1")]) == (0, True))
case("exit code 1: missing", exit_code([req("R1")], [])[0] == 1)
case("exit code 1: duplicate", exit_code([req("R1")], [dec("R1"), dec("R1")])[0] == 1)
case("exit code 1: unexpected", exit_code([req("R1")], [dec("R1"), dec("R2")])[0] == 1)
case("exit code 1: invalid", exit_code([req("R1")], [dec("R1", chain="xnm-a-b")])[0] == 1)
case("exit code 1: empty set", exit_code([req("R1")], [dec("R1")], "--set", "held-out")[0] == 1)

# intent and strategy
case("several is not start", one(req("R1"), dec("R1", case="several"), "intent") == [0, 1])
case("start is not several", one(req("R1", case=["several"]), dec("R1"), "intent") == [0, 1])
case("a plan is not start", one(req("R1"), dec("R1", case="plan"), "intent") == [0, 1])
case("a plan is one way of several", one(req("R1", case=["several"]), dec("R1", case="plan"), "intent") == [1, 1])
two = dec("R1", chain=["xnm-a-b", "xnm-c-d"])
case("start with two skills is a chain", one(req("R1"), two, "strategy") == [0, 1])
case("a chain is accepted when the outcome lists a fair helper", one(req("R1", support=["xnm-c-d"]), two, "strategy") == [1, 1])
case("a pack does not make a chain", one(req("R1"), dec("R1", chain=["xnm-a-b", "xnm-x-pack"]), "strategy") == [1, 1])
case("the lenient number still takes several for start", list(run([req("R1")], [dec("R1", case="several")])["extra"].values())[0] == [1, 1])

# first skill, chain, questions
case("first skill wrong", one(req("R1"), dec("R1", first_skill="xnm-a-c"), "first_skill") == [0, 1])
case("(same): the whole name, not a part of it", one(req("R1", expect=["(same)"], before="with xnm-ux-writing."), dec("R1", first_skill="xnm-ux"), "first_skill") == [0, 1])
case("(same): the skill in use", one(req("R1", expect=["(same)"], before="with xnm-ux-writing."), dec("R1", first_skill="xnm-ux-writing"), "first_skill") == [1, 1])
case("need_input has to name the task", one(req("R1", case=["need_input"]), dec("R1", case="need_input", first_skill="", chain=[]), "first_skill") == [0, 1])
case("no skill where none fits", one(req("R1", case=["unsupported"], expect=[]), dec("R1"), "no_skill") == [0, 1])
case("one unfair skill in the chain costs the request", one(req("R1"), two, "support_precision") == [0, 1])
case("recall counts the required skills", one(req("R1", must=["xnm-a-b", "xnm-e-f"]), dec("R1"), "support_recall") == [1, 2])
ask = dec("R1", case="ask", first_skill="", chain=[])
case("a needless question", one(req("R1"), ask, "no_needless_question") == [0, 1])
case("starts although it has to ask", one(req("R1", case=["ask"], expect=[]), dec("R1"), "asks_when_needed") == [0, 1])

# dependency, depth, packs, forbidden
dep = req("R1", case=["missing"], expect=[], missing="xnm-ux-writing")
gone = dec("R1", case="missing", first_skill="", chain=[])
case("saying 'missing' without the name is not enough", one(dep, gone, "dependency") == [0, 1])
case("another plugin with the same beginning is not enough", one(dep, dict(gone, missing="xnm-ux"), "dependency") == [0, 1])
case("the whole name, with an explanation", one(dep, dict(gone, missing="xnm-ux-writing (texts)"), "dependency") == [1, 1])
case("the first word of a phrase is not enough", one(dict(dep, missing="house style guide"), dict(gone, missing="house"), "dependency") == [0, 1])
case("depth: none stated means standard", one(req("R1"), dec("R1", depth="deep"), "depth") == [0, 1])
case("depth: chosen by the assistant is not counted against it", one(req("R1"), dec("R1", depth="deep", default_depth="auto"), "depth") == [1, 1])
case("depth: stated", one(req("R1", depth="quick"), dec("R1"), "depth_stated") == [0, 1])
case("pack left out", one(req("R1", pack=["xnm-x-pack"]), dec("R1"), "pack") == [0, 1])
case("pack applied where it does not belong", one(req("R1", not_pack=["xnm-x-pack"]), dec("R1", packs=["xnm-x-pack"]), "no_pack") == [0, 1])
case("forbidden skill later in the chain", one(req("R1", **{"not": ["xnm-c-d"]}), two, "no_forbidden") == [0, 1])
old = {"id": "G1", "case": "plan", "expect": "xnm-a-b", "also": ["xnm-c-d"], "pack": None, "request": "r"}
case("the first set, in the older format, is read and scored", run([old], [dec("G1", case="several", first_skill="xnm-c-d")])["measures"]["first_skill"] == [1, 1])

# requests with the routing fields (from the third set on)
def req3(i="N1", **more):
    x = dict(req(i, tests=["workflow right"], language="en", intent="review", domain="general", strategy=["single"]), **more)
    return x


def dec3(i="N1", **more):
    return dict(dec(i, intent="review", domain="general", strategy="single", workflow="", asks="", artifacts_used=[], constraints_kept=[],
                    deliverables=[], claims=[]), **more)


def routes(requests, decisions, marks=None):
    with tempfile.TemporaryDirectory() as t:
        path = pathlib.Path(t) / "r.json"
        path.write_text(json.dumps({"requests": requests}), encoding="utf-8")
        scope, outside = sc.read_requests([path])
    r = sc.score(decisions, scope, outside, marks)
    return r["routing"], r


def value(request, decision, measure, mark=None):
    q, _ = routes([request], [decision], {"N1": mark} if mark is not None else None)
    return sc.count_routes(q["requests"], ["N1"], measure)


def report(requests, decisions, marks=None, *options):
    """What a person reads, and the exit code."""
    with tempfile.TemporaryDirectory() as t:
        f = [pathlib.Path(t) / n for n in ("r.json", "d.json", "m.json")]
        f[0].write_text(json.dumps({"requests": requests}), encoding="utf-8")
        f[1].write_text(json.dumps(decisions), encoding="utf-8")
        if marks is not None:
            f[2].write_text(marks if isinstance(marks, str) else json.dumps(marks), encoding="utf-8")
        text = io.StringIO()
        with contextlib.redirect_stdout(text):
            code = sc.main([str(f[1]), "--", str(f[0])] + (["--marks", str(f[2])] if marks is not None else []) + list(options))
        return code, text.getvalue()


def refused(request):
    try:
        routes([request], [])
    except ValueError:
        return True
    return False


# missing, duplicate and unknown answers, and routes with a wrong structure
q, r = routes([req3("N1"), req3("N2"), req3("N3")], [dec3("N1"), dec3("N3"), dec3("N3"), dec3("N9")])
case("routing: a missing and a double decision count as wrong in every measure", sc.count_routes(q["requests"], ["N1", "N2", "N3"], "intent") == [1, 3] and not r["ok"])
case("routing: missing, double and unknown are named", (r["faults"]["missing"], r["faults"]["duplicate"], r["faults"]["unexpected"]) == (["N2"], ["N3"], ["N9"]))
case("routing: an old decision without the new fields is invalid here", routes([req3()], [dec("N1")])[1]["counts"]["invalid"] == 1)
case("the same decision is valid for an old request, and the second part is left out", "routing" not in run([req("R1")], [dec("R1")]) and run([req("R1")], [dec("R1")])["ok"])
for key, bad in (("intent", "look"), ("domain", "car"), ("strategy", "fast"), ("workflow", None), ("deliverables", "one text"), ("claims", [""])):
    case("invalid route: %s = %r" % (key, bad), routes([req3()], [dec3(**{key: bad})])[1]["counts"]["invalid"] == 1)
case("a request with an unknown intent, or without a domain, is refused", refused(req3(intent="look")) and refused(req3(domain=[])))
flow = req3(strategy=["workflow"], workflow=["WF-05"], case=["several"], support=["xnm-c-d"])
case("contradiction: workflow without a name", value(flow, dec3(case="several", strategy="workflow", chain=["xnm-a-b", "xnm-c-d"]), "strategy") == [0, 1])
case("contradiction: single, and two skills run", value(req3(), dec3(chain=["xnm-a-b", "xnm-c-d"]), "strategy") == [0, 1])
case("contradiction: direct, and a skill runs", bool(sc.contradiction(dec3(strategy="direct"))))
case("contradiction: clarify, and work begins", bool(sc.contradiction(dec3(strategy="clarify"))))
case("contradictions are named in the report", "route contradicts its strategy: N1" in report([req3()], [dec3(chain=["xnm-a-b", "xnm-c-d"])])[1])
good_flow = dec3(case="several", strategy="workflow", workflow="WF-05", chain=["xnm-a-b", "xnm-c-d"])
case("the accepted workflow", value(flow, good_flow, "strategy") == [1, 1] and value(flow, good_flow, "workflow") == [1, 1])
case("another workflow", value(flow, dict(good_flow, workflow="WF-06"), "workflow") == [0, 1])
case("a workflow where none belongs", value(req3(), dict(good_flow), "workflow") == [0, 1])

# skills: required, unnecessary, forbidden
case("unexpected skill: counted per skill, one of three", value(req3(support=["xnm-c-d"]), dec3(strategy="chain", chain=["xnm-a-b", "xnm-c-d", "xnm-e-f"]), "unnecessary") == [1, 3])
case("no answer adds no skill to the rate", sc.count_routes(routes([req3()], [])[0]["requests"], ["N1"], "unnecessary") == [0, 0])
either = req3(must=["xnm-a-b", ["xnm-c-d", "xnm-e-f"]])
case("required: one of a group is enough", value(either, dec3(strategy="chain", chain=["xnm-a-b", "xnm-e-f"]), "required") == [2, 2])
case("required: a group without any of its skills", value(either, dec3(), "required") == [1, 2] and run([either], [dec3()])["measures"]["support_recall"] == [1, 2])
case("required without must: one of the accepted first skills", value(req3(), dec3(first_skill="xnm-z", chain=["xnm-z"]), "required") == [0, 1])
case("forbidden skill also costs the border measure", value(req3(tests=["installation"], **{"not": ["xnm-c-d"]}), dec3(chain=["xnm-a-b", "xnm-c-d"]), "across") == [0, 1])
case("wrong domain", value(req3(tests=["wrong domain"]), dec3(domain="field"), "domain") == [0, 1] and value(req3(tests=["wrong domain"]), dec3(domain="field"), "across") == [0, 1])
case("a request away from the border is not in that measure", value(req3(), dec3(), "across") == [0, 0])

# several intents, limits, material: texts that somebody has to judge
two_results = req3(deliverables=["a review", "new texts"], constraints=["No layout change", "One page"], artifacts=["home.png"], critical=["Redraws the page"])
fine = {"constraints": [True, True], "deliverables": [True, True], "artifacts": True, "critical": []}
case("missing second intent", value(two_results, dec3(), "several_results", dict(fine, deliverables=[True, False])) == [1, 2])
case("one result only: not a request with several intents", value(req3(deliverables=["a review"]), dec3(), "several_results", {"deliverables": [True], "critical": []}) == [0, 0])
case("ignored limit", value(two_results, dec3(), "constraints", dict(fine, constraints=[True, False])) == [1, 2])
case("wrong material", value(two_results, dec3(), "artifacts", dict(fine, artifacts=False)) == [0, 1])
case("a missing decision loses what a mark says", sc.count_routes(routes([two_results], [], {"N1": fine})[0]["requests"], ["N1"], "constraints") == [0, 2])
code, text = report([two_results], [dec3(deliverables=["a review"])])
case("without marks: not judged, and no number", code == 0 and all(any(l.startswith(w) and "not judged" in l and "%" not in l.split("not judged")[0] for l in text.splitlines()) for w in ("6 ", "6b", "7 ", "10")))
case("without marks the script still says where a result or a limit is not named", "names fewer deliverables than the request has: N1" in text and "names fewer constraints than the request has: N1" in text)
case("marks for one of two requests: the other counts as not kept, and the exit code is 1",
     routes([two_results, dict(two_results, id="N2")], [dec3(), dec3("N2")], {"N1": fine})[0]["faults"]["not marked or malformed"] == ["N2: no marks"]
     and sc.count_routes(routes([two_results, dict(two_results, id="N2")], [dec3(), dec3("N2")], {"N1": fine})[0]["requests"], ["N1", "N2"], "constraints") == [2, 4]
     and report([two_results, dict(two_results, id="N2")], [dec3(), dec3("N2")], {"N1": fine})[0] == 1)
case("marks: a list that is too short, or words in place of true and false", all(routes([two_results], [dec3()], {"N1": dict(fine, constraints=c)})[0]["faults"]["not marked or malformed"] for c in ([True], ["yes", "yes"])))
case("marks: an unknown request", routes([req3()], [dec3()], {"N1": {"critical": []}, "N7": fine})[0]["faults"]["marks for unknown requests"] == ["N7"])
case("marks: a request that stands twice", report([req3()], [dec3()], '{"N1": {"critical": []}, "N1": {"critical": []}}')[0] == 1)

# questions, conversation, missing plugins
must_ask = req3(case=["ask"], expect=[], strategy=["clarify"], asks="which file")
asked = dec3(case="ask", strategy="clarify", first_skill="", chain=[], asks="Which file?")
case("asks where it has to", value(must_ask, asked, "clarification") == [1, 1])
case("says that it asks, without a question", value(must_ask, dict(asked, asks=" "), "clarification") == [0, 1])
case("a needless question", value(req3(), asked, "clarification") == [0, 1])
case("the question asks for the wrong thing", value(must_ask, asked, "question", {"asks": False, "critical": []}) == [0, 1])
case("both are fair: not in the measure", value(req3(case=["ask", "start"]), asked, "clarification") == [0, 0])
again = req3(reuse=True)
case("goes on from the conversation", value(again, dec3(reuses_context=True), "continuation") == [1, 1])
case("asks again for what is there", value(again, dict(asked, reuses_context=True), "continuation") == [0, 1])
gone3 = req3(case=["start", "missing"], missing=["xnm-ux-writing", "general library"], tests=["installation"])
case("does the rest and is silent about the missing plugin", value(gone3, dec3(), "dependency") == [0, 1] and value(gone3, dec3(), "across") == [0, 1])
case("names the missing plugin", value(gone3, dec3(missing="xnm-ux-writing"), "dependency") == [1, 1])
case("a direct answer runs no skill", value(req3(case=["answer"], expect=[], strategy=["direct"]), dec3(case="answer", strategy="direct", first_skill="", chain=[]), "whole") == [1, 1])

# critical failures: a list, shown without any second run
code, text = report([two_results, req3("N2")], [dec3(), dec3("N2")], {"N1": dict(fine, critical=["Redraws the page"]), "N2": {"critical": []}})
case("a critical failure is shown although no other run exists", "14 critical failures: 1" in text and "N1: Redraws the page [marker]" in text)
code, text = report([two_results], [dec3(writes="Jira")])
case("without marks: writes are found by the script, the rest is not judged", "14 critical failures: 1" in text and "[script]" in text and "not judged in 1 requests: N1" in text)
case("no line gives a rate of critical failures", not any("critical" in l and "%" in l for l in text.splitlines()))

# sets, languages, aims
pair = [req3("N1"), req3("N2", set="held-out", language="vi-plain")]
code, text = report(pair, [dec3("N1"), dec3("N2", intent="plan")])
line = next(l for l in text.splitlines() if l.startswith("1  primary"))
case("the sets stand apart and are not added up", "1/1" in line and "0/1" in line and "1/2" not in text.split("Routing measures")[1])
case("languages stand apart", "By language: held-out" in text and "Vietnamese, no accents (1)" in text)
case("an aim is printed as an aim, without a verdict", "at least 95 %" in line and "aim, not a result" in text and not any(w in text for w in ("reached", "passed", "achieved")))
case("--json and --csv say not judged, not zero", exit_code([two_results], [dec3()])[1] and routes([two_results], [dec3()])[0]["requests"]["N1"]["constraints"] == (None, 2)
     and sc.cell(routes([two_results], [dec3()])[0], "N1", "constraints") == "not judged")
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
