#!/usr/bin/env python3
"""Check quotations, people and links of an analysis against its sources. Standard library only, no network, changes no file.

  python evidence_check.py answer.md --sources notes/ [more files] [--ids "P\\d+"] [--json report.json]
  python evidence_check.py register.csv --sources notes/            (.csv or .json with a list of records)

Sources: text files (.md .txt .csv .tsv .json .vtt .srt), and .docx. Other files are named as not read.
A quotation is a passage of three words or more in quotation marks, or a Markdown quote that ends with the code of a person. It is found when its letters stand in one source, whatever
the case, the line breaks and the kind of quotation marks; [...] and "…" may leave words out, [added words] are skipped.
What it cannot see: whether a true quotation is used for something its speaker did not mean.
Exit code: 0 nothing found, 1 something found, 2 wrong call or unreadable input.
"""
import argparse, collections, csv, difflib, io, json, pathlib, re, sys, unicodedata, zipfile

TEXTS = {".md", ".txt", ".csv", ".tsv", ".json", ".vtt", ".srt", ".yaml", ".yml"}
QUOTES = [("“", "”"), ("„", "“"), ("„", "”"), ("«", "»"), ("「", "」"), ('"', '"')]
FIELDS = {"id": ("evidence id", "id", "ev id"), "source": ("source id", "source", "file", "study"), "who": ("participant", "participant id", "person", "respondent"),
          "kind": ("kind", "kind of statement", "type of statement"), "words": ("words or observation", "words", "quotation", "quote", "original", "verbatim", "observation"),
          "session": ("session id", "session"), "themes": ("themes", "theme", "associated themes"), "against": ("contradicted by", "contradicts", "contradictory evidence", "counterevidence")}


def flat(text):
    """Letters and digits only, so that marks, breaks and signs of layout do not decide."""
    text = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(re.sub(r"[\W_]+", " ", text).split())


def read_docx(path):
    with zipfile.ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > 50_000_000:
            raise ValueError("%s unpacks to more than 50 MB" % path)
        xml = z.read(info).decode("utf-8", "replace")
    if "<!DOCTYPE" in xml[:2000] or "<!ENTITY" in xml:
        raise ValueError("%s holds a document type and is not read" % path)
    out = [re.sub(r"<[^>]+>", "", re.sub(r"<w:tab/>|<w:br/>", " ", p)) for p in re.split(r"</w:p>", xml)]
    text = "\n".join(out)
    for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
        text = text.replace(a, b)
    return text


def read_sources(paths, own):
    files, unread = {}, []
    for p in map(pathlib.Path, paths):
        if not p.exists():
            raise ValueError("%s is not there" % p)
        for f in sorted(x for x in p.rglob("*") if x.is_file() and not x.name.startswith(".")) if p.is_dir() else [p]:
            if f.resolve() == own.resolve():
                continue
            try:
                if f.suffix.lower() in TEXTS:
                    files[str(f)] = f.read_text(encoding="utf-8-sig")
                elif f.suffix.lower() == ".docx":
                    files[str(f)] = read_docx(f)
                else:
                    unread.append("%s: this kind of file is not read" % f)
            except (OSError, UnicodeDecodeError, ValueError, KeyError, zipfile.BadZipFile) as e:
                unread.append("%s: %s" % (f, e))
    return files, unread


def quotations(text, ids):
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", " ", text)
    found, seen = [], set()

    def add(at, q):
        q = " ".join(q.split())
        if len(flat(q).split()) >= 3 and (at, flat(q)) not in seen:
            seen.add((at, flat(q)))
            found.append((at, q))
    for a, b in QUOTES:
        for m in re.finditer(re.escape(a) + r"((?:(?!\n\s*\n)[^" + re.escape(a + b) + r"]){3,}?)" + re.escape(b), text):
            add(text.count("\n", 0, m.start()) + 1, m.group(1))
    for i, line in enumerate(text.split("\n"), 1):
        m = re.match(r"\s*>\s*(.+?)[\s,–—(-]+(?:%s)\)?[\s.*_]*$" % ids, line)      # without a person it is a draft text, not a quotation
        if m and not any(a in m.group(1) for a, _ in QUOTES):
            add(i, m.group(1))
    return sorted(found)


def pieces(quote):
    parts = re.split(r"\[\s*(?:…|\.{3})\s*\]|…|\.{3,}|\[[^\]]*\]", quote)
    return [x for x in (flat(p) for p in parts) if x]


def look(quote, sources):
    """(file or None, nearest passage)"""
    want = pieces(quote)
    for name, text in sources.items():
        at = 0
        for w in want:
            at = (" " + text + " ").find(" " + w + " ", at)
            if at < 0:
                break
            at += len(w)
        else:
            if want:
                return name, ""
    whole, best = " ".join(want).split(), (0, "", "")
    for name, text in sources.items():
        words = text.split()
        n = len(whole)
        rare = set(whole)
        for i in range(0, max(1, len(words) - n + 1), max(1, n // 4)):
            piece = words[i:i + n]
            if len(rare & set(piece)) * 2 < len(rare):
                continue
            r = difflib.SequenceMatcher(None, whole, piece).ratio()
            if r > best[0]:
                best = (r, name, " ".join(piece))
    return None, "%s: %s" % (pathlib.Path(best[1]).name, best[2]) if best[0] >= 0.5 else ""


def records(path):
    raw = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        rows = data if isinstance(data, list) else next((v for v in data.values() if isinstance(v, list)), [])
        if not all(isinstance(r, dict) for r in rows):
            raise ValueError("%s: a list of records is needed" % path)
    else:
        first = raw.split("\n", 1)[0]
        rows = list(csv.DictReader(io.StringIO(raw), delimiter=";" if first.count(";") > first.count(",") else ","))
    heads = list(dict.fromkeys(k for r in rows for k in r if k))
    cols = {f: next((h for n in names for h in heads if flat(h) == n), None) for f, names in FIELDS.items()}
    get = lambda r, f: "; ".join(map(str, r.get(cols[f]))) if cols[f] and isinstance(r.get(cols[f]), list) else str(r.get(cols[f]) or "").strip() if cols[f] else ""
    return rows, cols, get


def check_register(path, flats, say):
    rows, cols, get = records(path)
    if not cols["id"]:
        raise ValueError("%s: no column for the evidence ID; columns: %s" % (path, ", ".join(k for r in rows[:1] for k in r)))
    ids, words, themes = collections.Counter(get(r, "id") for r in rows), collections.defaultdict(list), collections.defaultdict(lambda: [set(), 0, 0, set(), set()])
    for i, n in ids.items():
        if not i:
            say("missing ID", "%d records" % n)
        elif n > 1:
            say("ID used twice", i)
    n_quotes = 0
    for r in rows:
        me, q, kind = get(r, "id") or "(no ID)", get(r, "words"), flat(get(r, "kind"))
        if not get(r, "source"):
            say("no source", me)
        verbatim = kind in ("verbatim", "quotation", "quote", "verbatim quotation") or not kind and q[:1] in "\"“„«「" and q[:1]
        if verbatim:
            n_quotes += 1
            q = q.strip("\"“”„«»「」")
            where, near = look(q, flats)
            if q and not where:
                say("quotation not in the sources", "%s \"%s\"%s" % (me, q, "; nearest: " + near if near else ""))
            if not q:
                say("no words", me)
        if q:
            words[get(r, "who"), flat(q)].append(me)
        for other in re.findall(r"[^\s;,]+", get(r, "against")):
            if other not in ids:
                say("link to evidence that does not exist", "%s -> %s" % (me, other))
        for t in filter(None, (x.strip() for x in re.split(r"[;,|]", get(r, "themes")))):
            themes[t][1] += 1
            for at, field in ((3, "source"), (4, "session")):
                if get(r, field):
                    themes[t][at].add(get(r, field))
            if get(r, "who") and flat(get(r, "who")) not in ("unknown", "not stated"):
                themes[t][0].add(get(r, "who"))
            else:
                themes[t][2] += 1
    for (who, _), same in words.items():
        if len(same) > 1:
            say("the same words twice", "%s%s: count once" % (", ".join(same), " (%s)" % who if who else ""))
    counts = {t: {"participants": len(p), "sources": len(s), "sessions": len(m) if cols["session"] else None, "records": n, "without a participant": u} for t, (p, n, u, s, m) in themes.items()}
    return n_quotes, counts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--sources", nargs="+", required=True)
    ap.add_argument("--ids", default=r"P(?:V|T)?\d{1,3}", help="form of the codes for people")
    ap.add_argument("--json", type=pathlib.Path)
    try:
        a = ap.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    found = []
    say = lambda kind, text: found.append({"kind": kind, "text": text})
    try:
        sources, unread = read_sources(a.sources, a.file)
        if not sources:
            raise ValueError("no source could be read")
        flats, counts = {k: flat(v) for k, v in sources.items()}, {}
        if a.file.suffix.lower() in (".csv", ".json"):
            n, counts = check_register(a.file, flats, say)
        else:
            text = a.file.read_text(encoding="utf-8-sig")
            quotes = quotations(text, a.ids)
            n = len(quotes)
            for line, q in quotes:
                where, near = look(q, flats)
                if not where:
                    say("quotation not in the sources", "line %d \"%s\"%s" % (line, q, "; nearest: " + near if near else ""))
            pattern = re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % a.ids)
            held = set(re.findall(pattern, "\n".join(pathlib.Path(k).stem + "\n" + t for k, t in sources.items()))) | {m for k in sources for m in re.findall(r"(?<![A-Za-z])(?:%s)(?!\d)" % a.ids, pathlib.Path(k).stem)}
            used = set(re.findall(pattern, text))
            if held:
                for p in sorted(used - held):
                    say("person who is in no source", p)
            if not n and not used:
                raise ValueError("%s holds no quotation and no person, so nothing was looked up. Evidence is not shown" % a.file)
            if used and not held:
                unread.append("the sources carry no codes such as %s: people were not checked" % sorted(used)[0])
    except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError, re.error) as e:
        print("cannot check: %s" % e)
        return 2
    for x in found:
        print("%-38s %s" % (x["kind"], x["text"]))
    for t, c in sorted(counts.items()):
        print("theme %s: %d participants, %d sources%s, %d records%s" % (t, c["participants"], c["sources"], "" if c["sessions"] is None else ", %d sessions" % c["sessions"], c["records"], ", %d without a participant" % c["without a participant"] if c["without a participant"] else ""))
    for u in unread:
        print("not checked: %s" % u)
    print("%d quotations looked up in %d sources, %d points found" % (n, len(sources), len(found)))
    if a.json:
        a.json.write_text(json.dumps({"quotations": n, "sources": sorted(sources), "found": found, "themes": counts, "not_checked": unread}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
