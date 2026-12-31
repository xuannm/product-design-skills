#!/usr/bin/env python3
"""Tests of state_book.py. Run: python test_state_book.py [--office]   (--office: calculate the formulas with LibreOffice as well, where it is installed)"""
import contextlib, io, json, pathlib, re, shutil, subprocess, sys, tempfile, zipfile
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import state_book as sb

bad = []


def check(name, ok, detail=""):
    if not ok:
        bad.append("%s %s" % (name, str(detail)[:600]))


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = sb.main([str(a) for a in args])
    return code, out.getvalue()


def case(status, severity="Major", **more):
    return {"_kind": "states", "_at": "x", "_extra": {}, "State ID": "S", "Severity": severity, "Coverage status": status, **more}


# counting: nothing unseen is ever good
n = sb.count([case("Present")] * 8 + [case("Not checked"), case("done, I think")])
check("unseen in the denominator", n["Designed"] == 0.8 and n["Looked at"] == 0.8 and n[sb.NONE] == 1, n)
n = sb.count([case("Present"), case("Not applicable"), case("Blocked by missing information")])
check("not applicable leaves, blocked stays", n["Applicable"] == 2 and n["Designed"] == 0.5, n)
check("nothing listed", sb.count([])["Designed"] is None and sb.verdict([]) == sb.VERDICTS[0])
check("99 of 100, one critical missing", sb.verdict([case("Present")] * 99 + [case("Missing", "Critical")]) == sb.VERDICTS[1])
check("critical not looked at", sb.verdict([case("Present")] * 99 + [case("Not checked", "Critical")]) == sb.VERDICTS[2])
check("critical without a status", sb.verdict([case("", "Critical")]) == sb.VERDICTS[2])
check("minor open", sb.verdict([case("Present", "Critical"), case("Missing", "Minor")]) == sb.VERDICTS[3])
check("all there", sb.verdict([case("Present", "Critical"), case("Not applicable", "Critical")]) == sb.VERDICTS[4])

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    a, e = t / "a.xlsx", t / "e.xlsx"
    check("templates", run("template", a)[0] == 0 and run("template", e, "--example")[0] == 0 and run("template", a)[0] == 2)
    run("template", t / "a2.xlsx")
    check("same call, same bytes", a.read_bytes() == (t / "a2.xlsx").read_bytes())
    names = [s.name for s in sb.book.read_file(a)[0]]
    check("sheets", names == ["00-Guide", "01-Screens", "02-Components", "03-UI-States", "04-API-Errors", "05-Edge-Cases", "06-Data-Loading", "07-Recovery", "08-Figma-Coverage", "09-Test-Cases", "10-Summary"], names)
    for f in (a, e):
        z = zipfile.ZipFile(f)
        held = len(ET.fromstring(z.read("xl/styles.xml")).find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}cellXfs"))
        used = {int(n) for x in z.namelist() if x.startswith("xl/worksheets/sheet") for n in re.findall(r'<c [^>]*?s="(\d+)"', z.read(x).decode())}
        check("every style in use is in the file", max(used) < held, (max(used), held))
        check("no macro, no link to another file", not [x for x in z.namelist() if "vba" in x.lower() or "externalLink" in x])
        for x in z.namelist():
            ET.fromstring(z.read(x))
        s = z.read("xl/worksheets/sheet11.xml").decode()
        check("formulas are there", s.count("<f>") > 400 and "#REF" not in s and "[" not in "".join(re.findall("<f>(.*?)</f>", s)), s.count("<f>"))
        work = [z.read("xl/worksheets/sheet%d.xml" % i).decode() for i in range(2, 11)]
        check("frozen, filtered", all('state="frozen"' in x and "<autoFilter" in x for x in work))
        check("lists and colours", all(work[i].count("<dataValidation ") >= 4 and "<conditionalFormatting" in work[i] for i in (2, 3, 4, 5)))
    check("version in the guide", "Schema version 1" in " ".join(sb.book.read_file(a)[0][0].cells.values()))
    code, out = run("check", e)
    check("example has no gaps", code == 0 and " 0 points" in out, out)
    code, out = run("summary", e, "--json", t / "s.json")
    check("summary of the example", code == 1 and out.startswith(sb.VERDICTS[1]) and "Listed 10, applicable 9" in out and "variant is lacking: CMP-02: focus, busy" in out and "requirement without a state: REQ-02" in out, out)
    check("empty one", run("summary", a)[1].startswith(sb.VERDICTS[0]))
    # rows are added, the rest stays
    before, job = e.read_bytes(), t / "j.json"
    new = {"State ID": "ST-05", "Screen ID": "SCR-02", "Severity": "Major", "Coverage status": "Missing", "State": "No connection", "Category": "Offline", "Platform": "iOS"}
    job.write_text(json.dumps({"changes": [{"file": "e.xlsx", "sheet": "03-UI-States", "add": True, "set": new}, {"file": "e.xlsx", "sheet": "03-UI-States", "find": {"State ID": "ST-02"}, "set": {"Coverage status": "Present"}}]}), encoding="utf-8")
    check("shown only", "0 written" in run("apply", job)[1] and e.read_bytes() == before)
    code, out = run("apply", job, "--mode", "WRITE_DRAFTS", "--copy", t / "n.xlsx")
    check("written into a copy", code == 0 and e.read_bytes() == before, out)
    code, out = run("summary", t / "n.xlsx")
    check("counted again", "Listed 11, applicable 10: Present 4, Partial 1, Missing 3" in out, out)
    s = zipfile.ZipFile(t / "n.xlsx").read("xl/worksheets/sheet11.xml").decode()
    stored = dict(re.findall(r'<c r="(B\d+)"[^>]*><f>.*?</f><v>(.*?)</v></c>', s))
    check("stored numbers are new", stored.get("B7") == "11" and stored.get("B9") == "4" and stored.get("B11") == "3" and stored.get("B17") == "0.4", stored)
    check("formulas stay", s.count("<f>") == zipfile.ZipFile(e).read("xl/worksheets/sheet11.xml").decode().count("<f>"))
    # a list of somebody else
    (t / "mine.csv").write_text("Mã,Màn hình,Trạng thái giao diện,Mức độ,Trạng thái,Của Lan\nA1,Giỏ hàng,Mất mạng,Critical,Missing,x\nA2,Giỏ hàng,Đang tải,Minor,Present,y\n", encoding="utf-8")
    code, out = run("summary", t / "mine.csv")
    check("own list", code == 1 and out.count("Giỏ hàng") >= 1 and sb.VERDICTS[1] in out and "Listed 2" in out, out)
    # called missing although nobody could read the place
    job.write_text(json.dumps({"changes": [{"file": "e.xlsx", "sheet": "03-UI-States", "find": {"State ID": "ST-04"}, "set": {"Coverage status": "Missing"}}]}), encoding="utf-8")
    run("apply", job, "--mode", "WRITE_DRAFTS", "--copy", t / "m.xlsx")
    check("not read is not missing", "called missing, but the place was not read: ST-04" in run("summary", t / "m.xlsx")[1])
    if "--office" in sys.argv:
        office = shutil.which("soffice") or shutil.which("libreoffice")
        if not office:
            print("LibreOffice is not here: formulas NOT calculated")
        else:
            z = zipfile.ZipFile(t / "n.xlsx")
            with zipfile.ZipFile(t / "bare" / "n.xlsx" if (t / "bare").mkdir() is None else "", "w") as b:       # without any stored result, so that it has to calculate
                for i in z.infolist():
                    b.writestr(i, re.sub(rb"</f><v>.*?</v>", b"</f>", z.read(i.filename)))
            subprocess.run([office, "--headless", "--convert-to", "ods", "--outdir", str(t / "o"), str(t / "bare/n.xlsx")], capture_output=True, timeout=180)
            subprocess.run([office, "--headless", "--convert-to", "xlsx", "--outdir", str(t / "o"), str(t / "o/n.ods")], capture_output=True, timeout=180)
            sheet = next(x for x in sb.book.read_file(t / "o/n.xlsx")[0] if x.name == "10-Summary")
            got = {v: sheet.cells.get((r, 2), "") for (r, c), v in sheet.cells.items() if c == 1}
            rows = [r for r in sb.tb.load(t / "n.xlsx")[0] if r["_kind"] in sb.CASES]
            m = sb.count(rows)
            for w in ("Listed", "Applicable", "Present", "Partial", "Missing", "Not checked"):
                check("LibreOffice: " + w, got.get(w) == str(m[w]), (got.get(w), m[w]))
            check("LibreOffice: verdict", got.get("Verdict") == sb.verdict(rows), got.get("Verdict"))
            check("LibreOffice: by category, screen", got.get("Offline") == "1" and got.get("SCR-02") == "5", (got.get("Offline"), got.get("SCR-02")))
            check("LibreOffice: designed", abs(float(got.get("Designed", "0").strip("%") or 0) / (100 if "%" in got.get("Designed", "") else 1) - m["Designed"]) < 0.006, got.get("Designed"))
            print("formulas calculated by LibreOffice")

print("ALL PASSED" if not bad else "FAILED: " + " | ".join(bad))
sys.exit(1 if bad else 0)
