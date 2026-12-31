#!/usr/bin/env python3
"""Tests of token_tool.py. Every fault is planted; a sound file must stay silent."""
import contextlib, copy, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("token_tool", HERE / "token_tool.py")
tt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tt)
TMP = pathlib.Path(tempfile.mkdtemp())
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:500])


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = tt.main([str(a) for a in args])
    return code, out.getvalue()


def file(name, data):
    p = TMP / name
    p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    return p


def modes(**m):
    return {"xnm.modes": m}


SOUND = {
    "$extensions": {"xnm.modes": {"theme": ["light", "dark"], "density": ["comfortable", "compact"]},
                    "xnm.pairs": [{"text": "semantic.color.text.default", "on": "semantic.color.surface.page", "min": 4.5}]},
    "primitive": {"color": {"$type": "color", "ink": {"900": {"$value": "#1b1f1a"}, "50": {"$value": "#f4f2ea"}}, "moss": {"600": {"$value": "#3c6b2f"}, "300": {"$value": "#a9d39a"}}},
                  "space": {"$type": "dimension", "2": {"$value": {"value": 8, "unit": "px"}}, "3": {"$value": {"value": 12, "unit": "px"}}}},
    "semantic": {"color": {"$type": "color",
                           "text": {"default": {"$value": "{primitive.color.ink.900}", "$description": "Text to read", "$extensions": modes(dark="{primitive.color.ink.50}")}},
                           "surface": {"page": {"$value": "{primitive.color.ink.50}", "$description": "The ground of a page", "$extensions": modes(dark="{primitive.color.ink.900}")}},
                           "action": {"default": {"$value": "{primitive.color.moss.600}", "$description": "The one main action", "$extensions": modes(dark="{primitive.color.moss.300}")}}},
                 "space": {"$type": "dimension", "row": {"$value": "{primitive.space.3}", "$description": "Between rows", "$extensions": modes(compact="{primitive.space.2}")}}},
    "component": {"button": {"background": {"$type": "color", "$value": "{semantic.color.action.default}"}}},
}


def broken(change):
    d = copy.deepcopy(SOUND)
    change(d)
    code, out = run("check", file("t.json", d))
    return code, out


code, out = run("check", file("sound.json", SOUND))
case("a sound file has no fault and no warning", code == 0 and "0 failed, 0 warnings, 0 not checked, 0 notes" in out, out)
case("contrast is measured in every theme", "2 contrast pairs measured" in out, out)


def expect(name, code_wanted, words, change, level="FAIL"):
    code, out = broken(change)
    line = [l for l in out.splitlines() if l.startswith(level) and code_wanted in l and words in l]
    case(name, bool(line) and code == (1 if level == "FAIL" else 0), out)


text = lambda d: d["semantic"]["color"]["text"]["default"]
expect("a reference to nothing", "TKN-04", "does not exist", lambda d: text(d).update({"$value": "{primitive.color.ink.800}"}))
expect("a circle is found and named", "TKN-04", "circle", lambda d: (text(d).update({"$value": "{semantic.color.action.default}"}), d["semantic"]["color"]["action"]["default"].update({"$value": "{semantic.color.text.default}"})))
expect("a circle in one mode only", "TKN-04", "circle", lambda d: (text(d)["$extensions"]["xnm.modes"].update(dark="{semantic.color.action.default}"), d["semantic"]["color"]["action"]["default"]["$extensions"]["xnm.modes"].update(dark="{semantic.color.text.default}")))
expect("a value for dark is missing", "TKN-05", "no value for dark", lambda d: text(d).pop("$extensions"))
expect("a mode nobody declared", "TKN-05", "does not declare", lambda d: text(d)["$extensions"]["xnm.modes"].update(night="{primitive.color.ink.50}"))
expect("a token that changes in two dimensions", "TKN-05", "more than one dimension", lambda d: text(d)["$extensions"]["xnm.modes"].update(compact="{primitive.color.ink.50}"))
expect("a component that goes past the semantic tier", "TKN-06", "past the semantic", lambda d: d["component"]["button"]["background"].update({"$value": "{primitive.color.moss.600}"}))
expect("a raw value in the semantic tier", "TKN-06", "raw value", lambda d: d["semantic"]["space"]["row"].update({"$value": {"value": 13, "unit": "px"}}), "WARN")
expect("a semantic name that says how it looks", "TKN-03", "green", lambda d: d["semantic"]["color"].update({"green": d["semantic"]["color"].pop("action")}) or d["component"]["button"]["background"].update({"$value": "{semantic.color.green.default}"}))
expect("capitals in a name", "TKN-03", "small letters", lambda d: d["semantic"]["space"].update({"rowGap": {"$value": "{primitive.space.3}", "$description": "x"}}))
expect("two tokens with one name in code", "TKN-03", "same name in code", lambda d: d["component"].update({"color": {"text": {"default": {"$type": "color", "$value": "{semantic.color.text.default}"}}}}))
expect("two semantic tokens with one purpose", "TKN-09", "Keep one", lambda d: d["semantic"]["color"]["text"].update({"body": copy.deepcopy(text(d))}))
expect("too little contrast, in dark only", "TKN-11", "dark", lambda d: d["semantic"]["color"]["surface"]["page"]["$extensions"]["xnm.modes"].update(dark="{primitive.color.moss.300}"))
expect("a dimension that points to a colour", "TKN-07", "which is color", lambda d: d["semantic"]["space"]["row"].update({"$value": "{primitive.color.ink.50}"}))
expect("a group outside the tiers", "TKN-02", "no tier", lambda d: d.update({"misc": {"x": {"$type": "color", "$value": "#fff"}}}))
code, out = broken(lambda d: (text(d).pop("$extensions"), text(d).update({"$extensions": {"xnm.same": True}})))
case("a colour that stays on purpose is no missing value", "TKN-05" not in out, out)
code, out = broken(lambda d: d["$extensions"].pop("xnm.pairs"))
case("without pairs contrast is called not checked, not passed", "NOT CHECKED" in out and "0 contrast pairs measured" in out, out)
code, out = broken(lambda d: d["primitive"]["color"]["ink"]["900"].update({"$value": "oklch(20% 0.02 130)"}))
case("a colour it cannot read is not called good", "not read" in out and "NOT CHECKED" in out, out)
code, out = run("check", file("twice.json", '{"primitive": {"a": {"$type": "color", "$value": "#fff"}, "a": {"$type": "color", "$value": "#000"}}}'))
case("one key twice in a group", code == 1 and "stands twice" in out, out)
other = json.loads(json.dumps(SOUND).replace("primitive", "core").replace("semantic", "alias"))
code, out = run("check", file("other.json", other), "--tier", "primitive=core", "--tier", "semantic=alias")
case("other names for the tiers", code == 0, out)

page = file("page.html", """<style>:root{--color-text-default:#111}
.a{color:var(--color-text-default);background:#3c6b2f;padding:var(--space-row) 13px}
.b{color:var(--color-ink-900);border-radius:0;margin:0 auto}
.c{color:var(--color-txt)}</style><p style="font-size:17px">#123456 is text</p>""")
code, out = run("check", file("sound.json", SOUND), "--pages", page)
case("a colour in a page is found with its line and the token that holds it", "page.html:2" in out and "#3c6b2f" in out and "semantic.color.action.default holds it" in out, out)
case("a size in a page is found, and in a style attribute too", "13px" in out and "17px" in out, out)
case("a name that is no token", "--color-txt is no token" in out, out)
case("a primitive used in a page is a warning", "WARN" in out and "--color-ink-900" in out, out)
case("text, zero and definitions are no faults", "#123456" not in out and "#111" not in out and out.count("FAIL ") == 4, out)

code, out = run("inventory", page, "--tokens", TMP / "sound.json")
r = json.loads(out)
case("the inventory counts and names what has no token", r["values"]["color"] == {"#3c6b2f": 1} and r["without_token"]["color"] == [] and r["without_token"]["space"] == ["13px"], out)

new = copy.deepcopy(SOUND)
new["semantic"]["color"]["text"]["primary"] = new["semantic"]["color"]["text"].pop("default")
new["primitive"]["color"]["moss"]["600"]["$value"] = "#2f5a24"
new["semantic"]["color"]["border"] = {"default": {"$value": "{primitive.color.ink.900}", "$description": "Lines", "$extensions": {"xnm.same": True}}}
code, out = run("diff", TMP / "sound.json", file("new.json", new), "--pages", page)
r = json.loads(out)
case("a renamed token is a breaking change with the places that use it", code == 1 and r["perhaps_renamed"] == {"semantic.color.text.default": "semantic.color.text.primary"} and any("page.html:2" in x for x in r["places"]["semantic.color.text.default"]), out)
case("a changed primitive reaches what points to it", "component.button.background" in r["changed"], out)
case("an added token breaks nothing", run("diff", TMP / "sound.json", TMP / "sound.json")[0] == 0 and r["added"] == ["semantic.color.border.default"], out)

code, css = run("export", TMP / "sound.json", "--to", "css")
case("css keeps the references and has one block for each mode", "--color-text-default: var(--color-ink-900);" in css and '[data-theme="dark"] {' in css and '[data-density="compact"] {' in css and "--space-row: var(--space-2);" in css, css)
code, out = run("export", TMP / "sound.json", "--to", "flat")
case("the flat file has every mode resolved", json.loads(out)["dark"]["component.button.background"] == "#a9d39a", out)
code, out = run("export", TMP / "sound.json", "--to", "figma", "--out", TMP / "plan.json")
plan = json.loads((TMP / "plan.json").read_text())
c = {x["name"]: x for x in plan["collections"]}
v = {x["name"]: x for x in c["Semantic theme"]["variables"]}
case("the plan for figma has modes, aliases and names for code, and says that nothing was changed", c["Semantic theme"]["modes"] == ["light", "dark"] and v["color/text/default"]["values"]["dark"] == {"alias": "color/ink/50", "collection": "Primitive"} and v["color/text/default"]["codeSyntax"]["WEB"] == "var(--color-text-default)" and "nothing in Figma was changed" in out, plan)
case("one collection for each dimension", c["Semantic density"]["modes"] == ["comfortable", "compact"] and c["Primitive"]["variables"][0]["hiddenFromPublishing"], plan)
wrong = copy.deepcopy(SOUND)
wrong["semantic"]["color"]["text"]["default"]["$value"] = "{primitive.nothing}"
code, out = run("export", file("wrong.json", wrong), "--to", "css", "--out", TMP / "never.css")
case("a broken file is not exported", code == 1 and "not written" in out and not (TMP / "never.css").exists(), out)
case("a file that cannot be read and a wrong call end with 2", run("check", TMP / "none.json")[0] == 2 and run("check", file("l.json", "[]"))[0] == 2 and run("paint")[0] == 2)

two = {"$extensions": {"xnm.modes": {"theme": ["light", "dark"]}}, "primitive": {"c": {"$type": "color", "a": {"$value": "#111111"}, "b": {"$value": "#eeeeee"}}}, "semantic": {"t": {"$type": "color", "$value": "{primitive.c.a}", "$extensions": {"xnm.modes": {"dark": "{primitive.c.b}"}}}, "u": {"$type": "color", "$value": "{primitive.c.a}"}}}
more = copy.deepcopy(two)
more["$extensions"]["xnm.modes"]["brand"] = ["one", "second"]
more["semantic"]["u"]["$extensions"] = {"xnm.modes": {"second": "{primitive.c.b}"}}
d = tt.diff(tt.Tokens(file("two.json", two)), tt.Tokens(file("more.json", more)))
case("a second brand changes no value of the first, and what it colours otherwise is named", not d["changed"] and d["other_value_in_new_modes"] == ["semantic.u"], d)
more["semantic"]["t"]["$extensions"]["xnm.modes"]["dark"] = "{primitive.c.a}"
case("a changed dark value is still found beside a new brand", list(tt.diff(tt.Tokens(file("two.json", two)), tt.Tokens(file("more.json", more)))["changed"]) == ["semantic.t"])

import shutil
# ---- the format of 2025.10
def new_form(d):
    d["primitive"]["color"]["ink"]["900"]["$value"] = {"colorSpace": "srgb", "components": [0.1059, 0.1216, 0.102], "alpha": 1, "hex": "#1b1f1a"}
code, out = broken(new_form)
case("a colour in the form of 2025.10 is read and measured", code == 0 and "2 contrast pairs" in out and "0 not checked" in out, out)
d = copy.deepcopy(SOUND); new_form(d)
code, out = run("export", file("n.json", d), "--to", "css")
case("and written as css can read it", code == 0 and "--color-ink-900: #1b1f1a;" in out, out)
def wide(d):
    d["primitive"]["color"]["moss"]["600"]["$value"] = {"colorSpace": "display-p3", "components": [0.2, 0.5, 0.2]}
expect("a colour of a wider space is not called good", "TKN-07", "not read", wide, "WARN")
d = copy.deepcopy(SOUND); wide(d)
code, out = run("export", file("w.json", d), "--to", "css")
case("and goes into css with its space", "color(display-p3 0.2 0.5 0.2 / 1)" in out, out)
expect("a reference by $ref is not passed over in silence", "TKN-13", "$ref", lambda d: text(d).update({"$value": {"$ref": "#/primitive/color/ink/900/$value"}}))
expect("nor is a group that takes over another", "TKN-13", "$extends", lambda d: d["component"].update(link={"$extends": "{component.button}"}))
code, out = run("export", file("x.json", dict(SOUND, more={"$extends": "{semantic}"})), "--to", "css")
case("and nothing is written from such a file", code == 1 and "not written" in out, out)
def root(d):
    d["semantic"]["color"]["accent"] = {"$root": {"$value": "{primitive.color.moss.600}", "$description": "Marks", "$extensions": modes(dark="{primitive.color.moss.300}")}, "soft": {"$value": "{primitive.color.moss.300}", "$description": "Soft marks", "$extensions": modes(dark="{primitive.color.moss.600}")}}
d = copy.deepcopy(SOUND); root(d)
code, out = run("export", file("r.json", d), "--to", "css")
case("the token at the root of a group is kept", code == 0 and "--color-accent: " in out and "--color-accent-soft: " in out, out)
expect("a token that points to a deprecated one", "TKN-14", "use moss.700", lambda d: d["primitive"]["color"]["moss"].update({"$deprecated": "use moss.700"}), "WARN")
expect("a dimension that holds a word", "TKN-07", "is a dimension", lambda d: d["primitive"]["space"]["2"].update({"$value": "wide"}))
expect("a curve out of range", "TKN-07", "cubicBezier", lambda d: d["primitive"].update(ease={"$type": "cubicBezier", "out": {"$value": [1.4, 0, 0, 1]}}))

# ---- areas with another theme inside a page: a small cascade, so that no browser is needed
def worked_out(css, nest):
    """What each custom property comes to on the innermost element. nest: the marks of each element from <html> inwards. None: guaranteed invalid."""
    rules = [([s.strip() for s in sel.split(",")], re.findall(r"(--[\w-]+): ?([^;]*);", body)) for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css)]
    got = {}
    for depth, marks in enumerate(nest):
        hit = {":root"} if not depth else set()
        hit |= {x for d, m in marks.items() for x in ("[data-%s]" % d, '[data-%s="%s"]' % (d, m))}
        own, here = {}, dict(got)
        for sels, body in rules:
            if hit & set(sels):
                own.update(body)
        def value(n):
            if n in own:
                raw = own.pop(n)
                here[n] = None if raw == "initial" else fill(raw)
            return here.get(n)
        def fill(raw):
            while "var(" in raw:
                a = raw.rindex("var(")
                b = raw.index(")", a)
                name, _, other = raw[a + 4:b].partition(",")
                v = value(name.strip())
                raw = raw[:a] + (other.strip() if v is None else v) + raw[b + 1:]
            return raw.strip()
        for n in list(own):
            value(n)
        got = here
    return got


import itertools, re
c = lambda x, **m: dict({"$value": x}, **({"$extensions": dict(modes(**m), **{"xnm.same": True})} if m else {"$extensions": {"xnm.same": True}}))
NEST = {"$extensions": {"xnm.modes": {"theme": ["light", "dark", "night"], "brand": ["one", "two"]}},
        "primitive": {"c": dict({"$type": "color"}, **{k: {"$value": "#%s" % (k[1] * 6)} for k in ("p1", "p2", "p3", "p4", "p5", "p6", "p7")})},
        "semantic": {"c": {"$type": "color", "brand-light": c("{primitive.c.p1}", two="{primitive.c.p2}"), "brand-dark": c("{primitive.c.p3}", two="{primitive.c.p4}"),
                           "action": c("{semantic.c.brand-light}", dark="{semantic.c.brand-dark}", night="{primitive.c.p5}"), "text": c("{primitive.c.p6}", dark="{primitive.c.p7}"), "still": c("{primitive.c.p7}")}},
        "component": {"button": {"bg": {"$type": "color", "$value": "{semantic.c.action}"}, "text": {"$type": "color", "$value": "{semantic.c.text}"}}}}
code, css = run("export", file("nest.json", NEST), "--to", "css")
t = tt.Tokens(TMP / "nest.json")
def meant(n, at):
    d = next(iter(t.dims(n)), None)
    m = tt.REF.match(t.own(n, at[d] if d else None))
    return meant(m.group(1), at) if m else t.own(n, at[d] if d else None)
marks = [{}] + [{"theme": x} for x in ("light", "dark", "night")] + [{"brand": x} for x in ("one", "two")] + [{"theme": x, "brand": y} for x in ("light", "dark", "night") for y in ("one", "two")]
wrong = []
for nest in itertools.product(marks, repeat=3):
    at = {"theme": "light", "brand": "one"}
    for m in nest:
        at.update(m)
    have = worked_out(css, nest)
    wrong += [(nest, n, have.get(tt.css_name(n, t.tier)), meant(n, at)) for n in t.all if have.get(tt.css_name(n, t.tier)) != meant(n, at)]
case("themes and brands inside each other, in every order over three elements", code == 0 and len(marks) == 12 and not wrong, wrong[:3] or css)
case("what no mode changes is written once", css.count("--c-still:") == 1 and css.count("--c-p1:") == 1 and css.count("--button-bg:") == 1, css)
case("a switch only where a token changes itself and follows another dimension", "--_theme-dark: initial;" in css and "--_brand" not in css and css.count("var(--_theme-dark, ") == 1, css)
code, css = run("export", TMP / "sound.json", "--to", "css")
case("no switch where none is needed", "--_" not in css and ':root, [data-theme="light"] {' in css and ":root, [data-theme] {\n  --button-background: var(--color-action-default);" in css, css)
case("a mode without a value of its own goes back to the first inside another", worked_out(run("export", TMP / "nest.json", "--to", "css")[1], [{"theme": "dark"}, {"theme": "night"}])["--c-text"] == "#666666")

shutil.rmtree(TMP)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
