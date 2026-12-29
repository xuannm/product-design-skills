#!/usr/bin/env python3
"""Numbers of skills and workflows that stand in texts are those of the folders.  Run: python tools/check_counts.py

Read are README.md, SKILLS.md, AGENTS.md, docs/architecture.md and the descriptions in the manifests. Compared are
  - "107 skills" (a figure) anywhere: with the number of skill folders, where a companion library is recorded also with that one's number and the sums, or, under a heading "7 · Design system" of the README, with that area in tools/areas.json;
  - "twelve workflows" or "12 workflows": with the files wf-NN-*.md (or hmi-wf-NN-*.md) of the workflow skill.
Results under evals/results and the CHANGELOG are history and are not read. A number that means something else is written with other words."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}


def inventory(root):
    skills = {f.parent.name for f in root.glob("plugins/*/*/skills/*/SKILL.md")}
    flows = [f for f in root.glob("plugins/*/*/skills/*/references/*wf-[0-9][0-9]-*.md")]
    path = root / "tools" / "areas.json"
    areas = {a["title"]: len(a["skills"]) for a in json.loads(path.read_text(encoding="utf-8"))["areas"]} if path.exists() else {}
    return len(skills), len(flows), areas


def together(root, own):
    """Sums that may also stand in a text: companion libraries as docs/companion.json records them, alone and with this one."""
    path, sums = root / "docs" / "companion.json", {own}
    if path.exists():
        held = {}
        for s in json.loads(path.read_text(encoding="utf-8")).get("skills", {}).values():
            held[s.get("library", "")] = held.get(s.get("library", ""), 0) + 1
        for n in held.values():
            sums |= {x + n for x in sums} | {n}
    return sums


def faults(name, text, skills, flows, areas, also=()):
    bad, here = [], None
    for number, line in enumerate(text.split("\n"), 1):
        head = re.match(r"#+ (?:\d+ · )?(.+)$", line)
        if head:
            here = head.group(1).strip() if head.group(1).strip() in areas else None
        for m in re.finditer(r"(?<![\w.-])(\d+) skills\b", line):
            want = areas[here] if here else skills
            if int(m.group(1)) != want and (here or int(m.group(1)) not in also):
                bad.append("%s:%d says %s, there are %d%s" % (name, number, m.group(0), want, " in " + here if here else ""))
        for m in re.finditer(r"(?<![\w.-])(\d+|%s) workflows\b" % "|".join(WORDS), line, re.I):
            said = int(m.group(1)) if m.group(1).isdigit() else WORDS[m.group(1).lower()]
            if flows and said > 3 and said != flows:                     # "two workflows" speaks of some of them
                bad.append("%s:%d says %s, there are %d" % (name, number, m.group(0), flows))
    return bad


def run(root=ROOT):
    skills, flows, areas = inventory(root)
    files = [root / n for n in ("README.md", "SKILLS.md", "AGENTS.md", "docs/architecture.md", ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")]
    files += sorted(root.glob("plugins/*/*/.claude-plugin/plugin.json")) + sorted(root.glob("plugins/*/*/plugin.json")) + sorted(root.glob("plugins/*/*/README.md")) + sorted(root.glob("plugins/*/*/skills/*-workflows/SKILL.md"))
    bad = []
    for f in files:
        if f.exists():
            bad += faults(str(f.relative_to(root)), f.read_text(encoding="utf-8"), skills, flows, areas, together(root, skills))
    return bad


if __name__ == "__main__":
    found = run()
    print("\n".join(found) if found else "ALL PASSED: %d skills, %d workflows" % inventory(ROOT)[:2])
    sys.exit(1 if found else 0)
