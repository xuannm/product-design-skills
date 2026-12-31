#!/usr/bin/env python3
"""Tests of evidence_check.py on invented material. Run: python test_evidence_check.py"""
import contextlib, io, json, pathlib, sys, tempfile, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import evidence_check as e

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = e.main([str(a) for a in args])
    return code, out.getvalue()


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    notes = t / "notes"
    notes.mkdir()
    (notes / "P1-ada.md").write_text("I: And then?\nP1: I scroll up until I find it,\nand I never know if it is the latest one. Honestly.\n", encoding="utf-8")
    (notes / "P2.txt").write_text("P2: Tôi không bao giờ biết đó có phải bản mới nhất không.\n", encoding="utf-8")
    (notes / "photo.png").write_bytes(b"x")
    a = t / "answer.md"
    a.write_text('“I never know if it is the latest one” (P1). "I scroll up […] the latest one."\n> Tôi không bao giờ biết đó có phải bản mới nhất không. (P2)\nA "short one" and `"code that is not a quote"`.\n', encoding="utf-8")
    code, out = run(a, "--sources", notes)
    check("good answer: %s" % out, code == 0 and "3 quotations" in out and "photo.png" in out)
    a.write_text('P1 said "I always know that it is the latest one". P9 agrees: "I scroll up until I find it".', encoding="utf-8")
    code, out = run(a, "--sources", notes)
    check("altered quote found with nearest: %s" % out, code == 1 and "always know" in out and "nearest: P1-ada.md" in out and "P9" in out and "2 points" in out)
    a.write_text('"the latest one … I scroll up until"', encoding="utf-8")
    check("order of a shortened quote counts", run(a, "--sources", notes)[0] == 1)
    a.write_text('"I scroll up until I [the owner] find it"', encoding="utf-8")
    check("added words in brackets are skipped", run(a, "--sources", notes)[0] == 0)
    r = t / "register.csv"
    r.write_text("Evidence ID;Source ID;Participant;Kind;Words or observation;Themes;Contradicted by\nEV-1;P1;P1;verbatim;I scroll up until I find it;T1;EV-7\nEV-2;P1;P1;verbatim;I scroll up, until I find it!;T1;\nEV-2;;P2;paraphrase;unsure whether it is current;T1; T2;\n", encoding="utf-8")
    code, out = run(r, "--sources", notes, "--json", t / "r.json")
    check("register faults: %s" % out, code == 1 and all(x in out for x in ("ID used twice", "no source", "the same words twice", "EV-1 -> EV-7", "theme T1: 2 participants, ", "3 records")))
    check("json", json.loads((t / "r.json").read_text(encoding="utf-8"))["quotations"] == 2)
    with zipfile.ZipFile(notes / "P3.docx", "w") as z:
        z.writestr("word/document.xml", "<w:document><w:p><w:r><w:t>It costs me </w:t></w:r><w:r><w:t>two evenings &amp; a day.</w:t></w:r></w:p></w:document>")
    a.write_text('P3: "It costs me two evenings & a day."', encoding="utf-8")
    check("docx", run(a, "--sources", notes)[0] == 0)
    check("no source", run(a, "--sources", t / "nothing")[0] == 2)
    (t / "bare.md").write_text("People like it.", encoding="utf-8")
    code, said = run(t / "bare.md", "--sources", notes)
    check("an answer without quotation and person is not passed", code == 2 and "not shown" in said)
    before = {p.name: p.read_bytes() for p in notes.iterdir()}
    run(a, "--sources", notes)
    check("sources untouched", before == {p.name: p.read_bytes() for p in notes.iterdir()})

print("ALL PASSED" if not bad else "FAILED: " + " | ".join(bad))
sys.exit(1 if bad else 0)
