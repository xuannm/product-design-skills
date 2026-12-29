#!/usr/bin/env python3
"""Tests of system_check.py with planted faults."""
import contextlib, copy, importlib.util, io, json, pathlib, shutil, sys, tempfile

spec = importlib.util.spec_from_file_location("system_check", pathlib.Path(__file__).resolve().with_name("system_check.py"))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
TMP = pathlib.Path(tempfile.mkdtemp())
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:500])


def run(system, *pages):
    (TMP / "c.json").write_text(json.dumps(system))
    names = []
    for i, p in enumerate(pages):
        (TMP / ("s%d.html" % i)).write_text(p)
        names.append(str(TMP / ("s%d.html" % i)))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = sc.main([str(TMP / "c.json")] + names)
    return code, out.getvalue()


B = {"name": "button", "purpose": "Starts the action of a view", "not_for": "Going to another page: link", "interactive": True, "anatomy": ["label"], "properties": {"variant": ["primary", "quiet"]},
     "states": ["default", "focus", "disabled"], "keyboard": "Enter or Space", "name_from": "label", "content": "One to three words", "narrow": "Full width"}
R = {"name": "row", "purpose": "One order", "not_for": "A setting", "anatomy": ["name", "date"], "states": ["default", "late"], "content": "Name wraps, date does not", "narrow": "Date below name"}
SYS = {"components": [B, R]}
GOOD = '<html data-screen="primary secondary data empty theme"><button data-component="button" data-variant="primary" data-state="default">Send</button><button data-component="button" data-variant="quiet">Back</button><div data-component="row" data-state="late"><input></div></html>'
code, out = run(SYS, GOOD)
case("a sound system on its screens is silent", code == 0 and "0 failed, 0 warnings, 0 not shown, 0 notes" in out, out)


def fault(name, words, system=SYS, page=GOOD, code_wanted=1):
    code, out = run(system, page)
    case(name, code == code_wanted and words in out, out)


def without(key, i=0):
    s = copy.deepcopy(SYS)
    s["components"][i].pop(key)
    return s


fault("a component without a purpose", "has no purpose", without("purpose"))
fault("a control without keyboard", "has no keyboard", without("keyboard"))
s = copy.deepcopy(SYS); s["components"][0]["states"] = ["default", "disabled"]
fault("a control without a focus state", "no state focus", s)
fault("a component nobody needs", "stands on no screen", {"components": SYS["components"] + [dict(R, name="carousel")]})
fault("a component nobody described", "card is used and not described", page=GOOD.replace("</html>", '<div data-component="card"></div></html>'))
fault("a variant nobody described", "variant is danger", page=GOOD.replace("quiet", "danger"))
fault("a property nobody described", "no property tone", page=GOOD.replace('data-variant="quiet"', 'data-variant="quiet" data-tone="x"'))
fault("a loose control is a warning", "a select that belongs to no component", page=GOOD.replace("</html>", "<p><br><img src=x></p><select></select></html>"), code_wanted=0)
fault("a control inside a component is not loose", "0 warnings", code_wanted=0)
fault("screens that are not there are named", "empty or error", page=GOOD.replace(" empty", ""), code_wanted=0)
fault("a variant without a screen is a note", "never seen on a screen: quiet", page=GOOD.replace('data-variant="quiet"', ""), code_wanted=0)
case("a wrong file ends with 2", run({"components": []})[0] == 2 and run([1])[0] == 2)
shutil.rmtree(TMP)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
