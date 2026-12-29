#!/usr/bin/env python3
"""Tests of the parts of install_test.py that need no command-line tool: what counts as missing or too many, and which release an upgrade starts from.
Run: python tools/test_install_test.py"""
import importlib.util, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("install_test", HERE / "install_test.py")
it = importlib.util.module_from_spec(spec)
spec.loader.exec_module(it)
results = []


def case(name, ok):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))


want = {"one": {"a", "b"}, "two": {"c"}}
case("exactly the skills of the folders pass", it.judge(want, {"one": {"a", "b"}, "two": {"c"}}) == [])
case("a missing skill is reported", it.judge(want, {"one": {"a"}, "two": {"c"}}) == [("one", ["b"], [])])
case("a plugin that is not seen at all is reported", it.judge(want, {"one": {"a", "b"}}) == [("two", ["c"], [])])
case("a skill too many is reported", it.judge(want, {"one": {"a", "b", "x"}, "two": {"c"}}) == [("one", [], ["x"])])
case("a command is no skill too many", it.judge(want, {"one": {"a", "b", "do"}, "two": {"c"}}, {"do"}) == [])
case("a plugin that nobody installed is reported", it.judge(want, {"one": {"a", "b"}, "two": {"c"}, "old": {"z"}}) == [("old", [], ["z"])])


def git(tags, here=""):
    return lambda *a: here if "--points-at" in a else tags


case("the highest release is taken, by number and not by letter", it.latest_release(HERE, git("v1.9.0\nv1.10.0\nv1.2.0")) == "v1.10.0")
case("the release of the present commit is passed over", it.latest_release(HERE, git("v1.0.0\nv1.1.0", "v1.1.0")) == "v1.0.0")
case("other tags are no release", it.latest_release(HERE, git("v2\nnext\nv1.0.0-beta")) == "")
with tempfile.TemporaryDirectory() as tmp:
    a, b = pathlib.Path(tmp) / "a", pathlib.Path(tmp) / "b"
    (a / "skills").mkdir(parents=True)
    (a / "new.md").write_text("new")
    (b / "gone").mkdir(parents=True)
    (b / "old.md").write_text("old")
    it.write_tree(a, b)
    case("an upgrade leaves nothing of the old files", sorted(p.name for p in b.iterdir()) == ["new.md", "skills"])
print("%d tests: %s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False)))
sys.exit(0 if all(results) else 1)
