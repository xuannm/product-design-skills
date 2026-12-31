#!/usr/bin/env python3
"""The results of an acceptance test by users or designers (UAT), kept in one file, as a page to decide on and as the team's workbook.

  python uat_report.py start uat-data.json                                the empty file; what is to be written says TODO
  python uat_report.py check uat-data.json                                what is missing or contradicts itself (codes UAT-01 to UAT-10)
  python uat_report.py page uat-data.json --out uat.html                  one HTML file, works without a network
  python uat_report.py book uat-data.json --out uat.xlsx                  the workbook of qa_book.py filled from the same data, with actions and scenarios
  python uat_report.py words                                              the words of the page in English, to translate for "words" in the file

uat-data.json is the only source: page and workbook are made from it and never edited by hand. Fields and rules: references/uat.md. Earlier builds: "earlier": ["uat-b1.json"].
"also": {"store": "Store"} names further facts that every observation of this product has to hold. "danger": true marks what may hurt somebody: first in the report, no severity here, open until "decided" names who said "danger" or "no danger"; it follows into later builds.
"must": true marks the few scenarios that must not fail; "cover" lists requirements, roles and states that have to be tried.
Severity, life of a defect, share that has to be tested and the recommendation are those of qa_book.py beside this file; there is no second scale here.
The page is built with report_site.py, which is looked for in the skills beside this one, or given with --builder.
Exit code: 0 good, 1 made or checked with something to put right, 2 wrong call or file. Standard library only.
"""
import argparse, collections, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qa_book as qa

# class: (kind in the workbook, or "" for what is no entry there)
CLASSES = {"build defect": "Defect", "possible build defect": "Suspected", "missing requirement": "Design question", "design improvement": "Improvement", "data or environment": "", "opinion": "", "unclear": "Suspected"}
DEFECT = ("build defect", "possible build defect", "unclear")
RESULTS = ("passed", "failed", "blocked", "not tested", "not applicable")
NEEDS = ("title", "scenario", "time", "screen", "build", "device", "happened", "effect", "frequency", "evidence", "role", "class", "status")
NOWHERE = "not specified"
UNTIL = 5
WORDS = {
    "accept": "Recommendation: {word}", "why": "Why", "danger": "Possible danger, before everything else", "must_mark": "main", "danger_text": "{title}. How often: {frequency}. Where: {state}. It goes to {owner} now; those responsible for safety decide its class, not this report.", "waiting": "A possible danger waits for the decision of those responsible for safety",
    "ready": "Ready for acceptance", "hold": "No recommendation yet: a possible danger is not decided", "must": "Main scenarios passed", "r_must_failed": "{n} main scenarios failed", "r_must_open": "{n} main scenarios not tested or blocked", "r_gaps": "Not covered: {what}", "conditional": "Conditionally ready", "insufficient": "Not enough evidence", "not_ready": "Not ready",
    "r_s0": "{n} open S0: something blocks people, loses their work or endangers them", "r_s1": "{n} open S1, {allowed} allowed: a main task is hard or misunderstood", "r_share": "{n} % of the scenarios tested, {need} % needed", "r_unnamed": "Design or build is not named", "r_open": "{n} defects are open", "r_untested": "{n} scenarios are not tested or blocked", "r_entries": "{n} entries have to be put right", "r_failed": "{n} scenarios failed", "r_gate": "An area that must pass has failed", "r_none": "Everything was tested, nothing is open",
    "overview": "Overview", "figures": "Figures", "problems": "Problems in short", "detail": "Main problems", "next": "What next", "decide": "Decide", "appendix": "Lists", "actions": "Action plan", "untested": "Not tested", "defects": "Defects", "improvements": "Design improvements", "questions": "Open questions", "others": "Set aside", "scenarios": "Scenarios", "method": "How to read this",
    "share": "Tested", "passed": "Passed", "failed": "Failed", "blocked": "Blocked", "not_tested": "Not tested", "not_applicable": "Not applicable", "open_defects": "Open defects", "scenario_word": "scenarios",
    "t_figures": "{open} open defects after {tested} of {all} scenarios", "t_results": "{passed} of {all} scenarios passed", "t_severity": "Heaviest open defect: {level}", "t_severity_none": "No defect is open", "t_class": "What the observations turned out to be", "t_builds": "Open defects from build to build", "t_problems": "What stands in the way", "t_problems_none": "Nothing stands in the way", "t_actions": "What is done now, by whom and by when", "t_decide": "Decisions that are needed", "t_untested": "What could not be tested, and why", "t_defects": "Every defect", "t_improvements": "Ideas for the design, no defects", "t_questions": "What nobody has specified", "t_others": "Data, surroundings and opinions", "t_scenarios": "Every scenario with the source of its expected result", "t_method": "Where the figures come from",
    "read_results": "Counted are the scenarios that apply. Blocked and not tested are never passed.", "read_severity": "S0 blocks, loses or endangers; S1 a main task is hard or misunderstood; S2 is noticeable; S3 is small; S4 is a wish. One cause counts once.", "read_class": "Each observation has one class. Only the first two are about the build.", "read_builds": "Counted by the same rules for each build. The builds may have been tested to a different extent.",
    "change": "Since build {build}: {resolved} resolved, {still} still open, {reopened} reopened, {new} new.", "gone": "{n} are gone from the list, which is not the same as resolved.",
    "id": "ID", "severity": "Severity", "class": "Class", "status": "Status", "title": "Observation", "screen": "Screen", "expected": "Expected", "source": "Source", "happened": "Happened", "effect": "Effect", "frequency": "How often", "evidence": "Evidence", "role": "Seen by", "seen": "Seen", "more": "Also", "device": "Device", "build": "Build", "time": "Time", "owner": "Owner", "due": "Due", "done_when": "Done when", "action": "Action", "from": "From", "scenario": "Scenario", "result": "Result", "reason": "Reason", "question": "Question", "missing": "not given", "where": "Where",
    "build defect": "Build defect", "possible build defect": "Possible build defect", "missing requirement": "Missing requirement", "design improvement": "Design improvement", "data or environment": "Data or surroundings", "opinion": "Opinion", "unclear": "Unclear",
    "m_what": "What was tested", "m_who": "Who decides", "m_who_text": "This is a recommendation. {who} accepts.", "m_who_open": "This is a recommendation. Who accepts has not been named.", "m_people": "Taking part", "m_rule": "How the recommendation comes about", "m_rule_text": "A failed main scenario, an open S0, or more S1 than agreed: not ready. A possible danger nobody has decided on: no recommendation yet. A main scenario or too much else not tested, or design or build not named: not enough evidence. Anything open or untested: conditionally ready. Otherwise ready.", "m_right": "Entries to put right",
}


class Wrong(Exception):
    pass


def also(d):
    """Further facts each observation has to hold: {field: its name}."""
    x = d.get("also") or {}
    if not isinstance(x, dict):
        raise Wrong('"also" is an object: {"field": "its name"}')
    return x


def many(x):
    return x if isinstance(x, list) else [] if x in (None, "") else [x]


def load(path):
    path = pathlib.Path(path)
    try:
        d = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(d, dict) or not isinstance(d.get("scenarios", []), list) or not isinstance(d.get("observations", []), list):
        raise Wrong("%s: an object with the lists scenarios and observations is expected" % path)
    for k in ("scenarios", "observations"):
        for x in d.get(k, []):
            if not isinstance(x, dict) or not x.get("id"):
                raise Wrong("%s: every entry of %s is an object with an id" % (path, k))
    last = {}
    for f in many(d.get("earlier")):
        last.update({str(o["id"]): o for o in everything(load(path.parent / f))})
    d["_carried"] = [o for o in last.values() if o.get("danger") and (not verdict_on(o) or live(o))]
    return d


def sourced(x):
    return bool(str(x.get("source", "") or "").strip()) and str(x["source"]).strip().lower() != NOWHERE


def kind(o):
    """The class as it may be said: without an expected result that stands somewhere it is only a possible defect."""
    c = str(o.get("class", "")).strip().lower()
    return "possible build defect" if c == "build defect" and not (sourced(o) and o.get("expected")) else c if c in CLASSES else "unclear"


def result(d, s):
    """A result of another build says nothing about this one, nor does "passed" where nobody has said what was expected, or "not applicable" without a reason."""
    r = str(s.get("result", "") or "not tested").strip().lower()
    if r == "passed" and not sourced(s) or r == "not applicable" and not s.get("reason"):
        return "not tested"
    return "not tested" if r in ("passed", "failed") and s.get("build") and d.get("build") and str(s["build"]) != str(d["build"]) else r if r in RESULTS else "not tested"


def verdict_on(o):
    """What those responsible for safety said about a possible danger: "danger", "no danger", or "" as long as nobody is named."""
    x = o.get("decided") or {}
    return str(x.get("result", "")).strip().lower() if x.get("by") and str(x.get("result", "")).strip().lower() in ("danger", "no danger") else ""


def gaps(d):
    """What was agreed to be covered ("cover") and no scenario of this build has tried."""
    tried, cover, more = [s for s in d.get("scenarios", []) if result(d, s) in ("passed", "failed")], d.get("cover") or {}, list(also(d))
    if not isinstance(cover, dict):
        raise Wrong('"cover" is an object with the lists requirements, roles and states')
    held = lambda x, keys: any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(str(x)), str(s.get(k, "")), re.I) for s in tried for k in keys)
    return [str(x) for field, keys in (("requirements", ["source"]), ("roles", ["role"] + more), ("states", ["state"] + more)) for x in many(cover.get(field)) if not held(x, keys)]


def musts(d, *results):
    return [s for s in d.get("scenarios", []) if s.get("must") and (not results or result(d, s) in results)]


def everything(d):
    """The observations of this file, with the dangers of an earlier build that it no longer mentions."""
    here = {str(o["id"]) for o in d.get("observations", [])}
    return d.get("observations", []) + [o for o in d.get("_carried", []) if str(o["id"]) not in here]


def rows(d):
    """The same data as rows of qa_book.py."""
    build, area = str(d.get("build", "") or ""), qa.AREAS
    base = [{"Entry": "Design", "Value": d.get("design", ""), "Approved by": d.get("design_approved_by", "")}, {"Entry": "Build", "Value": build}, {"Entry": qa.NEED, "Value": str(d.get("need_share", 80))}, {"Entry": qa.S1, "Value": str(d.get("s1_allowed", 0))}]
    base += [{"Entry": e, "Value": str(n)} for e, n in ((qa.DANGER, len(dangers(d))), (qa.MUST_FAILED, len(musts(d, "failed"))), (qa.MUST_OPEN, len(musts(d, "blocked", "not tested"))), (qa.UNCOVERED, len(gaps(d)))) if n]
    by = collections.defaultdict(list)
    for o in everything(d):
        if CLASSES[kind(o)] or o.get("danger"):
            by[str(o.get("scenario", ""))].append(str(o["id"]))
    out = {k: [] for k in qa.tb.KIND}
    out["baseline"] = base
    for s in d.get("scenarios", []):
        r = result(d, s)
        out["matrix"].append({"Case ID": s["id"], "Screen": s.get("screen", ""), "State or case": s.get("title", ""), "Role": s.get("role", ""), "Area": s.get("area") if s.get("area") in area else "Interaction", "Result": r.capitalize(), "Build": s.get("build", "") or build, "Evidence": s.get("evidence", ""), "Defects": ", ".join(by[str(s["id"])]) if r == "failed" else "", "Notes": s.get("reason", ""), **{name: s.get(f, "") for f, name in also(d).items()}})
    for o in everything(d):
        k = kind(o)
        if not CLASSES[k] and not o.get("danger"):
            continue
        again = o.get("retest") or {}
        columns = {c[0] for c in qa.tb.KIND["defects"]}
        more = "; ".join("%s: %s" % (name, o[f]) for f, name in also(d).items() if o.get(f) and name not in columns)
        out["defects"].append({"Defect ID": o["id"], "Screen": o.get("screen", ""), "Build": o.get("build", ""), "Platform and device": o.get("device", ""), "Kind": "Suspected" if o.get("danger") and CLASSES[k] != "Defect" else CLASSES[k], "Area": o.get("area") if o.get("area") in area else "Interaction", "Severity": level_of(o),
                               "Expected": o.get("expected", "") + (" (%s)" % o["source"] if o.get("source") else ""), "Actual": o.get("happened", ""), "Evidence": o.get("evidence", ""), "Correction": o.get("action", ""), "Root": o.get("root", ""), "Probable owner": o.get("owner", ""), "Confidence": "Unclear" if k == "unclear" else "Likely" if k == "possible build defect" else "Confirmed",
                               "Status": o.get("status", ""), "Assignee": o.get("owner", ""), "Reported": o.get("time", ""), "Fixed in build": o.get("fixed_in", ""), "Retest result": str(again.get("result", "")).capitalize(), "Retest evidence": again.get("evidence", ""), "Safety relevant": ("%s, says %s" % (verdict_on(o).capitalize(), o["decided"]["by"]) if verdict_on(o) else "To be decided by those responsible for safety") if o.get("danger") else "", **{name: o.get(f, "") for f, name in also(d).items() if name in columns},
                               "Notes": "; ".join(x for x in ("Effect: %s" % o["effect"] if o.get("effect") else "", "How often: %s" % o["frequency"] if o.get("frequency") else "", "Due: %s" % o["due"] if o.get("due") else "", "Done when: %s" % o["done_when"] if o.get("done_when") else "", more, str(o.get("exception", ""))) if x)})
    for x in many(d.get("exceptions")):
        out["exceptions"].append({"Exception ID": x.get("id", ""), "What differs": x.get("what", ""), "Reason": x.get("why", ""), "Approved by": x.get("approved_by", ""), "Until": x.get("until", "")})
    out["acceptance"] = [{"Question": x.get("what", ""), "Answer": x.get("answer", ""), "Who decides": x.get("who", ""), "Date": x.get("by", ""), "Notes": x.get("advice", "")} for x in many(d.get("decisions"))]
    out["builds"] = [{"Build": x.get("build", ""), "Date": x.get("date", ""), "Looked at": x.get("looked_at", "")} for x in many(d.get("builds"))]
    return out


def level_of(o):
    """A possible danger has no severity until it is decided; a confirmed one is an S0."""
    said = verdict_on(o)
    return o.get("severity", "") if not o.get("danger") or said == "no danger" else "S0" if said else ""


def live(o):
    return qa.is_open({"Status": o.get("status", ""), "Kind": CLASSES[kind(o)] or "Improvement", "Severity": level_of(o)})


def undone(o):
    """Still something to do: also a missing requirement or an idea, which are no defects. An opinion asks for nothing."""
    return str(o.get("status", "")).strip().lower() not in qa.DONE and kind(o) != "opinion"


def dangers(d):
    """Possible dangers nobody has decided on. Closing one is no decision."""
    return [o for o in everything(d) if o.get("danger") and not verdict_on(o)]


def judged(d):
    """The recommendation of qa_book.py, which also knows undecided dangers, main scenarios and gaps from its baseline."""
    return qa.summary(rows(d))


def check(d):
    out = []
    say = lambda c, l, w, t: out.append({"code": c, "level": l, "where": str(w), "finding": t})
    for k in ("product", "design", "build", "purpose", "author", "version", "released", "company", "department", "accepted_by"):
        if not d.get(k):
            say("UAT-01", "M", "report", '"%s" is missing' % k)
    todo = len(re.findall(r"\bTODO\b", json.dumps(d, ensure_ascii=False)))
    if todo:
        say("UAT-01", "C", "report", "%d places are still to be written (TODO)" % todo)
    cases, seen = d.get("scenarios", []), d.get("observations", [])
    if not 5 <= len(cases) <= 10:
        say("UAT-02", "m", "scenarios", "%d scenarios; five to ten can be done with care in one session" % len(cases))
    if cases and not musts(d):
        say("UAT-02", "m", "scenarios", 'none is marked "must": which one must not fail?')
    for x in gaps(d):
        say("UAT-02", "m", x, "agreed to be covered, and no scenario has tried it")
    for what, xs in (("scenario", cases), ("observation", seen)):
        ids = [str(x["id"]) for x in xs]
        for i in sorted({i for i in ids if ids.count(i) > 1}):
            say("UAT-02", "C", i, "this %s is there twice" % what)
    for s in cases:
        if not sourced(s):
            if str(s.get("source", "")).strip().lower() != NOWHERE or not s.get("question") or not s.get("owner"):
                say("UAT-03", "C", s["id"], 'the expected result names no source: write "%s", the question and the owner who answers it' % NOWHERE)
        elif not s.get("expected"):
            say("UAT-03", "M", s["id"], "the expected result is missing")
        r = str(s.get("result", "") or "not tested").lower()
        if r not in RESULTS:
            say("UAT-04", "C", s["id"], '"%s" is no result: %s' % (s["result"], ", ".join(RESULTS)))
        if r in ("not tested", "blocked", "not applicable") and not s.get("reason"):
            say("UAT-04", "M", s["id"], "%s, and nobody says why" % r)
        if r in ("passed", "failed"):
            if not s.get("evidence"):
                say("UAT-04", "M", s["id"], "%s without evidence" % r)
            if s.get("build") and str(s["build"]) != str(d.get("build", "")):
                say("UAT-04", "M", s["id"], "the result is of build %s and counts as not tested for %s" % (s["build"], d.get("build")))
            lacks = [k for k in also(d) if not s.get(k)]
            if lacks:
                say("UAT-09", "M", s["id"], "tried, but not said: " + ", ".join(lacks))
            if r == "passed" and not sourced(s):
                say("UAT-04", "M", s["id"], "passed against a result nobody has specified: counts as not tested")
        if r == "failed" and not any(str(o.get("scenario")) == str(s["id"]) for o in seen):
            say("UAT-04", "M", s["id"], "failed, and no observation says what happened")
    known = {str(s["id"]) for s in cases}
    for o in everything(d)[len(seen):]:
        say("UAT-07", "C", o["id"], "a danger of an earlier build that is not settled and is missing here: take it over")
    for o in seen:
        i = o["id"]
        lacks = [k for k in NEEDS if not o.get(k)]
        if lacks:
            say("UAT-05", "M", i, "not said: " + ", ".join(lacks))
        if o.get("scenario") and str(o["scenario"]) not in known:
            say("UAT-05", "M", i, "the scenario %s is not in the list" % o["scenario"])
        c = o.get("class")
        if c and (not isinstance(c, str) or c.strip().lower() not in CLASSES):
            say("UAT-06", "C", i, "one class each, of: " + ", ".join(CLASSES))
        elif str(c or "").lower() == "build defect" and kind(o) != "build defect":
            say("UAT-06", "C", i, "no specification or design says what was expected: this is a possible build defect")
        level = qa.severity({"Severity": o.get("severity", "")})
        if o.get("danger"):
            if o.get("severity") and not verdict_on(o):
                say("UAT-07", "M", i, "a possible danger gets no severity here; those responsible for safety decide")
            if not o.get("owner"):
                say("UAT-07", "C", i, "a possible danger without an owner")
            said = o.get("decided") or {}
            if said and (not verdict_on(o) or not said.get("on") or not said.get("evidence")):
                say("UAT-07", "C", i, '"decided" needs by (a name or role), on, evidence, and as result "danger" or "no danger"')
            elif not said and str(o.get("status", "")).lower() in qa.DONE:
                say("UAT-07", "C", i, "closed, and nobody responsible for safety has decided")
        elif kind(o) in DEFECT and level == "no severity":
            say("UAT-07", "M", i, "a defect without severity S0 to S4")
        if o.get("status") and str(o["status"]).lower() not in {w.lower() for w in next(c[3] for c in qa.tb.KIND["defects"] if c[0] == "Status")}:
            say("UAT-07", "M", i, '"%s" is no state in the life of a defect (acceptance.md)' % o["status"])
        if undone(o):
            lacks = [k for k in ("action", "owner", "due", "done_when") if not o.get(k)]
            if lacks:
                say("UAT-08", "M", i, "no plan yet: " + ", ".join(lacks))
        lacks = [k for k in also(d) if not o.get(k)]
        if lacks:
            say("UAT-09", "M", i, "for this product also: " + ", ".join(lacks))
    for w in qa.summary(rows(d))["to_put_right"]:
        say("UAT-10", "M", "entries", w)
    return sorted(out, key=lambda x: "CMm".index(x["level"]))


def report(d, folder):
    """uat-data.json as the report.json of report_site.py."""
    own = d.get("words", {})
    W = lambda k, **v: (own.get(k) or WORDS[k]).format(**v)
    s, seen, cases = judged(d), everything(d), d.get("scenarios", [])
    word = {"Not ready": "not_ready", "Safety decision open": "hold", "Insufficient evidence": "insufficient", "Conditionally ready": "conditional"}.get(s["recommendation"], "ready")
    n = collections.Counter(result(d, x) for x in cases)
    apply = sum(v for k, v in n.items() if k != "not applicable")
    level = lambda o: qa.severity({"Severity": level_of(o)})
    src = {"source": "%s, %s" % (d.get("build") or W("missing"), d.get("released") or W("missing"))}
    lv, share, need, allowed = s["open_by_severity"], s["share_tested"], d.get("need_share", 80), d.get("s1_allowed", 0)
    why = [W("waiting")] if dangers(d) else []
    if word == "not_ready":
        why += [W("r_must_failed", n=len(musts(d, "failed")))] if musts(d, "failed") else []
        why += [W("r_s0", n=lv["S0"])] if lv.get("S0") else []
        why += [W("r_s1", n=lv["S1"], allowed=allowed)] if lv.get("S1", 0) > allowed else []
    elif word == "insufficient":
        why += [W("r_must_open", n=len(musts(d, "blocked", "not tested")))] if musts(d, "blocked", "not tested") else []
        why += [W("r_unnamed")] if not d.get("design") or not d.get("build") else []
        why += [W("r_share", n=share or 0, need=need)] if (share or 0) < need else []
    elif word == "conditional":
        why += [W("r_gaps", what=", ".join(gaps(d)))] if gaps(d) else []
        why += [W("r_open", n=s["open"])] if s["open"] else []
        why += [W("r_untested", n=apply - n["passed"] - n["failed"])] if apply > n["passed"] + n["failed"] else []
        why += [W("r_failed", n=n["failed"])] if n["failed"] and not s["open"] else []
        why += [W("r_entries", n=len(s["to_put_right"]))] if s["to_put_right"] else []
    else:
        why = [W("r_none")]
    shown = [o for o in seen if kind(o) in DEFECT and live(o) and not o.get("root")]
    heavy = sorted((o for o in shown if not o.get("danger")), key=lambda o: ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o)))
    main = dangers(d) + [o for o in heavy if level(o) in ("S0", "S1")] + [o for o in heavy if level(o) == "S2"]
    main = main[:max(UNTIL, sum(level(o) in ("S0", "S1") or bool(o.get("danger")) for o in main))]
    tint = {"S0": "critical", "S1": "major", "S2": "minor", "S3": "best", "S4": "best"}
    say = lambda x, k: str(x.get(k) or W("missing"))
    names = {i: "problem-%d" % k for k, i in enumerate((o["id"] for o in main), 1)}
    sections = []
    add = lambda i, menu, title, blocks, **more: sections.append({"id": i, "menu": menu, "title": title, "blocks": blocks, **more})
    first = [{"kind": "note", "tone": "danger", "title": W("danger"), "text": [W("danger_text", title=o.get("title", ""), frequency=say(o, "frequency"), state=", ".join(str(o[k]) for k in ("device", *also(d)) if o.get(k)) or W("missing"), owner=say(o, "owner")) for o in dangers(d)]}] if dangers(d) else []
    must = musts(d, "passed", "failed", "blocked", "not tested")
    first.append({"kind": "stats", **src, "items": ([{"value": "%d / %d" % (len(musts(d, "passed")), len(must)), "label": W("must"), "level": "done" if len(musts(d, "passed")) == len(must) else "critical"}] if must else []) + [{"value": share or 0, "unit": "%", "label": W("share"), "note": "%d / %d %s" % (n["passed"] + n["failed"], apply, W("scenario_word"))}, {"value": n["passed"], "label": W("passed"), "level": "done"}, {"value": n["failed"], "label": W("failed"), "level": "critical"}, {"value": n["blocked"], "label": W("blocked"), "level": "major"}, {"value": n["not tested"], "label": W("not_tested"), "level": "best"}, {"value": s["open"], "label": W("open_defects")}]})
    pic = next((o for o in main if o.get("file")), None)
    if pic:
        first.append({"kind": "picture", "file": pic["file"], "caption": pic["title"], "marks": many(pic.get("marks")), "points": [W("happened") + ": " + say(pic, "happened"), W("expected") + ": " + say(pic, "expected")]})
    add("overview", W("overview"), W("accept", word=W(word)), first, lead=W("why") + ": " + "; ".join(why) + ".")
    charts = [{"kind": "share", "title": W("t_results", passed=n["passed"], all=apply), "read": W("read_results"), **src, "items": [{"label": W(k.replace(" ", "_")), "value": n[k], "colour": c} for k, c in (("passed", "var(--done)"), ("failed", "var(--critical)"), ("blocked", "var(--major)"), ("not tested", "var(--best)")) if n[k]]}] if apply else []
    levels = [k for k in ("S0", "S1", "S2", "S3", "S4", "no severity") if lv.get(k)]
    if levels:
        charts.append({"kind": "bars", "title": W("t_severity", level=levels[0]) if levels[0] != "no severity" else W("t_figures", open=s["open"], tested=n["passed"] + n["failed"], all=apply), "read": W("read_severity"), **src, "items": [{"label": k if k != "no severity" else W("missing"), "value": lv[k], "colour": "var(--%s)" % tint.get(k, "best")} for k in levels]})
    kinds = collections.Counter(kind(o) for o in seen)
    if kinds:
        charts.append({"kind": "bars", "title": W("t_class"), "read": W("read_class"), **src, "items": [{"label": W(k), "value": kinds[k]} for k in CLASSES if kinds[k]]})
    before = [load(folder / f) for f in many(d.get("earlier"))]
    lines = []
    if before:
        course = [(x.get("build") or "?", judged(x)["open_by_severity"]) for x in before + [d]]
        used = [k for k in ("S0", "S1", "S2", "S3", "S4", "no severity") if any(c.get(k) for _, c in course)]
        if used:
            colour = {"S0": "var(--critical)", "S1": "var(--major)", "S2": "var(--minor)", "S3": "var(--best)", "S4": "var(--s2)", "no severity": "var(--soft)"}
            charts.append({"kind": "stack", "title": W("t_builds"), "name": W("build"), "read": W("read_builds"), **src, "series": [k if k != "no severity" else W("missing") for k in used], "colours": [colour[k] for k in used], "items": [{"label": b, "values": [c.get(k, 0) for k in used]} for b, c in course]})
        only = lambda x: {"defects": [y for y in rows(x)["defects"] if y["Kind"] in ("Defect", "Suspected")]}
        t = qa.retest(only(before[-1]), only(d))
        lines = [W("change", build=before[-1].get("build", "?"), resolved=len(t["resolved"]), still=len(t["still open"]), reopened=len(t["reopened"]), new=len(t["new"]))] + ([W("gone", n=len(t["gone from the list"]))] if t["gone from the list"] else [])
    add("figures", W("figures"), W("t_figures", open=s["open"], tested=n["passed"] + n["failed"], all=apply), ([{"kind": "note", "text": lines}] if lines else []) + ([{"kind": "charts", "items": charts}] if charts else []))
    add("problems", W("problems"), W("t_problems") if main else W("t_problems_none"), [{"kind": "issues", "items": [{"title": o["title"], "text": say(o, "effect"), "level": "critical" if o.get("danger") else tint.get(level(o), "best"), "section": names[o["id"]]} for o in main]}] if main else [{"kind": "text", "text": why}])
    for o in main:
        told = [W("expected") + ": %s (%s)" % (say(o, "expected"), o["source"] if sourced(o) else W("source") + ": " + W("missing"))] + [W(k) + ": " + say(o, k) for k in ("happened", "effect", "frequency", "evidence")]
        facts = [{"title": W("where"), "text": ", ".join(str(o[k]) for k in ("screen", "device", "build", "time") if o.get(k)) or W("missing")}] + ([{"title": W("more"), "text": ", ".join("%s: %s" % (name, o[k]) for k, name in also(d).items() if o.get(k)) or W("missing")}] if also(d) else []) + [{"title": W("action"), "text": say(o, "action")}, {"title": W("owner"), "text": "%s, %s" % (say(o, "owner"), say(o, "due"))}, {"title": W("done_when"), "text": say(o, "done_when")}]
        add(names[o["id"]], o.get("short") or o["title"], o["title"], ([{"kind": "picture", "file": o["file"], "alt": o["title"], "marks": many(o.get("marks")), "points": told}] if o.get("file") else [{"kind": "text", "points": told}]) + [{"kind": "facts", "items": facts}], group=W("detail"), lead=" · ".join(x for x in ("" if o.get("danger") else level(o) if level(o) != "no severity" else "", W(kind(o)), say(o, "status")) if x))
    if many(d.get("decisions")):
        add("decide", W("next"), W("t_decide"), [{"kind": "decisions", "items": [{k: x[k] for k in ("what", "advice", "who", "by") if x.get(k)} for x in d["decisions"]]}], group=W("decide"))
    plan = [o for o in seen if undone(o)]
    plan.sort(key=lambda o: (not o.get("danger"), ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o))))
    todo = [[say(o, "action"), "%s %s" % (o["id"], o["title"]), W(kind(o)), say(o, "owner"), say(o, "due"), say(o, "done_when")] for o in plan] + [[say(x, "action"), str(x.get("from") or "–"), "–", say(x, "owner"), say(x, "due"), say(x, "done_when")] for x in many(d.get("actions"))]
    if todo:
        add("actions", W("actions"), W("t_actions"), [{"kind": "table", "head": [W(k) for k in ("action", "from", "class", "owner", "due", "done_when")], "rows": todo, "filter": [2, 3]}], group=W("decide"))
    left = [x for x in cases if result(d, x) in ("not tested", "blocked")]
    if left:
        add("untested", W("untested"), W("t_untested"), [{"kind": "facts", "items": [{"title": x.get("title", x["id"]), "text": "%s: %s" % (W(result(d, x).replace(" ", "_")), say(x, "reason"))} for x in left]}], group=W("decide"))
    group = {"appendix": True}
    cars = list(also(d))
    met = lambda o: ", ".join(str(o[k]) for k in ("frequency", "role", "screen", "device", "build", "time", "evidence") if o.get(k))
    table = lambda xs: [[level(o) if level(o) != "no severity" else "–", "%s %s" % (o["id"], o["title"]), W(kind(o)), say(o, "status"), "%s (%s)" % (say(o, "expected"), o["source"] if sourced(o) else W("source") + ": " + W("missing")), say(o, "happened"), met(o)] + [", ".join(str(o[k]) for k in cars if o.get(k))] * bool(cars) for o in xs]
    head = [W(k) for k in ("severity", "title", "class", "status", "expected", "happened", "seen")] + ([W("more")] if cars else [])
    bad = sorted((o for o in seen if kind(o) in DEFECT), key=lambda o: ("S0", "S1", "S2", "S3", "S4", "no severity").index(level(o)))
    if bad:
        add("defects", W("defects"), W("t_defects"), [{"kind": "table", "head": head, "rows": table(bad), "filter": [0, 2, 3], "levels": tint}], **group)
    short = lambda xs: [[o["id"], o["title"], say(o, "happened"), say(o, "effect"), say(o, "status"), say(o, "owner"), say(o, "role")] for o in xs]
    heads = [W(k) for k in ("id", "title", "happened", "effect", "status", "owner", "role")]
    ideas = [o for o in seen if kind(o) == "design improvement"]
    if ideas:
        add("improvements", W("improvements"), W("t_improvements"), [{"kind": "table", "head": heads, "rows": short(ideas), "filter": [4, 5]}], **group)
    open_ = [[str(x["id"]), x.get("title", ""), say(x, "question"), say(x, "owner")] for x in cases if not sourced(x)] + [[str(o["id"]), o["title"], str(o.get("question") or say(o, "action")), say(o, "owner")] for o in seen if kind(o) == "missing requirement"]
    if open_:
        add("questions", W("questions"), W("t_questions"), [{"kind": "table", "head": [W(k) for k in ("id", "where", "question", "owner")], "rows": open_}], **group)
    rest = [o for o in seen if kind(o) in ("data or environment", "opinion")]
    if rest:
        add("others", W("others"), W("t_others"), [{"kind": "table", "head": [W("class")] + heads, "rows": [[W(kind(o))] + x for o, x in zip(rest, short(rest))]}], **group)
    if cases:
        add("scenarios", W("scenarios"), W("t_scenarios"), [{"kind": "table", "head": [W(k) for k in ("id", "scenario", "expected", "source", "result", "evidence", "reason")], "rows": [[str(x["id"]), x.get("title", "") + (" (%s)" % W("must_mark") if x.get("must") else ""), x.get("expected") or "–", x["source"] if sourced(x) else W("missing"), W(result(d, x).replace(" ", "_")), x.get("evidence") or "–", x.get("reason") or "–"] for x in cases], "filter": [4]}], **group)
    facts = [{"title": W("m_what"), "text": ", ".join(str(d[k]) for k in ("product", "build", "design") if d.get(k))}, {"title": W("m_who"), "text": W("m_who_text", who=d["accepted_by"]) if d.get("accepted_by") else W("m_who_open")}, {"title": W("m_rule"), "text": W("m_rule_text")}]
    facts += [{"title": W("m_people"), "text": str(d["people"])}] if d.get("people") else []
    right = check(d)
    facts += [{"title": W("m_right"), "wide": True, "points": ["%s: %s" % (x["where"], x["finding"]) for x in right if x["level"] != "m"][:20]}] if any(x["level"] != "m" for x in right) else []
    add("method", W("method"), W("t_method"), [{"kind": "facts", "items": facts}], **group)
    lang = d.get("language", "en")
    return {"about": "audit", "languages": [lang], "labels": {lang: {"critical": "S0", "major": "S1", "minor": "S2", "best": "S3", **d.get("labels", {})}}, "title": "%s, UAT %s" % (d.get("product", "?"), d.get("build", "")), **{k: d[k] for k in ("purpose", "status", "company", "department", "author", "version", "released", "classification", "device") if d.get(k)}, "sections": sections}


def builder(given=""):
    names = [pathlib.Path(given)] if given else [HERE / "report_site.py"] + sorted(HERE.parents[1].glob("*/scripts/report_site.py"))
    for f in names:
        if f.is_file():
            sys.path.insert(0, str(f.resolve().parent))
            import report_site
            return report_site
    raise Wrong("report_site.py was not found: it belongs to the skill that makes report pages; give its path with --builder")


def page(source, out, given=""):
    source, site = pathlib.Path(source).resolve(), builder(given)
    d, beside = load(source), source.with_name(".uat-report.json")
    try:
        beside.write_text(json.dumps(report(d, source.parent), ensure_ascii=False), encoding="utf-8")
        r = site.Report(beside, source.parent / d["brand"]) if d.get("brand") else site.Report(beside)
        found = [x for x in site.findings(r) if x["level"] == "C" or x["code"] == "RPT-06"]
        site.build(site.Report(beside, source.parent / d["brand"]) if d.get("brand") else site.Report(beside), None, out)
    except site.Wrong as why:
        raise Wrong(str(why))
    finally:
        beside.unlink(missing_ok=True)
    return found


def book(d, out):
    say = lambda x, k: str(x.get(k, "") or "")
    plan = [[say(o, "action"), "%s %s" % (o["id"], o.get("title", "")), kind(o), say(o, "owner"), say(o, "due"), say(o, "done_when"), say(o, "status")] for o in everything(d) if undone(o)] + [[say(x, "action"), say(x, "from"), "", say(x, "owner"), say(x, "due"), say(x, "done_when"), ""] for x in many(d.get("actions"))]
    known = {s for s, _, _ in qa.tb.SHEETS}
    first = max(int(s[:2]) for s in known) + 1
    aside = [[o["id"], o.get("title", ""), kind(o), say(o, "happened"), say(o, "effect"), say(o, "role")] for o in everything(d) if not CLASSES[kind(o)] and not o.get("danger")]
    extra = [{"name": "%02d-Actions" % first, "rows": [["Action", "From", "Class", "Owner", "Due", "Done when", "Status"]] + plan, "head": 1},
             {"name": "%02d-Scenarios" % (first + 1), "rows": [["Scenario ID", "Scenario", "Must pass", "Expected", "Source", "Question", "Owner of the question", "Result", "Evidence", "Reason"]] + [[str(x["id"]), say(x, "title"), "Yes" if x.get("must") else "", say(x, "expected"), x["source"] if sourced(x) else NOWHERE, say(x, "question"), say(x, "owner"), result(d, x), say(x, "evidence"), say(x, "reason")] for x in d.get("scenarios", [])], "head": 1}]
    extra += [{"name": "%02d-Set-Aside" % (first + 2), "rows": [["ID", "Observation", "Class", "Happened", "Effect", "Seen by"]] + aside, "head": 1}] if aside else []
    qa.template(pathlib.Path(out), rows=rows(d), extra=extra, says="Made from the data of the acceptance test of build %s, %s. Change the data file, not this workbook." % (d.get("build", "?"), d.get("released", "?")))


def start():
    t = "TODO"
    one = {"id": "S-01", "title": t, "screen": t, "role": t, "expected": t, "source": t, "must": False, "state": "", "result": "not tested", "build": t, "evidence": "", "reason": t}
    seen = {"id": "O-01", "scenario": "S-01", "title": t, "time": t, "screen": t, "build": t, "device": t, "role": t, "expected": t, "source": t, "happened": t, "effect": t, "frequency": t, "evidence": t, "file": "", "class": "unclear", "severity": "", "status": "New", "action": t, "owner": t, "due": t, "done_when": t}
    return {"product": t, "purpose": t, "design": t, "design_approved_by": t, "build": t, "accepted_by": t, "people": t, "need_share": 80, "s1_allowed": 0, "also": {}, "cover": {"requirements": [], "roles": [], "states": []}, "company": t, "department": t, "author": t, "version": "1.0", "released": t, "language": "en", "device": "", "earlier": [], "scenarios": [one], "observations": [seen], "decisions": [{"what": t, "advice": t, "who": t, "by": t}], "actions": []}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", choices=("start", "check", "page", "book", "words"))
    p.add_argument("data", nargs="?", type=pathlib.Path)
    p.add_argument("--out", type=pathlib.Path), p.add_argument("--builder", default="")
    o = p.parse_args(argv)
    try:
        if o.job == "words":
            print(json.dumps(WORDS, indent=1, ensure_ascii=False))
            return 0
        if not o.data:
            raise Wrong("the data file is missing in the call")
        if o.job == "start":
            if o.data.exists():
                raise Wrong("%s exists and is not overwritten" % o.data)
            o.data.write_text(json.dumps(start(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            print("%s written" % o.data)
            return 0
        d = load(o.data)
        found = check(d)
        if o.job != "check":
            if not o.out:
                raise Wrong("--out is missing")
            if o.job == "book":
                if o.out.exists():
                    raise Wrong("%s exists and is not overwritten" % o.out)
                book(d, o.out)
            else:
                found += page(o.data, o.out, o.builder)
            print("%s written" % o.out)
        for x in found:
            print("%s %s  %s: %s" % (x["level"], x["code"], x["where"], x["finding"]))
        s = judged(d)
        print("%s: %s" % (s["recommendation"], "; ".join(s["why"]) or "-") + ("; %d possible danger waits for those responsible for safety" % len(dangers(d)) if dangers(d) else ""))
        return 1 if any(x["level"] != "m" for x in found) else 0
    except (Wrong, OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
