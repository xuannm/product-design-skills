#!/usr/bin/env python3
"""Tests of visual_board.py on invented, drawn screens. Run: python test_visual_board.py"""
import contextlib, io, json, pathlib, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import visual_board as vb

bad = []


def check(name, ok, detail=""):
    if not ok:
        bad.append("%s %s" % (name, str(detail)[:500]))


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = vb.main([str(a) for a in args])
    return code, out.getvalue()


with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    code, out = run("example", t / "b")
    good = json.loads((t / "b" / "board.json").read_text(encoding="utf-8"))
    code, out = run("check", t / "b" / "board.json")
    check("example", code == 0 and "0 to put right" in out, out)
    before = {p.name: p.read_bytes() for p in (t / "b").iterdir()}
    code, out = run("build", t / "b" / "board.json", "--out", t / "b.html")
    page = (t / "b.html").read_text(encoding="utf-8")
    check("page", code == 0 and page.count("<svg") >= 6 and "http" not in re.sub(r'href="https://[^"]+"|xmlns="[^"]+"', "", page.split("</header>")[0]) and all('id="%s"' % e["id"] in page for e in good["evidence"]), out)
    check("pictures unchanged", before == {p.name: p.read_bytes() for p in (t / "b").iterdir()})
    ids = set(re.findall(r'\bid="([^"]+)"', page))
    check("every link inside the page leads somewhere", not [x for x in re.findall(r'href="#([^"]+)"', page) if x not in ids], [x for x in re.findall(r'href="#([^"]+)"', page) if x not in ids])
    code, out = run("plan", t / "b" / "board.json", "--out", t / "p.json")
    plan = json.loads((t / "p.json").read_text(encoding="utf-8"))
    f = next(x for x in plan["frames"] if "VE-01" in x["name"])
    n = next(x for x in f["notes"] if "AN-01" in x["name"])
    check("plan in pixels", f["width"] == 390 and abs(n["box"][0] - .06 * 390) < .1 and abs(n["box"][3] - .071 * 844) < .1, n)

    def fault(name, change, word, stops=True):
        b = json.loads(json.dumps(good))
        change(b)
        p = t / "b" / "x.json"
        p.write_text(json.dumps(b), encoding="utf-8")
        code, out = run("check", p)
        lines = [l for l in out.split("\n") if word in l]
        check(name, lines and all(l.startswith("stop" if stops else "look") for l in lines) and code == (1 if stops else 0), out)
        if stops:
            (t / "no.html").unlink(missing_ok=True)
            check(name + ": not built", run("build", p, "--out", t / "no.html")[0] == 1 and not (t / "no.html").exists())
    E, A = lambda b, i: next(e for e in b["evidence"] if e["id"] == i), lambda b, i: next(a for a in b["annotations"] if a["id"] == i)
    fault("made picture", lambda b: E(b, "VE-01").update(source_type="generated"), "a made picture is no evidence")
    fault("no address", lambda b: E(b, "VE-01").pop("url"), "no address of the source")
    fault("missing file", lambda b: E(b, "VE-01").update(file="gone.png"), "gone.png")
    fault("file outside", lambda b: E(b, "VE-01").update(file="../p.json"), "outside of the folder")
    fault("box outside of the picture", lambda b: A(b, "AN-01").update(region=[.9, .9, .3, .1]), "region is")
    fault("behaviour from one picture", lambda b: A(b, "AN-04").update(kind="interaction"), "cannot be seen in one picture")
    fault("a measure from nowhere", lambda b: A(b, "AN-04").update(observation="The buttons are 40 px high"), "measured value")
    fault("score without evidence", lambda b: b["scores"][0].update(evidence=[]), "a score needs evidence")
    fault("score on another product", lambda b: b["scores"][0].update(evidence=["VE-03"]), "another product")
    fault("steps counted over a gap", lambda b: b["sequences"][0].update(count=3), "steps are counted only")
    fault("intention of others", lambda b: b["findings"][2].update(cause="They want more sales", cause_basis=None), "a cause is")
    fault("same picture, two products", lambda b: E(b, "VE-03").update(file="tern-tool.png"), "under different products")
    fault("empty words", lambda b: b["opportunities"][0].update(title="Improve the user experience"), "would fit any product")
    fault("need without research", lambda b: b["opportunities"][1].update(gap="need"), "research with people")
    fault("effort nobody gave", lambda b: b["opportunities"][0]["scores"].update(feasibility=5), "who said how feasible")
    fault("gap without our own product", lambda b: b["products"][0].update(own=False), "evidence of our own product")
    fault("note for nothing", lambda b: A(b, "AN-01").update(**{"for": "OP-99"}), "does not exist")
    fault("versions mixed", lambda b: E(b, "VE-02").update(version="2.0"), "different versions", False)
    fault("states mixed", lambda b: b["comparisons"][0].update(evidence=["VE-01", "VE-02"], note=""), "different states", False)
    fault("a condition that differs", lambda b: (b.update(same=["plan"]), E(b, "VE-01").update(facts={"plan": "free"}), E(b, "VE-04").update(facts={"plan": "paid"}), b["comparisons"][0].pop("note")), "different values of plan", False)
    fault("a condition nobody knows", lambda b: (b.update(same=["plan"]), E(b, "VE-01").update(facts={"plan": "free"})), "plan is not known for VE-04, VE-03", False)
    b = vb.load(t / "b" / "board.json")
    vb.check(b)
    b["opportunities"][2]["must"] = "Shuts out people who use a screen reader"
    order = vb.ranked(b)
    check("what must be done stands first, unknown factors are left out", order[0][0]["id"] == "OP-03" and abs(order[1][2] - .75) < .001 and abs(order[1][1] - (4 * 25 + 2 * 20 + 4 * 20 + 5 * 10) / 75) < .001, order[1][1:])
    check("mean and cover", abs(vb.totals(b)["moss"][1] - 2 / 3) < .01 and abs(vb.totals(b)["ours"][0] - 3) < .01, vb.totals(b))
    for n in (1, 3, 6):          # markers stay inside the picture and apart from each other
        notes = [{"region": [.02, .02 + .01 * k, .2, .05]} for k in range(n)]
        for w, h in ((390, 844), (1920, 720)):
            placed, r = vb.places(notes, w, h)
            c = [p[3] for p in placed]
            check("markers %d %dx%d" % (n, w, h), all(r <= x <= w - r and r <= y <= h - r for x, y in c) and all((a[0] - b_[0]) ** 2 + (a[1] - b_[1]) ** 2 >= (2 * r) ** 2 for i, a in enumerate(c) for b_ in c[:i]), c)
    if shutil.which("ffmpeg"):
        film = t / "film.mp4"
        for k in range(3):
            (t / ("s%d.png" % k)).write_bytes(vb.draw(320, 240, [(20 + 90 * k, 60, 80, 120, (30 + 80 * k, 60, 160))]))
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "1", "-start_number", "0", "-i", str(t / "s%d.png"), "-r", "10", "-pix_fmt", "yuv420p", str(film)], capture_output=True, text=True)
        if r.returncode == 0:
            code, out = run("frames", film, "--at", "0:00.5,0:01.5,0:01.5,0:09", "--out", t / "f1")
            check("frames at times, doubles left out, end of the film named", code == 0 and "2 frames" in out and "nothing at 9.0 s" in out, out)
            code, out = run("frames", film, "--changes", "--out", t / "f2")
            check("frames at changes", code == 0 and "3 frames" in out, out)

print("ALL PASSED" if not bad else "FAILED: " + " | ".join(bad))
sys.exit(1 if bad else 0)
