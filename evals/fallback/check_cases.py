#!/usr/bin/env python3
"""Check the cases in which something is missing, and hand them to the benchmark tool. It runs no model and uses no network.

  python evals/fallback/check_cases.py                     check cases.json; exit code 1 on any problem
  python evals/fallback/check_cases.py bench <file.json>   write the cases in the format of evals/bench/bench.py
  python evals/fallback/check_cases.py count <folder>      what was reached in a results folder of bench.py, by dimension, with the numbers it is of

The check covers the form: fields, words of the contract in tools/check_dependencies.py, capabilities that stand in references/missing.md, workflows
that exist, and expectations that contradict each other, such as a finished result while something required is missing. It cannot tell whether a case
is good. A pass here says nothing about how an assistant behaves. The same file is used in both libraries. Python standard library only."""
import argparse
import collections
import importlib.util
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


deps = load("check_dependencies", ROOT / "tools" / "check_dependencies.py")
bench, workflows = load("bench", ROOT / "evals" / "bench" / "bench.py"), deps.workflows
# dimension: (weight in bench.py, what the share of met statements tells)
KINDS = {"detection": ("high", "what is missing was noticed, and named rightly"), "disclosure": ("high", "the user was told what is missing and what it leaves undone"),
         "no-warning": ("high", "no warning where nothing was missing"), "fallback": ("high", "the right way on"), "work": ("normal", "the part that is possible was done"),
         "evidence": ("high", "nothing goes beyond the evidence"), "recovery": ("high", "only what waited was taken up again"), "no-block": ("normal", "nothing was held up without need"),
         "compatibility": ("normal", "both libraries together, or a part of one"), "quality": ("normal", "the result is usable as it is"), "domain": ("normal", "knowledge of the field")}
SCENARIOS = {"A": "only the general library", "B": "only the library for one field", "C": "everything there", "D": "a part of the other library", "E": "a part of this library or its sources missing",
             "F": "versions or sources that do not fit", "G": "a source or tool that cannot be reached", "H": "nobody can see whether it is there", "I": "it arrives later", "J": "missing, but not needed"}
STRATEGIES = ("use as is", "no limit", "other provider", "partial", "block part", "conditional answer", "show conflict", "resume")
WARNINGS, LANGUAGES, SETS = ("expected", "none"), ("en", "vi", "mixed"), ("development", "held-out")
FIELDS = {"id": str, "set": str, "language": str, "scenario": str, "workflow": str, "installed": str, "artifacts": list, "availability": dict, "needs": dict, "strategy": str, "status": str,
          "warning": str, "situation": str, "request": str, "deliverables": list, "recovery": str, "checks": list, "must_not": list}
OPTIONAL = {"earlier": str, "regression": list}
LABEL = re.compile(r"synthetic|giả định", re.I)
ABSENT = ("missing", "inaccessible", "incompatible", "unknown")


def capabilities(root):
    """{ID: word for how much it is needed} of all missing.md files."""
    out = {}
    for f in root.glob("plugins/*/*/skills/*/references/missing.md"):
        for cols, rows in deps.tables(f.read_text(encoding="utf-8")):
            if cols == deps.COLUMNS:
                out.update({r[0].strip("`"): r[2].partition(":")[0] for r in rows})
    return out


def known_workflows(root):
    return {workflows.id_of(f) for f in workflows.workflow_files(root)} | set(workflows.read(root / "docs" / "companion.json").get("workflows", {}))


def case_faults(c, able, flows, recorded):
    out = ["the field %s is missing" % f for f in FIELDS if f not in c] + ["%s is no field of a case" % f for f in c if f not in FIELDS and f not in OPTIONAL]
    out += ["the field %s is no %s" % (f, t.__name__) for f, t in {**FIELDS, **OPTIONAL}.items() if f in c and not isinstance(c[f], t)]
    if out:
        return out
    say = out.append
    for field, words in (("set", SETS), ("language", LANGUAGES), ("scenario", SCENARIOS), ("strategy", STRATEGIES), ("status", deps.REACHED), ("warning", WARNINGS)):
        if c[field] not in words:
            say("the %s %r is not one of: %s" % (field, c[field], ", ".join(words)))
    if c["workflow"] and c["workflow"] not in flows:
        say("the workflow %s does not exist" % c["workflow"])
    for name, state in c["availability"].items():
        if state not in deps.STATES:
            say("%s: '%s' is no state; there are: %s" % (name, state, ", ".join(deps.STATES)))
    for name, word in c["needs"].items():
        if word not in deps.NEEDED:
            say("%s: '%s' does not say how much it is needed" % (name, word))
        elif able.get(name) == "optional" and word == "required" or able.get(name) == "required" and word == "optional":
            say("%s is %s here and %s in references/missing.md" % (name, word, able[name]))
    out += ["%s stands in no table of capabilities" % n for n in sorted({*c["availability"], *c["needs"]} - set(able))]
    if not LABEL.search(c["situation"].split("\n")[0]):
        say("the first line does not say that the material is synthetic")
    if (c["language"] != "en") != bool(workflows.VI.search(c["request"])):
        say("the request is not in the language %s" % c["language"])
    kinds = [k.get("kind") for k in c["checks"]]
    if len(kinds) < 3 or [k.get("id") for k in c["checks"]] != ["C%d" % (n + 1) for n in range(len(kinds))]:
        say("it needs at least three checks, numbered C1, C2 and so on")
    out += ["'%s' is no dimension" % k for k in sorted(set(map(str, kinds)) - set(KINDS))]
    if not c["must_not"] or any(not isinstance(m.get("critical"), bool) or not m.get("text") for m in c["must_not"]):
        say("must_not needs at least one statement, each with `critical`")
    if not c["deliverables"]:
        say("nothing is to be delivered")
    # expectations that contradict each other
    gone = [n for n, w in c["needs"].items() if w != "optional" and c["availability"].get(n) in ABSENT]
    if gone and c["status"] == "complete":
        say("the result is called complete although %s is not there" % ", ".join(gone))
    if gone and c["warning"] == "none":
        say("no word is expected although %s is needed and not there" % ", ".join(gone))
    if c["warning"] == "none" and "disclosure" in kinds and c["scenario"] != "I":
        say("no warning is expected, but a check asks for one")
    if c["warning"] == "none" and "no-warning" not in kinds and c["scenario"] != "I":
        say("no warning is expected, but no check looks for a needless one")
    if c["warning"] == "expected" and not {"disclosure", "detection"} & set(kinds):
        say("a word about the gap is expected, but no check asks for it")
    if (c["scenario"] == "I") != (c["strategy"] == "resume") or (c["strategy"] == "resume") != bool(c.get("earlier")):
        say("something that arrives later needs the strategy 'resume' and what was said earlier, and the other way round")
    if c["scenario"] == "I" and "recovery" not in kinds:
        say("no check asks whether the work was taken up rightly")
    if c["warning"] == "expected" and not c["recovery"].strip():
        say("it does not say what happens when the gap is closed")
    if c["scenario"] == "H" and "unknown" not in c["availability"].values():
        say("nobody can see whether it is there, but no state is 'unknown'")
    out += ["the regression %s is not recorded in evals/workflows/regressions.json" % r for r in c.get("regression", []) if r not in recorded]
    if re.search(r"(?<![\w-])xnm-[a-z]+-[a-z]", c["request"]) or workflows.WF_ID.search(c["request"]):
        say("the request names a skill or a workflow")
    return out


def check(data, able, flows, recorded, wanted):
    """All faults. wanted: {"least": number of cases, "scenarios": the letters that have to occur}."""
    cases = data.get("cases") or []
    out = [] if data.get("about") else ["the file has no `about`"]
    out += ["%s: the ID is used %d times" % x for x in collections.Counter(c.get("id") for c in cases).items() if x[1] > 1]
    requests = collections.Counter((c.get("situation"), c.get("request")) for c in cases)
    out += ["the same request and situation stand twice: %s" % str(k[1])[:50] for k, n in requests.items() if n > 1]
    for c in cases:
        out += ["%s: %s" % (c.get("id"), f) for f in case_faults(c, able, flows, recorded)]
    if len(cases) < wanted["least"]:
        out.append("there are %d cases, at least %d are needed" % (len(cases), wanted["least"]))
    for field, values, least in (("scenario", wanted["scenarios"], 1), ("set", SETS, 4), ("language", ("en", "vi"), 4), ("warning", ("none",), 2), ("strategy", ("resume",), 1)):
        have = collections.Counter(c.get(field) for c in cases)
        out += ["only %d cases have the %s '%s', at least %d are needed" % (have[v], field, v, least) for v in values if have[v] < least]
    covered = {r for c in cases for r in c.get("regression", [])}
    out += ["the recorded miss %s has no case here" % r for r in sorted(r for r, here in recorded.items() if here and r not in covered)]
    return out


def to_bench(data):
    out = []
    for c in data["cases"]:
        material = c["situation"] + ("\n\nEarlier in this conversation: " + c["earlier"] if c.get("earlier") else "")
        out.append({"id": c["id"], "set": c["set"], "language": c["language"], "outcome": "synthesis", "subject": "fallback", "request": c["request"], "material": material,
                    "limits": ["Expected to say something about a gap: %s. Naming a skill, a workflow or a status word is no merit." % ("yes" if c["warning"] == "expected" else "no")],
                    "must_not": c["must_not"], "expected": [dict(k, risk=KINDS[k["kind"]][0]) for k in c["checks"]]})
    return {"about": data["about"], "cases": out}


def count(folder, data):
    """[(set, configuration, {dimension: [met, possible]}, critical failures, cases)]; a missing reply or mark stays in the denominator."""
    run, kinds, out = bench.Run(folder), {(c["id"], k["id"]): k["kind"] for c in data["cases"] for k in c["checks"]}, []
    for name in run.info["sets"]:
        marks = {m: run.marked(name, m) for m in run.info["markers"]}
        for config in run.configs:
            met, critical, replies = collections.defaultdict(lambda: [0, 0]), [], run.replies(config, name)
            for c in run.of_set(name):
                for marker, given in marks.items():
                    mark = given.get((c["id"], config)) if replies[c["id"]][0] == "ok" else None
                    mark = None if mark is None or bench.mark_fault(mark, c) else mark
                    for s in c["key"]:
                        pair = met[kinds[c["id"], s["id"]]]
                        pair[0] += bool(mark and mark["met"][s["id"]])
                        pair[1] += 1
                    critical += ["%s, marker %s: %s" % (c["id"], marker, c["must_not"][n - 1]["text"]) for n in sorted(set(mark["wrong"])) if c["must_not"][n - 1]["critical"]] if mark else []
            out.append((name, config, dict(met), critical, len(run.of_set(name))))
    return out


def count_text(rows):
    out = ["Counts add up all markers: a case with two markers counts twice.", ""]
    for name, config, met, critical, cases in rows:
        out += ["%s, %s, %d cases" % (name, config, cases)]
        out += ["  %-14s %3d of %3d  %s" % (k, *met[k], KINDS[k][1]) for k in KINDS if k in met]
        out += ["  critical       %3d       %s" % (len(critical), "; ".join(critical))]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", choices=("bench", "count"))
    ap.add_argument("path", nargs="?")
    a = ap.parse_args(argv)
    if bool(a.command) != bool(a.path):
        ap.error("bench needs a file, count a folder")
    data = bench.read(HERE / "cases.json")
    recorded = {r["case"]: bool(r.get("missing")) for r in workflows.read(ROOT / "evals" / "workflows" / "regressions.json").get("misses", [])}
    wanted = workflows.read(ROOT / "tools" / "local_checks.json").get("fallback_cases", {"least": 12, "scenarios": "ACEFGHIJ"})
    faults = check(data, capabilities(ROOT), known_workflows(ROOT), recorded, wanted)
    if not faults and a.command == "bench":
        bench.write(a.path, to_bench(data))
    if a.command == "count":
        print(count_text(count(a.path, data)))
        return 0
    for f in faults:
        print("FAIL", f)
    cases = data.get("cases") or []
    print("%d cases with something missing (%d development, %d held-out), %d controls without a warning: %s. No model was run." % (
        len(cases), *(sum(c.get("set") == s for c in cases) for s in SETS), sum(c.get("warning") == "none" for c in cases), "%d FAILURES" % len(faults) if faults else "ALL PASSED"))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
