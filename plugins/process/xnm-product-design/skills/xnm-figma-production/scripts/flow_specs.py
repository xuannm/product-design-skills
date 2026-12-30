#!/usr/bin/env python3
"""Use the flows of a feature as a specification: test cases in Excel, one chain of IDs, a check before the hand-over, the difference between two versions. Standard library only, no network.

  python flow_specs.py tests flows.json --out tests.xlsx [--since old.json]   test cases with steps and expected result, trace, screens, open points
  python flow_specs.py trace flows.json BR-01                                 what a rule, screen, branch or use case touches: the parts to look at when it changes
  python flow_specs.py trace flows.json --out trace.json                      the same links for trace_check.py of xnm-spec-traceability
  python flow_specs.py handover flows.json                                    dead ends, buttons that lead nowhere, rules without a test, questions nobody has answered
  python flow_specs.py compare old.json flows.json                            new, changed, removed, and the tests to run again

The file is the one of flows.py; its form stands in references/flow-specs.md. A test is as good as the criterion it is made from; whether the flow is right is for people to judge.
Exit code: 0 good, 1 there are findings (or changes, for compare), 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, re, sys, zipfile
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import flows  # noqa: E402

GROUPS = [("FLW-01", "FLW-02", "FLW-03", "FLW-04"), ("FLW-05", "FLW-06"), ("FLW-11",), ("FLW-08",), ("FLW-07", "FLW-09", "FLW-10"), ("FLW-12",), ("FLW-13",), ("FLW-14",)]


def steps_of(c):
    return c.get("moments") or c["main"]


def screen_id(d, key):
    return d["screens"][key].get("id", key)


def screens_at(c, place):
    """Keys of the screens at a step ("2"), a branch ("E1") or on the whole main path ("main")."""
    def of(m):
        words = {x["name"] for x in c.get("lanes", []) if x.get("words")}
        return [v for n, v in m.get("shows", {}).items() if n not in words and v] if c.get("lanes") else [m["screen"]]
    main = steps_of(c)
    if place == "main":
        return [k for m in main for k in of(m)]
    if place.isdigit():
        return of(main[int(place) - 1])
    e = next((e for e in c["branches"] if e["id"] == place), None)
    return [m["screen"] for m in e["screens"]] if e and "screens" in e and not c.get("lanes") else []


def tests(d):
    """One test for each criterion, and one with a wrong value for each field."""
    w, out = d["words"], []
    for c in d["cases"]:
        rules, does = {r["id"]: r for r in c["rules"]}, [] if c.get("lanes") else [(m["screen"], m["does"]) for m in c["main"][:-1]]
        line = lambda s: "%s (%s): %s" % (d["screens"][s[0]]["name"], screen_id(d, s[0]), s[1])
        for a in c["accept"]:
            branch, upto = next((e for e in c["branches"] if e["id"] in a["proves"]), None), 0
            if branch:
                upto = branch.get("from", 1) - 1
            elif "main" in a["proves"]:
                upto = max(len(does) - 1, 0)
            else:
                upto = min([int(x) - 1 for r in a["proves"] for x in rules[r]["at"] if x.isdigit()] or [0])
            way = a.get("steps") or [line(s) for s in does[:upto]] + [a["when"]]
            seen = [k for p in a["proves"] for q in ([p] if p not in rules else rules[p]["at"]) for k in screens_at(c, q)]
            kind = w["k_main"] if "main" in a["proves"] else w["k_rule"] if not branch else w["k_err"] if branch["kind"] == "error" else w["k_other"]
            out.append({"id": "TC-%s-%s" % (c["id"], a["id"].split("-")[-1]), "case": c["id"], "criterion": a["id"], "kind": kind, "given": a["given"], "steps": way, "then": a["then"], "screens": list(dict.fromkeys(seen)), "proves": a["proves"], "rules": [p for p in a["proves"] if p in rules]})
        for i, r in enumerate(c["data"], 1):
            out.append({"id": "TC-%s-D%d" % (c["id"], i), "case": c["id"], "criterion": "", "kind": w["k_data"], "given": "–", "steps": [w["wrong"].format(r[0], r[2])], "then": r[3], "screens": [], "proves": [r[0]], "rules": []})
    return out


def controls(ui):
    """(buttons, anything that leads on) of a sketch."""
    buttons, ways = [], False
    for p in ui or []:
        if p["k"] == "button" and p.get("kind", "main") not in ("busy", "off"):
            buttons.append((p["t"], p.get("kind", "main")))
        ways = ways or p["k"] in ("button", "rows", "chips", "field") or p["k"] == "bar" and bool(p.get("back"))
        for part in ([p["items"]] if p["k"] in ("sheet", "card") else p["items"] if p["k"] == "side" else []):
            b, more = controls(part)
            buttons, ways = buttons + b, ways or more
    return buttons, ways


def handover(d):
    """Everything that stands in the way of the hand-over, and what this look could not see."""
    w, out, unseen, say = d["words"], flows.check(dict(d, spec=True)), [], lambda where, code, text: out.append({"where": where, "code": code, "finding": text})
    taps, ends, last = {}, {}, set()
    for c in d["cases"]:
        if c.get("lanes"):
            for m in c["moments"]:
                if m.get("tap"):
                    taps.setdefault(m["shows"].get(m["lane"]), set()).add(m["tap"])
                for e in c["branches"]:
                    if e.get("tap"):
                        for k in m["shows"].values():
                            taps.setdefault(k, set()).add(e["tap"])
            continue
        for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
            for m in part:
                if m.get("tap"):
                    taps.setdefault(m["screen"], set()).add(m["tap"])
        for e in c["branches"]:
            if e.get("tap"):
                taps.setdefault(c["main"][e["from"] - 1]["screen"], set()).add(e["tap"])
            ends[e["screens"][-1]["screen"]] = e["to"]
            last.add(e["screens"][-1]["screen"])
        last.add(c["main"][-1]["screen"])
    for k, s in d["screens"].items():
        name, exits = "%s %s" % (screen_id(d, k), s["name"]), s.get("exits", {})
        if s.get("node") and "buttons" not in s:
            unseen.append(name)
            continue
        buttons, ways = ([(b, "main") for b in s["buttons"]], bool(s["buttons"])) if s.get("node") else controls(s["ui"])
        for t, kind in buttons:
            if t not in taps.get(k, ()) and t not in exits and not (k in ends and kind in ("main", "bad")):
                say(name, "FLW-11", w["f_lead"].format(t))
        if k in last and not ways and not exits:
            say(name, "FLW-11", w["f_dead"])
    for r in d["rules"]:
        if r.get("proposed"):
            say(r["id"], "FLW-12", w["f_prop"])
    for q in d["open"]:
        if not q.get("answer"):
            say(", ".join(q.get("cases", [])) or "–", "FLW-12", "%s (%s)" % (q["question"], q["who"]))
    sketches = [screen_id(d, k) for k, s in d["screens"].items() if s.get("ui")]
    if sketches:
        say(w["screens"], "FLW-13", w["f_sketch"].format(len(sketches)))
    if d.get("version") not in [r["version"] for r in d.get("history", [])]:
        say(w["history"], "FLW-14", w["no_row"])
    return out, unseen


def board(d):
    """The result as rows for a page: what was looked at, how it stands, where."""
    w, (found, unseen) = d["words"], handover(d)
    rows = []
    for name, group in zip(w["checks"], GROUPS):
        hits = [x for x in found if x["code"] in group]
        where = list(dict.fromkeys(x["where"] for x in hits))
        rows.append([name, w["good"] if not hits else w["points"].format(len(hits)), "; ".join(where[:4]) + (" …" if len(where) > 4 else "") or "–"])
    if unseen:
        rows[2][1] += " · " + w["unseen"].format(len(unseen))
    return rows


def show(v):
    if isinstance(v, dict):
        return "; ".join("%s: %s" % (k, show(x)) for k, x in v.items() if x not in (None, "", [], {}))
    return ", ".join(show(x) for x in v) if isinstance(v, (list, tuple)) else str(v)


def words_of(ui):
    out = []
    for p in ui or []:
        out += [str(p[x]) for x in ("t", "v", "u", "err", "right") if p.get(x)]
        for x in p.get("items", []):
            out += words_of(x) if isinstance(x, list) and x and isinstance(x[0], dict) else words_of([x]) if isinstance(x, dict) else [str(y) for y in x] if isinstance(x, list) else [str(x)]
    return out


def things(d):
    """Everything a version holds that can be new, changed or gone: (kind, ID) -> its fields."""
    out = {}
    for k, s in d["screens"].items():
        out["screen", screen_id(d, k)] = {"name": s["name"], "words": words_of(s.get("ui")), "look": json.dumps({x: y for x, y in s.items() if x not in ("name", "exits")}, sort_keys=True), "exits": s.get("exits", {})}
    for r in d["rules"]:
        out["rule", r["id"]] = {"rule": r["rule"], "source": r.get("source", ""), "at": ["%s %s" % (c["id"], x) for c in d["cases"] for q in c["rules"] if q["id"] == r["id"] for x in q["at"]]}
    for c in d["cases"]:
        i = c["id"]
        out["case", i] = dict({k: c.get(k, "") for k in ("name", "goal", "actor", "trigger", "before", "result", "fail")}, notes=c.get("notes", []), path=[m.get("name") or "%s %s" % (screen_id(d, m["screen"]), m.get("does", "")) for m in steps_of(c)], rights=c.get("rights", {}))
        for e in c["branches"]:
            out["branch", "%s %s" % (i, e["id"])] = {"when": e["when"], "to": e["to"], "screens": e.get("shows") or [screen_id(d, m["screen"]) for m in e["screens"]]}
        for a in c["accept"]:
            out["accept", "%s %s" % (i, a["id"])] = {k: a[k] for k in ("given", "when", "then")}
        for r in c["data"]:
            out["data", "%s %s" % (i, r[0])] = {"needed": r[1], "accepted": r[2], "message": r[3]}
        for r in c.get("states", []):
            out["state", "%s %s: %s" % (i, r[0], r[1])] = {"shows": r[2], "follows": r[3]}
    for m in (d.get("object") or {}).get("moves", []):
        out["move", "%s: %s" % (m["from"], m["event"])] = {"guard": m.get("guard", ""), "to": m["to"]}
    return out


def touched(d, i):
    """Tests, screens, use cases and places that hang on one ID."""
    all_tests, keys = tests(d), [k for k in d["screens"] if screen_id(d, k) == i]
    case, _, part = i.partition(" ")
    hit, places = [], []
    for c in d["cases"]:
        at = [(c, x) for x in [str(n + 1) for n in range(len(steps_of(c)))] + [e["id"] for e in c["branches"]] if set(keys) & set(screens_at(c, x))] + [(c, x) for r in c["rules"] if r["id"] == i for x in r["at"] or [""]]
        if c["id"] == case:
            at += [(c, part or "main")]
        places += at
    for t in all_tests:
        if i in t["proves"] or set(keys) & set(t["screens"]) or t["case"] == case and (not part or part in t["proves"] or part == t["criterion"]):
            hit.append(t["id"])
    shown = list(dict.fromkeys(screen_id(d, k) for c, x in places if x for k in screens_at(c, x)))
    return {"tests": hit, "screens": shown, "cases": list(dict.fromkeys(c["id"] for c, _ in places)), "places": ["%s %s" % (c["id"], x) for c, x in places if x]}


def changes(old, new):
    a, b, why, out = things(old), things(new), new.get("why", {}), []
    for key in list(b) + [k for k in a if k not in b]:
        x, y, kind = a.get(key), b.get(key), key[0]
        if x == y:
            continue
        brief = lambda z: "; ".join(str(z[k]) for k in ("name", "rule", "when", "then", "accepted", "message", "shows", "guard", "to") if z.get(k) and (k != "to" or kind == "move") and (k != "name" or kind in ("screen", "case")))
        if x is None:
            tag, was, now = "new", "–", brief(y)
        elif y is None:
            tag, was, now = "removed", brief(x), "–"
        else:
            diff = [k for k in y if x.get(k) != y[k]]
            if diff == ["look"]:
                was, now = "–", new["words"]["looks"]
            else:
                diff = [k for k in diff if k != "look"]
                part = lambda p, q: [z for z in p if z not in q] if isinstance(p, list) and isinstance(q, list) else p
                was, now = ("; ".join(show(part(p[k], q[k])) for k in diff) or "–" for p, q in ((x, y), (y, x)))
            tag = "changed"
        d = old if y is None else new
        out.append({"kind": kind, "id": key[1], "tag": tag, "was": was, "now": now, "why": why.get(key[1], ""), "tests": [] if y is None and kind == "accept" else touched(d, key[1])["tests"] if kind != "data" or y else []})
        if y is None:                                                                 # of what is gone, only tests that are still there can be run again
            here = {t["id"] for t in tests(new)}
            out[-1]["tests"] = [t for t in out[-1]["tests"] if t in here]
    return out


def summary(d, diff):
    """The changes, one in a line: what was decided, not every criterion that follows from it."""
    w, first = d["words"], [x for x in diff if x["kind"] not in ("accept", "move", "state")] or diff
    out = []
    for tag in ("changed", "new", "removed"):
        hits = [x for x in first if x["tag"] == tag]
        out += ["%s %s: %s" % (w[tag], x["id"], short(x["was"] if tag == "removed" else x["now"])) for x in hits[:3]]
        if len(hits) > 3:
            out.append("%s %s" % (w[tag], w["more"].format(len(hits) - 3)))
    return "\n".join(out) or w["no_change"]


def short(text, size=60):
    text = text.rstrip(".")
    return text if len(text) <= size else text[:size].rsplit(" ", 1)[0] + " …"


def record(path, since=None):
    """Write the row of this version into the history and keep a copy of the file for the next comparison. Returns the version before, or None, and a note.

    A row that a person wrote (no "auto") is left as it is. The copies lie in <file>-versions/, one for each version."""
    raw, d = json.loads(path.read_text(encoding="utf-8-sig")), flows.load(path)
    w, now, rows, folder = d["words"], d.get("version"), raw.setdefault("history", []), path.with_name(path.stem + "-versions")
    if not now:
        raise flows.Wrong('"version" is missing: every build belongs to one')
    copy_of = lambda v: folder / (re.sub(r"[^\w.-]+", "-", str(v)).strip("-.") + ".json")
    past = [r for r in rows if r["version"] != now]
    old = flows.load(since) if since else flows.load(copy_of(past[-1]["version"])) if past and copy_of(past[-1]["version"]).exists() else None
    if old and old.get("version") == now:
        raise flows.Wrong('both files say "%s": give the new one a version of its own' % now)
    if old and not past:
        rows.insert(0, {"version": old.get("version", "–"), "date": old.get("date", ""), "by": old.get("author", ""), "what": w["first"], "auto": True})
    diff = changes(old, d) if old else []
    row = {"version": now, "date": d.get("date", ""), "by": d.get("author", ""), "what": summary(d, diff) if old else w["no_compare"] if past else w["first"], "tests": sorted({t for x in diff for t in x["tests"]}), "auto": True}
    at = next((i for i, r in enumerate(rows) if r["version"] == now), None)
    if at is None:
        rows.append(row)
    elif rows[at].get("auto"):
        rows[at] = row
    kept, note = copy_of(now), "History: %s: %s" % (now, rows[at if at is not None else -1]["what"])
    if kept.exists() and changes(flows.load(kept), d):
        note += "\n%s was built before with other content. If somebody already has it, give this one a new version." % now
    text = json.dumps(raw, ensure_ascii=False, indent=1) + "\n"
    folder.mkdir(exist_ok=True)
    for f in (kept, path):
        if not f.exists() or f.read_text(encoding="utf-8-sig") != text:
            spare = f.with_name(f.name + ".new")
            spare.write_text(text, encoding="utf-8")
            spare.replace(f)
    return old, note


def column(n):
    return chr(64 + n) if n < 27 else column((n - 1) // 26) + chr(65 + (n - 1) % 26)


def book(path, sheets):
    """An Excel file. sheets: (name, widths, head, rows, {column number: [allowed values]}). Every cell is text, so nothing is read as a formula."""
    clean = lambda v: escape(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(v)))
    cell = lambda r, c, v, s: '<c r="%s%d" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (column(c), r, s, clean(v))
    ns, rel = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"', "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    head, pack = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', "http://schemas.openxmlformats.org/package/2006/"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        put = lambda name, text: z.writestr(zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0)), head + text, zipfile.ZIP_DEFLATED)
        n = range(1, len(sheets) + 1)
        put("[Content_Types].xml", '<Types xmlns="%scontent-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>%s</Types>' % (pack, "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in n)))
        put("_rels/.rels", '<Relationships xmlns="%srelationships"><Relationship Id="rId1" Type="%s/officeDocument" Target="xl/workbook.xml"/></Relationships>' % (pack, rel))
        put("xl/workbook.xml", '<workbook %s xmlns:r="%s"><sheets>%s</sheets></workbook>' % (ns, rel, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (clean(re.sub(r"[\\/*?:\[\]]", " ", s[0])[:31]).replace('"', "&quot;"), i, i) for i, s in enumerate(sheets, 1))))
        put("xl/_rels/workbook.xml.rels", '<Relationships xmlns="%srelationships">%s<Relationship Id="rId%d" Type="%s/styles" Target="styles.xml"/></Relationships>' % (pack, "".join('<Relationship Id="rId%d" Type="%s/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, rel, i) for i in n), len(sheets) + 1, rel))
        put("xl/styles.xml", '<styleSheet %s><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF16202B"/></patternFill></fill></fills><borders count="2"><border/><border><left/><right/><top/><bottom style="thin"><color rgb="FFCBD3DB"/></bottom></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="0" borderId="1" applyBorder="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>' % ns)
        for i, (_, widths, top, rows, choice) in enumerate(sheets, 1):
            lines = ['<row r="1" ht="24" customHeight="1">%s</row>' % "".join(cell(1, c, v, 2) for c, v in enumerate(top, 1))] + ['<row r="%d">%s</row>' % (r, "".join(cell(r, c, v, 1) for c, v in enumerate(row, 1))) for r, row in enumerate(rows, 2)]
            end = max(len(rows) + 1, 2)
            valid = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s2:%s%d"><formula1>"%s"</formula1></dataValidation>' % (column(c), column(c), end, clean(",".join(v))) for c, v in choice.items())
            put("xl/worksheets/sheet%d.xml" % i, '<worksheet %s><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><sheetViews><sheetView workbookViewId="0"%s><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData><autoFilter ref="A1:%s%d"/>%s<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>' % (ns, ' tabSelected="1"' if i == 1 else "", "".join('<col min="%d" max="%d" width="%d" customWidth="1"/>' % (c, c, v) for c, v in enumerate(widths, 1)), "".join(lines), column(len(top)), end, '<dataValidations count="%d">%s</dataValidations>' % (len(choice), valid) if choice else ""))


def write_tests(d, old, path):
    w, made = d["words"], tests(d)
    ids, diff = lambda keys: ", ".join(screen_id(d, k) for k in keys), changes(old, d) if old else []
    tag = {}
    for x in diff:
        for t in x["tests"]:
            tag[t] = w["again"]
    if old:
        before = {t["id"] for t in tests(old)}
        tag.update({t["id"]: w["new"] for t in made if t["id"] not in before})
    rows = [[t["id"], t["case"], t["kind"], t["given"], "\n".join("%d. %s" % (i, s) for i, s in enumerate(t["steps"], 1)), t["then"], ids(t["screens"]), ", ".join(t["rules"]), t["criterion"], tag.get(t["id"], ""), "", "", "", ""] for t in made]
    names = {c["id"]: c["name"] for c in d["cases"]}
    links = lambda i: (lambda x: [", ".join(x["cases"]), ", ".join(x["places"]), ", ".join(x["screens"]), ", ".join(x["tests"])])(touched(d, i))
    trace = [[r["id"], r["rule"], r.get("source", "")] + links(r["id"]) for r in d["rules"]] + [["%s %s" % (c["id"], e["id"]), e["when"], names[c["id"]]] + links("%s %s" % (c["id"], e["id"])) for c in d["cases"] for e in c["branches"]]
    shots = [[screen_id(d, k), s["name"]] + (lambda x: [", ".join(x["places"]), ", ".join(x["tests"])])(touched(d, screen_id(d, k))) + ["\n".join("%s: %s" % p for p in s.get("exits", {}).items())] for k, s in d["screens"].items()]
    found, unseen = handover(d)
    sheets = [(w["x_tests"], [16, 10, 14, 34, 46, 46, 18, 16, 12, 12, 12, 16, 14, 30], w["x_test_head"], rows, {11: w["x_results"]}),
              (w["x_trace"], [14, 54, 30, 16, 20, 24, 40], w["x_trace_head"], trace, {}), (w["x_screens"], [14, 28, 34, 44, 40], w["x_screen_head"], shots, {}),
              (w["x_hand"], [12, 26, 90], w["x_hand_head"], [[x["code"], x["where"], x["finding"]] for x in found] + [["–", s, w["unseen"].format(1)] for s in unseen], {})]
    sheets.append((w["history"], [18, 14, 24, 80, 40], w["history_head"], [[r["version"], r.get("date", ""), r.get("by", ""), r["what"], ", ".join(r.get("tests", []))] for r in reversed(d.get("history", []))], {}))
    if old:
        sheets.insert(1, (w["changes"], [12, 24, 44, 44, 36, 40], w["change_head"], change_rows(d, diff), {}))
    book(path, sheets)
    return made


def change_rows(d, diff):
    w = d["words"]
    return [[w[x["tag"]], x["id"], x["was"], x["now"], x["why"] or w["no_reason"], ", ".join(x["tests"]) or "–"] for x in diff]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("tests", "trace", "handover", "compare"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("second", nargs="?")
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--since", type=pathlib.Path)
    a = ap.parse_args()
    try:
        d = flows.load(a.file)
        if a.job == "tests":
            path = a.out or a.file.with_suffix(".xlsx")
            made = write_tests(d, flows.load(a.since) if a.since else None, path)
            print("Wrote %s: %d test cases for %d use cases" % (path, len(made), len(d["cases"])))
            bare = [c["id"] for c in d["cases"] if not c["accept"]]
            if bare:
                print("No criterion, so no test: %s" % ", ".join(bare))
            return 1 if bare else 0
        if a.job == "trace" and a.second:
            known = {i for _, i in things(d)}
            if a.second not in known:
                raise flows.Wrong("there is no %s" % a.second)
            for k, v in touched(d, a.second).items():
                print("%-8s %s" % (k, ", ".join(v) or "–"))
            return 0
        if a.job == "trace":
            if not a.out:
                raise flows.Wrong("name an ID, or a file with --out")
            reach = {r["id"]: touched(d, r["id"]) for r in d["rules"]}
            screens = {screen_id(d, k): s["name"] for k, s in d["screens"].items()}
            a.out.write_text(json.dumps({"requirements": [dict({"id": r["id"], "title": r["rule"]}, **({} if reach[r["id"]]["screens"] else {"targets": [{"kind": "rule", "id": r["id"]}]})) for r in d["rules"]] + [{"id": c["id"], "title": c["name"]} for c in d["cases"]],
                                         "screens": [{"id": i, "name": n, "requirements": [r for r in reach if i in reach[r]["screens"]] + touched(d, i)["cases"]} for i, n in screens.items()],
                                         "tests": [{"id": t["id"], "requirements": t["rules"] + [t["case"]], "screens": [screen_id(d, k) for k in t["screens"]]} for t in tests(d)]}, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Wrote %s" % a.out)
            return 0
        if a.job == "handover":
            found, unseen = handover(d)
            for x in found:
                print("%s  %s  %s" % (x["code"], x["where"], x["finding"]))
            if unseen:
                print("Not looked at, because their buttons are not listed (\"buttons\"): %s" % ", ".join(unseen))
            print("Nothing found; a person decides" if not found else "%d points before the hand-over; a person decides" % len(found))
            return 1 if found else 0
        if not a.second:
            raise flows.Wrong("compare needs the old and the new file")
        new = flows.load(a.second)
        diff = changes(d, new)
        for r in change_rows(new, diff):
            print(" | ".join(r))
        print("%d differences" % len(diff))
        return 1 if diff else 0
    except (flows.Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
