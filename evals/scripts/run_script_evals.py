#!/usr/bin/env python3
"""Run the scripts that ship inside skills on fixed inputs and check the results.  Run: python evals/scripts/run_script_evals.py

These are the evals a machine can grade on its own. The evals of how an assistant uses a skill are in evals/skills and
evals/triggering.json and need an assistant to run them (see evals/README.md).
"""
import csv, html.parser, json, os, pathlib, re, shlex, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "evals" / "fixtures"
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def skill_dir(name):
    found = list((ROOT / "plugins").glob("*/*/skills/%s" % name))
    return found[0] if found else None


def run(args):
    return subprocess.run([sys.executable, "-B"] + [str(a) for a in args], capture_output=True, text=True)


def decision_table_evals(tmp):
    """decision_table.py on the example of its own page, then one fault at a time."""
    d = skill_dir("xnm-business-rules-decision-model")
    if not d:
        return
    script, f = d / "scripts" / "decision_table.py", tmp / "table.json"
    good = json.loads(re.search(r"```json\n(.*?)```", (d / "references" / "dmn.md").read_text(encoding="utf-8"), re.S).group(1))

    def out(change=None):
        table = json.loads(json.dumps(good))
        if change:
            change(table)
        f.write_text(json.dumps(table), encoding="utf-8")
        return run([script, f])

    def test(row, name, value):
        return lambda t: t["rows"][row]["when"].update({name: value})

    def first(t):
        t["hit"] = "F"
        t["rows"][0]["when"] = {"days": "<= 30"}

    r = out()
    check("decision_table: the page's own example has no error", r.returncode == 0 and "8 of 8" in r.stdout, r.stdout[:200])
    for what, change, expect in (
            ("a day nobody covers", test(2, "days", "> 31"), "No row for: days 31"),
            ("two rows for one case under U", test(1, "returned", ["yes", "no"]), "Rows 1 and 2 both apply to: days [0..30], returned = yes"),
            ("a limit claimed by two rows", test(2, "days", ">= 30"), "Rows 1 and 3 both apply to: days 30, returned = yes"),
            ("a row never reached under F", first, "Row 2 is never reached"),
            ("a value outside the range", test(2, "days", "< 0"), "lies outside its range"),
            ("an answer that is not allowed", lambda t: t["rows"][0].update(then="Maybe"), '"Maybe", which is not among the answers')):
        r = out(change)
        check("decision_table: finds " + what, r.returncode == 1 and expect in r.stdout, r.stdout[:300])
    r = out(lambda t: t["inputs"][0].pop("unknown"))
    check("decision_table: asks what happens when an input is unknown", r.returncode == 0 and "unknown" in r.stdout, r.stdout[:300])
    r = out(lambda t: t["inputs"][0].pop("whole"))
    check("decision_table: numbers that are not whole leave no gap at a limit", r.returncode == 0, r.stdout[:300])
    r = out(lambda t: t["inputs"].extend({"name": "x%d" % i, "values": ["a", "b"], "unknown": "a"} for i in range(17)))
    check("decision_table: too many combinations are named as not checked", "Not checked" in r.stdout and "No errors" not in r.stdout, r.stdout[:300])
    r = out(test(0, "days", "soon"))
    check("decision_table: a test it cannot read ends with code 2", r.returncode == 2 and "soon" in r.stdout, r.stdout[:200])


def session_evals(tmp):
    """session_check.py of the workflows on made-up cards: one sound card, then one fault at a time."""
    d = skill_dir("xnm-design-workflows")
    if not d:
        return
    script = d / "scripts" / "session_check.py"
    good = """# Session – Guest checkout – 14 March, 10:00
Workflow: WF-03 Requirement to prototype · Mode: standard · Status: ready for review
Next: Kim reviews R3

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | PRD "What changed for guests" | v0.4, 12 March | prd.md |
| IN-2 | Technical limits | 10 March | limits.md |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1 | IN-1 |
| S2 | done | R2 | R1, IN-2 |
| S3 | done | R3 | R2 |
| S4 | left out: no form in this flow | | |
| S5 | pending | | R3 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Requirement list | 2 | approved | requirements.md |
| R2 | Main flow | 1 | draft | flow.md |
| R3 | Prototype | 1 | ready for review | proto.html |

## Decisions
| ID | Decision | By | When | Where it was said |
|---|---|---|---|---|
| DEC-1 | Guests may pay without an account | Dana, product owner | 14 March | meeting notes, line 12 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| A-1 | assumed | Guests give an email address | product owner |
| Q-1 | open | How long is a cart kept? | engineering |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
|---|---|---|---|---|---|---|
| R1 | 1 | design lead | Kim | changes requested | 13 March | comment in the file |
| R1 | 2 | design lead | Kim | approved | 14 March | comment in the file |
"""

    def card(text, *extra):
        (tmp / "card.md").write_text(text, encoding="utf-8")
        return run([script, tmp / "card.md"] + list(extra))

    def fault(name, old, new, *expect, code=1, text=good):
        assert old in text, old
        r = card(text.replace(old, new, 1))
        part = r.stdout.split("## Errors")[-1].split("## To review")[0] if code else r.stdout.split("## To review")[-1]
        check("session_check: " + name, r.returncode == code and "Traceback" not in r.stderr and all(x in part for x in expect), r.stdout + r.stderr[-300:])
    r = card(good)
    check("session_check: a sound card has no error and nothing to review", r.returncode == 0 and "0 errors, 0 to review" in r.stdout and "Not checked" not in r.stdout, r.stdout)
    r = card("Here is the card.\n\n```\n" + re.sub(r"(?m)^\|---.*\n", "", good) + "```\n\n# Another heading\n| S1 | nonsense |\n")
    check("session_check: the same in a code block, without separator rows, with text around it", r.returncode == 0 and "2 inputs, 5 steps (3 done), 3 results: 0 errors, 0 to review" in r.stdout, r.stdout)
    r = run([script, d / "references" / "session.md"])
    check("session_check: the template of the skill has no error", r.returncode == 0 and "0 errors" in r.stdout, r.stdout)
    fault("unknown state of a step", "| S3 | done |", "| S3 | finished |", "| unknown word | S3 |")
    fault("unknown status of a result", "| 1 | draft |", "| 1 | final |", "| unknown word | R2 |")
    fault("a state of a step used as a status", "| 1 | draft |", "| 1 | partial |", "| unknown word | R2 |", "state of a step")
    fault("unknown status at the top", "Status: ready for review", "Status: nearly there", "| unknown word | Status |")
    fault("unknown mode", "Mode: standard", "Mode: thorough", "| unknown word | Mode |")
    fault("unknown outcome of a review", "| changes requested | 13", "| fine | 13", "| unknown word | Review of R1 |")
    fault("step done without a result", "| S3 | done | R3 |", "| S3 | done | |", "| done without a result | S3 |")
    fault("a result without an ID", "| S3 | done | R3 |", "| S3 | done | prototype |", "| done without a result | S3 |", "has no ID")
    fault("a done step on a pending one", "| S2 | done |", "| S2 | pending |", "| rests on unfinished work | S3 |", "S2 is pending")
    fault("a step in work on a blocked one", "| S5 | pending | | R3 |\n", "| S5 | in work | R5 | R6 |\n| S6 | blocked: waits for Kim | R6 | R3 |\n", "| rests on unfinished work | S5 |")
    fault("a step on a left-out one", "| S5 | pending | | R3 |", "| S5 | in work | | S4 |", "| rests on unfinished work | S5 |", "left out")
    fault("a partly done step is for a person to judge", "| S2 | done |", "| S2 | partial: no limits |", "| partial result used | S3 |", code=0)
    fault("partial without saying what is missing", "| S5 | pending | |", "| S5 | partial | |", "| no reason | S5 |", code=0)
    for what, cell in (("person", "| Kim | approved | 14 March | comment in the file |"), ("date", "| Kim | approved | 14 March | comment in the file |"), ("place", "| Kim | approved | 14 March | comment in the file |")):
        gone = {"person": "| – | approved | 14 March | comment in the file |", "date": "| Kim | approved | | comment in the file |", "place": "| Kim | approved | 14 March | unknown |"}[what]
        fault("approval without a " + what, cell, gone, "| approval without evidence | Review of R1 |", what)
    fault("a request for changes without a person", "| Kim | changes requested |", "| | changes requested |", "| approval without evidence | Review of R1 |", "a person")
    fault("approval by the assistant", "| Kim | approved |", "| AI assistant | approved |", "only a person")
    fault("approval by 'Claude' is for a person to judge", "| Kim | approved |", "| Claude | approved |", "| person not clear |", code=0)
    fault("a status 'approved' that no review supports", "| 1 | draft |", "| 1 | approved |", "| approval without evidence | R2 |")
    fault("approved, and the last review asks for changes", "| R1 | 2 | design lead | Kim | approved |", "| R1 | 2 | design lead | Kim | changes requested |", "| approval without evidence | R1 |")
    fault("a card approved as a whole without a review", "Status: ready for review", "Status: approved", "| approval without evidence | Status |", text=good.replace("| R1 | 2 | design lead | Kim | approved |", "| R1 | 2 | design lead | Kim | comment |").replace("| 2 | approved |", "| 2 | draft |"))
    r = card(good.split("## Reviews")[0])
    check("session_check: 'approved' without a table of reviews is an error, and the missing table is named",
          r.returncode == 1 and "| approval without evidence | R1 |" in r.stdout and "not checked: reviews" in r.stdout, r.stdout)
    fault("approval of an older version", "| Requirement list | 2 | approved |", "| Requirement list | 3 | approved |", "| approval of an old version | R1 |")
    fault("version 10 is later than version 2", "| Requirement list | 2 | approved |", "| Requirement list | v10 | approved |", "| approval of an old version | R1 |")
    fault("a newer version that nobody approved, and that does not claim it", "| Requirement list | 2 | approved |", "| Requirement list | 3 | draft |", "| new version not approved | R1 |", code=0)
    fault("an approval that does not name the version", "| R1 | 2 | design lead |", "| R1 | | design lead |", "| version not named | R1 |", code=0)
    for mark in ("v0.5, changed 15 March", "replaced by v0.5"):
        fault("an input marked as '%s'" % mark, "| v0.4, 12 March |", "| %s |" % mark, "| rests on a change | S1 |", "| rests on a change | S2 |", "| rests on a change | S3 |")
    fault("a missing input", "| limits.md |", "| missing |", "| rests on a change | S2 |", "IN-2 is missing")
    r = card(good.replace("| limits.md |", "| missing |"))
    check("session_check: a step that does not rest on the missing input is left alone", "| rests on a change | S1 |" not in r.stdout, r.stdout)
    fault("a step that used an older version of the input", "| R1 | IN-1 |", "| R1 | IN-1 v0.3 |", "| rests on a change | S1 |", "version 0.4 now, not 0.3")
    r = card(good.replace("| v0.4, 12 March |", "| v0.5, changed 15 March |").replace("| R1 | IN-1 |", "| R1 | IN-1 v0.5 |"))
    check("session_check: a result made again from the changed input is up to date", r.returncode == 0, r.stdout)
    fault("duplicate input", "| IN-2 | Technical", "| IN-1 | Technical", "| duplicate ID | IN-1 |")
    fault("two steps that make one result", "| S3 | done | R3 | R2 |", "| S3 | done | R2 | R1 |", "| duplicate ID | R2 |")
    fault("a step rests on something that is not in the card", "| R2 | R1, IN-2 |", "| R2 | R1, IN-7, R9 |", "IN-7", "R9")
    fault("a review of something that is not in the card", "| R1 | 1 | design lead |", "| R8 | 1 | design lead |", "| unknown ID | Reviews |")
    fault("a circle", "| R1 | IN-1 |", "| R1 | IN-1, R3 |", "| rests on itself | S1 |")
    gap = "\n## Missing\n| ID | What | State | Touches | Done instead | Go on when |\n|---|---|---|---|---|---|\n| M-1 | Token file | %s | %s | plain components | owner gives access |\n\n## Reviews"
    lack = lambda state, touches, text=good: text.replace("\n## Reviews", gap % (state, touches))
    waits = good.replace("| S3 | done |", "| S3 | partial: no tokens |")
    r = card(lack("inaccessible", "S3", waits))
    check("session_check: something missing, and its step is partial: no error", r.returncode == 0 and "0 errors, 0 to review" in r.stdout and "Not checked" not in r.stdout, r.stdout)
    for state in ("missing", "inaccessible", "incompatible", "unknown"):
        fault("a step is done although something is " + state, "| M-1 |", "| M-1 |", "| done although something is missing | S3 |", text=lack(state, "S3"))
    fault("the same through its result", "| M-1 |", "| M-1 |", "| done although something is missing | R3 |", text=lack("missing", "R3"))
    fault("it has arrived, and the step can go on", "| M-1 |", "| M-1 |", "| can go on | S3 |", code=0, text=lack("available", "S3", waits))
    fault("a state of something missing that the format does not have", "| M-1 |", "| M-1 |", "| unknown word | M-1 |", text=lack("gone", "S3", waits))
    fault("something missing touches a step that is not there", "| M-1 |", "| M-1 |", "| unknown ID | M-1 |", text=lack("missing", "S9", waits))
    fault("nothing says what would close the gap", "| owner gives access |", "| |", "| no reason | M-1 |", code=0, text=lack("missing", "S3", waits))
    fault("no next action", "Next: Kim reviews R3", "Next: –", "| no next action |")
    fault("no line for the next action", "Next: Kim reviews R3\n", "", "| no next action |")
    fault("an open question without a role", "| How long is a cart kept? | engineering |", "| How long is a cart kept? | ? |", "| open question without a role | Q-1 |", code=0)
    fault("a date that is no date", "| approved | 14 March |", "| approved | yesterday |", "| date not clear |", code=0)
    r = card("# Session – Small job – today\nWorkflow: WF-05 · Mode: quick · Status: draft\nNext: send the list to Kim\n\n## Steps\n| Step | State | Result | Rests on |\n| S1 | done | R1 | IN-1 |\n")
    check("session_check: a short card is no fault; what it leaves out is not checked", r.returncode == 0 and "0 errors" in r.stdout and r.stdout.count("- not checked: ") == 5, r.stdout)
    r = card(good.replace("Kim reviews R3", "write a \\| b") + "\n# Session – Later – 15 March\nStatus: draft\nNext:\n")
    check("session_check: of two cards the last one is read, and it says so", r.returncode == 1 and "| several cards |" in r.stdout and "0 inputs" in r.stdout, r.stdout)
    r = card("# Notes\nNothing here.\n")
    check("session_check: a file without a card is refused with a clear message", r.returncode == 1 and "holds no session card" in r.stderr, r.stderr)
    r = card(good, "--after", "IN-2")
    check("session_check: --after an input lists what rests on it, and nothing else", r.returncode == 0 and all("| %s |" % x in r.stdout for x in ("S2", "S3", "S5")) and "| S1 |" not in r.stdout, r.stdout)
    r = card(good, "--after", "r2")
    check("session_check: --after a result, in small letters", "| S3 | done | R3 | R2 |" in r.stdout and "| S2 |" not in r.stdout, r.stdout)
    r = card(good, "--after", "IN-1")
    check("session_check: --after names the approval that the change touches", "R1 by Kim, 14 March" in r.stdout, r.stdout)
    r = card(good, "--after", "IN-9")
    check("session_check: --after an unknown ID says which exist", r.returncode == 1 and "IN-9 is not in the card. It has: IN-1, IN-2, R1" in r.stdout, r.stdout)


def page_faults(text):
    """What is wrong with a self-contained HTML page: addresses outside the page, IDs used twice, IDs that nothing has, fields without a label."""
    ids, used, faults, labels, fields = [], [], [], set(), []

    class Page(html.parser.HTMLParser):
        def handle_starttag(self, tag, attrs):
            for k, v in attrs:
                v = v or ""
                if k == "id":
                    ids.append(v)
                elif k in ("for", "aria-labelledby", "aria-describedby", "aria-controls", "aria-owns", "list"):
                    used.extend(v.split())
                elif k in ("src", "href", "action", "formaction", "srcset", "poster", "data", "xlink:href", "background", "ping"):
                    if v.startswith("#"):
                        used.append(v[1:])
                    elif not v.startswith("data:"):
                        faults.append("address outside the page: <%s %s=\"%s\">" % (tag, k, v))
            a = dict(attrs)
            if tag == "label":
                labels.add(a.get("for"))
            elif tag in ("input", "select", "textarea") and "aria-label" not in a:
                fields.append(a.get("id"))
    Page(convert_charrefs=True).feed(text)
    for m in re.finditer(r"""\b[a-z]+://[^\s"'<)]*|["'(=]\s*//\w[^\s"'<)]*|@import\b|\burl\((?!\s*["']?(?:#|data:))|\b(?:fetch|importScripts|import|sendBeacon)\s*\(|\b(?:XMLHttpRequest|WebSocket|EventSource)\b""", text):
        faults.append("address or request in the text of the page: %s" % m.group(0).strip())
    script = "\n".join(re.findall(r"(?s)<script[^>]*>(.*?)</script>", text))
    call = r"(?:getElementById|\$)\(\s*"
    used += re.findall(call + r"""["']([\w-]+)["']\s*\)""", script) + re.findall(r"""querySelector(?:All)?\(\s*["']#([\w-]+)""", script)
    loops = r"""\[([^\]]*)\]\.forEach\(function \((\w+)\) \{ """ + call + r"""(?:["']([\w-]+)["'] \+ )?\2\)"""
    used += [(m.group(3) or "") + x for m in re.finditer(loops, script) for x in re.findall(r"""["']([\w-]+)["']""", m.group(1))]
    faults += ["no ID begins with '%s'" % x for x in re.findall(call + r"""["']([\w-]+)["']\s*\+""", script) if not any(i.startswith(x) for i in ids)]
    faults += ["ID used and not there: %s" % x for x in sorted(set(used) - set(ids))]
    faults += ["ID there twice: %s" % x for x in sorted({i for i in ids if ids.count(i) > 1})]
    faults += ["field without a label: %s" % x for x in fields if x not in labels]
    return faults


def anchor(heading):
    return re.sub(r"[^\w\- ]", "", re.sub(r"[*`]", "", heading).strip().lower()).replace(" ", "-")


def workflow_example_evals():
    """docs/examples/workflows: every printed command gives the printed output, every card is sound, every page stands on its own."""
    home = ROOT / "docs" / "examples" / "workflows"
    texts = {p: p.read_text(encoding="utf-8") for p in sorted(home.rglob("*.md"))}
    check("workflow examples: they are there", len(texts) > 3 and list(home.rglob("*.html")), str(home))
    commands = ""
    for p, text in texts.items():
        name = p.relative_to(home).as_posix()
        check("workflow examples: %s says that it is invented" % name, "Synthetic example: product, people, documents and values are invented." in text)
        if p.name == "README.md":
            check("workflow examples: %s has at most 250 lines" % name, text.count("\n") <= 250, "%d lines" % text.count("\n"))
        blocks = re.findall(r"```bash\n(.+?)\n```\n\n```text\n(.*?)\n```", text, re.S)
        check("workflow examples: every command in %s stands with its output" % name, len(blocks) == len(re.findall(r"(?m)^```(?:bash|text)$", text)) / 2)
        for command, output in blocks:
            commands += command + "\n"
            r = subprocess.run([sys.executable, "-B"] + shlex.split(command)[1:], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            check("workflow examples: %s, output of %s" % (name, " ".join(pathlib.PurePath(x).name for x in shlex.split(command)[1:])),
                  r.stdout.strip("\n") == output and not r.stderr, r.stdout + r.stderr[-300:])
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            path, _, part = link.partition("#")
            target = (p.parent / path) if path else p
            ok = target.exists() and (not part or part in [anchor(h) for h in re.findall(r"(?m)^#+ (.+)$", target.read_text(encoding="utf-8"))])
            check("workflow examples: link %s in %s" % (link, name), ok)
        if re.search(r"(?m)^# Session –", text):
            r = run([skill_dir("xnm-design-workflows") / "scripts" / "session_check.py", p])
            check("workflow examples: the card %s has no error" % name, r.returncode == 0 and " 0 errors" in r.stdout, r.stdout + r.stderr[-300:])
    for p in sorted(home.rglob("*.json")):
        check("workflow examples: %s is used by a printed command" % p.name, p.relative_to(ROOT).as_posix() in commands)
    for p in sorted(home.rglob("*.html")):
        page = p.read_text(encoding="utf-8")
        check("workflow examples: %s loads nothing from outside and has every ID it uses" % p.name, not page_faults(page), "; ".join(page_faults(page)))
        check("workflow examples: %s says what is simulated" % p.name, "Simulated:" in page and "Test controls, not part of the product" in page)
    for p in sorted(home.rglob("*.svg")):
        found = [x for x in re.findall(r"[a-z]+://[^\s\"'<]*", p.read_text(encoding="utf-8")) if x != "http://www.w3.org/2000/svg"]
        check("workflow examples: %s holds no outside address" % p.name, not found and "<script" not in p.read_text(encoding="utf-8"), str(found))
    # the check of the page finds each fault
    good = '<p id="a-1">x</p><a href="#a-1">y</a><label for="b">B</label><input id="b"><script>$("b"); $("a-" + n); ["1"].forEach(function (v) { $("a-" + v); }); // note</script>'
    check("page check: a sound page has no fault", page_faults(good) == [], str(page_faults(good)))
    for what, bad in (("a script from outside", '<script src="https://x.example/a.js"></script>'), ("a picture from another file", '<img src="a.png">'), ("an address without a scheme", "<style>a { background: url(//x.example/a.png) }</style>"),
                      ("a request", '<script>fetch("a")</script>'), ("an ID that is not there", '<script>$("c")</script>'), ("an ID of a loop that is not there", '<script>["2"].forEach(function (v) { $("a-" + v); });</script>'),
                      ("a beginning that no ID has", '<script>$("z-" + n)</script>'), ("a label for nothing", '<label for="q">Q</label>'), ("an ID there twice", '<p id="b"></p>'), ("a field without a label", '<select id="s"></select>')):
        check("page check: finds " + what, page_faults(good + bad), bad)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        d = skill_dir("xnm-design-change-log")
        if d:
            out = tmp / "changes.json"
            r = run([d / "scripts" / "inventory_diff.py", FIX / "inventory-old.json", FIX / "inventory-new.json", out])
            changes = json.loads(out.read_text(encoding="utf-8"))["changes"] if out.exists() else []
            kinds = [c["kind"] for c in changes]
            check("inventory_diff: runs", r.returncode == 0, r.stderr.strip())
            check("inventory_diff: 11 differences", len(changes) == 11, "found %d" % len(changes))
            check("inventory_diff: removed frame reported", any(c["kind"] == "frame removed" and c["frame_id"] == "1:30" for c in changes))
            check("inventory_diff: added frame reported", any(c["kind"] == "frame added" and c["frame_id"] == "1:40" for c in changes))
            check("inventory_diff: rename is a rename, not remove plus add", kinds.count("frame renamed") == 1 and kinds.count("frame removed") == 1)
            check("inventory_diff: picture-only change reported", any(c["kind"] == "visual change" and c["frame_id"] == "1:20" for c in changes))
            check("inventory_diff: a bar in a text does not break the table", "Pay \\| now" in r.stdout)
            r = run([d / "scripts" / "inventory_diff.py", FIX / "inventory-old.json", FIX / "inventory-old.json"])
            check("inventory_diff: identical inventories give no difference", "0 differences" in r.stdout, r.stdout[:120])
        d = skill_dir("xnm-state-machine-model")
        if d:
            fc = d / "scripts" / "flow_check.py"
            r = run([fc, FIX / "machine-payment-broken.json"])
            for kind, where in (("unreachable", "Archived"), ("no way out", "Unknown result"), ("failure with no way back", "Declined"),
                                ("conflict", "Paying"), ("waits for ever", "In manual review"), ("event not handled", "Paying")):
                check("flow_check: reports '%s' at %s" % (kind, where), "| %s | %s |" % (kind, where) in r.stdout)
            check("flow_check: exit code 1 when errors are found", r.returncode == 1)
            r = run([fc, FIX / "machine-takeover.json"])
            check("flow_check: a silent change of mode is an error", "| silent change | Assisting → Manual |" in r.stdout)
            check("flow_check: a takeover request with no next step is an error", "| waits for ever | Takeover requested |" in r.stdout)
            m = re.search(r"```json\n(.*?)```", (d / "SKILL.md").read_text(encoding="utf-8"), re.S)
            (tmp / "ok.json").write_text(m.group(1), encoding="utf-8")
            r = run([fc, tmp / "ok.json"])
            check("flow_check: the skill's own example has no error", r.returncode == 0 and "0 errors" in r.stdout, r.stdout[:200])
        d = skill_dir("xnm-state-machine-model")
        if d:
            fc = d / "scripts" / "flow_check.py"
            r = run([fc, FIX / "machine-payment-broken.json"])
            for kind, where in (("unreachable", "Archived"), ("no way out", "Unknown result"), ("failure with no way back", "Declined"),
                                ("conflict", "Paying"), ("waits for ever", "In manual review"), ("event not handled", "Paying")):
                check("flow_check: reports '%s' at %s" % (kind, where), "| %s | %s |" % (kind, where) in r.stdout)
            check("flow_check: exit code 1 when errors are found", r.returncode == 1)
            r = run([fc, FIX / "machine-takeover.json"])
            check("flow_check: a silent change of mode is an error", "| silent change | Assisting → Manual |" in r.stdout)
            check("flow_check: a takeover request with no next step is an error", "| waits for ever | Takeover requested |" in r.stdout)
            m = re.search(r"```json\n(.*?)```", (d / "SKILL.md").read_text(encoding="utf-8"), re.S)
            (tmp / "ok.json").write_text(m.group(1), encoding="utf-8")
            r = run([fc, tmp / "ok.json"])
            check("flow_check: the skill's own example has no error", r.returncode == 0 and "0 errors" in r.stdout, r.stdout[:200])
        if d:
            # a waiting state and its only exit: is "waits for ever" reported?
            def waits(label, to="b", extra=None):
                tr = {"from": "a", "to": to, "label": label}
                tr.update(extra or {})
                spec = {"title": "t", "initial": "s", "states": [{"id": "s", "name": "Start"}, {"id": "a", "name": "Asked", "waits": True},
                                                                  {"id": "b", "name": "Done", "final": True}],
                        "transitions": [{"from": "s", "to": "a", "label": "request"}, tr] + ([{"from": "a", "to": "b", "label": "user confirms"}] if to == "a" else [])}
                f = tmp / "w.json"
                f.write_text(json.dumps(spec), encoding="utf-8")
                return "| waits for ever | Asked |" in run([fc, f]).stdout
            for label, expect in (("driver holds wheel after 2 taps", True), ("driver holds wheel", True), ("user retries after 3 attempts", True),
                                  ("after 10 s", False), ("no input [after 10 seconds]", False), ("driver does not respond", False),
                                  ("after 250 ms", False), ("idle [after 2 hours]", False), ("after 3 days", False)):
                check("flow_check: only exit '%s' → waits for ever %s" % (label, "reported" if expect else "not reported"), waits(label) == expect)
            check("flow_check: any label with \"timeout\": true → not reported", waits("driver holds wheel", extra={"timeout": True}) is False)
            check("flow_check: 'after 10 s' back to the same state → reported", waits("after 10 s", to="a") is True)
            r = run([fc, FIX / "machine-payment-broken.json"])
            check("flow_check: no per-state 'state-by-event table' findings any more", "| state-by-event table |" not in r.stdout)
            check("flow_check: one state-by-event table with ? cells, counted in the summary",
                  "## State-by-event table" in r.stdout and re.search(r"\d+ undecided cells", r.stdout) and "| ? |" in r.stdout)
            check("flow_check: 'event not handled' is kept for listed events", "| event not handled | Paying |" in r.stdout)
            f = tmp / "np.json"
            f.write_text(json.dumps({"title": "t", "initial": "a", "states": [{"id": "a", "name": "Asked", "ignores": ["ping"], "not_possible": ["refund", "ask"]}, {"id": "b", "name": "Done", "final": True}],
                                     "events": ["refund", "ping"], "transitions": [{"from": "a", "to": "b", "label": "ask"}]}), encoding="utf-8")
            r = run([fc, f])
            check("flow_check: 'not possible' is a decided cell, apart from 'ignored', and final states are named",
                  "| Asked | Done | ignored | not possible |" in r.stdout and " 0 undecided cells" in r.stdout and "Final states, not in the table: Done" in r.stdout, r.stdout[:400])
            check("flow_check: an event called not possible that has a transition is said", "| said twice | Asked |" in r.stdout, r.stdout[:400])
            # inputs meant to make it miss a problem
            check("flow_check: 'after 5' with no unit is not a timeout", waits("after 5") is True)
            check("flow_check: 'expires in' text or 'session times out' is a timeout", waits("session times out") is False)
            check("flow_check: a unit glued to a word ('after 2 steps') is not a timeout", waits("after 2 steps") is True)
            check("flow_check: \"timeout\": true on a self-loop does not end the waiting", waits("tick", to="a", extra={"timeout": True}) is True)
            f = tmp / "w.json"
            f.write_text(json.dumps({"title": "t", "initial": "s", "states": [{"id": "s", "name": "Start"}, {"id": "a", "name": "Asked", "waits": True}, {"id": "b", "name": "Done", "final": True}],
                                     "transitions": [{"from": "s", "to": "a", "label": "request"}, {"from": "a", "to": "b", "label": "no input [after 10 seconds]"},
                                                     {"from": "a", "to": "s", "label": "user cancels", "timeout": True}]}), encoding="utf-8")
            o2 = run([fc, f]).stdout
            check("flow_check: lists every transition read as a timeout from its wording", "## Read as a timeout from the wording" in o2 and "Asked → Done: no input [after 10 seconds]" in o2, o2[-300:])
            check("flow_check: a transition marked \"timeout\": true is not in that list", "user cancels" not in o2.split("## Read as a timeout from the wording")[-1].split("##")[0])

        d = skill_dir("xnm-design-baseline")
        if d:
            sf = d / "scripts" / "screen_flow_check.py"
            r = run([sf, FIX / "inventory-flow.json"])
            o = r.stdout
            check("screen_flow_check: runs and exits 1 when problems are found", r.returncode == 1, r.stderr[-200:])
            check("screen_flow_check: a screen nobody can reach is reported", "| not reachable | Gift options (1:50) |" in o)
            check("screen_flow_check: a screen with no way out that is not an end is reported", "| dead end | Payment / declined (1:40) |" in o)
            check("screen_flow_check: a screen marked as an end is not a dead end", "| dead end | Done (1:20) |" not in o)
            check("screen_flow_check: a link to a frame outside the inventory is reported", "| link leaves the baseline | Payment (1:10) |" in o and "9:99" in o)
            check("screen_flow_check: a loop that no path enters is reported as not reachable, not as a closed loop", "| closed loop |" not in o and "| not reachable | Promo code (1:60) |" in o)

            def flow(frames, extra=()):
                (tmp / "sf.json").write_text(json.dumps({"frames": frames}), encoding="utf-8")
                return run([sf, tmp / "sf.json"] + list(extra))
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["p"]}, {"id": "p", "name": "Pay", "links": ["d"]},
                      {"id": "d", "name": "Done", "end": True, "links": ["h"]}])
            check("screen_flow_check: Home → Pay → Done (end) → Home: nothing reported", r.returncode == 0 and "0 problems" in r.stdout, r.stdout[:300])
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["s", "f"]}, {"id": "s", "name": "Search", "links": ["h", "f"]},
                      {"id": "f", "name": "Profile", "links": ["h", "s"]}])
            check("screen_flow_check: a tab app Home / Search / Profile, all linked: nothing reported", r.returncode == 0 and "0 problems" in r.stdout, r.stdout[:300])
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["p"]}, {"id": "p", "name": "Promo", "links": ["a"]},
                      {"id": "a", "name": "Promo applied", "links": ["p"]}])
            check("screen_flow_check: Home → Promo ⇄ Promo applied with no end marked: not a problem, the loop is listed as not checked",
                  r.returncode == 0 and "0 problems" in r.stdout and "Promo (p), Promo applied (a)" in r.stdout.split("## Not checked")[-1] and "## Not checked" in r.stdout, r.stdout[:300])
            r = flow([{"id": "s", "name": "Splash", "start": True, "links": ["h"]}, {"id": "h", "name": "Home", "links": ["p"]}, {"id": "p", "name": "Pay", "links": ["h"]}])
            check("screen_flow_check: Splash → Home ⇄ Pay with no end marked is not a problem; closed loops are not checked",
                  r.returncode == 0 and "0 problems" in r.stdout and "## Not checked" in r.stdout and "| closed loop |" not in r.stdout, r.stdout[:300])
            r = flow([{"id": "s", "name": "Splash", "start": True, "links": ["h", "e"]}, {"id": "h", "name": "Home", "links": ["p"]}, {"id": "p", "name": "Pay", "links": ["h"]},
                      {"id": "e", "name": "Exit", "end": True}])
            check("screen_flow_check: the same loop is a problem once an end is marked elsewhere", "| closed loop | Home (h), Pay (p) |" in r.stdout and "## Not checked" not in r.stdout, r.stdout[:300])
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["d"]}, {"id": "d", "name": "Done", "end": True, "links": ["x"]}, {"id": "x", "name": "Share", "links": ["d"]}])
            check("screen_flow_check: a frame marked end that has links out is an end, and its loop is not reported", r.returncode == 0, r.stdout[:300])
            # inputs meant to make it miss a problem
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["a"]}, {"id": "a", "name": "A", "links": ["a"]}])
            check("screen_flow_check: a frame that links only to itself, entered from Home, is a closed loop", "| closed loop | A (a) |" in r.stdout, r.stdout[:300])
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["p", "d"]}, {"id": "p", "name": "Promo", "links": ["a"]},
                      {"id": "a", "name": "Applied", "links": ["p"]}, {"id": "d", "name": "Done", "end": True, "links": []}])
            check("screen_flow_check: a trap beside a good path is still reported", "| closed loop | Promo (p), Applied (a) |" in r.stdout, r.stdout[:300])
            r = flow([{"id": "h", "name": "Home", "start": True, "links": ["p"]}, {"id": "p", "name": "Promo", "links": ["a"]},
                      {"id": "a", "name": "Applied", "links": ["p", "h"]}])
            check("screen_flow_check: a loop with a way back to Home is not reported", r.returncode == 0, r.stdout[:300])

            (tmp / "nostart.json").write_text(json.dumps({"frames": [{"id": "a", "name": "A", "links": ["b"]}, {"id": "b", "name": "B", "links": []}]}), encoding="utf-8")
            r = run([sf, tmp / "nostart.json"])
            check("screen_flow_check: with no start marked it says which frame it took as the start", "taken as the start" in r.stdout and "A (a)" in r.stdout, r.stdout[:200] + r.stderr[-200:])
            r = run([sf, tmp / "nostart.json", "--start", "b"])
            check("screen_flow_check: --start chooses the start, and A is then not reachable", "| not reachable | A (a) |" in r.stdout)
            (tmp / "ok.json").write_text(json.dumps({"frames": [{"id": "a", "name": "A", "start": True, "links": ["b"]}, {"id": "b", "name": "B", "end": True, "links": []}]}), encoding="utf-8")
            r = run([sf, tmp / "ok.json"])
            check("screen_flow_check: a clean flow has no finding and exit code 0", r.returncode == 0 and "0 problems" in r.stdout, r.stdout[:200])
        d = skill_dir("xnm-spec-traceability")
        if d:
            tc = d / "scripts" / "trace_check.py"
            r = run([tc, FIX / "trace.json"])
            o = r.stdout
            check("trace_check: exit code 1 when gaps are found", r.returncode == 1, r.stderr[-200:])
            for kind, where in (("requirement without a screen", "REQ-003"), ("requirement without a test", "REQ-002"), ("requirement without a test", "REQ-003"),
                                ("screen without a requirement", "Done (1:20)"), ("change without a test", "CHG-015"), ("change without a test", "CHG-016"),
                                ("unknown reference", "Payment / declined (1:40)"), ("unknown reference", "CHG-016"), ("test that checks nothing", "TC-02")):
                check("trace_check: %s at %s" % (kind, where), "| %s | %s |" % (kind, where) in o)
            check("trace_check: a requirement with screen and test is not reported", "| REQ-001 |" not in o)
            check("trace_check: prints the coverage counts", "1 of 3 requirements have a screen and a test" in o, o[:300])
            (tmp / "tr.json").write_text(json.dumps({"requirements": [{"id": "REQ-1"}], "screens": [{"id": "s", "name": "S", "requirements": ["REQ-1"]}],
                                                     "tests": [{"id": "T", "requirements": ["REQ-1"], "screens": ["s"]}]}), encoding="utf-8")
            r = run([tc, tmp / "tr.json"])
            check("trace_check: a complete trace has no gap and exit code 0", r.returncode == 0 and "0 gaps" in r.stdout, r.stdout[:200] + r.stderr[-200:])
            (tmp / "tr.json").write_text(json.dumps({"requirements": [{"id": "REQ-1"}, {"id": "REQ-1"}], "screens": [], "tests": []}), encoding="utf-8")
            r = run([tc, tmp / "tr.json"])
            check("trace_check: a duplicate ID is reported", "| duplicate ID | REQ-1 |" in r.stdout)
            (tmp / "tr.json").write_text(json.dumps({"requirements": [{"id": "REQ-1"}], "screens": [{"id": "s", "name": "S", "requirements": ["req-1 "]}],
                                                     "tests": [{"id": "T", "requirements": ["REQ-1"]}]}), encoding="utf-8")
            r = run([tc, tmp / "tr.json"])
            check("trace_check: 'req-1 ' is not silently taken for REQ-1", "| unknown reference | S (s) |" in r.stdout and "| requirement without a screen | REQ-1 |" in r.stdout)
        # a check that cannot run must never look like a pass
        NC = "## Not checked"
        d = skill_dir("xnm-spec-traceability")
        if d:
            tc = d / "scripts" / "trace_check.py"

            def trace(data):
                (tmp / "tr.json").write_text(json.dumps(data), encoding="utf-8")
                return run([tc, tmp / "tr.json"])
            scr = [{"id": "s", "name": "S", "requirements": ["R1"]}]
            tst = [{"id": "T", "requirements": ["R1"]}]
            for what, extra in (("empty", {"tests": []}), ("missing", {}), ("null", {"tests": None})):
                r = trace(dict({"requirements": [{"id": "R1"}], "screens": scr}, **extra))
                check("trace_check: a test list that is %s never gives 0 gaps" % what,
                      r.returncode == 1 and " 0 gaps" not in r.stdout and "| requirement without a test | R1 |" in r.stdout, r.stdout[:200] + r.stderr[-200:])
            for data in ({"requirements": [], "tests": []}, {"requirements": []}, {"tests": tst}):
                r = trace(data)
                check("trace_check: no requirements (%s) never gives 0 gaps" % json.dumps(data)[:40],
                      r.returncode == 1 and " 0 gaps" not in r.stdout and "| no requirements |" in r.stdout, r.stdout[:200] + r.stderr[-200:])
            for kind in ("sound", "voice", "state", "email", "log", "rule", "quality"):
                r = trace({"requirements": [{"id": "R1"}, {"id": "R2", "targets": [{"kind": kind, "id": "X-1"}]}], "screens": scr,
                           "tests": [{"id": "T", "requirements": ["R1", "R2"]}]})
                check("trace_check: a requirement met by a %s needs no screen" % kind, r.returncode == 0 and " 0 gaps" in r.stdout and "2 of 2 requirements" in r.stdout, r.stdout[:200] + r.stderr[-200:])
            one = lambda **more: dict({"id": "R1"}, **more)
            r = trace({"requirements": [one(serves=["StR-1"])], "goals": [{"id": "BRQ-1"}, {"id": "StR-1", "serves": ["BRQ-1"]}], "screens": scr, "tests": tst})
            check("trace_check: a goal served through a stakeholder need is no gap", r.returncode == 0 and " 0 gaps" in r.stdout, r.stdout[:300])
            r = trace({"requirements": [one(duty="tax law")], "goals": [{"id": "BRQ-1"}], "screens": scr, "tests": tst})
            check("trace_check: a duty is a reason, and a goal nothing serves is a gap", "| goal without a requirement | BRQ-1 |" in r.stdout and "without a goal" not in r.stdout, r.stdout[:300])
            for empty in ([], [{"id": "BRQ-1"}]):
                r = trace({"requirements": [one()], "goals": empty, "screens": scr, "tests": tst})
                check("trace_check: a requirement without a reason is a gap (%d goals)" % len(empty), r.returncode == 1 and "| requirement without a goal | R1 |" in r.stdout, r.stdout[:300])
            r = trace({"requirements": [one(serves=["BRQ-9"])], "goals": [{"id": "BRQ-1"}], "screens": scr, "tests": tst})
            check("trace_check: a goal that does not exist is an unknown reference", "| unknown reference | R1 |" in r.stdout, r.stdout[:300])
            r = trace({"requirements": [one(), {"id": "R2", "status": "Deprecated 2026-01-02, replaced"}, {"id": "R3", "priority": "Won't this time"}], "screens": scr, "tests": tst})
            check("trace_check: dropped and postponed requirements are left out and named", r.returncode == 0 and "1 of 1 requirements" in r.stdout and "- R2: Deprecated" in r.stdout and "- R3: Won't this time" in r.stdout, r.stdout[:400])
            r = trace({"requirements": [one(status="Deprecated")], "screens": scr, "tests": tst})
            check("trace_check: a file with only dropped requirements never passes, and what still names them is a gap", r.returncode == 1 and "| no requirements |" in r.stdout and "| points to a dropped requirement |" in r.stdout, r.stdout[:400])
            r = trace({"requirements": [one(serves=["BRQ-1"], priority="Won't"), {"id": "R4", "duty": "law"}], "goals": [{"id": "BRQ-1"}], "screens": [{"id": "s", "requirements": ["R1", "R4"]}], "tests": [{"id": "T", "requirements": ["R4"]}]})
            check("trace_check: a goal served only by a postponed requirement is a gap", "| goal without a requirement | BRQ-1 |" in r.stdout, r.stdout[:400])
            r = trace({"requirements": [one(serves=["BRQ-1"])], "screens": scr, "tests": tst})
            check("trace_check: goals named but not listed are not checked, and it says so", NC in r.stdout and "goals" in r.stdout.split(NC)[-1], r.stdout[:300])
            r = trace({"requirements": [{"id": "R1", "targets": [{"kind": "sound", "id": "  "}]}], "tests": tst})
            check("trace_check: a target of kind sound that names nothing is a gap", r.returncode == 1 and "| requirement without its target | R1 |" in r.stdout, r.stdout[:200])
            for kind in ("email", "log", "rule"):
                r = trace({"requirements": [{"id": "R1", "targets": [{"kind": kind}]}], "screens": [], "tests": tst})
                check("trace_check: an unnamed %s is a missing target, never a missing screen" % kind,
                      "| requirement without its target | R1 |" in r.stdout and "without a screen" not in r.stdout, r.stdout[:200])
            r = trace({"requirements": [{"id": "R1", "targets": [{"kind": "smell", "id": "X"}]}], "tests": tst})
            check("trace_check: an unknown kind of target is refused, not accepted", "| unknown target kind | R1 |" in r.stdout, r.stdout[:200])
            r = trace({"requirements": [{"id": "R1", "targets": [{"kind": "screen"}, {"kind": "sound", "id": "X"}]}], "screens": [], "tests": tst})
            check("trace_check: a requirement that needs a sound AND a screen still needs the screen", "| requirement without a screen | R1 |" in r.stdout, r.stdout[:200])
            r = trace({"requirements": [{"id": "R1"}], "tests": tst})
            check("trace_check: a missing screen list is listed as not checked", NC in r.stdout and "screen" in r.stdout.split(NC)[-1], r.stdout[:200])
            r = trace({"requirements": [{"id": "R1"}], "screens": scr, "tests": tst})
            check("trace_check: a missing change list is listed as not checked", NC in r.stdout and "change" in r.stdout.split(NC)[-1], r.stdout[:200])
        d = skill_dir("xnm-state-machine-model")
        if d:
            fc = d / "scripts" / "flow_check.py"
            f = tmp / "nc.json"
            f.write_text(json.dumps({"title": "t", "initial": "a", "states": [{"id": "a", "name": "A"}, {"id": "b", "name": "B"}],
                                     "transitions": [{"from": "a", "to": "b", "label": "go"}, {"from": "b", "to": "a", "label": "back"}]}), encoding="utf-8")
            part = run([fc, f]).stdout.split(NC)
            for word in ("never ends", "waits for ever", "event not handled", "silent change"):
                check("flow_check: '%s' is listed as not checked when the file does not allow it" % word, len(part) == 2 and word in part[1])
            f.write_text(json.dumps({"title": "t", "initial": "a", "events": ["go"], "require_feedback": True, "states": [{"id": "a", "name": "A", "waits": True}, {"id": "b", "name": "B", "final": True, "exception": True}],
                                     "transitions": [{"from": "a", "to": "b", "label": "go", "feedback": "x"}, {"from": "a", "to": "b", "label": "no reply", "timeout": True, "feedback": "x"}]}), encoding="utf-8")
            check("flow_check: nothing is listed as not checked when every check ran", NC not in run([fc, f]).stdout)
        d = skill_dir("xnm-design-change-log")
        if d:
            (tmp / "o.json").write_text(json.dumps({"frames": [{"id": "1", "name": "A", "image_hash": "x", "texts": {}, "components": [], "links": []}]}), encoding="utf-8")
            (tmp / "n.json").write_text(json.dumps({"frames": [{"id": "1", "name": "A"}]}), encoding="utf-8")
            r = run([d / "scripts" / "inventory_diff.py", tmp / "o.json", tmp / "n.json"])
            part = r.stdout.split(NC)
            check("inventory_diff: a picture, texts, components or links missing on one side are listed as not checked",
                  len(part) == 2 and all(w in part[1] for w in ("picture", "texts", "components", "links")), r.stdout[-300:])
            (tmp / "o.json").write_text(json.dumps({"frames": [{"id": "1", "name": "A", "texts": {"t": "Pay"}}]}), encoding="utf-8")
            r = run([d / "scripts" / "inventory_diff.py", tmp / "o.json", tmp / "n.json"])
            check("inventory_diff: texts that were not recorded are not reported as removed", "text removed" not in r.stdout, r.stdout[-300:])
        # the drawing scripts: the example in each skill must draw, and the picture must be portrait or close to it
        for skill, limit, script_name in (("xnm-business-process-model", 1.0, "swimlane.py"), ("xnm-state-machine-model", 1.0, "state_diagram.py"),
                                          ("xnm-use-case-model", 1.6, "usecase_diagram.py")):
            d = skill_dir(skill)
            if not d:
                continue
            m = re.search(r"```json\n(.*?)```", (d / "SKILL.md").read_text(encoding="utf-8"), re.S)
            script = d / "scripts" / script_name
            spec, svg = tmp / (skill + ".json"), tmp / (skill + ".svg")
            spec.write_text(m.group(1), encoding="utf-8")
            r = run([script, spec, svg])
            check("%s: the skill's own example draws" % script.name, r.returncode == 0 and svg.exists(), r.stderr.strip())
            if svg.exists():
                text = svg.read_text(encoding="utf-8")
                w, h = map(int, re.search(r'<svg[^>]*width="(\d+)" height="(\d+)"', text).groups())
                check("%s: width is at most %.1f × height (%d × %d)" % (script.name, limit, w, h), w <= limit * h)
                check("%s: no warning about labels" % script.name, "warning" not in r.stderr, r.stderr.strip())
                check("%s: no mark unless asked" % script.name, ">xnm<" not in text)
            long_spec = json.loads(m.group(1))
            key = "nodes" if "nodes" in long_spec else "states" if "states" in long_spec else "usecases"
            for item in long_spec.get(key, []):
                if "label" in item or "name" in item:
                    item["label" if "label" in item else "name"] = "A very long label that cannot fit " * 6
                    break
            spec.write_text(json.dumps(long_spec), encoding="utf-8")
            r = run([script, spec, svg])
            check("%s: a label too long is refused with a message, never cut" % script.name, r.returncode != 0 and "too long" in (r.stderr + r.stdout))
        d = skill_dir("xnm-business-process-model")
        if d:
            spec = json.loads(re.search(r"```json\n(.*?)```", (d / "SKILL.md").read_text(encoding="utf-8"), re.S).group(1))
            spec["nodes"][3]["rule"] = "BR-01 <script>"
            spec["title"] = "Refund {{table}} & more"
            (tmp / "bp.json").write_text(json.dumps(spec), encoding="utf-8")
            r = run([d / "scripts" / "swimlane.py", tmp / "bp.json", tmp / "bp.html"])
            text = (tmp / "bp.html").read_text(encoding="utf-8") if r.returncode == 0 else ""
            steps = [n for n in spec["nodes"] if n["type"] in ("action", "decision")]
            check("swimlane.py: the page has a row for each step, and its drawing", text.count('<tr id="step-') == len(steps) and "<svg" in text, r.stderr.strip())
            check("swimlane.py: the page loads nothing, and what the file says stays text", not re.search(r'(src|href)="(?!#)', text) and "BR-01 &lt;script&gt;" in text and "Refund {{table}} &amp; more" in text)
            r = run([d / "scripts" / "swimlane.py", tmp / "bp.json", tmp / "bp.js"])
            text = (tmp / "bp.js").read_text(encoding="utf-8") if r.returncode == 0 else ""
            m = re.search(r"const M = (.*), HEX = ", text)
            drawn = json.loads(m.group(1)) if m else {"nodes": [], "lines": []}
            check("swimlane.py: the code for Figma holds every step and line", len(drawn["nodes"]) == len(spec["nodes"]) and len(drawn["lines"]) == len(spec["edges"]), r.stderr.strip())
            through = [(l["from"], l["to"], n["id"]) for l in drawn["lines"] for a, b in zip(l["points"], l["points"][1:]) for n in drawn["nodes"]
                       if max(a[0], b[0]) > n["box"][0] + 1 and min(a[0], b[0]) < n["box"][0] + n["box"][2] - 1 and max(a[1], b[1]) > n["box"][1] + 1 and min(a[1], b[1]) < n["box"][1] + n["box"][3] - 1]
            check("swimlane.py: no line runs through a step", bool(drawn["lines"]) and not through, str(through))
            # BPMN: the example of the page draws, and what the notation forbids is refused
            bpmn = json.loads(re.search(r"```json\n(.*?)```", (d / "references" / "events-and-bpmn.md").read_text(encoding="utf-8"), re.S).group(1))

            def draw(change=None, **more):
                s = json.loads(json.dumps(bpmn))
                s.update(more)
                for n in s["nodes"]:
                    n.update((change or {}).get(n["id"], {}))
                (tmp / "bn.json").write_text(json.dumps(s), encoding="utf-8")
                r = run([d / "scripts" / "swimlane.py", tmp / "bn.json", tmp / "bn.js"])
                m = re.search(r"const M = (.*), HEX = ", (tmp / "bn.js").read_text(encoding="utf-8")) if r.returncode == 0 else None
                return r, json.loads(m.group(1)) if m else {"nodes": [], "lines": [], "attached": []}
            for way in ("portrait", "landscape"):
                r, m = draw(orientation=way)
                check("swimlane.py: BPMN example draws, %s, without a warning" % way, r.returncode == 0 and "warning" not in r.stderr and len(m["lines"]) == len(bpmn["edges"]), r.stderr.strip())
                check("swimlane.py: lines to another pool are messages, the others not, %s" % way, {(l["from"], l["to"]) for l in m["lines"] if l["message"]} == {("a", "m"), ("m", "e")})
                ends = {}
                for l in m["lines"]:
                    ends.setdefault((l["to"], l["message"]), set()).add(tuple(l["points"][-1]))
                check("swimlane.py: a message does not run into the end of another line, %s" % way, bool(ends) and not any(ends[k] & ends.get((k[0], not k[1]), set()) for k in ends))
                check("swimlane.py: an event on the edge belongs to its step, %s" % way, [(a["id"], a["host"]) for a in m["attached"]] == [("x", "r")])
            check("swimlane.py: an error that lets the step go on is refused", "always interrupts" in draw({"x": {"goes_on": True}})[0].stderr)
            check("swimlane.py: a deadline that lets the step go on is drawn", draw({"x": {"event": "timer", "goes_on": True}})[0].returncode == 0)
            check("swimlane.py: an event on the edge of something that is no step is refused", "only on a step" in draw({"x": {"on": "g"}})[0].stderr)
            # the walk through every way: each fault is found, by its kind, and sound processes are left alone
            def flow(arrows, message=(), **types):
                ids = dict.fromkeys(i for a in arrows.split() for i in a.split(">"))
                nodes = [dict({"id": i, "lane": "M" if i in message else "L", "type": {"s": "start", "e": "end"}.get(i[0], "action")}, **types.get(i, {})) for i in ids]
                (tmp / "fl.json").write_text(json.dumps({"lanes": ["L", "M"], "outside": ["M"] if message else [], "nodes": nodes, "edges": [dict(zip(("from", "to"), a.split(">"))) for a in arrows.split()]}), encoding="utf-8")
                r = run([d / "scripts" / "process_check.py", tmp / "fl.json"])
                return r.returncode, sorted({x.split(": ")[1] for x in r.stdout.splitlines() if x.startswith(("flow: ", "bpmn: must")) and "every way was walked" not in x}) if r.returncode == 1 else r.stdout + r.stderr
            F, J, D, plain = {"type": "fork"}, {"type": "join"}, {"type": "decision"}, {"type": "end", "event": "none"}
            G = {"type": "gateway", "gate": "inclusive"}
            edge = lambda event, **more: dict({"type": "event", "event": event, "on": "a", "label": "Edge"}, **more)
            for what, expect, got in (
                    ("a choice that meets in a join is stuck, and what follows never runs", ["never", "stuck"], flow("s>d d>a d>b a>j b>j j>e", d=D, j=J)),
                    ("a fork that meets without a join runs twice, and the end may cut the second off", ["cut off", "twice"], flow("s>f f>a f>b a>c b>c c>e", f=F)),
                    ("a loop that nothing leaves", ["no way out"], flow("s>d d>e d>a a>b b>a", d=D)),
                    ("an end while another line is at work", ["cut off"], flow("s>f f>a f>b a>e b>e2", f=F)),
                    ("a step no line leads to", ["never"], flow("s>a a>e b>e")),
                    ("a step no line leaves", ["dead end"], flow("s>d d>a d>e", d=D)),
                    ("a reminder that joins the main line again runs twice", ["twice"], flow("s>a a>b x>b b>e", x=edge("timer", goes_on=True))),
                    ("a step of ours that only a message leads to", ["dead end", "never"], flow("s>a a>m m>b b>e", message=("m",)))):
                check("process_check.py: " + what, got == (1, expect), str(got))
            for what, got in (
                    ("fork and join", flow("s>f f>a f>b a>j b>j j>e", f=F, j=J)),
                    ("ends that end only their own line", flow("s>f f>a f>b a>e b>e2", f=F, e=plain, e2=plain)),
                    ("one or more, joined by the same", flow("s>g g>a g>b a>h b>h h>e", g=G, h=G)),
                    ("a loop with a way out", flow("s>a a>d d>a2 a2>a d>e", d=D)),
                    ("a reminder with an end of its own", flow("s>a a>e x>b b>e2", x=edge("timer", goes_on=True), e=plain, e2=plain)),
                    ("an interruption that comes back", flow("s>a a>b x>b b>e", x=edge("timer"))),
                    ("undoing, which needs no end", flow("s>a a>e x>b", x=edge("compensation")))):
                check("process_check.py: nothing is said against " + what, got[0] == 0, str(got))
            # between organisations, the use of the notation, and the file for other tools
            begin, told_, get = {"type": "start", "event": "none"}, {"type": "start", "event": "message", "label": "Told"}, {"type": "event", "event": "message", "label": "Answer", "key": "number"}
            late, choose, clock = dict(get, label="Late"), {"type": "gateway", "gate": "event"}, {"type": "event", "event": "timer", "label": "Too late"}
            other = ("n", "nb", "ne", "n1", "nw")
            two = lambda ours, theirs, **t: flow(ours + " " + theirs, message=other, n=t.pop("n", told_), ne=plain, e=plain, **t)
            for what, expect, got in (
                    ("two that wait for each other", ["message"], two("s>g g>a a>e", "n>nw nw>nb nb>ne nb>g a>nw", s=begin, n=begin, g=get, nw=dict(get, label="Order"))),
                    ("an answer that is not sent in one case", ["message"], two("s>a a>g g>e", "n>n1 n1>nb n1>ne nb>ne a>n nb>g", s=begin, g=get, n1=D)),
                    ("nobody who can begin", ["message"], two("s>a a>e", "n>nb nb>ne a>n nb>s", s=dict(told_, label="Go"))),
                    ("an event-based gateway that leads to a step", ["must"], two("s>g g>a g>c a>e c>e", "n>nb nb>ne a>n", s=begin, g=choose, c=clock)),
                    ("a deadline as an end", ["must"], flow("s>a a>e", s=begin, e={"type": "end", "event": "timer"})),
                    ("an error in the middle of the flow", ["must"], flow("s>a a>x x>e", s=begin, e=plain, x={"type": "event", "event": "error"}))):
                check("process_check.py: " + what, got == (1, expect), str(got))
            got = two("s>a a>g g>c g>b c>e b>e", "n>nb nb>ne a>n nb>c", s=begin, g=choose, c=get, b=clock)
            check("process_check.py: a late answer is a question and no fault", got[0] == 0 and "when nobody waits for it any more" in got[1], str(got))
            got = two("s>a a>e x>b b>e", "n>nb nb>ne a>n nb>x", s=begin, x=edge("message", key="number"))
            check("process_check.py: an answer may interrupt the step that asked", got[0] == 0, str(got))
            got = flow("s>f f>a f>b a>e b>e2", s=begin, f={"type": "gateway", "gate": "parallel"})
            check("process_check.py: in BPMN a plain end ends its own line, also when the file does not say so", got[0] == 0 and "drawn as in an activity diagram" in got[1], str(got))
            check("process_check.py: a clean walk says that it is no validation of BPMN", "no full validation of BPMN" in got[1])
            rich = json.loads(json.dumps(bpmn))
            next(n for n in rich["nodes"] if n["id"] == "a").update(task="send", many="side by side", until="first <answer>")
            next(n for n in rich["nodes"] if n["id"] == "r").update(task="call", note="a & b")
            rich["title"] = 'Claims & "repairs"'
            import xml.etree.ElementTree as ET
            for what, spec in (("BPMN", rich), ("an activity diagram", json.loads(re.search(r"```json\n(.*?)```", (d / "SKILL.md").read_text(encoding="utf-8"), re.S).group(1)))):
                (tmp / "bf.json").write_text(json.dumps(spec), encoding="utf-8")
                r = run([d / "scripts" / "swimlane.py", tmp / "bf.json", tmp / "bf.bpmn"])
                tree = ET.fromstring((tmp / "bf.bpmn").read_text(encoding="utf-8")) if r.returncode == 0 else ET.Element("x")
                ids = [x.get("id") for x in tree.iter() if x.get("id")]
                refs = [x.get(k) for x in tree.iter() for k in ("sourceRef", "targetRef", "bpmnElement", "processRef", "attachedToRef", "messageRef", "errorRef") if x.get(k)] + [x.text for x in tree.iter() if x.tag.endswith(("}incoming", "}outgoing", "}flowNodeRef"))]
                shown = {x.get("bpmnElement") for x in tree.iter()}
                parts = {x.get("id") for p in tree if p.tag.endswith("}process") for x in p if not x.tag.endswith("}laneSet")}
                check("swimlane.py: %s as a .bpmn file: ids once, every reference leads somewhere, everything has its place in the picture" % what,
                      bool(parts) and len(ids) == len(set(ids)) and not set(refs) - set(ids) and not parts - shown, r.stderr[-300:])
                text = (tmp / "bf.bpmn").read_text(encoding="utf-8") if r.returncode == 0 else ""
                if what == "BPMN":
                    check("swimlane.py: a .bpmn file keeps pools, messages, the interrupting event, the kind of a step and its items",
                          all(w in text for w in ("<messageFlow", 'cancelActivity="true"', "<callActivity", "<sendTask", 'isSequential="false"', "first &lt;answer&gt;", "a &amp; b", 'isExecutable="false"')) and text.count("<participant") == 2)
            (tmp / "bf.json").write_text(json.dumps(rich), encoding="utf-8")
            r = run([d / "scripts" / "swimlane.py", tmp / "bf.json", tmp / "bf.svg"])
            check("swimlane.py: the signs of a step are drawn", r.returncode == 0 and (tmp / "bf.svg").read_text(encoding="utf-8").count("side by side") == 1 and 'stroke-width="3.5"' in (tmp / "bf.svg").read_text(encoding="utf-8"), r.stderr)
            r = run([d / "scripts" / "swimlane.py", tmp / "fl.json", tmp / "fl.svg"])
            check("swimlane.py: draws and then says how the flow stands", r.returncode == 0 and "flow: every way was walked" in r.stdout, r.stdout[-300:] + r.stderr)
            check("swimlane.py: an unknown event, gateway or type is refused", all(draw(c)[0].returncode != 0 for c in ({"e": {"event": "mail"}}, {"g": {"gate": "exclusive"}}, {"a": {"type": "task"}})))
        d = skill_dir("xnm-information-architecture")
        if d:
            def ia(text, tasks=None, name="s.txt"):
                (tmp / name).write_text(text, encoding="utf-8")
                args = [d / "scripts" / "ia_check.py", tmp / name]
                if tasks:
                    (tmp / "tasks.txt").write_text(tasks, encoding="utf-8")
                    args.append(tmp / "tasks.txt")
                return run(args)
            tree = "- Shop\n  - Shoes\n    - Boots\n    - Sandals\n  - Hats\n- Help\n  - Returns\n  - Contact\n"
            o = ia(tree).stdout
            check("ia_check: depth, levels and groups of a plain tree", "8 items, 8 placed, deepest level 3" in o and "| 1 | 2 |" in o and "| 2 | 4 |" in o and "| Shop > Shoes | 2 |" in o and "None found" in o, o[:500])
            check("ia_check: tabs, numbers and spaces give the same tree", ia("1. Shop\n\t1.1 Shoes\n\t\t1.1.1 Boots\n\t\t1.1.2 Sandals\n\t1.2 Hats\n2. Help\n\t2.1 Returns\n\t2.2 Contact\n").stdout == o)
            o = ia("id,label,parent\n1,Shop,\n2,Shoes,1\n3,Hats,9\n4,Boots,2\n5,Bags,1\n6,Socks,2\n7,Caps,3\n", name="s.csv").stdout
            check("ia_check: CSV; a missing parent is reported and what hangs below it has no level", "| item without a parent | Hats | its parent '9' is not in the file |" in o and "7 items, 5 placed" in o, o[:600])
            o = ia("label,parent\nA,B\nB,A\nC,\n", name="c.csv").stdout
            check("ia_check: a circle of parents ends and is reported", "form a circle" in o, o[:400])
            o = ia("Shop\n  Opening hours\n  Prices\nHelp\n  Opening Hour\n  Hours, opening\n  Contact us\n  Contacts\n").stdout
            check("ia_check: duplicates ignore case and plural; the same words in another order are near", o.count("| duplicate label |") == 1 and "| near-duplicate label | Shop > Opening hours | similar: Help > Hours, opening |" in o, o[-700:])
            check("ia_check: a group with one child", "| group with one child | Shop | only child: Shoes |" in ia("Shop\n  Shoes\nHelp\n  A form\n  B guide\n").stdout)
            o = ia(tree, "Buy boots => Boots\nSend back => Help > Returns\nPay => Checkout\nno target\n").stdout
            check("ia_check: depth of each top task, and a task without a home", "| Buy boots | Shop > Shoes > Boots | 3 |" in o and "| Send back | Help > Returns | 2 |" in o and "| Pay | Checkout: not in the structure | – |" in o and "'=>' is missing" in o, o[-500:])
            o = ia("A\n  Prices\nB\n  Prices\n  Offers\n", "See prices => Prices\n").stdout
            check("ia_check: a label with two homes shows both", "| See prices | A > Prices | 2 |" in o and "| See prices | B > Prices | 2 |" in o, o[-400:])
            check("ia_check: an empty file is refused", ia("\n# only a comment\n").returncode != 0)
            o = ia("Startseite\n  Überblick\n  Öffnungszeiten\nHilfe\n  Rückgabe\n  Größen\n").stdout
            check("ia_check: letters of other languages", "| Startseite | 2 |" in o and "None found" in o, o[:500])
            o = ia("Trang chủ\n  Cài đặt\n  Trợ giúp\nTài khoản\n  Cai dat\n  Hóa đơn\n").stdout
            check("ia_check: the same label without diacritics is a near-duplicate", "| near-duplicate label | Trang chủ > Cài đặt | similar: Tài khoản > Cai dat |" in o and o.count("duplicate label |") == 1, o[-400:])
            check("ia_check: never a verdict", not re.search(r"\b(good|bad|too (deep|wide|many)|ok|passed|failed)\b", ia(tree, "x => Boots\n").stdout, re.I))
        # the script of the consistency test, on made-up marks
        def marks(topics_with, topics_without, sev_with=None, sev_without=None):
            (tmp / "ans.md").write_text("q", encoding="utf-8")
            out = []
            for arm, topics, sev in (("with", topics_with, sev_with), ("without", topics_without, sev_without)):
                for k in range(5):
                    out.append({"id": "%s%d" % (arm, k), "arm": arm, "file": str(tmp / "ans.md"),
                                "first3": [{"topic": x, "quote": "q"} for x in topics[k]],
                                "findings": [{"topic": "F01", "severity": sev[k] if sev else None, "quote": "q"}],
                                "parts": {"R%d" % i: arm == "with" for i in range(1, 8)}})
            d = tmp / "marks"
            d.mkdir(exist_ok=True)
            for m in "AB":
                (d / ("x-%s.json" % m)).write_text(json.dumps({"case": "a/b", "marker": m, "answers": out}), encoding="utf-8")
            (tmp / "cb.json").write_text(json.dumps({"a/b": {"F%02d" % i: "" for i in range(1, 20)}}), encoding="utf-8")
            return run([ROOT / "evals" / "scripts" / "consistency.py", d, tmp / "cb.json"]).stdout
        same = [["F01", "F02", "F03"]] * 5
        apart = [["F%02d" % (3 * k + i) for i in (4, 5, 6)] for k in range(5)]   # none in common with "same"
        o = marks(same, apart, ["C"] * 5, ["C", "M", "m", "High", "low"])
        check("consistency: equal reports against different ones is better", "| a/b | M1 | A | 1.00 | 0.00 | 1.00 | 0.01 | better |" in o, o[:600])
        check("consistency: severity that changes is worse than one that stays", "| a/b | M2 | A | 0.00 | 0.80 | -0.80 |" in o, o[:900])
        check("consistency: all parts against none", "| a/b | M3 | A | 7.00 | 0.00 | 7.00 | 0.01 | better |" in o, o[:900])
        check("consistency: one case is not enough for the general statement", "with the library: not shown" in o)
        o = marks(apart, same)
        check("consistency: the library can lose", "| a/b | M1 | A | 0.00 | 1.00 | -1.00 | 0.01 | worse |" in o, o[:600])
        check("consistency: no severity is not measurable, never a win", "| a/b | M2 | A | – | – | – | – | not measurable |" in o, o[:900])
        o = marks(same, same)
        check("consistency: equal set-ups tie", "| a/b | M1 | A | 1.00 | 1.00 | 0.00 | 1.00 | tie |" in o, o[:600])
        o = marks([["F01", "F01", "F02"]] * 5, same, ["odd"] * 5)
        check("consistency: a double finding and an unknown severity word are listed", "not three different ones" in o and "without a rank: odd" in o, o[-400:])
        # the script of the evaluation with an external key, on made-up answers
        import csv as _csv
        script = ROOT / "evals" / "scripts" / "external_key.py"
        def key_case(found_with, found_without, extra_with=0):
            d = tmp / "ext"
            keys = ["S%02d" % i for i in range(1, 21)]
            for arm, found in (("with-library", found_with), ("without-library", found_without)):
                for k in (1, 2, 3):
                    q = d / arm / ("run-%d" % k)
                    q.mkdir(parents=True, exist_ok=True)
                    lines = ["| %s | hit | 1.1.1 |" % s if i < found else "| %s | none found | – |" % s for i, s in enumerate(keys)]
                    lines += ["| **S01** | other | 9.9 |"] * (2 + (extra_with if arm == "with-library" else 0))
                    (q / "answer.md").write_text("\n".join(["| Fragment | Barrier | WCAG |", "| --- | --- | --- |"] + lines), encoding="utf-8")
            (d / "key.json").write_text(json.dumps({s: {"group": "g", "name": "n"} for s in keys}), encoding="utf-8")
            run([script, "rows", d])
            rows = list(_csv.DictReader(open(d / "rows.csv", encoding="utf-8")))
            with open(d / "rows.csv", "w", newline="", encoding="utf-8") as fh:
                w = _csv.DictWriter(fh, rows[0].keys(), lineterminator="\n")
                w.writeheader()
                for x in rows:
                    x["a"] = x["b"] = str(int(x["text"].startswith("hit")))
                    w.writerow(x)
            return run([script, "score", d])
        o = key_case(20, 8).stdout
        check("external_key: more found, same rows outside the key", "with-library | run-1 | 20 of 20 | 0 | 2 |" in o and "Decision: with-library better" in o, o[:700])
        check("external_key: the library can lose", "Decision: with-library worse" in key_case(8, 20).stdout)
        check("external_key: a small difference is a tie", "Decision: tie" in key_case(20, 18).stdout)
        check("external_key: more found at the cost of many other rows is not a win", "Decision: mixed" in key_case(20, 8, 5).stdout)
        (tmp / "ext" / "with-library" / "run-1" / "answer.md").write_text("changed", encoding="utf-8")
        check("external_key: answers and matches that do not belong together are refused", run([script, "score", tmp / "ext"]).returncode != 0)

        # the script that judges rows outside the key, on made-up rows
        script = ROOT / "evals" / "scripts" / "rows_outside.py"
        rows = [("new", "S01", "**Best practice.** The link opens a file | None failed | Say so", "0"), ("new", "S01", "**Major.** No label | 1.3.1 | Add one", "1"),
                ("none", "S02", "Minor, if this is the user's name: no autocomplete | 1.3.5 | Add it", "0")]
        with (tmp / "rows.csv").open("w", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerows([["set-up", "run", "fragment", "row", "text", "a", "b"]] + [[a, "run-1", s, n, x, m, m] for n, (a, s, x, m) in enumerate(rows, 1)])
        (tmp / "in.md").write_text("S01 code", encoding="utf-8")
        run([script, "prepare", tmp, tmp / "in.md", tmp / "out"])
        task = (tmp / "out" / "task.md").read_text(encoding="utf-8")
        check("rows_outside: only rows outside the key, without set-up, level and criterion",
              task.count("### Q") == 2 and not re.search(r"best practice|major|minor|none failed|\bnew\b|1\.3", task, re.I), task)
        check("rows_outside: the other rows of the answer are shown", "fragment: No label" in task, task)
        codes = json.loads((tmp / "out" / "codes.json").read_text(encoding="utf-8"))

        def judged(new, none):
            for x in "ab":
                (tmp / "out" / (x + ".json")).write_text(json.dumps({c: new if v["set-up"] == "new" else none for c, v in codes.items()}), encoding="utf-8")
            return run([script, "score", tmp / "out"]).stdout
        check("rows_outside: real rows extend the rule", "Decision: extend the rule" in judged("real", "real"))
        check("rows_outside: rows too small to act on do not", "Decision: keep the rule" in judged("too small", "real"))
        check("rows_outside: unsupported rows do not", "Decision: keep the rule" in judged("not supported", "real"))
    with tempfile.TemporaryDirectory() as tmp:
        session_evals(pathlib.Path(tmp))
    with tempfile.TemporaryDirectory() as tmp:
        decision_table_evals(pathlib.Path(tmp))
    workflow_example_evals()
    failed = [x for x in results if not x[1]]
    for name, ok, detail in results:
        print("%s  %s%s" % ("PASS" if ok else "FAIL", name, ("  (" + detail + ")") if detail and not ok else ""))
    print("\n%d script evals: %s" % (len(results), "ALL PASSED" if not failed else "%d FAILED" % len(failed)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
