#!/usr/bin/env python3
"""Tests of tech_book.py with the sheets of tech_sheets.json. Run: python test_tech_book.py"""
import contextlib, csv, io, json, pathlib, re, sys, tempfile, zipfile
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tech_book as tb

bad = []


def check(name, ok, detail=""):
    if not ok:
        bad.append("%s %s" % (name, str(detail)[:500]))


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = tb.main([str(a) for a in args])
    return code, out.getvalue()


def cells(path):
    return {(s.name, k): v for s in tb.book.read_file(path)[0] for k, v in s.cells.items()}


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    a, e = t / "a.xlsx", t / "e.xlsx"
    check("templates", run("template", a)[0] == 0 and run("template", e, "--example")[0] == 0)
    check("not overwritten", run("template", a)[0] == 2)
    for f, twin in ((a, "a2.xlsx"), (e, "e2.xlsx")):
        run("template", t / twin, *(["--example"] if f == e else []))
        check("same call, same bytes", f.read_bytes() == (t / twin).read_bytes())
        z = zipfile.ZipFile(f)
        check("no macro, no link to another file", not [n for n in z.namelist() if "vba" in n.lower() or "externalLink" in n])
        for n in z.namelist():
            ET.fromstring(z.read(n))
        sheets = [z.read("xl/worksheets/sheet%d.xml" % i).decode() for i in range(2, len(tb.SHEETS) + 2)]
        check("frozen headings and filters", all('state="frozen"' in s and "<autoFilter" in s for s in sheets))
        check("lists", sum("<dataValidation " in s for s in sheets) >= 5)
        check("colours for states", sum("<conditionalFormatting" in s for s in sheets) >= 4)
        check("nothing merged", not any("<mergeCell" in s for s in sheets))
        order = lambda s: [m.start() for m in (re.search(x, s) for x in ("<sheetData", "<autoFilter", "<conditionalFormatting", "<dataValidations")) if m]
        check("parts in the order Excel wants", all(order(s) == sorted(order(s)) for s in sheets))
    names = [s.name for s in tb.book.read_file(a)[0]]
    check("sheets", names == ["00-Guide"] + [s for s, _, _ in tb.SHEETS], names)
    guide = " ".join(tb.book.read_file(a)[0][0].cells.values())
    check("version of the form in the guide", "Schema version %s" % tb.SCHEMA in guide)
    check("the empty one is empty", all(r == 1 for (s, (r, c)), v in cells(a).items() if s != "00-Guide"))
    check("every column is explained", all(c[0] in guide and c is not None for _, _, cols in tb.SHEETS for c in cols))
    code, out = run("check", a)
    check("empty workbook is no error", code == 0 and "0 entries" in out, out)
    code, out = run("check", e)
    check("example: only open questions", code == 1 and all(l.startswith(("open", "read")) or " entries in " in l for l in out.strip().split("\n")), out)
    # hard limits are never left out in silence
    rows, _, _ = tb.load(e)
    K, F = tb.CLASS_KIND, tb.CLASS_FIELD
    profiles = [r[tb.PROFILE] for r in rows if r["_kind"] == tb.PROFILE_KIND]
    for p in dict.fromkeys(profiles):
        code, out = run("brief", e, "--profile", p, "--about", "zzqx")
        for r in rows:
            if r["_kind"] == K and r.get(F) == "Hard":
                scope = tb.book.plain(r.get(tb.SCOPE.get(K, ""), ""))
                foreign = any(tb.book.plain(q) in scope for q in profiles if q != p) and tb.book.plain(p) not in scope
                check("hard limit %s for %s" % (r[tb.KEY[K]], p), (r[tb.KEY[K]] in out) != foreign, out)
    check("a profile that is not there", run("brief", e, "--profile", "Nowhere at all")[0] == 2)
    code, out = run("brief", e)
    check("brief of everything", code == 0 and "Cannot be crossed" in out and "Nobody knows" in out, out)
    # what changed
    old = json.loads((HERE / "tech_sheets.json").read_text(encoding="utf-8"))
    sheet = next(s for s in old["sheets"] if s["kind"] == K)
    ident, words = sheet["example"][0][0], tb.SAYS[K]
    job = t / "job.json"

    def change(file, **c):
        job.write_text(json.dumps({"changes": [dict({"file": file, "sheet": sheet["sheet"]}, **c)]}, ensure_ascii=False), encoding="utf-8")
    before = e.read_bytes()
    change("e.xlsx", find={tb.KEY[K]: ident}, set={words: "Something else"})
    code, out = run("apply", job)
    check("shown, not written", e.read_bytes() == before and "0 written" in out, out)
    code, out = run("apply", job, "--mode", "WRITE_DRAFTS")
    confirmed = tb.settled({"Verification status": dict(zip([c["name"] for c in sheet["columns"]], sheet["example"][0])).get("Verification status", "")}, K)
    check("what somebody confirmed needs a name", confirmed and code == 1 and e.read_bytes() == before, out)
    code, out = run("apply", job, "--mode", "APPLY_AUTHORIZED_CHANGES", "--approved-by", "Invented Person", "--copy", t / "new.xlsx")
    check("into a copy, the file stays", code == 0 and e.read_bytes() == before, out)
    x, y = cells(e), cells(t / "new.xlsx")
    check("one cell differs, no other", len({k for k in set(x) | set(y) if x.get(k) != y.get(k)}) == 1)
    z1, z2 = zipfile.ZipFile(e), zipfile.ZipFile(t / "new.xlsx")
    same = [n for n in z1.namelist() if z1.read(n) == z2.read(n)]
    check("other parts byte for byte", len(same) >= len(z1.namelist()) - 1, set(z1.namelist()) - set(same))
    change("e.xlsx", add=True, set={tb.KEY[K]: "NEW-99", words: "=1+1 is text", "Verification status": "Engineering approved"})
    check("nobody confirms by accident", run("apply", job, "--mode", "WRITE_DRAFTS")[0] == 1 and e.read_bytes() == before)
    with open(t / "design.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([["Screen", "Rests on"], ["Page one", ident], ["Page two", "nothing"]])
    code, out = run("compare", e, t / "new.xlsx", "--design", t / "design.csv")
    check("compare", "changed" in out and "affected  design Page one" in out and "Page two" not in out and "1 changes" in out, out)
    check("no inventory, no claim", "nothing can be said about screens" in run("compare", e, t / "new.xlsx")[1])
    # a workbook of somebody else, with a secret, a double and a hard limit nobody backed
    cols = {c["name"]: c for c in sheet["columns"]}
    with open(t / "Limits.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([["Our limits", "", "", ""], ["No", words, F, "Colour of Lan"], ["L1", "No more than one", "Hard", "red"], ["L1", "password: hunter2222", "Soft", ""]])
    code, out = run("look", t / "Limits.csv")
    check("own headings", "is taken for %s" % tb.KEY[K] in out and "Colour of Lan" in out and "row 2" in out, out)
    code, out = run("check", t / "Limits.csv")
    check("faults", code == 1 and all(w in out for w in ("ID used twice", "hard, but not backed", "secret")) and "hunter2222" not in out, out)

print("ALL PASSED" if not bad else "FAILED: " + " | ".join(bad))
sys.exit(1 if bad else 0)
