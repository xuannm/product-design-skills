#!/usr/bin/env python3
"""Tests of native_start.py: what is written and what is refused. Whether the projects build is shown by .github/workflows/native.yml, not here."""
import contextlib
import importlib.util
import io
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("native_start", HERE / "native_start.py")
n = importlib.util.module_from_spec(spec)
spec.loader.exec_module(n)
failed = []


def case(name, good):
    print("ok   " if good else "FAIL ", name)
    failed.extend([] if good else [name])


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = n.main(list(args))
    return code, out.getvalue()


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    code, said = run("both", str(t / "a"), "--name", "Trao đổi sách", "--id", "com.example.books", "--build", "b1")
    texts = {p.relative_to(t / "a").as_posix(): p.read_text(encoding="utf-8") for p in (t / "a").rglob("*") if p.is_file()}
    case("both projects are written", code == 0 and {x.split("/")[0] for x in texts} == {"android", "ios"})
    case("it says that nothing was built", "NOT BUILT" in said)
    case("no mark is left", not [k for k, v in texts.items() if any(m in v for m in ("__NAME__", "__ID__", "__BUILD__"))])
    case("name and ID stand in both", all(any(w in v for k, v in texts.items() if k.startswith(p)) for p in ("android", "ios") for w in ("Trao đổi sách", "com.example.books")))
    case("the Android app may not use the network", "uses-permission" not in texts["android/app/src/main/AndroidManifest.xml"])
    case("both know the same answers", all(w in texts["ios/Prototype/Simulated.swift"].lower() and w in texts["android/app/src/main/java/prototype/app/Simulated.kt"].lower()
                                           for w in ("slow", "fail", "refuse", "lost", "confirmed", "waiting")))
    code, said = run("ios", str(t / "a"), "--name", "X", "--id", "com.example.x")
    case("a folder with something in it is left alone", code == 1 and "nothing was written" in said)
    code, said = run("ios", str(t / "b"), "--name", "X", "--id", "com.example.x")
    case("one platform alone", code == 0 and [p.name for p in (t / "b").iterdir()] == ["ios"])
    for what, name, ident in (("quotes in the name", 'A "b"', "com.example.x"), ("an ID of one part", "A", "books"), ("capitals in the ID", "A", "com.Example.x"),
                              ("a word of the language in the ID", "A", "com.new.x"), ("an empty name", " ", "com.example.x")):
        code, said = run("android", str(t / "c"), "--name", name, "--id", ident)
        case("refused: " + what, code == 1 and not (t / "c").exists())
print("%d FAILED" % len(failed) if failed else "ALL PASSED")
sys.exit(1 if failed else 0)
