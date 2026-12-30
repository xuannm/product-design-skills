#!/usr/bin/env python3
"""Tests of research_book.py on invented projects. Run: python test_research_book.py"""
import contextlib, csv, io, json, pathlib, sys, tempfile, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import research_book as rb

bad = []


def check(name, ok, detail=""):
    if not ok:
        bad.append("%s %s" % (name, str(detail)[:600]))


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = rb.main([str(a) for a in args])
    return code, out.getvalue()


def table(path, *rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)


def cells(path):
    return {(s.name, k): v for s in rb.book.read_file(path)[0] for k, v in s.cells.items()}


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    code, out = run("template", "all", t / "all.xlsx", "--example")
    check("template", code == 0, out)
    code, out = run("check", t / "all.xlsx", "--today", "2026-06-01")
    check("the example is sound", code == 0 and "0 points" in out and "9 sheets" in out, out)
    # the notes of a study book of xnm-discovery-plan: evidence, without the lines that are numbered in advance
    table(t / "Notes.csv", ["Evidence ID", "Participant", "Session", "Time", "Question", "Kind", "Words or observation", "Led answer", "Remark", "Source ID"], ["EV-001", "P01", "SES-01", "", "I1", "said", "On Sunday", "", "", "ST-01"], ["EV-002", "", "", "", "", "", "", "", "", "ST-01"])
    table(t / "Studies.csv", ["Source ID", "Name"], ["ST-01", "Interviews"])
    code, out = run("check", t / "Notes.csv", t / "Studies.csv")
    check("a study book is read", code == 0 and "Notes: evidence" in out and "2 entries" in out and "0 points" in out, out)
    check("template is not overwritten", run("template", "all", t / "all.xlsx")[0] == 2)
    # a project with columns of its own, in two languages, headings not in the first row
    a = t / "alpha"
    a.mkdir()
    table(a / "Bang chung.csv", ["Dữ liệu dự án", "", "", ""], ["Mã bằng chứng", "Trích dẫn", "Người tham gia", "Mã nghiên cứu", "Phiên bản", "Ngày", "Mức ưu tiên của Lan"],
          ["EV-1", "Tôi gọi điện trước cho chắc", "P1", "S1", "2.0", "2026-01-10", "cao"], ["EV-2", "Tôi gọi điện trước cho chắc", "P1", "S1", "1.0", "2024-01-10", ""], ["EV-3", "Write to me: someone@example.org", "P2", "", "2.0", "12/03/26", ""], ["ev-03", "Something else entirely here", "P3", "S9", "2.0", "2026-01-11", ""])
    table(a / "ins.csv", ["ID", "Finding", "Evidence", "Status", "Team colour"], ["I1", "People call first", "EV-1; EV-2", "approved", "red"], ["I2", "People trust the page", "", "draft", ""], ["I3", "Old one", "EV-2", "draft", ""], ["I4", "Linked wrongly", "EV-99", "draft", ""], ["I5", "Was replaced", "EV-1", "superseded", ""])
    table(a / "req.csv", ["Req ID", "Requirement", "Based on", "Status"], ["R1", "Show the time of the last check", "I1", "approved"], ["R2", "Blue button", "", "approved"], ["R3", "Old idea", "I5", "proposed"])
    rb.book.write_book(a / "config.xlsx", [{"name": "Project", "rows": [["Field", "Value"], ["Project ID", "alpha"], ["Current version", "2.0"], ["Look again after months", "24"]], "head": 1}, {"name": "Files", "rows": [["File", "Kind"], ["Bang chung.csv", "evidence"], ["ins.csv", ""], ["req.csv", ""], ["../beta/ins.csv", ""]], "head": 1}])
    b = t / "beta"
    b.mkdir()
    table(b / "ins.csv", ["ID", "Finding"], ["B1", "Secret of beta"])
    before = {p.name: p.read_bytes() for p in a.iterdir()}
    code, out = run("check", a / "config.xlsx", "--json", t / "r.json", "--today", "2026-02-01")
    kinds = {x["kind"] for x in json.loads((t / "r.json").read_text(encoding="utf-8"))["found"]}
    check("points", {"same words twice", "no source", "other version", "look again", "date unclear", "IDs written differently", "private data", "broken link", "rests on nothing", "rests on old evidence", "rests on something replaced"} <= kinds, sorted(kinds))
    check("no address in the output", "someone@" not in out, out)
    check("other project stays closed", "outside" in out and "Secret" not in out, out)
    check("reading changes nothing", before == {p.name: p.read_bytes() for p in a.iterdir()})
    rb.book.write_book(b / "config.xlsx", [{"name": "Project", "rows": [["Field", "Value"], ["Project ID", "beta"]], "head": 1}])
    check("two projects are not read together", run("check", a / "config.xlsx", b / "config.xlsx")[0] == 2)
    check("a file of another project neither", run("find", a / "config.xlsx", b / "ins.csv", "--words", "secret")[0] == 2)
    code, out = run("trace", a / "config.xlsx")
    check("trace", "R1" in out and "evidence: EV-1, EV-2" in out and "evidence: NONE" in out and "nothing rests on: EV-3, ev-03" in out, out)
    code, out = run("trace", a / "config.xlsx", "--from", "EV-2")
    check("what a piece of evidence carries", all(x in out for x in ("I1", "I3", "R1")) and "R2" not in out, out)
    check("find without accents", "2 entries" in run("find", a / "Bang chung.csv", "--words", "goi dien")[1], run("find", a / "Bang chung.csv", "--words", "goi dien")[1])
    table(t / "new.csv", ["Evidence ID", "Quote"], ["EV-1", "Tôi gọi điện trước cho chắc"], ["EV-3", "Not the same at all"], ["EV-7", "Something else entirely here"], ["EV-8", "Fresh words nobody said yet"])
    code, out = run("compare", t / "new.csv", a / "config.xlsx")
    check("compare", all(x in out for x in ("1 same.", "1 ID taken", "1 same words", "1 new")) or all(x in out for x in ("1 same;", "1 ID taken", "1 same words", "1 new")), out)
    table(t / "amb.csv", ["Evidence ID", "Quote", "Observation"], ["E1", "a b c", "d"])
    code, out = run("look", t / "amb.csv", "--kind", "evidence")
    check("two columns for one field are asked about", code == 1 and "UNCLEAR" in out, out)
    (t / "m.json").write_text(json.dumps({"Observation": "Interpretation"}))
    check("mapping settles it", run("look", t / "amb.csv", "--kind", "evidence", "--map", t / "m.json")[0] == 0)
    # which decisions have evidence, predictions, and the tree
    code, out = run("support", a / "config.xlsx", "--today", "2026-02-01", "--json", t / "s.json")
    states = {n["id"]: n for n in json.loads((t / "s.json").read_text(encoding="utf-8"))}
    check("support", [states[i]["state"] for i in ("R1", "R2", "R3")] == ["evidence", "assumption", "replaced"], out)
    check("one person in two entries is one participant", states["R1"]["participants"] == 1 and states["R1"]["old"] == ["EV-2"], states["R1"])
    check("support of one entry", "1 entries" in run("support", a / "config.xlsx", "--ids", "R2")[1] and run("support", a / "config.xlsx", "--ids", "R77")[0] == 2)
    table(t / "e.csv", ["Evidence ID", "Quote", "Participant", "Contradicted by"], ["E1", "I ring first", "P1", ""], ["E2", "I never ring", "P2", ""])
    table(t / "i.csv", ["Insight ID", "Finding", "Supporting evidence", "Contradicted by", "Confidence"], ["I1", "They ring", "E1", "E2", "weak"])
    table(t / "d.csv", ["Decision ID", "Decision", "Based on", "Reason"], ["D1", "Show the time", "I1", ""], ["D2", "Show the terms", "", "the law asks for it"])
    code, out = run("support", t / "e.csv", t / "i.csv", t / "d.csv")
    check("contradiction and another reason", "contradicted  D1" in out and "against it E2" in out and "reason given: the law" in out, out)
    table(t / "predictions.csv", ["Prediction ID", "Expected", "Based on", "Wrong if", "Written on", "Released on", "Look on", "Result", "Outcome", "Result ID"],
          ["V1", "fewer calls", "D1", "as many as before", "2026-01-02", "2026-02-01", "2026-03-01", "", "", ""], ["V2", "more visits", "D1", "", "2026-02-09", "2026-02-01", "2026-09-01", "", "", ""],
          ["V3", "fewer returns", "D1", "as many", "2026-01-02", "2026-02-01", "2026-03-01", "9 of 10", "", ""], ["V4", "fewer mails", "D1", "as many", "2026-01-02", "2026-02-01", "2026-03-01", "half", "HELD", ""], ["V5", "fine", "D1", "as many", "2026-01-02", "2026-02-01", "2026-09-01", "", "", ""])
    code, out = run("check", t / "e.csv", t / "i.csv", t / "d.csv", t / "predictions.csv", "--today", "2026-04-01", "--json", t / "v.json")
    got = [(x["kind"], x["text"].split()[0].strip(":")) for x in json.loads((t / "v.json").read_text(encoding="utf-8"))["found"]]
    check("predictions", {("time to look", "V1"), ("cannot fail", "V2"), ("written after release", "V2"), ("result not judged", "V3"), ("result not kept", "V4")} <= set(got) and not [g for g in got if g[1] == "V5"], got)
    table(t / "list.csv", ["ID", "Requirement", "Expected result"], ["R1", "Show the time", "The time is there"])
    table(t / "log.csv", ["Mã", "Dự đoán", "Sai nếu", "Căn cứ"], ["V1", "Ít cuộc gọi hơn", "vẫn như cũ", "I1"])
    check("a list of requirements with expected results stays one", ": requirements" in run("check", t / "list.csv")[1] and ": predictions" in run("check", t / "log.csv")[1], run("check", t / "log.csv")[1])
    code, out = run("tree", t / "all.xlsx", "--mermaid", t / "tree.md")
    check("tree", code == 0 and "    solution SO-01" in out and "thin      AS-01" in out.split("\n")[[x.startswith("thin") for x in out.split("\n")].index(True)] and "SO-02: no assumption" in out and "5 items" in out, out)
    check("tree as a drawing", (t / "tree.md").read_text(encoding="utf-8").count("-->") == 4 and run("tree", t / "all.xlsx", "--mermaid", t / "tree.md")[0] == 2)
    table(t / "items.csv", ["Item ID", "Type", "Statement", "Parent"], ["A", "opportunity", "x", "B"], ["B", "opportunity", "y", "A"], ["C", "solution", "z", ""])
    code, out = run("tree", t / "items.csv")
    check("a circle does not hang", code == 0 and "circle" in out and "C: has no place" in out, out)
    # writing into a workbook with formulas, formats, own columns
    x = t / "own.xlsx"
    rb.book.write_book(x, [{"name": "Insights", "rows": [["Insight ID", "Finding", "Evidence", "Status", "My column", "Score"], ["I1", "People call first", "EV-1", "approved", "keep me", "1"], ["I2", "They forget", "EV-2", "draft", "me too", "2"]], "head": 1}, {"name": "Other things", "rows": [["a", "b"], ["1", "2"]], "head": 1}])
    raw = {n: d for z in [zipfile.ZipFile(x)] for n, d in [(i, z.read(i)) for i in z.namelist()]}
    raw["xl/worksheets/sheet1.xml"] = raw["xl/worksheets/sheet1.xml"].replace(b'<c r="F2" s="3" t="inlineStr"><is><t xml:space="preserve">1</t></is></c>', b'<c r="F2" s="3"><f>1+1</f><v>2</v></c>')
    with zipfile.ZipFile(x, "w") as z:
        for n, d in raw.items():
            z.writestr(n, d)
    job = t / "job.json"

    def change(**c):
        job.write_text(json.dumps({"changes": [dict({"file": "own.xlsx", "sheet": "Insights"}, **c)]}, ensure_ascii=False), encoding="utf-8")
    old = x.read_bytes()
    change(add=True, set={"Insight ID": "I3", "Finding": "=HYPERLINK(\"x\")", "Status": "PROPOSED"})
    code, out = run("apply", job)
    check("nothing is written without a mode", x.read_bytes() == old and "0 written" in out, out)
    code, out = run("apply", job, "--mode", "WRITE_DRAFTS", "--copy", t / "copy.xlsx")
    new = cells(t / "copy.xlsx")
    check("copy", code == 0 and x.read_bytes() == old and new["Insights", (4, 1)] == "I3" and {k: v for k, v in new.items() if k[1][0] < 4 or k[0] != "Insights"} == cells(x), out)
    z = zipfile.ZipFile(t / "copy.xlsx")
    check("formula kept, text is no formula", b"<f>1+1</f>" in z.read("xl/worksheets/sheet1.xml") and z.read("xl/worksheets/sheet1.xml").count(b"<f>") == 1)
    check("other sheets byte for byte", z.read("xl/worksheets/sheet2.xml") == raw["xl/worksheets/sheet2.xml"])
    change(find={"Insight ID": "I1"}, set={"Finding": "Something new"})
    check("an approved entry is not changed by a draft", run("apply", job, "--mode", "WRITE_DRAFTS")[0] == 1 and x.read_bytes() == old)
    change(find={"Insight ID": "I2"}, set={"Status": "approved"})
    check("nobody approves by accident", run("apply", job, "--mode", "APPLY_AUTHORIZED_CHANGES")[0] == 1 and x.read_bytes() == old)
    change(find={"Insight ID": "I2"}, set={"Insight ID": "I9"})
    check("an ID is not changed in passing", run("apply", job, "--mode", "WRITE_DRAFTS")[0] == 1 and x.read_bytes() == old)
    change(find={"Insight ID": "I2"}, expect={"Finding": "They forget"}, set={"Finding": "They forget the PIN"})
    code, out = run("apply", job, "--mode", "WRITE_DRAFTS")
    now, was = cells(x), {k: v for k, v in cells(next(t.glob("own.backup-*"))).items()}
    check("one cell changed, all others as before", code == 0 and {k for k in now if now[k] != was.get(k)} == {("Insights", (3, 2))} and next(t.glob("own.backup-*")).read_bytes() == old, out)
    check("history", "They forget the PIN" in (t / "knowledge-changes.csv").read_text(encoding="utf-8-sig"))
    check("changed since the proposal", run("apply", job, "--mode", "WRITE_DRAFTS")[0] == 1)
    table(t / "p.csv", ["Evidence ID", "Quote", "Full name", "Phone", "Date"], ["EV-1", "=1+1 call me on +49 151 2345 6789", "Invented Person", "0151 23456789", "2026-01-10"])
    code, out = run("share", t / "p.csv", t / "s.csv", "--drop", "")
    text = (t / "s.csv").read_text(encoding="utf-8-sig")
    check("shared file", code == 0 and "Invented" not in text and "2345" not in text and "'=1+1" in text and "2026-01-10" in text, text)
    check("shared file is not overwritten", run("share", t / "p.csv", t / "s.csv")[0] == 2)

print("ALL PASSED" if not bad else "FAILED: " + " | ".join(bad))
sys.exit(1 if bad else 0)
