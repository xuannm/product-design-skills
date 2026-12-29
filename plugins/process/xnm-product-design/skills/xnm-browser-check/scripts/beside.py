#!/usr/bin/env python3
"""Lay the pictures of two versions side by side, and say how much of each picture changed.

  python beside.py before.png after.png [more pairs ...] [--out beside.png]
  python beside.py run-1 run-2 [--out beside.png]        two folders of page_run.py or page_check.py: pictures of the same name belong together

Needs playwright with Chromium, like page_run.py; without it nothing is made and the exit code is 3. Pictures without a partner are named and left out.
"changed" is the share of points whose colour differs clearly. It says where to look. It does not say that something got better, or that a change is a fault.
"""
import base64, html, json, pathlib, sys

KINDS = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg"}
PAGE = """<!doctype html><style>body{margin:0;padding:24px;background:#8a8a8a;font:16px/1.4 sans-serif;color:#000}section{display:flex;gap:24px;margin-bottom:32px;align-items:flex-start}
figure{margin:0;background:#fff}figcaption{padding:6px 10px}img{display:block;max-width:%dpx}</style>%s"""
DIFF = """async ([a, b]) => { const load = s => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = s; }); const [x, y] = await Promise.all([load(a), load(b)]);
const w = Math.max(x.width, y.width), h = Math.max(x.height, y.height), data = i => { const c = Object.assign(document.createElement('canvas'), { width: w, height: h }).getContext('2d'); c.fillStyle = '#f0f'; c.fillRect(0, 0, w, h); c.drawImage(i, 0, 0); return c.getImageData(0, 0, w, h).data; };
const p = data(x), q = data(y); let n = 0; for (let i = 0; i < p.length; i += 4) if (Math.abs(p[i] - q[i]) + Math.abs(p[i + 1] - q[i + 1]) + Math.abs(p[i + 2] - q[i + 2]) > 60) n++; return { share: n / (w * h), sizes: [x.width, x.height, y.width, y.height] }; }"""


def pairs(args):
    """([(name, before, after)], [names without a partner])"""
    a = [pathlib.Path(x) for x in args]
    if len(a) == 2 and all(x.is_dir() for x in a):
        one, two = ({f.relative_to(x).as_posix(): f for f in sorted(x.rglob("*")) if f.suffix.lower() in KINDS} for x in a)
        return [(n, one[n], two[n]) for n in one if n in two], sorted(set(one) ^ set(two))
    if len(a) % 2 or not a or not all(x.is_file() and x.suffix.lower() in KINDS for x in a):
        return None, []
    return [(a[i + 1].name, a[i], a[i + 1]) for i in range(0, len(a), 2)], []


def main(argv=None):
    argv, out = list(sys.argv[1:] if argv is None else argv), pathlib.Path("beside.png")
    if "--out" in argv and argv.index("--out") + 1 < len(argv):
        i = argv.index("--out")
        out = pathlib.Path(argv[i + 1])
        del argv[i:i + 2]
    found, alone = pairs(argv)
    if found is None or any(a.startswith("--") for a in argv):
        print(__doc__)
        return 2
    for n in alone:
        print("no partner: %s" % n)
    if not found:
        print("No two pictures belong together; nothing was made")
        return 2
    try:
        from playwright.sync_api import sync_playwright, Error
    except ImportError:
        print("unverified: playwright is not here, no picture was made")
        return 3
    data = lambda f: "data:image/%s;base64,%s" % (KINDS[f.suffix.lower()], base64.b64encode(f.read_bytes()).decode())
    rows, results, wide = [], [], 0
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Error as why:
            print("unverified: no browser could be started (%s)" % str(why).split("\n")[0])
            return 3
        page = browser.new_page()
        for name, a, b in found:
            r = page.evaluate(DIFF, [data(a), data(b)])
            results.append({"picture": name, "changed": round(r["share"], 4), "sizes": r["sizes"]})
            wide = max(wide, min(900, max(r["sizes"][0], r["sizes"][2])))
            rows.append("<section>%s</section>" % "".join("<figure><figcaption>%s: %s</figcaption><img src='%s'></figure>" % (w, html.escape(name), data(f)) for w, f in (("before", a), ("after", b))))
            print("%5.1f%% changed  %s%s" % (100 * r["share"], name, "" if r["sizes"][:2] == r["sizes"][2:] else "  (other size: %d x %d, now %d x %d)" % tuple(r["sizes"])))
        page.set_viewport_size({"width": 2 * wide + 72, "height": 800})
        page.set_content(PAGE % (wide, "".join(rows)))
        page.wait_for_function("[...document.images].every(i => i.complete)")
        out.parent.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(out), full_page=True)
        browser.close()
    out.with_suffix(".json").write_text(json.dumps({"pairs": results, "alone": alone}, indent=1) + "\n", encoding="utf-8")
    print("written: %s. Look at it: a changed picture is not a better one" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
