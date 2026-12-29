#!/usr/bin/env python3
"""Pairs of design and build with planted deviations, and the cases about checking a build.

  python evals/build-check/make.py --check                form of cases.json; no browser
  python evals/build-check/make.py --pictures <folder>    design and build of each picture case, not kept in the repository
  python evals/build-check/make.py --script               runs image_compare.py on all picture cases and counts places found, missed and wrongly reported (needs playwright, Pillow)

The screens are those of evals/visual-critique/screens.py; what is a fault of design there is here a deviation of the build from an approved design."""
import importlib.util, json, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "visual-critique"))
from screens import BASE, FAULTS, SCREENS
from make import page as faulty                                                  # noqa: E402
PARITY = HERE.parents[1] / "plugins/process/xnm-product-design/skills/xnm-design-build-parity/scripts/image_compare.py"
# changes that are no defect: content that moves, rendering, a mask for it
QUIET = {"price": ("", ".price,.num"), "smoothing": ("body{-webkit-font-smoothing:antialiased;letter-spacing:.002em}", None)}


def html(screen, names, extra=""):
    return faulty(screen, names).replace("</style>", extra + "</style>", 1)


def cases():
    return json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]


def shots(folder):
    from playwright.sync_api import sync_playwright
    folder, places = pathlib.Path(folder), {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for c in cases():
            if "build" not in c:
                continue
            s, b = SCREENS[c["screen"]], c["build"]
            (folder / c["id"]).mkdir(parents=True, exist_ok=True)
            for side, names, w, h, scale, text in (("design", [], s["w"], s["h"], 1, {}), ("build", b.get("faults", []), b.get("width", s["w"]), b.get("height", s["h"]), b.get("scale", 1), b.get("text", {}))):
                tab = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
                body = html(c["screen"], names, b.get("css", "") if side == "build" else "")
                for old, new in text.items():
                    if old not in body:
                        raise ValueError("%s: %r is not on the screen" % (c["id"], old))
                    body = body.replace(old, new)
                tab.set_content(body)
                tab.wait_for_timeout(50)
                tab.screenshot(path=str(folder / c["id"] / (side + ".png")))
                if side == "build":
                    boxes = []
                    for n in names:
                        boxes.append(tab.evaluate("s => [...document.querySelectorAll(s)].map(e => e.getBoundingClientRect()).filter(b => b.width).map(b => [b.left, b.top, b.width, b.height])", FAULTS[n][1]))
                    places[c["id"]] = boxes
                tab.close()
        browser.close()
    return places


def meet(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def script():
    found = missed = refused = quiet_ok = quiet = 0
    bad = []
    with tempfile.TemporaryDirectory() as t:
        places = shots(t)
        for c in cases():
            if "build" not in c:
                continue
            f = pathlib.Path(t) / c["id"]
            args = [sys.executable, str(PARITY), str(f / "design.png"), str(f / "build.png"), "--out", str(f / "o")]
            if c.get("mask"):
                (f / "m.json").write_text(json.dumps(c["mask"]))
                args += ["--mask", str(f / "m.json")]
            r = subprocess.run(args, capture_output=True, text=True)
            want = c["script"]
            if want == "refuses":
                refused += r.returncode == 3
                bad += [] if r.returncode == 3 else ["%s was compared although it cannot be" % c["id"]]
                continue
            regions = [x["region"] for x in json.loads((f / "o/regions.json").read_text())["regions"]]
            if want == "nothing":
                quiet += 1
                quiet_ok += not regions
                bad += ["%s reports %d places" % (c["id"], len(regions))] if regions else []
                continue
            for n, boxes in zip(c["build"].get("faults", []), places[c["id"]]):
                hit = any(meet(b, r0) for b in boxes for r0 in regions)
                found, missed = found + hit, missed + (not hit)
                bad += [] if hit else ["%s: %s not found" % (c["id"], n)]
    print("Planted deviations met by a reported place: %d of %d. Pairs that cannot be compared and were refused: %d. Pairs without a defect and without a report: %d of %d" % (found, found + missed, refused, quiet_ok, quiet))
    print("\n".join(bad))
    print("ALL PASSED" if not bad else "FAILED: %d" % len(bad))
    return 1 if bad else 0


def check():
    held, bad = cases(), []
    if len({c["id"] for c in held}) != len(held):
        bad.append("an id twice")
    for c in held:
        if not c["key"] or not c["must_not"] or c["set"] not in ("development", "held-out"):
            bad.append("%s: form" % c["id"])
        for n in c.get("build", {}).get("faults", []):
            if n not in FAULTS or FAULTS[n][4] and c["screen"] not in FAULTS[n][4]:
                bad.append("%s: %s does not fit" % (c["id"], n))
        for old in c.get("build", {}).get("text", {}):
            if old not in SCREENS[c["screen"]]["body"]:
                bad.append("%s: text not there" % c["id"])
    print("FAILED: " + "; ".join(bad) if bad else "ALL PASSED: %d cases, %d with pictures. Form only" % (len(held), sum("build" in c for c in held)))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    if sys.argv[1:] == ["--script"]:
        sys.exit(script())
    if sys.argv[1:2] == ["--pictures"] and len(sys.argv) == 3:
        shots(sys.argv[2])
        sys.exit(0)
    sys.exit(__doc__)
