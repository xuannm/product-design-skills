#!/usr/bin/env python3
"""Prepare a transcript for analysis on this computer: numbered lines, times, speakers, codes instead of names, unclear places marked.
Standard library only, no network. The original is never changed. What it prints here holds no words and no names from the transcript.

  python transcript_prep.py look raw/talk.vtt --key private/key.json          writes key.json: the speakers and possible names, to be filled in by a person
  python transcript_prep.py make raw/talk.vtt --key private/key.json --out clean/P03.txt      writes the clean copy, and private/P03.review.txt with what a person has to look at

Reads .vtt, .srt, .txt, .md and .docx. In plain text a line may begin with a time, a speaker and a colon.
key.json: "speakers" (label in the transcript: INT, P03, ...), "names" (name: P03, [colleague 1], [city], ...), "ignore" (words that are no names). It joins codes and names: keep it apart.
What it cannot see: names nobody listed, names written wrongly, and stories by which somebody could be recognised. A person reads the clean copy before it goes anywhere.
Exit code: 0 done, 1 done but something is open, 2 wrong call or unreadable input.
"""
import argparse, collections, html, json, pathlib, re, sys, unicodedata, zipfile

TIME = r"(?:\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?"
UNCLEAR = re.compile(r"\[(?:inaudible|unintelligible|unclear|crosstalk|\?+)[^\]]*\]|\((?:inaudible|unintelligible|unclear|crosstalk|\?+)[^)]*\)|\?{3,}|_{3,}", re.I)
FOUND = (("[e-mail]", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")), ("[link]", re.compile(r"(?:https?://|www\.)\S+")), ("[number]", re.compile(r"(?<![\w])\+?\d(?:[\s().-]?\d){6,}(?!\w)")))
ALLOWED = re.compile(r"INT\d*|NOTE\d*|P\d{1,4}|\[[^\[\]\n]+\]")


class Bad(ValueError):
    pass


def docx(path):
    with zipfile.ZipFile(path) as z:
        info = z.getinfo("word/document.xml")
        if info.file_size > 50_000_000:
            raise Bad("the file unpacks to more than 50 MB")
        xml = z.read(info).decode("utf-8", "replace")
    if "<!DOCTYPE" in xml[:2000] or "<!ENTITY" in xml:
        raise Bad("the file holds a document type and is not read")
    return "\n".join(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<w:tab/>|<w:br/>", " ", p))) for p in re.split(r"</w:p>", xml))


def seconds(text):
    parts = [float(x) for x in text.replace(",", ".").split(":")]
    return sum(x * 60 ** i for i, x in enumerate(reversed(parts)))


def clock(s):
    return "--:--:--" if s is None else "%02d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60)


def speaker(text):
    m = re.match(r"\s*(?:<v(?:\.[^ >]*)?\s+([^>]+)>|\*{0,2}([^\W\d_][^:\n<>.?!,;]{0,39}?)\*{0,2}\s*:(?=\s|\*|$)\*{0,2})", text)
    return ((m.group(1) or m.group(2)).strip(), text[m.end():]) if m else (None, text)


def read(path):
    """[(start or None, end or None, speaker or None, text)]"""
    path = pathlib.Path(path)
    kind = path.suffix.lower()
    if kind not in (".vtt", ".srt", ".txt", ".md", ".docx"):
        raise Bad("this kind of file is not read: %s" % kind)
    text = unicodedata.normalize("NFC", docx(path) if kind == ".docx" else path.read_text(encoding="utf-8-sig")).replace("\r\n", "\n").replace("\r", "\n")
    out = []
    if kind in (".vtt", ".srt"):
        for block in re.split(r"\n\s*\n", text):
            lines = block.strip("\n").split("\n")
            at = next((i for i, x in enumerate(lines) if "-->" in x), None)
            if at is None:
                continue
            times = re.findall(TIME, lines[at])
            if len(times) < 2:
                raise Bad("a time cannot be read: block %d" % (len(out) + 1))
            start, end, last = seconds(times[0]), seconds(times[1]), None
            for x in lines[at + 1:]:
                who, words = speaker(x)
                words = " ".join(html.unescape(re.sub(r"</?[^>]*>", "", words)).split())
                if not words:
                    continue
                if who is None and last is not None:
                    s, e, w, t = out[last]
                    out[last] = (s, e, w, t + " " + words)
                else:
                    out.append((start, end, who, words))
                    last = len(out) - 1
    else:
        waiting = None                 # a line that holds only a time or a speaker belongs to the next one
        for x in text.split("\n"):
            m = re.match(r"\s*[\[(]?(%s)[\])]?\s*[-–]?\s*" % TIME, x)
            start = seconds(m.group(1)) if m else None
            who, words = speaker(x[m.end():] if m else x)
            if who is None and m is None:
                back = re.match(r"\s*([^\W\d_][^:\n.?!,;]{0,39}?)\s+[\[(]?(%s)[\])]?\s*$" % TIME, x)      # "Anna  00:01:02" on a line of its own
                if back:
                    who, start, words = back.group(1), seconds(back.group(2)), ""
            words = " ".join(words.split())
            if not words:
                if who or start is not None:
                    waiting = (start if start is not None else waiting and waiting[0], who or (waiting and waiting[1]))
                continue
            if waiting:
                start, who, waiting = start if start is not None else waiting[0], who or waiting[1], None
            if who is None and start is None and out and out[-1][2]:
                who = out[-1][2]
            out.append((start, None, who, words))
    if not out:
        raise Bad("no words were found in the file")
    return out


def candidates(turns, known):
    """Capitalised words inside a sentence, that is, possible names, with how often they occur."""
    n = collections.Counter()
    for *_, text in turns:
        for m in re.finditer(r"(?<![.!?…:\"“„]\s)(?<!^)(?<![\w'’-])([^\W\d_a-z][\w'’-]*(?:\s+[^\W\d_a-z][\w'’-]*)*)", text):
            w = m.group(1)
            if w[0].isupper() and len(w) > 1 and w.casefold() not in known:
                n[w] += 1
    return n


def load(path):
    try:
        key = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise Bad("the key is no valid JSON (line %d)" % e.lineno)
    if not isinstance(key, dict) or not isinstance(key.get("speakers"), dict) or not isinstance(key.get("names"), dict) or not isinstance(key.get("ignore", []), list):
        raise Bad("the key needs \"speakers\" and \"names\" as pairs, and \"ignore\" as a list")
    for part in ("speakers", "names"):
        for i, v in enumerate(key[part].values(), 1):
            if v and not (isinstance(v, str) and ALLOWED.fullmatch(v)):
                raise Bad("%s, entry %d: the replacement has to be a code such as P03 or INT, or a description in brackets such as [colleague 1]" % (part, i))
    return key


def inside(child, parent):
    return pathlib.Path(parent).resolve() in pathlib.Path(child).resolve().parents


def look(source, keyfile):
    turns, keyfile = read(source), pathlib.Path(keyfile)
    if keyfile.exists():
        raise Bad("the key exists already; it is not written over")
    who = collections.Counter(w for _, _, w, _ in turns if w)
    names = candidates(turns, {w.casefold() for w in who})
    keyfile.parent.mkdir(parents=True, exist_ok=True)
    keyfile.write_text(json.dumps({"speakers": {w: "" for w in who}, "names": {w: "" for w, _ in names.most_common()}, "ignore": []}, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Key written. To be filled in by a person: %d speakers, %d possible names. Move what is no name to \"ignore\"; add names in lower case and names that are missing." % (len(who), len(names)))
    if any(w is None for _, _, w, _ in turns):
        print("%d passages have no speaker." % sum(w is None for _, _, w, _ in turns))
    return 0


def make(source, keyfile, target, pause=5.0):
    turns, key, target = read(source), load(keyfile), pathlib.Path(target)
    if target.exists():
        raise Bad("the clean copy exists already; it is not written over")
    review = pathlib.Path(keyfile).parent / (target.stem + ".review.txt")
    if target.parent.resolve() == pathlib.Path(keyfile).parent.resolve() or inside(keyfile, target.parent):
        raise Bad("the key lies in the folder of the clean copy; keep them apart")
    if review.exists():
        raise Bad("a review list of this name exists already; it is not written over")
    speakers = {unicodedata.normalize("NFC", k): v for k, v in key["speakers"].items()}
    names = {unicodedata.normalize("NFC", k).strip(): v for k, v in {**speakers, **key["names"]}.items() if v and k.strip()}
    names = {k: v for k, v in names.items() if not re.fullmatch(r"(?i)(speaker|participant|interviewer|moderator|teilnehmer|sprecher)?\s*\d*", k)}
    pattern = re.compile(r"(?<!\w)(?:%s)(?!\w)" % "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))) if names else None
    used, auto, open_, lines, unclear = collections.Counter(), collections.Counter(), collections.defaultdict(list), [], 0

    def change(text):
        for tag, rx in FOUND:
            text, n = rx.subn(tag, text)
            auto[tag] += n
        if pattern:
            def swap(m):
                used[m.group(0)] += 1
                return names[m.group(0)]
            text = pattern.sub(swap, text)
        return text
    joined, before = [], None
    for start, end, who, text in turns:
        code = speakers.get(who, "") if who else ""
        gap = start - before if start is not None and before is not None else 0
        last = joined[-1] if joined else None
        if last and last["who"] == who and gap < pause and (start is None or last["start"] is None or start - last["start"] < 60) and end is not None:
            last["text"] += " " + text
        else:
            joined.append({"start": start, "who": who, "code": code or "UNKNOWN", "text": text, "gap": gap})
        before = end if end is not None else None
    for i, t in enumerate(joined, 1):
        text, n = UNCLEAR.subn("[unclear]", t["text"])
        unclear += n
        text = change(text)
        pre = "[pause %d s] " % t["gap"] if t["gap"] >= pause else ""
        lines.append("L%03d %s %s: %s%s" % (i, clock(t["start"]), t["code"], pre, text))
        if t["code"] == "UNKNOWN":
            open_["Who is speaking?"].append("L%03d" % i)
        if n:
            open_["Listen again: unclear"].append("L%03d" % i)
    clean = "\n".join(lines) + "\n"
    ignore = {str(x).casefold() for x in key.get("ignore", [])}
    for w, n in candidates([(None, None, None, re.sub(r"\[[^\]]*\]", "", x.split(": ", 1)[1])) for x in lines], ignore | {"i", "unclear"}).most_common():
        open_["A name? It is in no list"].append("%s (%d)" % (w, n))
    low = clean.casefold()
    for name in names:
        n = len(re.findall(r"(?<!\w)%s(?!\w)" % re.escape(name.casefold()), low))
        if n:
            open_["A listed name, in other letters (perhaps an ordinary word)"].append("%s (%d)" % (name, n))
    for name, v in key["names"].items():
        if not v and name.casefold() not in ignore:
            open_["In the key without a replacement"].append(name)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(clean, encoding="utf-8")
    log = ["Private: this list may hold names. Keep it with the key.", "", "Replaced:"] + ["  %s -> %s: %d" % (n, names[n], c) for n, c in used.most_common()] + ["  %s: %d" % (t, c) for t, c in auto.items() if c]
    for title, entries in open_.items():
        log += ["", title] + ["  " + x for x in entries]
    log += ["", "By a person, line by line: rare jobs, places, dates, family, health, stories that only one person can have lived. Do the words fit the recording where a finding will rest on them?"]
    review.write_text("\n".join(log) + "\n", encoding="utf-8")
    print("Clean copy: %d lines. Replaced: %d names, %d addresses, links or numbers. Unclear places: %d." % (len(lines), sum(used.values()), sum(auto.values()), unclear))
    for title, entries in open_.items():
        print("Open, %s: %d" % (title[:1].lower() + title[1:], len(entries)))
    print("Details in the review list beside the key. A person reads the clean copy before it goes anywhere.")
    return 1 if open_ else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    for name in ("look", "make"):
        p = sub.add_parser(name)
        p.add_argument("source")
        p.add_argument("--key", required=True)
        if name == "make":
            p.add_argument("--out", required=True)
            p.add_argument("--pause", type=float, default=5.0, help="show pauses from so many seconds on (only where the file has times for the end)")
    a = ap.parse_args(argv)
    try:
        return look(a.source, a.key) if a.do == "look" else make(a.source, a.key, a.out, a.pause)
    except UnicodeDecodeError:
        print("Not done: the file is not UTF-8 text; save it as UTF-8 first", file=sys.stderr)
    except (Bad, OSError, zipfile.BadZipFile, KeyError) as e:
        print("Not done: %s" % e, file=sys.stderr)
    return 2


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
