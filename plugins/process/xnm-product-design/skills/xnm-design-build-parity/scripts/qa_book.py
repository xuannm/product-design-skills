#!/usr/bin/env python3
"""The workbook for checking a build: count it, compare two states of it, and say what it allows one to recommend.

  python qa_book.py template Design-Implementation-QA.xlsx [--example]     the workbook, with a first sheet that counts by formulas
  python qa_book.py summary book.xlsx [--json r.json]                       tests, open defects, share looked at, recommendation, what is wrong with the entries
  python qa_book.py retest old.xlsx new.xlsx [--json r.json]                resolved, still open, reopened, new, gone, closed without evidence

Reading with other headings, checking and changing single cells: tech_book.py beside this file (look, check, apply). A workbook in csv or json works too.

How it counts. A defect with "Root" is one more place of another defect and not counted again. Open is everything but Verified, Closed and Accepted exception; Deferred is
open. Not tested, blocked and not applicable are never passed; what does not apply is left out. Points for an area: passed of tested, weighted by sheet 06; an area without a
tested case gives none, and the share that was looked at stands beside the sum.
Recommendation, in this order: Not ready (a failed gate, an open S0, more open S1 than 02-Baseline allows) · Insufficient evidence (no design or build named, too few cases
tested; 80 % unless 02-Baseline says otherwise) · Conditionally ready (anything open or untested) · Ready for acceptance. It is a recommendation; people accept.
Exit code: 0 ready, 1 not ready or conditional, 2 wrong call or file, 3 insufficient evidence. Standard library only.
"""
import argparse, collections, io, json, pathlib, re, sys, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tech_book as tb

DONE, TESTED = ("verified", "closed", "accepted exception"), ("passed", "failed")
SHEET = {k: s for s, k, _ in tb.SHEETS}
AREAS = next(c[3] for c in tb.KIND["matrix"] if c[0] == "Area")
low = lambda r, k: str(r.get(k, "") or "").strip().lower()


def rows_of(path):
    """{kind: [row]}, by the reader of tech_book.py"""
    loaded = tb.load(path)
    rows = loaded[0] if isinstance(loaded, tuple) else loaded
    out = {k: [] for k in tb.KIND}
    for k, r in (rows.items() if isinstance(rows, dict) else ((x["_kind"], [x]) for x in rows)):
        out.setdefault(k, []).extend(r)
    return out


def number(text, least, other):
    m = re.search(r"\d+(?:[.,]\d+)?", str(text or ""))
    return float(m.group(0).replace(",", ".")) if m else other


def is_open(d):
    return low(d, "Status") not in DONE and low(d, "Kind") in ("defect", "suspected", "")


def summary(rows):
    base = {low(r, "Entry"): str(r.get("Value", "")).strip() for r in rows["baseline"]}
    cases = [c for c in rows["matrix"] if low(c, "Result") != "not applicable"]
    result = collections.Counter(low(c, "Result") or "not tested" for c in cases)
    tested = result["passed"] + result["failed"]
    share = round(100 * tested / len(cases)) if cases else None
    own = [d for d in rows["defects"] if not str(d.get("Root", "") or "").strip()]
    open_ = [d for d in own if is_open(d)]
    level = collections.Counter(str(d.get("Severity", "") or "no severity").strip().upper() for d in open_)
    approved = {low(x, "Exception ID") for x in rows["exceptions"] if str(x.get("Approved by", "")).strip()}
    wrong = []
    for d in rows["defects"]:
        i = d.get("Defect ID") or "a defect without ID"
        if low(d, "Status") in ("verified", "closed") and not (low(d, "Retest result") == "passed" and str(d.get("Retest evidence", "")).strip() and str(d.get("Fixed in build", "")).strip()):
            wrong.append("%s is %s without a passed retest, its evidence and the build" % (i, d["Status"]))
        if low(d, "Status") == "accepted exception" and not any(x and x in str(d.get("Notes", "")).lower() for x in approved):
            wrong.append("%s is an accepted exception, but no approved exception is named" % i)
    known = {low(d, "Defect ID") for d in rows["defects"]}
    for d in rows["defects"]:
        r = low(d, "Root")
        if r and r not in known:
            wrong.append("%s has the root %s, which is not in the list" % (d.get("Defect ID"), d["Root"]))
    for c in cases:
        if low(c, "Result") in TESTED and not str(c.get("Evidence", "")).strip() and not str(c.get("Defects", "")).strip():
            wrong.append("%s is %s without evidence" % (c.get("Case ID"), c["Result"].lower()))
        if low(c, "Result") == "failed" and not str(c.get("Defects", "")).strip():
            wrong.append("%s failed and names no defect" % c.get("Case ID"))
    weights = {str(r.get("Area", "")).strip(): number(r.get("Weight"), 0, 0) for r in rows["weights"]} or {a: 100 / len(AREAS) for a in AREAS}
    area = {}
    for a in weights:
        mine = collections.Counter(low(c, "Result") or "not tested" for c in cases if str(c.get("Area", "")).strip().lower() == a.lower())
        area[a] = {"passed": mine["passed"], "tested": mine["passed"] + mine["failed"], "cases": sum(mine.values())}
    judged = {a: w for a, w in weights.items() if area[a]["tested"]}
    points = round(sum(w * 100 * area[a]["passed"] / area[a]["tested"] for a, w in judged.items()) / sum(judged.values())) if sum(judged.values()) else None
    gates = [r["Area"] for r in rows["weights"] if str(r.get("Gate", "")).strip() and area.get(str(r.get("Area", "")).strip(), {}).get("tested", 0) > area.get(str(r.get("Area", "")).strip(), {}).get("passed", 0)]
    need, s1 = number(base.get("share that has to be tested"), 0, 80), number(base.get("open s1 allowed"), 0, 0)
    why = []
    unnamed = [x for x in ("design", "build") if not base.get(x)]
    if level["S0"] or level["S1"] > s1 or gates:
        word = "Not ready"
        why = (["%d open S0" % level["S0"]] if level["S0"] else []) + (["%d open S1, %d allowed" % (level["S1"], s1)] if level["S1"] > s1 else []) + ["gate failed: %s" % g for g in gates]
    elif unnamed or share is None or share < need:
        word = "Insufficient evidence"
        why = ["%s is not named in 02-Baseline" % x for x in unnamed] + (["no case is listed"] if share is None else ["%d %% of the cases tested, %d %% needed" % (share, need)] if share < need else [])
    elif open_ or tested < len(cases) or result["failed"] or wrong:
        word = "Conditionally ready"
        why = (["%d defects open" % len(open_)] if open_ else []) + (["%d cases not tested or blocked" % (len(cases) - tested)] if tested < len(cases) else []) + (["entries to put right: %d" % len(wrong)] if wrong else []) + (["%d failed cases" % result["failed"]] if result["failed"] and not open_ else [])
    else:
        word, why = "Ready for acceptance", ["%d of %d cases tested, nothing open" % (tested, len(cases))]
    return {"recommendation": word, "why": why, "cases": len(cases), "result": dict(result), "share_tested": share, "open": len(open_), "open_by_severity": dict(sorted(level.items())),
            "more_places": len(rows["defects"]) - len(own), "roots": dict(collections.Counter(str(d["Root"]).strip() for d in rows["defects"] if str(d.get("Root", "") or "").strip())),
            "suspected": sum(low(d, "Kind") == "suspected" for d in open_), "questions": sum(low(d, "Kind") == "design question" and low(d, "Status") not in DONE for d in own),
            "deferred": sum(low(d, "Status") == "deferred" for d in own), "reopened": sum(low(d, "Status") == "reopened" for d in own), "exceptions": len(approved),
            "area": area, "points_of_what_was_tested": points, "weight_judged": round(sum(judged.values())), "to_put_right": wrong}


def retest(old, new):
    a, b = ({str(d.get("Defect ID", "")).strip(): d for d in r["defects"] if str(d.get("Defect ID", "")).strip()} for r in (old, new))
    out = {"resolved": [], "still open": [], "reopened": [], "new": [], "gone from the list": sorted(set(a) - set(b)), "closed without evidence": []}
    for i, d in b.items():
        proof = low(d, "Retest result") == "passed" and str(d.get("Retest evidence", "")).strip()
        if i not in a:
            out["new"].append(i)
        elif not is_open(a[i]) and is_open(d):
            out["reopened"].append(i)
        elif is_open(a[i]) and not is_open(d):
            out["resolved" if proof or low(d, "Status") == "accepted exception" else "closed without evidence"].append(i)
        elif is_open(d):
            out["still open"].append(i)
    return out


def formulas():
    """Rows of 01-Summary. A cell that begins with = becomes a formula."""
    ref = lambda kind, name: "'%s'!$%s$2:$%s$2000" % (SHEET[kind], *[tb.book.col_letters([c[0] for c in tb.KIND[kind]].index(name) + 1)] * 2)
    res, area, sev, stat, root, kind = ref("matrix", "Result"), ref("matrix", "Area"), ref("defects", "Severity"), ref("defects", "Status"), ref("defects", "Root"), ref("defects", "Kind")
    still = '%s,"<>Verified",%s,"<>Closed",%s,"<>Accepted exception",%s,"=",%s,"<>Improvement",%s,"<>Design question"' % (stat, stat, stat, root, kind, kind)
    base = lambda word, other: 'IFERROR(VALUE(VLOOKUP("%s",\'%s\'!$A$2:$B$200,2,FALSE)),%s)' % (word, SHEET["baseline"], other)
    rows = [["Summary. It counts by itself; type nothing here"], [""], ["Recommendation", None, "In this order: S0 or too many S1 open, too little tested, anything open, ready. People accept"], [""],
            ["Cases that apply", '=COUNTIF(%s,"?*")-COUNTIF(%s,"Not applicable")' % (res, res)], ["Passed", '=COUNTIF(%s,"Passed")' % res], ["Failed", '=COUNTIF(%s,"Failed")' % res],
            ["Not tested", '=COUNTIF(%s,"Not tested")' % res], ["Blocked", '=COUNTIF(%s,"Blocked")' % res], ["Tested, per cent", '=IF(B5=0,"no case listed",ROUND(100*(B6+B7)/B5,0))'], [""],
            ["Open defects, each cause once"]] + [["Open %s" % s, '=COUNTIFS(%s,"%s",%s)' % (sev, s, still)] for s in ("S0", "S1", "S2", "S3", "S4")]
    rows += [["Open, all", "=SUM(B13:B17)"], ["Further places of the same causes", '=COUNTIF(%s,"?*")' % root], ["Reopened", '=COUNTIF(%s,"Reopened")' % stat], ["Deferred", '=COUNTIF(%s,"Deferred")' % stat],
             ["Verified or closed", '=COUNTIF(%s,"Verified")+COUNTIF(%s,"Closed")' % (stat, stat)], ["Agreed deviations", '=COUNTIF(%s,"?*")' % ref("exceptions", "Approved by")], [""], ["Area", "Passed", "Tested", "Cases"]]
    rows[2][1] = '=IF(B13>0,"Not ready",IF(B14>%s,"Not ready",IF(B5=0,"Insufficient evidence",IF(B10<%s,"Insufficient evidence",IF(OR(B18>0,B7>0,B8+B9>0),"Conditionally ready","Ready for acceptance")))))' % (base("Open S1 allowed", 0), base("Share that has to be tested", 80))
    for a in AREAS:
        rows.append([a, '=COUNTIFS(%s,"%s",%s,"Passed")' % (area, a, res), '=COUNTIFS(%s,"%s",%s,"Passed")+COUNTIFS(%s,"%s",%s,"Failed")' % (area, a, res, area, a, res), '=COUNTIFS(%s,"%s",%s,"?*")-COUNTIFS(%s,"%s",%s,"Not applicable")' % (area, a, res, area, a, res)])
    return rows


def template(path, example=False):
    rows = formulas()
    tb.template(path, example, more=[{"name": "01-Summary", "rows": rows, "head": 0, "widths": [36, 26, 16, 12], "styles": {1: 4, 3: 4, 12: 4, 25: 1}}])
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    last = max(int(m.group(1)) for n in z.namelist() for m in [re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", n)] if m)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as new:
        for i in z.infolist():
            text = z.read(i.filename).decode("utf-8")
            if i.filename == "xl/worksheets/sheet%d.xml" % last:
                text = re.sub(r'<c r="(\w+)" s="(\d+)" t="inlineStr"><is><t xml:space="preserve">=(.*?)</t></is></c>', r'<c r="\1" s="\2"><f>\3</f></c>', text)
            if i.filename == "xl/workbook.xml":                                        # the summary stands behind the guide; filters name sheets by place
                sheets = re.findall(r"<sheet [^>]*/>", text)
                text = text.replace("".join(sheets), "".join([sheets[0], sheets[-1]] + sheets[1:-1]))
                text = re.sub(r'localSheetId="(\d+)"', lambda m: 'localSheetId="%d"' % (int(m.group(1)) + 1), text).replace("</workbook>", '<calcPr calcId="0" fullCalcOnLoad="1"/></workbook>')
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            new.writestr(info, text.encode("utf-8"))
    path.write_bytes(out.getvalue())


def tell(s):
    out = ["%s: %s" % (s["recommendation"], "; ".join(s["why"])), "Cases: %d that apply, %s; %s tested" % (s["cases"], ", ".join("%d %s" % (v, k) for k, v in s["result"].items()) or "none", "no share" if s["share_tested"] is None else "%d %%" % s["share_tested"]),
           "Open defects: %d (%s)%s" % (s["open"], ", ".join("%d %s" % (v, k) for k, v in s["open_by_severity"].items()) or "none", "; %d further places of %s" % (s["more_places"], ", ".join(s["roots"])) if s["more_places"] else ""),
           "Suspected: %d · design questions: %d · reopened: %d · deferred: %d · agreed deviations: %d" % (s["suspected"], s["questions"], s["reopened"], s["deferred"], s["exceptions"])]
    out += ["  %-24s %d passed of %d tested, %d cases" % (a, v["passed"], v["tested"], v["cases"]) for a, v in s["area"].items() if v["cases"]]
    if s["points_of_what_was_tested"] is not None:
        out.append("Points of what was tested: %d of 100; areas with %d of 100 weight were tested" % (s["points_of_what_was_tested"], s["weight_judged"]))
    return "\n".join(out + ["  to put right: " + w for w in s["to_put_right"]] + ["A recommendation. Acceptance is given by the person responsible."])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("job", choices=("template", "summary", "retest"))
    p.add_argument("files", nargs="+", type=pathlib.Path)
    p.add_argument("--example", action="store_true"), p.add_argument("--json", type=pathlib.Path)
    o = p.parse_args(argv)
    try:
        if o.job == "template":
            if o.files[0].exists():
                raise ValueError("%s exists and is not overwritten" % o.files[0])
            template(o.files[0], o.example)
            print("%s written%s" % (o.files[0], ", with an invented project" if o.example else ""))
            return 0
        if len(o.files) != (2 if o.job == "retest" else 1):
            raise ValueError("wrong number of files")
        if o.job == "summary":
            r = summary(rows_of(o.files[0]))
            print(tell(r))
            code = {"Ready for acceptance": 0, "Insufficient evidence": 3}.get(r["recommendation"], 1)
        else:
            r, code = retest(*map(rows_of, o.files)), 0
            print("\n".join("%s: %s" % (k, ", ".join(v) or "none") for k, v in r.items()))
        if o.json:
            o.json.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return code
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
