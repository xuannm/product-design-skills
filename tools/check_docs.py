#!/usr/bin/env python3
"""Check the diagrams, numbers and links of the documentation.  Run: python tools/check_docs.py   (exit code 1 on any failure)

tools/check_repo.py runs the same checks. They cover:
- Mermaid diagrams in README.md and in every Markdown file under docs/: the block is closed; it starts with one of the types in TYPES;
  it holds no init directive, no configuration block and no colour, so that GitHub can draw it in light and dark; it has at most
  MAX_NODES nodes; every name in it that starts with xnm- is a skill, plugin or command here or in docs/companion.json
- numbers in README.md, docs/architecture.md, docs/quick-guide.md, docs/asking.md and docs/workflows/*.md: "16 skills" or "23 review skills" has to be a true count. Where the line, or else the
  heading above it, names a plugin, that is the count of this plugin or of a whole library; elsewhere the count of a whole library, with or
  without its packs, or of both libraries together. "N plugins" is checked against the plugins of a library or of one kind.
  Numbers written as words are not checked
- links in the same files: a relative link leads to a file or folder of this repository, and an anchor to a heading

It does not draw a diagram: a block that passes can still have a syntax error, which GitHub shows in place of the picture.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ("README.md", "docs/architecture.md")                     # have to exist
GUIDES = ("docs/quick-guide.md", "docs/asking.md", "docs/workflows/*.md")                # checked like PAGES where they exist; a link to a missing one is a fault
TYPES = ("flowchart", "graph", "stateDiagram", "stateDiagram-v2", "sequenceDiagram")   # the types whose nodes are counted below
MAX_NODES = 14
NAME = re.compile(r"(?<![\w-])xnm(?:-[a-z0-9]+)*(?![\w-])")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^\s`]*)[^`]*$")
COLOUR = re.compile(r"^\s*(?:classDef|style|linkStyle)\b|^\s*rect\s+rgb|\b(?:fill|stroke|color)\s*:", re.M)
SKIP = re.compile(r"^(?:subgraph|end|direction|class|click|note|accTitle|accDescr)\b")
COUNT = re.compile(r"(?<![\w.-])(\d+) (?:[a-z][a-z-]* )?(skills|plugins?)\b")
LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|\b(?:href|src)=\"([^\"]+)\"")


def split(text):
    """The lines outside code blocks as [(line number, line)], and the code blocks as [(line number, type, content, closed)]."""
    prose, blocks, open_block = [], [], None
    for i, line in enumerate(text.split("\n"), 1):
        m = FENCE.match(line)
        if open_block:
            mark = open_block[0]
            if m and m.group(1)[0] == mark[0] and len(m.group(1)) >= len(mark) and not m.group(2):
                blocks.append((open_block[1], open_block[2], "\n".join(open_block[3]), True))
                open_block = None
            else:
                open_block[3].append(line)
        elif m:
            open_block = (m.group(1), i, m.group(2).lower(), [])
        else:
            prose.append((i, line))
    if open_block:
        blocks.append((open_block[1], open_block[2], "\n".join(open_block[3]), False))
    return prose, blocks


def nodes(kind, body):
    """The names of the nodes, states or participants of a diagram. Subgraphs and the start and end points of a state diagram do not count."""
    found, groups = set(), set()
    for line in body.split("\n"):
        line = line.split("%%")[0].strip()
        if kind == "sequenceDiagram":
            m = re.match(r"(?:create\s+)?(?:participant|actor)\s+([^\s@]+)", line)
            n = re.match(r"([\w ]+?)\s*(?:<<)?-{1,2}(?:>>|>|x|\))[+-]?\s*([\w ]+?)\s*:", line)
            found.update([m.group(1)] if m else [g.strip() for g in n.groups()] if n else [])
        elif kind.startswith("stateDiagram"):
            m = re.match(r'state\s+(?:"[^"]*"\s+as\s+)?([\w.-]+)', line)
            if m:
                found.add(m.group(1))
            elif not SKIP.match(line):
                line = line.split(":")[0]
                found.update(s.strip() for s in line.split("-->") if re.fullmatch(r"[\w.-]+", s.strip()) and s.strip("- "))
        else:
            m = re.match(r"subgraph\s+([\w-]+)", line)
            if m:
                groups.add(m.group(1))
            if SKIP.match(line):
                continue
            line = re.sub(r'"[^"]*"', "", line)                                           # labels in quotes
            line = re.sub(r"\|[^|]*\|", " ", line)                                        # text on an arrow: -->|text|
            line = re.sub(r"(?:--|==|-\.)\s+[^-=.>]*?\s*(?=(?:-{2,}|={2,}|\.-+)>?)", "", line)   # text on an arrow: -- text -->
            while re.search(r"[\[({][^\[\](){}]*[\])}]", line):
                line = re.sub(r"[\[({][^\[\](){}]*[\])}]", " ", line)                     # labels without quotes, and shapes
            line = re.sub(r":::[\w-]+|@", " ", line)
            for part in re.split(r"\s*(?:[<xo]?(?:-{2,}|={2,}|-?\.+-+|~{3,})[>xo]?|&|;)\s*", line):
                if re.fullmatch(r"[A-Za-z_][\w-]*", part.strip()):
                    found.add(part.strip())
    return found - groups


def slug(heading):
    """The anchor GitHub gives to a heading."""
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading).replace("`", "").strip().lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(text):
    seen, found = {}, set(re.findall(r"\b(?:id|name)=\"([^\"]+)\"", text))
    for _, line in split(text)[0]:
        m = re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if m:
            s = slug(m.group(1))
            found.add(s if s not in seen else "%s-%d" % (s, seen[s]))
            seen[s] = seen.get(s, 0) + 1
    return found


def library(root):
    """What exists: the known names, the number of skills per plugin, and the numbers that are true for a whole library."""
    plugins = {p.parent.name: p.parent for p in root.glob("plugins/*/*/plugin.json")}
    here = {n: [s.parent.name for s in p.glob("skills/*/SKILL.md")] for n, p in plugins.items()}
    kinds = {}
    for p in plugins.values():
        kinds[p.parent.name] = kinds.get(p.parent.name, 0) + 1
    known = set(plugins) | {s for names in here.values() for s in names} | {f.stem for f in root.glob("plugins/*/*/commands/*.md")}
    there, f = {}, root / "docs" / "companion.json"
    if f.exists():
        other = json.loads(f.read_text(encoding="utf-8"))
        for name, info in other["skills"].items():
            there.setdefault(info["plugin"], []).append(name)
        known |= set(there) | set(other["skills"]) | set(other.get("commands", []))
    totals = {"skills": set(), "plugins": set(kinds.values()) | {len(plugins) - kinds.get("process", 0)}}
    apart = {}                                                  # each companion library by itself, and with this one: {library: {plugin: [skill]}}
    for name, info in (json.loads(f.read_text(encoding="utf-8"))["skills"] if f.exists() else {}).items():
        apart.setdefault(info.get("library", ""), {}).setdefault(info["plugin"], []).append(name)
    for part in [here, there, {**here, **there}] + [x for a in apart.values() for x in (a, {**here, **a})]:
        names = [s for skills in part.values() for s in skills]
        totals["skills"] |= {len(names), len([s for s in names if not s.endswith("-pack")])}
        totals["plugins"].add(len(part))
    for numbers in totals.values():
        numbers.discard(0)
    sizes = {n: len(s) for n, s in {**here, **there}.items()}
    if (root / "tools" / "areas.json").exists():                # a heading may be the title of an area, with a number before it
        sizes.update({a["title"]: len(a["skills"]) for a in json.loads((root / "tools" / "areas.json").read_text(encoding="utf-8"))["areas"]})
    return known, sizes, totals


def check_diagrams(rel, blocks, known):
    problems = []
    for start, kind, body, closed in blocks:
        if kind != "mermaid":
            continue
        at = "%s line %d: the diagram" % (rel, start)
        if not closed or re.search(r"^ {0,3}(?:```|#{1,6} )", body, re.M):
            problems.append("%s is not closed with ```" % at)
            continue
        first = next((l.strip() for l in body.split("\n") if l.strip() and not re.match(r"\s*%%(?!\{)", l)), "")
        if re.search(r"%%\s*\{", body) or first == "---":
            problems.append("%s holds an init directive or a configuration block" % at)
        if COLOUR.search(re.sub(r'"[^"]*"', "", body)):
            problems.append("%s sets colours or styles; leave them to GitHub, for light and dark" % at)
        word = first.split(" ")[0].rstrip(";")
        if word in TYPES:
            count = len(nodes(word, body.split(first, 1)[1]))
            if count > MAX_NODES:
                problems.append("%s has %d nodes, more than %d" % (at, count, MAX_NODES))
        elif first != "---" and not first.startswith("%%"):
            problems.append("%s starts with '%s'; known types: %s" % (at, word, ", ".join(TYPES)))
        for name in sorted(set(NAME.findall(body)) - known):
            problems.append("%s names %s, which is no skill, plugin or command" % (at, name))
    return problems


def check_numbers(rel, text, sizes, totals):
    problems, heading = [], ""
    for i, line in enumerate(text.split("\n"), 1):
        if re.match(r"#{1,6} ", line):
            heading = line
        named = set(NAME.findall(line)) & set(sizes) or set(NAME.findall(heading)) & set(sizes) or {re.sub(r"^#+ (?:\d+ · )?", "", heading).strip()} & set(sizes)
        for number, what in COUNT.findall(line):
            what = "skills" if what == "skills" else "plugins"
            allowed = totals[what] | ({sizes[n] for n in named} if what == "skills" else set())
            if int(number) not in allowed:
                problems.append("%s line %d: '%s %s' is not a true count%s" % (rel, i, number, what, " (%s)" % ", ".join(
                    "%s: %d" % (n, sizes[n]) for n in sorted(named)) if named and what == "skills" else ""))
    return problems


def check_links(root, rel, prose):
    problems = []
    for i, line in prose:
        for a, b in LINK.findall(line):
            target = a or b
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            path, _, anchor = target.partition("#")
            goal = ((root / rel).parent / path).resolve() if path else root / rel
            if not goal.exists() or root.resolve() not in [goal.resolve(), *goal.resolve().parents]:
                problems.append("%s line %d: the link %s leads to nothing in this repository" % (rel, i, target))
            elif anchor and (goal.is_dir() or anchor not in anchors(goal.read_text(encoding="utf-8"))):
                problems.append("%s line %d: the link %s names a heading that does not exist" % (rel, i, target))
    return problems


def run(root=ROOT):
    """All problems, as a list of sentences."""
    known, sizes, totals = library(root)
    problems = ["%s is missing" % rel for rel in PAGES if not (root / rel).exists()]
    pages = set(PAGES) | {f.relative_to(root).as_posix() for g in GUIDES for f in root.glob(g)}
    for f in [root / "README.md"] + sorted((root / "docs").rglob("*.md")):
        if not f.exists():
            continue
        rel, text = f.relative_to(root).as_posix(), f.read_text(encoding="utf-8")
        prose, blocks = split(text)
        problems += check_diagrams(rel, blocks, known)
        if rel in pages:
            problems += check_numbers(rel, text, sizes, totals) + check_links(root, rel, prose)
    return problems


if __name__ == "__main__":
    found = run()
    for p in found:
        print("FAIL", p)
    print("Documentation: %s" % ("ALL PASSED" if not found else "%d FAILURES" % len(found)))
    sys.exit(1 if found else 0)
