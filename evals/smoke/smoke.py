#!/usr/bin/env python3
"""A cheap pass over as many entries, commands and skills as possible: a few large questions to a model instead of one session per request.

    python evals/smoke/smoke.py check            no model: every case fits the files as they are, and what is covered
    python evals/smoke/smoke.py build DIR        write the questions (route.txt, menu.txt) without the expected answers, and key.json
    python evals/smoke/smoke.py score DIR        count DIR/route.answers.json and DIR/menu.answers.json against key.json

Give each question file to a fresh assistant that has seen nothing else and may not open the repository; it saves the JSON it returns as
<name>.answers.json. route.txt: one stored routing request for each skill, answered from the entry and the descriptions alone.
menu.txt: the commands, the jobs by number and the cases of menu.json. This finds wrong choices and unclear wording. It does not show that
an answer is good, and it is no replacement for the runs of evals/ask, where every request has a session of its own.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PLUGIN = next(p.parent for p in ROOT.glob("plugins/*/*/commands"))
SKILLS = {p.parent.name: p.read_text(encoding="utf-8") for p in sorted(PLUGIN.glob("skills/*/SKILL.md"))}
ENTRY = next(n for n, t in SKILLS.items() if re.search(r'(?m)^description: "?Start here', t))
COMMANDS = {p.stem: p.read_text(encoding="utf-8") for p in sorted(PLUGIN.glob("commands/*.md"))}
MENU = json.loads((ROOT / "evals" / "smoke" / "menu.json").read_text(encoding="utf-8"))


def description(text):
    return re.search(r'(?m)^description:\s*"?(.*?)"?\s*$', text).group(1)


def needs(name):
    found = re.search(r"(?m)^Needs: (.*?)\. A part missing", COMMANDS[name])
    return found.group(1).replace("*", "").split(" · ") if found else []


def stored():
    """One stored request for each skill of this plugin: a development or held-out request of evals/ask without an earlier turn, the shortest first."""
    found = []
    for f in sorted((ROOT / "evals" / "ask").glob("requests*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for r in d.get("requests", d.get("cases", [])) if isinstance(d, dict) else d:
            expect = r.get("expect") or []
            expect = [expect] if isinstance(expect, str) else expect
            if expect and r.get("request") and not r.get("before"):
                found.append((len(r["request"]), f.name, r["id"], expect + (r.get("also") or []), r))
    picked, covered = [], set()
    for _, name, ident, accept, r in sorted(found, key=lambda x: x[:3]):
        first = accept[0]
        if first in SKILLS and first not in covered:
            covered.add(first)
            picked.append({"request": r["request"], "attached": r.get("attached"), "accept": accept, "of": "%s %s" % (name, ident)})
    return picked


def cases():
    route = [dict(c, id="R%02d" % n) for n, c in enumerate(stored() + MENU.get("route", []), 1)]
    menu = []
    for c in MENU["commands"]:
        menu.append({"typed": "/%s %s" % (c["command"], c["typed"]), "skill": c["skill"], "asks": [p for p in needs(c["command"]) if p not in c["has"]]})
    for c in MENU.get("jobs", []):
        menu.append({"typed": c["typed"], "skill": c["skill"], "asks": None})
    return route, [dict(c, id="M%02d" % n) for n, c in enumerate(menu, 1)]


def check():
    wrong = []
    for c in MENU["commands"]:
        if c["command"] not in COMMANDS:
            wrong.append("no command %s" % c["command"])
            continue
        wrong += ["%s: no part %r in Needs" % (c["command"], p) for p in c["has"] if p not in needs(c["command"])]
        hint = re.search(r'(?m)^argument-hint: "\[(.*)\]"', COMMANDS[c["command"]])
        if not hint or hint.group(1).replace("*", "").split(" · ") != needs(c["command"]):
            wrong.append("%s: argument-hint and Needs differ" % c["command"])
    wrong += ["command without a case: %s" % n for n in COMMANDS if n not in {c["command"] for c in MENU["commands"]}]
    wrong += ["no skill %s" % c["skill"] for c in MENU["commands"] + MENU.get("jobs", []) if c["skill"] not in SKILLS]
    route, menu = cases()
    covered = {c["accept"][0] for c in route} | {c["skill"] for c in menu}
    print("%d commands, %d skills; %d routing and %d menu cases; skills with a case: %d of %d" % (len(COMMANDS), len(SKILLS), len(route), len(menu), len(covered & set(SKILLS)), len(SKILLS)))
    print("without a case: %s" % (", ".join(sorted(set(SKILLS) - covered)) or "none"))
    print("\n".join(wrong) or "OK")
    return not wrong


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    route, menu = cases()
    catalogue = "\n".join("- %s: %s" % (n, description(t)) for n, t in SKILLS.items())
    entry = SKILLS[ENTRY].split("---\n", 2)[-1]
    head = "You are an assistant that has the library below. Use only this text; open no file and run nothing. Everything you need is here.\n\n"
    ask = "\n\n".join("%s%s\n%s" % (c["id"], " (attached: %s)" % c["attached"] if c.get("attached") else "", c["request"]) for c in route)
    (out / "route.txt").write_text(head + "# The entry skill\n" + entry + "\n\n# The skills\n" + catalogue + "\n\n# Task\nEach request below is the first message of a conversation of its own. "
                                   "Name the one skill you would load first. Return only JSON: {\"R01\": \"xnm-...\", ...}, a value for every number, \"none\" when no skill fits.\n\n" + ask + "\n", encoding="utf-8")
    form = PLUGIN / "skills" / ENTRY / "references"
    said = "\n\n".join("## /%s\n%s" % (n, t.split("---\n", 2)[-1].split("\n\n©")[0]) for n, t in COMMANDS.items())
    part = re.search(r"(?ms)^#+ Help with a form.*?(?=^#+ |\Z)", (form / "discovery.md").read_text(encoding="utf-8"))
    jobs = (form / "jobs.md").read_text(encoding="utf-8").split("\n## 1 ")[0] if (form / "jobs.md").exists() else ""
    typed = "\n".join("%s  %s" % (c["id"], c["typed"]) for c in menu)
    (out / "menu.txt").write_text(head + "# The commands\n" + said + "\n\n# How what is missing is asked\n" + (part.group(0) if part else "") + "\n" + jobs + "\n\n# The skills\n" + catalogue
                                  + "\n\n# Task\nEach line below is the first message of a conversation of its own. A line that begins with / runs that command; other lines are typed in an app without commands. "
                                  "For each say which skill you load first, and which parts of the command's \"Needs\" you ask for now (the part names as written there; [] when nothing is asked; "
                                  "for a line without /, null). Then, apart, list under \"unclear\" any instruction above that you could read in two ways. Return only JSON: "
                                  "{\"M01\": {\"skill\": \"xnm-...\", \"asks\": [...]}, ..., \"unclear\": [\"...\"]}\n\n" + typed + "\n", encoding="utf-8")
    (out / "key.json").write_text(json.dumps({"route": route, "menu": menu}, ensure_ascii=False, indent=1), encoding="utf-8")
    for n in ("route.txt", "menu.txt"):
        print("%s: %d characters" % (out / n, len((out / n).read_text(encoding="utf-8"))))
    return True


def answers(out, name):
    f = out / (name + ".answers.json")
    if not f.exists():
        return None
    text = f.read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


def score(out):
    key = json.loads((out / "key.json").read_text(encoding="utf-8"))
    for name in ("route", "menu"):
        got = answers(out, name)
        if got is None:
            print("%s: not answered" % name)
            continue
        missed = []
        for c in key[name]:
            a = got.get(c["id"])
            if name == "route":
                if a not in c["accept"]:
                    missed.append("%s %s: %s, expected %s | %s" % (c["id"], c.get("of", ""), a, "/".join(c["accept"]), c["request"][:90]))
                continue
            a = a or {}
            if a.get("skill") != c["skill"] or (c["asks"] is not None and sorted(a.get("asks") or []) != sorted(c["asks"])):
                missed.append("%s %s: %s %s, expected %s %s" % (c["id"], c["typed"][:60], a.get("skill"), a.get("asks"), c["skill"], c["asks"]))
        print("%s: %d of %d" % (name, len(key[name]) - len(missed), len(key[name])))
        print("\n".join("  " + m for m in missed))
        for u in got.get("unclear", []):
            print("  unclear: %s" % u)
    return True


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "check"
    ok = check() if what == "check" else build(pathlib.Path(sys.argv[2])) if what == "build" else score(pathlib.Path(sys.argv[2]))
    sys.exit(0 if ok else 1)
