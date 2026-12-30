#!/usr/bin/env python3
"""Tests of study_kit.py. Standard library only."""
import contextlib, io, json, pathlib, re, sys, tempfile, zipfile
import xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import study_kit as k

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = k.main([str(a) for a in args])
    return code, out.getvalue()


def words(path):
    with zipfile.ZipFile(path) as z:
        return "\n".join("".join(t.text or "" for t in p.iter("{%s}t" % k.W)) for p in ET.fromstring(z.read("word/document.xml")).iter("{%s}p" % k.W))


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def study(name, **change):
        f = tmp / (name + ".json")
        f.write_text(json.dumps({**k.EXAMPLE, **change}, ensure_ascii=False), encoding="utf-8")
        return f
    tasks = [{"id": "T1", "text": "Two people are ill on Tuesday & nobody knows. Sort it out.", "done_when": "SECRET RULE", "for": ["Q2"]}]
    code, out = run("make", study("a", tasks=tasks), tmp / "a")
    check("made: " + out, code == 0 and "contacts-keep-apart/contacts.xlsx" in out)
    check("open places are named", "[to fill: contact]" in out and "[name]" not in out)
    for f in (tmp / "a").rglob("*"):
        if f.is_file():
            with zipfile.ZipFile(f) as z:
                for part in z.namelist():
                    ET.fromstring(z.read(part))
    cards = words(tmp / "a" / "5-task-cards.docx")
    check("cards show the task and no rule for success", "ill on Tuesday & nobody" in cards and "SECRET" not in cards)
    check("the guide has the rule", "SECRET RULE" in words(tmp / "a" / "2-guide.docx"))
    consent = words(tmp / "a" / "4-consent.docx")
    check("consent: note for the lawyer, no title of the study", "Not checked by a lawyer" in consent and k.EXAMPLE["title"] not in consent)
    check("no AI service named, none asked for", "No AI service is planned" in consent and "may be worked on with" not in consent)
    check("a full folder is not written over", run("make", study("a2"), tmp / "a")[0] == 2)
    run("make", study("ai", ai_tool="Some service"), tmp / "ai")
    check("AI service has a choice of its own", "may be worked on with: Some service" in words(tmp / "ai" / "4-consent.docx"))
    check("no tasks, no cards", not (tmp / "ai" / "5-task-cards.docx").exists())

    book = tmp / "a" / "study-book.xlsx"
    check("empty book joins", run("status", book)[0] == 0)
    raw = k.read_book(book)
    check("no names in the book", not any("Name" in r or "E-mail or telephone" in r for rows in raw.values() for r in rows))

    def fill(target, people, sessions, notes, cover):
        raw = k.read_book(book)
        for i, line in people.items():
            raw["Participants"][i] = line
        for i, line in sessions.items():
            raw["Sessions"][i] = line
        raw["Notes"][1:] = notes
        for i, line in cover.items():
            raw["Coverage"][i] = line
        k.workbook(target, [(t, None, rows, [10] * 12, {}, False) for t, rows in raw.items()])
        return run("status", target, "--json")
    one = lambda c, **x: [c, "A", x.get("status", "agreed"), x.get("consent", "Yes"), "Yes", "Yes", x.get("ai", "Yes")]
    code, out = fill(tmp / "b.xlsx", {1: one("P01"), 2: one("P02", ai="No")}, {1: ["SES-01", "P01", "1", "", "", "done"], 2: ["SES-02", "P02", "2", "", "", "done"], 3: ["SES-03", "P02", "3", "", "", "done"]},
                     [["EV-001", "P01", "SES-01", "", "I1", "said", "Every Sunday."], ["EV-002", "P02", "SES-02", "", "", "seen", "Uses paper"], ["EV-003", "P02", "SES-03", "", "I2", "reading", "Seems tired of it"]], {1: ["P01", "2", "0"], 2: ["P02", "1", ""]})
    r = json.loads(out)
    check("joins: " + out, code == 0 and r["sessions"] == {"done": 3, "planned": 6} and r["participants"]["done"] == 2 and r["groups"]["A"] == {"planned": 6, "done": 2})
    check("levels", r["questions"]["Q1"]["told with a case"] == ["P01"] and r["questions"]["Q1"]["mentioned"] == ["P02"] and r["questions"]["Q2"]["not asked"] == ["P01"] and r["questions"]["Q2"]["not judged"] == ["P02"])
    check("a reading is no evidence", r["questions"]["Q2"]["has notes"] == [] and r["without_question"] == ["EV-002"] and r["no_ai"] == ["P02"])
    code, out = fill(tmp / "c.xlsx", {1: one("P01", consent=""), 2: one("P02", status="withdrawn")}, {1: ["SES-01", "P01", "1", "", "", "done"], 2: ["SES-02", "P02", "2", "", "", "done"]},
                     [["EV-001", "P01", "SES-02", "", "I9", "said", "x"], ["EV-001", "P77", "", "", "I1", "said", "y"], ["EV-004", "P02", "", "", "I1", "said", "z"]], {1: ["P01", "2", ""]})
    wrong = "\n".join(json.loads(out)["wrong"])
    for part in ("EV-001 stands 2 times", "'P77' is not in", "P01 was not in session SES-02", "'I9' does not exist", "P01 has notes, but consent", "P02 has withdrawn", "P01, Q1: marked as told"):
        check("found: " + part, code == 1 and part in wrong)

    # a second study of the same project counts on, and each note names its study
    run("make", study("second", id="ST-02", first_participant=7, first_evidence=201), tmp / "second")
    later = k.read_book(tmp / "second" / "study-book.xlsx")
    check("the second study counts on", later["Notes"][1][0] == "EV-201" and later["Notes"][1][9] == "ST-02" and later["Participants"][1][0] == "P07" and later["Coverage"][1][0] == "P07")

    # another language: the book is still read, because the hidden sheet knows what is what
    other = {key: ("ü " + v if isinstance(v, str) else ["ü " + x for x in v]) for key, v in k.L.items()}
    check("translated: %s" % run("make", study("t", labels=other, tasks=tasks, language="de"), tmp / "t")[1], run("status", tmp / "t" / "study-book.xlsx")[0] == 0)
    check("nothing fixed is left in English", not re.search(r"^(Hello|Please|What we collect|Your rights)", words(tmp / "t" / "4-consent.docx") + words(tmp / "t" / "3-messages.docx"), re.M))
    for name, change in (("lost brace", {"labels": {"c_long_t": "Until some day"}}), ("no such label", {"labels": {"x": "y"}}), ("same columns", {"labels": {"time": "Date"}}), ("same sheets", {"labels": {"s_notes": "participants"}}), ("unknown field", {"colour": "red"}),
                         ("doubled ID", {"questions": [{"id": "Q1"}, {"id": "Q1"}]}), ("no question", {"questions": []}), ("question that is not there", {"tasks": [{"id": "T1", "for": ["Q9"]}]}), ("wrong ID", {"tasks": [{"id": "Task"}]})):
        code, out = run("make", study("x", **change), tmp / ("x " + name))
        check("refused, %s: %s" % (name, out), code == 2 and "Not done" in out)
    k.workbook(tmp / "f.xlsx", [("A", None, [["=1+1", "a & <b>"]], [10, 10], {}, False)])
    check("a formula stays text", k.read_book(tmp / "f.xlsx")["A"] == [["=1+1", "a & <b>"]])
    check("not a study book", run("status", tmp / "f.xlsx")[0] == 2 and run("status", tmp / "none.xlsx")[0] == 2)
check("example is usable JSON", json.loads(run("example")[1])["questions"] and json.loads(run("labels")[1])["legal"])

print("study_kit: %s" % ("ALL PASSED" if not bad else "FAILED\n" + "\n".join(bad)))
sys.exit(1 if bad else 0)
