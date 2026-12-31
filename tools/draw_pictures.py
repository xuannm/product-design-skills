#!/usr/bin/env python3
"""Draw the pictures of the documentation from their sources, and check that the stored ones still fit.

    python tools/draw_pictures.py              draw every picture anew; needs playwright with a browser, and pdftocairo (poppler)
    python tools/draw_pictures.py how-it-works draw this one
    python tools/draw_pictures.py --check      draws nothing and needs nothing but Python

A source is docs/pictures/<name>.html, written in ordinary HTML with docs/pictures/pictures.css. Each gives four files, all letters turned into
shapes, so that they look the same on every computer: <name>.svg, <name>-dark.svg, <name>-narrow.svg (telephones) and <name>-narrow-dark.svg.
Width: the attributes data-wide and data-narrow of <body>. <body data-views="wide"> gives the first file only, for a picture of screens.
<body data-plugin="path/in/the/repository.svg"> adds a copy of the first file on a white ground, for the README inside the plugin: the pages that
show it cannot change to a dark picture.
A page in a frame (<iframe name="...">) can be brought into a state first: <script type="application/json" id="steps"> holds a list of
{"frame": name, "fill": selector, "with": text}, {"frame": name, "click": selector} and {"wait": milliseconds}.

--check finds: a picture that is missing or older than its source or anything the source shows; a name that starts with xnm- and is no skill,
plugin or command here or in docs/companion.json; a picture in the Markdown pages that does not exist. It does not see whether a picture is
right or beautiful: look at it.
"""
import argparse, hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIEWS = {"wide": ("", "-dark"), "narrow": ("-narrow", "-narrow-dark")}
NAME = re.compile(r"(?<![\w./-])xnm(?:-[a-z0-9]+)+(?![\w-])")
SHOWN = re.compile(r"(?:src|href)=\"([^\"#?:]+)[^\"]*\"")
STAMP = re.compile(r"<!-- drawn from ([0-9a-f]{16}) by tools/draw_pictures.py -->")


def sources(root):
    return sorted((root / "docs" / "pictures").glob("*.html"))


def views(text):
    found = re.search(r"data-views=\"([^\"]+)\"", text)
    return found.group(1).split() if found else list(VIEWS)


def outputs(source):
    text = source.read_text(encoding="utf-8")
    which, copy = views(text), re.search(r"data-plugin=\"([^\"]+)\"", text)
    return ([source.parents[2] / copy.group(1)] if copy else []) + [source.with_name(source.stem + end + ".svg") for v in which for end in (VIEWS[v][:1] if len(which) == 1 else VIEWS[v])]


def stamp(source):
    """Of the source and of every file it shows, with line ends made equal."""
    text = source.read_text(encoding="utf-8")
    h = hashlib.sha256(text.encode())
    for rel in sorted(set(SHOWN.findall(text))):
        path = source.parent / rel
        if path.is_file():
            h.update(path.read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()[:16]


def names(root):
    found = {p.parent.name for p in root.glob("plugins/*/*/skills/*/SKILL.md")} | {p.stem for p in root.glob("plugins/*/*/commands/*.md")} | {p.parent.name for p in root.glob("plugins/*/*/skills")}
    path = root / "docs" / "companion.json"
    return found | (set(NAME.findall(path.read_text(encoding="utf-8"))) if path.exists() else set())


def check(root):
    problems, known = [], names(root)
    for s in sources(root):
        text, now = s.read_text(encoding="utf-8"), stamp(s)
        problems += ["%s names %s, which is no skill, plugin or command" % (s.name, n) for n in sorted(set(NAME.findall(re.sub(r"<style>.*?</style>|<wbr>", "", text, flags=re.S))) - known)]
        for rel in SHOWN.findall(text):
            if not (s.parent / rel).is_file():
                problems.append("%s shows %s, which does not exist" % (s.name, rel))
        for out in outputs(s):
            if not out.exists():
                problems.append("%s is missing; run python tools/draw_pictures.py %s" % (out.name, s.stem))
            elif STAMP.findall(out.read_text(encoding="utf-8")[:400]) != [now]:
                problems.append("%s is older than its source; run python tools/draw_pictures.py %s" % (out.name, s.stem))
    for page in [root / "README.md"] + sorted((root / "docs").rglob("*.md")):
        for rel in re.findall(r"srcset=\"([^\"\s:]+)\"", page.read_text(encoding="utf-8")) if page.exists() else []:
            if not (page.parent / rel).is_file():
                problems.append("%s shows %s, which does not exist" % (page.relative_to(root), rel))
    return problems


def smaller(svg):
    """The same picture in fewer signs: two decimals, no values that hold anyway, neighbouring letters of one colour in one group."""
    svg = re.sub(r"-?\d+\.\d{3,}", lambda m: ("%.2f" % float(m.group())).rstrip("0").rstrip("."), svg)
    svg = re.sub(r"rgb\(([\d.]+)%, ([\d.]+)%, ([\d.]+)%\)", lambda m: "#" + "".join("%02x" % round(float(x) * 2.55) for x in m.groups()), svg)
    svg = re.sub(r" (?:fill|stroke)-opacity=\"1\"| (?:fill|clip)-rule=\"nonzero\"", "", svg)
    svg = re.sub(r" Z M -?[\d.]+ -?[\d.]+ \"", ' Z"', svg)
    svg = re.sub(r"(d=\")([^\"]+)", lambda m: m.group(1) + re.sub(r" ?([MLCZ]) ?", r"\1", m.group(2)).replace(" -", "-"), svg)
    first, same = {}, {}
    for name, shape in re.findall(r"<clipPath id=\"([^\"]+)\">\n(.*?)\n</clipPath>", svg, re.S):
        same[name] = first.setdefault(shape, name)
    svg = re.sub(r"<clipPath id=\"([^\"]+)\">\n.*?\n</clipPath>\n", lambda m: m.group(0) if same[m.group(1)] == m.group(1) else "", svg, flags=re.S)
    svg = re.sub(r"url\(#([^)]+)\)", lambda m: "url(#%s)" % same.get(m.group(1), m.group(1)), svg)
    before = None
    while svg != before:
        before, svg = svg, re.sub(r"<g fill=\"([^\"]+)\">\n((?:<use [^>]+/>\n)+)</g>\n<g fill=\"\1\">\n((?:<use [^>]+/>\n)+)</g>", r'<g fill="\1">\n\2\3</g>', svg)
    return svg


def draw(root, only):
    from playwright.sync_api import sync_playwright
    if not shutil.which("pdftocairo"):
        sys.exit("pdftocairo is missing; it comes with poppler")
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        browser = p.chromium.launch()
        for s in sources(root):
            if only and s.stem not in only:
                continue
            text = s.read_text(encoding="utf-8")
            outs = iter(outputs(s))                 # the copy for the plugin comes first
            which = views(text)
            for view in (["card"] if "data-plugin=" in text else []) + which:
                width = int(re.search(r"data-%s=\"(\d+)\"" % view.replace("card", "wide"), text).group(1)) + (64 if view == "card" else 0)     # with a margin
                for dark in (False,) if len(which) == 1 or view == "card" else (False, True):
                    page = browser.new_page(viewport={"width": width, "height": 800}, color_scheme="dark" if dark else "light")
                    page.emulate_media(media="screen", color_scheme="dark" if dark else "light")
                    page.goto(s.resolve().as_uri(), wait_until="load")
                    page.evaluate("c => document.documentElement.className = c", "%s %s" % (view.replace("card", "wide card"), "dark" if dark else "light"))
                    steps = page.query_selector("#steps")
                    for step in json.loads(steps.text_content()) if steps else []:
                        frame = page.frame(name=step["frame"]) if "frame" in step else None
                        if "fill" in step:
                            frame.fill(step["fill"], step["with"])
                        if "click" in step:
                            frame.click(step["click"])
                        if "wait" in step:
                            page.wait_for_timeout(step["wait"])
                    page.evaluate("document.fonts.ready")
                    height = page.evaluate("Math.ceil(document.body.getBoundingClientRect().height)")
                    pdf, out = pathlib.Path(tmp) / "a.pdf", next(outs)
                    out.parent.mkdir(parents=True, exist_ok=True)
                    page.pdf(path=str(pdf), width="%dpx" % width, height="%dpx" % (height + 1), print_background=True, page_ranges="1", margin=dict.fromkeys(("top", "right", "bottom", "left"), "0"))
                    subprocess.run(["pdftocairo", "-svg", str(pdf), str(pathlib.Path(tmp) / "a.svg")], check=True)
                    svg = smaller((pathlib.Path(tmp) / "a.svg").read_text(encoding="utf-8"))
                    svg = re.sub(r"<svg ([^>]*?)width=\"[^\"]+\" height=\"[^\"]+\"", "<svg \\1width=\"%d\" height=\"%d\"" % (width, height), svg, count=1)
                    svg = svg.replace("<svg ", "<!-- drawn from %s by tools/draw_pictures.py -->\n<svg " % stamp(s), 1)
                    out.write_text(svg, encoding="utf-8")
                    print("%-46s %4d x %-4d %4d KB" % (out.name, width, height, out.stat().st_size // 1024))
                    page.close()
        browser.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if not a.check:
        draw(ROOT, a.names)
    problems = check(ROOT)
    for x in problems:
        print("FAIL " + x)
    if not problems:
        print("OK: %d pictures of %d sources fit" % (sum(len(outputs(s)) for s in sources(ROOT)), len(sources(ROOT))))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
