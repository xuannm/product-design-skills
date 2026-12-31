#!/usr/bin/env python3
"""Tests of component_tool.py. Every fault is planted; what is sound must stay silent."""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("component_tool", HERE / "component_tool.py")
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


B = {"name": "Button", "purpose": "Starts the action of a view", "anatomy": ["label", "icon"], "properties": {"tone": ["main", "quiet", "danger"], "size": ["s", "m", "l"], "state": ["default", "hover", "focus", "pressed", "disabled", "busy"], "icon": ["none", "left", "right"], "wide": ["true", "false"], "theme": ["light", "dark"]}, "states": ["default", "focus"]}
one = lambda *c: {"components": list(c)}
code, out = run("variants", file("b.json", one(B)))
case("combinations are multiplied", code == 1 and "648 if multiplied" in out, out)
case("theme, on and off, icon are pointed at", all(w in out for w in ("theme: by modes", "wide: a property on or off", "icon: words or an exchange")) and "54 after the hints" in out, out)
small = dict(B, properties={"tone": ["main", "quiet"], "size": ["s", "m"]})
case("a small component is left alone", run("variants", file("s.json", one(small)))[0] == 0)
ban = dict(small, not_allowed=[{"tone": "quiet", "size": "s"}], drawn=4)
code, out = run("variants", file("x.json", one(ban)))
case("excluded ones are taken off, and drawn ones that are not allowed show", code == 1 and "3 allowed" in out and "4 drawn" in out, out)
case("an exclusion with a wrong value stops", run("variants", file("y.json", one(dict(small, not_allowed=[{"tone": "loud"}]))))[0] == 2)
tag = {"name": "Tag", "purpose": "Names a property of an entry", "anatomy": ["label"], "properties": {"tone": ["info", "problem"]}}
twin = dict(small, name="Button New")
case("a copy with another name is a candidate", "PERHAPS ONE  Button and Button New" in run("similar", file("t.json", one(small, twin, tag)))[1])
case("different parts are no candidates", run("similar", file("u.json", one(small, tag)))[0] == 0)
card = {"name": "Card", "purpose": "One entry of a list with picture", "anatomy": ["title", "text"], "properties": {}}
note = {"name": "Notice", "purpose": "Something the reader has to know", "anatomy": ["title", "text"], "properties": {}}
case("the same parts alone are no candidate: purpose differs", run("similar", file("v.json", one(card, note)))[0] == 0)
case("design and code that agree", run("compare", file("d.json", one(small)), file("c.json", one(small)))[0] == 0)
code_ = {"name": "button", "purpose": "", "anatomy": [], "properties": {"kind": ["main", "quiet"], "size": ["s", "m", "xl"]}, "states": ["default", "focus", "loading"], "defaults": {"size": "s"}}
code, out = run("compare", file("d2.json", one(dict(small, defaults={"size": "m"}), tag)), file("c2.json", one(code_, {"name": "Chip", "properties": {}})))
for name, w in (("another name", "button in code"), ("a property with another name is offered", "tone, perhaps kind"), ("values", "only in code: xl"), ("defaults", "m in design, s in code"), ("states", "only in code: loading"), ("missing in code", "Tag"), ("missing in design", "Chip")):
    case("compare: " + name, w in out and code == 1, out)
case("what was not compared is said", "behaviour, look and access were not" in out, out)
case("a wrong form ends with 2", run("variants", file("w.json", one({"name": "A", "properties": ["size"]})))[0] == 2)
case("no components is no pass", [run(*x)[0] for x in (("variants", file("n.json", [])), ("similar", file("n.json", [])), ("compare", file("n.json", []), file("n.json", [])))] == [2, 2, 2])

print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
