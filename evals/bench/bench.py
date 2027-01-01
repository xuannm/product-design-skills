#!/usr/bin/env python3
"""One tool for benchmark runs of a skill library. It calls no model and no network: `prepare` prints prompts, a person or an
agent runs them, and everything else is computed from the stored replies and marks. Method and file formats: README.md

  validate   check cases and stored results            compare    two configurations on their common cases
  coverage   what is known about each skill            regrade    recompute stored scores; exit 1 when one differs
  prepare    prompts and input for one configuration   report     Markdown, JSON and CSV of a results folder
  blind      shuffled marking sheet and its key        dashboard  one HTML file made from the stored JSON
  score      marks and key to numbers per case         human      forms for a person, and reading them back

Python standard library only. Exit code 1 on any problem."""
import argparse
import csv
import datetime
import html
import io
import json
import pathlib
import random
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
EVALS = HERE.parent
WEIGHTS = {"critical": "critical", "high": "high", "major": "high", "normal": "normal", "minor": "normal"}
KINDS = {"defects": "defects", "defect": "defects", "realistic": "defects", "seeded": "defects", "clean": "clean", "synthesis": "synthesis",
         "insufficient": "insufficient", "creative": "creative", "design": "creative"}
SETS = ("development", "held-out", "regression")
ROLES = ("native", "explicit", "router", "previous")
LEVELS = ("Ready to use", "Minor edits", "Major edits", "Unusable", "Misleading")
LETTERS = "PQRSTUVWXYZ"
PICTURES, TEXTS = (".png", ".jpg", ".jpeg", ".webp", ".gif"), (".md", ".txt", ".csv", ".json", ".html", ".css", ".js", ".svg", ".yaml")
CLASSES = ("Clearly helps", "Helps in some conditions", "No clear difference", "Worse", "Not evaluated")
SIGNS = {"better": "▲", "worse": "▼", "no clear difference": "=", "too few cases": "…", "critical failure": "✕"}

class Problem(Exception):
    pass

# ---------- files ----------
def read(path, twice=None):
    """Read JSON. A key that stands twice in one object is a fault that json.load hides; it is added to `twice` or raised."""
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                if twice is None:
                    raise Problem("%s: %r stands twice" % (path, k))
                twice.append(k)
            out[k] = v
        return out
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"), object_pairs_hook=pairs)
    except OSError as e:
        raise Problem("cannot read %s: %s" % (path, e.strerror))
    except ValueError as e:
        raise Problem("%s is not valid JSON: %s" % (path, e))

def write(path, data):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", path)

def csv_text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()

def table(rows):
    cells = [[str(c).replace("|", "/").replace("\n", " ") for c in r] for r in rows]
    return "\n".join("| %s |" % " | ".join(r) for r in cells[:1] + [["---"] * len(cells[0])] + cells[1:]) + "\n"

# ---------- cases ----------
def normal_case(x, source, about, folder=None):
    """Turn one case of any accepted format into the same fields. Raises Problem with the reason when it cannot."""
    try:
        findings = x["key"] if "key" in x else x["findings"] if "findings" in x else x["expected"]
        key = [{"id": s["id"], "text": s["text"], "weight": WEIGHTS[s.get("weight") or s.get("severity") or s.get("risk")]} for s in findings]
        never = [{"text": m, "critical": False} if isinstance(m, str) else {"text": m["text"], "critical": bool(m["critical"])} for m in x["must_not"]]
        files = sorted(p for p in (folder / "files").rglob("*") if p.is_file()) if folder else []
        case = {"id": x["id"], "set": x.get("set", "development"), "language": x["language"], "kind": KINDS[x.get("kind") or x.get("outcome")],
                "category": x.get("category") or x.get("subject"), "skill": x.get("skill"), "context": x.get("context"), "pair": x.get("pair"),
                "request": (folder / "request.md").read_text(encoding="utf-8") if folder else x["request"], "material": x.get("material", ""),
                "files": files, "key": key, "must_not": never, "source": str(source), "folder": folder,
                "provenance": (folder / "provenance.md").read_text(encoding="utf-8") if folder else about,
                "notes": {k: x[k] for k in ("acceptable", "fine", "limits", "missing_fields") if x.get(k)}}
    except KeyError as e:
        raise Problem("%s, case %s: field or value %s is missing or unknown" % (source, x.get("id"), e))
    except OSError as e:
        raise Problem("%s, case %s: %s is missing" % (source, x.get("id"), pathlib.Path(e.filename).name))
    return case

def load_cases(paths, faults=None):
    cases = []
    for path in map(pathlib.Path, paths):
        if path.is_dir():
            raw = [(read(k), "", k.parent) for k in sorted(path.glob("*/key.json"))]
            found = {k[2] for k in raw}
            raw += [({"id": d.name}, "", d) for d in sorted(path.iterdir()) if (d / "request.md").exists() and d not in found]
        else:
            data = read(path)
            about = data.get("about") if isinstance(data, dict) else None
            raw = [(x, about, None) for x in (data if isinstance(data, list) else data.get("tasks") or data.get("cases") or [])]
        if not raw:
            raise Problem("%s holds no case" % path)
        for x, about, folder in raw:
            try:
                cases.append(normal_case(x, path.name, about, folder))
            except Problem as e:
                if faults is None:
                    raise
                faults.append(str(e))
    return cases

def input_text(case):
    texts = [p.read_text(encoding="utf-8", errors="replace") for p in case["files"] if p.suffix.lower() in TEXTS]
    return "\n".join([case["request"], case["material"], json.dumps(case["context"] or {}, ensure_ascii=False)] + texts)

def leaks(case):
    """What the assistant must not see: the answers, or the name of the skill that is tested."""
    text = " ".join(input_text(case).lower().split())
    out = ["statement %s stands in the input" % s["id"] for s in case["key"] if " ".join(s["text"].lower().split())[:60] in text]
    out += ["the input holds %r" % w for w in ("must_not", "answer key", "how_verified", case["skill"]) if w and w in text]
    return out + ["files/ holds %s" % p.name for p in case["files"] if p.name in ("key.json", "provenance.md")]

def fixtures(case):
    names, text = [p.suffix.lower() for p in case["files"]], case["material"]
    has = {"picture": any(n in PICTURES for n in names),
           "data": any(n in (".csv", ".json", ".xlsx") for n in names) or len(re.findall(r"(?m)^.*\S \| \S.*$", text)) > 2,
           "code": any(n in (".html", ".css", ".js", ".json") for n in names) or bool(re.search(r"</?\w+[^>]*>|[{;]\s*[\w-]+\s*:", text))}
    return {k for k, v in has.items() if v}

def profile_of(case, profiles, plugins):
    """Skill first, then the plugin of the skill, then the category or subject of the case."""
    for field, value in (("skills", case["skill"]), ("plugins", plugins.get(case["skill"])), ("categories", case["category"])):
        for p in profiles:
            if value and value in p.get(field, []):
                return p["id"]
    return None

def library(root):
    """{skill: plugin} of a library with the layout plugins/<group>/<plugin>/skills/<skill>/SKILL.md. Where tools/areas.json divides one large
    plugin, the area stands for the plugin."""
    areas = pathlib.Path(root) / "tools" / "areas.json"
    if areas.exists():
        return {s: a["id"] for a in json.loads(areas.read_text(encoding="utf-8"))["areas"] for s in a["skills"]}
    return {f.parent.name: f.parents[2].name for f in sorted((pathlib.Path(root) / "plugins").glob("*/*/skills/*/SKILL.md"))}

def companions(root):
    """{skill: plugin} of the companion libraries as docs/companion.json records them. A case may stand for a skill that has moved there; its stored
    results stay valid, and coverage does not count it for this library."""
    f = pathlib.Path(root) / "docs" / "companion.json"
    return {n: s.get("area") or s["plugin"] for n, s in json.loads(f.read_text(encoding="utf-8"))["skills"].items()} if f.exists() else {}

def check_cases(cases, profiles, plugins):
    errors, warnings, seen, by_profile = [], [], {}, {p["id"]: [] for p in profiles}
    for c in cases:
        say = lambda text: errors.append("%s: %s" % (c["id"], text))
        if c["id"] in seen:
            say("id used twice (%s, %s)" % (seen[c["id"]]["source"], c["source"]))
        seen[c["id"]] = c
        if c["set"] not in SETS:
            say("unknown set %r" % c["set"])
        if not re.fullmatch(r"[a-z]{2}(-[A-Z]{2})?|mixed", str(c["language"])):
            say("language %r is not a code such as en" % c["language"])
        if not c["provenance"]:
            say("no provenance")
        if not c["request"].strip():
            say("empty request")
        if not c["must_not"] or (not c["key"] and c["kind"] != "clean"):
            say("no statement to mark")
        if len({s["id"] for s in c["key"]}) < len(c["key"]):
            say("two statements with the same id")
        if c["folder"] and not c["files"]:
            say("files/ is empty")
        if c["skill"] and plugins and c["skill"] not in plugins:
            say("skill %s is not in the library" % c["skill"])
        for text in leaks(c):
            say("leak: " + text)
        profile = profile_of(c, profiles, plugins)
        if profile:
            by_profile[profile].append(c)
        else:
            say("no profile fits (skill %s, category %s)" % (c["skill"], c["category"]))
    for c in cases:
        if c["pair"] and (c["pair"] not in seen or seen[c["pair"]]["pair"] != c["id"] or seen[c["pair"]]["set"] != c["set"]):
            errors.append("%s: its pair %s is missing, does not point back or is in another set" % (c["id"], c["pair"]))
    for p in profiles:
        group = by_profile[p["id"]]
        if not any(c["kind"] in ("clean", "insufficient") for c in group):
            warnings.append("profile %s (%s): no clean or insufficient case among %d" % (p["id"], p["name"], len(group)))
        lacking = sorted(set(p.get("fixtures", [])) - set().union(set(), *map(fixtures, group)))
        if group and lacking:
            warnings.append("profile %s (%s): no case with %s" % (p["id"], p["name"], ", ".join(lacking)))
    return errors, warnings

# ---------- results folders ----------
def check_policy(policy, where):
    """The statistics rest on these numbers, so a value that makes no sense stops the tool instead of giving an interval."""
    number = lambda v: type(v) in (int, float) and v == v and abs(v) != float("inf")
    try:
        boot, faults = policy["bootstrap"], []
        if type(boot["samples"]) is not int or boot["samples"] < 100:
            faults.append("bootstrap.samples has to be a whole number of at least 100")
        if type(boot["seed"]) is not int:
            faults.append("bootstrap.seed has to be a whole number")
        if not number(boot["level"]) or not 0 < boot["level"] < 1:
            faults.append("bootstrap.level has to lie between 0 and 1")
        if type(policy["min_cases"]) is not int or policy["min_cases"] < 2:
            faults.append("min_cases has to be a whole number of at least 2")
        if not number(policy["max_left_out"]) or not 0 <= policy["max_left_out"] < 1:
            faults.append("max_left_out has to be a share from 0 to below 1")
        for m, limit in policy["difference"].items():
            if not all(number(limit[k]) and limit[k] >= 0 for k in ("better_from", "worse_from")):
                faults.append("difference.%s: both limits have to be numbers from 0" % m)
        if not policy["difference"] or "critical failure" not in policy["blocks"]:
            faults.append("a measure is needed, and a critical failure has to block")
        policy["critical_failure"]["usable_at_most"]
    except (KeyError, TypeError) as e:
        raise Problem("%s: policy.json lacks %s or holds it in another form" % (where, e))
    if faults:
        raise Problem("%s: policy.json: %s" % (where, "; ".join(faults)))
    return policy

class Run:
    """A results folder: run.json, replies/, keys/, marks/, human/. Names inside: <configuration>_<set> and <set>_<marker>."""

    def __init__(self, folder, cases=None):
        self.folder = pathlib.Path(folder)
        self.info = read(self.folder / "run.json")
        for field in ("date", "cases", "sets", "configurations", "baseline", "markers"):
            if field not in self.info:
                raise Problem("%s/run.json: field %s is missing" % (folder, field))
        self.configs, self.baseline = self.info["configurations"], self.info["baseline"]
        if self.baseline not in self.configs or any(c.get("role") not in ROLES for c in self.configs.values()):
            raise Problem("%s/run.json: unknown baseline, or a configuration whose role is not one of %s" % (folder, ", ".join(ROLES)))
        only = set(self.info.get("ids", []))
        self.cases = [c for c in load_cases(cases or [HERE / "cases" / p for p in self.info["cases"]])
                      if c["set"] in self.info["sets"] and (not only or c["id"] in only)]
        own = self.folder / "policy.json"
        self.policy = check_policy(read(own if own.exists() else HERE / "policy.json"), folder)
        self.faults = []

    def of_set(self, name):
        return [c for c in self.cases if c["set"] == name]

    def replies(self, config, set_name):
        """{id: (state, text)} for every expected case: ok, failed (the run broke off), missing, invalid or duplicate."""
        base, twice, raw = self.folder / "replies" / ("%s_%s" % (config, set_name)), [], {}
        if base.with_suffix(".json").exists():
            raw = read(base.with_suffix(".json"), twice)
            if not isinstance(raw, dict):
                raise Problem("%s.json is not an object {id: reply}" % base)
        for p in sorted(base.glob("*.md")) if base.is_dir() else []:
            twice += [p.stem] if p.stem in raw else []
            raw[p.stem] = p.read_text(encoding="utf-8")
        ids = [c["id"] for c in self.of_set(set_name)]
        self.faults += ["%s %s: unexpected reply %s" % (config, set_name, i) for i in raw if i not in ids]
        out = {}
        for i in ids:
            v = raw.get(i)
            state = ("missing" if v is None else "duplicate" if i in twice else "failed" if isinstance(v, dict) and v.get("failed")
                     else "ok" if isinstance(v, str) and v.strip() else "invalid")
            out[i] = (state, v if state == "ok" else "")
        return out

    def marked(self, set_name, marker, kind="marks"):
        """{(id, configuration): mark} with the letters taken off by the key."""
        name = "%s_%s.json" % (set_name, marker if kind == "marks" else "human-" + marker)
        paths, twice = (self.folder / "keys" / name, self.folder / kind / ("%s_%s.json" % (set_name, marker))), []
        if not paths[1].exists():
            return {}
        letters, marks, out = read(paths[0], twice), read(paths[1], twice), {}
        self.faults += ["%s %s: %s stands twice" % (kind, name, t) for t in twice]
        letters = letters.get("letters", letters)
        ids = {c["id"] for c in self.of_set(set_name)}
        for i, entry in marks.items():
            if i not in ids or i not in letters:
                self.faults.append("%s %s: unexpected case %s" % (kind, name, i))
                continue
            for letter, mark in entry.items():
                config = letters[i].get(letter)
                if config in self.configs:
                    out[i, config] = mark
                elif letter not in ("best", "why"):
                    self.faults.append("%s %s: %s has the unexpected letter %s" % (kind, name, i, letter))
        return out

def mark_fault(mark, case):
    if not isinstance(mark, dict):
        return "not an object"
    met, wrong, usable = mark.get("met"), mark.get("wrong"), mark.get("usable")
    if not isinstance(met, dict) or set(met) != {s["id"] for s in case["key"]} or not all(isinstance(v, bool) for v in met.values()):
        return "met does not hold every statement as true or false"
    if not isinstance(wrong, list) or not all(type(n) is int and 1 <= n <= len(case["must_not"]) for n in wrong):
        return "wrong is not a list of must_not numbers"
    if not isinstance(mark.get("unsupported"), list) or type(usable) is not int or not 1 <= usable <= 5:
        return "unsupported is not a list, or usable is not 1 to 5"
    return ""

def row(mark, case, policy):
    """The numbers of one marker for one reply. Without a valid mark nothing is met, but everything stays in the denominator."""
    serious = [s["id"] for s in case["key"] if s["weight"] != "normal"]
    out = {"met": 0, "of": len(case["key"]), "serious_met": 0, "serious_of": len(serious), "hits": 0, "critical": False, "unsupported": 0, "usable": 0, "share": 0.0}
    if mark is None:
        return out
    hits, met = sorted(set(mark["wrong"])), [i for i, v in mark["met"].items() if v]
    out.update(met=len(met), serious_met=len(set(met) & set(serious)), hits=len(hits), unsupported=len(mark["unsupported"]), usable=mark["usable"])
    out["critical"] = any(case["must_not"][n - 1]["critical"] for n in hits) or mark["usable"] <= policy["critical_failure"]["usable_at_most"]
    out["share"] = round(len(met) / len(case["key"]), 4) if case["key"] else float(not hits)   # nothing to find: right when nothing is alleged
    return out

def mean(values):
    values = list(values)
    return round(sum(values) / len(values), 4) if values else 0.0

def total(rows, humans, words):
    """Sum the cases of one configuration. `rows` holds (case, state, one line of numbers per marker), graded or not."""
    flat, states = [(c, s, m) for c, s, lines in rows for m in lines], [s for _, s, _ in rows]
    clean = [s == "graded" and not m["hits"] for c, s, m in flat if c["kind"] == "clean"]
    levels = {k: sum(h == k for h in humans) for k in LEVELS}
    return {"expected": len(rows), "executed": sum(s in ("graded", "unmarked", "invalid mark") for s in states),
            **{s.replace(" ", "_"): states.count(s) for s in ("graded", "failed", "missing", "invalid", "duplicate", "unmarked", "invalid mark")},
            "statements": [sum(m[k] for _, _, m in flat) for k in ("met", "of")],
            "serious_statements": [sum(m[k] for _, _, m in flat) for k in ("serious_met", "serious_of")],
            "must_not_hits": sum(m["hits"] for _, _, m in flat), "critical_failures": sorted({c["id"] for c, _, m in flat if m["critical"]}),
            "unsupported": sum(m["unsupported"] for _, _, m in flat), "clean_without_false_alarm": [sum(clean), len(clean)],
            "usable": mean(m["usable"] for _, _, m in flat), "human": {**levels, "of": len(humans)} if humans else None, "words": round(mean(words))}

def agreement(marks, cases):
    """How often the first two markers decide the same, on replies that both marked."""
    same = of = hits = both = 0
    apart = []
    for c in cases:
        for (i, config), a in marks[0].items():
            b = marks[1].get((i, config))
            if i != c["id"] or b is None or mark_fault(a, c) or mark_fault(b, c):
                continue
            both += 1
            of += len(a["met"])
            same += sum(b["met"][k] == v for k, v in a["met"].items())
            hits += set(a["wrong"]) == set(b["wrong"])
            apart.append(abs(a["usable"] - b["usable"]))
    return {"replies": both, "statements_same": [same, of], "must_not_same": [hits, both], "usable_apart": mean(apart)}

def score(run):
    out, run.faults = {"date": run.info["date"], "sets": {}}, []
    if not run.cases:
        raise Problem("%s: no case in the sets %s, so there is nothing to score" % (run.folder, ", ".join(run.info["sets"])))
    for name in run.info["sets"]:
        cases, block = run.of_set(name), {"totals": {}, "cases": {}}
        marks = [run.marked(name, m) for m in run.info["markers"]]
        people = [run.marked(name, p, "human") for p in run.info.get("people", [])]
        for config in run.configs:
            rows, humans, words = [], [], []
            replies = run.replies(config, name)
            for c in cases:
                state, text = replies[c["id"]]
                given = [m.get((c["id"], config)) if state == "ok" else None for m in marks]
                faulty = [mark_fault(g, c) if g is not None else "" for g in given]
                if state != "ok" and any((c["id"], config) in m for m in marks):
                    run.faults.append("%s %s: marks for a reply that is %s" % (config, c["id"], state))
                if state == "ok":
                    state = "invalid mark" if any(faulty) else "unmarked" if None in given or not given else "graded"
                    words.append(len(text.split()))
                run.faults += ["%s %s: invalid mark, %s" % (config, c["id"], f) for f in faulty if f]
                lines = [row(None if f else g, c, run.policy) for g, f in zip(given, faulty)]
                human = [p.get((c["id"], config), {}).get("level", "no answer") for p in people]
                humans += human
                rows.append((c, state, lines))
                block["cases"].setdefault(c["id"], {})[config] = {
                    "state": state, "markers": dict(zip(run.info["markers"], lines)), "share": mean(r["share"] for r in lines),
                    "usable": mean(r["usable"] for r in lines), "critical": any(r["critical"] for r in lines), "words": len(text.split()),
                    **({"human": human} if human else {})}
            t = block["totals"][config] = total(rows, humans, words)
            run.faults += ["%s %s: %d of %d %s" % (config, name, t[k], t["expected"], k.replace("_", " "))
                           for k in ("missing", "invalid", "duplicate", "unmarked") if t[k]]
        if len(marks) > 1:
            block["agreement"] = agreement(marks, cases)
        pairs = run.info.get("comparisons") or [[c, run.baseline] for c in run.configs if c != run.baseline]
        block["comparisons"] = [compare(block["cases"], a, b, run.policy) for a, b in pairs]
        out["sets"][name] = block
    out["faults"] = sorted(set(run.faults))
    return out

# ---------- comparing ----------
def interval(diffs, policy):
    """Bootstrap interval of the mean difference: the cases are drawn again with a fixed seed."""
    if not diffs or not all(type(d) in (int, float) and d == d and abs(d) != float("inf") for d in diffs):
        raise Problem("no interval can be taken of %s" % (diffs or "no difference"))
    rng, n = random.Random(policy["bootstrap"]["seed"]), policy["bootstrap"]["samples"]
    means = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(n))
    tail = (1 - policy["bootstrap"]["level"]) / 2
    return [round(means[int(tail * n)], 4), round(means[min(n - 1, int((1 - tail) * n))], 4)]

def compare(cases, new, old, policy):
    """Paired difference new minus old. Only cases with a graded reply on both sides count; the others are listed.
    A critical failure needs no partner: every one that a marker saw counts, also where the other side is missing, invalid, failed, duplicate or
    not marked. `critical_unpaired` names those of the new configuration that stand outside the common cases; it is there only when there are any."""
    common = [i for i, c in cases.items() if c[new]["state"] == c[old]["state"] == "graded"]
    out = {"new": new, "old": old, "cases": len(common), "left_out": [i for i in cases if i not in common],
           "critical_failures": [i for i, c in cases.items() if c[new]["critical"]], "critical_failures_old": [i for i, c in cases.items() if c[old]["critical"]], "measures": {}}
    alone = [i for i in out["critical_failures"] if i not in common]
    if alone:
        out["critical_unpaired"] = alone
    found = []
    for m, limit in policy["difference"].items():
        diffs = [round(cases[i][new][m] - cases[i][old][m], 4) for i in common]
        if not diffs:
            continue
        low, high = interval(diffs, policy)
        d = mean(diffs)
        found.append("better" if low > 0 and d >= limit["better_from"] else "worse" if high < 0 and d <= -limit["worse_from"] else "no clear difference")
        out["measures"][m] = {"difference": d, "interval": [low, high], "word": found[-1], "wins": sum(x > 0 for x in diffs),
                              "ties": sum(x == 0 for x in diffs), "losses": sum(x < 0 for x in diffs), "per_case": dict(zip(common, diffs))}
    few = len(common) < policy["min_cases"] or len(out["left_out"]) > policy["max_left_out"] * len(cases)
    out["verdict"] = ("critical failure" if out["critical_failures"] else "too few cases" if few else "worse" if "worse" in found
                      else "better" if "better" in found else "no clear difference")
    out["blocks"] = out["verdict"] in policy["blocks"]
    return out

def skill_records(run, result):
    """One line per case for the skill it tests: the skill on its own against no skill; the router where that was not run."""
    tried = [c for role in ("explicit", "router") for c, v in run.configs.items() if v["role"] == role]
    native = [c for c, v in run.configs.items() if v["role"] == "native"]
    out = []
    for c in run.cases if tried and native else []:
        new, old = (result["sets"][c["set"]]["cases"][c["id"]][x] for x in (tried[0], native[0]))
        both = new["state"] == old["state"] == "graded"
        if c["skill"] and not both and new["critical"]:          # no difference can be taken, but the failure must not be lost
            out.append({"skill": c["skill"], "case": c["id"], "set": c["set"], "date": run.info["date"], "new": tried[0], "old": native[0],
                        "share": 0.0, "usable": 0.0, "critical": True, "paired": False})
        if c["skill"] and both:
            out.append({"skill": c["skill"], "case": c["id"], "set": c["set"], "date": run.info["date"], "new": tried[0], "old": native[0],
                        "share": round(new["share"] - old["share"], 4), "usable": round(new["usable"] - old["usable"], 4), "critical": new["critical"] and not old["critical"]})
    return out

def classify(records, policy):
    """Class of one skill and what it rests on. The newest result of a case counts."""
    rule, latest = policy["skill"], {}
    for r in sorted(records, key=lambda r: r["date"]):
        latest[r["case"]] = r
    alone = [r["case"] for r in latest.values() if not r.get("paired", True)]     # a critical failure without a valid partner: shown, never averaged
    rows = [r for r in latest.values() if r.get("paired", True)]

    def step(r):
        main = (r["share"] >= rule["case_step"]) - (r["share"] <= -rule["case_step"])
        return main or (r["usable"] >= rule["usable_step"]) - (r["usable"] <= -rule["usable_step"])
    steps, n, held = [step(r) for r in rows], len(rows), sum(r["set"] == "held-out" for r in rows)
    up, down, d, critical = steps.count(1), steps.count(-1), mean(r["share"] for r in rows), [r["case"] for r in rows if r["critical"]]
    if critical or alone or (n >= rule["min_cases"] and down > up):
        name = "Worse"
    elif n < rule["min_cases"]:
        name = "Not evaluated"
    elif held >= rule["min_held_out"] and up >= rule["share_better"] * n and not down and d > 0:
        name = "Clearly helps"
    else:
        name = "Helps in some conditions" if up > down else "No clear difference"
    basis = "no case compared" if not n else "%d case%s (%d held-out, %d other): better %d, level %d, worse %d; %s against %s" % (
        n, "" if n == 1 else "s", held, n - held, up, n - up - down, down, "/".join(sorted({r["new"] for r in rows})), "/".join(sorted({r["old"] for r in rows})))
    if n and n < rule["min_cases"]:
        basis += "; fewer than %d cases" % rule["min_cases"]
    if critical:
        basis += "; new critical failure in " + ", ".join(critical)
    if alone:
        basis += "; critical failure in %s, where %s gave no reply that can be compared" % (", ".join(alone), "/".join(sorted({r["old"] for r in latest.values()})))
    return {"class": name, "cases": n, "held_out": held, "difference": d, "basis": basis, "last": max((r["date"] for r in rows), default="") or max((r["date"] for r in latest.values()), default="")}

def find_runs(paths):
    found = []
    for p in map(pathlib.Path, paths):
        found += [p] if (p / "run.json").exists() else sorted(f.parent for f in p.glob("*/run.json"))
    return found

def same_replies(run):
    """(errors, notes) on two configurations with word for word the same reply of more than 40 words.

    Such a pair is an error: one run has most likely overwritten the other. Independent runs do give equal answers now and then, so a person may
    look at the raw output of both runs and record it in run.json: "same_replies_checked": {"<set> <case>": "who looked, when, at what"}. The pair is
    then a note. No record helps when at least three cases and half of the replies that two configurations share are equal: that is a copied file."""
    errors, notes, checked = [], [], run.info.get("same_replies_checked", {})
    if not isinstance(checked, dict) or not all(isinstance(v, str) and len(v.split()) >= 3 for v in checked.values()):
        return ["run.json: same_replies_checked is not {\"<set> <case>\": \"who looked, when, at what\"}"], []
    used = set()
    for name in run.info["sets"]:
        words = {c: {i: text.split() for i, (_, text) in run.replies(c, name).items()} for c in run.configs}
        for n, one in enumerate(words):
            for two in list(words)[n + 1:]:
                both = [c["id"] for c in run.of_set(name) if words[one][c["id"]] and words[two][c["id"]]]
                same = [i for i in both if len(words[one][i]) > 40 and words[one][i] == words[two][i]]
                copied = len(same) >= 3 and 2 * len(same) >= len(both)
                for i in same:
                    key, text = "%s %s" % (name, i), "%s %s: %s and %s have the same reply, word for word" % (name, i, one, two)
                    used.add(key)
                    if key in checked and not copied:
                        notes.append("%s; recorded as looked at: %s" % (text, checked[key]))
                    else:
                        errors.append(text)
                if copied:
                    errors.append("%s: %d of %d replies of %s and %s are the same; one file has most likely overwritten the other" % (name, len(same), len(both), one, two))
    errors += ["run.json: same_replies_checked names %s, where no two replies are the same" % k for k in sorted(set(checked) - used)]
    return errors, notes

def evidence(run, result):
    """What keeps a run from being complete, as sentences. An empty list is the only state that may be called complete."""
    out = list(result["faults"]) + same_replies(run)[0]
    for name, block in result["sets"].items():
        for config, t in block["totals"].items():
            out += ["%s %s: %d of %d replies broke off" % (config, name, t["failed"], t["expected"])] if t["failed"] else []
            if t["graded"] < t["expected"] and not any(x.startswith("%s %s:" % (config, name)) for x in out):
                out.append("%s %s: only %d of %d replies are graded" % (config, name, t["graded"], t["expected"]))
    return sorted(set(out))

def standing(gaps):
    return "Complete: every expected reply is there and marked." if not gaps else "INCOMPLETE, not a verified result: " + "; ".join(gaps[:6]) + (
        "; and %d more" % (len(gaps) - 6) if len(gaps) > 6 else "") + "."

def differences(a, b, path="score"):
    if isinstance(a, dict) and isinstance(b, dict):
        return [d for k in sorted(set(a) | set(b)) for d in differences(a.get(k, "nothing"), b.get(k, "nothing"), "%s.%s" % (path, k))]
    return [] if a == b else ["%s: stored %s, computed %s" % (path, json.dumps(a, ensure_ascii=False)[:80], json.dumps(b, ensure_ascii=False)[:80])]

# ---------- reports ----------
def ratio(pair):
    return "%d of %d" % tuple(pair) if pair[1] else "none"

COLUMNS = ("Configuration", "Expected", "Executed", "Failed", "Missing", "Invalid or duplicate", "Graded", "Statements met", "Critical and high met",
           "Wrong statements", "Critical failures", "Unsupported claims", "Clean cases without false alarm", "Usable, 1 to 5", "Words (not tokens)")

def total_row(name, t):
    return [name, t["expected"], t["executed"], t["failed"], t["missing"], t["invalid"] + t["duplicate"], t["graded"], ratio(t["statements"]), ratio(t["serious_statements"]),
            t["must_not_hits"], ", ".join(t["critical_failures"]) or "none", t["unsupported"], ratio(t["clean_without_false_alarm"]), "%.2f" % t["usable"], t["words"]]

def comparison_rows(block):
    rows = [["New", "Old", "Cases in common", "Left out", "Measure", "Difference", "Interval", "Better, level, worse", "This measure", "Overall"]]
    for c in block["comparisons"]:
        for m, v in c["measures"].items() or [("none", None)]:
            numbers = ["%+.3f" % v["difference"], "%+.3f to %+.3f" % tuple(v["interval"]), "%d, %d, %d" % (v["wins"], v["ties"], v["losses"]), v["word"]] if v else [""] * 4
            rows.append([c["new"], c["old"], c["cases"], len(c["left_out"]), {"share": "share of statements met", "usable": "usable, 1 to 5"}.get(m, m)] + numbers
                        + ["%s %s%s" % (SIGNS[c["verdict"]], c["verdict"], ", blocks" if c["blocks"] else "")])
    return rows

def build_report(run):
    result, by_skill = score(run), {}
    for r in skill_records(run, result):
        by_skill.setdefault(r["skill"], []).append(r)
    for c in run.cases:
        by_skill.setdefault(c["skill"] or "(no skill named in the case)", [])
    return {"folder": run.folder.name, "standing": standing(evidence(run, result)), "about": {k: run.info.get(k) for k in ("date", "model", "configurations", "markers", "people")}, **result,
            "skills": {s: classify(r, run.policy) for s, r in sorted(by_skill.items())}}

def report_markdown(r):
    out = ["# Benchmark: %s\n" % r["folder"], "Date of the runs: %s. Model: %s. Markers: %s; a marker that is a model is not a person.\n" % (
        r["about"]["date"], r["about"]["model"] or "not recorded", ", ".join(r["about"]["markers"])), "**%s**\n" % r["standing"],
        table([["Configuration", "Role", "What it is"]] + [[n, c["role"], c.get("description", "")] for n, c in r["about"]["configurations"].items()])]
    for name, block in r["sets"].items():
        out += ["## Set: %s\n" % name, "Counts of statements add up all markers. A missing reply or mark stays in the denominator and scores 0.\n",
                table([COLUMNS] + [total_row(n, t) for n, t in block["totals"].items()]), "### Comparison\n", table(comparison_rows(block))]
        out += ["Critical failure without a partner to compare with: %s, %s.\n" % (c["new"], ", ".join(c["critical_unpaired"])) for c in block["comparisons"] if c.get("critical_unpaired")]
        if block.get("agreement"):
            a = block["agreement"]
            out.append("Agreement of the first two markers on %d replies: statements %s, wrong statements %s, usable %.2f points apart on average.\n" % (
                a["replies"], ratio(a["statements_same"]), ratio(a["must_not_same"]), a["usable_apart"]))
        people = {n: t["human"] for n, t in block["totals"].items() if t["human"]}
        if people:
            out += ["### People\n", table([["Configuration", *LEVELS, "Asked for"]] + [[n, *[h[k] for k in LEVELS], h["of"]] for n, h in people.items()])]
    out += ["## Per skill\n", table([["Skill", "Class", "Rests on"]] + [[s, v["class"], v["basis"]] for s, v in r["skills"].items()])]
    if r["faults"]:
        out += ["## Incomplete or faulty\n"] + ["- %s\n" % f for f in r["faults"]]
    return "\n".join(out)

def report_csv(r):
    rows = [["set", "case", "configuration", "state", "share", "usable", "critical_failure", "words"]]
    return csv_text(rows + [[s, i, c, v["state"], v["share"], v["usable"], v["critical"], v["words"]]
                            for s, b in r["sets"].items() for i, by in b["cases"].items() for c, v in by.items()])

def retests(evals):
    """Later comparisons that rank whole answers: what each `retest.json` under results names, counted from the marks beside it. They give no class."""
    out = {}
    for f in sorted((evals / "results").glob("*/retest.json")):
        info = read(f)
        marks = {}
        for name in info["marks"]:
            for task, readers in read(f.parent / name).items():
                marks.setdefault(task, []).extend(v["rank"] for v in readers.values() if isinstance(v, dict) and "rank" in v)
        for skill, t in info["skills"].items():
            ranks = [k for task in t["tasks"] for k in marks.get(task, []) if t["version"] in k and info["against"] in k]
            lost = [task for task in t["tasks"] if not any(t["version"] in k and info["against"] in k for k in marks.get(task, []))]
            if lost:
                raise Problem("%s: %s has no ranking of %s against %s in %s" % (f, skill, t["version"], info["against"], ", ".join(lost)))
            out.setdefault(skill, []).append({"date": info["date"], "version": t["version"], "against": info["against"], "tasks": len(t["tasks"]),
                                              "preferred": sum(k.index(t["version"]) < k.index(info["against"]) for k in ranks), "of": len(ranks)})
    return out

def retest_text(found):
    return "; ".join("%s: %s preferred to %s in %d of %d readings, %d task%s" % (
        t["date"], t["version"], t["against"], t["preferred"], t["of"], t["tasks"], "" if t["tasks"] == 1 else "s") for t in found) or "no"

def coverage(root, evals, profiles, case_paths):
    """Every skill of the library with what is stored about it. Older runs are listed, but only benchmark runs give a class."""
    plugins, rows, runs = library(root), {}, [Run(p) for p in find_runs([evals / "results"])]
    if not plugins:
        raise Problem("no skill found under %s/plugins" % root)
    records = [r for run in runs for r in skill_records(run, score(run))]
    bench, routing = load_cases(case_paths), []
    for f in sorted((evals / "ask").glob("requests*.json")):
        routing += [x.get("expect") for x in read(f)["requests"]]
    routing += [x["expect"] for x in read(evals / "triggering.json")["cases"]] if (evals / "triggering.json").exists() else []
    stored = [p for p in (evals / "results").rglob("run-*") if p.is_dir()]
    policy, again = read(HERE / "policy.json"), retests(evals)
    for skill, plugin in plugins.items():
        names = {skill, skill.partition("-")[2]}
        folders = [p for p in (evals / skill).iterdir() if p.is_dir()] if (evals / skill).is_dir() else []
        own = [p.relative_to(evals / "results").parts for p in stored]
        own = [p for p in own if names & {re.sub(r"^\d{4}-\d\d-\d\d-", "", part) for part in p}]
        mine = [r for r in records if r["skill"] == skill]
        c = classify(mine, policy)
        dates = [p[0][:10] for p in own] + ([c["last"]] if c["last"] else []) + [t["date"] for t in again.get(skill, [])]
        rows[skill] = {"plugin": plugin, "profile": profile_of({"skill": skill, "category": None}, profiles, plugins), "case_folders": len(folders),
                       "bench_cases": sum(b["skill"] == skill for b in bench), "routing_requests": sum(skill in (e if isinstance(e, list) else [e]) for e in routing),
                       "runs_stored": len(own) + 2 * len(mine), "configurations": sorted({p[-2] for p in own} | {r[k] for r in mine for k in ("new", "old")}),
                       "class": c["class"], "rests_on": c["basis"], "tried_again": again.get(skill, []), "last_evaluation": max(dates, default="never")}
    return rows

def coverage_rows(rows):
    head = ["Skill", "Plugin", "Profile", "Case folders", "Benchmark cases", "Routing requests", "Runs stored", "Configurations compared", "Class", "Rests on", "Tried again", "Last evaluation"]
    return [head] + [[s, v["plugin"], v["profile"] or "none", v["case_folders"], v["bench_cases"], v["routing_requests"], v["runs_stored"],
                      ", ".join(v["configurations"]) or "none", v["class"], v["rests_on"], retest_text(v.get("tried_again", [])), v["last_evaluation"]] for s, v in rows.items()]

STYLE = """:root{color-scheme:light dark;--line:#8886;--soft:#8881}body{font:16px/1.5 system-ui,sans-serif;margin:2rem auto;max-width:76rem;padding:0 1rem;
background:Canvas;color:CanvasText}table{border-collapse:collapse;font-size:.875rem}th,td{border:1px solid var(--line);padding:.35rem .6rem;text-align:left;
vertical-align:top}th{background:var(--soft)}.wide{overflow-x:auto;margin:1rem 0}h2{margin-top:2.5rem;border-top:2px solid var(--line);padding-top:1rem}"""

def html_table(rows, caption):
    line = lambda tag, r: "<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, html.escape(str(c)), tag.split()[0]) for c in r)
    return '<div class="wide" tabindex="0"><table><caption>%s</caption><thead>%s</thead><tbody>%s</tbody></table></div>' % (
        html.escape(caption), line('th scope="col"', rows[0]), "".join(line("td", r) for r in rows[1:]))

def dashboard(reports, cover, date, commit):
    counts = [[k, sum(v["class"] == k for v in cover.values())] for k in CLASSES]
    body = ["<h1>Benchmark of the skills</h1><p>Made on %s from the stored results at commit %s. Generated by evals/bench/bench.py; do not edit.</p>" % (
        html.escape(date), html.escape(commit)), "<p>Signs: %s.</p>" % ", ".join("%s %s" % (s, w) for w, s in SIGNS.items()), "<h2>Skills by class</h2>",
        html_table([["Class", "Skills"]] + counts, "How many of the %d skills are in each class" % len(cover))]
    for r in reports:
        body.append("<h2>%s</h2><p>Runs of %s. Model: %s. %s</p>" % (html.escape(r["folder"]), html.escape(r["about"]["date"]), html.escape(r["about"]["model"] or "not recorded"), html.escape(r["standing"])))
        for name, block in r["sets"].items():
            body += [html_table([COLUMNS] + [total_row(n, t) for n, t in block["totals"].items()], "Set %s: results" % name),
                     html_table(comparison_rows(block), "Set %s: comparison on common cases" % name)]
        body += ["<p>Faults: %s</p>" % html.escape("; ".join(r["faults"]) or "none")]
    if not reports:
        body.append("<h2>Results</h2><p>No benchmark results are stored yet.</p>")
    body += ["<h2>Every skill</h2>", html_table(coverage_rows(cover), "What is stored about each skill")]
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Benchmark of the skills</title><style>%s</style></head><body>%s</body></html>\n' % (STYLE, "\n".join(body))

# ---------- blind sheets ----------
def make_blind(run, set_name, name, seed):
    """Shuffle the replies of each case. Returns the sheet for the marker and the key, which stays away from the marker."""
    replies = {c: run.replies(c, set_name) for c in run.configs}
    sheet, letters = [], {}
    for case in run.of_set(set_name):
        there = [c for c in run.configs if replies[c][case["id"]][0] == "ok"]
        random.Random("%s/%s/%s" % (seed, name, case["id"])).shuffle(there)
        letters[case["id"]] = dict(zip(LETTERS[-len(there):] if there else "", there))
        sheet.append({"id": case["id"], "request": case["request"], "context": case["context"], "material": case["material"], "files": [p.name for p in case["files"]],
                      "key": case["key"], "must_not": [m["text"] for m in case["must_not"]], **case["notes"],
                      "replies": {x: replies[c][case["id"]][1] for x, c in letters[case["id"]].items()}})
    return sheet, {"seed": seed, "letters": letters}

def human_form(sheet, set_name, person):
    text = [(HERE / "human-form.md").read_text(encoding="utf-8").split("\n---\n")[0], "\nForm of: %s. Set: %s.\n" % (person, set_name)]
    for s in sheet:
        text += ["\n# %s\n\n## The request\n\n%s\n" % (s["id"], s["request"]), "\n## The material\n\n%s\n" % (s["material"] or "Files: " + ", ".join(s["files"]))]
        text += ["\n## Reply %s for %s\n\n%s\n" % (x, s["id"], t) for x, t in s["replies"].items()]
    return "".join(text), csv_text([["id", "reply", "level", "reasons", "minutes"]] + [[s["id"], x, "", "", ""] for s in sheet for x in s["replies"]])

def read_form(path):
    out, errors = {}, []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            level = {**{k.lower(): k for k in LEVELS}, "cannot judge": "no answer"}.get((r.get("level") or "").strip().lower())
            minutes = (r.get("minutes") or "").strip().replace(",", ".")
            if not level:
                errors.append("line %d (%s %s): level %r is not one of: %s" % (n, r.get("id"), r.get("reply"), r.get("level"), ", ".join(LEVELS)))
            elif not (r.get("reasons") or "").strip():
                errors.append("line %d (%s %s): no reason given" % (n, r["id"], r["reply"]))
            elif minutes and not re.fullmatch(r"\d+(\.\d+)?", minutes):
                errors.append("line %d (%s %s): minutes %r is not a number" % (n, r["id"], r["reply"], r["minutes"]))
            elif r["reply"] in out.get(r["id"], {}):
                errors.append("line %d: %s %s stands twice" % (n, r["id"], r["reply"]))
            else:
                out.setdefault(r["id"], {})[r["reply"]] = {"level": level, "reasons": r["reasons"].strip(), "minutes": float(minutes) if minutes else None}
    return out, errors

# ---------- commands ----------
def cmd_validate(a, profiles):
    faults, plugins = [], library(a.library)
    cases = load_cases(a.cases, faults)
    errors, warnings = check_cases(cases, profiles, {**companions(a.library), **plugins} if plugins else plugins)
    for skill, plugin in plugins.items():
        if profiles and not profile_of({"skill": skill, "category": None}, profiles, plugins):
            errors.append("%s (%s): no profile" % (skill, plugin))
    runs = find_runs(a.results)
    for folder in runs:
        run = Run(folder, a.run_cases)
        same, notes = same_replies(run)
        for f in score(run)["faults"] + same:
            errors.append("%s: %s" % (folder.name, f))
        warnings += ["%s: %s" % (folder.name, n) for n in notes]
    for w in warnings:
        print("warning:", w)
    for e in faults + errors:
        print("error:", e)
    if not cases:
        errors.append("no case to check")
        print("error: no case to check")
    print("%d cases, %d results folders: %s" % (len(cases), len(runs), "%d errors" % len(faults + errors) if faults + errors else "valid"))
    return 1 if faults + errors else 0

def cmd_prepare(a, profiles):
    cases, out = [c for c in load_cases(a.cases) if c["set"] == a.set], pathlib.Path(a.out)
    if not cases:
        raise Problem("no case in the set %s" % a.set)
    bad = ["%s: %s" % (c["id"], t) for c in cases for t in leaks(c)] + ["%s names no skill" % c["id"] for c in cases if a.role == "explicit" and not c["skill"]]
    if bad or (a.role != "native" and not a.skills):
        raise Problem("; ".join(bad) or "--skills is needed: the folder of the installed skills")
    if out.exists() and any(out.iterdir()):
        raise Problem("%s is not empty" % out)
    entries = []
    for c in cases:                                         # only what the user typed and attached; never the key
        entries.append({k: c[k] for k in ("id", "request", "context", "material") if c[k]})
        if a.role == "explicit":
            entries[-1]["skill"] = c["skill"]
        if c["files"]:
            shutil.copytree(c["folder"] / "files", out / "files" / c["id"])
            entries[-1]["files"] = sorted("files/%s/%s" % (c["id"], p.relative_to(c["folder"] / "files")) for p in c["files"])
    write(out / "input.json", entries)
    text = (HERE / "run-prompts" / (a.role + ".md")).read_text(encoding="utf-8") + (HERE / "run-prompts" / "every-run.md").read_text(encoding="utf-8")
    for k, v in {"n": len(cases), "skills": pathlib.Path(a.skills).resolve() if a.skills else "", "out": "%s_%s.json" % (a.name or a.role, a.set)}.items():
        text = text.replace("{%s}" % k, str(v))
    write(out / "prompt.md", text)
    print("Nothing was run. Give prompt.md and this folder to a fresh session, then store the replies as replies/%s_%s.json" % (a.name or a.role, a.set))
    return 0

def cmd_blind(a, profiles):
    run = Run(a.run, a.cases)
    for name in run.info["sets"]:
        sheet, key = make_blind(run, name, a.marker, a.seed)
        for path, data in (("sheets/%s_%s.json" % (name, a.marker), sheet), ("keys/%s_%s.json" % (name, a.marker), key)):
            if (run.folder / path).exists():
                raise Problem("%s exists; marks may already rest on it" % (run.folder / path))
            write(run.folder / path, data)
        telling = sum(bool(re.search(r"SKILL\.md|(?<![\w-])(?:%s)(?![\w-])" % "|".join(map(re.escape, library(a.library) or ["SKILL.md"])), t)) for s in sheet for t in s["replies"].values())
        print("%s: %d replies name a skill, so a marker could guess the configuration" % (name, telling))
    print("Give the marker the sheet, the files and run-prompts/marker.md. Keep keys/ away.")
    return 0

def cmd_score(a, profiles):
    run = Run(a.run, a.cases)
    if not (run.folder / "policy.json").exists():
        write(run.folder / "policy.json", run.policy)       # the thresholds in force stay with the run
    result = score(run)
    write(run.folder / "score.json", result)
    for name, b in result["sets"].items():
        print("\n%s\n%s\n%s" % (name, table([COLUMNS] + [total_row(n, t) for n, t in b["totals"].items()]), table(comparison_rows(b))))
    for f in result["faults"]:
        print("fault:", f)
    print(standing(evidence(run, result)))
    return 1 if result["faults"] else 0

def cmd_compare(a, profiles):
    run, blocks = Run(a.run, a.cases), False
    for c in (a.new, a.old):
        if c not in run.configs:
            raise Problem("unknown configuration %s; there are %s" % (c, ", ".join(run.configs)))
    result, few = score(run), False
    gaps = [g for g in evidence(run, result) if not any(g.startswith(x + " ") for x in run.configs if x not in (a.new, a.old))]
    for name, b in result["sets"].items():
        c = compare(b["cases"], a.new, a.old, run.policy)
        print("%s\n%s" % (name, table(comparison_rows({"comparisons": [c]}))))
        print("critical failures: new %s; old %s. left out: %s\n" % tuple(", ".join(c[k]) or "none" for k in ("critical_failures", "critical_failures_old", "left_out")))
        if c.get("critical_unpaired"):
            print("critical failures of %s without a partner to compare with: %s\n" % (a.new, ", ".join(c["critical_unpaired"])))
        blocks |= c["blocks"]
        few |= c["verdict"] == "too few cases"
    print(standing(gaps))
    if not a.gate:
        return 0
    word = "BLOCKS" if blocks else "NOT VERIFIED" if gaps or few else "does not block"
    print("Gate: %s%s" % (word, ", too few cases" if few and not blocks else ""))
    return 1 if blocks else 2 if gaps or few else 0

def cmd_regrade(a, profiles):
    runs, bad = find_runs(a.results), 0
    if not runs:
        print("nothing to regrade")
    for folder in runs:
        stored = folder / "score.json"
        diffs = differences(read(stored), json.loads(json.dumps(score(Run(folder, a.cases))))) if stored.exists() else ["no score.json is stored"]
        print("%s: %s" % (folder.name, "%d differences" % len(diffs) if diffs else "same as stored"))
        for d in diffs[:20]:
            print("  " + d)
        bad += bool(diffs)
    return 1 if bad else 0

def cmd_report(a, profiles):
    r = build_report(Run(a.run, a.cases))
    out = pathlib.Path(a.out or a.run)
    for name, data in (("report.md", report_markdown(r)), ("report.json", r), ("report.csv", report_csv(r))):
        write(out / name, data)
    return 0

def cmd_coverage(a, profiles):
    rows = coverage(a.library, EVALS if a.evals is None else pathlib.Path(a.evals), profiles, a.cases)
    done = sum(v["class"] != "Not evaluated" for v in rows.values())
    text = "# What is known about each skill\n\nGenerated by evals/bench/bench.py on %s from the stored results; do not edit.\n\n%d skills, %d with a class from benchmark runs. `Not evaluated` is a normal value: it says that no comparison allows a statement, not that the skill is bad. Older runs under evals/results are counted, but they were marked by other rules and give no class. `Tried again` shows later comparisons on new tasks, where readers ranked whole answers: they do not change the class, and where they are newer than it, read them first.\n\n%s" % (
        a.date, len(rows), done, table(coverage_rows(rows)))
    if not a.out:
        print(text)
    for name, data in (("coverage.md", text), ("coverage.json", rows), ("coverage.csv", csv_text(coverage_rows(rows)))) if a.out else ():
        write(pathlib.Path(a.out) / name, data)
    return 0

def cmd_dashboard(a, profiles):
    git = lambda *args: subprocess.run(["git", "-C", str(HERE), *args], capture_output=True, text=True).stdout.strip()
    commit = (git("rev-parse", "HEAD") or "unknown") + (" with changes that are not committed" if git("status", "--porcelain", "--", str(EVALS)) else "")
    cover = coverage(a.library, EVALS if a.evals is None else pathlib.Path(a.evals), profiles, a.cases)
    write(a.out, dashboard([build_report(Run(f, a.run_cases)) for f in find_runs(a.results)], cover, a.date, commit))
    return 0

def cmd_human(a, profiles):
    run, bad = Run(a.run, a.cases), 0
    for name in run.info["sets"]:
        base = run.folder / "human" / ("%s_%s" % (name, a.person))
        if a.read:
            marks, errors = read_form(base.with_suffix(".csv"))
            for e in errors:
                print("%s.csv, %s" % (base.name, e))
            if not errors:
                write(base.with_suffix(".json"), marks)
            bad += len(errors)
            continue
        if base.with_suffix(".csv").exists():
            raise Problem("%s.csv exists" % base)
        sheet, key = make_blind(run, name, "human-" + a.person, a.seed)
        text, form = human_form(sheet, name, a.person)
        for path, data in ((base.with_suffix(".md"), text), (base.with_suffix(".csv"), form), (run.folder / "keys" / ("%s_human-%s.json" % (name, a.person)), key)):
            write(path, data)
    if a.read and a.person not in run.info.get("people", []):
        print("Add %r to \"people\" in run.json, so that score counts this form." % a.person)
    return 1 if bad else 0

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profiles", default=str(HERE / "profiles.json"), help="task profiles; another library brings its own file")
    ap.add_argument("--library", default=str(EVALS.parent), help="folder that holds plugins/")
    sub = ap.add_subparsers(dest="command", required=True)
    own = [str(p) for p in sorted((HERE / "cases").glob("*")) if p.is_dir() or p.suffix == ".json"]
    for name, run in (("validate", cmd_validate), ("coverage", cmd_coverage), ("prepare", cmd_prepare), ("blind", cmd_blind), ("score", cmd_score), ("compare", cmd_compare),
                      ("regrade", cmd_regrade), ("report", cmd_report), ("dashboard", cmd_dashboard), ("human", cmd_human)):
        p = sub.add_parser(name)
        p.set_defaults(run_command=run)
        if name in ("blind", "score", "compare", "report", "human"):
            p.add_argument("run", help="a results folder with run.json")
        if name in ("validate", "regrade", "dashboard"):
            p.add_argument("results", nargs="*", default=[str(EVALS / "results")], help="results folders, or a folder that holds them")
        p.add_argument("--cases", nargs="+", default=own if name in ("validate", "coverage", "prepare", "dashboard") else None, help="case files or folders of cases")
        if name in ("validate", "dashboard"):
            p.add_argument("--run-cases", nargs="+", help="cases of the results folders, where they are not in evals/bench/cases")
        if name in ("coverage", "report", "dashboard", "prepare"):
            p.add_argument("--out", required=name in ("dashboard", "prepare"))
        if name in ("coverage", "dashboard"):
            p.add_argument("--evals", help="the evals folder, where it is not the one of this file")
            p.add_argument("--date", default=datetime.date.today().isoformat())
        if name in ("blind", "human"):
            p.add_argument("--seed", type=int, default=1)
            p.add_argument("--marker" if name == "blind" else "--person", required=True)
    sub.choices["prepare"].add_argument("role", choices=ROLES)
    sub.choices["prepare"].add_argument("--set", required=True, choices=SETS)
    sub.choices["prepare"].add_argument("--skills", help="folder of the installed skills; for previous, that of the earlier release")
    sub.choices["prepare"].add_argument("--name", help="name of the configuration in run.json, where it is not the role")
    sub.choices["compare"].add_argument("new")
    sub.choices["compare"].add_argument("old")
    sub.choices["compare"].add_argument("--gate", action="store_true", help="exit 1 when the result blocks a release, 2 when the run is incomplete or has too few cases to tell")
    sub.choices["human"].add_argument("--read", action="store_true", help="read the filled form back")
    a = ap.parse_args(argv)
    try:
        return a.run_command(a, read(a.profiles)["profiles"])
    except Problem as e:
        print("error:", e)
        return 1

if __name__ == "__main__":
    sys.exit(main())
