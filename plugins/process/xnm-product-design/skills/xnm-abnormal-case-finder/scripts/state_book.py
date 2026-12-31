#!/usr/bin/env python3
"""Make, count, check and carefully change a workbook that follows which states of a design exist. Standard library only, no network.

  python state_book.py template Design-State-Coverage.xlsx [--example]     an empty workbook, or one with an invented project
  python state_book.py summary file.xlsx [--json s.json] [--map map.json]  counts, how far looked at, how far designed, verdict, breaks in the chain
  python state_book.py look | check | compare | apply ...                  as in tech_book.py beside this file, with the sheets of state_sheets.json

Works with a workbook or CSV of your own. Nothing that was not looked at counts as designed. Exit code: 0 nothing open, 1 something is open, 2 wrong call or unreadable file.
"""
import argparse, collections, html, io, json, pathlib, re, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tech_book as tb

book, CASES = tb.book, ("states", "errors", "edge", "loading")
STATUS = next(c["words"] for s in tb.DEF["sheets"] if s["kind"] == "states" for c in s["columns"] if c["name"] == "Coverage status")
PRESENT, PARTIAL, MISSING, NOT, UNSEEN, BLOCKED = STATUS
NONE = "No known status"
ROWS, SCREENS = 2000, 40
VERDICTS = ("Nothing is listed yet", "Not ready: a critical state is missing or incomplete", "Cannot be judged: a critical state was not looked at", "Open points are left", "All that is listed is designed")


def count(rows):
    """Numbers of a set of cases. Whatever has no known status counts as not looked at."""
    n = collections.Counter(tb.one_of(r.get("Coverage status", ""), STATUS) or NONE for r in rows)
    out = {"Listed": len(rows), "Applicable": len(rows) - n[NOT], **{s: n[s] for s in STATUS + [NONE]}}
    out["Looked at"] = (n[PRESENT] + n[PARTIAL] + n[MISSING] + n[NOT]) / len(rows) if rows else None
    out["Designed"] = n[PRESENT] / out["Applicable"] if out["Applicable"] else None
    return out


def verdict(rows):
    """The critical ones decide; no share can cover them."""
    n, c = count(rows), count([r for r in rows if book.plain(r.get("Severity", "")) in ("critical", "c", "nghiem trong", "kritisch", "blocker")])
    if not rows:
        return VERDICTS[0]
    if c[MISSING] + c[PARTIAL]:
        return VERDICTS[1]
    if c[UNSEEN] + c[BLOCKED] + c[NONE]:
        return VERDICTS[2]
    return VERDICTS[4] if n[PRESENT] == n["Applicable"] else VERDICTS[3]


def chain(rows):
    """Where requirement, state, way on, drawing and test do not hang together."""
    of, out = collections.defaultdict(list), []
    for r in rows:
        of[r["_kind"]].append(r)
    cases = [r for k in CASES for r in of[k]]
    name = lambda r: r.get(tb.KEY[r["_kind"]] or "") or r.get(tb.SAYS[r["_kind"]]) or r["_at"]
    refs = lambda r, f: set(tb.split(r.get(f, "")))
    st = lambda r: tb.one_of(r.get("Coverage status", ""), STATUS)
    used = {i for r in cases for i in refs(r, "Screen ID")}
    out += [("screen without a state", name(r)) for r in of["screens"] if of["screens"] and r.get("Screen ID") not in used]
    needed, met = {i for r in of["screens"] for i in refs(r, "Requirement")}, {i for r in cases for i in refs(r, "Requirement")}
    out += [("requirement without a state", i) for i in sorted(needed - met)]
    out += [("no way on", name(r)) for r in cases if r["_kind"] in ("states", "errors", "edge") and st(r) not in (NOT, None) and not r.get("Recovery") and (r["_kind"] == "errors" or tb.one_of(r.get("Severity", ""), ["Critical"]) and r["_kind"] == "states")]
    tested = {i for r in of["tests"] for i in refs(r, "Case IDs")}
    out += [("critical, without a test", name(r)) for r in cases if tb.one_of(r.get("Severity", ""), ["Critical"]) and st(r) != NOT and not r.get("Test case") and name(r) not in tested]
    for r in of["components"]:
        lack = [v for v in tb.split(r.get("Expected variants", "")) if book.plain(v) not in {book.plain(x) for x in tb.split(r.get("Existing variants", ""))}] if r.get("Existing variants") else []
        if lack:
            out.append(("variant is lacking", "%s: %s" % (name(r), ", ".join(lack))))
    unread = {i for r in of["figma"] if tb.one_of(r.get("Read as", ""), ["Could not be opened"]) for i in refs(r, "Screen ID")}
    read = {i for r in of["figma"] if not tb.one_of(r.get("Read as", ""), ["Could not be opened"]) for i in refs(r, "Screen ID")}
    out += [("called missing, but the place was not read", name(r)) for r in cases if st(r) == MISSING and refs(r, "Screen ID") & (unread - read)]
    return out


def groups(rows, field):
    held = collections.OrderedDict()
    for r in rows:
        held.setdefault(r.get(field) or "(not said)", []).append(r)
    return held


# ---------------------------------------------------------------- the sheet that counts

def summary_sheet(rows, screens):
    """[(row of cells)]; a cell is text, or (formula, value). The values are what a program shows before it calculates."""
    at = {s: [c[0] for c in cols] for s, k, cols in tb.SHEETS if k in CASES}
    place = {"Listed": "A"}
    for f in ("Screen ID", "Category", "Platform", "Severity", "Coverage status"):
        place[f] = {book.col_letters(cols.index(f) + 1) for cols in at.values()}
        assert len(place[f]) == 1, f
        place[f] = place[f].pop()
    area = lambda s, f: "'%s'!$%s$2:$%s$%d" % (s, place[f], place[f], ROWS)
    total = "+".join("COUNTA(%s)" % area(s, "Listed") for s in at)

    def times(**want):
        return "+".join("COUNTIFS(%s)" % ",".join("%s,%s" % (area(s, f), w) for f, w in want.items()) for s in at)
    q = lambda s: '"%s"' % s
    status = lambda w, more={}: times(**{**more, "Coverage status": q(w)})
    share = lambda a, b: "IF(%s=0,\"\",%s/%s)" % (b, a, b)
    n = count(rows)
    crit = [r for r in rows if r.get("Severity") == "Critical"]
    k = count(crit)
    val = lambda v: "" if v is None else v
    out = [["State coverage: summary"], ["Counts the rows of 03, 04, 05 and 06. Formulas; do not type here."], [""], ["Verdict", None], [""], ["All cases", "Number", "How it is counted"]]
    r0 = len(out) + 1
    lines = [("Listed", (total, n["Listed"]), "Rows with an ID"), ("Applicable", ("B%d-B%d" % (r0, r0 + 5), n["Applicable"]), "Listed without Not applicable")]
    lines += [(s, (status(s), n[s]), t) for s, t in zip(STATUS, ("Seen, complete", "Seen, something is lacking; not counted as designed", "The place was read, it is not there", "Cannot happen here", "Nobody has looked", "Waits for an answer"))]
    lines += [(NONE, ("B%d-SUM(B%d:B%d)" % (r0, r0 + 2, r0 + 7), n[NONE]), "Empty or a word of your own; treated as not looked at")]
    lines += [("Looked at", (share("SUM(B%d:B%d)" % (r0 + 2, r0 + 5), "B%d" % r0), val(n["Looked at"])), "(Present + Partial + Missing + Not applicable) / Listed: how far the review is"),
              ("Designed", (share("B%d" % (r0 + 2), "B%d" % (r0 + 1)), val(n["Designed"])), "Present / Applicable, with everything unseen in the denominator")]
    # Present, Partial, Missing, Not applicable stand in r0+2 to r0+5
    out += [list(x) for x in lines] + [[""], ["Critical cases", "Number", ""]]
    c0 = len(out) + 1
    sev = {"Severity": q("Critical")}
    crit_all = times(**sev)
    out += [["Critical, applicable", ("%s-(%s)" % (crit_all, status(NOT, sev)), k["Applicable"]), ""], ["Critical, missing", (status(MISSING, sev), k[MISSING]), "Any of these: not ready"], ["Critical, partial", (status(PARTIAL, sev), k[PARTIAL]), "Any of these: not ready"],
            ["Critical, not looked at or blocked", ("B%d-B%d-B%d-(%s)" % (c0, c0 + 1, c0 + 2, status(PRESENT, sev)), k["Applicable"] - k[MISSING] - k[PARTIAL] - k[PRESENT]), "Any of these: cannot be judged"]]
    out[3][1] = ('IF(B%d=0,"%s",IF(B%d+B%d>0,"%s",IF(B%d>0,"%s",IF(B%d=B%d,"%s","%s"))))' % (r0, VERDICTS[0], c0 + 1, c0 + 2, VERDICTS[1], c0 + 3, VERDICTS[2], r0 + 2, r0 + 1, VERDICTS[4], VERDICTS[3]), verdict(rows))
    head = ["Listed", PRESENT, PARTIAL, MISSING, NOT, "Not looked at, blocked, no status", "Designed"]

    def block(title, field, names, note):
        out.extend([[""], [title] + head + [note]])
        for label, crit_, held in names:
            i, more = len(out) + 1, {field: crit_}
            m = count(held)
            g = lambda f: f if not label[0] else 'IF($A%d="","",%s)' % (i, f)
            empty = bool(label[0]) and not label[1]
            v = lambda x: "" if empty or x is None else x
            first = (label[0], label[1]) if label[0] else label[1]
            out.append([first, (g(times(**more)), v(m["Listed"]))] + [(g(status(s, more)), v(m[s])) for s in (PRESENT, PARTIAL, MISSING, NOT)] +
                       [(g("B%d-SUM(C%d:F%d)" % (i, i, i)), v(m[UNSEEN] + m[BLOCKED] + m[NONE])), (g(share("C%d" % i, "(B%d-F%d)" % (i, i))), v(m["Designed"]))])
    words = lambda f: next(c["words"] for s in tb.DEF["sheets"] if s["kind"] == "states" for c in s["columns"] if c["name"] == f)
    block("By category", "Category", [((None, w), q(w), [r for r in rows if r.get("Category") == w]) for w in words("Category")], "Words of your own: change the name in this column")
    block("By platform", "Platform", [((None, w), "$A%d" % 0, [r for r in rows if r.get("Platform") == w]) for w in words("Platform")], "Cases for all platforms stand under All")
    names = []
    for i in range(SCREENS):
        s = screens[i].get("Screen ID", "") if i < len(screens) else ""
        names.append((("IF('01-Screens'!$A$%d=\"\",\"\",'01-Screens'!$A$%d)" % (i + 2, i + 2), s), "$A%d" % 0, [r for r in rows if s and r.get("Screen ID") == s]))
    block("By screen", "Screen ID", names, "The first %d screens of 01-Screens; cases with one screen each" % SCREENS)
    # criteria in the blocks point to the name in column A of their own row, so that a name can be changed there
    for i, row in enumerate(out, 1):
        for c, x in enumerate(row):
            if isinstance(x, tuple):
                f = x[0].replace("$A0", "$A%d" % i)
                if len(row) >= 8 and c and isinstance(row[0], str):
                    f = re.sub(r'(!\$%s\$2:\$%s\$%d,)"%s"' % (place["Category"], place["Category"], ROWS, re.escape(row[0])), r"\1$A%d" % i, f)
                row[c] = (f, x[1])
    return out


# Own styles, set behind those of the template. In this order: number, share, verdict, a note that may run over, heading of a number
OWN = b'<xf applyAlignment="1"><alignment vertical="top"/></xf><xf numFmtId="9" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top"/></xf><xf fontId="2" applyFont="1"/><xf fontId="3" applyFont="1" applyAlignment="1"><alignment vertical="top"/></xf><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1"><alignment horizontal="right" vertical="center" wrapText="1"/></xf>'


def write(path, example=False):
    path = pathlib.Path(path)
    held = {s["kind"]: [dict(zip([c["name"] for c in s["columns"]], x)) for x in s["example"]] if example else [] for s in tb.DEF["sheets"]}
    rows = [r for k in CASES for r in held[k]]
    cells = summary_sheet(rows, held["screens"])
    plain = [[x if isinstance(x, str) else "\u0001" for x in r] for r in cells]
    heads = [i for i, r in enumerate(cells, 1) if len(r) > 2 and r[1] in ("Number", "Listed")]
    tb.template(path, example, [{"name": "10-Summary", "rows": plain, "head": 0, "widths": [40, 14, 14, 14, 14, 16, 18, 14, 50], "styles": {1: 4, 2: 5, **{h: 1 for h in heads}}}])
    number = len(tb.SHEETS) + 2
    z, out = zipfile.ZipFile(io.BytesIO(path.read_bytes())), io.BytesIO()
    first = len(ET.fromstring(z.read("xl/styles.xml")).find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}cellXfs"))
    figure, share, verdict, note, heading = range(first, first + 5)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename == "xl/styles.xml":
                data, k = re.subn(rb'<cellXfs count="\d+">(.*?)</cellXfs>', lambda m: b'<cellXfs count="%d">%s%s</cellXfs>' % (first + 5, m.group(1), OWN), data)
                assert k == 1, "styles"
            if i.filename == "xl/worksheets/sheet%d.xml" % number:
                text = data.decode("utf-8")
                for r, row in enumerate(cells, 1):
                    for c, x in enumerate(row, 1):
                        if isinstance(x, tuple):
                            ref = book.col_letters(c) + str(r)
                            style = verdict if r == 4 else share if (row[0] in ("Looked at", "Designed") and c == 2) or c == 8 else figure
                            value = x[1]
                            new = '<c r="%s" s="%d"%s><f>%s</f><v>%s</v></c>' % (ref, style, ' t="str"' if isinstance(value, str) else "", book.esc(x[0]).replace("&quot;", '"'), book.esc(value) if isinstance(value, str) else repr(value))
                            text, k = re.subn(r'<c r="%s" [^>]*>.*?</c>' % ref, lambda m: new, text, count=1)
                            assert k == 1, ref
                for r, row in enumerate(cells, 1):
                    for c, x in enumerate(row, 1):
                        new = heading if r in heads and 1 < c < 9 and x != "How it is counted" else note if r not in heads and c == 3 and isinstance(x, str) or r == 2 else 0
                        if new:
                            text = re.sub(r'(<c r="%s%d" s=)"\d+"' % (book.col_letters(c), r), r'\1"%d"' % new, text, count=1)
                data = text.encode("utf-8")
            if i.filename == "xl/workbook.xml":
                data = data.replace(b"</workbook>", b'<calcPr fullCalcOnLoad="1"/></workbook>')
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            n.writestr(info, data)
    path.write_bytes(out.getvalue())


def refresh(path):
    """After a change: the stored results of 10-Summary are written anew, so that a viewer that does not calculate shows no old numbers. Only cells whose
    formula is still the one of this script are touched; the rest is calculated by the program that opens the file."""
    z = zipfile.ZipFile(io.BytesIO(pathlib.Path(path).read_bytes()))
    held = [r for r in tb.load(path)[0]]
    cells = summary_sheet([r for r in held if r["_kind"] in CASES], [r for r in held if r["_kind"] == "screens"])
    want = {book.col_letters(c) + str(r): x for r, row in enumerate(cells, 1) for c, x in enumerate(row, 1) if isinstance(x, tuple)}
    out, done = io.BytesIO(), 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename.startswith("xl/worksheets/sheet") and b"State coverage: summary" in data:
                def new(m):
                    nonlocal done
                    x = want.get(m.group(1))
                    if not x or html.unescape(m.group(3)) != x[0]:
                        return m.group(0)
                    done += 1
                    text = isinstance(x[1], str)
                    return '<c r="%s"%s%s><f>%s</f><v>%s</v></c>' % (m.group(1), re.sub(r' t="\w+"', "", m.group(2)), ' t="str"' if text else "", m.group(3), book.esc(x[1]) if text else repr(x[1]))
                data = re.sub(r'<c r="([A-Z]+\d+)"([^>]*)><f>(.*?)</f>(?:<v>.*?</v>|<v ?/>)?</c>', new, data.decode("utf-8")).encode("utf-8")
            n.writestr(i, data)
    if done:
        pathlib.Path(path).write_bytes(out.getvalue())
    return done


def show(n):
    return "%3d%%" % round(100 * n) if n is not None else "   -"


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in ("template", "summary"):
        code = tb.main(argv)
        if argv and argv[0] == "apply" and "--mode" in argv and code in (0, 1):
            try:
                job = pathlib.Path(argv[1])
                files = [argv[argv.index("--copy") + 1]] if "--copy" in argv else {job.parent / json.loads(job.read_text(encoding="utf-8")).get("folder", ".") / c["file"] for c in json.loads(job.read_text(encoding="utf-8"))["changes"]}
                for f in files:
                    if str(f).endswith(".xlsx") and pathlib.Path(f).exists():
                        refresh(f)
            except (OSError, ValueError, KeyError) as err:
                print("the stored results of the summary could not be renewed (%s); open and save the file in Excel" % err)
        return code
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("template"); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    a = sub.add_parser("summary"); a.add_argument("file"); a.add_argument("--json"); a.add_argument("--map")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            write(o.out, o.example)
            print("%s written%s" % (o.out, ", with an invented project" if o.example else ""))
            return 0
        rows, faults, seen = tb.load(o.file, json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else None)
        for f in faults:
            print("%-9s %s: %s" % f)
        cases = [r for r in rows if r["_kind"] in CASES]
        n, v, gaps = count(cases), verdict(cases), chain(rows)
        print("%s\n" % v)
        print("Listed %d, applicable %d: %s" % (n["Listed"], n["Applicable"], ", ".join("%s %d" % (s, n[s]) for s in STATUS + [NONE] if n[s])))
        print("Looked at %s of all listed. Designed %s of all that apply; what was not looked at counts as not designed" % (show(n["Looked at"]).strip(), show(n["Designed"]).strip()))
        table = {}
        for f in ("Category", "Platform", "Screen ID"):
            table[f] = {g: count(h) for g, h in groups(cases, f).items()}
            print("\n%-34s listed  present  partial  missing  n/a  unseen  designed" % f)
            for g, m in table[f].items():
                print("%-34s %6d  %7d  %7d  %7d  %3d  %6d  %8s" % (g[:34], m["Listed"], m[PRESENT], m[PARTIAL], m[MISSING], m[NOT], m[UNSEEN] + m[BLOCKED] + m[NONE], show(m["Designed"])))
        first = sorted((r for r in cases if tb.one_of(r.get("Coverage status", ""), STATUS) not in (PRESENT, NOT)), key=lambda r: (["critical", "major", "minor"] + [book.plain(r.get("Severity", ""))]).index(book.plain(r.get("Severity", ""))))
        if first:
            print("\nOpen, critical first")
            for r in first[:15]:
                print("  %-9s %s %s: %s" % (r.get("Severity") or "-", r.get(tb.KEY[r["_kind"]], ""), r.get(tb.SAYS[r["_kind"]], ""), r.get("Coverage status") or NONE))
            if len(first) > 15:
                print("  and %d more" % (len(first) - 15))
        if gaps:
            print("\nBreaks in the chain")
            for w, x in gaps:
                print("  %s: %s" % (w, x))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps({"verdict": v, "all": n, "by": table, "chain": gaps}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return 0 if v == VERDICTS[4] and not gaps and not [f for f in faults if f[0] != "note"] else 1
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
