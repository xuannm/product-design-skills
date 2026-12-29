#!/usr/bin/env python3
"""Check what the workflows say about things that can be missing: references/missing.md of each skill that holds workflows.

    python tools/check_dependencies.py        exit code 1 on any problem

The table of capabilities there is the one place where a dependency is described: kind, how much it is needed, who provides it, what is done without
it, what must not be claimed then, and which steps are taken up when it arrives. The check reads that table and the workflow files, not the wording:
- kinds, words for "needed", states and words for "how far it got" are those of the contract below, which both libraries of this family share
- every ID stands once; every skill exists here or in docs/companion.json; every step exists
- a skill of another plugin or of the companion library that a step uses is declared, for that step
- what is required or conditional has a way on, a claim that is ruled out, and steps to go on with; what is optional never blocks
- the way on does not name the missing skill itself, and nothing starts a skill that runs workflows, which would be a circle
- SKILL.md leads to the file

This is a check of what is written. It cannot see what is installed for a user, and it does not show that an assistant tells the user what was missing.
The cases in evals/fallback ask for that. The same file is used in both libraries. Python standard library only.
"""
import importlib.util, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_workflows", ROOT / "tools" / "check_workflows.py")
workflows = importlib.util.module_from_spec(spec)
spec.loader.exec_module(workflows)
KINDS = ("skill", "evidence", "tool")
NEEDED = ("required", "conditional", "optional")
STATES = ("available", "missing", "inaccessible", "incompatible", "unknown", "not applicable")
REACHED = ("complete", "complete with limits", "partial", "blocked", "awaiting input", "not checked", "not applicable")
COLUMNS = ["Capability", "Kind", "Needed", "Provided by", "Without it", "Never claimed then", "Go on with"]
STOPS = re.compile(r"\b(block|stop|hold back|cannot go on)", re.I)


def tables(text):
    """[(columns, rows)] of all tables."""
    out, block = [], []
    for line in text.split("\n") + [""]:
        if line.startswith("|"):
            block.append(line)
        elif block:
            cols, rows = workflows.table("\n".join(block))
            out.append((cols, rows))
            block = []
    return out


def steps_of(cell):
    """[(workflow ID, step)] of a cell such as "WF-03 S2, S5; WF-04 S3"."""
    out, wid = [], ""
    for m in re.finditer(r"((?:[A-Z]+-)?WF-\d{2})|\b(S\d+)\b", cell):
        wid = m.group(1) or wid
        out += [(wid, m.group(2))] if m.group(2) else []
    return out


def check_words(found, title, words):
    given = [re.sub("`", "", r[0]) for cols, rows in found if cols and cols[0] == title for r in rows]
    known = set(NEEDED) | set(REACHED) if title == "Word" else set(words)
    return ["the table '%s' lacks: %s" % (title, w) for w in sorted(known - set(given))] + ["'%s' is no word of the contract" % w for w in given if w not in known]


def check_file(text, steps, skills, runners, outside):
    """Problems of one missing.md. steps: {workflow ID: {step: its skills}}; skills: all that may be named; outside: those that can be missing."""
    found, out = tables(text), []
    out += check_words(found, "Word", ()) + check_words(found, "State", STATES)
    rows = next((r for c, r in found if c == COLUMNS), None)
    if not rows:
        return out + ["no table with the columns: %s" % " | ".join(COLUMNS)]
    seen, declared = set(), {}
    for r in rows:
        who = re.sub("`", "", r[0]) or "a row without a name"
        say = lambda m: out.append("%s: %s" % (who, m))
        if len(r) != len(COLUMNS):
            say("%d cells instead of %d" % (len(r), len(COLUMNS)))
            continue
        _, kind, needed, provider, without, never, go_on = r
        word, _, condition = (x.strip() for x in needed.partition(":"))
        if not re.fullmatch(r"[a-z]+(-[a-z]+)*", who):
            say("the name is not in small letters and hyphens")
        if who in seen:
            say("described twice")
        seen.add(who)
        if kind not in KINDS:
            say("'%s' is no kind; there are: %s" % (kind, ", ".join(KINDS)))
        if word not in NEEDED:
            say("'%s' does not say how much it is needed; there are: %s" % (needed, ", ".join(NEEDED)))
        if (word == "conditional") != bool(condition):
            say("conditional needs its condition behind a colon" if word == "conditional" else "a condition stands behind '%s'" % word)
        names, hands = set(workflows.SKILL.findall(provider)), set(workflows.SKILL.findall(without))
        for n in sorted((names | hands) - set(skills)):
            say("names the skill %s, which exists neither here nor in docs/companion.json" % n)
        for n in sorted((names | hands) & runners):
            say("%s runs workflows itself: a circle" % n)
        if kind == "skill" and not names:
            say("no skill provides it")
        if kind != "skill" and names:
            say("a skill is named as the source of %s" % kind)
        if not provider.strip():
            say("nobody provides it")
        if names & hands:
            say("the way on without it uses %s, which is what is missing" % ", ".join(sorted(names & hands)))
        if not without.strip(" -–—.") or re.fullmatch(r"(?i)none\.?", without.strip()):
            say("no way on without it")
        if word != "optional" and re.fullmatch(r"(?i)[\s–—-]*|none\.?", never.strip()):
            say("does not say what must not be claimed without it")
        if word == "optional" and STOPS.search(without):
            say("it is optional, but its absence stops the work")
        targets = steps_of(go_on)
        if not targets:
            say("no step to go on with")
        for wid, step in targets:
            if step not in steps.get(wid, {}):
                say("goes on with %s %s, which does not exist" % (wid or "a workflow without ID", step))
            elif kind == "skill" and not names & steps[wid][step]:
                say("goes on with %s %s, which uses none of its skills" % (wid, step))
        if kind == "skill":
            for n in names:
                declared.setdefault(n, set()).update(targets)
    for wid, own in sorted(steps.items()):
        for step, used in own.items():
            for n in sorted(used & outside):
                if (wid, step) not in declared.get(n, ()):
                    out.append("%s %s uses %s, which can be missing, but no capability declares it for this step" % (wid, step, n))
    return out


def run(root):
    """All problems as sentences, and the number of capabilities."""
    out, count = [], 0
    files = workflows.workflow_files(root)
    comp = workflows.read(root / "docs" / "companion.json")
    here = {f.parent.name: f.parents[2].name for f in root.glob("plugins/*/*/skills/*/SKILL.md")}
    runners = {f.parent.parent.name for f in files} | {w.get("skill") for w in comp.get("workflows", {}).values()}
    for holder in sorted({f.parent.parent for f in files}):
        path = holder / "references" / "missing.md"
        name = path.relative_to(root).as_posix()
        if not path.exists():
            out.append("%s is missing" % name)
            continue
        steps = {workflows.id_of(f): {s[0]: set(workflows.SKILL.findall(s[1])) for s in workflows.read_steps(f.read_text(encoding="utf-8"))[1]} for f in files if f.parent.parent == holder}
        outside = {n for n, plugin in here.items() if plugin != here[holder.name]} | set(comp.get("skills", {}))
        text = path.read_text(encoding="utf-8")
        out += ["%s: %s" % (name, p) for p in check_file(text, steps, set(here) | set(comp.get("skills", {})), runners, outside)]
        count += next((len(r) for c, r in tables(text) if c == COLUMNS), 0)
        if "references/missing.md" not in (holder / "SKILL.md").read_text(encoding="utf-8"):
            out.append("%s: SKILL.md does not lead to it" % name)
    return out, count


def main():
    problems, count = run(ROOT)
    for p in problems:
        print("FAIL", p)
    print("%d capabilities described: %s. What is installed for a user cannot be seen here." % (count, "ALL PASSED" if not problems else "%d FAILURES" % len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
