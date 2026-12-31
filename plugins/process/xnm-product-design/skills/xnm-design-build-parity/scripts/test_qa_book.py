#!/usr/bin/env python3
"""Tests of qa_book.py.  Run: python test_qa_book.py"""
import contextlib, copy, csv, io, pathlib, re, shutil, subprocess, sys, tempfile, zipfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import qa_book as q

bad = []


def check(name, ok, seen=""):
    bad.extend([] if ok else ["%s: %s" % (name, seen)])


AREA = q.AREAS[0]
case = lambda i, r="Passed", **k: dict({"Case ID": "T-%d" % i, "Screen": "A", "Area": AREA, "Result": r, "Evidence": "p.png"}, **k)
bug = lambda i, s="S2", t="New", **k: dict({"Defect ID": "D-%d" % i, "Kind": "Defect", "Area": AREA, "Severity": s, "Status": t}, **k)
BASE = [{"Entry": "Design", "Value": "v1"}, {"Entry": "Build", "Value": "b1"}]
book = lambda cases, defects=(), base=BASE, **k: dict({x: [] for x in q.tb.KIND}, baseline=base, matrix=cases, defects=list(defects), **k)
s = lambda *a, **k: q.summary(book(*a, **k))
r = s([case(1), case(2)]); check("ready", r["recommendation"] == "Ready for acceptance", r)
r = s([case(1), case(2, "Not tested")] + [case(i) for i in range(3, 12)]); check("one not tested", r["recommendation"] == "Conditionally ready" and r["result"]["not tested"] == 1, r)
r = s([case(1), case(2, "Not tested"), case(3, "Blocked")]); check("too little tested", r["recommendation"] == "Insufficient evidence" and r["share_tested"] == 33, r)
r = s([case(1), case(2, "Not applicable")]); check("not applicable is left out", r["share_tested"] == 100 and r["cases"] == 1, r)
r = s([case(i) for i in range(1, 40)], [bug(1, "S0")]); check("points do not outweigh S0", r["recommendation"] == "Not ready" and r["points_of_what_was_tested"] == 100, r)
r = s([], [bug(1, "S1")]); check("S1 without cases is still not ready", r["recommendation"] == "Not ready", r)
r = s([case(1)], [bug(1, "S1")], base=BASE + [{"Entry": "Open S1 allowed", "Value": "1"}]); check("allowed S1", r["recommendation"] == "Conditionally ready", r)
r = s([case(1)], base=[]); check("no baseline", r["recommendation"] == "Insufficient evidence" and "design" in r["why"][0], r)
r = s([]); check("empty", r["recommendation"] == "Insufficient evidence" and r["points_of_what_was_tested"] is None, r)
r = s([case(1)], [bug(1), bug(2, Root="D-1"), bug(3, Root="D-1"), bug(4, Root="D-9")]); check("one cause once, a wrong root by itself", r["open"] == 2 and r["roots"]["D-1"] == 2 and any("D-9" in w for w in r["to_put_right"]), r)
r = s([case(1)], [bug(1, t="Closed")]); check("closed by word", any("without a passed retest" in w for w in r["to_put_right"]) and r["recommendation"] != "Ready for acceptance", r)
r = s([case(1)], [bug(1, t="Accepted exception", Notes="EX-1")]); check("exception without approval", r["to_put_right"], r)
r = s([case(1)], [bug(1, t="Accepted exception", Notes="EX-1")], exceptions=[{"Exception ID": "EX-1", "Approved by": "Invented"}]); check("exception with approval", r["recommendation"] == "Ready for acceptance", r)
r = s([case(1), case(2, "Failed", Defects="D-1")], [bug(1)], weights=[{"Area": AREA, "Weight": "100", "Gate": "has to hold"}]); check("gate", r["recommendation"] == "Not ready" and "gate" in r["why"][0], r)
r = s([case(1)], [bug(1, Kind="Improvement"), bug(2, Kind="Design question")]); check("wishes are no defects", r["open"] == 0 and r["questions"] == 1, r)
for name, rows, count, fault in (("S0 is a place of an open S3", [bug(1, "S3"), bug(2, "S0", Root="D-1")], 1, ""), ("S0 is a place of a closed cause", [bug(1, "S3", "Closed", **{"Retest result": "Passed", "Retest evidence": "x", "Fixed in build": "b"}), bug(2, "S0", Root="D-1")], 1, ""),
                                 ("S0 is a place of an open S0", [bug(1, "S0"), bug(2, "S0", Root="d-1")], 1, ""), ("S0 names itself", [bug(1, "S0", Root="D-1")], 1, "the defect itself"), ("S0 names nothing there", [bug(1, "S0", Root="D-9")], 1, "not in the list"),
                                 ("two S0 in a circle", [bug(1, "S0", Root="D-2"), bug(2, "S0", Root="D-1")], 2, "round in a circle"), ("S0 leads into a circle", [bug(1, "S0", Root="D-2"), bug(2, "S3", Root="D-3"), bug(3, "S3", Root="D-2")], 1, "round in a circle"),
                                 ("S0 in a chain", [bug(1, "S0", Root="D-2"), bug(2, "S0", Root="D-3"), bug(3, "S3")], 2, "name the cause"), ("S0 called a wish", [bug(1, "S0", Kind="Improvement")], 1, ""), ("S0 with a kind of one's own", [bug(1, "S0", Kind="Bug")], 1, "")):
    r = s([case(1)], rows); check(name, r["recommendation"] == "Not ready" and r["open_by_severity"].get("S0") == count and (any("D-1" in w and fault in w for w in r["to_put_right"]) if fault else not r["to_put_right"]), r)
r = s([case(1)], [bug(1, "S3"), bug(2, "S1", Root="D-1")]); check("S1 behind a milder cause", r["recommendation"] == "Not ready", r)
r = s([case(1)], base=BASE + [{"Entry": q.NEED, "Value": "most"}]); check("a number nobody can read", r["recommendation"] == "Conditionally ready" and "most" in r["to_put_right"][0], r)
OK = {"Retest result": "Passed", "Retest evidence": "x.png", "Fixed in build": "b2"}
d = q.retest(book([], [bug(1), bug(2), bug(3, t="Closed", **OK), bug(4), bug(5)]), book([], [bug(1, t="Verified", **OK), bug(2, t="Closed"), bug(3, t="Reopened"), bug(4), bug(6)]))
check("retest", d == {"resolved": ["D-1"], "still open": ["D-4"], "reopened": ["D-3"], "new": ["D-6"], "gone from the list": ["D-5"], "closed without evidence": ["D-2"]}, d)
with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    t = pathlib.Path(t)
    for n, more in (("a.xlsx", []), ("b.xlsx", ["--example"])):
        check("written", q.main(["template", str(t / n)] + more) == 0)
        z = zipfile.ZipFile(t / n)
        names = re.findall(r'<sheet name="([^"]+)"', z.read("xl/workbook.xml").decode())
        check("summary stands second", names[1] == "01-Summary" and names[0] == "00-Guide", names)
        f = [x for k in z.namelist() if "worksheets" in k for x in re.findall(r"<f>(.*?)</f>", z.read(k).decode())]
        check("formulas", len(f) == 20 + 3 * len(q.AREAS) - 0 or len(f) > 30, len(f))
        check("formulas name sheets that are there", {m for x in f for m in re.findall(r"'([^']+)'!", x)} <= set(names), f[:2])
    check("not overwritten", q.main(["template", str(t / "a.xlsx")]) == 2)
    check("empty book", q.main(["summary", str(t / "a.xlsx")]) == 3)
    check("example", q.main(["summary", str(t / "b.xlsx")]) == 1)
    check("no book", q.main(["summary", str(t / "c.xlsx")]) == 2)


# ---- the same recommendation from the formulas of 01-Summary and from summary()
def write(path, rows):
    """The workbook of the script with these rows in it"""
    before = [s["example"] for s in q.tb.DEF["sheets"]]
    try:
        for s_ in q.tb.DEF["sheets"]:
            s_["example"] = [[str(r.get(c[0], "")) for c in q.tb.KIND[s_["kind"]]] for r in rows[s_["kind"]]]
        q.template(path, True)
    finally:
        for s_, x in zip(q.tb.DEF["sheets"], before):
            s_["example"] = x


def counted(folder, office):
    """{file: {label: value}} of 01-Summary, after LibreOffice has counted it"""
    files = sorted(folder.glob("*.xlsx"))
    subprocess.run([office, "-env:UserInstallation=" + (folder / "profile").as_uri(), "--headless", "--convert-to", "csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,2", "--outdir", str(folder / "csv"), *map(str, files)], check=True, capture_output=True, timeout=600)
    return {f.stem: {r[0]: r[1] for r in csv.reader(next((folder / "csv").glob(f.stem + "*.csv")).open(encoding="utf-8")) if len(r) > 1} for f in files}


SHARE = lambda v: BASE + [{"Entry": q.NEED, "Value": v}]
ALLOW = lambda v: BASE + [{"Entry": q.S1, "Value": v}]
EX = [{"Exception ID": "EX-1", "Approved by": "Invented"}, {"Exception ID": "EX-2", "Approved by": ""}]
GATE = [{"Area": AREA, "Weight": "100", "Gate": "has to hold"}]
PAIRS = {"ready": book([case(1), case(2)]), "empty": book([], base=[]), "no design": book([case(1)], base=BASE[1:]), "no build": book([case(1)], base=BASE[:1]), "no baseline": book([case(1)], base=[]),
         "an empty build": book([case(1)], base=BASE[:1] + [{"Entry": "Build", "Value": ""}]), "S0": book([case(1)], [bug(1, "S0")]), "S0 in an S3 group": book([case(1)], [bug(1, "S3"), bug(2, "S0", Root="D-1")]),
         "S0 names itself": book([case(1)], [bug(1, "S0", Root="D-1")]), "S0 in a circle": book([case(1)], [bug(1, "S0", Root="D-2"), bug(2, "S0", Root="D-1")]), "S0 with a missing root": book([case(1)], [bug(1, "S0", Root="D-9")]),
         "S0 in a chain": book([case(1)], [bug(1, "S0", Root="D-2"), bug(2, "S3", Root="D-3"), bug(3, "S3")]), "S0 behind a closed cause": book([case(1)], [bug(1, "S3", "Closed", **OK), bug(2, "S0", Root="D-1")]), "S0 as a wish": book([case(1)], [bug(1, "S0", Kind="Improvement")]),
         "S0 under S0": book([case(1)], [bug(1, "S0"), bug(2, "S0", Root="D-1")]), "S1 allowed": book([case(1)], [bug(1, "S1")], base=ALLOW("1")), "S1 not allowed": book([case(1)], [bug(1, "S1"), bug(2, "S1")], base=ALLOW("1")),
         "allowed in words": book([case(1)], [bug(1, "S1")], base=ALLOW("one")), "allowed as a date": book([case(1)], [bug(1, "S1")], base=ALLOW("1/2")), "closed without a retest": book([case(1)], [bug(1, t="Closed")]), "retest failed": book([case(1)], [bug(1, t="Verified", **dict(OK, **{"Retest result": "Failed"}))]),
         "retest without evidence": book([case(1)], [bug(1, t="Verified", **dict(OK, **{"Retest evidence": ""}))]), "retest without a build": book([case(1)], [bug(1, t="Verified", **dict(OK, **{"Fixed in build": ""}))]), "retest is there": book([case(1)], [bug(1, t="Verified", **OK)]),
         "gate failed": book([case(1), case(2, "Failed", Defects="D-1")], [bug(1, t="Closed", **OK)], weights=GATE), "gate holds": book([case(1)], weights=GATE), "exception approved": book([case(1)], [bug(1, t="Accepted exception", Notes="see EX-1")], exceptions=EX),
         "exception not approved": book([case(1)], [bug(1, t="Accepted exception", Notes="see EX-2")], exceptions=EX), "exception not named": book([case(1)], [bug(1, t="Accepted exception")], exceptions=EX),
         "passed without evidence": book([case(1, Evidence="")]), "failed without a defect": book([case(1), case(2, "Failed")]), "too little": book([case(1), case(2, "Not tested")]), "share as 50 %": book([case(1), case(2, "Not tested")], base=SHARE("50 %")), "share as 0.5": book([case(1), case(2, "Not tested")], base=SHARE("0.5")),
         "share empty": book([case(1), case(2, "Not tested")], base=SHARE("")), "share in words": book([case(1)], base=SHARE("most")), "half a per cent": book([case(i, "Passed" if i < 64 else "Blocked") for i in range(1, 81)], base=SHARE("79")), "no result": book([case(i) for i in range(1, 10)] + [case(10, "")]), "a result of one's own": book([case(i) for i in range(1, 10)] + [case(10, "OK")]),
         "no severity": book([case(1)], [bug(1, "")]), "no status": book([case(1)], [bug(1, t="")]), "danger not decided": book([case(1)], base=BASE + [{"Entry": q.DANGER, "Value": "1"}]), "danger beside S0": book([case(1)], [bug(1, "S0")], base=BASE + [{"Entry": q.DANGER, "Value": "1"}]), "main failed": book([case(1)], base=BASE + [{"Entry": q.MUST_FAILED, "Value": "1"}]), "main not tested": book([case(1)], base=BASE + [{"Entry": q.MUST_OPEN, "Value": "2"}]),
         "not covered": book([case(1)], base=BASE + [{"Entry": q.UNCOVERED, "Value": "3"}]), "a count in words": book([case(1)], base=BASE + [{"Entry": q.DANGER, "Value": "some"}]), "wish": book([case(1)], [bug(1, Kind="Design question")]), "not applicable": book([case(1), case(2, "Not applicable")])}
office = shutil.which("soffice") or shutil.which("libreoffice")
if office:
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        for i, x in enumerate(PAIRS.values()):
            write(t / ("p%03d.xlsx" % i), x)
        excel = counted(t, office)
        for i, (name, x) in enumerate(PAIRS.items()):
            sheet, r = excel["p%03d" % i], q.summary(q.rows_of(t / ("p%03d.xlsx" % i)))
            seen = [sheet["Recommendation"], sheet["Open, all"], sheet["To put right, all"], sheet["Open S0"], sheet["Cases that apply"]]
            check("workbook and script, " + name, seen == [r["recommendation"]] + [str(n) for n in (r["open"], len(r["to_put_right"]), r["open_by_severity"].get("S0", 0), r["cases"])], (seen, r["recommendation"], r["why"], r["to_put_right"]))
else:
    print("SKIPPED: %d comparisons of the formulas with the script need LibreOffice, which is not here" % len(PAIRS))
print("FAILED:\n" + "\n".join(bad) if bad else "ALL PASSED")
sys.exit(1 if bad else 0)
