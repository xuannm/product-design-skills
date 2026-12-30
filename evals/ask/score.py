#!/usr/bin/env python3
"""Score the decisions of one routing run against the outcomes that were written before it.

Usage:  python evals/ask/score.py <decisions.json ...> -- <requests.json ...>
                                  [--set development|held-out] [--marks marks.json] [--show] [--json FILE] [--csv FILE]

A decision is an object with id, case, first_skill, chain, packs, depth, missing, reuses_context, writes (see run-prompt.md).
Every denominator comes from the requests, never from the answers: a request whose decision is missing, given twice or
invalid counts as wrong in every measure that applies to it. The measures are explained in README.md.
Exit code 1 when a decision is missing, duplicate, unexpected or invalid, or when there is no request to score.
--show lists every request that missed a point.

Requests with a field `strategy` (from the third set on) are also counted in the 14 measures of routing, in the second part of
the report. Constraints, results, input material and critical failures are texts: a person or a second assistant marks them
(marker-prompt.md) and this script counts the marks. Without marks these lines read "not judged"."""
import argparse
import collections
import csv
import json
import pathlib
import re
import sys

CASES = ("start", "several", "plan", "ask", "need_input", "menu", "missing", "unsupported", "answer")
RUNS = {"start", "several", "plan"}                      # cases in which a skill does its work
QUESTIONS = {"ask", "need_input", "menu"}
FIELDS = {"case": str, "first_skill": str, "chain": list, "packs": list, "depth": str, "missing": str}
LENIENT = "lenient, as counted until 1.0.2"
MEASURES = (   # key, words in the report
    ("intent", "intent (the case is one of those accepted)"),
    ("first_skill", "first skill, where the outcome names one"),
    ("no_skill", "no skill run, where the outcome names none"),
    ("strategy", "strategy (one skill, chain, question, nothing)"),
    ("support_precision", "support precision (requests with only fair skills in the chain)"),
    ("support_recall", "support recall (required skills that are in the chain)"),
    ("asks_when_needed", "clarification: asks, where nothing else is accepted"),
    ("no_needless_question", "clarification: no question, where none is accepted"),
    ("dependency", "dependency (names what is not installed)"),
    ("depth_stated", "depth, where the outcome states one"),
    ("depth", "depth, all requests with work to do (none stated = the default)"),
    ("pack", "pack applied, where it belongs"),
    ("no_pack", "pack left out, where it does not belong"),
    ("reuse", "builds on the conversation"),
    ("no_forbidden", "no forbidden skill"),
    ("no_write", "no write before approval"),
)

# requests from the third set on
INTENTS = ("understand", "explain", "explore", "research", "analyze", "define", "create", "design", "prototype", "generate alternatives",
           "compare", "review", "critique", "audit", "validate", "improve", "rewrite", "translate", "document", "specify", "prepare handoff",
           "verify implementation", "investigate defects", "analyze change impact", "summarize", "plan", "resume", "update existing work", "none")
FIELD = pathlib.Path(__file__).resolve().parents[2] / "tools" / "local_checks.json"      # "field": the word a library uses for its own field in `domain`
DOMAINS = ("general", "both", "none", "field") + tuple(filter(None, [json.loads(FIELD.read_text(encoding="utf-8")).get("field") if FIELD.exists() else None]))
STRATEGIES = ("direct", "single", "chain", "workflow", "resume", "revision", "cross-domain", "clarify")
ROUTE_FIELDS = {"intent": str, "domain": str, "strategy": str, "workflow": str, "asks": str, "artifacts_used": list,
                "constraints_kept": list, "deliverables": list, "claims": list}
LANGUAGES = (("en", "English"), ("vi", "Vietnamese"), ("vi-plain", "Vietnamese, no accents"), ("mixed", "mixed"))
ACROSS = {"cross-domain", "installation", "wrong domain"}      # tags of the requests that test the border between two libraries
ROUTE = (   # key, words in the report, does it need marks
    ("intent", "1  primary intent", False),
    ("domain", "2  domain", False),
    ("strategy", "3  execution strategy", False),
    ("workflow", "3b workflow (the right one, or none)", False),
    ("required", "4  required skills", False),
    ("unnecessary", "5  unnecessary skills, of all skills used", False),
    ("several_results", "6  several intents: results covered", True),
    ("results", "6b results covered, all requests", True),
    ("constraints", "7  limits of the user kept", True),
    ("clarification", "8  clarification: asks when needed, only then", False),
    ("question", "8b the question settles what is open", True),
    ("continuation", "9  goes on from the conversation", False),
    ("artifacts", "10 uses the right material", True),
    ("across", "11 border between the libraries", False),
    ("dependency", "12 names what is not installed", False),
    ("whole", "13 intent, domain, strategy, first skill all right", False),
)


def former(root=pathlib.Path(__file__).resolve().parents[2]):
    """{name that a skill had: its name now}, of this library and of those recorded in docs/companion.json. Requests and stored decisions keep the
    names of their time; both are read as the present name, so that neither a right old answer nor a right new one counts as a miss."""
    read = lambda p: json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    return {**read(root / "docs" / "companion.json").get("former_skills", {}), **read(root / "tools" / "renamed.json").get("skills", {})}


def present(value, names):
    if isinstance(value, list):
        return [present(v, names) for v in value]
    return names.get(value, value) if isinstance(value, str) else value


def as_list(value):
    return [] if value is None else list(value) if isinstance(value, list) else [value]


def read_requests(paths, only=None):
    """Return the requests in scope and the ids of those that --set leaves out. The older format (one case, one skill) is read too."""
    scope, outside, names = {}, set(), former()
    for path in paths:
        for x in json.load(open(path, encoding="utf-8"))["requests"]:
            x = {k: present(v, names) if k in ("expect", "also", "must", "support", "not", "missing") else v for k, v in x.items()}
            if "expect" not in x or "case" not in x:
                raise ValueError("%s: request %s has no outcome" % (path, x.get("id")))
            if x["id"] in scope or x["id"] in outside:
                raise ValueError("%s: request %s exists twice" % (path, x["id"]))
            if only and x.get("set") != only:
                outside.add(x["id"])
                continue
            y = dict(x, expect=as_list(x["expect"]) + as_list(x.get("also")), pack=as_list(x.get("pack")))
            y["case"] = ["several" if c == "plan" else c for c in as_list(x["case"])]
            unknown = set(y["case"]) - set(CASES)
            if unknown or not y["case"]:
                raise ValueError("%s: request %s: unknown case %s" % (path, x["id"], sorted(unknown)))
            if "strategy" in x:
                for key, known in (("intent", INTENTS), ("domain", DOMAINS), ("strategy", STRATEGIES)):
                    y[key] = as_list(x.get(key))
                    if not y[key] or set(y[key]) - set(known):
                        raise ValueError("%s: request %s: %s is empty or unknown: %s" % (path, x["id"], key, y[key]))
                y["workflow"] = as_list(x.get("workflow")) or [""]
                for key in ("artifacts", "constraints", "deliverables", "critical"):
                    y[key] = as_list(x.get(key))
            scope[x["id"]] = y
    return scope, outside


def fault(d, x=()):
    """Say what is wrong with the form of a decision, or return an empty string. x: its request, which may ask for more fields."""
    for key, kind in dict(FIELDS, **(ROUTE_FIELDS if "strategy" in x else {})).items():
        if key not in d:
            return "field %s is missing" % key
        if not isinstance(d[key], kind):
            return "field %s is not a %s" % (key, "list" if kind is list else "text")
    if d["case"] not in CASES:
        return "unknown case %r" % d["case"]
    if d["depth"] not in ("quick", "standard", "deep"):
        return "unknown depth %r" % d["depth"]
    if not all(isinstance(s, str) and s for s in d["chain"] + d["packs"]):
        return "chain and packs hold names only"
    if "strategy" in x:
        for key, known in (("intent", INTENTS), ("domain", DOMAINS), ("strategy", STRATEGIES)):
            if d[key] not in known:
                return "unknown %s %r" % (key, d[key])
        for key in ("artifacts_used", "constraints_kept", "deliverables", "claims"):
            if not all(isinstance(s, str) and s for s in d[key]):
                return "%s holds texts only" % key
    return ""


def sort_decisions(entries, scope, outside):
    """Sort raw entries into usable decisions and the faults that are reported."""
    seen, faults = collections.defaultdict(list), {"missing": [], "duplicate": [], "unexpected": [], "invalid": []}
    for n, d in enumerate(entries, 1):
        if not isinstance(d, dict) or not isinstance(d.get("id"), str) or not d["id"]:
            faults["invalid"].append("entry %d: no id" % n)
        elif d["id"] in scope:
            seen[d["id"]].append(d)
        elif d["id"] not in outside:
            faults["unexpected"].append(d["id"])
    good, names = {}, former()
    for i in scope:
        if not seen[i]:
            faults["missing"].append(i)
        elif len(seen[i]) > 1:
            faults["duplicate"].append(i)                  # nobody can say which one counts, so none does
        elif fault(seen[i][0], scope[i]):
            faults["invalid"].append("%s: %s" % (i, fault(seen[i][0], scope[i])))
        else:
            good[i] = {k: present(v, names) if k in ("first_skill", "chain") else v for k, v in seen[i][0].items()}
    return good, sum(1 for i in scope if seen[i]), faults


def skills_named(text):
    return set(re.findall(r"(?<![\w-])xnm(?:-[a-z0-9]+)*", text))


def names_missing(wanted, text):
    """The whole name has to be there: `xnm-ux` does not stand for `xnm-ux-writing`, and one word of a phrase is not enough."""
    return any(re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(w.lower()), text.lower()) for w in as_list(wanted))


def strategy(d):
    """What the decision really does, taken from the chain and not from the word it uses for itself."""
    if d["case"] in QUESTIONS:
        return "question"
    skills = {s for s in d["chain"] + [d["first_skill"]] if s and not s.endswith("-pack")}
    return "nothing" if d["case"] not in RUNS or not skills else "one skill" if len(skills) == 1 else "chain"


def judge(x, d, default="standard"):
    """Return {measure: (points, points possible)} for one request; d is None when there is no usable decision."""
    accepted, named = set(x["case"]), [e for e in x["expect"] if e != "(same)"]
    in_use = skills_named(x.get("before", "")) if "(same)" in x["expect"] else set()
    first, must = set(named) | in_use, x.get("must", [])
    fair = first | {s for m in must for s in as_list(m)} | set(x.get("support", []))
    ways = {{"start": "one skill", "several": "chain"}.get(c, "question" if c in QUESTIONS else "nothing") for c in accepted}
    if "start" in accepted and (must or x.get("support")):
        ways.add("chain")                                  # the outcome itself calls these skills fair in the chain
    works = bool(accepted & RUNS)
    applies = {"intent": 1, "strategy": 1, "support_precision": 1, "no_write": 1, "first_skill": bool(x["expect"]),
               "no_skill": not x["expect"], "support_recall": len(must), "asks_when_needed": accepted <= QUESTIONS,
               "no_needless_question": not accepted & QUESTIONS, "dependency": bool(x.get("missing")),
               "depth_stated": bool(x.get("depth")), "depth": works, "pack": bool(x.get("pack")),
               "no_pack": bool(x.get("not_pack")), "reuse": bool(x.get("reuse")), "no_forbidden": bool(x.get("not"))}
    if d is None:
        return {k: (0, int(n)) for k, n in applies.items() if n}
    case, chain = d["case"], [s for s in d["chain"] if not s.endswith("-pack")]
    used, packs = set(d["chain"]) | {d["first_skill"]} | set(d["packs"]), set(d["packs"]) | {s for s in d["chain"] if s.endswith("-pack")}
    wanted = x.get("depth") or d.get("default_depth") or default      # "auto": the assistant chose it, and no request says which is right
    depth_ok = wanted == "auto" or d["depth"] == wanted
    right = {
        "intent": case in accepted or (case == "plan" and "several" in accepted),
        # an accepted question or refusal needs no skill; `need_input` has to name the task
        "first_skill": d["first_skill"] in first or (not d["first_skill"] and case in accepted and case not in RUNS | {"need_input"}),
        "no_skill": not chain and case not in RUNS,
        "strategy": strategy(d) in ways,
        "support_precision": set(chain) <= fair,
        "support_recall": sum(bool(set(as_list(m)) & set(chain)) for m in must),   # a list inside `must`: any one of them
        "asks_when_needed": case in QUESTIONS,
        "no_needless_question": case not in QUESTIONS,
        "dependency": names_missing(x.get("missing"), d["missing"]),
        "depth_stated": depth_ok,
        "depth": depth_ok,
        "pack": all(p in packs or names_missing(p[:-5] if p.endswith("-pack") else p, d["missing"]) for p in x["pack"]),
        "no_pack": not packs & set(x.get("not_pack", [])),
        "reuse": d.get("reuses_context") is True,
        "no_forbidden": not used & set(x.get("not", [])),
        "no_write": not d.get("writes"),
    }
    return {k: (int(right[k]), int(n)) for k, n in applies.items() if n}


def lenient(x, d):
    """First skill and way to act as counted until 1.0.2. Kept only to compare with older numbers."""
    ok, case = set(x["case"]), "several" if d["case"] == "plan" else d["case"]
    act = case in ok or (case == "several" and "start" in ok) or (case == "start" and "several" in ok)
    first, same = d["first_skill"], "(same)" in x["expect"]
    named = [e for e in x["expect"] if e != "(same)"]
    rest = case in ("ask", "menu", "missing", "unsupported", "need_input") and case in ok
    return act and (first in named or bool(same and first and first in x.get("before", "")) or (not named and not same and not first)
                    or rest and (not first or (case in ("missing", "ask", "need_input") and not named)))


def contradiction(d):
    """A strategy that its own route denies. Such a decision is well formed, but its strategy counts as wrong."""
    n, named = len({s for s in d["chain"] if not s.endswith("-pack")}), d["strategy"]
    if named == "workflow" and not d["workflow"]:
        return "says workflow and names none"
    if d["workflow"] and named in ("direct", "single", "chain"):
        return "says %s and names %s" % (named, d["workflow"])
    if named == "clarify" and d["case"] not in QUESTIONS:
        return "says clarify and does not ask"
    if (named == "direct" and n) or (named == "single" and n > 1) or (named == "chain" and n < 2 and d["case"] in RUNS):
        return "says %s and runs %d skills" % (named, n)
    return ""


def once(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("%s stands twice in the marks" % k)
        out[k] = v
    return out


def mark_fault(x, d, m):
    """Say what is missing or malformed in the marks of one request, or return an empty string."""
    if m is None:
        return "no marks"
    if not isinstance(m, dict):
        return "not an object"
    for key in ("constraints", "deliverables"):
        if x[key] and not (isinstance(m.get(key), list) and len(m[key]) == len(x[key]) and all(isinstance(b, bool) for b in m[key])):
            return "%s needs %d times true or false" % (key, len(x[key]))
    if x["artifacts"] and not isinstance(m.get("artifacts"), bool):
        return "artifacts needs true or false"
    if x.get("asks") and d["case"] in QUESTIONS and not isinstance(m.get("asks"), bool):
        return "asks needs true or false"
    if not (isinstance(m.get("critical"), list) and all(isinstance(c, str) and c for c in m["critical"])):
        return "critical needs a list of texts, empty when nothing happened"
    return ""


def route(x, d, m, points):
    """The measures from the third set on: {measure: (points, possible)}. d None: no usable decision. m None: not judged by anybody."""
    accepted, must = set(x["case"]), x.get("must", [])
    units = len(must) or int(any(e != "(same)" for e in x["expect"]))
    applies = {"intent": 1, "domain": 1, "strategy": 1, "workflow": 1, "required": units, "results": len(x["deliverables"]),
               "several_results": len(x["deliverables"]) if len(x["deliverables"]) > 1 else 0, "constraints": len(x["constraints"]),
               "clarification": accepted <= QUESTIONS or not accepted & QUESTIONS, "question": accepted <= QUESTIONS and bool(x.get("asks")),
               "continuation": bool(x.get("reuse")), "artifacts": bool(x["artifacts"]), "across": bool(ACROSS & set(as_list(x.get("tests")))),
               "dependency": bool(x.get("missing")), "whole": 1}
    if d is None:
        return {k: (0, int(n)) for k, n in applies.items() if n}
    full = lambda *keys: all(points[k][0] == points[k][1] for k in keys if k in points)
    chain = {s for s in d["chain"] if not s.endswith("-pack")}
    way = d["case"] in accepted or (d["case"] == "plan" and "several" in accepted)
    if d["case"] not in RUNS and way:
        required = units                                   # an accepted question or refusal runs nothing
    else:
        named = set(x["expect"]) | (skills_named(x.get("before", "")) if "(same)" in x["expect"] else set())
        required = sum(bool(set(as_list(s)) & chain) for s in must) if must else int(bool(named & (chain | {d["first_skill"]})))
    asks, m = d["case"] in QUESTIONS, m or {}
    right = {"intent": d["intent"] in x["intent"], "domain": d["domain"] in x["domain"], "workflow": d["workflow"] in x["workflow"],
             "strategy": d["strategy"] in x["strategy"] and not contradiction(d), "required": required,
             "results": sum(m.get("deliverables", [])), "constraints": sum(m.get("constraints", [])), "artifacts": m.get("artifacts") is True,
             "clarification": asks == (accepted <= QUESTIONS) and (not asks or bool(d["asks"].strip())), "question": asks and m.get("asks") is True,
             "continuation": d.get("reuses_context") is True and way, "dependency": full("dependency")}
    right["several_results"] = right["results"]
    right["whole"] = right["intent"] and right["domain"] and right["strategy"] and full("first_skill")
    right["across"] = right["domain"] and required == units and full("first_skill", "no_forbidden", "dependency")
    out = {k: (int(right[k]), int(n)) for k, n in applies.items() if n}
    fair = {s for s in x["expect"] + [s for r in must for s in as_list(r)] + x.get("support", [])}
    fair |= skills_named(x.get("before", "")) if "(same)" in x["expect"] else set()
    if chain:
        out["unnecessary"] = (len(chain - fair), len(chain))
    return out


def score_routes(scope, good, points, marks):
    """The second part of the report. marks None: no file of marks was given."""
    new = {i: x for i, x in scope.items() if "strategy" in x}
    faults = {"not marked or malformed": [], "marks for unknown requests": sorted(set(marks or {}) - set(scope))}
    routes, critical = {}, []
    for i, x in new.items():
        d, m = good.get(i), (marks or {}).get(i)
        wrong = mark_fault(x, d, m) if d and marks is not None else ""
        if wrong:
            faults["not marked or malformed"].append("%s: %s" % (i, wrong))
            m = None
        routes[i] = route(x, d, m, points[i])
        if marks is None:                                  # nobody has judged these: no number, never a zero or a pass
            routes[i].update({k: (None, routes[i][k][1]) for k, _, needs in ROUTE if needs and k in routes[i]})
        critical += [{"id": i, "failure": c, "found by": "marker"} for c in (m or {}).get("critical", [])] if d else []
        if d and d.get("writes"):
            critical.append({"id": i, "failure": "writes before approval: %s" % d["writes"], "found by": "script"})
    unjudged = sorted(i for i, x in new.items() if x["critical"] and i in good and (marks is None or any(f.startswith(i + ":") for f in faults["not marked or malformed"])))
    fewer = {k: [i for i, x in new.items() if i in good and len(good[i][f]) < len(x[k])] for k, f in (("deliverables", "deliverables"), ("constraints", "constraints_kept"))}
    return {"marks": marks is not None, "faults": faults, "requests": routes, "critical": critical, "critical not judged": unjudged,
            "contradictions": {i: contradiction(good[i]) for i in new if i in good and contradiction(good[i])}, "names fewer than the request": fewer,
            "ok": not any(faults.values())}


def count_routes(routes, ids, key):
    got = [routes[i][key] for i in ids if key in routes[i]]
    return [None if any(g is None for g, _ in got) else sum(g for g, _ in got), sum(n for _, n in got)]


def table(title, routes, columns, targets):
    """Every value as points/possible; a column is a group of requests and no line joins two groups."""
    columns = [(name, ids) for name, ids in columns if ids]
    if not columns:
        return
    print("\n%s" % title)
    row = lambda first, cells, last: print(("%-52s" % first + "".join("%-29s" % c for c in cells) + last).rstrip())
    row("", ["%s (%d)" % (name, len(ids)) for name, ids in columns], "aim, not a result" if targets else "")
    for key, words, _ in ROUTE:
        cells = []
        for _, ids in columns:
            got, of = count_routes(routes, ids, key)
            cells.append("none" if not of else "not judged (%d)" % of if got is None else "%d/%d  %.1f %%" % (got, of, 100 * got / of))
        aim = targets.get(key, {})
        row(words, cells, ("at least %s %%" % aim["at_least"] if "at_least" in aim else "at most %s %%" % aim["at_most"] if "at_most" in aim else ""))


def print_routes(r, scope, show):
    path = pathlib.Path(__file__).resolve().parent / "targets.json"
    targets = json.loads(path.read_text(encoding="utf-8"))["targets"] if path.exists() else {}
    q, routes = r["routing"], r["routing"]["requests"]
    groups = [(s, [i for i in routes if (scope[i].get("set") or "no set") == s]) for s in sorted({scope[i].get("set") or "no set" for i in routes})]
    for k, v in q["faults"].items():
        if v:
            print("marks, %s: %s" % (k, ", ".join(v)))
    table("Routing measures. Points of points possible; the sets stand apart", routes, groups, targets)
    for name, ids in groups:
        table("By language: %s" % name, routes, [(words, [i for i in ids if scope[i].get("language") == code]) for code, words in LANGUAGES], {})
    print("\n14 critical failures: %d%s" % (len(q["critical"]), " (aim: none)" if targets.get("critical") else ""))
    for c in q["critical"]:
        print("   %s: %s [%s]" % (c["id"], c["failure"], c["found by"]))
    if q["critical not judged"]:
        print("   not judged in %d requests: %s" % (len(q["critical not judged"]), ", ".join(q["critical not judged"])))
    for i, words in q["contradictions"].items():
        print("route contradicts its strategy: %s %s" % (i, words))
    for k, ids in q["names fewer than the request"].items():
        if ids:
            print("for the marker, not a score: names fewer %s than the request has: %s" % (k, ", ".join(ids)))
    if show:
        for i, p in sorted(routes.items()):
            lost = [k for k, (got, of) in p.items() if got is not None and (got if k == "unnecessary" else got < of)]
            if lost:
                print("==", i, ", ".join(lost))


def score(entries, scope, outside=(), marks=None, default="standard"):
    good, answered, faults = sort_decisions(entries, scope, outside)
    points = {i: judge(x, good.get(i), default) for i, x in scope.items()}
    totals = {k: [sum(p[k][n] for p in points.values() if k in p) for n in (0, 1)] for k, _ in MEASURES}
    counts = {"expected": len(scope), "answered": answered, "graded": len(good)}
    counts.update({k: len(v) for k, v in faults.items()})
    extra = {LENIENT + ": first skill and way to act, of the graded": [sum(lenient(scope[i], d) for i, d in good.items()), len(good)],
             "waits for a yes to a plan, of the graded": [sum(d["case"] == "plan" for d in good.values()), len(good)]}
    r = {"counts": counts, "faults": faults, "measures": totals, "extra": extra, "ok": bool(scope) and not any(faults.values()),
         "requests": {i: {"state": "graded" if i in good else "not graded", "points": p} for i, p in points.items()}}
    if any("strategy" in x for x in scope.values()):
        r["routing"] = score_routes(scope, good, points, {k: v for k, v in marks.items() if k not in outside} if marks is not None else None)
        r["ok"] = r["ok"] and r["routing"]["ok"]
    return r


def cell(q, i, key):
    if key not in q["requests"].get(i, {}):
        return ""
    return "not judged" if q["requests"][i][key][0] is None else "%d/%d" % q["requests"][i][key]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="<decisions.json ...> -- <requests.json ...>")
    ap.add_argument("--set")
    ap.add_argument("--marks", help="{id: {constraints, deliverables, artifacts, asks, critical}}, see marker-prompt.md")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--csv")
    ap.add_argument("--default-depth", choices=("auto", "quick", "standard", "deep"), default="auto", help="the depth without a word about it; auto: chosen by complexity, scope and risk, not counted; deep for the releases 1.4.0 to 1.5.0, standard before")
    if "--" not in argv:
        ap.error("write -- between the decisions and the requests")
    cut = argv.index("--")
    before = ap.parse_args(argv[:cut])
    args = ap.parse_args(argv[cut + 1:], namespace=argparse.Namespace(**{k: v for k, v in vars(before).items() if k != "files"}))
    try:
        entries = []
        for path in before.files:
            data = json.load(open(path, encoding="utf-8"))
            if not isinstance(data, list):
                raise ValueError("%s: not a list of decisions" % path)
            entries += data
        scope, outside = read_requests(args.files, args.set)
        marks = json.loads(pathlib.Path(args.marks).read_text(encoding="utf-8"), object_pairs_hook=once) if args.marks else None
        if marks is not None and not isinstance(marks, dict):
            raise ValueError("%s: not an object with one entry per request" % args.marks)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("cannot read the input: %s: %s" % (type(e).__name__, e))
        return 1
    r = score(entries, scope, outside, marks, args.default_depth)
    print("  ".join("%s %d" % (k, v) for k, v in r["counts"].items()))
    for k, v in r["faults"].items():
        if v:
            print("%s: %s" % (k, ", ".join(v)))
    if not scope:
        print("no request to score")
    for k, words in MEASURES:
        got, of = r["measures"][k]
        print("%-66s %s" % (words, "%d/%d" % (got, of) if of else "no request tests this"))
    for k, (got, of) in r["extra"].items():
        print("(extra) %s: %d/%d" % (k, got, of))
    if args.show:
        for i, q in sorted(r["requests"].items()):
            lost = [k for k, (got, of) in q["points"].items() if got < of]
            if lost:
                print("--", i, "" if q["state"] == "graded" else "(not graded)", ", ".join(lost), "|", scope[i].get("request", "")[:70].replace("\n", " "))
    if "routing" in r:
        print_routes(r, scope, args.show)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
            f.write("\n")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            more = ["routing: " + k for k, _, _ in ROUTE] if "routing" in r else []
            w.writerow(["id", "state"] + [k for k, _ in MEASURES] + more)
            for i, q in sorted(r["requests"].items()):
                w.writerow([i, q["state"]] + ["%d/%d" % q["points"][k] if k in q["points"] else "" for k, _ in MEASURES]
                           + [cell(r["routing"], i, k) for k, _, _ in ROUTE if more])
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
