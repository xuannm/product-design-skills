#!/usr/bin/env python3
"""Tests of run_checks.py and release_ready.py: a failure is never hidden, and evidence of another commit never counts.
Run: python tools/test_run_checks.py"""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


rc, rr, results = load("run_checks"), load("release_ready"), []


def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


with tempfile.TemporaryDirectory() as tmp:
    root = pathlib.Path(tmp)
    (root / "tools").mkdir()
    (root / "good.py").write_text("print('3 tests: ALL PASSED')")
    (root / "half.py").write_text("print('3 tests: 0 FAILURES, 2 SKIPPED')")
    (root / "whole.py").write_text("print('3 tests: 0 FAILURES, 0 SKIPPED')")
    case("skipped cases are not called passed", [rc.run_one(root, [f])[0] for f in ("half.py", "whole.py")] == ["partly run", "passed"])
    (root / "bad.py").write_text("print('FAIL the third one'); raise SystemExit(1)")
    (root / "args.py").write_text("import sys; print(' '.join(sys.argv[1:]))")
    rc.CHECKS = [("one", "first", "bad.py"), ("two", "second", "good.py"), ("two", "third", "none.py"), ("two", "fourth", "args.py {profiles} validate")]

    def run(*args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rc.main(list(args) + ["--summary", str(root / "s.md"), "--json", str(root / "r.json")], root)
        return code, out.getvalue(), json.loads((root / "r.json").read_text())

    code, text, data = run()
    got = {r["name"]: r["result"] for r in data["rows"]}
    case("the checks after a failure still run", code == 1 and got == {"first": "failed", "second": "passed", "third": "not applicable", "fourth": "passed"})
    case("the failure is shown with the command to repeat it", "FAIL the third one" in text and "again: python bad.py" in text)
    table = (root / "s.md").read_text()
    case("the summary says that no model was asked", "alone: FAILED" in table and "| not executed |" in table and "| not applicable |" in table)
    code, _, data = run("--layer", "two")
    case("a part of the checks is marked as a part", code == 0 and data["complete"] is False and data["result"] == "passed")
    (root / "tools" / "local_checks.json").write_text(json.dumps({"bench_profiles": "p.json", "checks": [["two", "own", "good.py"], ["extra", "last", "bad.py"]]}))
    code, _, data = run()
    got = {r["name"]: r for r in data["rows"]}
    case("the checks of one library are added", got["own"]["result"] == "passed" and got["last"]["result"] == "failed" and data["rows"][-1]["name"] == "last")
    case("the profiles of one library are handed on", got["fourth"]["detail"] == "--profiles p.json validate")

# ---- release
C, OTHER = "a" * 40, "b" * 40
checks = {"kind": "checks", "commit": C, "changed": False, "complete": True, "result": "passed"}
install = {"kind": "install", "commit": C, "changed": False, "result": "passed"}
pair = {"kind": "together", "commit": C, "changed": False, "result": "passed", "companion_commit": OTHER, "companion_version": "1.1.0"}
GOOD = ([], {"packages": [1, 2]})


def judged(*files, archives=GOOD):
    with tempfile.TemporaryDirectory() as tmp:
        for n, d in enumerate(files):
            (pathlib.Path(tmp) / ("%d.json" % n)).write_text(json.dumps(d))
        ready, rows = rr.judge(rr.read_evidence(tmp, C), archives)
    return ready, {r[0]: r[1] for r in rows}


BOTH = "Both libraries together"
case("everything passed for this commit and this pair", judged(checks, install, pair) == (True, {"Checks of this library": "passed", "Installation with the command-line tools": "passed", "Finished archives, read back from disk": "passed", BOTH: "verified"}))
ready, rows = judged(checks, install)
case("alone it may be released, and the pair is not called verified", ready and rows[BOTH] == "not verified")
ready, rows = judged(checks, install, dict(pair, commit=OTHER))
case("a result for another commit does not verify the pair", ready and rows[BOTH] == "not verified")
ready, rows = judged(checks, install, dict(pair, result="unverified"))
case("a pair with something unavailable is not verified", rows[BOTH] == "not verified")
case("without access to the other library nothing is verified", judged(checks, install, dict(pair, result="unverified", companion_commit=""))[1][BOTH] == "not verified")
case("a failed pair is shown as failed", judged(checks, install, dict(pair, result="failed"))[1][BOTH] == "FAILED")
case("no installation, no release", not judged(checks, pair)[0])
case("an installation of another commit, no release", not judged(checks, dict(install, commit=OTHER))[0])
case("a failed check, no release", not judged(dict(checks, result="failed"), install)[0])
case("a part of the checks, no release", not judged(dict(checks, complete=False), install)[0])
case("files that were not committed, no release", not judged(dict(checks, changed=True), install)[0])
case("a failure is not covered by a pass beside it", not judged(checks, dict(checks, result="failed"), install)[0])
case("a fault in the archives, no release", not judged(checks, install, archives=(["x.zip: the sum is not the recorded one"], {}))[0])
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
