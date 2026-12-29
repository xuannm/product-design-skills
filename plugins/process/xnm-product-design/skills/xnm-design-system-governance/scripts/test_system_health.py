#!/usr/bin/env python3
"""Tests of system_health.py. Every fault is planted; what is sound must stay silent."""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("system_health", HERE / "system_health.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
TMP = pathlib.Path(tempfile.mkdtemp())
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = tool.main([str(a) for a in args])
    return code, out.getvalue()


def file(name, data):
    p = TMP / name
    p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    return p


T = "Component,Uses tokens,Documented,(Note)\n" + "A,yes,yes,\nB,yes,no,\nC,no,unknown,\nD,not applicable,,no access to the file\n"
code, out = run(file("t.csv", T))
case("share counts what was looked at", "Uses tokens: 2 of 3 looked at, 67 %; 1 not applicable" in out, out)
case("unknown makes a range and is no yes", code == 1 and "Documented: 1 of 2 looked at, 50 %; 2 of 4 unknown, so between 25 % and 75 %" in out, out)
case("notes are not counted", "(Note)" not in out, out)
case("all looked at ends with 0", run(file("f.csv", "C,Q\nA,yes\nB,no\n"))[0] == 0)
case("a word of its own is refused, not guessed", run(file("g.csv", "C,Q\nA,mostly\n"))[0] == 2)
case("one thing twice is refused", run(file("h.csv", "C,Q\nA,yes\nA,no\n"))[0] == 2)
case("semicolons and Vietnamese", "1 of 2 looked at" in run(file("v.csv", "Phần;Có tài liệu\nA;có\nB;không\n"))[1])
code, out = run(TMP / "t.csv", "--before", file("o.csv", "Component,Uses tokens,Documented\nA,yes,yes\nB,no,yes\n"))
case("a change over other things is no trend", "no trend can be read" in out, out)
case("nothing looked at has no share", "nothing was looked at" in run(file("n.csv", "C,Q\nA,\n"))[1])

print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
