#!/usr/bin/env python3
"""Check a handover between skills and join the results into one.

  python together.py check <file.json> ...
  python together.py join <handover.json> <result.json> ... [--out joined.json] [--markdown] [--report]
  python together.py impact <handover.json> <result.json> ... --changed REQ-002[,REQ-005]

The two forms, handoff/1 and handoff-result/1, are explained in references/together.md. Unknown fields are kept and never a fault.
join puts findings together only where one names another under `same_as`. It keeps all codes and evidence and the highest level, keeps findings with a
different `condition` apart, lists contradictions, and counts that every finding went in once. Requirements keep their ID and their words from the first
file to the last: join finds one that was reworded, unknown, answered in an old version, or without a part or a test. impact names what rests on a changed
requirement. --report prints one table with the state of every part and who closes it: a part passes only when a person is named under checked_by, and a
required check that was not done holds it up. It judges no content and approves nothing.
Exit code 0: in order. 1: something does not fit; it is listed. 2: a file cannot be read. Python standard library only, no network."""
import argparse, json, re, sys

REQUEST, RESULT = "handoff/1", "handoff-result/1"
KINDS, OUTCOMES = ("given", "observed", "assumed", "open"), ("done", "partial", "blocked", "left out")
LEVELS = ("Critical", "Major", "Minor", "Best practice")
CONFIDENCE, VERIFICATION = ("Measured", "Inferred"), ("Confirmed", "To verify")
NEEDED = ("id", "level", "where", "problem", "evidence")
LISTS = {REQUEST: ("parts", "material", "facts", "limits", "requirements", "context"), RESULT: ("parts", "findings", "open", "not_checked", "decisions", "requirements", "tests")}
USE = ("part", "place", "state", "reader", "time_to_read", "space", "must_stay")      # what a text means where it is read; "not known" is an answer
# No letter before or after, so that "AI_CHECKED" and "GPT4" are found and "Mai" is not
NO_PERSON = re.compile(r"(?<![^\W\d_])(ai|a\.i|assistant|model|script|skill|claude|anthropic|gpt|chatgpt|openai|codex|copilot|gemini|llm|bot|chatbot|subagent|automated|automatic|automatically)(?![^\W\d_])", re.I)
NOBODY = re.compile(r"[\W_]*(none|nobody|no one|no|yes|true|false|unknown|not (known|said|named|given|checked)|n/?a|tbd|to be (named|defined|decided)|open|pending)?[\W_]*", re.I)
PLAIN = ("limits",)


def filled(x):
    return isinstance(x, str) and bool(x.strip())


def twice(ids):
    return sorted({i for i in ids if ids.count(i) > 1})


def names(f, key):
    """The IDs under same_as or contradicts: one text or a list."""
    v = f.get(key) or []
    return [v] if isinstance(v, str) else [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


def rests(x):
    """{requirement ID: version or ""} of a part, a finding, a test or a decision. "REQ-002@3" names version 3."""
    return {i.partition("@")[0]: i.partition("@")[2] for i in names(x, "requirements")}


def checker(p):
    """Who looked at a part: "person", "AI" or "" when nobody is named. checked_by is a text or a list; one person in the list is enough."""
    v = p.get("checked_by")
    said = [x for x in (v if isinstance(v, list) else [v]) if filled(x) and not NOBODY.fullmatch(x)]
    return "person" if any(not NO_PERSON.search(x) for x in said) else "AI" if said else ""


def unchecked(x):
    """An entry of not_checked as an object. A text alone, the form of older files, does not say whether the check is required: "required" is then None."""
    return {"text": x, "required": None} if isinstance(x, str) else dict(x, required=x.get("required"))


def faults(d):
    """What is wrong with the form of one file. [sentence]"""
    if not isinstance(d, dict) or d.get("contract") not in LISTS:
        return ["the contract is neither %s nor %s" % (REQUEST, RESULT)]
    out, kind = [], d["contract"]
    for key in LISTS[kind]:
        v = d.get(key, [])
        if not isinstance(v, list) or not all(filled(x) if key in PLAIN else isinstance(x, dict) or key == "not_checked" and filled(x) for x in v):
            out.append("%s is not a list of %s" % (key, "texts" if key in PLAIN else "texts or objects" if key == "not_checked" else "objects"))
    if out:
        return out
    key = "id" if kind == REQUEST else "for"
    out += ["%s is missing" % k for k in ((key, "goal") if kind == REQUEST else (key,)) if not filled(d.get(k))]
    parts = d.get("parts", [])
    out += ["no part is named"] if not parts else []
    out += ["a part has no id"] if any(not filled(p.get("id")) for p in parts) else []
    out += ["part %s stands twice" % i for i in twice([p.get("id") for p in parts if filled(p.get("id"))])]
    if kind == REQUEST:
        out += ["part %s does not say what is wanted" % p.get("id") for p in parts if not filled(p.get("want"))]
        reqs = d.get("requirements", [])
        out += ["a requirement needs an id and its text"] if any(not filled(q.get("id")) or not filled(q.get("text")) for q in reqs) else []
        out += ["requirement %s stands twice" % i for i in twice([q["id"] for q in reqs if filled(q.get("id"))])]
        out += ["part %s names requirement %s, which is not in this handover" % (p.get("id"), i) for p in parts for i in rests(p) if i not in [q.get("id") for q in reqs]]
        out += ["part %s needs part %s, which is not in this handover" % (p.get("id"), i) for p in parts for i in names(p, "needs") if i not in [x.get("id") for x in parts]]
        out += ["the context of part %s says nothing about: %s" % (c.get("part"), ", ".join(k for k in USE if not filled(c.get(k))))
                for c in d.get("context", []) if any(not filled(c.get(k)) for k in USE)]
        out += ["part %s holds texts and has no context of use" % p.get("id") for p in parts if p.get("kind") == "texts" and p.get("id") not in [c.get("part") for c in d.get("context", [])]]
        for n, f in enumerate(d.get("facts", []), 1):
            if not filled(f.get("text")) or f.get("kind") not in KINDS:
                out.append("fact %d needs a text and one of the kinds %s" % (n, ", ".join(KINDS)))
            elif f["kind"] in ("given", "observed") and not filled(f.get("source")):
                out.append("fact %d is called %s and has no source" % (n, f["kind"]))
        return out
    for p in parts:
        if p.get("outcome") not in OUTCOMES:
            out.append("part %s: the outcome is none of %s" % (p.get("id"), ", ".join(OUTCOMES)))
        elif p["outcome"] != "done" and not filled(p.get("reason")):
            out.append("part %s is %s and gives no reason" % (p.get("id"), p["outcome"]))
        if p.get("checked_by") is not None and not (isinstance(p["checked_by"], str) or isinstance(p["checked_by"], list) and all(isinstance(x, str) for x in p["checked_by"])):
            out.append("part %s: checked_by is neither a text nor a list of texts" % p.get("id"))
    known = [p.get("id") for p in parts if filled(p.get("id"))]
    for x in map(unchecked, d.get("not_checked", [])):
        name = x["text"] if filled(x.get("text")) else "without a text"
        out += ["a thing not checked has no text"] if not filled(x.get("text")) else []
        out += ["not checked, %s: required is neither true nor false" % name] if x["required"] not in (None, True, False) or isinstance(x["required"], (int, float)) and not isinstance(x["required"], bool) else []
        out += ["not checked, %s: part %s is not in this result" % (name, x["part"])] if x.get("part") is not None and x["part"] not in known else []
    for n, f in enumerate(d.get("findings", []), 1):
        name = f["id"] if filled(f.get("id")) else "number %d" % n
        out += ["finding %s has no %s" % (name, k) for k in NEEDED if not filled(f.get(k))]
        if filled(f.get("id")) and not any(f["id"].startswith(i + "-") for i in known):
            out.append("finding %s does not begin with the ID of a part" % name)
        for k, allowed in (("level", LEVELS), ("confidence", CONFIDENCE), ("verification", VERIFICATION)):
            if f.get(k) and f[k] not in allowed:
                out.append("finding %s: %s is none of %s" % (name, k, ", ".join(allowed)))
    out += ["finding %s stands twice" % i for i in twice([f["id"] for f in d.get("findings", []) if filled(f.get("id"))])]
    out += ["test %s names no requirement or does not say what is checked" % (x.get("id") or "without an ID") for x in d.get("tests", []) if not filled(x.get("id")) or not rests(x) or not filled(x.get("check"))]
    out += ["a decision by %s is no decision of a person" % x["by"] for x in d.get("decisions", []) if filled(x.get("by")) and NO_PERSON.search(x["by"])]
    out += ["an open question has no text"] if any(not filled(q.get("question")) for q in d.get("open", [])) else []
    out += ["a decision does not say who decided and where it was said"] if any(not all(filled(x.get(k)) for k in ("text", "by", "where_said")) for x in d.get("decisions", [])) else []
    return out


def unique(values):
    return list(dict.fromkeys(v for v in values if filled(v)))


def join(request, results):
    """(joined, [what does not fit]). Every file must be sound by itself."""
    wrong, parts, findings = [], {}, {}
    asked = [p["id"] for p in request["parts"]]
    for r in results:
        if r["for"] != request["id"]:
            wrong.append("a result belongs to %s, not to %s" % (r["for"], request["id"]))
        for p in r["parts"]:
            if p["id"] not in asked:
                wrong.append("part %s was not asked for" % p["id"])
            elif p["id"] in parts:
                wrong.append("part %s was answered twice" % p["id"])
            parts.setdefault(p["id"], p)
        for f in r.get("findings", []):
            if f["id"] in findings:
                wrong.append("finding %s stands in two results" % f["id"])
            findings.setdefault(f["id"], f)
    wrong += ["part %s has no answer" % i for i in asked if i not in parts]
    # findings that name each other form one group; the same thing under another condition stays apart
    lead = {i: i for i in findings}

    def top(i):
        while lead[i] != i:
            i = lead[i]
        return i
    against = []
    for i, f in findings.items():
        for key in ("same_as", "contradicts"):
            for other in names(f, key):
                if other not in findings:
                    wrong.append("finding %s names %s, which is in no result" % (i, other))
                elif key == "contradicts":
                    against.append(sorted((i, other)))
                elif other != i and (f.get("condition") or "") == (findings[other].get("condition") or ""):
                    a, b = sorted((top(i), top(other)), key=list(findings).index)
                    lead[b] = a
    groups = {}
    for i in findings:
        groups.setdefault(top(i), []).append(findings[i])
    joined = []
    for group in groups.values():
        group = sorted(group, key=lambda f: LEVELS.index(f["level"]))              # the strictest one gives the words
        f = dict(group[0], ids=[x["id"] for x in group], code=", ".join(unique(x.get("code") for x in group)),
                 evidence="; ".join(unique(x["evidence"] for x in group)), where="; ".join(unique(x["where"] for x in group)),
                 fix=" / ".join(unique(x.get("fix") for x in group)))
        if any(x.get("verification") == "Confirmed" for x in group):
            f["verification"] = "Confirmed"
        f.pop("same_as", None)
        joined.append(f)
    joined.sort(key=lambda f: LEVELS.index(f["level"]))
    if sorted(i for f in joined for i in f["ids"]) != sorted(findings):
        wrong.append("the count of the findings does not agree")
    # requirements: the same ID, the same words, the same version from the first file to the last
    have = {q["id"]: q for q in request.get("requirements", [])}
    trace = {i: {"id": i, "version": str(q.get("version") or ""), "parts": [], "tests": [], "findings": []} for i, q in have.items()}
    for r in results:
        for q in r.get("requirements", []):
            if q.get("id") in have and filled(q.get("text")) and q["text"] != have[q["id"]]["text"]:
                wrong.append("requirement %s came back in other words; a change is proposed under open, not made" % q["id"])
            elif q.get("id") not in have:
                wrong.append("requirement %s was added by a result; a new one is proposed under open" % q.get("id"))
        for key in ("parts", "tests", "findings"):
            for x in r.get(key, []):
                for i, version in rests(x).items():
                    if i not in have:
                        wrong.append("%s names requirement %s, which was not handed over" % (x.get("id"), i))
                        continue
                    if x.get("id") not in trace[i][key]:
                        trace[i][key].append(x.get("id"))
                    if version and version != trace[i]["version"]:
                        wrong.append("%s rests on version %s of %s, which is now version %s: look at it again" % (x.get("id"), version, i, trace[i]["version"] or "without a number"))
    asked_of = {i for p in request["parts"] for i in rests(p)}
    for i in asked_of:
        if not trace[i]["parts"]:
            wrong.append("requirement %s was handed over and no part of a result names it" % i)
    outcomes = [parts[i]["outcome"] if i in parts else "blocked" for i in asked]
    whole = "done" if all(o == "done" for o in outcomes) else "blocked" if all(o == "blocked" for o in outcomes) else "partial"
    every = lambda key: [x for r in results for x in r.get(key, [])]
    if whole == "done" and any(unchecked(x)["required"] for x in every("not_checked")):
        whole = "partial"
    once = lambda values: list({json.dumps(v, sort_keys=True, ensure_ascii=False): v for v in values}.values())
    return {"contract": RESULT, "for": request["id"], "whole": whole, "parts": [parts[i] for i in asked if i in parts],
            "findings": joined, "contradictions": [list(x) for x in dict.fromkeys(map(tuple, against))], "open": once(every("open")),
            "not_checked": once(every("not_checked")), "decisions": once(every("decisions")), "tests": once(every("tests")),
            "requirements": list(trace.values()), "without_test": [i for i, x in trace.items() if not x["tests"]],
            "count": {"findings given": len(findings), "findings joined": len(joined)}}, wrong


def impact(request, results, changed):
    """What rests on changed requirements: {parts, tests, findings, decisions}, and the parts that need one of those parts."""
    changed, hit = set(changed), {"parts": [], "through": [], "tests": [], "findings": [], "decisions": []}
    every = [p for r in results for p in r["parts"]] + request["parts"]
    hit["parts"] = unique(p["id"] for p in every if changed & set(rests(p)))
    reached = set(hit["parts"])
    while True:
        more = [p["id"] for p in request["parts"] if p["id"] not in reached and reached & set(names(p, "needs"))]
        if not more:
            break
        reached |= set(more)
        hit["through"] += more
    for key in ("tests", "findings"):
        hit[key] = unique(x["id"] for r in results for x in r.get(key, []) if changed & set(rests(x)))
    hit["decisions"] = unique(x["text"] for r in results for x in r.get("decisions", []) if changed & set(rests(x)))
    return hit


def report(request, d):
    """One table: every part asked for, its state, who closes it. A state is never better than its findings, and nothing here approves."""
    cell = lambda x: str(x or "").replace("|", "/").replace("\n", " ")
    given, out, holds = {p["id"]: p for p in d["parts"]}, ["| Part | State | Who closes it |", "|---|---|---|"], []
    gaps = [unchecked(x) for x in d.get("not_checked", [])]                         # who does not say that a check is optional has not made it optional
    unsaid = lambda x: "" if x["required"] else " (not said whether required)"
    for p in request["parts"]:
        a = given.get(p["id"], {"outcome": "blocked", "reason": "no answer"})
        mine = [f for f in d["findings"] if any(i.startswith(p["id"] + "-") for i in f["ids"])]
        heavy, doubt = [f for f in mine if f["level"] in LEVELS[:2] and f.get("verification") != "To verify"], [f for f in mine if f.get("verification") == "To verify"]
        if a["outcome"] in ("blocked", "left out"):
            state, waits = "%s: %s" % (a["outcome"], a.get("reason", "")), True
        elif heavy:
            state, waits = "failed: " + "; ".join(f["problem"] for f in heavy), True
        elif a["outcome"] == "partial":
            state, waits = "partial: %s" % a["reason"], True
        elif filled(a.get("confirm_by")):
            state, waits = "checked by AI only, needs confirmation" if checker(a) == "AI" else "needs confirmation", True
        elif doubt:
            state, waits = "needs review: " + doubt[0]["problem"], True
        elif checker(a) == "AI":
            state, waits = "checked by AI only", True
        elif not checker(a):
            state, waits = "not passed: it is not said who checked it", True
        else:
            by = a["checked_by"] if isinstance(a["checked_by"], str) else ", ".join(filter(filled, a["checked_by"]))
            state, waits = "passed" + (": " + a["checked"] if filled(a.get("checked")) else ", without saying what was checked") + " (checked by %s)" % by, False
        missing = [x["text"] + unsaid(x) for x in gaps if x.get("part") == p["id"] and x["required"] is not False]
        if missing:
            state, waits = "required check not done: " + "; ".join(missing) + ("; " + state if waits else ""), True
        holds += [p["id"]] if waits else []
        out.append("| %s | %s | %s |" % (cell(p.get("name") or p["want"]), cell(state), cell(a.get("confirm_by") or a.get("owner") or p.get("owner") or "not named")))
    loose = [x for x in gaps if x["required"] is not False and x.get("part") not in [p["id"] for p in request["parts"]]]
    for x in loose + [x for x in gaps if x["required"] is False]:
        out.append("| Not checked: %s | %s | %s |" % (cell(x["text"]), "optional, holds nothing up" if x["required"] is False else "required, holds up the whole" + unsaid(x), cell(x.get("who") or "not named")))
    more = ", and %d required check%s not done" % (len(loose), " is" if len(loose) == 1 else "s are") if loose else ""
    out.append("| **The whole** | **%s** | a person |" % ("open: %d of %d parts hold it up%s" % (len(holds), len(request["parts"]), more) if holds or loose or d["contradictions"] else "ready for a decision"))
    return "\n".join(out)


def table(d):
    cell = lambda x: str(x or "").replace("|", "/").replace("\n", " ")
    out = ["| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |", "|---|---|---|---|---|---|---|---|"]
    for n, f in enumerate(d["findings"], 1):
        problem = f["problem"] + (" (when: %s)" % f["condition"] if f.get("condition") else "") + (" [To verify]" if f.get("verification") == "To verify" else "")
        out.append("| %d | %s |" % (n, " | ".join(map(cell, (f["code"], f["level"], f["where"], problem, f["evidence"], f["fix"], f.get("confidence"))))))
    return "\n".join(out)


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("check", "join", "impact"))
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--markdown", action="store_true", help="print the findings as a table")
    ap.add_argument("--report", action="store_true", help="print the state of every part and who closes it")
    ap.add_argument("--changed", default="", help="impact: IDs of the changed requirements, with commas")
    a = ap.parse_args(argv)
    try:
        data = [read(f) for f in a.files]
    except (OSError, ValueError) as e:
        print("cannot be read: %s" % e)
        return 2
    wrong = ["%s: %s" % (f, x) for f, d in zip(a.files, data) for x in faults(d)]
    if a.job == "impact" and not wrong:
        changed = [x.strip() for x in a.changed.split(",") if x.strip()]
        known = [q["id"] for q in data[0].get("requirements", [])]
        if data[0]["contract"] != REQUEST or any(d["contract"] != RESULT for d in data[1:]) or not changed:
            wrong = ["impact needs one handover first, then results, and --changed"]
        else:
            wrong = ["requirement %s is not in this handover" % i for i in changed if i not in known]
            hit = impact(data[0], data[1:], changed)
            for key, words in (("parts", "Parts that rest on it"), ("through", "Parts that need one of those"), ("tests", "Tests to run again"), ("findings", "Findings to look at again"), ("decisions", "Decisions to confirm again")):
                print("%s: %s" % (words, ", ".join(hit[key]) or "none"))
            rest = [p["id"] for p in data[0]["parts"] if p["id"] not in hit["parts"] + hit["through"]]
            print("Not touched, as far as the files say: %s" % (", ".join(rest) or "none"))
            if not wrong:
                return 0
    elif a.job == "join" and not wrong:
        if data[0]["contract"] != REQUEST or len(data) < 2 or any(d["contract"] != RESULT for d in data[1:]):
            wrong = ["join needs one handover first and then at least one result"]
        else:
            joined, wrong = join(data[0], data[1:])
            if a.out:
                with open(a.out, "w", encoding="utf-8") as f:
                    f.write(json.dumps(joined, ensure_ascii=False, indent=1) + "\n")
            if a.report:
                print(report(data[0], joined) + "\n")
            if a.markdown:
                print(table(joined) + "\n")
            if joined["without_test"]:
                print("Requirements without a test: %s." % ", ".join(joined["without_test"]))
            print("The whole is %s: %d of %d parts done, %d findings became %d, %d contradictions, %d open questions, %d things not checked, %d of them optional." % (
                joined["whole"], sum(p["outcome"] == "done" for p in joined["parts"]), len(data[0]["parts"]), joined["count"]["findings given"],
                joined["count"]["findings joined"], len(joined["contradictions"]), len(joined["open"]), len(joined["not_checked"]), sum(unchecked(x)["required"] is False for x in joined["not_checked"])))
    for w in wrong:
        print("DOES NOT FIT", w)
    if not wrong:
        print("In order: the form, not the content." if a.job == "check" else "Nothing was lost.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
