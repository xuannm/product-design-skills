#!/usr/bin/env python3
"""Tests of concept_check.py: a design in other colours is found, small changes do not hide it, and real alternatives pass. Last line: ALL PASSED."""
import contextlib, importlib.util, io, json, pathlib, sys, tempfile

spec = importlib.util.spec_from_file_location("concept_check", pathlib.Path(__file__).with_name("concept_check.py"))
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
bad = done = 0


def check(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:600])


CARDS = """<!doctype html><title>x</title><style>:root{--a:%s;--r:%s}body{font:16px/1.5 %s;margin:0;background:%s}main{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:24px}
.c{border-radius:var(--r);padding:16px;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.1)}h1{font-size:28px;color:var(--a)}button{background:var(--a);border-radius:var(--r);padding:12px 20px;font-size:16px}</style>
<main><h1>Left to spend 236.000</h1><div class=c><p>Rent 4.200.000</p></div><div class=c><p>Lunch 65.000</p></div><div class=c><p>Taxi 38.000</p></div><button>Send</button><button>Scan</button></main>"""
STRIP = """<!doctype html><style>body{font:18px/1.3 Bitter;margin:0}ol{display:flex;flex-direction:column;list-style:none;margin:0;padding:0}li{border-bottom:2px solid;padding:20px 8px;display:flex;justify-content:space-between}
h1{font-size:72px;letter-spacing:-.03em;margin:56px 8px 8px}nav{position:fixed;bottom:0;left:0;right:0;display:flex}nav button{flex:1;padding:22px 0;border-width:2px 0 0}</style>
<section><p>Left to spend</p><h1>236.000</h1></section><ol><li><span>Rent</span><b>4.200.000</b></li><li><span>Lunch</span><b>65.000</b></li><li><span>Taxi</span><b>38.000</b></li></ol><nav><button>Send</button><button>Scan</button></nav>"""
WEEK = """<!doctype html><style>body{font-family:"Archivo Black";font-size:13px;margin:32px}table{width:100%;display:table;columns:2}td{padding:4px 2px;border-left:1px dotted;height:180px;writing-mode:vertical-rl}figure{float:right;margin:0 0 40px 12px}
figcaption{font-size:40px;border-radius:50%;padding:30px}footer{display:grid;grid-template-columns:3fr 1fr;gap:2px}</style>
<figure><figcaption>236.000 left to spend</figcaption></figure><table><tr><td>Rent 4.200.000</td><td>Lunch 65.000</td><td>Taxi 38.000</td></tr></table><footer><a>Send</a><a>Scan</a></footer>"""
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)

    def put(name, text):
        (t / name).write_text(text, encoding="utf-8")
        return str(t / name)

    def run(*pages):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = c.main(list(pages) + ["--json", str(t / "r.json")])
        return code, [p["verdict"] for p in json.loads((t / "r.json").read_text())["pairs"]] if (t / "r.json").exists() else [], out.getvalue()

    blue, black, orange = put("1.html", CARDS % ("#0055ff", "12px", "Inter", "#fff")), put("2.html", CARDS % ("#111", "12px", "Inter", "oklch(20% 0 0)")), put("3.html", CARDS % ("orange", "12px", "Inter", "#fff3e0"))
    code, verdicts, out = run(blue, black, orange)
    check("one design in three colours is found", code == 1 and verdicts == ["one design"] * 3, out)
    code, verdicts, out = run(blue, put("4.html", CARDS % ("#e00", "0", "Bitter", "#fff")))
    check("another font, colour and corner on the same arrangement is still one design", code == 1 and verdicts == ["one design"], out)
    code, verdicts, out = run(blue, put("5.html", CARDS.replace("class=c", "class=c data-x=1").replace("16px;padding:24px", "20px;padding:28px") % ("#e00", "2px", "Cardo", "#fff")))
    check("slightly other distances do not hide it", verdicts == ["one design"], out)
    strip, week = put("6.html", STRIP), put("7.html", WEEK)
    code, verdicts, out = run(blue, strip, week)
    check("three real arrangements are different", code == 0 and verdicts == ["different"] * 3, out)
    code, _, out = run(strip, put("8.html", WEEK.replace("Rent 4.200.000", "Buy our premium card today").replace("Lunch 65.000", "Best bank ever").replace("Taxi 38.000", "Join now")))
    check("other words are named", code == 1 and "WORDS DIFFER" in out, out)
    check("a page built by a script is not judged", run(blue, put("9.html", "<!doctype html><body><script>draw()</script>"))[0] == 2)
    check("one file alone is a wrong call", run(blue)[0] == 2)
    check("a missing file is said in a sentence", run(blue, str(t / "none.html"))[0] == 2)
    check("the limits are said", "judged on the pictures" in out)
print("%d tests: %s" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
sys.exit(1 if bad else 0)
