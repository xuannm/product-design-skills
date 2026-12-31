#!/usr/bin/env python3
"""Build the three writing skills from a single source.  Run: python build.py
src/skills/<name>.md    : frontmatter + the skill's own part
src/ground-rules.md     : the short rules inserted into every SKILL.md
src/refs/contract.md    : the full shared data contract, bundled with every skill as a reference
src/refs/, src/scripts/ : documents and code, copied into each skill that needs them (NEEDS table below;
                          "scripts:a,b" copies only the named scripts)
src/standalone/<name>/  : self-contained skills, copied as they are
Result: three folders in ../../plugins/process/xnm-product-design/skills/. The other skills of the plugin are not touched.
Edit content in src/, never in the built skills.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT.parent.parent / "plugins" / "process" / "xnm-product-design"
CREDIT = "© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5"
BASE = ["contract.md", "workflow.md", "menu.md", "evidence.md", "schemas.md"]
NEEDS = {
    "xnm-ux-writing": ["voice.md", "any-language.md", "channels.md", "globalization.md", "en-checklist.md", "copy-guide.md", "localization-handoff.md", "contracts", "scripts:localization_request,test_localization_request,project_book,test_project_book"],
    "xnm-writing-review": ["voice.md", "any-language.md", "channels.md", "globalization.md", "en-checklist.md", "copy-guide.md", "flow-review.md", "localization-handoff.md", "contracts", "scripts:localization_request,project_book"],
    "xnm-figma-english-editor": ["voice.md", "any-language.md", "channels.md", "en-checklist.md", "figma-fit.md", "localization-handoff.md", "contracts", "scripts:localization_request,project_book"],
}
ABOUT = {
    "contract.md": "the shared data contract: sources, records and IDs, batches, files, statuses, images, industry packs. Read before the first project file.",
    "workflow.md": "which of the three skills, design and spreadsheet side by side, how to present a reply.",
    "voice.md": "voice and tone: from a file of the project, from approved texts, or neither; tone by situation; keeping the file.",
    "any-language.md": "writing in any language and in several at once, what to decide first, limits.",
    "menu.md": "the list of functions with example prompts. Read when asked how to use this.",
    "evidence.md": "error severity, risk of a text, status words.",
    "schemas.md": "required column names of every table. Read before reading or writing any file.",
    "channels.md": "rules by channel (device display, mobile, web, voice) and the checks against real conditions.",
    "globalization.md": "what makes a text translatable: variables, plurals, numbers, dates, writing direction.",
    "en-checklist.md": "checklist items 1–7 for an English sentence.",
    "copy-guide.md": "principles, templates by message type and review codes CP-01 to CP-11 for interface copy.",
    "flow-review.md": "reading the texts of one task in the order people meet them. Read when two or more follow each other.",
    "localization-handoff.md": "what a text needs before it is translated, how to hand it over, and what to look at when it comes back.",
    "contracts": "the form of the files that are handed over and come back, as JSON Schema.",
    "figma-fit.md": "checklist items 8–10 and how to measure fit in Figma.",
}
SCRIPTS = {
    "project_book": "`scripts/project_book.py` reads the project's own Excel, CSV and JSON files (voice, tone, words, limits) with any column names, makes templates, and writes single cells back safely.",
    "test_project_book": "`scripts/test_project_book.py` tests it; it must print ALL PASSED.",
    "localization_request": "`scripts/localization_request.py` makes the request file for a translation and compares what comes back.",
    "test_localization_request": "`scripts/test_localization_request.py` tests it; it must print ALL PASSED.",
}


def build():
    for name in NEEDS:
        shutil.rmtree(DIST / "skills" / name, ignore_errors=True)
    contract = (SRC / "ground-rules.md").read_text(encoding="utf-8").strip()
    problems = []
    for name, extra in NEEDS.items():
        src = (SRC / "skills" / (name + ".md")).read_text(encoding="utf-8")
        fm = re.match(r"---\n.*?\n---\n", src, re.S).group(0)
        body = src[len(fm):].strip()
        out = DIST / "skills" / name
        (out / "references").mkdir(parents=True)
        listing = []
        for it in BASE + extra:
            if it.startswith("scripts:"):
                (out / "scripts").mkdir()
                for name_ in it.split(":", 1)[1].split(","):
                    shutil.copy(SRC / "scripts" / (name_ + ".py"), out / "scripts" / (name_ + ".py"))
                    listing.append("- " + SCRIPTS[name_])
                continue
            p = SRC / "refs" / it
            if p.is_dir():
                shutil.copytree(p, out / "references" / it)
                listing.append("- `references/%s/`: %s" % (it, ABOUT[it]))
            else:
                shutil.copy(p, out / "references" / it)
                listing.append("- `references/%s`: %s" % (it, ABOUT[it]))
        text = ("%s\n# UX Writer · %s\n\n%s\n\n%s\n\n## Documents bundled with this skill\n"
                "Read a file when the step in hand needs it. If a file is missing, state the limit and do not confirm a pass.\n%s\n\n---\n\n%s\n"
                % (fm, name, body, contract, "\n".join(listing), CREDIT))
        (out / "SKILL.md").write_text(text, encoding="utf-8")
        for ref in set(re.findall(r"(?:references|scripts)/[\w./<>-]+", text)):
            ref = ref.rstrip(".")
            if "<" in ref:
                continue
            if not (out / ref).exists():
                problems.append("%s: mentions %s but it is not bundled" % (name, ref))
    # standalone skills: copied as they are, without the shared contract
    extra_skills = sorted(p.name for p in (SRC / "standalone").iterdir() if p.is_dir()) if (SRC / "standalone").exists() else []
    for name in extra_skills:
        shutil.copytree(SRC / "standalone" / name, DIST / "skills" / name)
    print("Built %d writing skills in %s" % (len(NEEDS) + len(extra_skills), DIST.name))
    for p in problems:
        print("ERROR:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(build())
