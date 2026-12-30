#!/usr/bin/env python3
"""Tests of tools/check_docs.py, and of the language rule in tools/check_repo.py, with planted faults: every fault must be reported, and sound
pages must pass.
The tests build a small library of their own in a temporary folder. Run: python tools/test_check_docs.py"""
import importlib.util, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent


def load(tool):
    spec = importlib.util.spec_from_file_location(tool, HERE / (tool + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cd, cr = load("check_docs"), load("check_repo")
results = []

# a library with 2 skills in xnm-one, 1 pack in xnm-field, and a companion with 1 skill in xnm-far: 3 skills here, 2 without the pack, 4 in all
SOUND = """# Library

**3 skills in 2 plugins**, see [how it works](#how-it-works-in-short) and [details](docs/architecture.md#two-parts).

## How it works, in short
```mermaid
%s
```
## One: [`xnm-one`](plugins/process/xnm-one)
It has 2 skills.
"""
FLOW = """flowchart TB
  ask["/xnm-one:xnm-go, with (brackets) & signs"] --> choose{Clear?}
  subgraph library["Library"]
    choose -->|yes| run([xnm-alpha])
    choose -- not yet --> wait & stop
  end
  far["xnm-far-skill"] -.-> run
  library ==> done"""


def case(name, ok):
    results.append(ok)
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


def problems(readme, page="# Architecture\n\n## Two parts\ntext\n", **more):
    """The problems of a library with these pages. A further page is given as docs__asking="text" for docs/asking.md."""
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp).resolve()
        for plugin, skill in (("process/xnm-one", "xnm-alpha"), ("process/xnm-one", "xnm-beta"), ("industry/xnm-field", "xnm-field-pack")):
            folder = root / "plugins" / plugin
            (folder / "skills" / skill).mkdir(parents=True)
            (folder / "skills" / skill / "SKILL.md").write_text("x", encoding="utf-8")
            (folder / "plugin.json").write_text("{}", encoding="utf-8")
        (root / "plugins/process/xnm-one/commands").mkdir()
        (root / "plugins/process/xnm-one/commands/xnm-go.md").write_text("x", encoding="utf-8")
        (root / "docs").mkdir()
        (root / "docs/companion.json").write_text(json.dumps({"skills": {"xnm-far-skill": {"plugin": "xnm-far"}}, "commands": ["xnm-away"]}), encoding="utf-8")
        (root / "README.md").write_text(readme, encoding="utf-8")
        if page is not None:
            (root / "docs/architecture.md").write_text(page, encoding="utf-8")
        for name, text in more.items():
            f = root / (name.replace("__", "/") + ".md")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        return cd.run(root)


def reported(name, found, words, count=1):
    ok = len(found) == count and all(words in p for p in found)
    case(name, ok)
    if not ok:
        print("      reported: %s" % found)


def diagram(name, body, words):
    reported(name, problems(SOUND % body), words)


found = problems(SOUND % FLOW)
case("sound pages pass", not found)
print("".join("      reported: %s\n" % p for p in found), end="")
case("nodes: labels, arrow texts and subgraphs do not count", cd.nodes("flowchart", FLOW) == {"ask", "choose", "run", "wait", "stop", "far", "done"})
case("nodes: states", cd.nodes("stateDiagram-v2", '[*] --> Idle\nIdle --> Busy : start -> now\nstate "On hold" as Hold\nBusy --> [*]') == {"Idle", "Busy", "Hold"})
case("nodes: participants, declared or not", cd.nodes("sequenceDiagram", "participant A as Ann\nA->>B: hello\nB-->>C: a-->b\nNote over A: x") == {"A", "B", "C"})

reported("diagram: not closed", problems("# T\n```mermaid\nflowchart TB\n  a --> b\n\n## Next\ntext\n"), "not closed")
reported("diagram: not closed before the next block", problems("# T\n```mermaid\nflowchart TB\n  a --> b\n\n```json\n{}\n```\n"), "not closed")
diagram("diagram: unknown type", "flowchat TB\n  a --> b", "starts with 'flowchat'")
diagram("diagram: empty", "", "starts with ''")
diagram("diagram: init directive", '%%{init: {"theme": "dark"}}%%\nflowchart TB\n  a --> b', "init directive")
diagram("diagram: configuration block", "---\nconfig:\n  look: x\n---\nflowchart TB\n  a --> b", "configuration block")
diagram("diagram: classDef", "flowchart TB\n  a --> b\n  classDef x font-size:9px", "sets colours")
diagram("diagram: style", "flowchart TB\n  a --> b\n  style a fill:#fff", "sets colours")
diagram("diagram: 14 nodes pass, 15 do not", "flowchart TB\n  " + " --> ".join("n%d" % i for i in range(15)), "15 nodes")
case("diagram: 14 nodes", not problems(SOUND % ("flowchart TB\n  " + " --> ".join("n%d" % i for i in range(14)))))
diagram("diagram: name that does not exist", "flowchart TB\n  a[xnm-gamma] --> b", "names xnm-gamma")
case("diagram: a command of the companion", not problems(SOUND % "flowchart TB\n  a[xnm-away] --> b"))
reported("diagram in the second page", problems(SOUND % FLOW, "# A\n## Two parts\n```mermaid\npie\n```\n"), "docs/architecture.md line 3")

plain = SOUND % FLOW
reported("number: wrong total of skills", problems(plain.replace("**3 skills", "**5 skills")), "'5 skills'")
reported("number: wrong number of plugins", problems(plain.replace("2 plugins", "9 plugins")), "'9 plugins'")
reported("number: wrong count under the heading of a plugin", problems(plain.replace("It has 2", "It has 6")), "xnm-one: 2")
reported("number: with a word between", problems(plain + "\nAll 7 general skills.\n"), "'7 skills'")
case("number: without packs, and both libraries together", not problems(plain + "\nThe 2 general skills, or 4 skills with both.\n"))
reported("number: inside a diagram", problems(SOUND % 'flowchart TB\n  a["All<br/>8 skills"] --> b'), "'8 skills'")

reported("link: file that does not exist", problems(plain + "\n[x](docs/none.md)\n"), "docs/none.md leads to nothing")
reported("link: out of the repository", problems(plain + "\n[x](../)\n"), "leads to nothing")
reported("link: anchor on the same page", problems(plain + "\n[x](#none)\n"), "heading that does not exist")
reported("link: anchor on another page", problems(plain + "\n[x](docs/architecture.md#none)\n"), "heading that does not exist")
case("link: second heading of the same name", not problems(plain + "\n## Twice\n## Twice\n[x](#twice-1)\n"))
case("link: web addresses and code blocks are left alone", not problems(plain + "\n[x](https://example.org/#a)\n```\n[x](none.md)\n```\n"))
reported("page missing", problems(plain.replace("docs/architecture.md#two-parts", "docs"), None), "docs/architecture.md is missing")

guide = "# Guide\n\n## First week\n[back](../README.md) and [below](#first-week), 3 skills\n"
reported("guides: a page with a wrong number", problems(plain, docs__asking="# Asking\n\n9 skills\n"), "docs/asking.md line 3: '9 skills'")
reported("guides: a page with a wrong link", problems(plain, docs__asking="# Asking\n\n[x](workflows/none.md)\n"), "docs/asking.md line 3: the link workflows/none.md")
reported("guides: a wrong anchor between pages", problems(plain, docs__workflows__README=guide.replace("../", "../../"),
         docs__workflows__lead="# Lead\n[x](README.md#last-week)\n"), "docs/workflows/lead.md line 2: the link README.md#last-week")
reported("guides: a wrong number in a workflow page", problems(plain, docs__workflows__lead="# Lead\n7 plugins\n"), "'7 plugins'")
reported("guides: a wrong name in a diagram", problems(plain, docs__workflows__lead="# L\n```mermaid\nflowchart TB\n  a[xnm-gamma] --> b\n```\n"), "xnm-gamma")
case("guides: sound pages pass", not problems(plain, docs__asking=guide, docs__workflows__README=guide.replace("../", "../../")))
case("guides: other pages under docs keep their own numbers and links", not problems(plain, docs__examples__one="# One\n9 skills, [x](none.md)\n"))

line = '**Vietnamese:** "Màn hình này ổn chưa?"\n'
for rel in ("README.md", "docs/quick-guide.md", "docs/asking.md", "docs/workflows/designer-guide.md"):
    case("language: example as a line and in a list, %s" % rel, not cr.foreign(rel, "# T\n%s- %s" % (line, line)))
case("language: example as a line in a workflow", not cr.foreign("plugins/process/xnm-one/skills/xnm-alpha/references/wf-01-x.md", line))
case("language: no list form in a skill", cr.foreign("plugins/process/xnm-one/skills/xnm-alpha/SKILL.md", "- " + line))
case("language: no list form in another page", cr.foreign("docs/conventions.md", "- " + line))
case("language: Vietnamese text without the label", cr.foreign("docs/asking.md", line + "\nMàn hình này ổn chưa?\n"))
case("language: the label inside a sentence", cr.foreign("docs/asking.md", "Say " + line))
import tempfile, types
with tempfile.TemporaryDirectory() as tmp:
    top = pathlib.Path(tmp)
    def entry(desc="Start here for it, or call xnm-x alone for a menu.", menu="1. a\n2. b\n3. c\n4. d", look='interface:\n  display_name: "X"\n  default_prompt: "Use $xnm-x to go."\n', readme="# X\n## Start here\n`$xnm-x`\n", other="Plain.", hide=("xnm-y",)):
        found = {}
        for n, d in (("xnm-x", desc), ("xnm-y", other)):
            f = top / "p/skills" / n / "SKILL.md"
            (f.parent / "agents").mkdir(parents=True, exist_ok=True)
            f.write_text('---\nname: %s\ndescription: "%s"\n%s---\n' % (n, d, "user-invocable: false\n" if n in hide else ""), encoding="utf-8")
            (f.parent / "agents/openai.yaml").write_text(look, encoding="utf-8")
            found[n] = (f, "\n## The menu\n%s\n" % menu)
        (top / "README.md").write_text(readme, encoding="utf-8")
        return cr.entry_faults(found, "xnm-x", top)
    case("entry: a sound one", entry() == [])
    case("entry: another skill that calls itself the start", len(entry(other="Start here too.")) == 1)
    case("entry: another skill that the menu lists too", len(entry(hide=())) == 1)
    case("entry: the entry itself is not in the menu", len(entry(hide=("xnm-x", "xnm-y"))) == 1)
    case("entry: a menu of nine lines", len(entry(menu="\n".join("%d. x" % i for i in range(1, 10)))) == 1)
    case("entry: no word on what the name alone does", len(entry(desc="Start here.")) == 1)
    case("entry: a field that OpenAI does not know", len(entry(look='interface:\n  autocomplete: "x"\n  default_prompt: "Use $xnm-x to go."\n')) == 1)
    case("entry: not in the README", len(entry(readme="# X\n")) == 1)
    case("entry: the name does not exist", len(cr.entry_faults({}, "xnm-x", top)) == 1)
sizes = {"Research": 3}
case("numbers: the size of the area named in the heading", not cd.check_numbers("x", "#### 1 · Research\n3 skills", sizes, {"skills": {9}, "plugins": {1}}))
case("numbers: another number under it", bool(cd.check_numbers("x", "#### 1 · Research\n4 skills", sizes, {"skills": {9}, "plugins": {1}})))
for text, sound, name in (('"Plain words: with a colon"', 1, "a colon inside quotes"), ('"for "what if" and more"', 0, "quotation marks inside quotes"), (r'"for \"what if\" and more"', 1, "marked quotation marks"),
                          ("Plain words", 1, "no quotes"), ("Plain words: and more", 0, "a colon without quotes"), ('"Open', 0, "a quote that does not end")):
    case("description: %s %s" % (name, "is fine" if sound else "is a fault"), bool(cr.description_fault("---\nname: x\ndescription: %s\n" % text)) != bool(sound))
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
