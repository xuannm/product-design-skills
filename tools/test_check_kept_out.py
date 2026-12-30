#!/usr/bin/env python3
"""Tests of check_kept_out.py with an invented list.  python tools/test_check_kept_out.py"""
import io, json, os, pathlib, subprocess, sys, tempfile, zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_kept_out as k

LIST = "# invented\nBlue Heron\n\nQZ 7\nTrần Sếu\nQ-Finch\n"
bad = []


def case(name, right):
    if not right:
        bad.append(name)


def hit(text, name="a.md", listed=LIST):
    return bool(k.look(listed, [(name, text if isinstance(text, bytes) else text.encode())]))


def packed(name, text):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(name, text)
    return out.getvalue()


for text in ("the blue heron", "BlueHeron", "blue-heron", "myblue_heron2", "BLUE\nHERON", "a q finch", "a QZ 7.", "qz7", "screen_qz-7_day", "TRẦN SẾU", "Trâ\u0300n Sê\u0301u"):
    case("found: %r" % text, hit(text))
for text in ("blue sky, heron", "qz 71", "xqz7", "qz7b", "tran seu", "faq finch", "", "data:image/png;base64,/qz7/AAAA"):
    case("left alone: %r" % text, not hit(text))
case("a comment line is no entry", not hit("invented"))
case("a packed file", hit(packed("x/y.txt", "blue heron"), "a.zip"))
case("a packed file in a packed file", hit(packed("in.zip", packed("y.txt", "blue heron")), "a.zip"))
case("a packed name", hit(packed("blue-heron.txt", "-"), "a.zip"))
case("a word divided by Office", hit(packed("word/document.xml", "<t>Blue He</t><t>ron</t>"), "a.docx"))
case("UTF-16", hit("blue heron".encode("utf-16")))
case("a short entry in a picture is chance", not hit(b"\x89PNG\xff qz7 \xfe"))
case("a long entry in a picture is none", hit(b"\x89PNG\xff blue heron \xfe"))
case("a broken archive is read as it is", not hit(b"PK\x03\x04broken"))
for listed in ("ab", "# only this", "Blue Heron\nq"):
    try:
        k.patterns(listed)
        case("refused: %r" % listed, False)
    except ValueError as e:
        case("the message does not repeat the entry", "Heron" not in str(e) and "'q'" not in str(e))

# the script as GitHub runs it, in a repository whose fault was taken out again by a later commit
with tempfile.TemporaryDirectory() as d:
    root = pathlib.Path(d)
    (root / "tools").mkdir()
    (root / "tools" / "check_kept_out.py").write_bytes(pathlib.Path(k.__file__).read_bytes())
    clean = {n: v for n, v in os.environ.items() if not n.startswith(("GITHUB_", "GIT_", "KEPT_OUT"))}

    def git(*a):
        subprocess.run(["git", "-c", "user.name=A", "-c", "user.email=a@example.com", "-c", "commit.gpgsign=false", *a], cwd=root, env=clean, check=True, capture_output=True)

    def run(*a, **more):
        r = subprocess.run([sys.executable, "tools/check_kept_out.py", *a], cwd=root, env={**clean, **more}, capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr

    git("init", "-q")
    git("add", ".")
    git("commit", "-qm", "first")
    case("no list is said, not hidden", run()[0] == 0 and "NOT CHECKED" in run()[1])
    case("a sound repository", run(KEPT_OUT=LIST)[0] == 0)
    sent = root / "event.json"
    sent.write_text(json.dumps({"pull_request": {"title": "About the Blue Heron"}}), encoding="utf-8")
    case("the title of a pull request", run(KEPT_OUT=LIST, GITHUB_EVENT_PATH=str(sent))[0] == 1)
    sent.unlink()
    (root / "note.md").write_text("Blue Heron", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "second")
    (root / "note.md").write_text("-", encoding="utf-8")
    git("commit", "-qam", "third")
    code, said = run(KEPT_OUT=LIST, GITHUB_ACTIONS="true")
    case("found in the history", code == 1)
    case("the log shows neither the text nor the place", "eron" not in said and "note.md" not in said and "event.json" not in said)
    code, said = run("--where", KEPT_OUT=LIST)
    case("--where shows the place", code == 1 and "note.md" in said)
    case("--where is refused on GitHub", run("--where", KEPT_OUT=LIST, GITHUB_ACTIONS="true")[0] == 2)
    git("checkout", "-q", "--orphan", "other")
    git("commit", "-qm", "QZ 7 is done")
    case("a commit message", run(KEPT_OUT=LIST)[0] == 1)

print("\n".join("FAILED: " + b for b in bad) or "check_kept_out: all cases right")
sys.exit(1 if bad else 0)
