#!/usr/bin/env python3
"""Check the whole repository.  Run: python tools/check_repo.py   (exit code 1 on any failure)

What it checks, for every plugin:
- layout: plugins/process holds the general plugins, plugins/industry and plugins/topic hold the plugins that carry a pack only; one plugin with
  everything stands in plugins/process, and every skill of it in one area of tools/areas.json
- each skill: name starts with xnm-, frontmatter name equals its folder, description within 1024 characters, unique name, credit footer
- files a SKILL.md names under references/ or scripts/ exist; a SKILL.md is not too long, and a long reference file begins with its contents
- skill names written in backticks anywhere resolve to a real skill
- general skills (those that take an industry pack) contain no industry vocabulary
- packs: every Markdown pack file is listed in the pack's SKILL.md and is named after a real general skill
  or is one of the pack-wide files in PACK_WIDE;
  every pack has a domain-brief.md, the fallback for skills it has no file for
- finding codes: a code group belongs to one skill only; in a pack file a code is either the exact code of the skill the file is
  named after, or carries the pack's own tag (FIN-PAY-01), and no two packs share a tag
- findings tables: every table that starts with # and Code has the standard columns of docs/conventions.md, in order
- shared parts: the Industry section of every general skill equals what tools/sync_skills.py generates, so the copies cannot drift apart
- descriptions: skills that are easy to confuse (the CONFUSABLE pairs below) each name the other in their description
- versions: no version in the Claude plugin manifests and marketplace entries, so that installed users follow the commits
  (https://code.claude.com/docs/en/plugins/loading.md#versions-and-updates); the other manifest is at the
  version in the file VERSION, which has an entry in CHANGELOG.md (tools/set_version.py sets all three)
- manifests: the two plugin manifests agree, and the marketplace lists every plugin
- packages: tools/build_packages.py builds a valid archive of every plugin for Claude and for ChatGPT, with every skill in it
- generated files: SKILLS.md and every file under bundles/ are rebuilt in memory and compared byte for byte with what is committed
- commands: every plugins/*/*/commands/*.md has a description, stays under 150 words, names only skills of its own plugin, is listed in
  SKILLS.md, ends with one next step, and every /plugin:command written in README.md, docs/quick-guide.md, docs/asking.md or docs/workflows/*.md exists
- menu: every skill but the entry skill has `user-invocable: false`. The assistant still loads it; people see the entry and the commands
- documentation: tools/check_docs.py checks the diagrams in README.md and docs/, and the numbers and links of README.md, docs/architecture.md,
  docs/asking.md and docs/workflows/*.md
- workflows: tools/check_workflows.py checks the files references/wf-NN-<slug>.md: their contract, steps, results, skills and links
- English only: no Vietnamese-specific letters outside locale and test data, except in a line that starts with **Vietnamese:** (an example request);
  in README.md, docs/quick-guide.md, docs/asking.md and docs/workflows/*.md such a line may stand in a list
It also runs the tests that ship with the scripts of a skill (test_*.py). It does not run a skill in an assistant.

Optional files, for a repository that builds on another one: docs/companion.json lists the skills, commands, workflows, code groups and pack tags
of that repository, so that names can be checked across the two; tools/local_checks.json adds pairs of confusable skills, pack-wide files and
fields of a workflow file.
"""
import filecmp, importlib.util, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
FOOT = "Origin ID: udt-d82cbdd0c0c5"
COMPANION = ROOT / "docs" / "companion.json"
AREAS = ROOT / "tools" / "areas.json"
LABEL = re.compile(r"(?m)^\**Status: ")   # maturity labels are not published in this repository
RELEASE = (ROOT / "VERSION").read_text(encoding="utf-8").strip()   # set with tools/set_version.py
# words that belong in an industry or topic pack, never in a general skill
INDUSTRY_WORDS = re.compile(
    r"\b(IBAN|APR|KYC|chargeback|HIPAA|patients?|clinician|SCIM)\b", re.I)


def no_contents(text):
    """A long reference file has to say at its top what it holds: an assistant may read only the beginning."""
    return text.count("\n") > 100 and len(re.findall(r"(?m)^## ", text)) >= 3 and not re.search(r"(?m)^(\*\*Contents:\*\*|## Contents)", text[:3000])


def entry_faults(skills, entry, root):
    """One name to remember for the library: it is there, it is the only one, it can be found. Whether an app lists it while typing cannot be seen here."""
    if not entry:
        return []
    if entry not in skills:
        return ["the entry skill %s does not exist" % entry]
    f, body = skills[entry]
    head = f.read_text(encoding="utf-8").split("\n---", 1)[0]
    out = [] if 'description: "Start here' in head and "call %s alone" % entry in head else ["%s: the description opens with 'Start here' and says what the name alone does" % entry]
    hidden = {n for n, (g, _) in skills.items() if re.search(r"(?m)^user-invocable: false$", g.read_text(encoding="utf-8").split("\n---", 1)[0])}
    out += ["%s: the entry skill must stay in the menu" % entry] if entry in hidden else []
    out += ["%s: `user-invocable: false` is missing, so the menu of Claude Code lists it beside the entry" % n for n in sorted(set(skills) - hidden - {entry})]
    out += ["%s: also calls itself the start; a library has one entry" % n for n, (g, _) in skills.items() if n != entry and 'description: "Start here' in g.read_text(encoding="utf-8").split("\n---", 1)[0]]
    menu = re.search(r"\n## The menu\n(.*?)(?=\n## |\Z)", body, re.S)
    lines = re.findall(r"(?m)^(?:\| )?\d\. ", menu.group(1)) if menu else []
    if not 4 <= len(lines) <= 7:
        out.append("%s: the menu has %d lines, 4 to 7 are wanted" % (entry, len(lines)))
    look = f.parent / "agents" / "openai.yaml"
    if not look.exists() or "$%s " % entry not in look.read_text(encoding="utf-8") or set(re.findall(r"(?m)^  (\w+):", look.read_text(encoding="utf-8"))) - {"display_name", "short_description", "default_prompt"}:
        out.append("%s: agents/openai.yaml is missing, does not name $%s, or holds an unknown field" % (entry, entry))
    readme = (root / "README.md").read_text(encoding="utf-8")
    if "## Start here" not in readme or "`$%s`" % entry not in readme.split("## Start here", 1)[-1][:2500]:
        out.append("README.md: the part 'Start here' does not name `$%s`" % entry)
    if (f.parents[2] / "commands" / (entry + ".md")).exists():
        out.append("%s: a command of the same name would show it twice" % entry)
    return out


def description_fault(front):
    """Some assistants read the head of a skill strictly and leave the whole skill out when a quotation mark or a colon breaks it."""
    m = re.search(r"^description:[ \t]*(.*?)[ \t]*$", front, re.M)
    v = m.group(1) if m else ""
    if v.startswith('"'):
        return "" if re.fullmatch(r'"(?:[^"\\]|\\.)*"', v) else "description: a quotation mark inside the quotes; write it without or as \\\""
    return "description: a colon or # needs quotation marks around the whole" if re.search(r": | #", v) else ""


# pairs an assistant could confuse when it picks a skill by description: each must point to the other
CONFUSABLE = []          # pairs of skills whose names or tasks are close: "confusable" in tools/local_checks.json of each library
VI = re.compile("[ăđơưĂĐƠƯạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]")
EXAMPLE_VI = re.compile(r"(?m)^\*\*Vietnamese:\*\*.*$")     # an example request, in a workflow or on a documentation page
LIST_VI = re.compile(r"(?m)^- \*\*Vietnamese:\*\*.*$")      # the same in a list, only on the pages that show how to ask
ASKING_PAGE = re.compile(r"README\.md|docs/quick-guide\.md|docs/asking\.md|docs/workflows/[^/]+\.md")   # paths from the top folder
LOCAL = ROOT / "tools" / "local_checks.json"
local = json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.exists() else {}
SKILL_LIMIT = 21000                                   # characters; a loaded skill stays in the conversation, and hosts may cut a long one
# pack files that serve every skill instead of one
PACK_WIDE = {"domain-brief", "skill-index"} | set(local.get("pack_wide", []))
CONFUSABLE += [tuple(x) for x in local.get("confusable", [])]
errors = []


def err(msg):
    errors.append(msg)


def foreign(rel, text):
    """True when the file at this path holds Vietnamese text that is not marked as an example request."""
    text = EXAMPLE_VI.sub("", text)
    return bool(VI.search(LIST_VI.sub("", text) if ASKING_PAGE.fullmatch(rel) else text))


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = m.group(1) if m else ""
    name = re.search(r'^name:\s*"?([^"\n]+)"?', fm, re.M)
    desc = re.search(r'^description:\s*"?(.*?)"?\s*$', fm, re.M)
    return (name.group(1).strip() if name else ""), (desc.group(1) if desc else ""), text[m.end():] if m else text


def main():
    for mf in sorted(PLUGINS.glob("*/*/.claude-plugin/plugin.json")):
        if "version" in json.loads(mf.read_text(encoding="utf-8")):
            err("%s: must not set a version, or installed users stop receiving commits" % mf.relative_to(ROOT))
    for entry in json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"]:
        if "version" in entry:
            err("marketplace entry %s: must not set a version, or installed users stop receiving commits" % entry["name"])
    for mf in sorted(PLUGINS.glob("*/*/plugin.json")):
        if json.loads(mf.read_text(encoding="utf-8")).get("version") != RELEASE:
            err("%s: version must be %s, as in VERSION (tools/set_version.py)" % (mf.relative_to(ROOT), RELEASE))
    if not re.search(r"(?m)^## %s \(" % re.escape(RELEASE), (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")):
        err("CHANGELOG.md has no entry for version %s" % RELEASE)
    skills = {}
    for f in sorted(PLUGINS.glob("*/*/skills/*/SKILL.md")):
        text = f.read_text(encoding="utf-8")
        name, desc, body = front(text)
        rel = f.relative_to(ROOT)
        said = description_fault(text.split("\n---", 1)[0])
        if said:
            err("%s: %s" % (rel, said))
        if name != f.parent.name:
            err("%s: name '%s' differs from its folder" % (rel, name))
        if not desc or len(desc) > 1024:
            err("%s: description missing or over 1024 characters (%d)" % (rel, len(desc)))
        if len(text) > SKILL_LIMIT:
            err("%s: %d characters, at most %d; move what only some jobs need into references/" % (rel, len(text), SKILL_LIMIT))
        for p in sorted(f.parent.glob("references/**/*.md")):
            if no_contents(p.read_text(encoding="utf-8")):
                err("%s: over 100 lines, and nothing at the top says what it holds: add a line **Contents:** before the first section" % p.relative_to(ROOT))
        if name in skills:
            err("%s: duplicate skill name" % rel)
        if FOOT not in text:
            err("%s: credit footer missing" % rel)
        skills[name] = (f, body)
    packs = {n for n in skills if n.endswith("-pack")}
    comp = json.loads(COMPANION.read_text(encoding="utf-8")) if COMPANION.exists() else {"skills": {}, "tags": {}}
    other = comp["skills"]                                # name -> {"general": bool, "codes": [...]}
    for n in sorted(set(other) & set(skills)):
        err("%s exists both here and in the other repository" % n)
    for p in sorted(PLUGINS.rglob("*.md")):
        if LABEL.search(p.read_text(encoding="utf-8")):
            err("%s: carries a Status label; the repository does not publish maturity labels" % p.relative_to(ROOT))
    descs = {n: front(f.read_text(encoding="utf-8"))[1] for n, (f, _) in skills.items()}
    for a, b in CONFUSABLE:
        for x, y in ((a, b), (b, a)):
            if x not in skills and x not in other or y not in skills and y not in other:
                err("CONFUSABLE names a skill that does not exist: %s / %s" % (x, y))
            elif x not in skills:
                continue                                  # that description is checked in the other repository
            elif not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(y), descs[x]):
                err("%s: its description does not say when to use %s instead" % (x, y))
    std = ["#", "Code", "Level", "Where (screen, node-id or URL)", "Problem", "Evidence", "Proposed fix", "Confidence"]
    for n, (f, body) in skills.items():
        for line in body.split("\n"):
            if line.startswith("| # | Code |"):
                cols = [c.strip() for c in line.strip().strip("|").split("|")]
                it = iter(cols)
                if not all(any(c == want for c in it) for want in std):
                    err("%s: findings table does not have the standard columns in order (docs/conventions.md)" % n)
    sync_spec = importlib.util.spec_from_file_location("sync_skills", ROOT / "tools" / "sync_skills.py")
    sync = importlib.util.module_from_spec(sync_spec)
    sync_spec.loader.exec_module(sync)
    for n, (f, body) in skills.items():
        if sync.render(f) != f.read_text(encoding="utf-8"):
            err("%s: Industry section differs from tools/sync_skills.py (run it)" % n)
    for path, text in sync.shared_files():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            err("%s is generated and out of date (run tools/sync_skills.py)" % path.relative_to(ROOT))
    general = {n for n, (f, b) in skills.items() if "`xnm-<industry>-pack`" in b}
    for name, (f, body) in skills.items():
        for ref in set(re.findall(r"`((?:references|scripts)/[\w./-]+)`", body)):
            if name in general and ref in ("references/%s.md" % name, "references/domain-brief.md"):
                continue                                  # the pack's file for this skill, not a local file
            if not (f.parent / ref).exists():
                err("%s: names %s, which does not exist" % (f.relative_to(ROOT), ref))
        if name in general:
            for i, line in enumerate(body.split("\n"), 1):
                hit = INDUSTRY_WORDS.search(line)
                if hit:
                    err("%s line %d: industry word '%s' in a general skill" % (f.relative_to(ROOT), i, hit.group(0)))
    # every skill name starts with "xnm-", so that a person finds the library in a list of skills
    for n in skills:
        if n != "xnm" and not n.startswith("xnm-"):
            err("%s: a skill name starts with xnm-" % n)
    errors.extend(entry_faults(skills, local.get("entry"), ROOT))
    bare = {n[4:] for n in list(skills) + list(other) if "-" in n[4:]}
    known = set(skills) | set(other) | {p.parent.name for p in PLUGINS.glob("*/*/plugin.json")} | {x.get("plugin") for x in other.values()}
    renamed = json.loads((ROOT / "tools" / "renamed.json").read_text(encoding="utf-8"))["skills"] if (ROOT / "tools" / "renamed.json").exists() else {}
    for was, now in renamed.items():
        if was in skills or now not in skills:
            err("tools/renamed.json: %s is still here, or %s is not" % (was, now))
    elsewhere = set(renamed) | set(local.get("names_elsewhere", []))          # names of another library that a page under docs/ may explain, such as a page on a move
    known |= {p.stem for p in PLUGINS.glob("*/*/commands/*.md")} | set(comp.get("commands", []))
    for f in list(PLUGINS.rglob("*.md")) + [ROOT / "README.md", ROOT / "AGENTS.md"] + list((ROOT / "docs").glob("*.md")) + list((ROOT / "docs" / "workflows").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        for tok in set(re.findall(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+)+)`", text)):
            if f.name != "CHANGELOG.md" and not (tok in elsewhere and f.parent == ROOT / "docs") and (tok in bare or tok.startswith("xnm-") and tok not in known):
                err("%s: `%s` is not the name of a skill, command or plugin" % (f.relative_to(ROOT), tok))
        if "locales" not in f.parts and "tests" not in f.parts and foreign(f.relative_to(ROOT).as_posix(), text) and "globalization" not in f.name:
            err("%s: non-English text" % f.relative_to(ROOT))
    for name in sorted(packs):
        f, body = skills[name]
        for p in sorted((f.parent / "references").iterdir()):
            if "references/" + p.name not in body:
                err("%s: %s is not listed in the pack's SKILL.md" % (name, p.name))
            if p.suffix == ".md":
                stem = p.stem
                if stem not in PACK_WIDE and stem not in skills and stem not in other and not any(stem.startswith(g + "-") for g in list(general) + [n for n in other if other[n]["general"]] + ["xnm-ux-writing"]) and stem != "xnm-ux-writing":
                    err("%s: %s is not named after a general skill" % (name, p.name))
        if not (f.parent / "references" / "domain-brief.md").exists():
            err("%s: no references/domain-brief.md (the fallback for skills the pack has no file for)" % name)
    # finding codes
    CODE = re.compile(r"(?:([A-Z]{2,5})-)?([A-Z][A-Z0-9]{1,7})-(\d{2})$")

    def table_codes(text):
        found = []
        for line in text.split("\n"):
            cells = line.split("|")
            if line.startswith("|") and len(cells) > 2:
                m = CODE.match(cells[1].strip())
                if m and m.group(2) != "WF":                  # WF-01 is the ID of a workflow: tools/check_workflows.py
                    found.append((m.group(1), m.group(2), m.group(3)))
        return found
    owner, own_codes = {}, {}
    for n, info in other.items():                         # code groups and codes that belong to the other repository
        own_codes[n] = set(info["codes"])
        for code in info["codes"]:
            owner.setdefault(code.rsplit("-", 1)[0], n + " (other repository)")
    for name, (f, body) in skills.items():
        if name in packs:
            continue
        own_codes[name] = set()
        for tag, group, num in table_codes(body):
            if tag:
                err("%s: code %s-%s-%s has a pack-style tag; only packs use tags" % (name, tag, group, num))
            if owner.setdefault(group, name) != name:
                err("code group %s is defined by both %s and %s" % (group, owner[group], name))
            own_codes[name].add("%s-%s" % (group, num))
    tags = dict(comp.get("tags", {}))
    for name in sorted(packs):
        f, body = skills[name]
        m = re.search(r"tag \(`([A-Z]{2,5})-", body)
        if not m:
            err("%s: the pack's SKILL.md does not state its code tag" % name)
            continue
        tag = m.group(1)
        if tag in tags or tag in owner:
            err("%s: tag %s is already used by %s" % (name, tag, tags.get(tag) or owner.get(tag)))
        tags[tag] = name
        seen = {}
        for p in sorted((f.parent / "references").glob("*.md")):
            allowed = own_codes.get(p.stem, set())
            for t, group, num in table_codes(p.read_text(encoding="utf-8")):
                code = "%s-%s" % (group, num)
                if t is None and code not in allowed:
                    err("%s/%s: %s is not a code of `%s`; a pack's own check needs the tag %s-" % (name, p.name, code, p.stem, tag))
                elif t is not None and t != tag:
                    err("%s/%s: %s-%s carries another pack's tag" % (name, p.name, t, code))
                elif t is not None and seen.setdefault(code, p.name) != p.name:
                    err("%s: %s-%s is defined in both %s and %s" % (name, tag, code, seen[code], p.name))
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = {p["name"] for p in market["plugins"]}
    for extra in sorted(x.name for x in PLUGINS.iterdir() if x.name not in ("process", "industry", "topic")):
        err("plugins/%s: plugins live in plugins/process, plugins/industry or plugins/topic" % extra)
    for p in sorted(x for g in ("process", "industry", "topic") if (PLUGINS / g).is_dir() for x in (PLUGINS / g).iterdir() if x.is_dir()):
        has_pack = any(s.name.endswith("-pack") for s in (p / "skills").iterdir())
        if has_pack != (p.parent.name != "process") and not (len(listed) == 1 and AREAS.exists()):
            err("%s: a plugin with a pack belongs in plugins/industry or plugins/topic, one without in plugins/process" % p.relative_to(ROOT))
        a = json.loads((p / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        b = json.loads((p / "plugin.json").read_text(encoding="utf-8"))
        if a["name"] != b["name"] or a["name"] != p.name:
            err("%s: the two manifests disagree on the name" % p.name)
        if p.name not in listed:
            err("%s: missing from the marketplace" % p.name)
        for need in ("README.md", "LICENSE"):
            if not (p / need).exists():
                err("%s: %s missing" % (p.name, need))
    if AREAS.exists():
        placed = [s for a in json.loads(AREAS.read_text(encoding="utf-8"))["areas"] for s in a["skills"]]
        for s in sorted(set(placed) ^ set(skills)) + sorted({s for s in placed if placed.count(s) > 1}):
            err("tools/areas.json: %s stands in no area, in two, or does not exist" % s)
    def load(tool):
        spec = importlib.util.spec_from_file_location(tool, ROOT / "tools" / (tool + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    errors.extend(load("build_packages").run()[0])
    errors.extend(load("check_docs").run())
    errors.extend(load("check_workflows").run())
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        load("build_universal").build(tmp / "bundles", tmp / "SKILLS.md")
        if (tmp / "SKILLS.md").read_bytes() != (ROOT / "SKILLS.md").read_bytes():
            err("SKILLS.md differs from a fresh build (run tools/build_universal.py)")
        fresh = {p.relative_to(tmp / "bundles").as_posix() for p in (tmp / "bundles").rglob("*") if p.is_file()}
        have = {p.relative_to(ROOT / "bundles").as_posix() for p in (ROOT / "bundles").rglob("*") if p.is_file()}
        for rel in sorted(fresh ^ have):
            err("bundles/%s is %s (run tools/build_universal.py)" % (rel, "missing" if rel in fresh else "left over from a removed skill"))
        for rel in sorted(fresh & have):
            if not filecmp.cmp(tmp / "bundles" / rel, ROOT / "bundles" / rel, shallow=False):
                err("bundles/%s differs from its skill (run tools/build_universal.py)" % rel)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"(\d+) skills in (\d+) plugins?", readme)
    if not m or (int(m.group(1)), int(m.group(2))) != (len(skills), len(listed)):
        err("README.md states the wrong number of skills or plugins (actual: %d skills, %d plugins)" % (len(skills), len(listed)))
    for f in sorted(PLUGINS.glob("*/*/skills/*/scripts/test_*.py")):          # tests that ship with a skill
        r = subprocess.run([sys.executable, "-B", str(f)], capture_output=True, text=True)
        if r.returncode or "ALL PASSED" not in r.stdout:
            err("%s failed: %s" % (f.relative_to(ROOT), (r.stdout.strip() or r.stderr.strip()).split("\n")[-1]))
    commands = {}
    catalogue = (ROOT / "SKILLS.md").read_text(encoding="utf-8")
    for f in sorted(PLUGINS.glob("*/*/commands/*.md")):
        text, plug = f.read_text(encoding="utf-8"), f.parent.parent
        rel, call = f.relative_to(ROOT), "/%s:%s" % (plug.name, f.stem)
        commands[call] = f
        _, desc, body = front(text)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", f.stem):
            err("%s: a command name is lower-case words joined by hyphens" % rel)
        if not desc:
            err("%s: no description" % rel)
        if len(body.split()) >= 150:
            err("%s: %d words; a command stays under 150" % (rel, len(body.split())))
        named = [s for s in re.findall(r"`([a-z][a-z0-9-]+)`", body)]
        if not named:
            err("%s: names no skill" % rel)
        if "\nClose with one next step" not in body:
            err("%s: no line that begins 'Close with one next step'" % rel)
        for s in named:
            if not (plug / "skills" / s / "SKILL.md").exists():
                err("%s: skill `%s` is not in the plugin %s" % (rel, s, plug.name))
        if f.stem in skills:
            err("%s: has the name of a skill" % rel)
        if not f.stem.startswith("xnm-"):
            err("%s: a command name starts with xnm-" % rel)
        if "`%s`" % call not in catalogue:
            err("%s: not listed in SKILLS.md" % rel)
    for f in [ROOT / "README.md", *(ROOT / "docs").glob("quick-guide.md"), *(ROOT / "docs").glob("asking.md"), *sorted((ROOT / "docs" / "workflows").glob("*.md"))]:
        for call in sorted(set(re.findall(r"/(xnm-[a-z-]+:[a-z0-9-]+)", f.read_text(encoding="utf-8")))):
            plug = call.split(":")[0]
            if "/" + call not in commands and call.split(":")[1] not in skills and any((PLUGINS / g / plug).is_dir() for g in ("process", "industry", "topic")):
                err("%s: /%s does not exist" % (f.relative_to(ROOT), call))
    for e in errors:
        print("FAIL", e)
    print("\nChecked %d skills in %d plugins (%d general, %d packs): %s"
          % (len(skills), len(listed), len(general), len(packs), "ALL PASSED" if not errors else "%d FAILURES" % len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
