#!/usr/bin/env python3
"""Check the record of what stored replies missed: evals/workflows/regressions.json. It runs no model.

  python evals/workflows/check_regressions.py      exit code 1 on any problem

- every case and check of the record exists, and the stored marks of the named run still show exactly these misses, no fewer and no more
- the rule that stands against each miss is still in the skill: a rule code, a capability of references/missing.md, or the "If" of a branch
- a miss that has to do with something missing is covered by a new case in evals/fallback (checked there)
Whether a reply now follows the rule is another question. Only a new run with an assistant can answer it, and none is claimed here.
The same file is used in both libraries. Python standard library only."""
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FIELDS = {"case": str, "checks": dict, "missing": bool, "cause": str, "why": str, "stands": list}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


workflows = load("check_workflows", ROOT / "tools" / "check_workflows.py")


def misses_of(folder, configuration):
    """{case: {check: letters of the markers that did not mark it met}} from the marks and keys of a stored run."""
    out = {}
    read = lambda p: json.loads(p.read_text(encoding="utf-8"))
    for f in sorted((folder / "marks").glob("*.json")):
        key, marker = read(folder / "keys" / f.name), f.stem.rpartition("_")[2]
        for case, letters in read(f).items():
            mine = [l for l, c in key.get(case, {}).items() if c == configuration]
            for check, met in letters.get(mine[0], {}).get("met", {}).items() if mine else ():
                if met is not True:
                    out.setdefault(case, {}).setdefault(check, "")
                    out[case][check] += marker
    return out


def anchors(text):
    """What a rule can be called by: the first cell of any table row."""
    return {workflows.cells(line)[0].strip("`") for line in text.split("\n") if line.startswith("|")}


def check(record, cases, misses, texts):
    """All problems. cases: {ID: {check IDs}}; misses: as from misses_of; texts: {"skill/file": text}."""
    out, seen = [], set()
    if not record.get("misses"):
        return ["the record holds no misses"]
    for r in record["misses"]:
        who = r.get("case", "an entry without a case")
        bad = ["the field %s is missing or no %s" % (f, t.__name__) for f, t in FIELDS.items() if not isinstance(r.get(f), t)]
        if bad:
            out += ["%s: %s" % (who, b) for b in bad]
            continue
        if who in seen:
            out.append("%s: recorded twice" % who)
        seen.add(who)
        out += ["%s: the case or its check %s does not exist" % (who, c) for c in r["checks"] if c not in cases.get(who, ())]
        now = misses.get(who, {})
        if {c: "".join(sorted(m)) for c, m in r["checks"].items()} != {c: "".join(sorted(m)) for c, m in now.items()}:
            out.append("%s: the stored marks show %s, the record says %s" % (who, json.dumps(now, sort_keys=True), json.dumps(r["checks"], sort_keys=True)))
        if not r["stands"]:
            out.append("%s: no rule stands against it" % who)
        for s in r["stands"]:
            if s.get("file") not in texts:
                out.append("%s: %s does not exist" % (who, s.get("file")))
            elif s.get("rule") not in anchors(texts[s["file"]]):
                out.append("%s: '%s' is gone from %s" % (who, s.get("rule"), s["file"]))
    return out


def main():
    record = json.loads((HERE / "regressions.json").read_text(encoding="utf-8"))
    cases = {c["id"]: {k["id"] for k in c["checks"]} for c in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]}
    texts = {f.relative_to(f.parents[1] if f.name == "SKILL.md" else f.parents[2]).as_posix(): f.read_text(encoding="utf-8") for f in ROOT.glob("plugins/*/*/skills/*/**/*.md")
             if f.name == "SKILL.md" or f.parent.name == "references"}
    problems = check(record, cases, misses_of(ROOT / "evals" / "results" / record["run"], record["configuration"]), texts)
    for p in problems:
        print("FAIL", p)
    print("%d recorded misses, as in the stored run %s, and the rules against them: %s. No model was run." % (len(record.get("misses", [])), record["run"], "ALL PASSED" if not problems else "%d FAILURES" % len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
