#!/usr/bin/env python3
"""Tests of tools/check_workflows.py with planted faults: every fault must be reported, and sound workflows must pass.
The tests build a small library of their own in a temporary folder. Run: python tools/test_check_workflows.py"""
import importlib.util, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_workflows", HERE / "check_workflows.py")
cw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cw)
results = []

ONE = """# WF-01 First job

| Field | Value |
|---|---|
| ID | WF-01 |
| Purpose | Get it done |
| Use when | Somebody asks |
| Not when | One result is enough (`xnm-gamma`) |
| Needs | IN-1 a request |
| Also uses | IN-2 limits |
| Before the start | Nothing |
| Skills | `xnm-alpha`, `xnm-beta` |
| Leads to | WF-02 |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists | `xnm-alpha` | IN-1, IN-2 | R1 list | it has a source | yes |
| S2 | Draws | `xnm-beta` | R1 | R2 drawing, built from R1 | it can be walked | yes |
| S3 | Checks | `xnm-alpha` | R1, R2 | R3 review | nothing is open | short |

## Branches
| If | Then |
|---|---|
| The limits are open | Do S1 of WF-02 first, then S2 |

## When something is missing
No limits: go on without IN-2.

## Results
| Result | For whom | Made of |
|---|---|---|
| Review | the team | R3 |

## People
Self-review. See `references/notes.md` and [the notes](notes.md).

## Done when
R3 is read.

## If it goes wrong
Go back to S2.

## Example
**English:** "Do this, please."
**Vietnamese:** "Làm giúp tôi việc này."

**Answer, shortened:** Done.

---

© 2026 Somebody
"""
TWO = ONE.replace("# WF-01 First job", "# WF-02 Second job").replace("| ID | WF-01 |", "| ID | WF-02 |").replace("| WF-02 |\n\n", "| WF-01 |\n\n").replace("of WF-02", "of WF-01")
SKILL = """# Workflows

| ID | Workflow | Starts from |
|---|---|---|
| WF-01 | First job: `references/wf-01-first-job.md` | a request |
| WF-02 | Second job: `references/wf-02-second-job.md` | a request |
"""
STEP2 = "| S2 | Draws | `xnm-beta` | R1 | R2 drawing, built from R1 | it can be walked | yes |\n"


def case(name, ok, detail=""):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      reported: %s" % (detail or "nothing"))


def problems(one=ONE, two=TWO, skill=SKILL, companion=None, local=None, more=None, first="wf-01-first-job.md"):
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp).resolve()
        base = root / "plugins/process/xnm-one/skills"
        files = {base / "xnm-flows/SKILL.md": skill, base / "xnm-flows/references" / first: one, base / "xnm-flows/references/wf-02-second-job.md": two,
                 base / "xnm-flows/references/notes.md": "text\n", root / "plugins/process/xnm-one/plugin.json": "{}", root / "README.md": "# Library\n"}
        files.update({base / n / "SKILL.md": "x" for n in ("xnm-alpha", "xnm-beta", "xnm-gamma")})
        files.update({root / "docs/companion.json": json.dumps(companion)} if companion is not None else {})
        files.update({root / "tools/local_checks.json": json.dumps(local)} if local is not None else {})
        files.update({root / k: v for k, v in (more or {}).items()})
        for f, text in files.items():
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding="utf-8")
        return cw.run(root)


def fault(name, words, count=1, **args):
    """The fault is reported, in these words, and nothing else is."""
    found = problems(**args)
    case(name, len(found) == count and any(words in p for p in found), found)


def swap(old, new, name, words, count=1):
    assert old in ONE, old
    fault(name, words, count, one=ONE.replace(old, new, 1))


found = problems()
case("sound workflows pass", not found, found)
case("a library without workflows passes", not cw.run(HERE / "no-such-folder"))

# IDs and names
swap("| ID | WF-01 |", "| ID | WF-07 |", "the field ID is not that of the file name", "the field ID says WF-07", 2)     # WF-07 is unknown as well
swap("# WF-01 First job", "# First job", "a title without an ID", "the title is not")
fault("an ID used twice in the library", "already used by", 1, more={"plugins/process/xnm-one/skills/xnm-more/references/wf-01-other.md": ONE.replace("[the notes](notes.md)", "").replace("`references/notes.md`", ""),
      "plugins/process/xnm-one/skills/xnm-more/SKILL.md": "| WF-01 | First job: `references/wf-01-other.md` |\n"})
fault("an ID used by the companion library", "already used by the companion library", companion={"skills": {}, "workflows": {"WF-01": {}}})
fault("a file name with one digit", "the file name is not", 5, first="wf-1-first-job.md")
swap("| Leads to | WF-02 |", "| Leads to | WF-09 |", "a next workflow that does not exist", "names the workflow WF-09")
fault("a workflow named in the README that does not exist", "README.md: names the workflow WF-08", more={"README.md": "See WF-08 and ABC-WF-01.\n"})
found = problems(one=ONE.replace("| Leads to | WF-02 |", "| Leads to | FAR-WF-03 |"), companion={"skills": {}, "workflows": {"FAR-WF-03": {}}})
case("a workflow of the companion library may be named", not found, found)

# contract
swap("| Purpose | Get it done |\n", "", "a missing field", "the field 'Purpose' is missing")
swap("| Purpose | Get it done |\n", "| Purpose | Get it done |\n| Mood | good |\n", "a field that is not in the contract", "the field 'Mood' is not part")
swap("| Purpose | Get it done |\n", "| Purpose | |\n", "an empty field", "'Value' is empty in the row 'Purpose'")
swap("| Purpose | Get it done |\n| Use when | Somebody asks |\n", "| Use when | Somebody asks |\n| Purpose | Get it done |\n", "fields in another order", "fields are not in the order")
swap("## People\nSelf-review.", "Self-review.", "a missing heading", "'## People' is missing")
swap("## People\n", "## Notes\nText.\n\n## People\n", "a heading that is not in the contract", "'## Notes' is not part")
swap("## Done when\nR3 is read.\n", "## Done when\n", "an empty section", "the section 'Done when' is empty")
swap("## Done when\nR3 is read.\n\n## If it goes wrong\nGo back to S2.\n", "## If it goes wrong\nGo back to S2.\n\n## Done when\nR3 is read.\n", "headings in another order", "headings are not in the order")
swap("| If | Then |", "| When | Then |", "another column in a table", "the table under 'Branches' has the columns 'When | Then'")
swap("| the team | R3 |", "| the team | and others | R3 |", "a row with too many cells", "has 4 cells instead of 3")
swap("| it can be walked | yes |", "| | yes |", "a step without a condition", "'Goes on when' is empty in the row 'S2'")
extra = {"workflow_fields": ["Setting"]}
fault("a field that this library adds is missing", "the field 'Setting' is missing", 2, local=extra)
added = [t.replace("| Leads to |", "| Setting | known |\n| Leads to |") for t in (ONE, TWO)]
found = problems(added[0], added[1], local=extra)
case("a field that this library adds passes", not found, found)
fault("the companion library follows another contract", "another contract", companion={"skills": {}, "workflows": {}, "workflow_contract": "0"})
case("the contract of a sound file is that of the script", cw.contract_of(ONE) == cw.CONTRACT)
case("another heading or column gives another contract", len({cw.contract_of(t) for t in (ONE, ONE.replace("| Quick |", "| Fast |"), ONE.replace("## People", "## Persons"),
     ONE.replace("| Purpose |", "| Aim |"))}) == 4)

# steps and results
swap("| R1, R2 | R3 review |", "| R1, IN-5 | R3 review |", "a step takes an input that is not in the field table", "S3 takes IN-5, which is no input", 2)   # and R2 is left over
swap("| R1, R2 | R3 review |", "| R1, R2, R8 | R3 review |", "a step takes a result nobody makes", "S3 takes R8, which is made by no step")
swap("`xnm-alpha` | IN-1, IN-2 |", "`xnm-alpha` | IN-1, R3 |", "a step takes the result of a later step; what rests on it cannot be reached", "S1 takes R3, which is made only by the later step S3", 4)
found = problems(one=ONE.replace("`xnm-alpha` | IN-1, IN-2 |", "`xnm-alpha` | IN-1, R3 |"))
case("a step behind a broken one is reported as not reachable", any("S2 cannot be reached: it takes R1" in p for p in found), found)
swap("`xnm-beta` | R1 |", "`xnm-beta` | R1, R2 |", "a step takes its own result", "made only by the step itself", 2)
swap("`xnm-beta` | R1 |", "`xnm-beta` | the list |", "a step that takes nothing", "S2 takes no input and no result", 2)
swap("| R1, R2 | R3 review |", "| R1 to R2 | R3 review |", "a range in place of the IDs", "takes a range")
swap("| R3 review |", "| a review |", "a step without a result", "S3 makes no result", 3)                               # and R3 is named elsewhere
swap("| R3 review |", "| R3 review, R4 notes |", "a result that nobody uses", "R4, made by S3, is taken by no later step")
swap("| R3 review |", "| R3 review, R2 drawing |", "a result made twice", "R2 is made by S2 and by S3")
swap("| the team | R3 |", "| the team | R3, R6 |", "Results name a result nobody makes", "is made of R6")
swap("| the team | R3 |", "| the team | all |", "Results do not say what they are made of", "does not say which result", 2)
swap("| S3 | Checks", "| S5 | Checks", "a gap in the numbers of the steps", "expected S1 to S3")
swap("Go back to S2.", "Go back to S6.", "the text names a step that does not exist", "If it goes wrong: names S6")
swap("Do S1 of WF-02 first", "Do S9 of WF-02 first", "the text names a step that the other workflow does not have", "WF-02 has no S9")
found = problems(one=ONE.replace("R3 is read.", "R3 is read. UN R79 and [R79](https://example.org) are no results; neither is R4.2."))
case("the number of a norm after 'UN' is no result", len(found) == 1 and "names R79" in found[0], found)              # the link text alone is ambiguous

# skills
swap("(`xnm-gamma`)", "(`xnm-delta`)", "a skill that does not exist", "names the skill xnm-delta")
found = problems(one=ONE.replace("(`xnm-gamma`)", "(`xnm-far-skill`)"), companion={"skills": {"xnm-far-skill": {"plugin": "xnm-far"}}})
case("a skill of the companion library may be named", not found, found)
swap("| Skills | `xnm-alpha`, `xnm-beta` |", "| Skills | `xnm-alpha` |", "a skill of a step that the fields do not list", "xnm-beta is used by a step")
swap("| Skills | `xnm-alpha`, `xnm-beta` |", "| Skills | `xnm-alpha`, `xnm-beta`, `xnm-gamma` |", "a listed skill that nothing uses", "no step or branch uses it")

# the table in SKILL.md
row = "| WF-02 | Second job: `references/wf-02-second-job.md` | a request |\n"
fault("a file that the table leaves out", "does not list references/wf-02-second-job.md", skill=SKILL.replace(row, ""))
fault("a file in the table that does not exist", "lists references/wf-03-third.md, which does not exist", skill=SKILL + row.replace("02-second-job", "03-third"), count=1)
fault("a file listed twice", "twice", skill=SKILL + row)
fault("a file listed under another ID", "as WF-01", skill=SKILL.replace("| WF-02 |", "| WF-01 |"))
fault("another name in the table than in the file", "another name", skill=SKILL.replace("Second job", "Other job"))

# example and links
swap('**English:** "Do this, please."\n', "", "no English request", "no request in English")
swap('**Vietnamese:** "Làm giúp tôi việc này."\n', "", "no Vietnamese request", "no request in Vietnamese")
swap("Làm giúp tôi việc này.", "Do this, please.", "a request in the wrong language", "is not in Vietnamese")
swap("**Answer, shortened:** Done.", "Done.", "no answer", "has no answer")
swap("[the notes](notes.md)", "[the notes](none.md)", "a link that leads to nothing", "the link none.md leads to nothing")
swap("`references/notes.md`", "`references/none.md`", "a path that leads to nothing", "names references/none.md")
found = problems(one=ONE.replace("`references/notes.md`", "`xnm-gamma`, `references/deep.md`"), more={"plugins/process/xnm-one/skills/xnm-gamma/references/deep.md": "x"})
case("a path in another skill that the line names", not found, found)
# ---- no circle, a quick mode that ends in something, and what is said about the companion library
fault("a step starts the skill that runs the workflows", "S2 starts xnm-flows, which runs workflows itself", count=1,
      one=ONE.replace("| S2 | Draws | `xnm-beta`", "| S2 | Draws | `xnm-beta`, `xnm-flows`").replace("| Skills | `xnm-alpha`, `xnm-beta` |", "| Skills | `xnm-alpha`, `xnm-beta`, `xnm-flows` |"))
OTHER = {"skills": {"xnm-far": {"plugin": "xnm-there", "general": True, "codes": []}, "xnm-runs": {"plugin": "xnm-there", "general": True, "codes": []}},
         "workflows": {"FAR-WF-01": {"name": "Far", "skill": "xnm-runs"}}}
fault("a step starts the workflows of the companion library", "S2 starts xnm-runs, which runs workflows itself", companion=OTHER,
      one=ONE.replace("| S2 | Draws | `xnm-beta`", "| S2 | Draws | `xnm-beta`, `xnm-runs`").replace("| Skills | `xnm-alpha`, `xnm-beta` |", "| Skills | `xnm-alpha`, `xnm-beta`, `xnm-runs` |"))
fault("no step belongs to the quick mode", "no step belongs to the quick mode", one=ONE.replace("| yes |\n", "| no |\n").replace("nothing is open | short |", "nothing is open | no |"))
fault("the quick mode ends in nothing", "the quick mode reach none of the results", one=ONE.replace("nothing is open | short |", "nothing is open | no |"))

LOCAL = {"workflow_fields": ["Far skills"], "companion_field": "Far skills"}
ROW = "| Far skills | %s |\n| Skills |"
GOOD = "`xnm-far` in S2. Without it: a table by hand, marked `partial`"
FARSKILL = SKILL + "\n| Not installed | Done here |\n|---|---|\n| `xnm-far` | a table by hand |\n"
far = lambda value: ONE.replace("| Skills |", ROW % value).replace("| S2 | Draws | `xnm-beta`", "| S2 | Draws | `xnm-beta`, `xnm-far`")
two = TWO.replace("| Skills |", ROW % "None")
args = dict(two=two, companion=OTHER, local=LOCAL)
case("a companion skill that is named with what is done without it passes", problems(one=far(GOOD), skill=FARSKILL, **args) == [], problems(one=far(GOOD), skill=FARSKILL, **args))
fault("a step uses a companion skill that the field leaves out", "used by a step, but not listed under 'Far skills'", count=2, one=far("None. Without them: nothing changes"), skill=FARSKILL, **args)
fault("a companion skill named only as its own stand-in does not count", "used by a step, but not listed", one=far("None. Without them: `xnm-far` by hand"), skill=FARSKILL, **args)
fault("nothing says what happens without it", "does not say what is done without them", one=far("`xnm-far` in S2"), skill=FARSKILL, **args)
fault("SKILL.md does not say what is left out", "no row of the table in SKILL.md", one=far(GOOD), skill=SKILL, **args)
PAGE = "plugins/process/xnm-one/skills/xnm-flows/references/without-far.md"
found = problems(one=far(GOOD), skill=SKILL + "\nRead `references/without-far.md` when it is missing.\n", more={PAGE: FARSKILL[len(SKILL):]}, **args)
case("the table may stand on a page references/without-*.md that SKILL.md names", found == [], found)
found = problems(one=far(GOOD), skill=SKILL, more={PAGE: FARSKILL[len(SKILL):]}, **args)
case("a page that SKILL.md does not name does not count", len(found) == 1 and "no row of the table" in found[0], found)
fault("the field lists a companion skill that no step uses", "no step uses it", count=2, one=far("`xnm-far` in S2, `xnm-runs` in S3. Without them: by hand"), skill=FARSKILL, **args)

print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
