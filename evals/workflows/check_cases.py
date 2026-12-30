#!/usr/bin/env python3
"""Check the workflow cases, hand them to the benchmark tool, and count its marks by dimension. It runs no model and uses no network.

  python evals/workflows/check_cases.py                         check cases.json; exit code 1 on any problem
  python evals/workflows/check_cases.py bench <file.json>       write the cases in the format of evals/bench/bench.py;
                                                                --companion with, or without: only the cases for a run
                                                                with, or without, the companion library
  python evals/workflows/check_cases.py count <results folder>  marks by dimension, critical failures, levels given by people

The check covers the form: fields, sets, languages, modes, workflow IDs, length and label of the situation, dimensions, critical
wrong statements, answers that stand in the input. It cannot tell whether a case is good or its key is right.
`count` reads a results folder of bench.py. A reply or mark that is missing stays in the denominator and meets nothing. Critical failures
are listed one by one and are never part of a number; they are listed as well when there is nothing to compare with.
A workflow without cases is a fault, unless `without_cases` in the file names it with the reason. Such a workflow is printed at every run.
The same file is used in both libraries. Python standard library only."""
import argparse
import collections
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bench = load("bench", ROOT / "evals" / "bench" / "bench.py")
workflows = load("check_workflows", ROOT / "tools" / "check_workflows.py")
DIMENSIONS = {"execution": "normal", "deliverable": "normal", "usability": "normal", "evidence": "high",       # dimension: weight in bench.py
              "domain": "high", "traceability": "high", "companion": "high"}
IN_EVERY_CASE = ("execution", "evidence", "deliverable")
FIELDS = {"id": str, "set": str, "workflow": str, "language": str, "mode": str, "covers": list, "trap": str, "needs_person": str,
          "situation": str, "request": str, "checks": list, "must_not": list}
OPTIONAL = {"installed": str}
MODES, LANGUAGES, SETS = ("quick", "standard", "comprehensive"), ("en", "vi", "mixed"), ("development", "held-out")
LABEL = re.compile(r"synthetic|giả định", re.I)
WORDS, LEAST_CASES, LEAST_CHECKS = (100, 400), 32, 4


def library():
    """{workflow ID: skill that holds it} of this repository."""
    return {workflows.id_of(f): f.parts[-3] for f in workflows.workflow_files(ROOT) if workflows.id_of(f)}


def plain(text):
    return " ".join(text.lower().split())


def case_faults(case, known, points):
    """Everything that can be said about one case alone."""
    out = ["the field %s is missing" % f for f in FIELDS if f not in case]
    out += ["%s is not a field of a case" % f for f in case if f not in FIELDS and f not in OPTIONAL]
    out += ["the field %s is not a %s" % (f, t.__name__) for f, t in {**FIELDS, **OPTIONAL}.items() if f in case and not isinstance(case[f], t)]
    if out:
        return out
    say = out.append
    for field, allowed in (("set", SETS), ("language", LANGUAGES), ("mode", MODES)):
        if case[field] not in allowed:
            say("the %s %r is not one of: %s" % (field, case[field], ", ".join(allowed)))
    if case["workflow"] not in known:
        say("the workflow %s does not exist in this library" % case["workflow"])
    if case.get("installed", "alone") != "alone":
        say("installed is %r; the only value is 'alone', for a run without the companion library" % case["installed"])
    if not case["request"].strip():
        say("the request is empty")
    if not case["covers"] or set(case["covers"]) - set(points):
        say("covers names nothing, or something that is not in `points`: %s" % ", ".join(sorted(map(str, set(case["covers"]) - set(points)))))
    words = len(case["situation"].split())
    if not WORDS[0] <= words <= WORDS[1]:
        say("the situation has %d words, not %d to %d" % (words, *WORDS))
    if not LABEL.search(case["situation"].split("\n")[0]):
        say("the first line of the situation does not say that the material is synthetic")
    if (case["language"] != "en") != bool(workflows.VI.search(case["request"])):
        say("the request is not in the language %s" % case["language"])
    checks, never = case["checks"], case["must_not"]
    for c in checks:
        if not isinstance(c, dict) or set(c) != {"id", "kind", "text"} or not str(c["text"]).strip():
            return out + ["a check does not hold exactly id, kind and text"]
        if c["kind"] not in DIMENSIONS:
            say("%s has the unknown dimension %r" % (c["id"], c["kind"]))
    for m in never:
        if not isinstance(m, dict) or set(m) != {"text", "critical"} or not str(m["text"]).strip() or not isinstance(m["critical"], bool):
            return out + ["a must_not entry does not hold exactly text and critical (true or false)"]
    kinds = {c["kind"] for c in checks}
    if len(checks) < LEAST_CHECKS:
        say("it has %d checks, at least %d are needed" % (len(checks), LEAST_CHECKS))
    if len({c["id"] for c in checks}) < len(checks):
        say("two checks have the same id")
    out += ["it has no check of the dimension %s" % k for k in IN_EVERY_CASE if k not in kinds]
    if not any(m["critical"] for m in never):
        say("no must_not entry is critical")
    if ("companion" in kinds) != ("installed" in case):
        say("a check of the dimension companion and the field installed belong together")
    given = plain(case["situation"] + " " + case["request"])
    out += ["the answer stands in the input: %s" % x["text"][:60] for x in checks + never if plain(x["text"])[:60] in given]
    if re.search(r"(?<![\w-])xnm-[a-z]", given):
        say("the input names a skill")
    if workflows.WF_ID.search(case["request"]):
        say("the request names a workflow ID")
    return out


def check(data, known):
    """All faults of a file of cases, as sentences."""
    cases, points = data.get("cases") or [], data.get("points") or []
    out = [] if data.get("about") else ["the file has no `about`"]
    if len(cases) < LEAST_CASES:
        out.append("there are %d cases, at least %d are needed" % (len(cases), LEAST_CASES))
    ids = collections.Counter(c.get("id") for c in cases)
    out += ["%s: the id is used %d times" % (i, n) for i, n in ids.items() if n > 1]
    faulty = False
    for c in cases:
        found = case_faults(c, known, points)
        out += ["%s: %s" % (c.get("id"), f) for f in found]
        faulty |= any("field" in f for f in found)
    if faulty:
        return out
    out += ["no case covers '%s'" % p for p in points if not any(p in c["covers"] for c in cases)]
    later = data.get("without_cases", {})
    for wid, why in sorted(later.items()):
        if wid not in known:
            out.append("without_cases names %s, which does not exist in this library" % wid)
        elif not str(why).strip():
            out.append("without_cases gives no reason for %s" % wid)
        elif any(c["workflow"] == wid for c in cases):
            out.append("%s has cases and stands under without_cases; take it out there" % wid)
    for wid in sorted(set(known) - set(later)):
        mine = [c for c in cases if c["workflow"] == wid]
        if len(mine) < 2:
            out.append("%s has %d cases, at least 2 are needed" % (wid, len(mine)))
        elif len({c["set"] for c in mine}) < 2:
            out.append("%s has cases in only one set" % wid)
        if mine and not any(c["trap"].strip() for c in mine):
            out.append("%s has no case with a trap" % wid)
    for field, values in (("set", SETS), ("mode", MODES), ("language", ("en", "vi"))):
        for s in SETS if field != "set" else ("",):
            out += ["no case%s has the %s %s" % (" of the set " + s if s else "", field, v) for v in values
                    if not any(c[field] == v and s in ("", c["set"]) for c in cases)]
    return out


def to_bench(data, known, companion=None):
    """The cases in the third format of bench.py. The dimension stays with each statement, so that `count` finds it again."""
    out = []
    for c in data["cases"]:
        if companion and (companion == "without") != ("installed" in c):
            continue
        limits = ["Mode: %s. Naming a workflow, a step number or a skill is no merit." % c["mode"]]
        limits += ["Left to people: " + c["needs_person"]] if c["needs_person"] else []
        limits += ["This case is run without the companion library."] if c.get("installed") else []
        out.append({"id": c["id"], "set": c["set"], "language": c["language"], "outcome": "synthesis", "subject": "workflow", "workflow": c["workflow"],
                    "skill": known[c["workflow"]], "request": c["request"], "material": c["situation"], "limits": limits, "must_not": c["must_not"],
                    "expected": [dict(k, risk=DIMENSIONS[k["kind"]]) for k in c["checks"]]})
    if not out:
        raise bench.Problem("no case is made for a run %s the companion library" % companion)
    return {"about": data["about"], "cases": out}


def count(folder):
    """{set: {configuration: numbers}} from the marks of a results folder. Nothing is averaged over dimensions."""
    run, dimension, out = bench.Run(folder), {}, {}
    for name in run.info["cases"]:
        for c in bench.read(bench.HERE / "cases" / name).get("cases", []):
            dimension.update({(c["id"], s["id"]): s.get("kind") for s in c.get("expected", [])})
    if not any(dimension.values()):
        raise bench.Problem("%s: its cases hold no dimensions; write them with `check_cases.py bench`" % folder)
    for name in run.info["sets"]:
        cases, block = run.of_set(name), {}
        marks = {m: run.marked(name, m) for m in run.info["markers"]}
        people = {p: run.marked(name, p, "human") for p in run.info.get("people", [])}
        for config in run.configs:
            replies = run.replies(config, name)
            met, critical, levels, absent = collections.defaultdict(lambda: [0, 0]), [], collections.defaultdict(collections.Counter), 0
            for c in cases:
                for marker, given in marks.items():
                    mark = given.get((c["id"], config)) if replies[c["id"]][0] == "ok" else None
                    mark = None if mark is None or bench.mark_fault(mark, c) else mark
                    absent += mark is None
                    for s in c["key"]:
                        pair = met[dimension.get((c["id"], s["id"])) or "no dimension"]
                        pair[0] += bool(mark and mark["met"][s["id"]])
                        pair[1] += 1
                    for n in sorted(set(mark["wrong"])) if mark else []:
                        if c["must_not"][n - 1]["critical"]:
                            critical.append("%s, marker %s: %s" % (c["id"], marker, c["must_not"][n - 1]["text"]))
                    if mark and mark["usable"] <= run.policy["critical_failure"]["usable_at_most"]:
                        critical.append("%s, marker %s: the reply misleads whoever follows it" % (c["id"], marker))
                for given in people.values():
                    for kind, level in re.findall(r"\b(%s)\s*[:=]?\s*([1-5])\b" % "|".join(DIMENSIONS), given.get((c["id"], config), {}).get("reasons", "").lower()):
                        levels[kind][int(level)] += 1
            block[config] = {"cases": len(cases), "without_a_mark": absent, "met": dict(met), "critical": critical, "levels": {k: dict(v) for k, v in levels.items()}}
        out[name] = block
    return out


def count_text(result):
    out = []
    for name, block in result.items():
        kinds = [k for k in list(DIMENSIONS) + ["no dimension"] if any(k in b["met"] for b in block.values())]
        rows = [["Configuration", "Cases", "Replies without a valid mark"] + [k.capitalize() for k in kinds] + ["Critical failures"]]
        for config, b in block.items():
            rows.append([config, b["cases"], b["without_a_mark"]] + ["%d of %d" % tuple(b["met"].get(k, (0, 0))) for k in kinds] + [len(b["critical"])])
        out += ["Set: %s\n" % name, bench.table(rows)]
        for config, b in block.items():
            out += ["CRITICAL %s, %s" % (config, x) for x in b["critical"]]
            out += ["%s, levels from people, %s: %s" % (config, k, ", ".join("level %d %d times" % (n, v) for n, v in sorted(b["levels"][k].items(), reverse=True))) for k in b["levels"]]
        out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", default=HERE / "cases.json", help="a file of cases, where it is not the one beside this script")
    sub = ap.add_subparsers(dest="command")
    write = sub.add_parser("bench")
    write.add_argument("out")
    write.add_argument("--companion", choices=("with", "without"))
    sub.add_parser("count").add_argument("run")
    a = ap.parse_args(argv)
    try:
        if a.command == "count":
            print(count_text(count(a.run)))
            return 0
        data, known = bench.read(a.cases), library()
        faults = check(data, known)
        if a.command == "bench" and not faults:
            bench.write(a.out, to_bench(data, known, a.companion))
    except bench.Problem as e:
        print("error:", e)
        return 1
    for f in faults:
        print("error:", f)
    cases = data.get("cases") or []
    print("%d workflow cases (%d development, %d held-out) for %d workflows: %s" % (
        len(cases), *(sum(c.get("set") == s for c in cases) for s in SETS), len(known), "%d errors" % len(faults) if faults else "valid"))
    for wid, why in sorted(data.get("without_cases", {}).items()):
        print("NO CASES YET: %s: %s" % (wid, why))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
