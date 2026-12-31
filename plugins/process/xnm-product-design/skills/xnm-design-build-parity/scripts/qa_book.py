#!/usr/bin/env python3
"""The workbook for checking a build: count it, compare two states of it, and say what it allows one to recommend.

  python qa_book.py template Design-Implementation-QA.xlsx [--example]     the workbook, with a first sheet that counts by formulas
  python qa_book.py summary book.xlsx [--json r.json]                       tests, open defects, share looked at, recommendation, what is wrong with the entries
  python qa_book.py retest old.xlsx new.xlsx [--json r.json]                resolved, still open, reopened, new, gone, closed without evidence

Reading with other headings, checking and changing single cells: tech_book.py beside this file (look, check, apply). A workbook in csv or json works too.

How it counts. A defect with "Root" is one more place of another defect. It is not counted again while that defect is open and at least as severe; otherwise it counts itself, so
that no open S0 hides behind a milder or a closed cause. Root names the cause itself: a root that is missing from the list, the defect itself, part of a circle or only another place
is reported, and the defect counts. Open is everything but Verified, Closed and Accepted exception; Deferred is open. Improvements and design questions are no defects, unless
they are S0. Not tested, blocked and not applicable are never passed; what does not apply is left out. Points for an area: passed of tested, weighted by sheet 06; an area without a
tested case gives none, and the share that was looked at stands beside the sum.
01-Summary comes to the same recommendation by formulas; test_qa_book.py compares the two when LibreOffice is there.
Recommendation, in this order: Not ready (a failed gate or main scenario, an open S0, more open S1 than 02-Baseline allows) · Safety decision open (a possible danger nobody has
decided on) · Insufficient evidence (a main scenario not tested, no design or build named, too few cases tested; 80 % unless 02-Baseline says otherwise) · Conditionally ready (anything open or untested) · Ready for acceptance. It is a recommendation; people accept.
Exit code: 0 ready, 1 not ready or conditional, 2 wrong call or file, 3 insufficient evidence. Standard library only.
"""
import argparse, collections, io, json, pathlib, re, sys, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tech_book as tb

LEVELS, WISH, LAST = ("S0", "S1", "S2", "S3", "S4"), ("improvement", "design question"), 2000
NEED, S1 = "Share that has to be tested", "Open S1 allowed"
DANGER, MUST_FAILED, MUST_OPEN, UNCOVERED = COUNTS = "Possible dangers not decided", "Main scenarios failed", "Main scenarios not tested", "Agreed and not covered"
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


def severity(d):
    s = str(d.get("Severity", "") or "").strip().upper()[:2]
    return s if s in LEVELS else "no severity"


def is_open(d):
    return low(d, "Status") not in DONE and (low(d, "Kind") not in WISH or severity(d) == "S0")


def agreed(base, entry, other, wrong):
    """A number from 02-Baseline, read as the formula reads it: 80, 80 %, 80 per cent. Anything else is reported and not guessed."""
    text = base.get(entry.lower(), "")
    m = re.fullmatch(r"(\d+(?:[.,]\d+)?) *(?:%|per cent|percent)?", text.lower())
    if text and not m:
        wrong.append('02-Baseline, %s: "%s" is no number, %d is used' % (entry, text, other))
    return float(m.group(1).replace(",", ".")) if m else other


def root_fault(d, roots):
    """What is wrong with the root of a defect, or nothing. roots: {ID: its root}"""
    me, r = low(d, "Defect ID"), low(d, "Root")
    if not r or roots.get(r) == "":
        return ""
    if r not in roots:
        return "which is not in the list"
    if r == me:
        return "which is the defect itself"
    seen, at = {me}, r
    while roots.get(at) and at not in seen:
        seen.add(at)
        at = roots[at]
    return "which leads round in a circle" if at in seen else "which is itself a place of another defect: name the cause"


def summary(rows):
    base = {}
    for r in rows["baseline"]:
        if str(r.get("Value", "") or "").strip():
            base.setdefault(low(r, "Entry"), str(r["Value"]).strip())
    cases = [c for c in rows["matrix"] if low(c, "Result") != "not applicable"]
    result = collections.Counter(low(c, "Result") or "not tested" for c in cases)
    tested = result["passed"] + result["failed"]
    share = int(100 * tested / len(cases) + 0.5) if cases else None
    roots = {}
    for d in rows["defects"]:                                                          # an ID that stands twice is a cause if one of its rows is
        i = low(d, "Defect ID")
        roots[i] = "" if roots.get(i) == "" else low(d, "Root")
    places = [d for d in rows["defects"] if low(d, "Root") and not root_fault(d, roots)]
    causes = {}
    for d in rows["defects"]:
        if not low(d, "Root") and is_open(d):
            i = low(d, "Defect ID")
            causes[i] = min(causes.get(i, "z"), severity(d))
    open_ = [d for d in rows["defects"] if is_open(d) and not (low(d, "Root") and causes.get(low(d, "Root"), "z") <= severity(d))]
    level = collections.Counter(map(severity, open_))
    approved = {low(x, "Exception ID") for x in rows["exceptions"] if str(x.get("Approved by", "")).strip()}
    wrong = []
    for d in rows["defects"]:
        i = d.get("Defect ID") or "a defect without ID"
        if low(d, "Status") in ("verified", "closed") and not (low(d, "Retest result") == "passed" and str(d.get("Retest evidence", "")).strip() and str(d.get("Fixed in build", "")).strip()):
            wrong.append("%s is %s without a passed retest, its evidence and the build" % (i, d["Status"]))
        if low(d, "Status") == "accepted exception" and not any(x and x in str(d.get("Notes", "")).lower() for x in approved):
            wrong.append("%s is an accepted exception, but no approved exception is named" % i)
    for d in rows["defects"]:
        fault = root_fault(d, roots)
        if fault:
            wrong.append("%s has the root %s, %s" % (d.get("Defect ID") or "a defect without ID", d["Root"], fault))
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
    gates = [r.get("Area", "") for r in rows["weights"] if str(r.get("Gate", "")).strip() and area.get(str(r.get("Area", "")).strip(), {}).get("tested", 0) > area.get(str(r.get("Area", "")).strip(), {}).get("passed", 0)]
    need, s1 = agreed(base, NEED, 80, wrong), agreed(base, S1, 0, wrong)
    need = 100 * need if 0 < need <= 1 else need                                       # a cell with the format per cent holds 0.8
    danger, failed, untried, gap = (agreed(base, e, 0, wrong) for e in COUNTS)
    why = []
    unnamed = [x for x in ("design", "build") if not base.get(x)]
    if level["S0"] or level["S1"] > s1 or gates or failed:
        word = "Not ready"
        why = (["%d open S0" % level["S0"]] if level["S0"] else []) + (["%d open S1, %d allowed" % (level["S1"], s1)] if level["S1"] > s1 else []) + ["gate failed: %s" % g for g in gates] + (["%d main scenarios failed" % failed] if failed else [])
    elif danger:
        word, why = "Safety decision open", ["%d possible dangers not decided" % danger]
    elif untried or unnamed or share is None or share < need:
        word = "Insufficient evidence"
        why = (["%d main scenarios not tested" % untried] if untried else []) + ["%s is not named in 02-Baseline" % x for x in unnamed] + (["no case is listed"] if share is None else ["%d %% of the cases tested, %d %% needed" % (share, need)] if share < need else [])
    elif gap or open_ or tested < len(cases) or result["failed"] or wrong:
        word = "Conditionally ready"
        why = (["%d agreed points not covered" % gap] if gap else []) + (["%d defects open" % len(open_)] if open_ else []) + (["%d cases not tested or blocked" % (len(cases) - tested)] if tested < len(cases) else []) + (["entries to put right: %d" % len(wrong)] if wrong else []) + (["%d failed cases" % result["failed"]] if result["failed"] and not open_ else [])
    else:
        word, why = "Ready for acceptance", ["%d of %d cases tested, nothing open" % (tested, len(cases))]
    return {"recommendation": word, "why": why, "cases": len(cases), "result": dict(result), "share_tested": share, "open": len(open_), "open_by_severity": dict(sorted(level.items())),
            "more_places": len(places), "roots": dict(collections.Counter(str(d["Root"]).strip() for d in places)),
            "suspected": sum(low(d, "Kind") == "suspected" for d in open_), "questions": sum(low(d, "Kind") == "design question" and low(d, "Status") not in DONE for d in rows["defects"]),
            "deferred": sum(low(d, "Status") == "deferred" for d in rows["defects"]), "reopened": sum(low(d, "Status") == "reopened" for d in rows["defects"]), "exceptions": len(approved),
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
    """Rows of 01-Summary, and the rows that are headings. A cell that begins with = becomes a formula; summary() above has the same rules."""
    def ref(kind, name, last=LAST):
        return "'%s'!$%s$2:$%s$%d" % (SHEET[kind], *[tb.book.col_letters([c[0] for c in tb.KIND[kind]].index(name) + 1)] * 2, last)
    t = lambda *a: "TRIM(%s)" % ref(*a)
    filled = lambda kind: "(TRIM(%s)<>\"\")" % "&".join(ref(kind, c[0]) for c in tb.KIND[kind])
    res, area, ev, names = t("matrix", "Result"), ref("matrix", "Area"), t("matrix", "Evidence"), t("matrix", "Defects")
    root, did, stat, kind = t("defects", "Root"), t("defects", "Defect ID"), t("defects", "Status"), t("defects", "Kind")
    sev = "LEFT(%s,2)" % t("defects", "Severity")
    is_ = lambda what, *words: "(%s)" % "+".join('(%s="%s")' % (what, w) for w in words)
    open_ = "(%s=0)*(((%s=0)+(%s=\"S0\"))>0)" % (is_(stat, *DONE), is_(kind, *WISH), sev)

    def still(level):
        """Open at this level, without the places of an open cause that is at least as severe"""
        mine = is_(sev, level) if level else "(%s=0)" % is_(sev, *LEVELS)
        cause = '(%s="")*%s%s' % (root, open_, "*" + is_(sev, *LEVELS[:LEVELS.index(level) + 1]) if level else "")
        return '=SUM(%s*%s*%s*(1-(%s<>"")*ISNUMBER(MATCH(%s,IF(%s,%s),0))))' % (filled("defects"), mine, open_, root, root, cause, did)

    def value(entry):
        a, b = ref("baseline", "Entry", 200), ref("baseline", "Value", 200)
        return 'IFERROR(INDEX(%s,MATCH(1,(TRIM(%s)="%s")*(TRIM(%s)<>""),0)),"")' % (b, a, entry, b)

    def plain(entry, also=()):
        text = "LOWER(%s)" % value(entry)
        for x in ("per cent", "percent", "%", " ") + also:
            text = 'SUBSTITUTE(%s,"%s","")' % (text, x)
        return text
    letter = lambda e: "MID(%s,ROW($1:$30),1)" % plain(e, (".", ","))
    digits = lambda e: '(SUM((%s<>"")*ISNUMBER(FIND(%s,"0123456789")))=LEN(%s))*(LEN(%s)>0)' % (letter(e), letter(e), *[plain(e, (".", ","))] * 2)
    agreed_ = lambda e, other: "IF(%s,IFERROR(VALUE(%s),%d),%d)" % (digits(e), plain(e), other, other)
    unread = lambda e: 'IF(%s="",0,IF(%s,IF(ISNUMBER(VALUE(%s)),0,1),1))' % (value(e), digits(e), plain(e))
    named = lambda e: '(SUM((TRIM(%s)="%s")*(TRIM(%s)<>""))=0)' % (ref("baseline", "Entry", 200), e, ref("baseline", "Value", 200))
    ids, by, notes = ref("exceptions", "Exception ID", 500), ref("exceptions", "Approved by", 500), ref("defects", "Notes")
    count = lambda kind, name, word: '=COUNTIF(%s,"%s")' % (ref(kind, name), word)

    rows, at, heads = [], {}, []

    def put(key, *cells):
        rows.append(list(cells))
        at[key] = "B%d" % len(rows)

    def head(*cells):
        rows.append([""])
        rows.append(list(cells))
        heads.append(len(rows))
    rows += [["Summary. It counts by itself; type nothing here"], [""]]
    put("word", "Recommendation", None, "In this order: S0, too many S1, a failed gate or main scenario; a danger not decided; no baseline or too little tested; anything open or to put right; ready. People accept")
    rows.append([""])
    put("cases", "Cases that apply", '=SUM(%s*(%s<>"Not applicable"))' % (filled("matrix"), res))
    put("passed", "Passed", "=SUM(%s*1)" % is_(res, "Passed"))
    put("failed", "Failed", "=SUM(%s*1)" % is_(res, "Failed"))
    put("not", "Not tested, or no known result", "=B5-B6-B7-B9")
    put("blocked", "Blocked", "=SUM(%s*1)" % is_(res, "Blocked"))
    put("share", "Tested, per cent", '=IF(B5=0,"no case listed",ROUND(100*(B6+B7)/B5,0))')
    head("Open defects, each cause once")
    for x in LEVELS:
        put(x, "Open %s" % x, still(x))
    put("none", "Open, without a severity S0 to S4", still(""))
    put("open", "Open, all", "=SUM(%s:%s)" % (at["S0"], at["none"]))
    put("places", "Further places of the same causes", None)
    put("reopened", "Reopened", count("defects", "Status", "Reopened"))
    put("deferred", "Deferred", count("defects", "Status", "Deferred"))
    put("done", "Verified or closed", count("defects", "Status", "Verified") + "+" + count("defects", "Status", "Closed")[1:])
    put("agreed", "Agreed deviations", count("exceptions", "Approved by", "?*"))
    head("What was agreed")
    put("unnamed", "Design or build not named in 02-Baseline", "=%s+%s" % (named("Design"), named("Build")))
    put("need", "Share that has to be tested, per cent", "=" + agreed_(NEED, 80), "80 if 02-Baseline says nothing")
    put("s1", "Open S1 allowed", "=" + agreed_(S1, 0), "0 if 02-Baseline says nothing")
    for k, e in zip(("danger", "mfail", "mopen", "gap"), COUNTS):
        put(k, e, "=" + agreed_(e, 0), "From 02-Baseline; 0 if it says nothing")
    put("gates", "Failed gates", '=SUM((%s<>"")*ISNUMBER(MATCH(%s,IF(%s,TRIM(%s)),0)))' % (t("weights", "Gate"), t("weights", "Area"), is_(res, "Failed"), area), "A gate in 06-Weights whose area has a failed case")
    head("Entries to put right")
    first = len(rows) + 1
    put("w1", "Closed without a passed retest", '=SUM(%s*(1-(%s="Passed")*(%s<>"")*(%s<>"")))' % (is_(stat, "Verified", "Closed"), t("defects", "Retest result"), t("defects", "Retest evidence"), t("defects", "Fixed in build")), "Verified and Closed need the result, its evidence and the build")
    put("w2", "Exception that nobody approved", '=SUM(%s*(MMULT(ISNUMBER(FIND(TRANSPOSE(LOWER(TRIM(%s))),LOWER(%s)))*1,(TRIM(%s)<>"")*(TRIM(%s)<>""))=0))' % (is_(stat, "Accepted exception"), ids, notes, ids, by), "Notes name the ID from 05-Exceptions, and a name stands there")
    put("w3", "Root that is no cause", '=SUM((%s<>"")*ISNA(MATCH(%s,IF(%s="",%s),0)))' % (root, root, root, did), "Not in the list, the defect itself, a circle, or only another place. These defects count")
    put("w4", "Passed or failed without evidence", '=SUM(%s*(%s="")*(%s=""))' % (is_(res, "Passed", "Failed"), ev, names))
    put("w5", "Failed, and no defect is named", '=SUM(%s*(%s=""))' % (is_(res, "Failed"), names))
    put("w6", "Number in 02-Baseline that cannot be read", "=%s+%s" % (unread(NEED), unread(S1)) + "".join("+" + unread(e) for e in COUNTS))
    put("wrong", "To put right, all", "=SUM(B%d:B%d)" % (first, len(rows)))
    head("Area", "Passed", "Tested", "Cases")
    rows[int(at["need"][1:]) - 1][1] = "=IF(AND({0}>0,{0}<=1),100,1)*{0}".format(agreed_(NEED, 80))
    rows[int(at["places"][1:]) - 1][1] = '=SUM((%s<>"")*1)-%s' % (root, at["w3"])
    rows[2][1] = '=IF(OR({S0}>0,{S1}>{s1},{gates}>0,{mfail}>0),"Not ready",IF({danger}>0,"Safety decision open",IF(OR({mopen}>0,{unnamed}>0,{cases}=0,{share}<{need}),"Insufficient evidence",IF(OR({gap}>0,{open}>0,{passed}+{failed}<{cases},{failed}>0,{wrong}>0),"Conditionally ready","Ready for acceptance"))))'.format(**at)
    res = ref("matrix", "Result")
    for a in AREAS:
        rows.append([a, '=COUNTIFS(%s,"%s",%s,"Passed")' % (area, a, res), '=COUNTIFS(%s,"%s",%s,"Passed")+COUNTIFS(%s,"%s",%s,"Failed")' % (area, a, res, area, a, res), '=COUNTIFS(%s,"%s",%s,"?*")-COUNTIFS(%s,"%s",%s,"Not applicable")' % (area, a, res, area, a, res)])
    return rows, heads


def template(path, example=False, rows=None, extra=(), says=""):
    """rows: {kind: [{column: text}]} of a project, written in the place of an example; extra: more sheets behind these; says: the line under the title."""
    kept = {s["kind"]: s.get("example") for s in tb.DEF["sheets"]}
    for s in tb.DEF["sheets"] if rows is not None else ():
        s["example"] = [[str(x.get(c["name"], "") or "") for c in s["columns"]] for x in rows.get(s["kind"], [])]
    try:
        written(path, example or rows is not None, list(extra), says, rows)
    finally:
        for s in tb.DEF["sheets"]:
            s["example"] = kept[s["kind"]]


def written(path, example, extra, says, filled=None):
    rows, heads = formulas()
    tb.template(path, example, more=extra + [{"name": "01-Summary", "rows": rows, "head": 0, "widths": [42, 26, 16, 12], "styles": {1: 4, 3: 4, **{h: 4 for h in heads}, heads[-1]: 1}}])
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    last = max(int(m.group(1)) for n in z.namelist() for m in [re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", n)] if m)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as new:
        for i in z.infolist():
            text = z.read(i.filename).decode("utf-8")
            if says and i.filename == "xl/worksheets/sheet1.xml":
                text = re.sub(r"(Schema version [^<.]*)\. An invented project:[^<]*", lambda m: m.group(1) + ". " + tb.book.esc(says), text, count=1)
            if filled is not None:                                                     # opens on the summary; columns nobody has used are folded away, not removed
                text = text.replace(' tabSelected="1"', "")
                m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
                if m and 1 < int(m.group(1)) <= len(tb.SHEETS) + 1:
                    _, kind, cols = tb.SHEETS[int(m.group(1)) - 2]
                    for c, col in enumerate(cols, 1) if filled.get(kind) else ():
                        if not any(str(x.get(col[0], "") or "").strip() for x in filled[kind]):
                            text = text.replace('<col min="%d" max="%d"' % (c, c), '<col hidden="1" min="%d" max="%d"' % (c, c), 1)
            if i.filename == "xl/worksheets/sheet%d.xml" % last:
                text = re.sub(r'(<row r="\d+") ht="\d+" customHeight="1"', r"\1", text)  # the height follows what a formula shows, not how long it is
                text = re.sub(r'<c r="(\w+)" s="(\d+)" t="inlineStr"><is><t xml:space="preserve">=(.*?)</t></is></c>', lambda m: '<c r="%s" s="%s"><f%s>%s</f></c>' % (m.group(1), m.group(2), ' t="array" ref="%s"' % m.group(1) if "TRIM(" in m.group(3) else "", m.group(3)), text)
            if i.filename == "xl/workbook.xml":                                        # the summary stands behind the guide; filters name sheets by place
                sheets = re.findall(r"<sheet [^>]*/>", text)
                text = text.replace("".join(sheets), "".join([sheets[0], sheets[-1]] + sheets[1:-1]))
                text = re.sub(r'localSheetId="(\d+)"', lambda m: 'localSheetId="%d"' % (int(m.group(1)) + 1), text).replace("<sheets>", '<bookViews><workbookView activeTab="1"/></bookViews><sheets>' if filled is not None else "<sheets>").replace("</workbook>", '<calcPr calcId="0" fullCalcOnLoad="1"/></workbook>')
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
