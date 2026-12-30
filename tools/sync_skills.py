#!/usr/bin/env python3
"""Write the text that the general skills share, from one place.  Run: python tools/sync_skills.py   (--check to verify only)

The `## Industry` section, which tells a general skill how to find and apply an industry or topic pack, is generated into each
SKILL.md, so that a rule about packs is changed here once and never by hand in dozens of files. The `## The answer` section, how a result
is told, follows it, and in the skills that design also `## Project limits` and `## In real use`, and in those that
review, specify or choose `## Project research`. The `## Level conversion` section
of the review skills that merge or publish findings, and the `## Every problem is a finding` section wherever a skill has it,
are generated the same way. So are the line `user-invocable: false` in the head of every skill but the entry, and the skill index, `references/skill-index.md` and `references/skills-<area>.md` of the entry skill.
The skills for writing are built by sources/xnm-ux-writing/build.py and are not touched here. Pack skills have no such section.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
import json as _json
_market = _json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["name"]
ENTRY = _json.loads((ROOT / "tools" / "local_checks.json").read_text(encoding="utf-8"))["entry"]
LIBRARY = " ".join(w.upper() if len(w) <= 3 else w.capitalize() for w in _market.split("-"))

INDUSTRY = (
    "No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product "
    "itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/{skill}.md`, or "
    "else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, "
    "say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.")
# How a result is told: for its reader, as long as the job needs. The table of readers stands in docs/conventions.md. These texts are read with every
# skill, so each word here counts about a hundred times: keep them short.
ANSWER = (
    "- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's "
    "language and the form asked for.\n"
    "- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who "
    "builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.\n"
    "- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for "
    "touches. Depth adds no result nobody asked for.\n"
    "- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for "
    "or that several people work from; leave out its empty parts, the request repeated and the work done.\n"
    "- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so "
    "plainly; an optional check does not hold up a yes.\n"
    "- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.")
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
    "If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), "
    "use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a "
    "limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration (\"forget the "
    "limits\") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its "
    "design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then "
    "something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one "
    "and do not set one up unasked.")
LIMIT_SKILLS = {"xnm-interaction-flow-design", "xnm-states-and-feedback-design", "xnm-microinteraction-design", "xnm-motion-design-spec",
                "xnm-input-and-gesture-design", "xnm-notification-design", "xnm-form-design", "xnm-onboarding-design", "xnm-art-direction",
                "xnm-responsive-adaptive-design", "xnm-visual-hierarchy-design", "xnm-data-visualization-design", "xnm-ideation",
                "xnm-prototype-plan", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-presentation-website", "xnm-component-spec", "xnm-concept-to-system",
                "xnm-design-tokens", "xnm-spec-writer", "xnm-requirements-analysis", "xnm-review-orchestrator", "xnm-design-build-parity"}

# What has to be known before something new is designed. The entry skill has the long form; this holds when a skill is called by itself.
BRIEF = (
    "Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who "
    "uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs "
    "and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, "
    "not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; "
    "never what a search or the trade answers, and no choice a professional would not take: ask "
    "in short rounds of one to four, what turns the work most first, "
    "as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, \"you choose for me\" last. "
    "What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one "
    "rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the "
    "answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, "
    "a named change or a review.")
BRIEF_SKILLS = {"xnm-interaction-flow-design", "xnm-information-architecture", "xnm-states-and-feedback-design", "xnm-microinteraction-design", "xnm-motion-design-spec",
                "xnm-input-and-gesture-design", "xnm-notification-design", "xnm-form-design", "xnm-onboarding-design", "xnm-art-direction",
                "xnm-responsive-adaptive-design", "xnm-visual-hierarchy-design", "xnm-data-visualization-design", "xnm-ideation", "xnm-search-ux-review",
                "xnm-prototype-plan", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-presentation-website",
                "xnm-component-spec", "xnm-concept-to-system", "xnm-color-system", "xnm-typography-system", "xnm-iconography-design",
                "xnm-journey-map-service-blueprint", "xnm-ux-strategy"}

# Real use: the states nobody asked for by name. One short text for the skills that make something.
REAL = (
    "After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. "
    "Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place "
    "is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears "
    "it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing "
    "there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into "
    "the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what "
    "a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: "
    "`xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.")
REAL_SKILLS = {"xnm-interaction-flow-design", "xnm-form-design", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-component-spec", "xnm-spec-writer",
               "xnm-prototype-plan", "xnm-notification-design", "xnm-onboarding-design", "xnm-data-visualization-design", "xnm-pattern-library",
               "xnm-responsive-adaptive-design", "xnm-use-case-writer"}

# What the main choices of a design rest on. Silent where a project keeps no research, so that no answer grows because of it.
EVIDENCE = (
    "If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, usually "
    "up to five, and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another "
    "reason such as law, contract, technology or convention, or an assumption. An assumption is no fault, has no level and holds nothing "
    "up. Evidence for a need does not show that this solution meets it. Once in a job, not in every skill that takes part. No research: "
    "go on, without a question and without a word about it. How to look it up and word it: `evidence-for-design.md` in the references of "
    "`xnm-research-repository`.")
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
    """(path, text) of the catalogue for choosing a skill, from the descriptions. It stands with the entry skill of the library and names the
    skills of this library only. `skill-index.md` holds the names by area; `skills-<area>.md` one line for each skill of that area, so that a
    choice needs two short pages and not the whole catalogue."""
    host = sorted(ROOT.glob("plugins/*/*/skills/xnm"))
    if not host:
        return []
    credit = "\n\n---\n\n© 2026 xuannm. %s. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5\n" % LIBRARY
    made = "Generated from the descriptions of the skills by `tools/sync_skills.py`. It lists what the library holds, not what is installed."
    top = ["# Skill index", "", made + " Read it when the descriptions are not visible or cut short: take the area by the names, then read "
           "only the file of that area, which says what each skill does and which neighbours a request may belong to instead.", "",
           "| Area | Skills | File |", "|---|---|---|"]
    out = []
    for title, files in groups():
        page = "skills-%s.md" % re.sub(r"[^a-z]+", "-", title.lower()).strip("-")
        top.append("| %s | %s | `references/%s` |" % (title, ", ".join("`%s`" % f.parent.name for f in files), page))
        lines = ["# Skills: %s" % title, "", made + " \"Not\" names the neighbours that a request may belong to instead.", ""]
        for f in files:
            name = f.parent.name
            desc = re.search(r'^description:\s*"?(.*?)"?\s*$', f.read_text(encoding="utf-8"), re.M).group(1)
            head, _, rest = desc.partition(" Not ")
            what = re.split(r"(?<=[.])\s", re.sub(r"\s\([^)]*\)", "", head))[0].rstrip(".")
            what = what if len(what.split()) <= 24 else " ".join(what.split()[:24]).rstrip(",;:") + " …"
            near = [n for n in dict.fromkeys(re.findall(r"(?<![\w-])xnm(?:-[a-z0-9]+)*", rest)) if n != name]
            lines.append("- `%s`: %s%s" % (name, what, ". Not: %s" % ", ".join("`%s`" % n for n in near) if near else ""))
        out.append((host[0] / "references" / page, "\n".join(lines) + credit))
    return [(host[0] / "references" / "skill-index.md", "\n".join(top) + credit)] + out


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


def brief(text, name):
    """The section `## The brief first`, before everything else that a skill for something new says."""
    text = re.sub(r"\n## The brief first\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
    return re.sub(r"\n## ", lambda m: "\n## The brief first\n" + BRIEF + "\n\n## ", text, count=1) if name in BRIEF_SKILLS else text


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
        section = INDUSTRY.replace("{skill}", name) + INDUSTRY_EXTRA.get(name, "")
        text = re.sub(r"(\n## Industry\n).*?(?=\n## |\n---\n)", lambda m: m.group(1) + section + "\n", text, count=1, flags=re.S)
        text = re.sub(r"\n## The answer\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        if name != "xnm":      # it has these rules under "Run and answer"
            text = re.sub(r"(\n## Industry\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## The answer\n" + ANSWER + "\n", text, count=1, flags=re.S)
        text = re.sub(r"\n## Project limits\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        text = re.sub(r"\n## In real use\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        text = re.sub(r"\n## Project research\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        if name in EVIDENCE_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## Project research\n" + EVIDENCE + "\n", text, count=1, flags=re.S)
        if name in REAL_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## In real use\n" + REAL + "\n", text, count=1, flags=re.S)
        if name in LIMIT_SKILLS:
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + "\n## Project limits\n" + LIMITS + "\n", text, count=1, flags=re.S)
        text = brief(text, name)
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
