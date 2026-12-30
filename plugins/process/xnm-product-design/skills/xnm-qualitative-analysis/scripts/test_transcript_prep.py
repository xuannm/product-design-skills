#!/usr/bin/env python3
"""Tests of transcript_prep.py. Every person and place is invented. Standard library only."""
import contextlib, io, json, pathlib, sys, tempfile, zipfile
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import transcript_prep as t

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = t.main([str(a) for a in args])
    return code, out.getvalue()


VTT = """WEBVTT

1
00:00:01.000 --> 00:00:04.000
<v Lena Moor>How did you plan last week?

2
00:00:12.000 --> 00:00:15.000
<v Tomas Rill>I asked Annika, and then [inaudible] Annika's list.

3
00:00:15.500 --> 00:00:18.000
<v Tomas Rill>Write to t.rill@example.com or +49 170 000 00 00.

4
00:00:19.000 --> 00:00:21.000
Who was that? In Brunnfeld they know annika.
"""
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    raw, key, clean = tmp / "talk.vtt", tmp / "private" / "key.json", tmp / "clean" / "P03.txt"
    raw.write_text(VTT, encoding="utf-8")
    code, out = run("look", raw, "--key", key)
    k = json.loads(key.read_text(encoding="utf-8"))
    check("speakers and possible names", code == 0 and set(k["speakers"]) == {"Lena Moor", "Tomas Rill"} and "Annika" in " ".join(k["names"]) and "Brunnfeld" in k["names"])
    check("prints no name: " + out, not any(n in out for n in ("Lena", "Tomas", "Annika", "Brunnfeld")))
    check("key is not written over", run("look", raw, "--key", key)[0] == 2)
    key.write_text(json.dumps({"speakers": {"Lena Moor": "INT", "Tomas Rill": "P03"}, "names": {"Annika": "[colleague 1]"}, "ignore": []}), encoding="utf-8")
    code, out = run("make", raw, "--key", key, "--out", clean)
    text = clean.read_text(encoding="utf-8")
    check("lines, times, codes: " + text, text.startswith("L001 00:00:01 INT: How did you plan last week?\nL002 00:00:12 P03: [pause 8 s] I asked [colleague 1], and then [unclear] [colleague 1]'s list. Write to [e-mail] or [number]."))
    check("nobody is guessed", "L003 00:00:19 UNKNOWN: Who was that?" in text)
    check("open points give 1, and no name is printed: " + out, code == 1 and not any(n in out for n in ("Annika", "annika", "Brunnfeld", "Rill")))
    review = (tmp / "private" / "P03.review.txt").read_text(encoding="utf-8")
    check("review: " + review, "Brunnfeld (1)" in review and "Annika -> [colleague 1]: 2" in review and "Annika (1)" in review and "L003" in review)
    check("original untouched", raw.read_text(encoding="utf-8") == VTT)
    check("clean copy is not written over", run("make", raw, "--key", key, "--out", clean)[0] == 2)
    check("key and copy lie apart", run("make", raw, "--key", key, "--out", key.parent / "x.txt")[0] == 2 and run("make", raw, "--key", key, "--out", tmp / "x.txt")[0] == 2)
    key.write_text(json.dumps({"speakers": {"Lena Moor": "Lena"}, "names": {}}), encoding="utf-8")
    code, out = run("make", raw, "--key", key, "--out", tmp / "clean" / "y.txt")
    check("a name is no code: " + out, code == 2 and "Lena" not in out)

    def lines(name, content):
        f = tmp / name
        f.write_text(content, encoding="utf-8")
        return t.read(f)
    check("srt", lines("a.srt", "1\n00:00:01,000 --> 00:00:02,500\nAnna: Yes.\n") == [(1.0, 2.5, "Anna", "Yes.")])
    check("text", lines("a.txt", "[00:01:05] Anna: Yes.\nand more\nBert: No: never.\n") == [(65.0, None, "Anna", "Yes."), (None, None, "Anna", "and more"), (None, None, "Bert", "No: never.")])
    check("speaker and time on their own line", lines("b.txt", "Anna Lee  00:10\nYes.\n\nBert 1:00:02\nNo.") == [(10.0, None, "Anna Lee", "Yes."), (3602.0, None, "Bert", "No.")])
    with zipfile.ZipFile(tmp / "a.docx", "w") as z:
        z.writestr("word/document.xml", "<w:document><w:p><w:t>Anna: R&amp;D did it.</w:t></w:p></w:document>")
    check("docx", t.read(tmp / "a.docx") == [(None, None, "Anna", "R&D did it.")])
    # names that contain each other, accents, one letter code forms
    f = tmp / "c.txt"
    f.write_text("P: Mai Lan và Mai đi. Ngày mai họp.\n", encoding="utf-8")
    key.write_text(json.dumps({"speakers": {"P": "P04"}, "names": {"Mai": "[colleague 2]", "Mai Lan": "[colleague 1]"}, "ignore": []}), encoding="utf-8")
    run("make", f, "--key", key, "--out", tmp / "clean" / "P04.txt")
    check("longest name first, ordinary word stays", "P04: [colleague 1] và [colleague 2] đi. Ngày mai họp." in (tmp / "clean" / "P04.txt").read_text(encoding="utf-8"))
    (tmp / "e.vtt").write_text("WEBVTT\n", encoding="utf-8")
    check("empty, other kind, missing", all(run("look", tmp / n, "--key", tmp / "k2.json")[0] == 2 for n in ("e.vtt", "x.pdf", "none.txt")))

print("transcript_prep: %s" % ("ALL PASSED" if not bad else "FAILED\n" + "\n".join(bad)))
sys.exit(1 if bad else 0)
