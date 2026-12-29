#!/usr/bin/env python3
"""Take the same pictures of every built interface, for the comparison of two states of the library.

  python evals/visual/shoot.py <folder with B01, B02 ...> --out <folder for pictures> [--only B01,B03]

For each case of cases.json: every page the case asks for, in its windows, first view and whole page, JPEG. The pages
see no network. It writes shots.json: page, window, sizes, sums, errors of the page. A page that is missing is written down as missing.
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent


def main(argv):
    if "--out" not in argv or len(argv) < 3:
        sys.exit(__doc__)
    out, source = pathlib.Path(argv[argv.index("--out") + 1]), pathlib.Path(argv[0])
    only = argv[argv.index("--only") + 1].split(",") if "--only" in argv else None
    from playwright.sync_api import sync_playwright
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for c in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]:
            if only and c["id"] not in only:
                continue
            for name in (["concept-1", "concept-2", "concept-3"] if c["explore"] else ["index"]):
                path = source / c["id"] / (name + ".html")
                if not path.is_file():
                    rows.append({"case": c["id"], "page": name, "missing": True})
                    continue
                for view in c["views"]:
                    w, h = map(int, view.split("x"))
                    context = browser.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce", locale="en-US")
                    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("file:", "data:", "blob:")) else r.abort())
                    page, errors = context.new_page(), []
                    page.on("pageerror", lambda x: errors.append(str(x)[:200]))
                    page.goto(path.resolve().as_uri())
                    page.wait_for_timeout(600)
                    folder = out / c["id"]
                    folder.mkdir(parents=True, exist_ok=True)
                    first, whole = folder / ("%s-%s.jpg" % (name, view)), folder / ("%s-%s-whole.jpg" % (name, view))
                    page.screenshot(path=str(first), type="jpeg", quality=80)
                    height = page.evaluate("document.documentElement.scrollHeight")
                    if height > h + 40:
                        page.screenshot(path=str(whole), type="jpeg", quality=70, full_page=True)
                    rows.append({"case": c["id"], "page": name, "view": view, "height": height, "errors": errors, "picture": first.relative_to(out).as_posix(),
                                 "whole": whole.relative_to(out).as_posix() if height > h + 40 else "", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
                    context.close()
        version = browser.version
        browser.close()
    (out / "shots.json").write_text(json.dumps({"browser": "Chromium " + version, "motion": "reduced", "shots": rows}, indent=1) + "\n", encoding="utf-8")
    print("%d pictures of %d pages, %d missing" % (sum("view" in r for r in rows), len({(r["case"], r["page"]) for r in rows}), sum("missing" in r for r in rows)))


main(sys.argv[1:])
