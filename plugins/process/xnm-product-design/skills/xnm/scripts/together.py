#!/usr/bin/env python3
"""Check a handover between skills and join the results into one.

  python together.py check <file.json> ...
  python together.py join <handover.json> <result.json> ... [--out joined.json] [--markdown]

The two forms, handoff/1 and handoff-result/1, are explained in references/together.md. Unknown fields are kept and never a fault.
join puts findings together only where one names another under `same_as`. It keeps all codes and evidence and the highest level, keeps findings with a
different `condition` apart, lists contradictions, and counts that every finding went in once. It judges no content and approves nothing.
Exit code 0: in order. 1: something does not fit; it is listed. 2: a file cannot be read. Python standard library only, no network."""
import argparse, json, sys

REQUEST, RESULT = "handoff/1", "handoff-result/1"
KINDS, OUTCOMES = ("given", "observed", "assumed", "open"), ("done", "partial", "blocked", "left out")
LEVELS = ("Critical", "Major", "Minor", "Best practice")
CONFIDENCE, VERIFICATION = ("Measured", "Inferred"), ("Confirmed", "To verify")
NEEDED = ("id", "level", "where", "problem", "evidence")
LISTS = {REQUEST: ("parts", "material", "facts", "limits"), RESULT: ("parts", "findings", "open", "not_checked", "decisions")}
PLAIN = ("limits", "not_checked")


def filled(x):
    return isinstance(x, str) and bool(x.strip())


def twice(ids):
    return sorted({i for i in ids if ids.count(i) > 1})


def names(f, key):
    """The IDs under same_as or contradicts: one text or a list."""
    v = f.get(key) or []
    return [v] if isinstance(v, str) else [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


def faults(d):
    """What is wrong with the form of one file. [sentence]"""
    if not isinstance(d, dict) or d.get("contract") not in LISTS:
        return ["the contract is neither %s nor %s" % (REQUEST, RESULT)]
    out, kind = [], d["contract"]
    for key in LISTS[kind]:
        v = d.get(key, [])
        if not isinstance(v, list) or not all(filled(x) if key in PLAIN else isinstance(x, dict) for x in v):
            out.append("%s is not a list of %s" % (key, "texts" if key in PLAIN else "objects"))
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
    known = [p.get("id") for p in parts if filled(p.get("id"))]
    for n, f in enumerate(d.get("findings", []), 1):
        name = f["id"] if filled(f.get("id")) else "number %d" % n
        out += ["finding %s has no %s" % (name, k) for k in NEEDED if not filled(f.get(k))]
        if filled(f.get("id")) and not any(f["id"].startswith(i + "-") for i in known):
            out.append("finding %s does not begin with the ID of a part" % name)
        for k, allowed in (("level", LEVELS), ("confidence", CONFIDENCE), ("verification", VERIFICATION)):
            if f.get(k) and f[k] not in allowed:
                out.append("finding %s: %s is none of %s" % (name, k, ", ".join(allowed)))
    out += ["finding %s stands twice" % i for i in twice([f["id"] for f in d.get("findings", []) if filled(f.get("id"))])]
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
    outcomes = [parts[i]["outcome"] if i in parts else "blocked" for i in asked]
    whole = "done" if all(o == "done" for o in outcomes) else "blocked" if all(o == "blocked" for o in outcomes) else "partial"
    every = lambda key: [x for r in results for x in r.get(key, [])]
    once = lambda values: list({json.dumps(v, sort_keys=True, ensure_ascii=False): v for v in values}.values())
    return {"contract": RESULT, "for": request["id"], "whole": whole, "parts": [parts[i] for i in asked if i in parts],
            "findings": joined, "contradictions": [list(x) for x in dict.fromkeys(map(tuple, against))], "open": once(every("open")),
            "not_checked": once(every("not_checked")), "decisions": once(every("decisions")),
            "count": {"findings given": len(findings), "findings joined": len(joined)}}, wrong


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
    ap.add_argument("job", choices=("check", "join"))
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--markdown", action="store_true", help="print the findings as a table")
    a = ap.parse_args(argv)
    try:
        data = [read(f) for f in a.files]
    except (OSError, ValueError) as e:
        print("cannot be read: %s" % e)
        return 2
    wrong = ["%s: %s" % (f, x) for f, d in zip(a.files, data) for x in faults(d)]
    if a.job == "join" and not wrong:
        if data[0]["contract"] != REQUEST or len(data) < 2 or any(d["contract"] != RESULT for d in data[1:]):
            wrong = ["join needs one handover first and then at least one result"]
        else:
            joined, wrong = join(data[0], data[1:])
            if a.out:
                with open(a.out, "w", encoding="utf-8") as f:
                    f.write(json.dumps(joined, ensure_ascii=False, indent=1) + "\n")
            if a.markdown:
                print(table(joined) + "\n")
            print("The whole is %s: %d of %d parts done, %d findings became %d, %d contradictions, %d open questions, %d things not checked." % (
                joined["whole"], sum(p["outcome"] == "done" for p in joined["parts"]), len(data[0]["parts"]), joined["count"]["findings given"],
                joined["count"]["findings joined"], len(joined["contradictions"]), len(joined["open"]), len(joined["not_checked"])))
    for w in wrong:
        print("DOES NOT FIT", w)
    if not wrong:
        print("In order: the form, not the content." if a.job == "check" else "Nothing was lost.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
