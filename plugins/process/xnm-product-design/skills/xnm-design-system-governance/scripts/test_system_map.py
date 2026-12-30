#!/usr/bin/env python3
"""Tests of system_map.py. The main reading has the form and the faults of one that system_map.js made on an invented page in Figma; what is sound must stay silent."""
import contextlib, copy, importlib.util, io, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("system_map", HERE / "system_map.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
TMP = pathlib.Path(tempfile.mkdtemp())
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:900])


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = tool.main([str(a) for a in args])
    return code, out.getvalue()


def file(name, data):
    p = TMP / name
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def alias(name, light, dark):
    return {name: {"collection": "Roles", "values": {"Light": "{%s}" % light, "Dark": "{%s}" % dark}}}


ids = iter(range(100, 9999))
new = lambda: "1:%d" % next(ids)
MAIN, PAGE, TEXT, DANGER, BORDER, ONACT = "color/action/primary", "color/surface/page", "color/text/default", "color/status/danger", "color/border/default", "color/text/on-action"
bind = lambda token, on, owner, ground="", variant="", n=1: dict({"token": token, "on": on, "owner": owner, "variant": variant, "n": n, "at": [new()]}, **({"ground": ground} if on in ("text", "icon") else {}))
use = lambda part, owner, variant="", n=1: {"part": part, "variant": variant, "library": False, "owner": owner, "n": n, "at": [new() for _ in range(n)]}
part = lambda i, build, variants=(): [{"id": i, "build": build, "variants": list(variants), "description": "", "properties": []}]
TOKENS = {"blue/600": "#1f5fd0", "blue/300": "#8ab4ff", "red/600": "#c62828", "red/300": "#ff9a9a", "white": "#ffffff", "grey/900": "#1b1b1f", "grey/300": "#c4c4cc"}
TOKENS = {k: {"collection": "Primitive", "values": {"Mode 1": v}} for k, v in TOKENS.items()}
for a in (alias(MAIN, "blue/600", "blue/300"), alias("color/link/mark", "blue/600", "blue/600"), alias(DANGER, "red/600", "red/300"), alias(TEXT, "grey/900", "white"), alias(ONACT, "white", "grey/900"), alias(PAGE, "white", "grey/900"), alias(BORDER, "grey/300", "grey/300")):
    TOKENS.update(a)


def sound():
    """Two parts with every state, used as they are."""
    vs = ["Tone=%s, State=%s" % (t, s) for t in ("Main", "Quiet") for s in ("Default", "Pressed", "Focus")]
    d = {"reader": "system-map-1", "roots": ["0:1"], "file": "Invented", "page": "A", "pages": ["A"], "next": [], "detached": [], "hand": [], "shapes": [], "tokens": copy.deepcopy(TOKENS),
         "parts": {"Button": part("1:1", "H(T)", vs), "Notice": part("1:2", "H(G T)")}, "uses": [], "binds": []}
    for v in vs:
        d["binds"] += [bind(MAIN, "ground", "part:Button", variant=v), bind(ONACT, "text", "part:Button", MAIN, v)]
    d["binds"] += [bind(PAGE, "ground", "part:Notice"), bind(DANGER, "icon", "part:Notice", PAGE), bind(TEXT, "icon", "part:Notice", PAGE)]
    for i in (1, 2, 3):
        s = "screen:S-0%d#2:%d" % (i, i)
        d["uses"] += [use("Button", s, vs[0], 2), use("Notice", s)]
        d["binds"] += [bind(PAGE, "ground", s), bind(TEXT, "text", s, PAGE)]
    return d


def broken():
    d = sound()
    d["parts"] = {"Button": part("1:1", "H(T)", ["Tone=Main, State=Default", "Tone=Main, State=Hover", "Tone=Main, State=Pressed", "Tone=Quiet, State=Default", "Tone=Quiet, State=Hover"]),
                  "Tag": part("1:3", "H(G T)"), "Badge": part("1:4", "H(G T)"), "Card": part("1:5", "V(G T <Button>)")}
    d["uses"], d["binds"] = [use("Button", "part:Card", "Tone=Main, State=Default")], [b for b in d["binds"] if b["owner"] == "part:Button" and "Focus" not in b["variant"]]
    d["binds"] += [bind("white", "ground", "part:Card"), bind(DANGER, "icon", "part:Card", "white"), bind(PAGE, "ground", "part:Tag")]
    for i in (1, 2, 3):
        s = "screen:S-0%d#2:%d" % (i, i)
        d["uses"] += [use("Button", s, "Tone=Main, State=Default", 2), use("Card", s), use("Tag", s, n=2)]
        d["hand"] += [{"part": "Button", "layer": "", "field": f, "to": to, "owner": s, "n": 1, "at": [new()]} for f, to in (("fills", DANGER), ("width", "20"))]
        d["binds"] += [bind(BORDER, "ground", s), bind(TEXT, "text", s, BORDER)]
        d["shapes"] += [{"build": b, "owner": s, "inside": "", "n": 1, "at": [new()]} for b in ("V(G T <Button>)", "H(G V(T <Tag>))")]
        d["detached"].append({"id": new(), "name": "Badge", "owner": s, "from": "1:4"})
    return d


code, out = run("find", file("sound.json", sound()))
case("a sound system is left alone", code == 0 and "0 candidates" in out, out)
B = broken()
code, out = run("find", file("b.json", B), "--json", TMP / "f.json")
rows = json.loads((TMP / "f.json").read_text())["rows"]
has = lambda group, *w: any(r["id"].startswith(group) and all(x in r["what"] + r["evidence"] for x in w) for r in rows)
case("two parts built alike are a question, not a verdict", any(r["id"].startswith("DUP") and "Badge" in r["what"] and "Tag" in r["what"] and r["sure"] == "ask" for r in rows), out)
case("the combination that is not drawn", has("GAP", "1 of 6", "Tone=Quiet, State=Pressed"), out)
case("no focus", has("GAP", "Button has no focus"), out)
case("the same change by hand on three screens", has("GAP", "fills changed by hand to " + DANGER, "3 of 7"), out)
case("a width is how it is placed, no demand", not has("GAP", "width"), out)
case("detached parts", has("GAP", "Badge: 3 detached beside 0"), out)
case("a border token as a fill", has("ROL", BORDER, "border used on a fill"), out)
case("a raw value used directly", any(r["sure"] == "certain" and r["what"].startswith("white") for r in rows), out)
case("a status colour without status is asked", any(r["sure"] == "ask" and DANGER in r["what"] and "Card" in r["what"] for r in rows), out)
case("a frame built like a part", has("REU", "3 frames built like Card"), out)
case("a build without a part", has("REU", "same build 3 times"), out)
case("nothing else", len(rows) == 10 and code == 1, "\n".join(r["id"] + " " + r["what"] for r in rows))
case("--least is obeyed", "same build" not in run("find", TMP / "b.json", "--least", "4")[1])

s = sound()
s["tokens"].update(dict(alias("color/on-danger", "white", "white"), **alias("notice/ground", "white", "white")))
s["binds"] += [bind("color/on-danger", "text", "screen:S-01#2:1", MAIN), bind("color/status/danger", "ground", "screen:S-01#2:1"), bind("notice/ground", "ground", "part:Button"), bind("gone", "ground", "part:Button")]
code, out = run("find", file("pair.json", s))
case("a text made for another ground", "made to stand on danger, stands on " + MAIN in out, out)
case("the token of another part", "a token of notice used in Button" in out, out)
case("a variable that is gone", "no longer exists" in out, out)
s = sound(); s["tokens"].update(alias("color/action/disabled", "blue/300", "blue/300")); s["binds"].append(bind("color/action/disabled", "ground", "part:Button", variant="Tone=Main, State=Default"))
case("the token of another state", "a token for disabled in Tone=Main, State=Default" in run("find", file("state.json", s))[1])
s = sound(); s["parts"]["ButtonOld"] = part("1:9", "H(T)")
case("a name that differs by its ending", "Button (6 used) and ButtonOld (0 used)" in run("find", file("old.json", s))[1])
s = sound(); s["tokens"] = {k: dict(v, collection="Colours") for k, v in s["tokens"].items()}; s["binds"].append(bind("white", "ground", "part:Button"))
case("without tiers no token skips one", run("find", file("flat.json", s))[0] == 0)

plan = [{"id": "P1", "change": "merge", "part": "Tag", "into": "Badge"}, {"id": "P2", "change": "rebind", "token": BORDER, "to": PAGE}, {"id": "P3", "change": "add-variant", "part": "Button"}, {"id": "P4", "change": "change-value", "token": "blue/600"},
        {"id": "P5", "change": "use-part", "part": "Card", "build": "V(G T <Button>)"}, {"id": "P6", "change": "rename", "part": "Button"}, {"id": "P7", "change": "change-look", "part": "Badge"}, {"id": "P8", "change": "remove", "part": "Slider"}]
code, out = run("impact", file("plan.json", plan), TMP / "b.json", "--json", TMP / "i.json")
r = {x["id"]: x for x in json.loads((TMP / "i.json").read_text())["rows"]}
case("what breaks makes the exit code 1", code == 1 and r["P6"]["way"] == r["P1"]["way"] == "breaks", out)
case("a part inside a part reaches further", r["P6"]["parts"] == ["Card"] and r["P6"]["screens"] == 3 and r["P6"]["places"] == 7, r["P6"])
case("changes by hand that can be lost", any("6 changes made by hand" in n for n in r["P6"]["notes"]), r["P6"])
case("detached copies are not reached", any("3 detached copies" in n for n in r["P7"]["notes"]), r["P7"])
case("a raw value reaches the roles on it", MAIN in " ".join(r["P4"]["notes"]) and r["P4"]["parts"] == ["Button", "Card"] and r["P4"]["screens"] == 3, r["P4"])
case("rebinding says in which modes the look changes", any("looks different in Light, Dark" in n for n in r["P2"]["notes"]) and r["P2"]["places"] == 3, r["P2"])
case("an addition breaks nothing", r["P3"]["way"] == "adds")
case("using a part counts the frames", r["P5"]["places"] == 3 and r["P5"]["way"] == "single places", r["P5"])
case("nothing counted is not unused", any("not the same as unused" in n for n in r["P8"]["notes"]), r["P8"])
s = sound(); s["binds"].append(bind("color/link/mark", "ground", "screen:S-01#2:1"))
out = run("impact", file("same.json", [{"id": "P1", "change": "rebind", "token": "color/link/mark", "to": MAIN}]), file("mark.json", s))[1]
case("the same in one mode, not in the other", "looks different in Dark, the same in Light" in out, out)

s = sound(); s["pages"] = ["A", "B"]; s["next"] = [["3:1", "", "", "", ""]]
out = run("find", file("cut.json", s))[1]
case("what was not read is said", "pages not read: B" in out and "stopped before the end" in out, out)
rest = dict(sound(), roots=["3:1"], uses=[], binds=[], parts={}, pages=["A", "B"])
case("the second answer closes the gap", "stopped" not in run("find", TMP / "cut.json", file("rest.json", rest))[1])
case("the same page twice is refused", run("find", TMP / "b.json", TMP / "b.json")[0] == 2)
case("another file is refused", run("find", file("no.json", {"nodes": []}))[0] == 2)
case("an unknown change is refused", run("impact", file("x.json", [{"id": "P1", "change": "improve", "part": "Tag"}]), TMP / "b.json")[0] == 2)
case("a merge without a goal is refused", run("impact", file("y.json", [{"id": "P1", "change": "merge", "part": "Tag"}]), TMP / "b.json")[0] == 2)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
