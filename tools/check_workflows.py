#!/usr/bin/env python3
"""Check the workflow files of this library.  Run: python tools/check_workflows.py   (exit code 1 on any failure)

A workflow is a file references/wf-NN-<slug>.md in a skill; a library may put a prefix of its own in front (abc-wf-NN-<slug>.md).
It names skills, it holds no method. tools/check_repo.py runs the same checks. They cover, for every skill that holds such files:
- file name, title and field ID agree, and no ID exists twice, here or in the companion library (docs/companion.json)
- the contract: the fields, headings and table columns in FIELDS, HEADINGS and COLUMNS, all of them, in this order, none empty.
  "workflow_fields" in tools/local_checks.json names fields that a library adds. The companion library uses the same contract
- the steps: S1, S2 and so on; every step takes something and makes a result; what it takes is an input of the field table or the result of an
  earlier step; no result is made twice; every result is taken later or stands under Results; a step that rests on a broken one
  cannot be reached
- the skills: every skill named exists here or in the companion library; the fields list the skills that the steps use
- no circle: no step starts a skill that itself runs workflows, here or in the companion library
- the quick mode: the steps that belong to it reach at least one of the results under Results
- companion skills, where "companion_field" in tools/local_checks.json names a field for them: every skill of the companion library that a step
  uses stands in that field and in the table of SKILL.md that says what is done without it, and the field says what happens without it
- references: S, R and IN numbers in the text exist, also those "of WF-NN"; every workflow ID named in plugins/ exists, and in README.md and docs/ every ID
  with a prefix that is used here; relative links and the paths `references/…` and `scripts/…` lead to a file
- the table of workflows in SKILL.md lists exactly the files, under their names
- the example holds a request in English and one in Vietnamese, and an answer

It checks the form. It cannot tell whether a workflow is a good way to work, or whether a skill does what the step says.
"""
import hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ["ID", "Purpose", "Use when", "Not when", "Needs", "Also uses", "Before the start", "Skills", "Leads to"]
HEADINGS = ["Steps", "Branches", "When something is missing", "Results", "People", "Done when", "If it goes wrong", "Example"]
COLUMNS = {"": ["Field", "Value"], "Steps": ["Step", "Does", "Skill", "Takes", "Makes", "Goes on when", "Quick"], "Branches": ["If", "Then"],
           "Results": ["Result", "For whom", "Made of"]}
FILE = re.compile(r"((?:[a-z]+-)?wf-\d{2})-[a-z0-9]+(?:-[a-z0-9]+)*\.md")
LIKE = re.compile(r"(?:[a-z]+-)?wf[-_]?\d.*\.md", re.I)      # meant as a workflow, perhaps with a wrong name
WF = r"(?:[A-Z]+-)?WF-\d+"
WF_ID = re.compile(r"(?<![\w-])%s(?!\w)" % WF)
PART = re.compile(r"(?<![\w-])(?<![A-Z] )(S\d{1,2}|R\d{1,2}|IN-\d+)(?![\w-]|\.\d)")   # not the R79 of "UN R79"
ELSEWHERE = re.compile(r"((?:(?:S\d+|R\d+|IN-\d+)(?:, | and | or | to )?)+) of (%s)" % WF)
SKILL = re.compile(r"(?<![\w-])xnm(?:-[a-z0-9]+)*(?![\w-])")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
VI = re.compile("[ăđơưĂĐƠƯạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]")


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def table(text):
    """The first table in a text as (columns, rows)."""
    lines = []
    for line in text.split("\n"):
        if line.startswith("|"):
            lines.append(cells(line))
        elif lines:
            break
    lines = [x for x in lines if not all(re.fullmatch(r":?-+:?", c) for c in x)]
    return (lines[0], lines[1:]) if lines else ([], [])


def sections(text):
    """[(heading, text)] of the ## headings; the part before the first one has the heading ''. The credit line is left out."""
    parts = re.split(r"(?m)^## (.+)$", text.split("\n---\n\n©")[0])
    return [("", parts[0])] + [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def digest(fields, headings, columns):
    return hashlib.sha256(json.dumps([fields, headings, columns], sort_keys=True).encode("utf-8")).hexdigest()[:16]


CONTRACT = digest(FIELDS, HEADINGS, COLUMNS)


def contract_of(text):
    """The contract that a workflow file follows, as a hash of its fields, headings and columns. tools/companion.py records it."""
    parts = sections(text)
    return digest([r[0] for r in table(parts[0][1])[1]], [h for h, _ in parts[1:]],
                  {h: table(t)[0] for h, t in parts if table(t)[0]})


def title(text):
    m = re.search(r"(?m)^# (%s) (.+)$" % WF, text)
    return (m.group(1), m.group(2).strip()) if m else ("", "")


def workflow_files(root):
    return sorted(f for f in root.glob("plugins/*/*/skills/*/references/*.md") if LIKE.fullmatch(f.name))


def id_of(path):
    m = FILE.fullmatch(path.name)
    return m.group(1).upper() if m else ""


def read(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def check_form(text, extra):
    """Fields, headings and columns against the contract."""
    found, parts = [], sections(text)
    heads = [h for h, _ in parts[1:]]
    for h in HEADINGS:
        if heads.count(h) != 1:
            found.append("the heading '## %s' %s" % (h, "is missing" if h not in heads else "stands there twice"))
    found += ["the heading '## %s' is not part of the contract" % h for h in heads if h not in HEADINGS]
    if sorted(heads) == sorted(HEADINGS) and heads != HEADINGS:
        found.append("the headings are not in the order of the contract: %s" % ", ".join(HEADINGS))
    for h, t in parts:
        if h in HEADINGS and not t.strip():
            found.append("the section '%s' is empty" % h)
        elif h in COLUMNS:
            cols, rows = table(t)
            where = "the table under '%s'" % h if h else "the field table"
            if cols != COLUMNS[h]:
                found.append("%s has the columns '%s'; the contract has '%s'" % (where, " | ".join(cols) or "none", " | ".join(COLUMNS[h])))
                continue
            if not rows:
                found.append("%s has no row" % where)
            for r in rows:
                if len(r) != len(cols):
                    found.append("%s: the row '%s' has %d cells instead of %d" % (where, r[0], len(r), len(cols)))
                else:
                    found += ["%s: '%s' is empty in the row '%s'" % (where, c, r[0]) for c, v in zip(cols, r) if not v]
    names = [r[0] for r in table(parts[0][1])[1]]
    for n in FIELDS + extra:
        if names.count(n) != 1:
            found.append("the field '%s' %s" % (n, "is missing" if n not in names else "stands there twice"))
    found += ["the field '%s' is not part of the contract" % n for n in names if n not in FIELDS + extra]
    if sorted(n for n in names if n in FIELDS) == sorted(FIELDS) and [n for n in names if n in FIELDS] != FIELDS:
        found.append("the fields are not in the order of the contract: %s" % ", ".join(FIELDS))
    return found


def made_in(cell):
    """The results a step makes: the IDs that begin an item, so not the R2 in 'R4 prototype, built from R2'."""
    return re.findall(r"(?:^|[,;]|\band\b|\+)\s*(R\d+)\b", cell)


def read_steps(text):
    """What can be referred to: (inputs, steps as [(ID, skill cell, takes, makes)])."""
    parts = dict(sections(text))
    fields = {r[0]: r[-1] for r in table(parts[""])[1]}
    inputs = re.findall(r"\bIN-\d+\b", fields.get("Needs", "") + " " + fields.get("Also uses", ""))
    cols, rows = table(parts.get("Steps", ""))
    steps = [(r[0], r[2], r[3], made_in(r[4])) for r in rows if cols == COLUMNS["Steps"] and len(r) == len(cols)]
    return inputs, steps


def check_steps(text):
    """The inputs, steps and results, and how they connect."""
    found, parts = [], dict(sections(text))
    inputs, steps = read_steps(text)
    if not steps:
        return found
    if not inputs:
        found.append("the fields 'Needs' and 'Also uses' name no input (IN-1, IN-2 and so on)")
    found += ["the input %s stands in the field table twice" % i for i in sorted({i for i in inputs if inputs.count(i) > 1})]
    if [s[0] for s in steps] != ["S%d" % n for n in range(1, len(steps) + 1)]:
        found.append("the steps are numbered %s; expected S1 to S%d in order" % (", ".join(s[0] for s in steps), len(steps)))
    maker = {}
    for sid, _, _, makes in steps:
        for r in makes:
            if r in maker:
                found.append("%s is made by %s and by %s; a new version gets an ID of its own" % (r, maker[r], sid))
            maker.setdefault(r, sid)
    ready, broken, taken = set(inputs), {}, set()
    for sid, _, takes, makes in steps:
        ids = PART.findall(takes)
        if re.search(r"(?:R|IN-)\d+\s*(?:to|until|-|–)\s*(?:R|IN-)?\d", takes):
            found.append("%s takes a range ('%s'); write every ID" % (sid, takes))
        if not makes:
            found.append("%s makes no result with an ID (R1, R2 and so on)" % sid)
        if not ids:
            found.append("%s takes no input and no result, so nothing leads to it" % sid)
        for i in ids:
            if i in broken:
                found.append("%s cannot be reached: it takes %s, and %s, which makes it, cannot be done" % (sid, i, broken[i]))
            elif i in ready:
                taken.add(i)
                continue
            elif i in maker:
                found.append("%s takes %s, which is made only by %s" % (sid, i, "the step itself" if maker[i] == sid else "the later step " + maker[i]))
            elif i.startswith("S"):
                found.append("%s takes %s; it has to name the result of that step" % (sid, i))
            else:
                found.append("%s takes %s, which is %s" % (sid, i, "no input of the field table" if i.startswith("IN") else "made by no step"))
        if ids and set(ids) <= ready:
            ready |= set(makes)
        else:
            for r in makes:
                broken.setdefault(r, sid)
    cols, rows = table(parts.get("Results", ""))
    final = set()
    for r in rows if cols == COLUMNS["Results"] else []:
        ids = PART.findall(r[-1])
        final |= set(ids)
        if not ids:
            found.append("Results: '%s' does not say which result it is made of" % r[0])
        found += ["Results: '%s' is made of %s, which no step makes" % (r[0], i) for i in ids if i.startswith("R") and i not in maker]
    used = {i for _, _, takes, _ in steps for i in PART.findall(takes)}
    found += ["%s, made by %s, is taken by no later step and does not stand under Results" % (r, s) for r, s in maker.items() if r not in used | final]
    return found


def check_quick(text):
    """The steps of the quick mode have to end in something the user gets."""
    parts = dict(sections(text))
    cols, rows = table(parts.get("Steps", ""))
    if cols != COLUMNS["Steps"] or any(len(r) != len(cols) for r in rows):
        return []
    quick = [r for r in rows if not re.match(r"no\b", r[-1], re.I)]
    final = {i for r in table(parts.get("Results", ""))[1] for i in PART.findall(r[-1])}
    if not quick:
        return ["no step belongs to the quick mode"]
    if not final & {x for r in rows for x in made_in(r[4])}:
        return []                                             # check_steps reports it: the results do not hold together at all
    return [] if final & {x for r in quick for x in made_in(r[4])} else ["the steps of the quick mode reach none of the results under Results"]


def check_delegation(text, runners):
    return ["%s starts %s, which runs workflows itself: a circle" % (s[0], n) for s in read_steps(text)[1] for n in sorted(set(SKILL.findall(s[1])) & runners)]


def with_page(holder):
    """The text of SKILL.md, together with the page `references/without-*.md` that it names: the table of what is done without a skill of the
    companion library may stand there, so that it is read only when one is missing."""
    text = holder.read_text(encoding="utf-8") if holder.exists() else ""
    pages = [holder.parent / p for p in dict.fromkeys(re.findall(r"`(references/without-[\w-]+\.md)`", text))]
    return "\n".join([text] + [p.read_text(encoding="utf-8") for p in pages if p.exists()])


def check_companion_use(text, field, foreign, holder):
    """What a workflow says about the skills of the companion library. `holder` is the text of the SKILL.md that holds the workflows."""
    value = {r[0]: r[-1] for r in table(sections(text)[0][1])[1]}.get(field, "")
    stated, used = set(SKILL.findall(value)) & foreign, {n for s in read_steps(text)[1] for n in SKILL.findall(s[1])} & foreign
    before = set(SKILL.findall(re.split(r"\bWithout (?:it|them)\b", value)[0])) & foreign
    found = ["%s belongs to the companion library and is used by a step, but not listed under '%s'" % (n, field) for n in sorted(used - before)]
    found += ["%s is listed under '%s' but no step uses it" % (n, field) for n in sorted(stated - used)]
    if used and not re.search(r"\bWithout (?:it|them)\b\W*\w+", value):
        found.append("'%s' does not say what is done without them" % field)
    listed = {n for line in holder.split("\n") if line.startswith("|") for n in SKILL.findall(cells(line)[0])}
    return found + ["%s can be missing, but no row of the table in SKILL.md, or in the page references/without-*.md it names, says what is then done and left out" % n for n in sorted(used - listed)]


def check_text(text, others, here):
    """S, R and IN numbers in the running text. `others` holds the text of the workflows of this library by ID."""
    found = []

    def exists(source):
        inputs, steps = read_steps(source)
        return set(inputs) | {s[0] for s in steps} | {r for s in steps for r in s[3]}

    def elsewhere(m):
        if m.group(2) in others:
            for i in sorted(set(PART.findall(m.group(1))) - exists(others[m.group(2)])):
                found.append("'%s': %s has no %s" % (m.group(0), m.group(2), i))
        return ""
    for h, t in sections(text):
        t = ELSEWHERE.sub(elsewhere, t)
        if h in ("Steps", "Results"):                         # Takes, Makes and Made of are checked with the steps
            keep = [c for c in range(9) if COLUMNS[h][c:c + 1] and COLUMNS[h][c] not in ("Step", "Takes", "Made of")]
            t = "\n".join(" ".join(r[c] for c in keep if c < len(r)) for r in table(t)[1])
        found += ["%s: names %s, which does not exist in this workflow" % (h or "field table", i) for i in sorted(set(PART.findall(t)) - here)]
    return found


def check_example(text):
    t, found = dict(sections(text)).get("Example", ""), []
    if not t.strip():
        return found
    for language in ("English", "Vietnamese"):
        m = re.search(r"(?m)^\*\*%s:\*\*[ \t]*(.*)$" % language, t)
        if not m or not m.group(1).strip():
            found.append("the example has no request in %s (a line that starts with **%s:**)" % (language, language))
        elif (language == "Vietnamese") != bool(VI.search(m.group(1))):
            found.append("the request after **%s:** is not in %s" % (language, language))
    if not re.search(r"(?m)^\*\*Answer[^*\n]*\*\*[ \t]*\S", t):
        found.append("the example has no answer (a line that starts with **Answer)")
    return found


def check_catalogue(folder, files, names):
    """The table of workflows in SKILL.md against the files."""
    if not (folder / "SKILL.md").exists():
        return ["there is no SKILL.md beside the workflow files"]
    found, listed = [], []
    for line in (folder / "SKILL.md").read_text(encoding="utf-8").split("\n"):
        row = cells(line) if line.startswith("|") else [""]
        if not re.fullmatch(WF, row[0]):
            continue
        paths = re.findall(r"references/([\w.-]+\.md)", line)
        if len(paths) != 1:
            found.append("the row %s of the table names %s" % (row[0], "no file" if not paths else "more than one file"))
            continue
        name = paths[0]
        if name in listed:
            found.append("the table lists references/%s twice" % name)
        listed.append(name)
        if name not in files:
            found.append("the table lists references/%s, which does not exist" % name)
        elif id_of(files[name]) and id_of(files[name]) != row[0]:
            found.append("the table lists references/%s as %s" % (name, row[0]))
        elif names.get(name) and not re.match(re.escape(names[name]) + r"(?![\w ])", row[1].replace("`", "").replace("[", "")):
            found.append("the table gives %s another name than its file, '%s'" % (row[0], names[name]))
    return found + ["the table does not list references/%s" % n for n in sorted(files) if n not in listed]


def check_paths(folder, f, text, skills):
    """Relative links, and paths in backticks: they lead from the skill, or from another skill named in the same line."""
    found = []
    for i, line in enumerate(text.split("\n"), 1):
        for goal in LINK.findall(line):
            if not re.match(r"[a-z][a-z0-9+.-]*:|#", goal, re.I) and not (f.parent / goal.split("#")[0]).exists():
                found.append("line %d: the link %s leads to nothing" % (i, goal))
        places = [folder] + [skills[n] for n in SKILL.findall(line) if skills.get(n)]
        for goal in re.findall(r"`((?:references|scripts)/[\w./-]+\.\w+)`", line):
            foreign = any(n in skills and skills[n] is None for n in SKILL.findall(line))    # a skill of the companion library: not to be seen from here
            if f.name == "SKILL.md" and LIKE.fullmatch(goal.split("/")[-1]):
                continue                                                                     # check_catalogue reports these
            if not foreign and "xnm-<" not in line and not any((p / goal).exists() for p in places):
                found.append("line %d: names %s, which does not exist" % (i, goal))
    return found


def run(root=ROOT):
    """All problems, as a list of sentences."""
    root, problems = pathlib.Path(root), []
    comp, local = read(root / "docs" / "companion.json"), read(root / "tools" / "local_checks.json")
    extra, field = local.get("workflow_fields", []), local.get("companion_field")
    skills = {n: None for n in comp.get("skills", {})}
    skills.update({f.parent.name: f.parent for f in root.glob("plugins/*/*/skills/*/SKILL.md")})
    files = workflow_files(root)
    texts = {f: f.read_text(encoding="utf-8") for f in files}
    runners = {f.parent.parent.name for f in files} | {w.get("skill") for w in comp.get("workflows", {}).values()}
    foreign = {n for n, folder in skills.items() if folder is None}
    owner = {i: "the companion library" for i in comp.get("workflows", {})}
    if files and comp.get("workflow_contract", CONTRACT) != CONTRACT:
        problems.append("docs/companion.json: the workflows of the companion library follow another contract than tools/check_workflows.py here; "
                        "use the same version of this script in both, then run tools/companion.py")
    by_id = {}
    for f in files:
        rel, wid = f.relative_to(root).as_posix(), id_of(f)
        if not wid:
            problems.append("%s: the file name is not wf-NN-<slug>.md, with two digits and small letters" % rel)
            continue
        if wid in owner:
            problems.append("%s: the ID %s is already used by %s" % (rel, wid, owner[wid]))
        owner.setdefault(wid, rel)
        by_id.setdefault(wid, texts[f])
    for f, text in texts.items():
        rel, wid, (tid, _), parts = f.relative_to(root).as_posix(), id_of(f), title(text), sections(text)
        fields = {r[0]: r[-1] for r in table(parts[0][1])[1]}
        found = check_form(text, extra)
        if not tid:
            found.append("the title is not '# <ID> <name>'")
        for what, value in (("title", tid), ("field ID", fields.get("ID", ""))):
            if wid and value and value != wid:
                found.append("the %s says %s, the file name says %s" % (what, value, wid))
        found += check_steps(text) + check_example(text) + check_quick(text) + check_delegation(text, runners)
        if field:
            holder = f.parent.parent / "SKILL.md"
            found += check_companion_use(text, field, foreign, with_page(holder))
        inputs, steps = read_steps(text)
        if steps:
            found += check_text(text, by_id, set(inputs) | {s[0] for s in steps} | {r for s in steps for r in s[3]})
        found += ["names the skill %s, which exists neither here nor in docs/companion.json" % n for n in sorted(set(SKILL.findall(text)) - set(skills))
                  if n not in {p.parent.name for p in root.glob("plugins/*/*/plugin.json")} | {x.get("plugin") for x in comp.get("skills", {}).values()}]
        stated = set(SKILL.findall(" ".join(fields.get(n, "") for n in ["Skills"] + extra)))
        used = {n for s in steps for n in SKILL.findall(s[1])}
        if steps:
            found += ["%s is used by a step but not listed under 'Skills'" % n for n in sorted(used - stated)]
            rest = " ".join(t for h, t in parts[1:])
            found += ["%s is listed under 'Skills' but no step or branch uses it" % n for n in sorted(stated - set(SKILL.findall(rest)))]
        problems += ["%s: %s" % (rel, p) for p in found]
    for folder in sorted({f.parent.parent for f in files}):
        mine = {f.name: f for f in files if f.parent.parent == folder}
        problems += ["%s: %s" % ((folder / "SKILL.md").relative_to(root).as_posix(), p)
                     for p in check_catalogue(folder, mine, {n: title(texts[f])[1] for n, f in mine.items()})]
        for f in sorted(folder.rglob("*.md")):
            problems += ["%s %s" % (f.relative_to(root).as_posix(), p) for p in check_paths(folder, f, f.read_text(encoding="utf-8"), skills)]
    if owner:
        prefixes = {i.rsplit("-", 1)[0] for i in owner}
        for f in sorted(root.glob("plugins/**/*.md")) + [root / "README.md"] + sorted(root.glob("docs/**/*.md")):
            text = f.read_text(encoding="utf-8") if f.exists() else ""
            named = set(WF_ID.findall(re.sub(r"(?m)^\| *%s \|.*references/.*$" % WF, "", text)))     # those rows: check_catalogue
            problems += ["%s: names the workflow %s, which does not exist" % (f.relative_to(root).as_posix(), i) for i in sorted(named - set(owner))
                         if "plugins" in f.relative_to(root).parts or i.rsplit("-", 1)[0] in prefixes]
    return problems


if __name__ == "__main__":
    result = run()
    for p in result:
        print("FAIL", p)
    print("Checked %d workflows: %s" % (len(workflow_files(ROOT)), "ALL PASSED" if not result else "%d FAILURES" % len(result)))
    sys.exit(1 if result else 0)
