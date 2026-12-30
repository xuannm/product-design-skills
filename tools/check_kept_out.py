#!/usr/bin/env python3
"""Look for texts that the author keeps out of this repository.  python tools/check_kept_out.py [--where]

The list is never stored here. It comes from the environment variable KEPT_OUT, on GitHub from the secret of the same name: one text a line,
empty lines and lines that start with # are left out. Upper and lower case count as the same, and so do "two words", "two-words" and "twowords".
A text of six or more letters and digits is found inside a longer word too; a shorter one, or one that begins or ends
with a word of one or two, only when it stands alone.

Looked at: every file and file name in the history of the present commit, commit messages with their authors, and on GitHub the event itself
(title, text and branch of a pull request). Archives and Office files are opened. Not looked at: what a picture or a PDF shows.
The log says only that something was found, not what or where, because it can be read by everybody. On a computer, --where shows the places.
Exit code 0: nothing found, or no list was given, which is said. 1: something was found. 2: the list cannot be used.
Python standard library and git only; no network."""
import argparse, io, json, os, pathlib, re, subprocess, sys, unicodedata, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
LONG, SHORTEST, DEEPEST = 6, 3, 4
GAP = r"[\W_]{0,3}"
DATA = re.compile(r"base64,[A-Za-z0-9+/=]+")


def patterns(listed):
    """Two expressions: for text, and for files that are no text, where a short entry would be found by chance."""
    every, long = [], []
    for number, line in enumerate(listed.splitlines(), 1):
        words = re.findall(r"[^\W_]+", unicodedata.normalize("NFC", line)) if not line.strip().startswith("#") else []
        if not words:
            continue
        size = sum(map(len, words))
        if size < SHORTEST:
            raise ValueError("line %d of the list is too short to look for" % number)
        # a border between letters and digits inside a word may be written with a gap as well
        parts = [p for w in words for p in re.findall(r"\d+|[^\W\d_]+", w)]
        found = GAP.join(map(re.escape, parts))
        alone = size < LONG or min(len(words[0]), len(words[-1])) < SHORTEST
        if not alone:
            long.append(found)
        every.append(r"(?<![^\W_])%s(?![^\W_])" % found if alone else found)
    if not every:
        raise ValueError("the list has no entry")
    return tuple(re.compile("|".join(p), re.I) if p else None for p in (every, long))


def texts(name, data, depth=0):
    """(name, text, is it really text) of a file and of everything packed in it."""
    if data[:4] == b"PK\x03\x04" and depth < DEEPEST:
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for info in z.infolist():
                    inner = "%s > %s" % (name, info.filename)
                    yield inner, info.filename, True
                    if not info.is_dir():
                        yield from texts(inner, z.read(info), depth + 1)
            return
        except (zipfile.BadZipFile, RuntimeError, NotImplementedError, OSError, ValueError, EOFError):
            pass
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        yield name, data.decode("utf-16", "replace"), True
        return
    try:
        text, plain = data.decode("utf-8"), True
    except UnicodeDecodeError:
        text, plain = data.decode("latin-1"), False
    text = DATA.sub("", text)
    yield name, text, plain
    if depth and name.endswith((".xml", ".rels")):          # Office divides a word over several elements
        yield name, re.sub(r"<[^>]*>", "", text), plain


def history(root):
    """(name, content) of every version of every file, and of every commit, that the present commit reaches."""
    listed = subprocess.run(["git", "rev-list", "--objects", "HEAD"], cwd=root, capture_output=True, check=True).stdout.decode("utf-8", "replace")
    names = dict(line.partition(" ")[::2] for line in listed.splitlines())
    ask = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for sha, name in names.items():
            ask.stdin.write(sha.encode() + b"\n")
            ask.stdin.flush()
            kind, size = ask.stdout.readline().split()[1:3]
            data = ask.stdout.read(int(size))
            ask.stdout.read(1)
            if kind == b"blob":
                yield name, data
            elif kind == b"commit":
                yield "commit %s" % sha[:10], data
    finally:
        ask.stdin.close()
        ask.stdout.close()
        ask.wait()
    paths = subprocess.run(["git", "log", "--format=", "--name-only", "-z", "HEAD"], cwd=root, capture_output=True, check=True).stdout
    for path in sorted(set(paths.decode("utf-8", "replace").replace("\n", "\0").split("\0")) - {""}):
        yield "file name %s" % path, path.encode()


def event():
    """What GitHub sent with the run, for example the title and the text of a pull request."""
    path = os.environ.get("GITHUB_EVENT_PATH", "")
    if path and os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            yield "the event on GitHub", json.dumps(json.load(f), ensure_ascii=False).replace("\\n", " ").encode()


def look(listed, sources):
    every, long = patterns(listed)
    places = []
    for name, data in sources:
        for place, text, plain in texts(name, data):
            p = every if plain else long
            if p and p.search(unicodedata.normalize("NFC", text)) and place not in places:
                places.append(place)
    return places


def main():
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--where", action="store_true", help="show the places; only on a computer, never on GitHub")
    a = a.parse_args()
    github = os.environ.get("GITHUB_ACTIONS") == "true"
    if a.where and github:
        print("--where is not for GitHub: the log can be read by everybody")
        return 2
    listed = os.environ.get("KEPT_OUT", "")
    if not listed.strip():
        print(("::warning title=Kept out - NOT CHECKED::" if github else "NOT CHECKED: ") + "no list was given, so nothing was looked at. See docs/ci.md.")
        return 0
    if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True, text=True).stdout.strip() != "false":
        print("this checkout does not hold the whole history")
        return 2
    try:
        places = look(listed, (s for source in (history(ROOT), event()) for s in source))
    except ValueError as e:
        print(("::error::" if github else "") + str(e))
        return 2
    if places:
        print(("::error title=Kept out::" if github else "") + "This repository holds a text that must stay out of it. The place is not shown here. See docs/ci.md.")
        if a.where:
            print("\n".join("  " + p for p in places))
        return 1
    print("Nothing on the list was found in the files, their history and the commit messages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
