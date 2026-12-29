#!/usr/bin/env python3
"""Check the routing requests, and count the stored decisions again. It runs no model.

  python evals/ask/check_requests.py            check the files requests*.json and the stored results; exit code 1 on any problem
  python evals/ask/check_requests.py --record   write stored-scores.json anew. Only when score.py was corrected on purpose: say so in the commit, and
                                                write a recount beside the result (evals/results/<run>/recount.md). The stored decisions never change

Requests: fields and their types, IDs used once over all files, skills, workflows and plugins that exist here or in docs/companion.json, no skill
that is both right and forbidden, what is missing named where a plugin is not installed, the language of the text, and enough requests of each kind.
Stored decisions: each file is counted by score.py as it is now and compared with stored-scores.json. That shows that the counting has not
changed. **It is no new run and says nothing about how the present skills route.**
The same file is used in every library of this family; what only one of them must cover stands under "routing_cover" in tools/local_checks.json."""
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


score, workflows = load("score", HERE / "score.py"), load("check_workflows", ROOT / "tools" / "check_workflows.py")
TEXT, LIST, EITHER = (str,), (list,), (str, list)
FIELDS = {"id": TEXT, "set": TEXT, "tests": EITHER, "installed": TEXT, "language": TEXT, "intent": EITHER, "domain": EITHER, "strategy": EITHER, "workflow": EITHER,
          "case": EITHER, "expect": (str, list, type(None)), "also": EITHER, "support": LIST, "must": LIST, "not": LIST, "pack": (str, list, type(None)), "not_pack": EITHER, "depth": TEXT,
          "reuse": (bool,), "missing": EITHER, "before": EITHER + (dict,), "attached": EITHER, "request": TEXT, "artifacts": EITHER, "constraints": LIST, "deliverables": LIST,
          "critical": LIST, "asks": TEXT, "note": TEXT}
ALWAYS = ("id", "language", "case", "expect", "request")
WHOLE = ("all", "general") + tuple(workflows.read(ROOT / "tools" / "local_checks.json").get("whole_libraries", []))   # words for whole libraries; anything else is a list of plugins
SAME = "(same)"
LETTERS = re.compile("[à-ỹÀ-ỸđĐ]")
COVER = {"tests": {"several intents": 2, "missing companion": 2, "revision": 2, "follow-up": 2, "session card": 2, "negative": 2, "confusable": 2, "workflow tempting": 2, "wrong domain": 2},
         "language": {"en": 10, "vi": 5, "vi-plain": 3, "mixed": 3}, "set": {"development": 10, "held-out": 10}}


def known(root):
    """({skills}, {workflow IDs}, {plugins}) of this library and of the one recorded in docs/companion.json."""
    comp = workflows.read(root / "docs" / "companion.json")
    skills = {f.parent.name for f in root.glob("plugins/*/*/skills/*/SKILL.md")} | set(comp.get("skills", {}))
    ids = {workflows.id_of(f) for f in workflows.workflow_files(root)} | set(comp.get("workflows", {}))
    plugins = {p.parent.name for p in root.glob("plugins/*/*/plugin.json")} | {s["plugin"] for s in comp.get("skills", {}).values() if s.get("plugin")}
    market = root / ".claude-plugin" / "marketplace.json"
    if market.exists():                                    # requests written when the skills stood in other plugins keep the names of that time
        plugins |= set(json.loads(market.read_text(encoding="utf-8")).get("renames", {}))
    plugins |= set(comp.get("former_plugins", []))
    skills |= set(score.former(root))                      # and the names that skills had then
    return skills, ids - {""}, plugins


def request_faults(x, names):
    skills, ids, plugins = names
    out = ["the field %s is missing" % f for f in ALWAYS if f not in x] + ["%s is no field of a request" % f for f in x if f not in FIELDS]
    out += ["the field %s holds a %s" % (f, type(x[f]).__name__) for f in x if f in FIELDS and not isinstance(x[f], FIELDS[f])]
    if out:
        return out
    # `must` may hold a list inside its list: one of these is enough
    get = lambda f: [w for v in score.as_list(x.get(f)) for w in (v if f == "must" and isinstance(v, list) else [v])]
    if not all(isinstance(v, str) for f in x if isinstance(x[f], list) and f != "before" for v in get(f)):
        return ["a list holds something else than texts"]
    right, never = set(get("expect") + get("also") + get("must") + get("support")), set(get("not"))
    out += ["%s names the skill %s, which does not exist" % (f, n) for f in ("expect", "also", "must", "support", "not") for n in get(f) if n not in skills and n != SAME]
    out += ["%s is right and forbidden at once" % n for n in sorted(right & never)]
    out += ["workflow names %s, which does not exist" % w for w in get("workflow") if w and w not in ids]
    out += ["not_pack and pack both name %s" % p for p in set(get("pack")) & set(get("not_pack"))]
    installed = x.get("installed", "all")
    if installed not in WHOLE:
        out += ["installed names the plugin %s, which does not exist" % p for p in installed.split() if p not in plugins]
    if "missing" in x and (installed == "all" or not x["missing"]):
        out.append("missing names something, but everything is installed" if x["missing"] else "missing is empty")
    if "missing" in x and installed not in WHOLE:
        out += ["missing names %s, which is installed" % m for m in get("missing") if m in installed.split()]
    if "missing" in get("case") and "missing" not in x:
        out.append("the case is `missing`, but nothing says what is missing")
    if SAME in right and not x.get("before"):
        out.append("%s needs an earlier turn in `before`" % SAME)
    if x.get("reuse") and not (x.get("before") or x.get("attached") or x.get("artifacts")):
        out.append("reuse is asked for, but there is nothing to use again")
    accents = bool(LETTERS.search(x["request"]))
    if x["language"] not in dict(score.LANGUAGES):
        out.append("unknown language %r" % x["language"])
    elif x["language"] == "vi" and not accents or x["language"] == "vi-plain" and accents:
        out.append("the request is not written in %s" % dict(score.LANGUAGES)[x["language"]])
    if "strategy" in x:
        out += ["%s is empty" % f for f in ("critical", "tests", "installed", "set") if not get(f)]
        if any(w for w in get("workflow")) and not set(get("strategy")) & {"workflow", "resume", "cross-domain", "chain", "revision", "clarify"}:
            out.append("a workflow is right, but no strategy allows one")
        if set(get("strategy")) == {"clarify"} and not x.get("asks"):
            out.append("a question is right, but `asks` does not say which")
    if x.get("set") and x["set"] not in ("development", "held-out", "regression"):
        out.append("unknown set %r" % x["set"])
    return out


def check_requests(files, names, cover=None):
    """All faults of the request files, as sentences. files: {name: content}."""
    out, seen, texts, every = [], {}, {}, []
    for name, data in files.items():
        if not isinstance(data, dict) or not data.get("about") or not isinstance(data.get("requests"), list) or not data["requests"]:
            out.append("%s: it needs `about` and a list `requests`" % name)
            continue
        for n, x in enumerate(data["requests"], 1):
            who = "%s, %s" % (name, x.get("id") if isinstance(x, dict) and x.get("id") else "entry %d" % n)
            if not isinstance(x, dict):
                out.append("%s: not an object" % who)
                continue
            found = request_faults(x, names)
            out += ["%s: %s" % (who, f) for f in found]
            if x.get("id") in seen:
                out.append("%s: the ID stands in %s too" % (who, seen[x["id"]]))
            seen[x.get("id")] = name
            key = json.dumps([x.get("request"), x.get("installed"), x.get("before"), x.get("attached")], ensure_ascii=False)
            if key in texts:
                out.append("%s: the same request as %s" % (who, texts[key]))
            texts[key] = x.get("id")
            every.append(x)
    for field, least in (cover or {}).items():
        have = collections.Counter(v for x in every for v in score.as_list(x.get(field)))
        out += ["only %d requests with the %s '%s', at least %d are needed" % (have[v], field, v, n) for v, n in least.items() if have[v] < n]
    return out


def numbers(r):
    """What is compared: the counts, the measures, and the routing measures as sums."""
    out = {"counts": r["counts"], "measures": r["measures"]}
    if "routing" in r:
        ids = list(r["routing"]["requests"])
        out["routing"] = {k: score.count_routes(r["routing"]["requests"], ids, k) for k, _, _ in score.ROUTE}
        out["critical"] = sorted("%s: %s" % (c["id"], c["found by"]) for c in r["routing"]["critical"])
    return json.loads(json.dumps(out))


def stored(results, requests):
    """({name: numbers}, faults) for every file of decisions in a folder *routing* and each file of marks beside it (<name>-marks*.json)."""
    out, faults = {}, []
    for folder in sorted(p for p in results.glob("*routing*") if p.is_dir()):
        for f in sorted(folder.glob("*.json")):
            data = json.loads(f.read_text(encoding="utf-8"))
            if "-marks" in f.stem or not isinstance(data, list):
                continue
            ids = {d.get("id") for d in data if isinstance(d, dict)}
            fits = [p for p in requests if ids & {x["id"] for x in json.loads(p.read_text(encoding="utf-8"))["requests"]}]
            if len(fits) != 1:
                faults.append("%s/%s: its decisions belong to %d files of requests" % (folder.name, f.name, len(fits)))
                continue
            sets = {x.get("set") for x in json.loads(fits[0].read_text(encoding="utf-8"))["requests"] if x["id"] in ids}
            scope, outside = score.read_requests([fits[0]], sets.pop() if len(sets) == 1 else None)
            for m in [None] + sorted(folder.glob(f.stem + "-marks*.json")):
                marks = json.loads(m.read_text(encoding="utf-8"), object_pairs_hook=score.once) if m else None
                r = score.score(data, scope, outside, marks)
                name = "%s/%s" % (folder.name, m.stem if m else f.stem)
                out[name] = numbers(r)
                faults += ["%s: %s: %s" % (name, k, ", ".join(v)) for k, v in r["faults"].items() if v]
                faults += ["%s: marks, %s: %s" % (name, k, ", ".join(v)) for k, v in r.get("routing", {}).get("faults", {}).items() if v and m]
    return out, faults


def compare(old, new):
    out = ["%s is counted, but not recorded in stored-scores.json" % n for n in sorted(set(new) - set(old))] + ["%s is recorded, but its decisions are gone" % n for n in sorted(set(old) - set(new))]
    for n in sorted(set(old) & set(new)):
        for part in sorted(set(old[n]) | set(new[n])):
            a, b = old[n].get(part), new[n].get(part)
            if a != b:
                keys = [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)] if isinstance(a, dict) and isinstance(b, dict) else [""]
                out += ["%s, %s %s: recorded %s, counted now %s" % (n, part, k, json.dumps(a.get(k) if k else a), json.dumps(b.get(k) if k else b)) for k in keys]
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if set(argv) - {"--record"}:
        sys.exit(__doc__)
    paths = sorted(HERE.glob("requests*.json"))
    cover = {k: dict(v) for k, v in COVER.items()}
    for k, v in workflows.read(ROOT / "tools" / "local_checks.json").get("routing_cover", {}).items():
        cover.setdefault(k, {}).update(v)
    faults = check_requests({p.name: json.loads(p.read_text(encoding="utf-8")) for p in paths}, known(ROOT), cover)
    for p in paths:                                       # what the scorer cannot read cannot be counted after a run
        try:
            score.read_requests([p])
        except ValueError as why:
            faults.append(str(why).replace(str(ROOT) + "/", ""))
    now, bad = stored(ROOT / "evals" / "results", paths)
    record = HERE / "stored-scores.json"
    if "--record" in argv:
        record.write_text(json.dumps({"about": "The stored routing decisions, counted by score.py. Written by check_requests.py --record. A record of the counting, not a run.", "scores": now},
                                     ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("wrote", record.name)
    faults += bad + compare(json.loads(record.read_text(encoding="utf-8"))["scores"] if record.exists() else {}, now)
    for f in faults:
        print("FAIL", f)
    total = sum(len(json.loads(p.read_text(encoding="utf-8"))["requests"]) for p in paths)
    print("%d requests in %d files, %d stored counts repeated, no model was run: %s" % (total, len(paths), len(now), "ALL PASSED" if not faults else "%d FAILURES" % len(faults)))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
