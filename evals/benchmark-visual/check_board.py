#!/usr/bin/env python3
"""Build the invented board anew and open it in a browser.  Run: python evals/benchmark-visual/check_board.py [--pictures <folder>]

Looks at what a text check cannot see: every note box lies on the same share of its picture in the wide and the narrow window, no marker leaves
the picture, notes and products can be switched, a picture opens in full size, nothing is wider than the window, and nothing is asked from the network.
Without playwright and a browser this part is SKIPPED. It does not judge whether the board is good.
"""
import json, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPT = next(ROOT.glob("plugins/*/*/skills/xnm-design-benchmark-research/scripts/visual_board.py"))
EXAMPLE = ROOT / "docs" / "examples" / "benchmark"
faults, skipped = [], 0


def check(name, ok, detail=""):
    if not ok:
        faults.append("%s: %s" % (name, detail))


def run(*args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT)] + [str(a) for a in args], capture_output=True, text=True)


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    r = run("example", tmp / "b")
    check("example", r.returncode == 0, r.stderr)
    for f in sorted((tmp / "b").iterdir()):
        check("docs/examples/benchmark/%s is the one the script makes" % f.name, (EXAMPLE / f.name).exists() and (EXAMPLE / f.name).read_bytes() == f.read_bytes(), "run the example again")
    r = run("build", tmp / "b" / "board.json", "--out", tmp / "board.html")
    check("build", r.returncode == 0, r.stdout)
    check("docs/examples/benchmark/board.html is up to date", (EXAMPLE / "board.html").read_bytes() == (tmp / "board.html").read_bytes(), "build it again")
    board = json.loads((tmp / "b" / "board.json").read_text(encoding="utf-8"))
    want = {a["id"]: a["region"] for a in board["annotations"]}
    try:
        from playwright.sync_api import Error, sync_playwright
        play = sync_playwright().start()
        try:
            browser = play.chromium.launch()
        except Error:
            browser = play.chromium.launch(channel="chrome")
    except Exception as e:
        skipped = 1
        reason = str(e).split("\n")[0][:80]
    else:
        for w, h in ((1440, 900), (390, 844)):
            page = browser.new_page(viewport={"width": w, "height": h})
            asked = []
            page.on("request", lambda q: asked.append(q.url) if not q.url.startswith(("file:", "data:")) else None)
            page.goto((tmp / "board.html").as_uri())
            for x in page.evaluate("""() => [...document.querySelectorAll('.shot')].flatMap(s => { const p = s.querySelector('img').getBoundingClientRect(); return [...s.querySelectorAll('[data-note]')].map(g => { const b = g.querySelector('.box').getBBox(), v = g.ownerSVGElement.viewBox.baseVal, m = g.ownerSVGElement.getBoundingClientRect(), k = g.querySelector('circle').getBoundingClientRect(); return { id: g.dataset.note, box: [b.x / v.width, b.y / v.height, b.width / v.width, b.height / v.height], over: [Math.abs(m.width - p.width), Math.abs(m.height - p.height)], out: Math.max(p.left - k.left, k.right - p.right, p.top - k.top, k.bottom - p.bottom) } }) })"""):
                check("%d px, %s stands where the register says" % (w, x["id"]), all(abs(a - b) < .004 for a, b in zip(x["box"], want[x["id"]])), x["box"])
                check("%d px, the notes of %s cover the picture exactly" % (w, x["id"]), max(x["over"]) < 1.5, x["over"])
                check("%d px, the marker of %s stays on the picture" % (w, x["id"]), x["out"] < 2, x["out"])
            check("%d px, nothing is wider than the window" % w, page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            ratio = page.evaluate("[...document.querySelectorAll('.shot img')].map(i => Math.abs(i.clientWidth / i.clientHeight - i.naturalWidth / i.naturalHeight) / (i.naturalWidth / i.naturalHeight))")
            check("%d px, proportions kept" % w, max(ratio) < .02, max(ratio))
            page.uncheck("#notes")
            check("%d px, the clean view" % w, page.evaluate("[...document.querySelectorAll('main .shot svg')].every(s => getComputedStyle(s).display === 'none')"))
            page.check("#notes")
            page.uncheck("input[name=product][value=moss]")
            check("%d px, a product can be left out" % w, page.evaluate("[...document.querySelectorAll('[data-product=moss]')].every(x => x.hidden)"))
            page.locator(".shot").first.click()
            check("%d px, a picture opens" % w, page.evaluate("document.querySelector('dialog').open && !!document.querySelector('dialog img') && !!document.querySelector('dialog svg')"))
            page.keyboard.press("Escape")
            check("%d px, and closes with Escape" % w, not page.evaluate("document.querySelector('dialog').open"))
            check("%d px, no network" % w, not asked, asked[:2])
            if "--pictures" in sys.argv:
                page.reload()
                page.screenshot(path=str(pathlib.Path(sys.argv[sys.argv.index("--pictures") + 1]) / ("board-%d.png" % w)), full_page=True)
        browser.close()
        play.stop()
for f in faults:
    print("FAIL", f)
print("Visual board: %s%s" % ("%d FAILURES" % len(faults) if faults else "ALL PASSED", "; 1 SKIPPED, no browser here (%s)" % reason if skipped else ", opened in a browser" if not faults else ""))
sys.exit(1 if faults else 0)
