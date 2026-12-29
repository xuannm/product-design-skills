#!/usr/bin/env python3
"""Tests of qa_book.py.  Run: python test_qa_book.py"""
import contextlib, copy, io, pathlib, re, sys, tempfile, zipfile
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
r = s([case(1)], [bug(1), bug(2, Root="D-1"), bug(3, Root="D-1"), bug(4, Root="D-9")]); check("one cause once", r["open"] == 1 and r["roots"]["D-1"] == 2 and any("D-9" in w for w in r["to_put_right"]), r)
r = s([case(1)], [bug(1, t="Closed")]); check("closed by word", any("without a passed retest" in w for w in r["to_put_right"]) and r["recommendation"] != "Ready for acceptance", r)
r = s([case(1)], [bug(1, t="Accepted exception", Notes="EX-1")]); check("exception without approval", r["to_put_right"], r)
r = s([case(1)], [bug(1, t="Accepted exception", Notes="EX-1")], exceptions=[{"Exception ID": "EX-1", "Approved by": "Invented"}]); check("exception with approval", r["recommendation"] == "Ready for acceptance", r)
r = s([case(1), case(2, "Failed", Defects="D-1")], [bug(1)], weights=[{"Area": AREA, "Weight": "100", "Gate": "has to hold"}]); check("gate", r["recommendation"] == "Not ready" and "gate" in r["why"][0], r)
r = s([case(1)], [bug(1, Kind="Improvement"), bug(2, Kind="Design question")]); check("wishes are no defects", r["open"] == 0 and r["questions"] == 1, r)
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
print("FAILED:\n" + "\n".join(bad) if bad else "ALL PASSED")
sys.exit(1 if bad else 0)
