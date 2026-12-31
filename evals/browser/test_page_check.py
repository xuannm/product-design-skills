#!/usr/bin/env python3
"""Tests of page_check.py: each broken page gives exactly the findings it was built for, each sound one gives none.

    python evals/browser/test_page_check.py [--require] [--axe <axe.min.js>] [--count <file.json>]

--require: a missing browser or a missing axe-core is a failure. --count writes how many planted faults were found and how many findings were false.
A fixture says what is wrong with it only here, never in the page. No network is used."""
import contextlib
import importlib.util
import io
import json
import os
import pathlib
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = next(ROOT.glob("plugins/*/*/skills/xnm-browser-check/scripts/page_check.py"))
spec = importlib.util.spec_from_file_location("page_check", SCRIPT)
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
AXE = sys.argv[sys.argv.index("--axe") + 1] if "--axe" in sys.argv else None
if AXE and not pathlib.Path(AXE).is_file():
    sys.exit("FAIL  the file of axe-core is not there: %s" % AXE)
results, TMP, tally = [], pathlib.Path(tempfile.mkdtemp()), {"planted": 0, "found": 0, "false": 0, "sound": 0, "sound_with_findings": 0, "measured_findings": 0}
STYLE = "body{margin:24px;font:16px/1.5 sans-serif;color:#222;background:#fff}button,.b{font:inherit;min-height:44px;padding:0 16px;border:1px solid #555;background:#fff;color:#222}:focus-visible{outline:3px solid #0b57d0;outline-offset:2px}input{font:inherit;height:40px;border:1px solid #555}"


def page(body, style="", lang="en", head=""):
    return "<!doctype html><html lang=%s><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Page</title>%s<style>%s%s</style><body>%s</body></html>" % (lang, head, STYLE, style, body)


def case(name, ok, detail=""):
    results.append(bool(ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      seen: %s" % str(detail)[:6000])


def call(html, *args, config=None, keep=None, files=None):
    folder = keep or pathlib.Path(tempfile.mkdtemp(dir=TMP))
    (folder / "index.html").write_text(html, encoding="utf-8")
    for n, x in (files or {}).items():
        (folder / n).write_text(x, encoding="utf-8")
    argv, out = [str(folder / "index.html"), "--out", str(folder / "out"), "--timeout", "4"] + list(args), io.StringIO()
    if config is not None:
        (folder / "check.json").write_text(json.dumps(config))
        argv += ["--config", str(folder / "check.json")]
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = pc.main(argv)
    path = folder / "out" / "report.json"
    return code, json.loads(path.read_text(encoding="utf-8")) if path.exists() else None, out.getvalue(), folder


def found(r, status="fail"):
    return {f["check"] for f in r["findings"] if f["status"] == status}


def broken(name, html, *want, args=("--view", "desktop"), status="fail", **k):
    """Exactly these checks fail (or warn, or cannot be measured); nothing else fails."""
    code, r, text, folder = call(html, *args, **k)
    fails, asked = found(r), found(r, status)
    tally["planted"] += len(want)
    tally["found"] += len(asked & set(want))
    extra = fails - set(want)
    tally["false"] += len(extra)
    tally["measured_findings"] += len(fails)
    case(name, asked >= set(want) and not extra and code == (1 if fails else 0), "%s; %s" % (sorted(fails), text))
    return r, folder


def sound(name, html, args=("--view", "desktop"), quiet=True, **k):
    code, r, text, folder = call(html, *args, **k)
    loud = found(r) | (found(r, "warning") if quiet else set())
    tally["sound"] += 1
    tally["sound_with_findings"] += bool(found(r))
    tally["false"] += len(found(r))
    tally["measured_findings"] += len(found(r))
    case(name, code == 0 and not loud, text)
    return r


def wrong(name, words, *args, config=None):
    code, r, text, _ = call(page("<p>A"), *args, config=config)
    case(name, code == 2 and r is None and words in text, text)


data = pc.catalogue()
case("every check of the catalogue says what it is and what to do", all({"name", "area", "kind", "level", "set", "fix", "again"} <= set(c) and c["kind"] in ("measured", "observation", "engine") and c["level"] in pc.LEVELS and c["set"] in pc.SETS for c in data["checks"].values()))
wrong("a check that does not exist", "no such check", "--only", "BRC-99")
wrong("a setting that does not exist", "unknown in the configuration", config={"colour": 1})
wrong("an exception without a person who agreed", "who agreed", config={"exceptions": [{"check": "BRC-11", "where": "p", "reason": "brand"}]})
wrong("a level that does not exist", "is not known", config={"levels": {"BRC-11": "awful"}})
wrong("a report that is none", "is no report", "--retest", str(SCRIPT))
real = pc.pr.start_browser
pc.pr.start_browser = lambda play: (_ for _ in ()).throw(pc.pr.Unavailable("no browser could be started: test"))
code, r, text, _ = call(page("<p>A"))
pc.pr.start_browser = real
case("without a browser nothing is called passed", code == 3 and r["status"] == "unverified" and {s for x in r["results"].values() for s in x.values()} == {"unverified"}, text)
try:
    with pc.pr.Browser() as b:
        have = b.about["version"]
except pc.pr.Unavailable as why:
    have = ""
    print("SKIP  everything below needs a browser: %s" % why)

FORM = "<h1>Order</h1><form><label for=a>Name</label> <input id=a><br><br><label><input type=checkbox> Send me news</label><br><br><button type=button>Order now</button> <button type=button disabled style='color:#aaa'>Pay</button></form>"
if have:
    print("      browser %s" % have)
    sound("a sound form, with a pale disabled button", page(FORM), ("--view", "desktop,mobile"))
    # ---- layout
    broken("a row wider than the window", page("<div style='width:1700px;background:#eee'>Wide</div>"), "BRC-01")
    sound("a table that scrolls in its own frame", page("<div style='overflow-x:auto' tabindex=0 role=region aria-label=Prices><table style='width:2400px'><tr><td>1<td>2</table></div>"))
    sound("a row of cards to swipe", page("<div style='display:flex;overflow-x:auto;gap:16px'>" + "<button style='flex:0 0 300px'>Card</button>" * 9 + "</div>"))
    dialog = "<div role=dialog aria-modal=true aria-label=Delete style='position:fixed;inset:200px 500px;height:200px;overflow:hidden;background:#fff;border:1px solid #555;padding:16px'><p style='height:%dpx'>Delete it?</p><button>Delete</button></div>"
    broken("the main button of a dialog below its edge", page(dialog % 260), "BRC-02")
    sound("the same dialog with room", page(dialog % 60))
    broken("text in a box of fixed height", page("<div style='width:200px;height:48px;overflow:hidden'>The parcel was handed to a neighbour in number twelve on Friday morning.</div>"), "BRC-03")
    sound("the same text in a box that grows", page("<div style='width:200px;min-height:48px;overflow:hidden'>The parcel was handed to a neighbour in number twelve on Friday morning.</div>"))
    broken("a label cut at the side", page("<button style='width:120px;white-space:nowrap;overflow:hidden'>Thêm địa chỉ giao hàng</button>", lang="vi"), "BRC-03")
    dots = "<div style='width:160px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis' %s>Quarterly maintenance report for hall 4</div>"
    broken("text shortened with dots, without the whole text", page(dots % ""), "BRC-08", status="warning")
    sound("text shortened with dots, with the whole text", page(dots % "title='Quarterly maintenance report for hall 4'"))
    tight = "<h1 style='font-size:48px;line-height:%s;overflow:hidden;margin:0'>ẨM THỰC, NGHỆ AN</h1>"
    broken("Vietnamese marks cut by a tight heading", page(tight % ".8", lang="vi"), "BRC-04")
    sound("the same heading with room", page(tight % "1.5", lang="vi"))
    two = "<div style='position:relative;height:60px'><button style='position:absolute;left:0;width:140px'>Save</button><button style='position:absolute;left:%dpx;width:140px'>Delete</button></div>"
    broken("two buttons on each other", page(two % 110), "BRC-05")
    sound("the same buttons side by side", page(two % 160))
    broken("a button under a banner", page("<button>Book</button><div style='position:absolute;top:0;left:0;width:300px;height:90px;background:#fde68a'>Offer</div>"), "BRC-06", "BRC-16")
    sound("decoration that lets presses through", page("<button>Book</button><div style='position:absolute;top:0;left:0;width:300px;height:90px;pointer-events:none;border:1px solid #ddd'></div>"))
    behind = "<button style='color:#ccc'>Behind</button><%s aria-label=Menu id=m %s><button>Close</button></%s>%s"
    sound("a page behind an open dialog is not judged", page(behind % ("dialog", "", "dialog", "<script>m.showModal()</script>")))
    broken("a page behind a cover that the keyboard still reaches", page(behind % ("div", "role=dialog aria-modal=true style='position:fixed;inset:0;background:#fff'", "div", "")), "BRC-16")
    sound("a small mark on the corner of a button", page("<div style='position:relative;display:inline-block'><button aria-label='Messages, 3 new'>Messages</button><span aria-hidden=true style='position:absolute;top:-6px;right:-6px;background:#8a1c1c;color:#fff;padding:0 6px;border-radius:9px'>3</span></div>"))
    # ---- contrast
    broken("grey text on white", page("<p style='color:#999'>Delivery takes three days.</p>"), "BRC-11")
    sound("the same words in a darker grey", page("<p style='color:#666'>Delivery takes three days.</p>"))
    sound("large text needs less", page("<p style='color:#8a8a8a;font-size:32px'>Three days</p>"))
    r, _ = broken("text on a picture cannot be measured", page("<div style='background:linear-gradient(#fff,#000);padding:40px'><p style='color:#fff'>Sunrise</p></div>"), "BRC-11", status="inconclusive")
    case("it is not counted as passed either", r["results"]["BRC-11"] == {"desktop, light": "inconclusive"})
    r, _ = broken("half transparent text", page("<p style='opacity:.4'>Terms and conditions</p>"), "BRC-11")
    case("colours, ratio and limit are given", {"ink", "back", "ratio", "need"} <= set(r["findings"][0]["measured"]) and r["findings"][0]["measured"]["ratio"] < 4.5)
    dark = "@media(prefers-color-scheme:dark){body{background:#111;color:%s}}"
    broken("dark text on a dark theme", page("<p>Opening hours", dark % "#333"), "BRC-11", args=("--view", "desktop", "--theme", "light", "--theme", "dark"))
    sound("a dark theme with light text", page("<p>Opening hours", dark % "#eee"), ("--view", "desktop", "--theme", "dark"))
    broken("a field without a visible edge", page("<label>Town <input style='border:1px solid #eee'></label>"), "BRC-12")
    wrap = page("<label for=a>Amount</label><div class=w>&euro; <input id=a></div>", "input{border:0;background:none;outline-offset:-2px}.w{display:inline-flex;align-items:center;border:1px solid %s;padding:0 8px}")
    sound("a field whose edge is drawn by the element around it", wrap % "#555")
    broken("the same with an edge that is too pale", wrap % "#eee", "BRC-12")
    broken("a variable that only the light theme has", page("<p>Opening hours", ":root{--x:#222}@media(prefers-color-scheme:dark){:root{--x:initial}}p{border-color:var(--x)}"), "BRC-23", args=("--view", "desktop", "--theme", "dark"))
    # ---- names, language, targets
    broken("a button with only a picture", page("<button><svg width=16 height=16 aria-hidden=true><path d='M0 0h16v16z'/></svg></button>"), "BRC-18")
    broken("a field with only a placeholder", page("<input placeholder='Email'>"), "BRC-19")
    broken("no language", page(FORM).replace(" lang=en", ""), "BRC-21")
    icons = "<style>.i{min-height:0;padding:0;width:18px;height:18px;margin:%s}</style><button class=i aria-label=Up></button><button class=i aria-label=Down></button>"
    broken("two tiny buttons side by side", page(icons % "0"), "BRC-22")
    sound("two tiny buttons with room", page(icons % "8px"))
    sound("a link in a sentence", page("<p>Read the <a href='#a'>terms</a> and the <a href='#b'>rules</a> before you go on with the order, please.</p>"))
    # ---- keyboard
    broken("a clickable box that is no button", page("<div class=b onclick='1' style='display:inline-block'>Open</div> <button>Next</button>"), "BRC-14")
    twice = "<section%s>" + "<div>" * 3 + "<fieldset><legend>Colour</legend><div><label><input type=radio name=%s checked> Soot</label></div></fieldset><p><button>Order</button></p>" + "</div>" * 3 + "</section>"
    sound("two forms of the same build, the second with an id close to its button", page(twice % ("", "c1") + "<p>Between them</p>" + twice % (" id=order", "c2")))
    trap = "<button>Before</button><div id=t><button>One</button> <button>Two</button></div><button>After</button><script>t.addEventListener('keydown',e=>{if(e.key!=='Tab')return;e.preventDefault();const b=[...t.children];b[(b.indexOf(document.activeElement)+1)%2].focus()})</script>"
    broken("a part of the page that keeps the focus", page(trap), "BRC-15")
    broken("no sign of the focus", page("<button>One</button>", "*:focus-visible{outline:none}"), "BRC-13")
    sound("the focus shown by the background instead", page("<button>One</button>", "*:focus-visible{outline:none;background:#cfe3ff}"))
    bar = "<div style='height:1500px'></div><button>Send</button><div style='height:%dpx'></div><div style='position:fixed;inset:auto 0 0;height:200px;background:#eee'>Bar</div>"
    broken("the focused button behind a fixed bar", page(bar % 0), "BRC-06", "BRC-16")
    sound("a skip link that appears with the focus", page("<a href='#m' class=s>Skip to content</a><main id=m><button>One</button></main>", ".s{position:absolute;left:-9999px}.s:focus{left:8px;top:8px;background:#fff}"))
    broken("a hidden link that takes the focus", page("<a href='#m' style='position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)'>More</a><button>One</button>"), "BRC-07")
    modal = "<button id=o aria-haspopup=dialog>Delete</button><dialog id=d aria-label=Delete><button id=n>Keep</button> <button>Delete it</button></dialog><script>o.onclick=()=>d.show%s();n.onclick=()=>d.close()</script>"
    sound("a dialog that keeps the focus and gives it back", page(modal % "Modal"))
    lost = "<button id=o aria-haspopup=dialog>Delete</button><div id=d role=dialog aria-modal=true aria-label=Delete hidden style='position:fixed;top:200px'><button>Keep</button></div><script>o.onclick=()=>d.hidden=false</script>"
    broken("a dialog that leaves the focus behind", page(lost), "BRC-17")
    # ---- motion, consistency, running
    spin = "@keyframes m{to{transform:translateX(80px)}}.m{animation:m 1s infinite alternate;width:40px;height:40px;background:#246}%s"
    every = ("--view", "desktop", "--set", "comprehensive")
    broken("endless movement that nothing stops", page("<div class=m></div><p>Text", spin % ""), "BRC-24", args=every)
    sound("movement that stops when less is asked for", page("<div class=m></div><p>Text", spin % "@media(prefers-reduced-motion:reduce){.m{animation:none}}"), every)
    broken("content that only an animation shows", page("<p class=r>Welcome back</p><button>Go</button>", "@keyframes r{to{opacity:1}}.r{opacity:0;animation:r .2s forwards}@media(prefers-reduced-motion:reduce){.r{animation:none}}"), "BRC-25", args=every)
    row = "<button class=k>%s</button> "
    broken("one of five equal buttons with another corner", page("".join(row % x for x in "ABCD") + (row % "E").replace("class=k", "class=k style='border-radius:20px'")), "BRC-26", status="warning")
    sound("a main button beside plain ones", page("".join(row % x for x in "ABCD") + "<button class='k main'>Go</button>", ".main{background:#246;color:#fff;border-radius:20px}"))
    broken("a script that breaks", page("<p>Text</p><script>nothere()</script>"), "BRC-27")
    broken("an empty page", page(""), "BRC-28")
    broken("a picture that is not there", page("<p>Our van</p><img src='data:image/png;base64,AAAA' alt='Van' width=80 height=60>"), "BRC-29")
    sound("a picture that is there", page("<img alt='Dot' width=40 height=40 src=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='9' height='9'%3E%3Crect width='9' height='9'/%3E%3C/svg%3E\">"))
    broken("a font that this computer does not have", page("<p style='font-family:\"Nobody Has This\",serif'>Text</p>"), "BRC-30", status="warning")
    sound("a list of system fonts", page("<p style='font-family:-apple-system,\"Segoe UI\",sans-serif'>Text</p>"))
    broken("two blocks two pixels apart", page("<div><p>First line of text</p><p style='margin-left:2px'>Second line of text</p></div>"), "BRC-31", status="warning")
    many = "".join("<p>Line %d of the usual text on this page</p>" % i for i in range(9))
    broken("a button in the bar breaks", page("<header style='display:flex;width:260px'><a class=b href=#a style='width:70px'>Stop for today</a></header>"), "BRC-34", status="warning")
    broken("a heading nearer to the text before", page("<p>The first text ends here and says enough.</p><h2 style='margin:4px 0 40px'>Second part</h2><p>What it says.</p>"), "BRC-35", status="warning")
    broken("an icon hangs below its label", page("<button style='display:inline-flex;align-items:center;gap:8px'><svg width=16 height=16 style='position:relative;top:6px'><rect width=16 height=16 /></svg>Save</button>"), "BRC-36", status="warning")
    broken("an inner corner as round as the outer", page("<div style='background:#ddd;border-radius:16px;padding:8px;width:300px'><div style='background:#fff;border-radius:16px;height:80px'>Text</div></div>"), "BRC-37", status="warning")
    broken("one word on the last line of a title", page("<h1 style='font-size:40px;line-height:1.1'>Seven tools are due back to us<br>soon</h1>"), "BRC-38", status="warning")
    broken("numbers at the left", page("<table><thead><tr><th>Tool<th>Price</thead><tbody><tr><td>Saw<td>9.50<tr><td>Drill<td>120.00<tr><td>Rope<td>1,040.00</tbody></table>"), "BRC-39", status="warning")
    broken("four totals of one size", page("<div style='display:flex;gap:24px'>" + "".join("<div><p>%s</p><p style='font-size:32px'>%d</p></div>" % (w, n) for w, n in (("Lent", 41), ("Due", 7), ("Late", 3), ("Broken", 2))) + "</div>" + many), "BRC-40", status="warning")
    sound("a page that is composed and finished", page("<header style='display:flex;gap:16px'><a class=b href=#a style='display:inline-flex;align-items:center;gap:8px'><svg width=16 height=16><rect width=16 height=16 /></svg>Today</a></header><h1 style='font-size:40px;line-height:1.1;margin:32px 0 8px'>Seven tools are due</h1><p>Two of them since Monday.</p>" + many + "<h2 style='margin:40px 0 8px'>Prices</h2><table style='font-variant-numeric:tabular-nums'><thead><tr><th>Tool<th>Price</thead><tbody><tr><td>Saw<td style='text-align:right'>9.50<tr><td>Drill<td style='text-align:right'>120.00<tr><td>Rope<td style='text-align:right'>1,040.00</tbody></table><div style='background:#ddd;border-radius:16px;padding:8px;width:300px;margin-top:40px'><div style='background:#fff;border-radius:8px;height:80px;padding:8px'>Text</div></div>"))
    sound("an indent that is meant", page("<div><p>First line of text</p><p style='margin-left:24px'>Second line of text</p></div>"))
    broken("five kinds of corners", page("".join("<div style='border-radius:%dpx;border:1px solid #555;width:200px;height:80px;margin:8px'>Box</div>" % r for r in (2, 5, 9, 14, 21))), "BRC-32", status="warning")
    broken("a button that does not answer", page("<button>Send</button>"), "BRC-33", args=("--view", "desktop", "--set", "comprehensive"), status="warning")
    sound("a button that answers", page("<button>Send</button>", "button:hover{background:#ddd}"), args=("--view", "desktop", "--only", "BRC-33"))
    broken("a menu that disappears on a small screen", page("<nav style='overflow:hidden;height:52px;white-space:nowrap'>" + "<button>Section</button> " * 8 + "</nav>"), "BRC-02", "BRC-03", args=("--view", "mobile"))
    sound("a page on which Tab begins in the middle", page("<button>One</button><button>Two</button><button id=x>Gone</button><button>Three</button><button>Four</button><script>x.focus();x.remove()</script>", "button{margin:4px}"))
    # ---- under a pointer
    send = "<button class=k>Send the order</button>"
    r, _ = broken("a button whose text fades under a pointer", page(send, ".k{transition:all .3s}.k:hover{color:#aaa;background:#eee}"), "BRC-41")
    case("the values are those at the end of the transition", r["findings"][0]["measured"]["ink"] == "#aaaaaa" and r["findings"][0]["measured"]["back"] == "#eeeeee", r["findings"])
    sound("a button that changes both colours", page(send, ".k:hover{color:#fff;background:#246}"))
    broken("only the ground changes, through the card around the text", page("<div class=c><p class=t>Delivery on Friday</p></div>", ".c{padding:24px}@media(hover:hover){.c:hover{background:#333}}"), "BRC-41")
    broken("a nested rule for the text inside", page("<a class=l href=#a>Read <span>the terms</span></a>", ".l{color:#0b3d91;&:hover span{color:#b9c7e6}}"), "BRC-41")
    broken("a script changes the colour", page("<button onmouseenter=\"this.style.color='#ccc'\" onmouseleave=\"this.style.color=''\">Send</button>"), "BRC-41")
    broken("a gradient comes under a pointer", page(send, ".k:hover{background:linear-gradient(#fff,#888)}"), "BRC-41", status="inconclusive")
    broken("too pale already without a pointer: said once", page("<a class=p href=#a>Terms</a>", ".p{color:#999}.p:hover{color:#aaa}"), "BRC-11")
    sound("a disabled button is not pointed at", page("<button class=k disabled>Send</button>", ".k:hover{color:#ccc}"))
    r = call(page(send, ".k:hover{color:#ccc}"), "--view", "mobile")[1]
    case("nothing hovers on a touch screen", r["results"]["BRC-41"] == {"mobile, light": "not applicable"}, r["results"]["BRC-41"])
    # ---- structure and size of text
    broken("a level of headings is left out", page("<h1>Stay</h1><p>Text</p><h2>Rooms</h2><p>Text</p><h4>Beds</h4><p>Text</p>"), "BRC-42")
    broken("the same with roles", page("<h1>Stay</h1><p>Text</p><div role=heading aria-level=3>Rooms</div><p>Text</p>"), "BRC-42")
    sound("back up by several levels, and a part that begins again", page("<h1>Stay</h1><h2>Rooms</h2><h3>Beds</h3><h4>Pillows</h4><h2>Meals</h2><h3>Breakfast</h3>"))
    sound("a hidden heading in between does not count, one for screen readers does", page("<h1>Stay</h1><h4 hidden>Old</h4><h2 style='position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)'>Rooms</h2><h3>Beds</h3><p>Text</p>"))
    fine = "<p style='font-size:%s'>Tickets can be returned until two days before the event.</p>"
    broken("a sentence in tiny letters", page(fine % "9px"), "BRC-43")
    sound("the same sentence a little larger", page(fine % "12px"))
    broken("a tiny mark is only something to look at", page("<p>Room 4 <span style='font-size:9px'>NEW</span></p>"), "BRC-43", status="warning")
    sound("a small number above the line", page("<p>Area 40 m<sup style='font-size:9px'>2</sup></p>"))
    broken("a project can ask for more", page(fine % "13px"), "BRC-43", config={"thresholds": {"text": 14, "text_source": "guideline of the project"}})
    # ---- patterns that make products look alike
    broken("a title filled with a gradient", page("<h1 style='font-size:48px;background:linear-gradient(90deg,#7c3aed,#2563eb);-webkit-background-clip:text;background-clip:text;color:transparent'>Plan the week</h1>"), "BRC-44", status="warning")
    sound("a title on a plain ground", page("<h1 style='font-size:48px;color:#5b21b6'>Plan the week</h1>"))
    card = "<div %s style='width:300px;padding:16px;%s'><p>Three parcels wait for you</p></div>"
    broken("a box with a stripe as border", page(card % ("", "border:1px solid #ddd;border-left:4px solid #2563eb;border-radius:8px")), "BRC-45", status="warning")
    broken("a stripe drawn as shadow", page(card % ("", "background:#f3f4f6;box-shadow:inset 4px 0 0 #16a34a")), "BRC-45", status="warning")
    broken("a stripe drawn by ::before", page(card % ("class=z", "border:1px solid #ddd;position:relative"), ".z::before{content:'';position:absolute;left:0;top:0;bottom:0;width:5px;background:#db2777}"), "BRC-45", status="warning")
    sound("a message with a stripe", page(card % ("role=alert", "border:1px solid #ddd;border-left:4px solid #b91c1c")))
    sound("a quotation", page("<blockquote style='border-left:4px solid #2563eb;background:#f3f4f6;padding:16px'>It arrived on time.</blockquote>"))
    sound("a grey line at the side", page(card % ("", "border-left:4px solid #999;background:#f3f4f6")))
    sound("the chosen one of a list", page("<div role=listbox aria-label=Mail>" + card % ("role=option aria-selected=true tabindex=0", "background:#eef;border-left:4px solid #2563eb") + "</div>"))
    nest = "border:1px solid #bbb;border-radius:%dpx;padding:20px"
    broken("a box in a box in a box", page("<h1>Trip</h1><p>Leaves on Monday from the north gate.</p><section style='%s'><h2>Day one</h2><div style='%s'><p>Morning</p><div style='%s'><p>Harbour walk</p><p>Two hours, with a guide.</p></div></div></section><p>Bring good shoes and a coat.</p>" % (nest % 24, nest % 12, nest % 4)), "BRC-46", status="warning")
    sound("a box in a box, with a field and a button in it", page("<h1>Trip</h1><p>Leaves on Monday from the north gate.</p><section style='%s'><h2>Day one</h2><div style='%s'><p>Morning</p><label>Name <input></label> <button>Book</button></div></section><p>Bring good shoes and a coat.</p>" % (nest % 24, nest % 12)))
    sound("a frame around the whole page is no box", page("<div style='%s'><h1>Trip</h1><section style='%s'><h2>Day one</h2><div style='%s'><p>Harbour walk</p></div></section></div>" % (nest % 40, nest % 24, nest % 12)))
    trio = lambda tag, look, sign: "<h1 style='font-size:40px'>Parcels</h1><div style='display:flex;gap:24px'>" + "".join("<%s style='flex:1;%s'>%s<h2 style='font-size:20px'>%s</h2><p>%s</p></%s>" % (tag, look, sign, h, w, tag) for h, w in (("Fast", "Orders leave the same day."), ("Safe", "Every parcel is insured."), ("Fair", "Returns cost you nothing."))) + "</div>"
    sign = "<span style='display:block;width:40px;height:40px;background:#dbeafe;border-radius:10px'><svg width=20 height=20 aria-hidden=true style='margin:10px'><circle cx=10 cy=10 r=8 /></svg></span>"
    broken("three equal cards with a sign above the heading", page(trio("div", "border:1px solid #ddd;padding:24px", sign)), "BRC-47", status="warning")
    broken("the same with emoji and without a frame", page(trio("article", "", "<div style='font-size:32px;width:40px'>&#128640;</div>")), "BRC-47", status="warning")
    sound("the same three without a sign", page(trio("div", "border:1px solid #ddd;padding:24px", "")))
    face = "<img alt='' width=48 height=48 src='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'>"
    sound("three people with their pictures", page(trio("div", "border:1px solid #ddd;padding:24px", face)))
    # ---- type, colour and room: BRC-48 to BRC-72. For each a page with the habit and one without
    words = "The parcel was handed to a neighbour in number twelve on Friday morning and signed for by her son. "
    look = lambda name, html, *want, **k: broken(name, html, *want, status="warning", **k)
    look("lines across the whole window", page("<p>%s</p>" % (words * 5)), "BRC-48")
    sound("the same text with a width of its own", page("<p style='max-width:62ch'>%s</p>" % (words * 5)))
    sound("a project may allow longer lines", page("<p>%s</p>" % (words * 5)), config={"thresholds": {"line": 200, "line_source": "guideline of the project"}})
    look("15 beside 16 pixels", page("<p>Leaves on Monday</p><p style='font-size:15px'>From the north gate</p>"), "BRC-49")
    sound("14 beside 16 pixels", page("<p>Leaves on Monday</p><p style='font-size:14px'>From the north gate</p>"))
    look("a lower heading larger than a higher one", page("<h1 style='font-size:40px'>Trip</h1><h2 style='font-size:18px'>Day one</h2><p>Harbour</p><h3 style='font-size:26px'>Morning</h3><p>Walk</p>"), "BRC-50")
    look("a heading like its text", page("<h1 style='font-size:40px'>Trip</h1><h2 style='font:inherit'>Day one</h2><p>Harbour walk</p>"), "BRC-50")
    sound("a small heading told apart by weight", page("<h1 style='font-size:40px'>Trip</h1><h2 style='font-size:16px;font-weight:700'>Day one</h2><p>Harbour walk</p>"))
    look("a sentence in capitals", page("<p style='text-transform:uppercase'>Tickets can be returned until two days before the event.</p>"), "BRC-51")
    sound("a short label in capitals", page("<p style='text-transform:uppercase;letter-spacing:.06em'>Open today</p>"))
    look("wide letters in running text", page("<p style='letter-spacing:.1em'>Tickets can be returned until two days before the event.</p>"), "BRC-52")
    look("letters pushed together in a title", page("<h1 style='font-size:48px;letter-spacing:-.08em'>Seven tools are due</h1>"), "BRC-52")
    look("Arabic with room between joined letters", page("<p dir=rtl style='letter-spacing:.05em'>مرحبا بكم في المكتبة</p>", lang="ar"), "BRC-52")
    sound("a title set a little tighter", page("<h1 style='font-size:48px;letter-spacing:-.02em'>Seven tools are due</h1>"))
    look("a narrow text set to both edges", page("<p style='width:240px;text-align:justify'>%s</p>" % words), "BRC-53")
    sound("the same with hyphens", page("<p style='width:240px;text-align:justify;hyphens:auto'>%s</p>" % words))
    title = "<h1 style='font-size:40px;width:420px;line-height:%s'>%s</h1>"
    look("a title with wide lines", page(title % ("1.7", "Seven tools are due back on Friday")), "BRC-54")
    look("a title in Vietnamese capitals with tight lines", page(title % ("1.05", "ẨM THỰC NGHỆ AN VÀ ĐỒ UỐNG MIỀN BẮC"), lang="vi"), "BRC-54")
    sound("a title with 1.15", page(title % ("1.15", "Seven tools are due back on Friday")))
    look("six centred lines", page("<p style='width:260px;text-align:center'>%s</p>" % (words * 2)), "BRC-55")
    sound("two centred lines", page("<p style='width:420px;text-align:center'>%s</p>" % words))
    small = page("<label>Town <input style='font-size:14px'></label>")
    look("a field with small text on a phone", small, "BRC-56", args=("--view", "mobile"))
    sound("the same field at a desk", small)
    link = "<p>Read the <a href='#a' style='%s'>terms of the library</a> before you go on with the order, please.</p>"
    broken("a link told only by a near colour", page(link % "color:#1a3a6b;text-decoration:none"), "BRC-57")
    sound("the same link with a line under it", page(link % "color:#1a3a6b"))
    broken("a pale hint in a field", page("<label>Town <input placeholder='for example Vinh'></label>", "input::placeholder{color:#bbb}"), "BRC-58")
    sound("a dark hint in a field", page("<label>Town <input placeholder='for example Vinh'></label>", "input::placeholder{color:#666}"))
    house = {"source": "tokens, version 3", "colors": ["#222", "#ffffff", "#0b57d0"], "sizes": [14, 16, 24, 40], "fonts": ["sans-serif"], "spacing": [4, 8, 16, 24], "corners": [4, 8]}
    system = "<div style='background:%s;color:#fff;padding:%dpx;border-radius:%dpx;font-size:%dpx;width:300px'>Three parcels wait</div>"
    r, _ = broken("colour, size, distance and corner beside the system", page(system % ("#0b5cd0", 13, 7, 18)), "BRC-59", "BRC-60", "BRC-61", config={"design": house})
    case("the nearest colour and the source are named", any("#0b57d0" in f["expected"] and "version 3" in f["expected"] for f in r["findings"] if f["check"] == "BRC-59"), r["findings"])
    sound("the same box from the system", page(system % ("#0b57d0", 16, 8, 16)), config={"design": house})
    r = call(page(system % ("#0b5cd0", 13, 7, 18)), "--view", "desktop")[1]
    case("without a system nothing is judged, nor called passed", all(r["results"][c] == {"desktop, light": "not applicable"} for c in ("BRC-59", "BRC-60", "BRC-61")), r["results"])
    wrong("asked for the palette without giving one", "give design.colors", "--only", "BRC-59")
    code, r, text, _ = call(page(""), "--view", "desktop", "--only", "BRC-48,BRC-62")
    case("an empty page passes nothing", code == 1 and {s for x in r["results"].values() for s in x.values()} == {"blocked"}, text)
    r = call(page("<svg width=300 height=300 role=img aria-label=Map><rect width=300 height=300 /></svg>"), "--view", "desktop")[1]
    case("a page without text is not called good in type", {r["results"][c]["desktop, light"] for c in ("BRC-48", "BRC-50", "BRC-57", "BRC-71")} == {"not applicable"}, r["results"])
    sound("a hint kept invisible under a floating label", page("<label>Town <input placeholder='Town'></label>", "input::placeholder{color:transparent}"))
    wrong("a colour that is no colour", "#rrggbb", config={"design": {"colors": ["blue"]}})
    wrong("a limit that does not exist", "thresholds: there are", config={"thresholds": {"beauty": 3}})
    wrong("a limit that is no number", "each is a number", config={"thresholds": {"line": "long"}})
    look("two greys nobody can tell apart", page("<p style='color:#444'>One</p><p style='color:#464646'>Two</p>"), "BRC-62")
    sound("two greys with a clear step", page("<p style='color:#333'>One</p><p style='color:#666'>Two</p>"))
    dot = lambda *c: page("<h1 style='font-size:40px'>Trip</h1>" + "".join("<p style='background:%s;color:%s;padding:8px 16px'>Part of the day</p>" % x for x in c))
    look("six strong hues", dot(("#b91c1c", "#fff"), ("#facc15", "#222"), ("#15803d", "#fff"), ("#0e7490", "#fff"), ("#1d4ed8", "#fff"), ("#be185d", "#fff")), "BRC-63")
    sound("two strong hues", dot(("#1d4ed8", "#fff"), ("#facc15", "#222")))
    look("grey text on a yellow ground", dot(("#fde047", "#5f5f5f"),), "BRC-64")
    sound("text in the hue of the ground", dot(("#fde047", "#5c4a00"),))
    fill = "<div style='background:linear-gradient(90deg,%s,%s);height:200px'></div><h1 style='font-size:40px'>Plan the week</h1>"
    look("a ground from violet to blue", page(fill % ("#7c3aed", "#4f46e5")), "BRC-65")
    sound("a ground from sand to rust", page(fill % ("#e7c9a0", "#b4532a")))
    shade = "<div style='width:300px;padding:16px;border-radius:8px;box-shadow:%s'>Three parcels wait</div>"
    look("a box that glows", page(shade % "0 0 32px rgba(37,99,235,.5)"), "BRC-66")
    sound("a box above the page", page(shade % "0 8px 24px rgba(0,0,0,.2)"))
    parts = lambda label, look_: "<h1 style='font-size:40px'>Parcels</h1>" + "".join("<section style='margin-top:64px'>%s<h2 style='font-size:28px;margin:0 0 8px'>%s</h2><p>Orders leave the same day.</p></section>" % (label % x if label else "", h) for x, h in (("Speed", "Out by noon"), ("Care", "Every parcel insured"), ("Price", "Returns are free")))
    look("a label in capitals above each heading", page(parts("<p style='font-size:12px;text-transform:uppercase;letter-spacing:.1em;margin:0 0 8px'>%s</p>", "")), "BRC-67")
    sound("the same headings without labels", page(parts("", "")))
    look("text at the very side of its box", page("<div style='background:#e5e7eb;padding:12px 2px;width:300px'>Three parcels wait for you</div>"), "BRC-68")
    sound("the same with room", page("<div style='background:#e5e7eb;padding:12px 16px;width:300px'>Three parcels wait for you</div>"))
    sound("a large number with the margin of the page", page("<div style='background:#fbe9c8;padding:24px 20px;width:360px;font-size:50px;line-height:1.1'>865.50</div>"))
    look("text at the edge of a phone", page("<p>%s</p>" % words, "body{margin:4px}"), "BRC-69", args=("--view", "mobile"))
    sound("text with a margin on a phone", page("<p>%s</p>" % words, "body{margin:16px}"), args=("--view", "mobile"))
    even = "<h1 style='font-size:40px'>Trip</h1><p>Leaves on Monday from the gate.</p>" + "".join("<h2 style='font-size:24px;margin:%s'>%s</h2><p style='margin:0'>Leaves on Monday from the gate.</p>" % ("%s", x) for x in ("Day one", "Day two", "Day three"))
    look("headings with the same room on both sides", page(even % (("24px 0",) * 3)), "BRC-70")
    sound("headings nearer to their own text", page(even % (("40px 0 8px",) * 3)))
    pair = "<div><button style='background:#0b57d0;color:#fff'>Book</button> <button style='%s'>Compare</button></div>"
    look("two filled buttons side by side", page(pair % "background:#0b57d0;color:#fff"), "BRC-71")
    sound("one filled button, one with a line", page(pair % ""))
    broken("a button that grows under a pointer and pushes the next", page("<button class=k>Book</button> <button>Compare</button>", ".k:hover{border-width:4px}"), "BRC-72")
    sound("a button that keeps its size", page("<button class=k>Book</button> <button>Compare</button>", ".k:hover{border-color:#000;background:#eee}"))
    sound("a card that rises without moving the others", page("<div style='display:flex;gap:16px'><a class=k href='#a'>Book a van</a><p>Two are free</p></div>", ".k:hover{transform:translateY(-4px)}"))
    # ---- longer texts
    stretch = "<button style='width:150px;height:44px;overflow:hidden;white-space:nowrap'>Add to order</button>"
    r, _ = broken("a button without room for a longer language", page(stretch), "BRC-03", args=every)
    case("it is marked as simulated", all("simulated" in f for f in r["findings"] if f["check"] == "BRC-03"))
    sound("a button that grows with its text", page("<button>Add to order</button>", "button:hover{background:#ddd}"), every)
    rtl = {"stretch": ["rtl"]}
    broken("a button that leaves the page when it is written from right to left", page("<button style='display:block;margin-right:-300px'>Next</button>"), "BRC-02", config=rtl)
    sound("the same with room at the beginning of the line", page("<button style='display:block;margin-inline-end:24px'>Next</button>"), config=rtl)
    # ---- what a report does with findings
    many = page("".join("<p class=hint>Hint %d</p>" % i for i in range(20)), ".hint{color:#aaa}")
    r, _ = broken("one style on twenty places", many, "BRC-11")
    f = [x for x in r["findings"] if x["check"] == "BRC-11"]
    case("is one finding with twenty places", len(f) == 1 and f[0]["occurrences"] == 20 and len(f[0]["places"]) == 20)
    r2 = call(many)[1]
    case("the number of a finding is the same in the next run", f[0]["id"] in {x["id"] for x in r2["findings"]})
    rows = page("<nav><ul>" + "".join("<li><button>Part %d</button></li>" % i for i in range(3)) + "</ul></nav><main><button>Go on</button></main>", "nav button:focus{outline:none} main button:focus{outline:none}")
    r, _ = broken("equal rows without a class", rows, "BRC-13")
    f = [x for x in r["findings"] if x["check"] == "BRC-13"]
    case("are one finding, and the same fault elsewhere is another", sorted(len(x["places"]) for x in f) == [1, 3], [x["places"] for x in f])
    r, _ = broken("two causes of one kind", page("<p style='color:#999'>One</p><p style='color:#bbb'>Two</p>"), "BRC-11")
    case("stay two findings", sum(x["check"] == "BRC-11" for x in r["findings"]) == 2)
    ok = {"exceptions": [{"check": "BRC-11", "where": "p", "reason": "brand colour until March", "by": "Ana, design lead"}]}
    code, r, text, _ = call(page("<p style='color:#999'>One</p>"), "--view", "desktop", config={"exceptions": [{"check": "BRC-11", "where": "One", "reason": "until March", "by": "Ana, design lead"}]})
    case("an agreed exception stays in the report and fails nothing", code == 0 and r["findings"][0]["status"] == "accepted" and r["findings"][0]["accepted"]["by"].startswith("Ana"), text)
    code, r, text, _ = call(page("<p style='color:#999'>One</p>"), "--view", "desktop", config={"levels": {"BRC-11": "minor"}})
    case("a project can set the level", r["findings"][0]["level"] == "minor")
    code, r, text, _ = call(page("<button style='width:100px;overflow:hidden;white-space:nowrap'>Continue to payment</button>"), "--view", "desktop", config={"primary": ["Continue to payment"]})
    case("a fault on a main control weighs more", r["findings"][0]["level"] == "critical", text)
    states = {"states": [{"name": "error", "steps": [{"do": "click", "target": {"role": "button", "name": "Send"}}, {"expect": "visible", "target": {"text": "Failed"}}]}]}
    hid = page("<button onclick=\"e.hidden=false\">Send</button><p id=e hidden style='color:#f99'>Failed</p>")
    r, _ = broken("a fault that only one state shows", hid, "BRC-11", config=states)
    case("the finding names the state", r["findings"][0]["contexts"] == ["desktop, light, error"])
    r = call(hid.replace("e.hidden=false", ""), "--view", "desktop", config=states)[1]
    case("a state that cannot be reached is blocked, not passed", r["results"]["BRC-11"]["desktop, light, error"] == "blocked" and r["notes"])
    case("nor does the verdict call it ready", not r["readiness"].startswith(("ready", "these checks")), r["readiness"])
    r = call(page("<label>Town <input style='border:1px solid #eee'></label>"), "--view", "desktop")[1]
    case("a minor fault stands in the verdict", r["readiness"].startswith("1 minor fault"), r["readiness"])
    r = call(page("<div style='width:500px;background:#eee'>Panel</div>"), "--set", "comprehensive", config={"fixed_display": True, "views": ["1024x600"]})[1]
    case("a fixed display is not tested as a small phone", r["contexts"][0].startswith("1024x600") and not any("small-mobile" in c for c in r["contexts"]))
    # ---- again after a correction
    bad, good = page("<p style='color:#999'>One</p><input>"), page("<p style='color:#444'>One</p><input>")
    code, r, text, folder = call(bad, "--view", "desktop")
    shutil.copy(folder / "out" / "report.json", folder / "old.json")
    before = (folder / "index.html").read_bytes()
    case("the page itself is never changed", before == bad.encode())
    code, r, text, _ = call(good, "--view", "desktop", "--retest", str(folder / "old.json"))
    now = {x["check"]: x["now"] for x in r["retest"]}
    case("a corrected fault is resolved, another one is still there", now == {"BRC-11": "resolved and checked", "BRC-19": "still there"} and r["new"] == [], now)
    r = call(bad + "<!-- edited -->", "--view", "desktop", "--retest", str(folder / "old.json"))[1]
    case("a changed file alone resolves nothing", {x["now"] for x in r["retest"]} == {"still there"})
    r = call(good, "--view", "mobile", "--retest", str(folder / "old.json"))[1]
    case("another size cannot resolve it", {x["check"]: x["now"] for x in r["retest"]}["BRC-11"] == "cannot be judged")
    r = call(good.replace("One</p>", "One</p><button></button>"), "--view", "desktop", "--retest", str(folder / "old.json"))[1]
    case("a new fault made by the correction is named", len(r["new"]) == 1)
    # ---- report and pictures
    code, r, text, folder = call(many, "--view", "mobile")
    marked = r["pictures"]["mobile, light"]
    size = lambda f: (int.from_bytes(f.read_bytes()[16:20], "big"), int.from_bytes(f.read_bytes()[20:24], "big"))
    case("the marked picture is a copy of the same size", size(folder / "out" / marked["plain"]) == size(folder / "out" / marked["marked"]), (marked, text))
    md = (folder / "out" / "report.md").read_text(encoding="utf-8")
    case("the report says what is left for people and never says accessible", "## Left for people" in md and "No scan shows that a page is accessible" in md and "score" not in md.lower())
    r = call(page("<p>A"), "--set", "quick")[1]
    case("a quick check says what it left out", r["set"] == "quick" and "BRC-13" in r["skipped"] and "BRC-13" not in r["results"])
    # ---- the engine
    aria = page("<div role=checkbox aria-checked=perhaps tabindex=0>Agree</div><ul><div>Not an item</div></ul>")
    r = call(aria, "--view", "desktop")[1]
    if AXE:
        r = call(aria, "--view", "desktop", "--axe", AXE)[1]
        case("axe-core finds what the measurements do not ask for", "BRC-20" in found(r) and r["runtime"]["axe"], r["findings"])
        r = call(page("<p style='color:#999'>One</p><button></button>"), "--view", "desktop", "--axe", AXE)[1]
        case("what both find is reported once", found(r) == {"BRC-11", "BRC-18"}, found(r))
        r = call(page(FORM), "--view", "desktop", "--axe", AXE)[1]
        case("axe-core finds nothing on the sound form", r["results"]["BRC-20"] == {"desktop, light": "pass"}, r["findings"])
    else:
        case("without axe-core its rules are unverified, not passed", r["results"]["BRC-20"] == {"desktop, light": "unverified"})
        print("SKIP  the tests of axe-core: no --axe given")
    # ---- the examples, in more states
    for path in sorted((ROOT / "docs" / "examples" / "prototypes").glob("*/check.json")):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = pc.main([str(path.parent), "--config", str(path), "--out", str(TMP / path.parent.name)] + (["--axe", AXE] if AXE else []))
        case("the example %s has no fault in its states" % path.parent.name, code == 0, out.getvalue())

shutil.rmtree(TMP, ignore_errors=True)
if "--count" in sys.argv:
    pathlib.Path(sys.argv[sys.argv.index("--count") + 1]).write_text(json.dumps(tally, indent=1) + "\n")
if have:
    told = ("Planted faults found: %(found)d of %(planted)d. Sound pages with a false fault: %(sound_with_findings)d of %(sound)d. False among all faults reported: %(false)d of %(measured_findings)d. Fixtures made here, not pages of real products." % tally)
    print(told)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("### Browser\n\n%s\n\n%d tests, %d failed. Rules of axe-core: %s.\n" % (told, len(results), results.count(False), "run" if AXE else "not run"))
print("%d tests: %s%s" % (len(results), "ALL PASSED" if all(results) else "%d FAILURES" % results.count(False), "" if have else ". The browser was not tested: UNVERIFIED"))
sys.exit(1 if not all(results) or "--require" in sys.argv and not (have and AXE) else 0)
