#!/usr/bin/env python3
"""Generate the files that let any AI assistant use these skills.  Run: python tools/build_universal.py
Writes SKILLS.md (a catalogue of every skill) and bundles/<group>/<plugin>/<skill>.md, or bundles/<area>/<skill>.md where tools/areas.json
puts the skills of one large plugin into areas (each skill with all
its reference files and scripts flattened into one Markdown file that can be pasted or uploaded
into any assistant). Edit the skills, never these generated files.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS, OUT = ROOT / "plugins", ROOT / "bundles"
import json as _json
_market = _json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["name"]
LIBRARY = " ".join(w.upper() if len(w) <= 3 else w.capitalize() for w in _market.split("-"))
CREDIT = "© 2026 xuannm. %s. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5" % LIBRARY
GROUPS = ["process", "industry", "topic"]
GROUP_TITLES = {"process": "Process plugins", "industry": "Industry plugins", "topic": "Topic plugins"}
ORDER = ["xnm-research", "xnm-strategy", "xnm-analysis", "xnm-design", "xnm-interaction", "xnm-ui", "xnm-design-system", "xnm-ux-writing", "xnm-localization", "xnm-spec", "xnm-review",
         "xnm-saas", "xnm-fintech", "xnm-ecommerce", "xnm-health", "xnm-privacy", "xnm-legal"]
AREAS = _json.loads((ROOT / "tools" / "areas.json").read_text(encoding="utf-8"))["areas"] if (ROOT / "tools" / "areas.json").exists() else []
LITE_OVER = 40000   # bytes; a bundle with scripts above this size also gets a .lite.md without them
FENCE = {".py": "python", ".csv": "csv", ".json": "json"}


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm, body = (m.group(1), text[m.end():]) if m else ("", text)
    name = re.search(r'^name:\s*"?([^"\n]+)"?', fm, re.M)
    desc = re.search(r'^description:\s*"?(.*?)"?\s*$', fm, re.M)
    return (name.group(1).strip() if name else ""), (desc.group(1).strip() if desc else ""), body.strip()


def plugin_dirs():
    """Every plugin folder, in the order of the design process and then by group."""
    found = [p for g in GROUPS if (PLUGINS / g).is_dir() for p in (PLUGINS / g).iterdir() if p.is_dir()]
    return sorted(found, key=lambda p: (GROUPS.index(p.parent.name), ORDER.index(p.name) if p.name in ORDER else 99, p.name))


BINARY = {".xlsx", ".png", ".jpg", ".pdf"}

def emit(plugin, group, rows, OUT, area=None):
    where = area["id"] if area else "%s/%s" % (group, plugin.name)      # folder of the bundles
    rows.append("\n## %s\n\n| Skill | What it does | Takes an industry pack | Files | Single-file bundle |\n| --- | --- | --- | --- | --- |" % (area["title"] if area else plugin.name))
    for skill in sorted(p for p in (plugin / "skills").iterdir() if (p / "SKILL.md").exists() and (not area or p.name in area["skills"])):
        name, desc, body = front((skill / "SKILL.md").read_text(encoding="utf-8"))
        extra = sorted(p for p in skill.rglob("*") if p.is_file() and p.name != "SKILL.md" and "__pycache__" not in p.parts and not p.name.startswith("test_"))
        parts = ["# %s" % name, "",
                 "> %s" % desc, "",
                 "*How to use this file with any AI assistant: upload or paste it, then say what you want done. "
                 "The assistant should treat everything below as its working instructions for the task. "
                 "Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*",
                 "", "---", "", body.split("\n---\n\n© 2026")[0].strip()]
        for p in extra:
            rel = p.relative_to(skill).as_posix()
            if p.suffix in BINARY:
                parts += ["", "---", "", "## File: `%s`" % rel, "", "A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the "
                          "documentation of the library says how to get it otherwise."]
                continue
            content = p.read_text(encoding="utf-8-sig").rstrip()
            parts += ["", "---", "", "## File: `%s`" % rel, ""]
            if p.suffix in FENCE:
                parts += ["```%s" % FENCE[p.suffix], content, "```"]
            else:
                parts.append(content.split("\n---\n\n© 2026")[0].strip())
        parts += ["", "---", "", CREDIT, ""]
        dest = OUT / where / (name + ".md")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text("\n".join(parts), encoding="utf-8")
        if len("\n".join(parts).encode("utf-8")) > LITE_OVER and any(p.suffix in (".py", ".csv") for p in extra):
            lite = parts[:9] + ["", "*Lite version: the scripts and test data are left out to keep this file small. "
                                "Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*"]
            for p in extra:
                if p.suffix in {".py", ".csv"} | BINARY or p.name == "_template.md":
                    continue
                lite += ["", "---", "", "## File: `%s`" % p.relative_to(skill).as_posix(), "", p.read_text(encoding="utf-8-sig").rstrip().split("\n---\n\n© 2026")[0].strip()]
            lite += ["", "---", "", CREDIT, ""]
            (OUT / where / (name + ".lite.md")).write_text("\n".join(lite), encoding="utf-8")
        packs = "yes" if "`xnm-<industry>-pack`" in body else "–"
        rows.append("| [`%s`](plugins/%s/%s/skills/%s/SKILL.md) | %s | %s | %d | [bundle](bundles/%s/%s.md) |"
                    % (name, group, plugin.name, skill.name, desc.replace("|", "\\|"), packs,
                       1 + len(extra), where, name))


def build(out, catalogue):
    """Write every bundle under `out` and the catalogue to `catalogue`. Returns the number of skills."""
    OUT = out
    if OUT.exists():
        shutil.rmtree(OUT)
    rows, count = [], 0
    plugins = plugin_dirs()
    for group in GROUPS:
        if not any(p.parent.name == group for p in plugins):
            continue
        rows.append("\n# %s" % ("Skills by step of the work" if AREAS else GROUP_TITLES[group]))
        for plugin in [p for p in plugins if p.parent.name == group]:
            for area in AREAS or [None]:
                emit(plugin, group, rows, OUT, area)
            count += sum(1 for p in (plugin / "skills").iterdir() if (p / "SKILL.md").exists())
    head = ["# Skill catalogue", "",
            "%d skills in %d plugin%s. Generated by `tools/build_universal.py`; do not edit by hand." % (count, len(plugins), "" if len(plugins) == 1 else "s"), "",
            "The third column says whether a skill applies an industry pack when one is installed%s. Each skill is a folder with a `SKILL.md`. The last column is the same skill flattened into one file, for assistants that cannot load a skill folder."
            % (" (see [industry packs](docs/industry-packs.md))" if (ROOT / "docs" / "industry-packs.md").exists() else "")]
    cmds = [(plugin, f) for plugin in plugins for f in sorted((plugin / "commands").glob("*.md"))]
    if cmds:
        rows.append("\n# Commands\n\nShort ways to start a skill by goal. In Claude Code, type the command and add your material.\n\n| Command | What it does |\n| --- | --- |")
        for plugin, f in cmds:
            rows.append("| `/%s:%s` | %s |" % (plugin.name, f.stem, front(f.read_text(encoding="utf-8"))[1].replace("|", "\\|")))
    catalogue.write_text("\n".join(head + rows) + "\n\n---\n\n" + CREDIT + "\n", encoding="utf-8")
    return count


def main():
    print("Wrote SKILLS.md and %d bundles" % build(OUT, ROOT / "SKILLS.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
