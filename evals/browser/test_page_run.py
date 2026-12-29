#!/usr/bin/env python3
"""Tests of page_run.py of xnm-browser-check: sound pages pass, and each broken one is found for the right reason.

    python evals/browser/test_page_run.py              without a browser only the parts that need none are tested, and that is said
    python evals/browser/test_page_run.py --require    a missing browser is a failure; the browser job on GitHub uses this

The pages are written here, in a temporary folder. No network is used."""
import contextlib
import importlib.util
import io
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = next(ROOT.glob("plugins/*/*/skills/xnm-browser-check/scripts/page_run.py"))
spec = importlib.util.spec_from_file_location("page_run", SCRIPT)
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
results, TMP = [], pathlib.Path(tempfile.mkdtemp())
GOOD = """<!doctype html><html lang="en"><title>Lamp</title><h1>Lamp</h1><button id="b" aria-pressed="false">Switch on</button><p role="status" id="s">Off</p>
<label>Name <input id="n"></label><button disabled>Not yet</button>
<script>window.prototypeState={on:false};b.onclick=()=>{prototypeState.on=true;s.textContent='On';b.setAttribute('aria-pressed','true')}</script></html>"""
CLICK = [{"do": "click", "target": {"role": "button", "name": "Switch on"}}, {"expect": "text", "target": {"role": "status"}, "is": "On"}]


def case(name, ok, detail=""):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      seen: %s" % str(detail)[:600])


def call(html, steps=None, *args, files=None, scenario=None, file="index.html"):
    """(exit code, evidence or None, printed text, folder of the results)"""
    folder = pathlib.Path(tempfile.mkdtemp(dir=TMP))
    if html is not None:
        (folder / file).write_text(html, encoding="utf-8")
    for n, text in (files or {}).items():
        (folder / n).parent.mkdir(parents=True, exist_ok=True)
        (folder / n).write_text(text, encoding="utf-8")
    argv, out = [file if "://" in file else str(folder / file), "--out", str(folder / "out"), "--timeout", "4"] + list(args), io.StringIO()
    if steps is not None:
        (folder / "s.json").write_text(json.dumps({"scenarios": [dict({"id": "one", "steps": steps}, **(scenario or {}))]}))
        argv += ["--scenarios", str(folder / "s.json")]
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = pr.main(argv)
    path = folder / "out" / "run.json"
    return code, json.loads(path.read_text(encoding="utf-8")) if path.exists() else None, out.getvalue(), folder / "out"


def wrong(name, words, *a, **k):
    code, e, text, _ = call(*a, **k)
    case(name, code == 2 and e is None and words in text, (code, text))


# ---- calls that cannot be right: found before a browser is started
wrong("a missing file", "there is no file", None)
wrong("a file that is no page", "is no page", "x", file="notes.txt")
wrong("a size that is no size", "neither a size", GOOD, None, "--view", "1440by900")
wrong("a size that is too small", "not between 100", GOOD, None, "--view", "10x10")
wrong("a time limit without sense", "time limit", GOOD, None, "--timeout", "0")
wrong("a scenario that expects nothing", "could not fail", GOOD, CLICK[:1])
wrong("an action that does not exist", "'smash' is not one of", GOOD, [{"do": "smash", "target": {"css": "b"}}] + CLICK)
wrong("a target by coordinates", "needs a target with exactly one of", GOOD, [{"do": "click", "target": {"x": 5, "y": 5}}] + CLICK)
wrong("an address outside this computer without consent", "is not on this computer", None, file="https://example.com/")
try:
    pr.Source("http://me:secret@localhost:8000/")
    case("an address with a password is not opened", False)
except pr.Wrong:
    case("an address with a password is not opened", True)
full = pathlib.Path(tempfile.mkdtemp(dir=TMP))
(full / "thesis.txt").write_text("keep")
try:
    pr.prepare(full)
    case("a folder with other files is left alone", False)
except pr.Wrong:
    case("a folder with other files is left alone", (full / "thesis.txt").exists())
case("the two profiles files are joined", "desktop" in pr.read_profiles() and pr.view("1024x600", {})["width"] == 1024)
P, S = [{"loaded": True, "rendered": True, "status": "passed"}], lambda *w: [{"scenario": "s%d" % i, "status": x, "steps": []} for i, x in enumerate(w)]
case("a blocked scenario makes the run partial, never passed", pr.overall(P, S("passed", "blocked")) == "partial")
case("a scenario that never ran makes the run partial", pr.overall(P, S("passed", "skipped")) == "partial")
case("one failure makes the run failed", pr.overall(P, S("passed", "failed", "blocked")) == "failed")
case("nothing at all is blocked, not passed", pr.overall([], []) == "blocked")

# ---- no browser
real = pr.start_browser
pr.start_browser = lambda play: (_ for _ in ()).throw(pr.Unavailable("no browser could be started: test"))
code, e, text, _ = call(GOOD, CLICK)
pr.start_browser = real
case("without a browser: unverified, exit code 3, and nothing is called done", code == 3 and e["status"] == "unverified" and set(e["levels"].values()) == {"no"} and "UNVERIFIED" in text, (code, text))

try:
    with pr.Browser() as b:
        have = b.about["version"]
except pr.Unavailable as why:
    have = ""
    print("SKIP  everything below needs a browser: %s" % why)
if have:
    print("      browser %s" % have)
    code, e, text, out = call(GOOD, CLICK + [{"expect": "state", "key": "on", "is": True}, {"shot": "on"}], "--view", "desktop,mobile", "--view", "1024x600")
    case("a sound page and scenario pass in three sizes", code == 0 and e["status"] == "passed" and len(e["pages"]) == 3 and len(e["scenarios"]) == 3, text)
    from_png = lambda f: (int.from_bytes(f.read_bytes()[16:20], "big"), int.from_bytes(f.read_bytes()[20:24], "big"))
    case("the pictures exist and have the size of the view, times its scale", from_png(out / "desktop.png") == (1440, 900) and from_png(out / "mobile.png") == (780, 1688) and (out / "one-1024x600-on.png").exists())
    case("the evidence names page, sum, time, browser and settings", e["format"] == pr.FORMAT and len(e["digest"]) == 64 and e["files"].keys() == {"index.html"} and e["runtime"]["browser_version"] == have and e["time"].endswith("Z"))
    case("pictures are named without a folder of this computer", str(TMP) not in json.dumps(e))
    case("look and approval are never claimed", e["levels"]["look reviewed"].startswith("no") and e["levels"]["approved by a person"].startswith("no"))
    d = call(GOOD, CLICK)[1]["digest"]
    case("the same files give the same sum, other files another", d == e["digest"] and call(GOOD + " ")[1]["digest"] != d)
    code, e, text, _ = call(GOOD)
    case("without a scenario the page is rendered and no result is claimed", code == 0 and e["levels"]["expected results seen"] == "none asked for" and "No scenario was run" in " ".join(e["not_verified"]))
    e = call(GOOD, CLICK + [{"do": "type", "target": {"label": "Name"}, "text": "x"}])[1]
    case("an action after which nothing is expected is named as not verified", any("nothing was expected" in x for x in e["not_verified"]))

    def broken(name, words, *a, **k):
        code, e, text, out = call(*a, **k)
        case(name, code == 1 and e["status"] in ("failed", "partial", "blocked") and words in text, (code, text))
        return e, out

    broken("an empty page", "the page is empty", "<!doctype html><title>x</title><div style='opacity:0'>Hidden</div>")
    broken("a page that shows only a script's fault", "error: start is not defined", "<!doctype html><h1>A</h1><script>start()</script>")
    broken("a promise that nobody catches", "no data", "<!doctype html><h1>A</h1><script>Promise.reject(new Error('no data'))</script>")
    broken("an error written to the console", "error: broken", "<!doctype html><h1>A</h1><script>console.error('broken')</script>")
    broken("a picture that is missing", "missing: img/a.png", "<!doctype html><h1>A</h1><img src='img/a.png' alt='A'>")
    broken("a page that loads something from the network", "refused: https://cdn.example/x.css", "<!doctype html><link rel=stylesheet href='https://cdn.example/x.css'><h1>A</h1>")
    e, _ = broken("a file outside the folder", "outside the folder", "<!doctype html><h1>A</h1><script>fetch('/..%2f..%2fsecret.txt').catch(()=>0)</script>")
    broken("a hidden file beside the page", "a hidden file", "<!doctype html><h1>A</h1><script>fetch('.env').catch(()=>0)</script>", files={".env": "KEY=1"})
    broken("a page that never finishes loading", "did not finish loading", "<!doctype html><h1>A</h1><script>for(;;);</script>", None, "--timeout", "1")
    dead = GOOD.replace("b.onclick", "b.ondblclick")
    e, out = broken("a main action that does nothing", "step 2, text role \"status\" = 'On': seen: Off", dead, CLICK + [{"shot": "later"}])
    steps = e["scenarios"][0]["steps"]
    case("the click is recorded as done, the result as failed, the rest as skipped", [s["result"] for s in steps] == ["done", "failed", "skipped"] and e["levels"]["expected results seen"] == "no")
    case("a picture of the moment of the failure is kept", (out / steps[1]["picture"]).exists())
    broken("a target that does not exist", "no element fits", GOOD, [{"do": "click", "target": {"role": "button", "name": "Switch off"}, "within": 0.5}] + CLICK)
    broken("a target that fits twice", "2 elements fit", GOOD, [{"do": "click", "target": {"css": "button"}, "within": 0.5}] + CLICK)
    broken("a control that is covered", "something else lies on top", GOOD + "<div style='position:fixed;inset:0'></div>", CLICK[:0] + [dict(CLICK[0], within=0.7), CLICK[1]])
    broken("a disabled control", "disabled", GOOD, [{"do": "click", "target": {"role": "button", "name": "Not yet"}, "within": 0.7}] + CLICK)
    link = "<!doctype html><h1>A</h1><a href='next.html'>Next</a>"
    broken("a link that leads nowhere", "missing: next.html", link, [{"do": "click", "target": {"role": "link", "name": "Next"}}, {"expect": "visible", "target": {"role": "heading", "name": "B"}, "within": 0.5}])
    code, _, text, _ = call(link, [{"do": "click", "target": {"role": "link", "name": "Next"}}, {"expect": "visible", "target": {"role": "heading", "name": "B"}}, {"do": "back"}, {"expect": "visible", "target": {"role": "heading", "name": "A"}}],
                            files={"next.html": "<!doctype html><h1>B</h1>"})
    case("a link and the way back", code == 0, text)
    slow = "<!doctype html><button id=b>Go</button><p role=status id=s>-</p><script>b.onclick=()=>setTimeout(()=>s.textContent='Done',60000)</script>"
    wait = [{"do": "click", "target": {"role": "button", "name": "Go"}}, {"do": "advance", "ms": 59000}, {"expect": "text", "target": {"role": "status"}, "is": "-"}, {"do": "advance", "ms": 1500}, {"expect": "text", "target": {"role": "status"}, "is": "Done"}]
    code, _, text, _ = call(slow, wait, scenario={"clock": True})
    case("a minute passes at once with a stopped clock", code == 0, text)
    broken("a result that comes too late", "seen: -", slow, [wait[0], {"expect": "text", "target": {"role": "status"}, "is": "Done", "within": 0.5}])
    storage = "<!doctype html><p role=status id=s></p><script>s.textContent=localStorage.n||'new';localStorage.n='old'</script>"
    fresh = [{"expect": "text", "target": {"role": "status"}, "is": "new"}]
    code, e, text, _ = call(storage, fresh, "--view", "desktop,mobile,desktop")
    case("each scenario starts with nothing left from the one before", code == 0, text)
    env = "<!doctype html><p role=status id=s></p><script>s.textContent=[matchMedia('(prefers-color-scheme:dark)').matches,matchMedia('(prefers-reduced-motion:reduce)').matches,navigator.language].join()</script>"
    code, _, text, _ = call(env, [{"expect": "text", "target": {"role": "status"}, "is": "true,true,vi-VN"}], "--theme", "dark", "--reduced-motion", "--locale", "vi-VN")
    case("theme, reduced motion and language reach the page", code == 0, text)
    outside = "<!doctype html><p role=status id=s>-</p><script>addEventListener('door',e=>s.textContent=e.detail.state)</script>"
    code, _, text, _ = call(outside, [{"do": "emit", "event": "door", "detail": {"state": "open"}}, {"expect": "text", "target": {"role": "status"}, "is": "open"}])
    case("an event from outside reaches the page", code == 0, text)
    code, e, text, out = call(GOOD, CLICK, "--format", "jpeg")
    case("pictures as jpeg", code == 0 and (out / "desktop.jpg").read_bytes()[:2] == b"\xff\xd8", text)
    before = set(pathlib.Path(tempfile.gettempdir()).glob("page-run-*"))
    call(dead, CLICK)
    case("nothing temporary is left after a failure", set(pathlib.Path(tempfile.gettempdir()).glob("page-run-*")) == before)
    for folder in sorted((ROOT / "docs" / "examples" / "prototypes").glob("*/scenarios.json")):
        out, code = io.StringIO(), 0
        with contextlib.redirect_stdout(out):
            code = pr.main([str(folder.parent), "--view", "desktop,mobile", "--scenarios", str(folder), "--out", str(TMP / folder.parent.name)])
        case("the example %s passes its own scenarios" % folder.parent.name, code == 0, out.getvalue())

if have:
    spec2 = importlib.util.spec_from_file_location("beside", SCRIPT.with_name("beside.py"))
    beside = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(beside)
    a, b = TMP / "one", TMP / "two"
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        tab = browser.new_page(viewport={"width": 200, "height": 100})
        for folder, colour in ((a, "#fff"), (b, "#000")):
            folder.mkdir()
            for name, html in (("same.png", "<body style='background:#888'>"), ("half.png", "<body style='margin:0'><div style='width:100px;height:100px;background:%s'>" % colour)):
                tab.set_content(html)
                tab.screenshot(path=str(folder / name))
        browser.close()
    (a / "alone.png").write_bytes((a / "same.png").read_bytes())
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = beside.main([str(a), str(b), "--out", str(TMP / "beside.png")])
    data = json.loads((TMP / "beside.json").read_text())
    share = {x["picture"]: x["changed"] for x in data["pairs"]}
    case("two runs side by side: the changed half is found, the same picture is the same", code == 0 and share == {"same.png": 0, "half.png": 0.5} and (TMP / "beside.png").stat().st_size > 500, out.getvalue())
    case("a picture without a partner is named", data["alone"] == ["alone.png"] and "no partner: alone.png" in out.getvalue(), out.getvalue())
    with contextlib.redirect_stdout(io.StringIO()):
        case("one picture alone is a wrong call", beside.main([str(a / "same.png")]) == 2)

import shutil
shutil.rmtree(TMP, ignore_errors=True)
print("%d tests: %s%s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False), "" if have else ". The browser was not tested: UNVERIFIED"))
sys.exit(1 if not all(results) or not have and "--require" in sys.argv else 0)
