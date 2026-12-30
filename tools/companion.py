#!/usr/bin/env python3
"""Record what the companion libraries hold, so that the checks here can follow a name into another library without reading it.

Run: python tools/companion.py [--check] <checkout of a companion library> [<checkout of another one> ...]
     python tools/companion.py --check          without a checkout: only what docs/companion.json can tell
Without --check, give every companion library, the most important one first: the record is written anew.
With --check nothing is written. It fails when the record of a library that was given is out of date, when a skill, command, workflow, plugin or
marketplace has the same name in two of the libraries, or when a script in SHARED differs. A recorded library that was not given is named as not
read. Without any checkout it fails when a script in SHARED is not the recorded one; whether the record is still up to date is then not known.

docs/companion.json holds, for each skill there, its plugin and library, whether it is a general skill and the finding codes it defines; the code tags
of packs; the names of commands; the workflows with name and skill, and their contract, a hash of the fields, headings and columns that all workflow
files there share. tools/check_workflows.py compares it with the contract used here. A hash of each script in SHARED is kept: the check of the session card for
libraries that hold workflows, the reader of project files and the check of handovers for those that ship them. Such a script has to stay the same everywhere, byte for byte.
Run it again whenever a skill, command or workflow is added, renamed or removed in a companion library, or a shared form or script changes.
The formats in contracts/ of a companion library are recorded by a hash too. A copy that a skill here ships, references/contracts/<name>.schema.json, has to
be the recorded one: a new form of a file between libraries is taken over on purpose, not by accident.
It also warns where a file there names something of this library. Only README.md and docs/architecture.md may, and the places listed under
"companion_may_name" in tools/local_checks.json.
The same file is used in every library of this family that has a companion.
"""
import hashlib, importlib.util, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAY_NAME = ("README.md", "docs/architecture.md")
SHARED = ("session_check.py", "project_book.py", "together.py")     # the check of the session card; the reader of project files; handovers between libraries
CODE = re.compile(r"(?:([A-Z]{2,5})-)?([A-Z][A-Z0-9]{1,7})-(\d{2})$")
spec = importlib.util.spec_from_file_location("check_workflows", ROOT / "tools" / "check_workflows.py")
workflows = importlib.util.module_from_spec(spec)
spec.loader.exec_module(workflows)


def workflows_of(there):
    """({ID: name and skill}, contract) of the workflow files in a checkout. Stops when they do not share one contract."""
    found, contracts = {}, {}
    for f in workflows.workflow_files(there):
        text = f.read_text(encoding="utf-8")
        found[workflows.id_of(f)] = {"name": workflows.title(text)[1], "skill": f.parts[-3]}
        contracts.setdefault(workflows.contract_of(text), []).append(f.name)
    if len(contracts) > 1:
        sys.exit("The workflow files of the companion repository do not share one contract, run tools/check_workflows.py there: "
                 + "; ".join("%s: %s" % (c, ", ".join(n)) for c, n in sorted(contracts.items())))
    return found, next(iter(contracts), "")


def shared_scripts(root):
    """{name: hash} of the scripts in SHARED, as they stand in the skills of a checkout. A name that stands twice has to be the same file."""
    out = {}
    for name in SHARED:
        found = {hashlib.sha256(f.read_bytes()).hexdigest() for f in root.glob("plugins/*/*/skills/*/scripts/" + name)}
        out[name] = "missing" if not found else found.pop() if len(found) == 1 else "more than one version"
    return out


def shared_problems(recorded):
    """recorded: {name: hash} of a library with workflows. Empty: no such library, so nothing has to be the same."""
    if not recorded:
        return []
    mine = shared_scripts(ROOT)
    recorded = dict({"session_check.py": "missing"}, **recorded) if set(recorded) - {"project_book.py", "together.py"} else recorded
    return ["%s: %s" % (n, "it is missing in a skill of this repository or of the companion" if "missing" in (mine[n], recorded.get(n, "missing")) else
                        "the copy here is not the one of the companion repository; change it there first and copy it here") for n in SHARED
            if n in recorded and (mine[n] != recorded[n] or not re.fullmatch("[0-9a-f]{64}", mine[n]))]


def contract_problems(recorded):
    """Copies of a format in the skills here, against the hashes that the companion library had when it was recorded."""
    out = []
    for f in sorted(ROOT.glob("plugins/*/*/skills/*/references/contracts/*.schema.json")):
        want, where = recorded.get(f.name), "/".join(f.parts[-4:-3] + f.parts[-1:])
        if want is None:
            out.append("%s is a copy of no format that a companion library holds" % where)
        elif want != hashlib.sha256(f.read_bytes()).hexdigest():
            out.append("%s is not the format of the companion library any more" % where)
    return out


def record_of(there):
    """What one checkout holds."""
    market = json.loads((there / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    config = there / ".git" / "config"
    if (there / ".git").is_file():                       # a second working folder of one repository: its settings stand in the first
        config = pathlib.Path((there / ".git").read_text(encoding="utf-8").split(":", 1)[1].strip()).parent.parent / "config"
    remote = next((l.split()[-1] for l in config.read_text().split("\n") if "url =" in l), "") if config.exists() else ""
    m = re.search(r"github\.com[:/]+([^/]+/[^/.\s]+)", remote)
    out = {"marketplace": market["name"], "repository": m.group(1) if m else "", "skills": {}, "tags": {},
           "commands": sorted(f.stem for f in there.glob("plugins/*/*/commands/*.md"))}
    for f in sorted(there.glob("plugins/*/*/skills/*/SKILL.md")):
        text, name = f.read_text(encoding="utf-8"), f.parent.name
        if name.endswith("-pack"):
            tag = re.search(r"tag \(`([A-Z]{2,5})-", text)
            if tag:
                out["tags"][tag.group(1)] = name + " (companion repository)"
        codes = set()
        for line in text.split("\n"):
            cells = line.split("|")
            if line.startswith("|") and len(cells) > 2:
                c = CODE.match(cells[1].strip())
                if c and not c.group(1) and c.group(2) != "WF":     # WF-01 is the ID of a workflow, no finding code
                    codes.add("%s-%s" % (c.group(2), c.group(3)))
        out["skills"][name] = {"plugin": f.parts[-4], "library": market["name"], "general": "`xnm-<industry>-pack`" in text, "codes": sorted(codes)}
    if (there / "tools" / "renamed.json").exists():
        out["former_skills"] = json.loads((there / "tools" / "renamed.json").read_text(encoding="utf-8"))["skills"]
    if market.get("renames"):
        out["former_plugins"] = sorted(market["renames"])
    if (there / "tools" / "areas.json").exists():
        for a in json.loads((there / "tools" / "areas.json").read_text(encoding="utf-8"))["areas"]:
            for s in a["skills"]:
                out["skills"].get(s, {})["area"] = a["id"]
    formats = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(there.glob("contracts/*.schema.json"))}
    if formats:
        out["contracts"] = formats
    out["workflows"], contract = workflows_of(there)
    shared = shared_scripts(there)
    held = {n: h for n, h in shared.items() if n == "session_check.py" and contract or n != "session_check.py" and h != "missing"}
    if held:
        out["shared"] = held
    if contract:
        out["workflow_contract"] = contract
    return out


def merge(records):
    """One record for all companion libraries. The first one gives its name to the fields `marketplace` and `repository`."""
    out = {"marketplace": records[0]["marketplace"], "repository": records[0]["repository"], "skills": {}, "tags": {}, "commands": [], "workflows": {}, "libraries": []}
    for r in records:
        for part in ("skills", "tags", "workflows"):
            out[part].update(r[part])
        out["commands"] = sorted(set(out["commands"]) | set(r["commands"]))
        out["libraries"].append({"marketplace": r["marketplace"], "repository": r["repository"], "commands": r["commands"],
                                 "plugins": sorted({s["plugin"] for s in r["skills"].values()})})
        if r.get("former_skills"):
            out.setdefault("former_skills", {}).update(r["former_skills"])
        if r.get("former_plugins"):
            out["former_plugins"] = sorted(set(out.get("former_plugins", [])) | set(r["former_plugins"]))
        for n, h in r.get("shared", {}).items():
            if out.setdefault("shared", {}).setdefault(n, h) != h:
                sys.exit("The companion libraries differ in the script %s" % n)
        for part in ("workflow_contract", "contracts"):
            if r.get(part) and out.setdefault(part, r[part]) != r[part]:
                sys.exit("The companion libraries differ in %s" % part)
    return out


def names_of(root):
    market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    return ({"skill " + f.parent.name for f in root.glob("plugins/*/*/skills/*/SKILL.md")} | {"plugin " + x["name"] for x in market["plugins"]}
            | {"command " + f.stem for f in root.glob("plugins/*/*/commands/*.md")} | {"workflow " + workflows.id_of(f) for f in workflows.workflow_files(root)}
            | {"marketplace " + market["name"]})


def out_of_date(old, record):
    """The parts of the stored record that do not agree with one library as it is now."""
    name = record["marketplace"]
    mine = next((x for x in old.get("libraries", []) if x["marketplace"] == name), None)
    if mine is None:
        return ["the library itself, which is not recorded"]
    of = {k for k, v in old["skills"].items() if v.get("library") == name}
    bad = ["skills"] if {k: old["skills"][k] for k in of} != record["skills"] else []
    bad += ["commands"] if mine["commands"] != record["commands"] else []
    bad += ["tags"] if any(old["tags"].get(k) != v for k, v in record["tags"].items()) else []
    bad += ["workflows"] if {k: v for k, v in old["workflows"].items() if v["skill"] in of | set(record["skills"])} != record["workflows"] else []
    bad += ["shared"] if any(old.get("shared", {}).get(n) != h for n, h in record.get("shared", {}).items()) else []
    return bad + [k for k in ("workflow_contract", "contracts") if record.get(k) and old.get(k) != record[k]]


def warn(there, market):
    """Where a file there names something of this library."""
    local = workflows.read(ROOT / "tools" / "local_checks.json").get("companion_may_name", {})
    may = MAY_NAME + tuple(local.get(market, []))
    here = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    names = [here["name"]] + [x["name"] for x in here["plugins"]] + [f.parent.name for f in ROOT.glob("plugins/*/*/skills/*/SKILL.md")]
    pattern = re.compile("(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![\w-]|\.md)", re.I)
    for f in sorted(there.rglob("*")):                    # the skills, scripts and evals there stay free of this field
        name = f.relative_to(there).as_posix()
        if f.is_file() and not name.startswith(may) and ".git" not in f.parts and f.suffix in (".md", ".json", ".py", ".yml", ".yaml", ".csv", ".txt"):
            hit = pattern.search(f.read_text(encoding="utf-8", errors="ignore"))
            if hit:
                print("WARNING %s: %s names %s" % (market, name, hit.group(0)))


def main():
    check, target = "--check" in sys.argv, ROOT / "docs" / "companion.json"
    paths = [pathlib.Path(a).resolve() for a in sys.argv[1:] if a != "--check"]
    old = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    if check and not paths:
        problems = shared_problems(old.get("shared", {})) + contract_problems(old.get("contracts", {}))
        for p in problems:
            print("FAIL", p)
        print("Shared scripts and copied formats against docs/companion.json: %s. A companion library itself was not read." % ("ALL PASSED" if not problems else "%d FAILURES" % len(problems)))
        sys.exit(1 if problems else 0)
    if not paths:
        sys.exit(__doc__)
    records = [record_of(p) for p in paths]
    if check:
        problems, names = [], [names_of(ROOT)] + [names_of(p) for p in paths]
        problems += ["%s exists in two of the libraries" % n for n in sorted(set().union(*names)) if sum(n in x for x in names) > 1]
        for r in records:
            problems += ["docs/companion.json is out of date in '%s' for %s (run this script without --check)" % (k, r["marketplace"]) for k in out_of_date(old, r)]
            problems += shared_problems(r.get("shared", {})) + (contract_problems(r["contracts"]) if "contracts" in r else [])
        for p in problems:
            print("FAIL", p)
        given = {r["marketplace"] for r in records}
        for x in old.get("libraries", []):
            if x["marketplace"] not in given:
                print("NOT READ %s: whether its record is up to date is not known" % x["marketplace"])
        print("Checked against %s: %s" % (", ".join("%d skills of %s" % (len(r["skills"]), r["marketplace"]) for r in records), "ALL PASSED" if not problems else "%d FAILURES" % len(problems)))
        sys.exit(1 if problems else 0)
    out = merge(records)
    lost = {x["marketplace"] for x in old.get("libraries", [])} - {r["marketplace"] for r in records}
    if lost:
        sys.exit("The record would lose %s. Give every companion library, or take it out of docs/companion.json first." % ", ".join(sorted(lost)))
    target.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    for p, r in zip(paths, records):
        warn(p, r["marketplace"])
    print("Recorded %s" % "; ".join("%d skills and %d workflows of %s" % (len(r["skills"]), len(r["workflows"]), r["marketplace"]) for r in records))


if __name__ == "__main__":
    main()
