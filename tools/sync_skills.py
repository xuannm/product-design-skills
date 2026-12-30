#!/usr/bin/env python3
"""Write the text that the general skills share, from one place.  Run: python tools/sync_skills.py   (--check to verify only)

The `## Industry` section, which tells a general skill how to find and apply an industry or topic pack, is generated into each
SKILL.md, so that a rule about packs is changed here once and never by hand in dozens of files. The `## The answer` section, how a result
is told, follows it, and in the skills that design also `## Project limits` and `## In real use`, and in those that
review, specify or choose `## Project research`. The `## Level conversion` section
of the review skills that merge or publish findings, and the `## Every problem is a finding` section wherever a skill has it,
are generated the same way. So are the line `user-invocable: false` in the head of every skill but the entry, and the skill index, `references/skill-index.md` of the entry skill.
The skills for writing are built by sources/xnm-ux-writing/build.py and are not touched here. Pack skills have no such section.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
import json as _json
_market = _json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["name"]
ENTRY = _json.loads((ROOT / "tools" / "local_checks.json").read_text(encoding="utf-8"))["entry"]
LIBRARY = " ".join(w.upper() if len(w) <= 3 else w.capitalize() for w in _market.split("-"))

INDUSTRY = (
    "This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, "
    "`Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack "
    "file the user attached, and read its `references/{skill}.md`; if the pack has no such file, read its `references/domain-brief.md`. "
    "Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. "
    "With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would "
    "change the result.")
# How a result is told. In tests on 15 tasks with files (27 December 2026) the same skills gave longer and less usable answers when they
# were started by name than when the navigator, which has these rules, started them.
ANSWER = (
    "- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form "
    "they asked for: a list, a message, a slide, a file.\n"
    "- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. "
    "Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.\n"
    "- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.\n"
    "- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not "
    "be judged.\n"
    "- Close with one next step in one line, as a sentence the user can send back (\"Which cases are missing in this flow?\"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.")
# The same two sections in fewer words, for the research skills. Nothing that decides an answer is left out; the long form stands everywhere else.
INDUSTRY_SHORT = (
    "No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), "
    "find each pack, `xnm-<industry>-pack` or a file the user attached, and apply its `references/{skill}.md`, or else its "
    "`references/domain-brief.md`, on top: the stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, "
    "and list what a specialist should check. Ask once if the industry is unclear and would change the result.")
ANSWER_SHORT = (
    "- The result first, then what to do first, in the user's language and the form asked for. The template is for a full report; otherwise "
    "leave out what is empty or only shows the work.\n"
    "- Nothing wrong: say so plainly. An optional check does not hold up a yes.\n"
    "- Always in: the evidence, risks to safety, privacy or money, contradictions, and what could not be judged.\n"
    "- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.")
SHORT_SKILLS = {"xnm-ab-test-plan", "xnm-behavior-analytics-review", "xnm-card-sorting", "xnm-diary-study", "xnm-discovery-plan", "xnm-findings-presentation",
                "xnm-journey-map-service-blueprint", "xnm-persona-jtbd", "xnm-qualitative-analysis", "xnm-research-repository", "xnm-research-review",
                "xnm-research-synthesis", "xnm-survey-design", "xnm-tree-testing", "xnm-usability-test-plan", "xnm-user-interviews", "xnm-ux-metrics-heart",
                "xnm-ux-statistics"}
# One conversion between the three ways a level is written, so that findings from different skills can be merged.
LEVELS = (
    "Skills write levels in three ways. They are one scale:\n\n"
    "| Published level | Checklist skills and packs | Heuristic scale | Meaning |\n"
    "|---|---|---|---|\n"
    "| Critical | C | 4 | The user is harmed or misled, loses money, data or access, or cannot finish a main task |\n"
    "| Major | M | 3 | A main task is slowed or often goes wrong, or a group of users is excluded |\n"
    "| Minor | m | 2 and 1 | Friction or polish outside the main tasks |\n"
    "| Not reported | – | 0 | Judged not to be a problem |\n\n"
    "Convert every finding to the published level before merging or publishing. When two skills or a pack rate the same problem "
    "differently, keep the higher published level and cite every code. If they judged different conditions (another state, market or group "
    "of users), keep each level with its condition instead. \"To verify\" is a verification state of a finding, not a level.")
LEVEL_SKILLS = {"xnm-review-orchestrator", "xnm-review-publisher", "xnm-heuristic-evaluation"}

# Where a problem goes in a report. The rule stands in docs/conventions.md; this is its text for the skills.
FINDINGS = (
    "- Every problem seen in the material is a row of the findings table. A note, a remark below the table or a list \"worth improving\" is "
    "no place for a problem.\n"
    "- One fault, one row. A second consequence of the same fault goes into the same row: a field without a label has no name for a screen "
    "reader and no larger area to click, which is one row with two consequences. Two faults of one element are two rows.\n"
    "- Leave out an observation when no user can be named for whom the fix changes anything.\n"
    "- A problem that breaks no requirement and no criterion of the standard gets the level **Best practice**. It is counted apart and never "
    "called a failure of the standard.\n"
    "- Order of the table: failures of the standard first, by level, and Best practice last, so that a reader can stop there. An order that "
    "the user prescribes comes first; the rows of one item then follow this order.\n"
    "- \"None found\" stands for an item only when nothing about that item appears anywhere else in the report.\n"
    "- **To verify** is for material that is missing or cannot be read. When the material is there and the required element is not in it, "
    "report the gap with its level.\n"
    "- When the user prescribes a table, every finding goes into that table; a level or verification that has no column goes into the text of "
    "the row.")

# How work on a design treats the technology of a project. One text, so that every skill that designs respects the same file.
LIMITS = (
    "Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical "
    "workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown "
    "one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the "
    "result. An exploration (\"forget the limits\") stays free and says what it would need. How to read, set up or judge it: "
    "`xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its "
    "variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.")
LIMIT_SKILLS = {"xnm-interaction-flow-design", "xnm-states-and-feedback-design", "xnm-microinteraction-design", "xnm-motion-design-spec",
                "xnm-input-and-gesture-design", "xnm-notification-design", "xnm-form-design", "xnm-onboarding-design", "xnm-art-direction",
                "xnm-responsive-adaptive-design", "xnm-visual-hierarchy-design", "xnm-data-visualization-design", "xnm-ideation",
                "xnm-prototype-plan", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-presentation-website", "xnm-component-spec", "xnm-concept-to-system",
                "xnm-design-tokens", "xnm-spec-writer", "xnm-requirements-analysis", "xnm-review-orchestrator", "xnm-design-build-parity"}

# Real use: the states nobody asked for by name. One short text for the skills that make something.
REAL = (
    "After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, "
    "failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a "
    "variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does "
    "not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; "
    "how a state looks and reads: `xnm-states-and-feedback-design`.")
REAL_SKILLS = {"xnm-interaction-flow-design", "xnm-form-design", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-component-spec", "xnm-spec-writer",
               "xnm-prototype-plan", "xnm-notification-design", "xnm-onboarding-design", "xnm-data-visualization-design", "xnm-pattern-library",
               "xnm-responsive-adaptive-design", "xnm-use-case-writer"}

# What the main choices of a design rest on. Silent where a project keeps no research, so that no answer grows because of it.
EVIDENCE = (
    "Look whether the project keeps research: in this conversation, its instructions, its files or their configuration. None: go on, without a question and "
    "without a word about it. Some: look up the few choices this work turns on, usually up to five, and say in half a line each what they rest on: evidence "
    "(IDs, how sure), evidence against it (both sides), another reason such as law, contract, technology or convention, or an assumption. An assumption is no "
    "fault, has no level and holds nothing up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes "
    "part. How to look it up, word it and where it stands: `evidence-for-design.md` in the references of `xnm-research-repository`.")
EVIDENCE_SKILLS = {"xnm-review-orchestrator", "xnm-heuristic-evaluation", "xnm-conversion-review", "xnm-design-critique-session", "xnm-spec-writer",
                   "xnm-requirements-analysis", "xnm-interaction-flow-design", "xnm-information-architecture", "xnm-ideation", "xnm-prioritization"}

INDUSTRY_EXTRA = {
    "xnm-design-benchmark-research": " A pack can also add a platform.",
    "xnm-review-orchestrator": " The pack's file for this skill lists the industry's channels and its own audit and topic skills; pass the "
                           "industry to every skill you run.",
}


WRITING = {"xnm-ux-writing", "xnm-writing-review", "xnm-figma-english-editor"}      # built by sources/xnm-ux-writing/build.py
FOOTER = "\n---\n\n© 2026 xuannm."

# Skills that draw diagrams share one style guide, copied from docs/diagram-style.md into each skill's references folder.
DIAGRAM_SKILLS = ["xnm-business-process-model", "xnm-use-case-model", "xnm-domain-model", "xnm-state-machine-model", "xnm-sequence-model"]


def groups():
    """[(title, [SKILL.md])]: by area where tools/areas.json has them, else by plugin."""
    path = ROOT / "tools" / "areas.json"
    if path.exists():
        found = {f.parent.name: f for f in ROOT.glob("plugins/*/*/skills/*/SKILL.md")}
        return [(a["title"], [found[s] for s in a["skills"] if s in found]) for a in _json.loads(path.read_text(encoding="utf-8"))["areas"]]
    return [(p.name, sorted(p.glob("skills/*/SKILL.md"))) for p in sorted(ROOT.glob("plugins/*/*")) if (p / "skills").is_dir()]


def skill_index():
    """(path, text) of the catalogue for choosing a skill: one line per skill, from the descriptions. It stands with the entry skill
    of the library. It names the skills of this library only."""
    host = [h for n in ("xnm",) for h in sorted(ROOT.glob("plugins/*/*/skills/" + n))]
    if not host:
        return []
    lines = ["# Skill index", "",
             "This file is generated from the descriptions of the skills by `tools/sync_skills.py`. It lists what the library holds, not what is "
             "installed. Read it when the descriptions are not visible or cut short. "
             "\"Not\" names the neighbours that a request may belong to instead."]
    for title, files in groups():
        lines += ["", "## %s" % title, ""]
        for f in files:
            name = f.parent.name
            desc = re.search(r'^description:\s*"?(.*?)"?\s*$', f.read_text(encoding="utf-8"), re.M).group(1)
            head, _, rest = desc.partition(" Not ")
            what = re.split(r"(?<=[.])\s", re.sub(r"\s\([^)]*\)", "", head))[0].rstrip(".")
            what = what if len(what.split()) <= 24 else " ".join(what.split()[:24]).rstrip(",;:") + " …"
            near = [n for n in dict.fromkeys(re.findall(r"(?<![\w-])xnm(?:-[a-z0-9]+)*", rest)) if n != name]
            lines.append("- `%s`: %s%s" % (name, what, ". Not: %s" % ", ".join("`%s`" % n for n in near) if near else ""))
    credit = "© 2026 xuannm. %s. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5" % LIBRARY
    return [(host[0] / "references" / "skill-index.md", "\n".join(lines) + "\n\n---\n\n" + credit + "\n")]


def shared_files():
    """(path, text) of every generated reference file."""
    if not (ROOT / "docs" / "diagram-style.md").exists():
        return skill_index()
    text = (ROOT / "docs" / "diagram-style.md").read_text(encoding="utf-8")
    text = text.replace("This file is the single source: `tools/sync_skills.py` copies it into the `references/` folder of each skill that "
                        "draws diagrams. Edit it here, never in a skill.",
                        "This file is generated from `docs/diagram-style.md` of the library; it is the same in every skill that draws diagrams.")
    out = []
    for skill in DIAGRAM_SKILLS:
        found = list((ROOT / "plugins").glob("*/*/skills/%s" % skill))
        if found:
            out.append((found[0] / "references" / "diagram-style.md", text))
    return out + skill_index()


# The opening sentence of every pack, kept here so that it cannot fall behind when a process plugin is added.
PACK_INTRO = "The general skills of this library are written for any industry."


def hidden(text, name):
    """Only the entry skill stands in the menu of Claude Code; the assistant loads the others when a request or a command needs them."""
    if name == ENTRY:
        return text
    head, rest = text.split("\n---\n", 1)
    return text if "\nuser-invocable: false" in head else head + "\nuser-invocable: false\n---\n" + rest


def render(path):
    name = path.parts[-2]
    text = hidden(path.read_text(encoding="utf-8"), name)
    if name.endswith("-pack"):
        return re.sub(r"(?m)^The general skills in [^\n]*? are written for any industry\.", PACK_INTRO, text, count=1)
    if name in WRITING:
        return text
    if name in LEVEL_SKILLS and "\n## Level conversion\n" in text:
        text = re.sub(r"(\n## Level conversion\n).*?(?=\n## |\n---\n)", lambda m: m.group(1) + LEVELS + "\n", text, count=1, flags=re.S)
    if "\n## Every problem is a finding\n" in text:
        text = re.sub(r"(\n## Every problem is a finding\n).*?(?=\n## |\n---\n)", lambda m: m.group(1) + FINDINGS + "\n", text, count=1, flags=re.S)
    # Skills carry no credit line: a section left in a skill is removed.
    text = re.sub(r"\n+## Credit line\n.*?(?=\n---\n)", "\n", text, count=1, flags=re.S)
    if "\n## Industry\n" in text:
        section = (INDUSTRY_SHORT if name in SHORT_SKILLS else INDUSTRY).replace("{skill}", name) + INDUSTRY_EXTRA.get(name, "")
        text = re.sub(r"(\n## Industry\n).*?(?=\n## |\n---\n)", lambda m: m.group(1) + section + "\n", text, count=1, flags=re.S)
        text = re.sub(r"\n## The answer\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        if name != "xnm":      # it has these rules under "Run and answer"
            text = re.sub(r"(\n## Industry\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## The answer\n" + (ANSWER_SHORT if name in SHORT_SKILLS else ANSWER) + "\n", text, count=1, flags=re.S)
        text = re.sub(r"\n## Project limits\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        text = re.sub(r"\n## In real use\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        text = re.sub(r"\n## Project research\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        if name in EVIDENCE_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## Project research\n" + EVIDENCE + "\n", text, count=1, flags=re.S)
        if name in REAL_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## In real use\n" + REAL + "\n", text, count=1, flags=re.S)
        if name in LIMIT_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## Project limits\n" + LIMITS + "\n", text, count=1, flags=re.S)
    return text


def main():
    check = "--check" in sys.argv
    stale = []
    for path in sorted((ROOT / "plugins").glob("*/*/skills/*/SKILL.md")):
        new = render(path)
        if new != path.read_text(encoding="utf-8"):
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.write_text(new, encoding="utf-8")
    for path, text in shared_files():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")
    if check:
        for p in stale:
            print("out of date: %s (run tools/sync_skills.py)" % p)
        return 1 if stale else 0
    print("Synchronised %d skill files" % len(stale))
    return 0


if __name__ == "__main__":
    sys.exit(main())
