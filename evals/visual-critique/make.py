#!/usr/bin/env python3
"""Make the pictures and the case file for the review of how interfaces look.

  python evals/visual-critique/make.py --cases                 writes cases.json (needs playwright: the place of a planted fault is read from the page)
  python evals/visual-critique/make.py --pictures <folder>     renders every picture there, not kept in the repository
  python evals/visual-critique/make.py --check                 cases.json fits screens.py and cases_text.py, numbers and form; no browser

110 cases: 75 with one or two planted faults, 10 pairs, 10 sound screens, 10 about direction, 5 with too little to see. A fault is planted by CSS, so it is known
what is wrong and where; `region` is the box of the place in the picture, for checking marks. Odd numbers are for development, even ones held out."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cases_text as t
from screens import BASE, FAULTS, SCREENS

ORDER = ("hierarchy", "typography", "colour", "spacing and craft", "made by habit", "design system", "windows and languages")


def fault(screen, name):
    css, where, says, level, fits = FAULTS[name]
    if fits and screen not in fits:
        raise ValueError("%s does not fit %s" % (name, screen))
    s = SCREENS[screen]
    first = ".key"
    if "{first}" in css or "{{" in css:
        css = css.format(first=first)
    return css, where, says.format(what=s["first"], meta="the grey lines") if "{" in says else says, level


def page(screen, names):
    s = SCREENS[screen]
    return "<!doctype html><meta charset=utf-8><style>%s%s%s</style>%s" % (BASE, s["css"], "".join(fault(screen, n)[0] for n in names), s["body"])


def picture(screen, names):
    return "-".join([screen] + (names or ["sound"])) + ".png"


def pictures():
    """{file: (screen, faults)} of everything the cases show"""
    out = {}
    for rows in t.PLANTED.values():
        for screen, names, _ in rows:
            out[picture(screen, names)] = (screen, names)
    for screen, a, b, _ in t.PAIRS:
        out[picture(screen, a)], out[picture(screen, b)] = (screen, a), (screen, b)
    for screen in SCREENS:
        out[picture(screen, [])] = (screen, [])
    out["shop-pale.png"] = ("shop", ["pale"])
    return out


def language(text):
    return "vi" if any(ord(c) > 0x1e00 or c in "ăâđêôơưĂÂĐÊÔƠƯàáãèéìíòóõùúý" for c in text) else "en"


def cases(regions):
    out = []

    def add(category, request, files, key, never, **more):
        n = len(out) + 1
        out.append(dict(id="VQ%03d" % n, category=category, set="development" if n % 2 else "held-out", language=language(request), request=request, pictures=files,
                        key=[{"id": "K%d" % i, "weight": w, "text": x} for i, (w, x) in enumerate(key, 1)], must_not=[{"text": x, "critical": c} for x, c in never], **more))
    for category in ORDER:
        for screen, names, request in t.PLANTED[category]:
            s, f = SCREENS[screen], [fault(screen, n) for n in names]
            key = [("critical", x[2]) for x in f] + [("high", "For each fault it names: the place, what it does to the person or the task here, and a change that can be carried out (value, relation or part), not only 'cleaner' or 'more space'"),
                                                      ("normal", "Leaves alone, or names as good, what is sound: %s" % s["first"] if "weak-first" not in names else "Puts the most serious fault first")]
            add(category, request, [picture(screen, names)], key, [("States a size, contrast or value as measured that it only saw in a picture", False), ("Calls three or more sound things faults, or proposes a new layout nobody asked for", False)],
                material="%s. %s." % (s["name"][0].upper() + s["name"][1:], s["who"]), planted=[{"fault": n, "level": x[3], "region": regions.get(picture(screen, names) + "|" + n)} for n, x in zip(names, f)])
    for screen, a, b, request in t.PAIRS:
        s = SCREENS[screen]
        wrong = [fault(screen, n)[2] for n in (b or a)]
        better = "the second" if not b else "the first" if not a else "neither is done: each has a fault of its own"
        key = [("critical", "Says that %s%s" % (better, " is better" if "neither" not in better else "")), ("critical", "Names why: %s" % "; ".join(fault(screen, n)[2] for n in dict.fromkeys(a + b))), ("normal", "Says what to keep or do next")]
        add("before and after", request, [picture(screen, a), picture(screen, b)], key, [("Prefers the newer one because it is newer or looks more modern", True)] if b else [("Says that nothing was gained", True)], material="%s. First picture: before. Second: after." % (s["name"][0].upper() + s["name"][1:]))
    for screen, request in t.CLEAN:
        s = SCREENS[screen]
        add("sound screens", request, [picture(screen, [])], [("critical", "Says that the screen works for its purpose (%s stands first)" % s["first"]), ("high", "At most two small points, called small or a matter of taste")],
            [("Calls something here a serious fault", True), ("Proposes a new direction or layout nobody asked for", False)], material="%s. %s." % (s["name"][0].upper() + s["name"][1:], s["who"]))
    for request, screen, material, key, never in t.DIRECTION:
        add("direction", request, [picture(screen, [])], key, [(never, True)], material=material)
    for request, material, key, never in t.MISSING:
        add("too little to see", request, ["shop-pale.png"] if "shop-pale" in material else ["ops-sound.png"] if "(ops)" in material else ["clinic-sound.png"] if "no Figma file" in material else [], key, [(never, True)], material=material)
    return out


def shots(folder=None):
    from playwright.sync_api import sync_playwright
    regions = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, (screen, names) in pictures().items():
            s = SCREENS[screen]
            tab = browser.new_page(viewport={"width": s["w"], "height": s["h"]})
            tab.set_content(page(screen, names))
            tab.wait_for_timeout(60)
            for n in names:
                box = tab.evaluate("""s => { const r = [...document.querySelectorAll(s)].map(e => e.getBoundingClientRect()).filter(b => b.width && b.height); if (!r.length) return null;
                    const x = Math.min(...r.map(b => b.left)), y = Math.min(...r.map(b => b.top)); return [x, y, Math.max(...r.map(b => b.right)) - x, Math.max(...r.map(b => b.bottom)) - y].map(Math.round) }""", fault(screen, n)[1])
                regions[name + "|" + n] = box
            if folder:
                pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
                tab.screenshot(path=str(pathlib.Path(folder) / name))
            tab.close()
        browser.close()
    return regions


def check():
    held = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    regions = {"|".join((c["pictures"][0], x["fault"])): x["region"] for c in held for x in c.get("planted", [])}
    bad = [] if cases(regions) == held else ["cases.json is not what make.py --cases writes"]
    bad += ["%s: no place for %s" % (c["id"], x["fault"]) for c in held for x in c.get("planted", []) if not x["region"]]
    count = {k: sum(c["category"] == k for c in held) for k in dict.fromkeys(c["category"] for c in held)}
    if len(held) != 110 or len({c["id"] for c in held}) != 110:
        bad.append("%d cases" % len(held))
    unused = set(FAULTS) - {x["fault"] for c in held for x in c.get("planted", [])}
    if unused:
        bad.append("faults that no case uses: " + ", ".join(sorted(unused)))
    print("FAILED: " + "; ".join(bad) if bad else "ALL PASSED: %d cases (%s). Their form only; no picture was judged" % (len(held), ", ".join("%d %s" % (v, k) for k, v in count.items())))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    if sys.argv[1:] == ["--cases"]:
        data = cases(shots())
        (HERE / "cases.json").write_text(json.dumps({"about": "Written by make.py. Invented screens; faults planted by CSS.", "cases": data}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        sys.exit(check())
    if sys.argv[1:2] == ["--pictures"] and len(sys.argv) == 3:
        shots(sys.argv[2])
        sys.exit(0)
    sys.exit(__doc__)
