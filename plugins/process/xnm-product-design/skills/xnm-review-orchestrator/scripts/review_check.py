#!/usr/bin/env python3
"""Check the form of a deep design review before it goes out, and put its improvements in order. Standard library only.

  python review_check.py review.json [--json report.json]      exit code 1 if there is a FAULT, 2 if the file cannot be read

What it reads (parts a review does not have are left out; "findings" is always there, empty if nothing was found):
{"material": [{"id": "P1", "what": "Booking, screen 4, version of 12 May, 390 wide"}],
 "findings": [{"id": 1, "level": "critical | major | minor", "where": "summary, line 'Total'", "source": "P1",
               "seen": "the cleaning fee appears here for the first time", "effect": "whoever compared prices pays more than expected",
               "basis": "measured | data | rule | observed | inferred", "evidence": "4.1:1, #777 on #FFF; or test of 3 May, 8 people; or REQ-012",
               "risk": false,
               "refuted": {"looked": "P1", "against": "the fee could stand on the listing: it does not",
                           "result": "stands | narrower | lower | to verify | dropped"}}],
 "causes": [{"id": "A", "text": "the price is put together only at the end", "layer": "structure", "findings": [1, 4],
             "sure": "confirmed | likely | guess", "shown": "where it was seen, if confirmed", "rivals": ["the text is unclear"], "check": "ask who sends the price"}],
 "improvements": [{"id": "I1", "change": "show the full price from the listing on", "resolves": [1, 4], "cause": "A",
                   "impact": "high | medium | low", "impact_why": "all who compare", "effort": "small | medium | large",
                   "effort_by": "estimate | team", "order": 1, "quick": false, "order_why": ""}],
 "steps": [{"step": "manager approves", "for": "what would be missing without it; empty if not known",
            "do": "keep | take out | combine | move | system | ask", "protects": "", "instead": ""}],
 "alternatives": [{"name": "as it is", "goal": "how it reaches the goal", "worse": "what gets worse, for whom", "needs": "what has to be true"}]}
"evidence" is needed for measured, data and rule. FAULT: something that has to be there is missing or contradicts itself. LOOK: often wrong,
sometimes right; somebody decides. It reads English words only when it looks for taste. It does not see the design: a review
without a fault here is complete in form, not proven true.
"""
import json, pathlib, re, sys

LEVELS, BASIS = ("critical", "major", "minor"), ("measured", "data", "rule", "observed", "inferred")
RESULTS, SURE = ("stands", "narrower", "lower", "to verify", "dropped"), ("confirmed", "likely", "guess")
SIZES, EFFORTS = ("high", "medium", "low"), ("small", "medium", "large")
DO = ("keep", "take out", "combine", "move", "system", "ask")
TASTE = re.compile(r"\b(ugly|dated|old-fashioned|modern|boring|beautiful|prett(?:y|ier)|nicer|clean(?:er)?|sleek|elegant|premium|looks? (?:bad|good|off|wrong)|"
                   r"i (?:like|dislike|prefer|find)|i (?:don't|do not) like|feels? (?:off|wrong|heavy|cheap)|not intuitive|unintuitive|best practice)\b", re.I)


class Wrong(Exception):
    pass


def text(x):
    return x.strip() if isinstance(x, str) else ""


def rows(d, name):
    got = d.get(name, [])
    if not isinstance(got, list) or not all(isinstance(r, dict) for r in got):
        raise Wrong('"%s" has to be a list of objects' % name)
    return got


def listed(r, name):
    got = r.get(name, [])
    return [str(x) for x in got] if isinstance(got, list) else [str(got)]


def check(d):
    """[(kind, place, what)]"""
    if not isinstance(d, dict) or "findings" not in d:
        raise Wrong('no "findings"; write an empty list if nothing was found')
    out = []
    fault = lambda place, what: out.append(("FAULT", place, what))
    look = lambda place, what: out.append(("LOOK", place, what))
    material = {str(m.get("id")) for m in rows(d, "material")}
    findings, causes, better = rows(d, "findings"), rows(d, "causes"), rows(d, "improvements")
    for name, group in (("finding", findings), ("cause", causes), ("improvement", better)):
        ids = [str(r.get("id", "")) for r in group]
        for i in sorted({i for i in ids if ids.count(i) > 1 or not i}):
            fault("%s %s" % (name, i or "?"), "no number of its own")
    alive, dropped, to_verify = {}, set(), set()
    for f in findings:
        me, i = "finding %s" % f.get("id", "?"), str(f.get("id", ""))
        for key, say in (("where", "no place"), ("seen", "nothing seen is written"), ("effect", "no effect on anybody")):
            if not text(f.get(key)):
                fault(me, say)
        level, basis = f.get("level"), f.get("basis")
        if level not in LEVELS:
            fault(me, "level is none of: " + ", ".join(LEVELS))
        if basis not in BASIS:
            fault(me, "what it rests on is none of: " + ", ".join(BASIS))
        if str(f.get("source", "")) not in material:
            fault(me, "its source is not in the material")
        if basis in ("measured", "data", "rule") and not text(f.get("evidence")):
            fault(me, '"%s" without the value or the source' % basis)
        if basis == "measured" and text(f.get("evidence")) and not re.search(r"\d", f["evidence"]):
            fault(me, "measured, and no number")
        ref = f.get("refuted") if isinstance(f.get("refuted"), dict) else {}
        result = ref.get("result")
        if not text(ref.get("against")) or result not in RESULTS:
            fault(me, "nobody tried to refute it, or the result is missing")
        elif str(ref.get("looked", "")) not in material:
            fault(me, "refuted without going back to the material")
        if result == "dropped":
            dropped.add(i)
            if f.get("risk"):
                fault(me, 'a risk to safety, health, money, data or access is not dropped: "to verify"')
            continue
        alive[i] = f
        if result == "to verify":
            to_verify.add(i)
        elif basis == "inferred":
            fault(me, 'only inferred: "to verify" until somebody has looked')
        for key in ("seen", "effect"):
            word = TASTE.search(text(f.get(key)))
            if word:
                look(me, '"%s" may be taste: write what can be seen and whom it hinders' % word.group(0))
    if len(findings) >= 8 and all((f.get("refuted") or {}).get("result") == "stands" for f in findings if isinstance(f.get("refuted"), dict)):
        look("findings", "all %d stood: was refuting them meant seriously?" % len(findings))
    known = {str(c.get("id")) for c in causes}
    for c in causes:
        me = "cause %s" % c.get("id", "?")
        for i in listed(c, "findings"):
            if i not in alive:
                fault(me, "names finding %s, which is %s" % (i, "dropped" if i in dropped else "not there"))
        if len(set(listed(c, "findings"))) < 2:
            look(me, "stands behind fewer than two findings; is it needed?")
        sure = c.get("sure")
        if sure not in SURE:
            fault(me, "how sure is none of: " + ", ".join(SURE))
        elif sure == "confirmed" and not text(c.get("shown")):
            fault(me, "confirmed, and not said where it was seen")
        elif sure != "confirmed":
            if not [r for r in listed(c, "rivals") if r.strip()]:
                fault(me, "no rival cause was considered")
            if not text(c.get("check")):
                fault(me, "%s, and no way to check it" % sure)
    settled, first = set(), {}
    for b in better:
        me = "improvement %s" % b.get("id", "?")
        if not text(b.get("change")):
            fault(me, "no change is named")
        got = listed(b, "resolves")
        if not got:
            fault(me, "resolves no finding")
        for i in got:
            if i not in alive:
                fault(me, "names finding %s, which is %s" % (i, "dropped" if i in dropped else "not there"))
        if b.get("cause") and str(b["cause"]) not in known:
            fault(me, "names cause %s, which is not there" % b["cause"])
        if b.get("impact") not in SIZES or not text(b.get("impact_why")):
            fault(me, "impact without a value or a reason")
        if b.get("effort") not in EFFORTS or b.get("effort_by") not in ("estimate", "team"):
            fault(me, 'effort without a value, or not said whether it is an "estimate" or from the "team"')
        if not isinstance(b.get("order"), int) or isinstance(b.get("order"), bool):
            fault(me, "no place in the order")
        else:
            if b["order"] in first:
                fault(me, "has the same place as improvement %s" % first[b["order"]])
            first.setdefault(b["order"], b.get("id"))
        settled |= set(got)
    critical = {i for i, f in alive.items() if f.get("level") == "critical" and i not in to_verify}
    for i in sorted(critical - settled) if better or critical else []:
        fault("finding %s" % i, "critical, and no improvement takes it up")
    ordered = sorted((b for b in better if isinstance(b.get("order"), int)), key=lambda b: b["order"])
    waiting = False
    for b in ordered:
        serious = bool(set(listed(b, "resolves")) & critical)
        if serious and waiting:
            fault("improvement %s" % b.get("id"), "settles a critical finding and stands behind one that does not; put it first, or give the reason in order_why there")
        waiting = waiting or (not serious and not text(b.get("order_why")))
    for a, b in zip(ordered, ordered[1:]):
        if worth(b, critical) < worth(a, critical) and not text(a.get("order_why")) and not set(listed(b, "resolves")) & critical:
            look("improvement %s" % a.get("id"), "stands before %s, which brings more for less; is there a reason?" % b.get("id"))
    for s in rows(d, "steps"):
        me = "step '%s'" % (text(s.get("step")) or "?")
        if s.get("do") not in DO:
            fault(me, "what to do is none of: " + ", ".join(DO))
        if s.get("do") == "take out":
            if text(s.get("protects")) and not text(s.get("instead")):
                fault(me, "taken out although it protects something, and nothing is named instead")
            elif not text(s.get("for")):
                fault(me, 'taken out, and not said what it was for: "ask"')
    for a in rows(d, "alternatives"):
        me = "alternative '%s'" % (text(a.get("name")) or "?")
        for key, say in (("goal", "not said how it reaches the goal"), ("worse", "nothing gets worse: not thought through"), ("needs", "not said what has to be true")):
            if not text(a.get(key)):
                fault(me, say)
    if len(rows(d, "alternatives")) == 1:
        fault("alternatives", "one alone is no comparison")
    return out


def worth(b, critical):
    """Smaller comes first: critical, then more impact, then less effort."""
    size = SIZES.index(b["impact"]) if b.get("impact") in SIZES else 1
    work = EFFORTS.index(b["effort"]) if b.get("effort") in EFFORTS else 1
    return (0 if set(listed(b, "resolves")) & critical else 1, size + work, size)


def place(b, critical):
    if set(listed(b, "resolves")) & critical:
        return "now" if b.get("quick") or b.get("effort") != "large" else "now, with a quick repair first"
    return {("high", "small"): "now", ("high", "large"): "plan", ("low", "small"): "with other work", ("low", "large"): "leave"}.get(
        (b.get("impact"), b.get("effort")), "next")


def counts(d):
    got = [(f.get("refuted") or {}).get("result") if isinstance(f.get("refuted"), dict) else None for f in rows(d, "findings")]
    return {r: got.count(r) for r in RESULTS if got.count(r)}


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    try:
        d = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
        found = check(d)
    except (OSError, ValueError, Wrong) as why:
        print("%s cannot be read as a review: %s" % (argv[0], why))
        return 2
    for kind, where, what in sorted(found):
        print("%-6s %s: %s" % (kind, where, what))
    faults = sum(k == "FAULT" for k, _, _ in found)
    n = counts(d)
    print("Of %d points: %s." % (len(d["findings"]), ", ".join("%d %s" % (v, k) for k, v in n.items()) or "none judged"))
    alive = {str(f.get("id")): f for f in d["findings"] if isinstance(f.get("refuted"), dict) and f["refuted"].get("result") not in ("dropped", "to verify")}
    critical = {i for i, f in alive.items() if f.get("level") == "critical"}
    better = sorted(rows(d, "improvements"), key=lambda b: b["order"] if isinstance(b.get("order"), int) else 999)
    for b in better:
        print("  %s  %s: %s (impact %s, effort %s, %s)" % (b.get("order", "?"), b.get("id", "?"), place(b, critical), b.get("impact"), b.get("effort"), b.get("effort_by")))
    if any(b.get("effort_by") == "estimate" for b in better):
        print("Effort marked estimate comes from the design alone: ask the people who build it.")
    print("%d FAULT, %d LOOK. This is the form of the review; whether a finding is true was not checked." % (faults, len(found) - faults))
    if "--json" in argv[1:-1]:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(
            {"script": "review_check.py", "input": argv[0], "results": n, "found": [dict(zip(("kind", "where", "what"), f)) for f in found]}, indent=1, ensure_ascii=False), encoding="utf-8")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
