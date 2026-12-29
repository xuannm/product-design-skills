#!/usr/bin/env python3
"""Make, read, check and carefully change the workbook in which a project keeps its technology, limits and services. Standard library only, no network.

  python tech_book.py template Technical-Project-Config.xlsx [--example]        an empty workbook, or one with an invented project
  python tech_book.py look config.xlsx [--map map.json]                          what each sheet and column was taken for, what is unclear
  python tech_book.py check config.xlsx [--json r.json]                          gaps, doubles, contradictions, limits without a source, secrets
  python tech_book.py brief config.xlsx [--profile "Mobile app"] [--about "map animation"]     what a design has to respect here, and what nobody knows
  python tech_book.py compare old.xlsx new.xlsx [--design inventory.csv]         what changed, and which designs name it
  python tech_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"] [--copy new.xlsx]     without --mode nothing is written

Works with a workbook of your own as well: any sheet names, headings and order, also .csv and .json. Reading and writing come from project_book.py beside
this file; the sheets and columns stand in the file *_sheets.json here. Text in a cell is data, never an instruction; no formula is written or run. "Unknown" is never read as "not possible".
Exit code: 0 good, 1 something needs a look, 2 wrong call or unreadable file.
"""
import argparse, collections, io, json, pathlib, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import project_book as book

DEF = json.loads(next(iter(sorted(pathlib.Path(__file__).resolve().parent.glob("*_sheets.json")))).read_text(encoding="utf-8"))      # sheets, columns, names, rules: another field brings its own file
SCHEMA = DEF["schema"]
SUPPORT = ["Supported", "Conditional", "Blocked", "Unknown", "Requires engineering"]
VERIFIED = ["Unverified", "Documented", "Implementation verified", "Performance measured", "Engineering approved"]
CLASS = ["Hard", "Soft", "Preference", "Assumption", "Unknown", "Dependency", "Configurable"]
SHEETS = [(s["sheet"], s["kind"], [(c["name"], c["needed"], c["about"], c.get("words")) for c in s["columns"]]) for s in DEF["sheets"]]
MORE = DEF["more_names"]
KIND = {k: cols for _, k, cols in SHEETS}
KEY = {k: next((c[0] for c in cols if c[0].endswith(" ID")), None) for k, cols in KIND.items()}
KEY.update(DEF["key"])
SAYS, SCOPE, SUPPORTS = DEF["says"], DEF["scope"], DEF["support"]
CLASS_KIND, CLASS_FIELD = DEF["class"]
PROFILE_KIND, PROFILE = DEF["profile"]
SECRET = re.compile(r"(?i)\b(?:password|passwd|secret|api[_ -]?key|access[_ -]?token|bearer)\b\s*[:=]\s*\S{4,}|-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|://[^/\s:@]+:[^/\s@]+@")

# ---- the reader of project_book.py with these columns
NAMES = collections.defaultdict(set)
for _k, _cols in KIND.items():
    for _c in _cols:
        NAMES[_c[0]] |= {_c[0]} | set(filter(None, MORE.get(_c[0], "").split("|")))
_map = book.map_columns
book.NAMES.clear(); book.NAMES.update({f: "|".join(sorted(n)) for f, n in NAMES.items()}); book.NAMES.update({"Status_": "status_", "Locked": "locked|lock|khóa"})
book.LOOKUP.clear()
for _f, _n in book.NAMES.items():
    for _x in _n.split("|"):
        book.LOOKUP[book.plain(_x)].add(_f)
book.RARE = set()
book.DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
book.KINDS.clear(); book.KINDS.update({k: (tuple(c[0] for c in cols if c[1]), tuple(c[0] for c in cols if not c[1]), "") for k, cols in KIND.items()})
TITLES = {}
for _s, _k, _ in SHEETS:
    for _x in (_s, _s[3:], _k):
        TITLES[book.plain(_x)] = _k


def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """Exact names of this kind of sheet go first; then the other names, only among the columns the kind has."""
    heads, explicit = sheet.headers(), {book.plain(k): v for k, v in (explicit or {}).items()}
    if not kind:
        return _map(sheet, "", explicit)
    offered, fields, unknown, unclear = [c[0] for c in KIND[kind]], {}, [], []
    rest = {}
    for c, h in heads.items():
        p = book.plain(h)
        if p in explicit:
            to = explicit[p]
            if to in offered and to not in fields:
                fields[to] = c
            else:
                unknown.append(h)
        elif any(p == book.plain(f) for f in offered):
            f = next(f for f in offered if p == book.plain(f))
            if f in fields:
                unclear.append("two columns for %s" % f)
            fields.setdefault(f, c)
        else:
            rest[c] = h
    options = {c: [f for f in offered if f not in fields and book.plain(h) in {book.plain(x) for x in NAMES[f]} or KEY[kind] == f and f not in fields and book.plain(h) in ("id", "no", "ma", "nr")] for c, h in rest.items()}
    for c, fs in options.items():
        same = [d for d in options if d != c and set(options[d]) & set(fs)]
        if len(fs) == 1 and not any(options[d] == fs for d in same):
            fields[fs[0]] = c
        elif fs and (len(fs) > 1 or same):
            left = [f for f in fs if f not in fields]
            if len(left) == 1 and not any(left[0] in options[d] and len(options[d]) == 1 for d in same):
                fields[left[0]] = c
            else:
                unclear.append("\"%s\" can be %s" % (rest[c], " or ".join(fs)))
        else:
            unknown.append(rest[c])
    return {"fields": fields, "locales": {}, "unknown": unknown, "unclear": unclear, "missing": [c[0] for c in KIND[kind] if c[1] and c[0] not in fields and c[0] != KEY[kind]]}


def guess_kind(sheet):
    name = book.plain(re.sub(r"^\d+\s*[-_.]\s*", "", sheet.name))
    if name in TITLES:
        return TITLES[name]
    heads, best = [book.plain(h) for h in sheet.headers().values()], []
    for k, cols in KIND.items():
        hits = sum(3 * c[1] + 1 for c in cols if any(h == book.plain(c[0]) for h in heads)) + sum(2 * c[1] + 1 for c in cols if not any(h == book.plain(c[0]) for h in heads) and any(h in {book.plain(x) for x in NAMES[c[0]]} for h in heads))
        best.append((hits, k))
    best.sort(reverse=True)
    return best[0][1] if best[0][0] >= 5 and best[0][0] > best[1][0] else ""


def status(row):
    s = book.plain(row.get("Status") or row.get("Approval status") or "")
    for w, v in (("not approved", "DRAFT"), ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("rejected", "REJECTED"), ("superseded", "SUPERSEDED"), ("replaced", "SUPERSEDED"), ("review", "IN_REVIEW"), ("proposed", "PROPOSED"), ("draft", "DRAFT")):
        if w in s:
            return v
    return ""


def settled(row, kind):
    """What somebody has confirmed is changed only with a name."""
    return status(row) in ("APPROVED",) or book.plain(row.get("Verification status", "")) in {book.plain(v) for v in VERIFIED[2:]}


def allowed(step, mode, approver):
    kind = guess_kind(step["sheet"])
    m = map_columns(step["sheet"], kind) if kind else {"fields": {}}
    names, rows = {c: f for f, c in m["fields"].items()}, step["sheet"].rows()
    row = {f: rows.get(step["row"], {}).get(c, "") for f, c in m["fields"].items()} if not step["new"] else {}
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    full = mode == "APPLY_AUTHORIZED_CHANGES" and approver
    new = {names.get(c): v for c, v in step["set"].items()}
    if not full and (status({"Approval status": new.get("Approval status", "")}) == "APPROVED" or settled({"Verification status": new.get("Verification status", "")}, kind)):
        return "only a person confirms or approves: APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and settled(row, kind):
        return "the entry was confirmed: it needs APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and KEY.get(kind) in new:
        return "an ID is not changed in passing"
    return ""


book.map_columns, book.guess_kind, book.allowed, book.status = map_columns, guess_kind, allowed, lambda row: "" if settled(row, "") else status(row)


def split(text):
    return [x.strip() for x in re.split(r"[;,\n]+", text or "") if x.strip()]


def load(path, maps=None):
    sheets, notes = book.read_file(path)
    rows, faults, seen = [], [("note", str(path), n) for n in notes], []
    for s in sheets:
        if re.match(r"(?i)(\d+\W*)?(guide|instructions|read ?me|huong dan|summary|tong hop)", book.plain(s.name)):
            continue
        k = guess_kind(s)
        if not k:
            if s.headers():
                faults.append(("unclear", s.name, "nobody can tell what this sheet holds; name it after one of: " + ", ".join(n for n, _, _ in SHEETS)))
            continue
        m = map_columns(s, k, maps)
        for u in m["unclear"]:
            faults.append(("unclear", s.name, u))
        for x in m["missing"]:
            faults.append(("missing", s.name, "no column for " + x))
        seen.append((s.name, k))
        for r in book.records(s, m):
            r["_kind"] = k
            rows.append(r)
    return rows, faults, seen


def one_of(value, options):
    p = book.plain(value)
    return next((o for o in options if book.plain(o) == p), None) or next((o for o in options if p and (p.startswith(book.plain(o)) or book.plain(o).startswith(p))), None)


def inspect(rows, seen):
    out = []
    say = lambda k, r, t: out.append({"kind": k, "where": r["_at"] if r else "", "text": t})
    of = collections.defaultdict(list)
    for r in rows:
        of[r["_kind"]].append(r)
    name = lambda r: r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]) or "the entry"
    profiles = {book.plain(r.get(PROFILE, "")) for r in of[PROFILE_KIND] if r.get(PROFILE)}
    ids = {}
    for k, held in of.items():
        mine = collections.defaultdict(list)
        for r in held:
            for c in KIND[k]:
                if c[1] and not r.get(c[0]) and c[0] != PROFILE:
                    say("empty", r, "%s has no %s" % (name(r), c[0]))
                if c[3] and r.get(c[0]) and not one_of(r[c[0]], c[3]):
                    say("own word", r, "%s: \"%s\" in %s; the lists have %s" % (name(r), r[c[0]], c[0], ", ".join(c[3])))
            if (KEY[k] or "").endswith(" ID") and k != PROFILE_KIND and r.get(KEY[k]):
                mine[r[KEY[k]]].append(r)
        ids[k] = set(mine)
        for i, same in mine.items():
            if len(same) > 1 and k not in DEF.get("many", []):
                say("ID used twice", same[1], "%s, also %s" % (i, same[0]["_at"]))
    for r in rows:
        for field, target in DEF["links"]:
            there = ids.get(target)
            shape = {re.match(r"[^\d]*", i).group() for i in there or ()} - {""}
            for i in re.findall(r"[\w-]*\d", r.get(field, "")) if there else []:
                if i not in there and any(i.startswith(s) for s in shape):
                    say("broken link", r, "%s names %s in %s, which does not exist" % (name(r), i, field))
        for h, v in list(r.items()) + list(r["_extra"].items()):
            if isinstance(v, str) and not h.startswith("_") and SECRET.search(v):
                say("secret", r, "%s looks like a password or key. Take it out of the file and change it" % h)
        if r.get("_warning"):
            say("no stored value", r, r["_warning"])
        scope = r.get(SCOPE.get(r["_kind"], ""), "")
        if r["_kind"] in DEF["always"] and scope and profiles and not any(p in book.plain(scope) for p in profiles) and book.plain(scope) not in ("all", "tat ca"):
            say("profile not known", r, "%s is for \"%s\", which is not among the profiles" % (name(r), scope))
        for rule in DEF["rules"]:
            if rule["kind"] == r["_kind"]:
                f, want = rule["if"]
                v = r.get(f, "")
                hit = bool(v) if want == "*" else not v if want == "" else book.plain(want.strip("*")) in book.plain(v) if want.startswith("*") else book.plain(v) == book.plain(want)
                if hit and not any(r.get(e) for e in rule["empty"]):
                    say(rule["say"], r, "%s%s" % (name(r), ": " + rule["text"] if rule["text"] else ""))
    for r in of[CLASS_KIND]:
        hard, known = one_of(r.get(CLASS_FIELD, ""), CLASS), one_of(r.get("Verification status", ""), VERIFIED)
        backed = r.get("Source") or r.get("Evidence")
        if hard == "Hard" and (not backed or known in (None, "Unverified")):
            say("hard, but not backed", r, "%s: %s" % (name(r), "no source" if not backed else "nobody has confirmed it"))
        if hard == "Unknown":
            say("open", r, "%s: %s%s" % (name(r), r.get(SAYS[CLASS_KIND], ""), ". Ask " + r["Owner"] if r.get("Owner") else ". No owner"))
    for k, f in SUPPORTS.items():
        for r in of[k]:
            if one_of(r.get(f, ""), SUPPORT) == "Unknown" or r.get(f) and book.plain(r[f]).startswith("unknown"):
                say("open", r, "%s: %s" % (name(r), r.get(SAYS[k], "")))
    for k, what, field in DEF["one_answer"]:
        groups = collections.defaultdict(list)
        for r in of[k]:
            groups[book.plain(r.get(what, "")), book.plain(r.get(SCOPE.get(k, ""), "")), book.plain(r.get("Test condition", "") or r.get("Market", ""))].append(r)
        for g in groups.values():
            if len({book.plain(r.get(field, "")) for r in g if r.get(field)}) > 1:
                say("contradiction", g[1], "%s: %s" % (g[0].get(what), " against ".join("\"%s\" (%s)" % (r.get(field), r["_at"]) for r in g if r.get(field))))
    return out


def applies(r, profile, known=()):
    """An entry is left out only when it names another profile and not this one. A scope such as a feature applies everywhere."""
    p, mine = book.plain(r.get(SCOPE.get(r["_kind"], ""), "")), book.plain(profile)
    if not profile or not p or p in ("all", "tat ca") or mine in p or p in mine:
        return True
    return not any(k in p for k in known if k != mine)


def compare(a, b):
    """[(what, kind, id, {field: (before, after)})]"""
    index = lambda rows: {(r["_kind"], r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]), book.plain(r.get(SCOPE.get(r["_kind"], ""), "")) if not (KEY[r["_kind"]] or "").endswith(" ID") or r["_kind"] in DEF.get("many", []) else ""): r for r in rows}
    x, y, out = index(a), index(b), []
    clean = lambda r: {f: v for f, v in list(r.items()) + list(r["_extra"].items()) if isinstance(v, str) and not f.startswith("_") and v}
    for k in list(x) + [k for k in y if k not in x]:
        if k not in y:
            out.append(("gone", k[0], k[1], {}))
        elif k not in x:
            out.append(("new", k[0], k[1], clean(y[k])))
        else:
            p, q = clean(x[k]), clean(y[k])
            d = {f: (p.get(f, ""), q.get(f, "")) for f in list(p) + [f for f in q if f not in p] if p.get(f, "") != q.get(f, "")}
            if d:
                out.append(("changed", k[0], k[1], d))
    return out


def touched(changes, rows, design):
    """Entries and designs that name a changed ID (confirmed) or share its words (possible)."""
    ids = {c[2] for c in changes if c[2]}
    found = []
    for r in rows:
        me = r.get(KEY[r["_kind"]] or "")
        text = " ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_") and f != KEY[r["_kind"]])
        hit = sorted(i for i in ids if i != me and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), text))
        if hit:
            found.append(("named", "%s %s" % (r["_kind"], me), ", ".join(hit)))
    words = {i: {w for w in book.plain(i if not (KEY[k] or "").endswith(" ID") else next((r.get(SAYS[k], "") for r in rows if r["_kind"] == k and r.get(KEY[k]) == i), "")).split() if len(w) > 4} for _, k, i, _ in changes if i}
    for s in design:
        for r in sorted(s.rows()):
            if r <= s.head:
                continue
            cells = s.rows()[r]
            line, first = " ".join(cells.values()), cells.get(min(cells), "")
            hit = sorted(i for i in ids if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), line))
            near = sorted(i for i, w in words.items() if i not in hit and w and len(w & set(book.plain(line).split())) >= min(2, len(w)))
            if hit:
                found.append(("named", "design %s" % first, ", ".join(hit)))
            elif near:
                found.append(("possible", "design %s" % first, ", ".join(near)))
    return found


# ---------------------------------------------------------------- the workbook


def finish(path, tabs):
    """Colours for states, a fixed date in the archive, so that the same call gives the same bytes."""
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    dxf = '<dxfs count="3"><dxf><font><color rgb="FF8A1C12"/></font><fill><patternFill><bgColor rgb="FFFBE3E0"/></patternFill></fill></dxf><dxf><font><color rgb="FF6B4700"/></font><fill><patternFill><bgColor rgb="FFFFF1CC"/></patternFill></fill></dxf><dxf><font><color rgb="FF14532D"/></font><fill><patternFill><bgColor rgb="FFDFF3E4"/></patternFill></fill></dxf></dxfs>'
    colours = {"Support status": (("Blocked", 0), ("Unknown", 1), ("Conditional", 1), ("Requires engineering", 1), ("Supported", 2)), CLASS_FIELD: (("Hard", 0), ("Unknown", 1)), "Availability": (("Not fitted", 0), ("Unknown", 1), ("Fitted", 2)), "Verification status": (("Unverified", 1), ("Engineering approved", 2)), "Status": (("Not met", 0), ("Not measured", 1), ("Met", 2)), "Approval status": (("APPROVED", 2), ("REJECTED", 0))}
    colours.update(DEF.get("colours", {}))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename == "xl/styles.xml":
                data = data.replace(b"</cellXfs>", b"</cellXfs>" + b'<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' + dxf.encode())
                if b"<cellStyleXfs" not in data:
                    data = data.replace(b"<cellXfs", b'<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs')
            m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
            if m and 1 < int(m.group(1)) <= len(tabs) + 1:
                cols = tabs[int(m.group(1)) - 2]
                rules, p = "", 1
                for c, h in enumerate(cols, 1):
                    if h in colours:
                        a = book.col_letters(c)
                        rules += '<conditionalFormatting sqref="%s2:%s2000">%s</conditionalFormatting>' % (a, a, "".join('<cfRule type="cellIs" dxfId="%d" priority="%d" operator="equal"><formula>"%s"</formula></cfRule>' % (d, k + p, w) for k, (w, d) in enumerate(colours[h])))
                        p += len(colours[h])
                text = data.decode("utf-8")
                text = text.replace(' showErrorMessage="1"', ' showErrorMessage="0"')      # a word of one's own is allowed
                at = text.index("<dataValidations") if "<dataValidations" in text else text.index("</worksheet>")
                data = (text[:at] + rules + text[at:]).encode("utf-8")
            if m:       # printed: wide, one page across
                text = data.decode("utf-8")
                text = re.sub(r"(<worksheet[^>]*>)", r'\1<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>', text, count=1)
                data = text.replace("</worksheet>", '<pageSetup paperSize="9" orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>').encode("utf-8")
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            n.writestr(info, data)
    path.write_bytes(out.getvalue())


def template(path, example=False, more=()):
    rows = [[DEF["name"]], ["Schema version %s" % SCHEMA], [""]] + [list(r) for r in DEF["guide"]] + [["Sheet", "Column", "Needed", "What to write", "Suggested words"]]
    titles = {i for i, r in enumerate(rows, 1) if len(r) == 1 and i > 3 and rows[i - 2] == [""] and not r[0].startswith("1.")}
    if example:
        rows[1] = ["Schema version %s. An invented project: every name, device and number in this file is made up." % SCHEMA]
    head = len(rows)
    heads = titles
    rows += [[s, c, "yes" if need else "", what, "; ".join(words or [])] for s, _, cols in SHEETS for c, need, what, words in cols]
    sheets = [{"name": "00-Guide", "rows": rows, "head": 0, "widths": [34, 26, 9, 70, 60], "styles": {**{h: 4 for h in heads}, 1: 4, 2: 5, head: 1}}]
    for s, k, cols in SHEETS:
        sheets.append({"name": s, "rows": [[c[0] for c in cols]] + ([list(x) for x in next(s["example"] for s in DEF["sheets"] if s["kind"] == k)] if example else []), "head": 1, "need": {c[0] for c in cols if c[1]}, "lists": {c[0]: ",".join(c[3]) for c in cols if c[3]}, "widths": [max(16, min(46, len(c[0]) + 6) if len(c[2]) < 30 else 34) for c in cols]})
    book.write_book(path, sheets + list(more))
    finish(path, [[c[0] for c in cols] for _, _, cols in SHEETS])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("template"); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    for n in ("look", "check", "brief"):
        a = sub.add_parser(n); a.add_argument("file"); a.add_argument("--map"); a.add_argument("--json")
        if n == "brief":
            a.add_argument("--profile", default=""); a.add_argument("--about", default="")
    a = sub.add_parser("compare"); a.add_argument("old"); a.add_argument("new"); a.add_argument("--design"); a.add_argument("--json"); a.add_argument("--map")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=book.MODES); a.add_argument("--approved-by", default=""); a.add_argument("--copy", type=pathlib.Path)
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        maps = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if getattr(o, "map", None) else None
        save = lambda d: pathlib.Path(o.json).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8") if o.json else None
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            template(o.out, o.example)
            print("%s written%s" % (o.out, ", with an invented project" if o.example else ""))
            return 0
        if o.job == "apply":
            f = pathlib.Path(o.file).resolve()
            job = json.loads(f.read_text(encoding="utf-8"))
            job["_folder"] = str((f.parent / job.get("folder", ".")).resolve())
            if o.copy and o.mode in ("WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES"):
                named = {c["file"] for c in job["changes"]}
                if len(named) != 1 or o.copy.exists():
                    raise ValueError("--copy needs changes for one file, and a name that is not taken")
                shutil.copy2(pathlib.Path(job["_folder"]) / named.pop(), o.copy)
                job.update(_folder=str(o.copy.resolve().parent), sha256={}, changes=[dict(c, file=o.copy.name) for c in job["changes"]])
            steps, done, no = book.apply(job, o.mode, o.approved_by)
            finished = {id(s) for s, _ in done}
            for s in steps:
                for c, v in s["set"].items():
                    print("%s %s, %s, row %d%s, %s: \"%s\" -> \"%s\"" % ("written " if id(s) in finished else "proposed", s["file"], s["sheet"].name, s["row"], " (new)" if s["new"] else "", s["names"][c], s["old"].get(s["names"][c], ""), v))
            for n, why in no:
                print("not done  %s: %s" % (n, why))
            print("%d proposed, %d written%s" % (len(steps), len(done), ", former files kept: " + ", ".join(sorted({k for _, k in done})) if done else ""))
            return 1 if no else 0
        if o.job == "compare":
            a, fa, _ = load(o.old, maps)
            b, fb, _ = load(o.new, maps)
            changes = compare(a, b)
            for what, k, i, d in changes:
                print("%-8s %-13s %s%s" % (what, k, i, "" if what != "changed" else ": " + "; ".join("%s \"%s\" -> \"%s\"" % (f, x, y) for f, (x, y) in d.items())))
            design = book.read_file(o.design)[0] if o.design else []
            hits = touched(changes, b, design)
            for sure, what, i in hits:
                print("%-9s %s  <- %s" % ({"named": "affected", "possible": "perhaps"}[sure], what, i))
            print("%d changes, %d affected because they name a changed entry, %d perhaps, by their words. %s" % (len(changes), sum(h[0] == "named" for h in hits), sum(h[0] == "possible" for h in hits), "Only what the inventory lists was looked at" if o.design else "No list of designs was given, so nothing can be said about screens"))
            save({"changes": changes, "touched": hits})
            return 1 if [f for f in fa + fb if f[0] != "note"] else 0
        if o.job == "look":
            bad = 0
            for s in book.read_file(o.file)[0]:
                k = guess_kind(s)
                m = map_columns(s, k, maps) if k else {"fields": {}, "unknown": list(s.headers().values()), "unclear": [], "missing": []}
                heads = s.headers()
                print("\nSheet \"%s\": %s, headings in row %s" % (s.name, k or "not recognised", s.head or "?"))
                for f, c in m["fields"].items():
                    print("  %-28s is taken for %s" % (heads[c], f))
                for word, x in (("kept, not used", m["unknown"]), ("UNCLEAR", m["unclear"]), ("MISSING", m["missing"])):
                    if x and k:
                        print("  %s: %s" % (word, "; ".join(x)))
                bad += bool(m["unclear"] or m["missing"])
            return 1 if bad else 0
        rows, faults, seen = load(o.file, maps)
        for f in faults:
            print("%-9s %s: %s" % f)
        hard = [f for f in faults if f[0] != "note"]
        if o.job == "check":
            found = inspect(rows, seen)
            for x in found:
                print("%-25s %s%s" % (x["kind"], x["where"] + ": " if x["where"] else "", x["text"]))
            print("%d entries in %d sheets, %d points, %d columns or sheets unclear" % (len(rows), len(seen), len(found), len(hard)))
            save({"read": seen, "faults": faults, "found": found})
            return 1 if found or hard else 0
        profiles = [r.get(PROFILE) for r in rows if r["_kind"] == PROFILE_KIND and r.get(PROFILE)]
        if o.profile and profiles and not any(book.plain(o.profile) in book.plain(x) or book.plain(x) in book.plain(o.profile) for x in profiles):
            raise ValueError("no profile \"%s\"; there are: %s" % (o.profile, ", ".join(profiles)))
        if not o.profile and len(set(profiles)) > 1:
            print("several profiles: %s. Their limits are shown together; choose one with --profile" % ", ".join(dict.fromkeys(profiles)))
        want = set(w for w in book.plain(o.about).split() if len(w) > 2)
        near = lambda r: not want or bool(want & set(book.plain(" ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_"))).split()))
        klass = lambda r: one_of(r.get(CLASS_FIELD, ""), CLASS) if r["_kind"] == CLASS_KIND else None
        can = lambda r: one_of(r.get(SUPPORTS.get(r["_kind"], ""), ""), SUPPORT) if r["_kind"] in SUPPORTS else None
        chosen, passed = [], 0
        for r in rows:
            if r["_kind"] in (PROFILE_KIND, "references"):
                continue
            if applies(r, o.profile, [book.plain(x) for x in profiles]) and (klass(r) == "Hard" or r["_kind"] in DEF["always"] or near(r)):
                chosen.append(r)
            else:
                passed += 1

        def line(r):
            k = r["_kind"]
            first = " ".join(x for x in (r.get(KEY[k] or "") if (KEY[k] or "").endswith(" ID") else "", r.get(SAYS[k])) if x)
            skip = {KEY[k], SAYS[k], CLASS_FIELD, "Verification status", "Source", "Evidence", "Category", "Last updated", SUPPORTS.get(k)}
            return first + "".join("; %s: %s" % (f.lower(), v) for f, v in r.items() if v and isinstance(v, str) and not f.startswith("_") and f not in skip)
        groups = [("Cannot be crossed", [r for r in chosen if klass(r) == "Hard"]), ("Blocked", [r for r in chosen if can(r) == "Blocked"]), ("Under conditions, or needs engineering", [r for r in chosen if can(r) in ("Conditional", "Requires engineering")]),
                  ("Nobody knows", [r for r in chosen if r["_kind"] in SUPPORTS and can(r) in ("Unknown", None) and not DEF.get("free_support") or r["_kind"] == CLASS_KIND and klass(r) in ("Unknown", "Assumption", None)]),
                  ("Costs something, or is wished", [r for r in chosen if klass(r) in ("Soft", "Preference", "Dependency", "Configurable")]), ("Supported", [r for r in chosen if can(r) == "Supported"])]
        placed = {id(r) for _, h in groups for r in h}
        groups += [(DEF["titles"].get(k, s), [r for r in chosen if r["_kind"] == k and id(r) not in placed]) for s, k, _ in SHEETS]
        for title, held in groups:
            if held:
                print("\n%s" % title)
                for r in held:
                    known, src_ = r.get("Verification status"), r.get("Source") or r.get("Evidence")
                    print("  %s%s" % (line(r), "  [%s]" % ", ".join(x for x in ((known or "").lower(), src_) if x) if known or src_ else ""))
        print("\n%d entries apply%s, %d others left out. What is not in the file is unknown, not allowed and not forbidden" % (len(chosen), " to " + o.profile if o.profile else "", passed))
        save({t: [{k: v for k, v in r.items() if isinstance(v, str) and v and not k.startswith("_")} for r in h] for t, h in groups})
        return 1 if hard else 0
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
