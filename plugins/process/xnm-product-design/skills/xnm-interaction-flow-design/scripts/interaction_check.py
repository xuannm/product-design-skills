#!/usr/bin/env python3
"""Check a written interaction for behaviour that is missing or contradicts itself, and add up a review of it. Standard library only.

  python interaction_check.py check interaction.json [--strict] [--json report.json]
  python interaction_check.py table interaction.json          the interactions as one table for people
  python interaction_check.py rate review.json                points of a review; critical failures come first

The form of interaction.json stands in references/interaction-record.md. Four kinds of lines are kept apart:
  FAULT    the record contradicts itself, or something that has to be there is not; exit code 1
  LOOK     often a gap, sometimes right: somebody decides
  MISSING  a fact nobody has given yet; not a mistake of the design. With --strict (a specification) it counts as a fault
  ALLOWED  named in "allow" with a reason
States and transitions are checked by flow_check.py of xnm-state-machine-model, links between frames by screen_flow_check.py of
xnm-design-baseline, requirements and tests by trace_check.py of xnm-spec-traceability. This script reads what is written: it does not
know whether a rule is right, and a record without a fault is no proof that the product behaves so.
"""
import json, pathlib, sys

RANK = {"nothing": 0, "sent": 1, "accepted": 2, "working": 2, "completed": 3, "verified": 4}
HEAVY = {"money", "deletion", "message", "irreversible"}
WHERE = {"local", "request", "background", "external"}
OUTCOMES = ("done", "refused", "failed", "partial", "unknown", "cancelled")
WEIGHTS = {"task": 15, "logic": 15, "paths": 12, "errors": 12, "feedback": 10, "effort": 10, "consistency": 8, "accessibility": 8, "continuity": 5, "specification": 5}
SAY = {
    "IXC-01": ("FAULT", "major", "an ID is used twice", "nobody can tell which one a test means", "one ID for each interaction", "count the IDs"),
    "IXC-02": ("FAULT", "major", "it points to something that is not listed", "the reader lands nowhere", "list it, or correct the name", "follow the reference"),
    "IXC-03": ("FAULT", "major", "it leaves the device, and nothing says what happens when it fails", "the user waits, or believes it worked", "an outcome \"failed\" with what is shown and what one can do", "cut the connection and press"),
    "IXC-04": ("FAULT", "critical", "it tells more than is known", "the user relies on something that may not have happened", "say \"sent\" or \"we are working on it\" until completion is confirmed", "let the service accept and then refuse"),
    "IXC-05": ("FAULT", "critical", "a second press is not dealt with, and the effect is heavy", "paid, sent or deleted twice", "\"twice\": how the second one is stopped or recognised", "press twice quickly; press again after a lost answer"),
    "IXC-06": ("FAULT", "critical", "undo is offered for something that cannot be taken back", "the user presses because undo is promised", "prevent before instead: show what will happen, ask once", "press undo and look at the result"),
    "IXC-07": ("FAULT", "critical", "entered work can be lost and nothing says what is kept", "work is gone without a word", "\"keeps\": what, where, how long; or say before leaving that it will be lost", "fail, leave and come back"),
    "IXC-08": ("FAULT", "major", "an outcome that is not success offers no way on", "a dead end", "\"next\": at least one thing to do", "reach the outcome and try to go on"),
    "IXC-09": ("FAULT", "major", "two interactions answer the same trigger in the same state under the same condition", "it depends on chance which one happens", "conditions that exclude each other, or one interaction", "make both conditions true"),
    "IXC-10": ("FAULT", "major", "no outcome completes the task", "nobody knows when the user is done", "\"completes\": true at the outcome that fulfils done_when", "walk the main path to its end"),
    "IXC-11": ("FAULT", "critical", "a rule is written as given, and no source is named", "an assumption becomes a requirement", "name the source, or set the status to assumed", "ask who decided it"),
    "IXC-12": ("LOOK", "major", "the effect is heavy, and an answer that never comes is not dealt with", "the user does it again although it was done", "an outcome \"unknown\" with a way to check before trying again", "drop the answer after the service has done its work"),
    "IXC-13": ("LOOK", "minor", "a wait has no way to cancel or leave", "the user is held", "cancel, or permission to leave and be told", "wait and try to do something else"),
    "IXC-14": ("LOOK", "minor", "something opens on top, and nothing says where the focus goes afterwards", "people with a keyboard or a screen reader lose their place", "\"focus\": back to what opened it, or to the result", "close it with the keyboard"),
    "IXC-15": ("LOOK", "major", "the effect is heavy and nothing prevents an accident", "a slip costs money or data", "show what will happen, ask once, or allow time to take it back", "press by accident"),
    "IXC-16": ("LOOK", "minor", "a confirmation is asked although it can be taken back", "people learn to press yes without reading", "do it and offer undo", "count the confirmations on the main path"),
    "IXC-17": ("LOOK", "major", "work can be lost, and no interruption is described", "a call or a lost connection ends the task", "\"interruptions\": what is kept, asked again, shown on return", "leave in the middle and return"),
    "IXC-18": ("LOOK", "major", "a task moves between devices or people without an owner of its state or a rule for two at once", "both believe they hold the truth", "\"owner\" and \"conflict\"", "change both at the same time"),
    "IXC-19": ("MISSING", "minor", "no requirement and no acceptance criterion", "developers and testers cannot tell when it is right", "\"requires\" and \"accept\"", "write the test from the text alone"),
    "IXC-20": ("MISSING", "minor", "how long it takes, or what is seen meanwhile, is not known", "the feedback cannot be chosen", "ask engineering; until then mark as open", "measure in the product"),
    "IXC-21": ("MISSING", "minor", "it rests on an assumption or an open question", "it may turn out otherwise", "name who decides", "ask"),
}


class Wrong(Exception):
    pass


def read(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(d, dict):
        raise Wrong("%s is no record" % path)
    return d


def full(x):
    return bool(x.strip()) if isinstance(x, str) else bool(x)


def check(d):
    """[{code, kind, level, where, seen, detail, effect, expected, test, why}]"""
    acts, out = d.get("interactions"), []
    if not isinstance(acts, list) or not acts:
        raise Wrong("no interactions: there is nothing to check")
    screens, needs = {s if isinstance(s, str) else s.get("id") for s in d.get("screens", [])}, {r if isinstance(r, str) else r.get("id") for r in d.get("requirements", [])}
    ids = [a.get("id") for a in acts]

    def add(code, where, detail="", allow=None):
        kind, level, seen, effect, expected, test = SAY[code]
        why = (allow or {}).get(code, "")
        out.append({"code": code, "kind": "ALLOWED" if full(why) else kind, "level": level, "where": where, "seen": seen, "detail": detail, "effect": effect, "expected": expected, "test": test, "why": why})

    for i in sorted({x for x in ids if x and ids.count(x) > 1}):
        add("IXC-01", i)
    same, stake = {}, False
    for n, a in enumerate(acts, 1):
        if not isinstance(a, dict) or not full(a.get("id", "")) or not full(a.get("trigger", "")):
            raise Wrong("interaction %d needs an id and a trigger" % n)
        me, ok = a["id"], a.get("allow", {})
        say = lambda code, detail="", me=me, ok=ok: add(code, me, detail, ok)
        where, effect, results = a.get("where", "local"), a.get("effect", "none"), a.get("outcomes", {})
        if where not in WHERE or effect not in HEAVY | {"none", "reversible"}:
            raise Wrong("%s: where is one of %s, effect one of none, reversible, %s" % (me, ", ".join(sorted(WHERE)), ", ".join(sorted(HEAVY))))
        strange = [o for o in results if o not in OUTCOMES]
        if strange or not results:
            raise Wrong("%s: outcomes are %s%s" % (me, ", ".join(OUTCOMES), "; found %s" % ", ".join(strange) if strange else "; at least one is needed"))
        if screens and a.get("screen") and a["screen"] not in screens:
            say("IXC-02", "screen %s" % a["screen"])
        for r in a.get("requires", []):
            if needs and r not in needs:
                say("IXC-02", "requirement %s" % r)
        for name, o in results.items():
            if screens and o.get("to") and o["to"] not in screens and o["to"] not in ids:
                say("IXC-02", "%s leads to %s" % (name, o["to"]))
            if name in ("refused", "failed", "partial", "unknown") and not full(o.get("next", "")):
                say("IXC-08", name)
            tells, known = o.get("tells", "nothing"), o.get("known", a.get("known", "completed" if where == "local" else "nothing"))
            if tells not in RANK or known not in RANK:
                raise Wrong("%s, %s: tells and known are one of %s" % (me, name, ", ".join(RANK)))
            if name == "done" and RANK[tells] > RANK[known] and RANK[tells] > 2:
                say("IXC-04", "tells \"%s\", known is \"%s\"" % (tells, known))
        if where != "local" and "failed" not in results:
            say("IXC-03")
        if effect in HEAVY and not full(a.get("twice", "")):
            say("IXC-05")
        if effect in HEAVY and full(a.get("undo", "")) and effect != "deletion" and not full(a.get("undo_source", "")):
            say("IXC-06", "undo: %s" % a["undo"])
        if a.get("input") and not full(a.get("keeps", "")):
            say("IXC-07")
        stake = stake or bool(a.get("input"))
        if full(a.get("rule", "")) and a.get("rule_status", "assumed") == "given" and not full(a.get("rule_source", "")):
            say("IXC-11", a["rule"])
        if where in ("request", "external") and effect in HEAVY and "unknown" not in results:
            say("IXC-12")
        w = a.get("wait", {})
        if where in ("background", "external") and not (full(w.get("cancel", "")) or full(w.get("leave", ""))):
            say("IXC-13")
        if a.get("opens") and not full(a.get("focus", "")):
            say("IXC-14", "opens %s" % a["opens"])
        if effect in HEAVY and not full(a.get("prevents", "")) and not full(a.get("undo", "")):
            say("IXC-15")
        if effect == "reversible" and a.get("asks_first"):
            say("IXC-16")
        if where != "local" and not (full(w.get("takes", "")) and full(w.get("shows", ""))):
            say("IXC-20")
        if not a.get("requires") or not a.get("accept"):
            say("IXC-19", "no " + " and no ".join([x for x, k in (("requirement", "requires"), ("acceptance criterion", "accept")) if not a.get(k)]))
        if a.get("status", "known") != "known" or a.get("open"):
            say("IXC-21", a.get("open") or a["status"])
        at = (a.get("screen", ""), a.get("from", ""), a["trigger"].strip().casefold(), str(a.get("if", "")).strip().casefold())
        if at in same:
            say("IXC-09", "%s and %s: \"%s\"%s" % (same[at], me, a["trigger"], " if " + a["if"] if a.get("if") else ""))
        same.setdefault(at, me)
    if not any(o.get("completes") for a in acts for o in a["outcomes"].values()):
        add("IXC-10", "whole record", d.get("done_when", ""), d.get("allow"))
    if stake and not d.get("interruptions"):
        add("IXC-17", "whole record", "", d.get("allow"))
    for s in d.get("surfaces", []):
        if not full(s.get("owner", "")) or not full(s.get("conflict", "")):
            add("IXC-18", s.get("task", "?"), "%s to %s" % (s.get("from", "?"), s.get("to", "?")), s.get("allow"))
    order = {"FAULT": 0, "LOOK": 1, "MISSING": 2, "ALLOWED": 3}
    return sorted(out, key=lambda x: (order[x["kind"]], {"critical": 0, "major": 1, "minor": 2}[x["level"]], x["code"]))


def table(d):
    cell = lambda t: str(t or "").replace("|", "/").replace("\n", " ")
    out = ["| ID | Where | When | If | The user sees | Outcomes | Kept | Twice | Status |", "|---|---|---|---|---|---|---|---|---|"]
    for a in d["interactions"]:
        o = "; ".join("%s: %s%s" % (k, v.get("shows", ""), " → " + (v["next"] if isinstance(v["next"], str) else ", ".join(v["next"])) if v.get("next") else "") for k, v in a["outcomes"].items())
        out.append("| %s |" % " | ".join(cell(x) for x in (a["id"], " ".join(x for x in (a.get("screen", ""), a.get("from", "")) if x), a["trigger"], a.get("if", ""), a.get("shows", ""), o, a.get("keeps", ""), a.get("twice", ""), a.get("status", "known"))))
    return "\n".join(out)


def rate(d):
    """(mean 0..4 or None, lines). Criteria that do not apply are left out by name and with a reason, and the others keep their proportion."""
    scores, crit, lines, total, got = d.get("scores", {}), d.get("critical", []), [], 0, 0.0
    unknown = [k for k in scores if k not in WEIGHTS]
    gaps = [k for k in WEIGHTS if k not in scores]
    if unknown or gaps:
        raise Wrong("criteria %s" % ("unknown: " + ", ".join(unknown) if unknown else "not judged: " + ", ".join(gaps)))
    for k, s in scores.items():
        if s.get("value") is None:
            if not full(s.get("why", "")):
                raise Wrong("%s does not apply: say why" % k)
            lines.append("does not apply: %s (%s)" % (k, s["why"]))
            continue
        if isinstance(s["value"], bool) or not isinstance(s["value"], (int, float)) or not 0 <= s["value"] <= 4 or not full(s.get("seen", "")):
            raise Wrong("%s needs a value from 0 to 4 and what was seen" % k)
        total, got = total + WEIGHTS[k], got + WEIGHTS[k] * s["value"]
    if not total:
        raise Wrong("nothing applies")
    return round(got / total, 2), ["CRITICAL: %s" % c for c in crit] + lines


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if len(argv) < 2 or argv[0] not in ("check", "table", "rate"):
            print(__doc__)
            return 2
        d = read(argv[1])
        if argv[0] == "table":
            check(d)
            print(table(d))
            return 0
        if argv[0] == "rate":
            mean, lines = rate(d)
            print("\n".join(lines + ["%.2f of 4 over the criteria that apply: an estimate of %s%s" % (mean, d.get("reviewer", "a reviewer who is not named"), "; not ready, whatever the points say" if d.get("critical") else "")]))
            return 1 if d.get("critical") else 0
        found, strict = check(d), "--strict" in argv
        for x in found:
            print("%s %s %s: %s%s%s" % (x["kind"], x["code"], x["where"], x["seen"], " (%s)" % x["detail"] if x["detail"] else "", ". Allowed: %s" % x["why"] if x["why"] else ". " + x["effect"][0].upper() + x["effect"][1:] + ". Expected: " + x["expected"] + ". Test: " + x["test"]))
        n = {k: sum(x["kind"] == k for x in found) for k in ("FAULT", "LOOK", "MISSING", "ALLOWED")}
        print("%d interactions: %d faults, %d to look at, %d facts missing, %d allowed. A written behaviour is no working one" % (len(d["interactions"]), n["FAULT"], n["LOOK"], n["MISSING"], n["ALLOWED"]))
        if "--json" in argv:
            pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return 1 if n["FAULT"] or strict and n["MISSING"] else 0
    except (Wrong, AttributeError, TypeError, KeyError, IndexError) as why:
        print("Not done: %s" % why)
        return 2


if __name__ == "__main__":
    sys.exit(main())
