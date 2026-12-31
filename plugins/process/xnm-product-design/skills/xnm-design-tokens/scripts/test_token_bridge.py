#!/usr/bin/env python3
"""Tests of token_bridge.py. Every fault is planted; what is sound must stay silent."""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("token_bridge", HERE / "token_bridge.py")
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


rgb = lambda r, g, b, a=1: {"r": r, "g": g, "b": b, "a": a}
to = lambda i: {"type": "VARIABLE_ALIAS", "id": i}
FIG = {"meta": {"variableCollections": {"C1": {"name": "Primitives", "defaultModeId": "1:0", "modes": [{"modeId": "1:0", "name": "Value"}]}, "C2": {"name": "Theme", "defaultModeId": "2:0", "modes": [{"modeId": "2:0", "name": "Light"}, {"modeId": "2:1", "name": "Dark"}]}},
 "variables": {"V1": {"name": "Moss/600", "variableCollectionId": "C1", "resolvedType": "COLOR", "valuesByMode": {"1:0": rgb(0, 0.4, 0.2)}},
  "V2": {"name": "Moss/300", "variableCollectionId": "C1", "resolvedType": "COLOR", "valuesByMode": {"1:0": rgb(0.6, 0.8, 0.6)}},
  "V3": {"name": "action/Main", "variableCollectionId": "C2", "resolvedType": "COLOR", "description": "The main action", "codeSyntax": {"WEB": "var(--action-main)"}, "scopes": ["ALL_FILLS"], "valuesByMode": {"2:0": to("V1"), "2:1": to("V2")}},
  "V4": {"name": "gap", "variableCollectionId": "C1", "resolvedType": "FLOAT", "scopes": ["GAP"], "valuesByMode": {"1:0": 8}}}}}
code, out = run("read", file("fig.json", FIG), "--out", TMP / "t.json")
t = json.loads((TMP / "t.json").read_text())
main_ = t["theme"]["action"]["main"]
case("variables of Figma are read whole", code == 0 and main_["$value"] == "{primitives.moss.600}", (out, t))
case("other modes keep their alias", main_["$extensions"]["xnm.modes"] == {"dark": "{primitives.moss.300}"}, main_)
case("name for code, scope and description stay", main_["$description"] == "The main action" and main_["$extensions"]["com.figma"]["codeSyntax"]["WEB"] == "var(--action-main)" and main_["$extensions"]["com.figma"]["scopes"] == ["ALL_FILLS"], main_)
case("a figure for a gap is a length", t["primitives"]["gap"] == {"$value": {"value": 8, "unit": "px"}, "$type": "dimension", "$extensions": t["primitives"]["gap"]["$extensions"]}, t["primitives"]["gap"])
far = json.loads(json.dumps(FIG)); far["meta"]["variables"]["V3"]["valuesByMode"]["2:1"] = to("lib/9:9"); far["meta"]["variables"]["V5"] = {"name": "word", "variableCollectionId": "C1", "resolvedType": "STRING", "valuesByMode": {"1:0": "Inter"}}
code, out = run("read", file("far.json", far), "--out", TMP / "far-t.json")
case("an alias into another file is told, not filled in", code == 1 and "another file" in out and "dark" not in json.dumps(json.loads((TMP / "far-t.json").read_text())["theme"]["action"]["main"]), out)
case("a kind without a type is told", "string has no type" in out, out)
case("an existing file is not overwritten", run("read", TMP / "fig.json", "--out", TMP / "t.json")[0] == 2)
code, out = run("compare", TMP / "t.json", file("same.css", ":root{--moss-600:#006633;--moss-300:#99cc99;--action-main:var(--moss-600);--gap:8px} [data-theme=dark]{--action-main:var(--moss-300)}"), "--tier", "primitive=primitives", "--tier", "semantic=theme")
case("design and code that agree are called the same", code == 0 and "4 same" in out, out)
def css(text, *more):
    return run("compare", TMP / "t.json", file("c.css", text), "--tier", "primitive=primitives", "--tier", "semantic=theme", *more)
code, out = css(":root{--moss-600:#006634;--moss-300:#99cc99;--action-main:var(--moss-600);--gap:8px} .dark{--action-main:var(--moss-300)}")
case("a value that differs is found with both values", code == 1 and "OTHER VALUE" in out and "#006634" in out, out)
code, out = css(":root{--moss-600:#006633;--moss-300:#99cc99;--action-main:#006633;--gap:8px} .dark{--action-main:var(--moss-300)}")
case("the same value without its reference is a difference", "OTHER REFERENCE" in out, out)
code, out = css(":root{--moss-600:#006633;--moss-300:#99cc99;--action-main:var(--moss-600);--gap:8px}")
case("a mode that only design has", "MODE NOT ON BOTH SIDES" in out and "dark" in out, out)
code, out = css(":root{--moss-600:#006633;--moss-300:#99cc99;--cta:var(--moss-600);--gap:8px} .dark{--cta:var(--moss-300)}")
case("another name is offered, not decided", "ONLY IN DESIGN" in out and "perhaps --cta" in out and "ONLY IN CODE" in out, out)
code, out = css(":root{--moss-600:#006633;--moss-300:#99cc99;--cta:var(--moss-600);--gap:8px} .dark{--cta:var(--moss-300)}", "--map", file("m.json", {"--action-main": "--cta"}))
case("and settled by a list of names", code == 0, out)
code, out = run("read", file("m.css", ":root{--a:#fff;--b:var(--a);--shadow:0 1px 2px #000} @media (min-width:600px){:root{--a:#eee}} .card{--c:1px}"), "--out", TMP / "m.json2")
case("what css hides is told: media, own places, other kinds", code == 1 and "@media" in out and ".card" in out and "--shadow" in out, out)
m = json.loads((TMP / "m.json2").read_text())
case("references of css stay references", m["css"]["b"]["$value"] == "{css.a}" and m["css"]["a"]["$value"] == "#fff", m)
both = {"$extensions": {"xnm.modes": {"theme": ["light", "dark"], "brand": ["one", "two"]}},
        "primitive": {"c": {"$type": "color", "a": {"$value": "#111111"}, "b": {"$value": "#222222"}, "d": {"$value": "#333333"}}},
        "semantic": {"c": {"$type": "color", "own": {"$value": "{primitive.c.a}", "$extensions": {"xnm.same": True, "xnm.modes": {"two": "{primitive.c.b}"}}},
                           "action": {"$value": "{semantic.c.own}", "$extensions": {"xnm.modes": {"dark": "{primitive.c.d}"}}}}},
        "component": {"b": {"bg": {"$type": "color", "$value": "{semantic.c.action}"}}}}
with contextlib.redirect_stdout(io.StringIO()):
    tool.tt.main(["export", str(file("both.json", both)), "--to", "css", "--out", str(TMP / "both.css")])
code, out = run("compare", TMP / "both.json", TMP / "both.css")
case("css of token_tool.py for nested areas is the same as its tokens", code == 0 and "var(--_theme-light, " in (TMP / "both.css").read_text(), out)
code, out = run("read", TMP / "both.css", "--out", TMP / "both2.json")
m = json.loads((TMP / "both2.json").read_text())
case("and comes back with the names of its first modes and without the switches", code == 0 and m["$extensions"]["xnm.modes"] == {"theme": ["light", "dark"], "brand": ["one", "two"]} and m["css"]["c-action"]["$extensions"]["xnm.modes"] == {"dark": "{css.c-d}"} and not [k for k in m["css"] if k.startswith("_")], out + json.dumps(m))
code, out = run("compare", TMP / "both.json", file("both3.css", (TMP / "both.css").read_text().replace("var(--_theme-dark, var(--c-d))", "var(--_theme-dark, var(--c-b))")))
case("a wrong value behind a switch is found", code == 1 and "semantic.c.action" in out, out)
case("a broken file ends with 2", run("compare", file("no.json", "{"), TMP / "c.css")[0] == 2)
v = lambda i: {"id": i, "name": i.lower(), "variableCollectionId": "C", "resolvedType": "FLOAT", "valuesByMode": {"m": 4}, "scopes": []}
part = lambda *ids: {"variables": {i: v(i) for i in ids}, "variableCollections": {"C": {"id": "C", "name": "Space", "modes": [{"modeId": "m", "name": "Value"}], "defaultModeId": "m"}}, "total": 3}
one, two = file("v1.json", json.dumps(part("A", "B"))), file("v2.json", json.dumps(part("D")))
code, out = run("read", one, "--out", TMP / "gap.json")
case("a part of the variables is not taken for all of them", code == 2 and not (TMP / "gap.json").exists(), out)
code, out = run("read", one, two, "--out", TMP / "all.json")
case("several answers are one token file", (TMP / "all.json").exists() and (TMP / "all.json").read_text().count('"$value"') == 3, out)

print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
