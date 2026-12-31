#!/usr/bin/env python3
"""Write the text that the general skills share, from one place.  Run: python tools/sync_skills.py   (--check to verify only)

The `## Industry` section, which tells a general skill how to find and apply an industry or topic pack, is generated into each
SKILL.md, so that a rule about packs is changed here once and never by hand in dozens of files. The `## The answer` section, how a result
is told, follows it, and in the skills that design also `## Project limits` and `## In real use`, and in those that
review, specify or choose `## Project research`. Skills that research, judge or plan also have `## The result as a page`. The `## Level conversion` section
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
    "Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is "
    "there, `xnm-<industry>-pack` or a file the user attached: its `references/{skill}.md`, else its `references/domain-brief.md`. The "
    "stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask "
    "only if the industry is unclear and changes the result, once.")
# How a result is told: for its reader, as long as the job needs. The table of readers stands in docs/conventions.md. These texts are read with every
# skill, so each word here counts about a hundred times: keep them short.
ANSWER = (
    "- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets "
    "verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, "
    "never a finding or its level.\n"
    "- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one "
    "question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all "
    "main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep "
    "where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; "
    "else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, \"you choose\", or "
    "nobody there to answer: take what you would advise. A risk is looked at closely at every depth.\n"
    "- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts "
    "or the work done.\n"
    "- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; "
    "an optional check holds up no yes.\n"
    "- Close with one next step, one line the user can send back, without a skill name; none for a bare result.")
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
    "- Every problem seen in the material is a row of the findings table, never a note, a remark or a list \"worth improving\".\n"
    "- One fault, one row, also with several consequences: a field without a label has no name for a screen reader and no larger area to "
    "click. Two faults of one element are two rows.\n"
    "- Leave out an observation when no user can be named for whom the fix changes anything.\n"
    "- What breaks no requirement and no criterion of the standard has the level **Best practice**, is counted apart and never called a "
    "failure of the standard.\n"
    "- Order: failures of the standard by level, Best practice last. An order the user prescribes comes first; the rows of one item then "
    "follow this one.\n"
    "- \"None found\" stands for an item only when nothing about it appears anywhere else in the report.\n"
    "- **To verify** is for material that is missing or cannot be read. The material is there and lacks the required element: report the gap "
    "with its level.\n"
    "- A table the user prescribes takes every finding; a level or verification without a column goes into the text of the row.")

# How work on a design treats the technology of a project. One text, so that every skill that designs respects the same file.
LIMITS = (
    "Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, "
    "tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. "
    "From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the "
    "source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "
    "\"Forget the limits\" stays free and says what it would need. More: `xnm-technical-input-to-design`.")
LIMIT_SKILLS = {"xnm-interaction-flow-design", "xnm-states-and-feedback-design", "xnm-microinteraction-design", "xnm-motion-design-spec",
                "xnm-input-and-gesture-design", "xnm-notification-design", "xnm-form-design", "xnm-onboarding-design", "xnm-art-direction",
                "xnm-responsive-adaptive-design", "xnm-visual-hierarchy-design", "xnm-data-visualization-design", "xnm-ideation",
                "xnm-prototype-plan", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-presentation-website", "xnm-component-spec", "xnm-concept-to-system",
                "xnm-design-tokens", "xnm-spec-writer", "xnm-requirements-analysis", "xnm-review-orchestrator", "xnm-design-build-parity"}

# What has to be known before something new is designed. The entry skill has the long form; this holds when a skill is called by itself.
BRIEF = (
    "Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot "
    "now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk "
    "research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone "
    "knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, "
    "the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, \"you choose for "
    "me\" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No "
    "questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one "
    "state, a named change, a review.")
BRIEF_SKILLS = {"xnm-interaction-flow-design", "xnm-information-architecture", "xnm-states-and-feedback-design", "xnm-microinteraction-design", "xnm-motion-design-spec",
                "xnm-input-and-gesture-design", "xnm-notification-design", "xnm-form-design", "xnm-onboarding-design", "xnm-art-direction",
                "xnm-responsive-adaptive-design", "xnm-visual-hierarchy-design", "xnm-data-visualization-design", "xnm-ideation", "xnm-search-ux-review",
                "xnm-prototype-plan", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-presentation-website",
                "xnm-component-spec", "xnm-concept-to-system", "xnm-color-system", "xnm-typography-system", "xnm-iconography-design",
                "xnm-journey-map-service-blueprint", "xnm-ux-strategy", "xnm-ai-experience-review"}

# Real use: the states nobody asked for by name. One short text for the skills that make something.
REAL = (
    "After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted "
    "or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there "
    "is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), "
    "not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, "
    "no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; "
    "a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: "
    "`xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.")
REAL_SKILLS = {"xnm-interaction-flow-design", "xnm-form-design", "xnm-figma-production", "xnm-figma-to-prototype", "xnm-component-spec", "xnm-spec-writer",
               "xnm-prototype-plan", "xnm-notification-design", "xnm-onboarding-design", "xnm-data-visualization-design", "xnm-pattern-library",
               "xnm-responsive-adaptive-design", "xnm-use-case-writer"}

# What the main choices of a design rest on. Silent where a project keeps no research, so that no answer grows because of it.
EVIDENCE = (
    "If the project keeps research (this conversation, its instructions, its files), look up the few choices this work turns on, up to five, "
    "and say in half a line each what they rest on: evidence (IDs, how sure), evidence against it (both sides), another reason such as law, "
    "contract, technology or convention, or an assumption, which is no fault, has no level and holds nothing up. Evidence for a need does not "
    "show that this solution meets it. Once in a job. No research: go on without a word about it. How: `evidence-for-design.md` in the "
    "references of `xnm-research-repository`.")
EVIDENCE_SKILLS = {"xnm-review-orchestrator", "xnm-heuristic-evaluation", "xnm-conversion-review", "xnm-design-critique-session", "xnm-spec-writer",
                   "xnm-requirements-analysis", "xnm-interaction-flow-design", "xnm-information-architecture", "xnm-ideation", "xnm-prioritization"}

# The form of a result that people read by themselves. The script and its rules stand with one skill; the order of the sections is the point.
PAGE = (
    "**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `{kind}`; the reply holds its conclusion in three to "
    "five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what "
    "next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first "
    "line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. "
    "In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. "
    "Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.")
PAGE_KINDS = {
    "review": "review-orchestrator heuristic-evaluation visual-design-review conversion-review persuasive-design-review ai-experience-review email-review intranet-review navigation-review "
              "search-ux-review social-content-review young-users-review design-critique-session cognitive-walkthrough-goms review-publisher",
    "audit": "accessibility-review web-audit mobile-app-audit rtl-ltr-bidi-review design-system-lint ui-pixel-qa design-build-parity prototype-test-readiness browser-check abnormal-case-finder spec-traceability",
    "study": "usability-test-plan qualitative-analysis research-synthesis card-sorting tree-testing diary-study survey-design user-interviews findings-presentation",
    "benchmark": "design-benchmark-research",
    "analysis": "behavior-analytics-review ux-metrics-heart ux-statistics research-review persona-jtbd journey-map-service-blueprint prioritization design-system-governance",
    "plan": "discovery-plan ab-test-plan ux-roadmap ux-strategy design-thinking-plan workshop-plan"}
PAGE_SKILLS = {"xnm-" + s: kind for kind, names in PAGE_KINDS.items() for s in names.split()}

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
        text = re.sub(r"\n## The result as a page\n.*?(?=\n## |\n---\n)", "", text, count=1, flags=re.S)
        if name in PAGE_SKILLS:
            page = "\n## The result as a page\n" + PAGE.replace("{kind}", PAGE_SKILLS[name]) + "\n"
            text = re.sub(r"(\n## The answer\n.*?)(?=\n## |\n---\n)", lambda m: m.group(1) + page, text, count=1, flags=re.S)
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
