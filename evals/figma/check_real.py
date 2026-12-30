#!/usr/bin/env python3
"""Judge the stored reading of a real Figma file again, and try the scripts for inventory, flow and comparison on small invented parts.

readings/booking.json was read from a file made for this test, with invented content and planted faults. No file is opened here.
"""
import json, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "plugins/process/xnm-product-design/skills"
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:900])


def run(skill, script, *args):
    r = subprocess.run([sys.executable, str(SKILLS / skill / "scripts" / script), *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    code, out = run("xnm-figma-production", "figma_qa.py", "check", HERE / "readings/booking.json", "--json", tmp / "r.json")
    found = json.loads((tmp / "r.json").read_text())["findings"]
    planted = json.loads((HERE / "readings/planted.json").read_text())
    for what, rule, level, node in planted["found"]:
        case("found: " + what, any((f["code"], f["level"], f["node"]) == (rule, level, node) for f in found), out)
    case("the sound screen has no failure and no warning", not [f for f in found if f["node"] == planted["sound"] and f["level"] in ("fail", "warn")], out)

    frame = lambda i, name, **k: dict({"id": i, "page": "P", "section": "", "name": name, "width": 390, "height": 844, "texts": {i + "1": name}, "components": [], "links": [], "image_hash": "a-1"}, **k)
    a, b, c, d = frame("1:1", "Start", links=["1:2"], start=True), frame("1:2", "Pay", links=["1:3"]), frame("1:3", "Help", back=True), frame("1:4", "Voucher", links=["1:2"], maybe_start=True)
    put = lambda name, x: (tmp / name).write_text(json.dumps(x)) and tmp / name
    p1, p2 = put("p1.json", {"frames": [a, b], "next": ["1:3", "1:4"]}), put("p2.json", {"frames": [c, d], "next": []})
    code, out = run("xnm-design-baseline", "inventory_join.py", tmp / "half.json", p1, "--baseline", "One")
    case("an inventory with frames still to read is not complete", code == 1 and "1:3" in out, out)
    code, out = run("xnm-design-baseline", "inventory_join.py", tmp / "old.json", p1, p2, "--baseline", "One")
    case("both parts make one inventory", code == 0 and len(json.loads((tmp / "old.json").read_text())["frames"]) == 4, out)
    code, out = run("xnm-design-baseline", "inventory_join.py", tmp / "x.json", p1, put("p3.json", {"frames": [dict(b, name="Other")]}), "--baseline", "One")
    case("a frame that changed between two parts stops it", code == 2 and "changed between" in out, out)
    code, out = run("xnm-design-baseline", "screen_flow_check.py", tmp / "old.json")
    case("a start Figma made by itself is reported as not reachable", "Voucher" in out and "by itself" in out, out)
    case("a link back is a way out", not [x for x in out.splitlines() if "dead end" in x and "Help" in x], out)
    new = json.loads((tmp / "old.json").read_text())
    new["frames"][1].update(name="Payment", image_hash="b-2")
    code, out = run("xnm-design-change-log", "inventory_diff.py", tmp / "old.json", put("new.json", new))
    case("a new name does not hide a change that is only seen", "frame renamed" in out and "visual change" in out, out)
print("%d cases: %s" % (done, "ALL PASSED" if not bad else "%d FAILED" % bad))
sys.exit(1 if bad else 0)
