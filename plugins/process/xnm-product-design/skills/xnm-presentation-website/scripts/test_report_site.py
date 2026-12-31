"""Tests of report_site.py: every kind of report, figures counted from the findings, order of the sections, charts, texts in every language, wrong files. All material is invented."""
import copy, json, pathlib, re, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report_site as r  # noqa: E402

PICTURE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200"><rect width="300" height="200"/></svg>'


def run(*a):
    x = subprocess.run([sys.executable, "-B", str(HERE / "report_site.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    return x.returncode, x.stdout + x.stderr


def sample():
    say = lambda a, b: {"en": a, "de": b}
    f = lambda i, level, area: {"id": i, "level": level, "title": say("Fault " + i, "Fehler " + i), "area": area, "theme": "Words", "where": "Button", "evidence": "seen", "fix": "say it"}
    two = lambda **k: dict({"source": "invented"}, **k)
    return {"about": "review", "languages": ["en", "de"], "title": say("Orders", "Bestellungen"), "purpose": say("The team decides", "Das Team entscheidet"), "author": "Mai Keller", "version": "1", "released": "2026-01-01", "company": "Orderly", "department": "Design",
            "labels": {"de": {k: v + " (de)" for k, v in r.UI.items()}},
            "findings": [f("A", "critical", say("Cart", "Korb")), f("B", "major", say("Cart", "Korb")), f("C", "minor", say("Mail", "Mail")), f("D", "minor", say("Cart", "Korb"))],
            "sections": [
                {"id": "overview", "title": say("People stop", "Man hört auf"), "blocks": [{"kind": "stats", "from": "findings"}]},
                {"id": "figures", "title": say("Most in the cart", "Das meiste im Korb"), "blocks": [{"kind": "charts", "items": [
                    {"kind": "stack", "title": "a", "from": "findings"}, {"kind": "share", "title": "b", "from": "findings"}, {"kind": "bars", "title": "c", "from": "findings", "by": "theme"},
                    two(kind="line", title="d", items=[{"label": "Jan", "value": 3}, {"label": "Feb", "value": 1284}]), two(kind="line", title="e", series=["x", "y"], items=[{"label": "Jan", "values": [3, None]}, {"label": "Feb", "values": [2, 5]}]),
                    two(kind="heat", title="f", series=["x"], items=[{"label": "p", "values": [2]}, {"label": "q", "values": ["not seen"]}]), two(kind="change", title="g", items=[{"label": "p", "before": 9, "after": 4}]),
                    two(kind="bars", title="h", goal={"label": "aim", "value": 5}, items=[{"label": "p", "value": 4, "low": 2, "high": 6}])]}, two(kind="outcomes", items=[{"label": "p", "results": ["done", "helped", {"result": "failed", "note": "twice"}]}])]},
                {"id": "problems", "title": say("One thing", "Eine Sache"), "blocks": [{"kind": "issues", "items": [{"title": say("Hidden", "Versteckt"), "findings": ["A", "B"], "section": "detail"}]}, {"kind": "priority", "items": [{"label": "x", "effect": "high", "effort": "low"}]}]},
                {"id": "detail", "title": say("Hidden", "Versteckt"), "blocks": [{"kind": "compare", "before": {"file": "p.svg", "caption": say("old", "alt")}, "after": {"file": "p.svg", "caption": say("new", "neu")}}]},
                {"id": "all", "appendix": True, "title": say("All", "Alle"), "blocks": [{"kind": "findings"}, {"kind": "facts", "items": [{"title": "Method", "text": "looked at", "points": ["one"]}]}]}]}


class Site(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.file, self.good = self.dir / "report.json", sample()
        (self.dir / "p.svg").write_text(PICTURE, encoding="utf-8")
        (self.dir / "brand.json").write_text('{"logo": "p.svg", "name": "Invented"}', encoding="utf-8")
        self.file.write_text(json.dumps(self.good), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self, change):
        d = copy.deepcopy(self.good)
        change(d)
        self.file.write_text(json.dumps(d), encoding="utf-8")
        return {x["code"] for x in r.findings(r.Report(self.file))}

    def html(self):
        run("build", self.file, "--one-file", self.dir / "one.html")
        return (self.dir / "one.html").read_text(encoding="utf-8")

    def test_good_report_has_no_fault(self):
        code, said = run("check", self.file)
        self.assertEqual(code, 0, said)

    @unittest.skipUnless((HERE / "example-report").is_dir(), "no example here")
    def test_example(self):
        run("example", self.dir / "x")
        (self.dir / "x" / "logo.svg").write_text(PICTURE, encoding="utf-8")
        (self.dir / "x" / "brand.json").write_text('{"logo": "logo.svg"}', encoding="utf-8")
        code, said = run("check", self.dir / "x" / "report.json")
        self.assertEqual(code, 0, said)

    def test_one_file_needs_nothing_else_and_has_its_frame(self):
        t = self.html()
        self.assertNotRegex(t, r'(?:src|href)="(?:media/|https?:)')
        for x in ('id="bar"', 'id="side"', 'id="foot"', 'data-lang="1"', "Mai Keller", "2026-01-01", 'class="logo', 'data-theme-to="dark"'):
            self.assertIn(x, t)

    def test_every_marked_text_has_its_words_in_every_language(self):
        t = self.html()
        words = json.loads(re.search(r'id="data">(.*?)</script>', t, re.S).group(1))["words"]
        used = [int(x) for x in re.findall(r'data-(?:t|tip)="(\d+)"', t)]
        self.assertEqual(sorted(used), list(range(len(words["en"]))))
        self.assertEqual(len(words["en"]), len(words["de"]))

    def test_figures_are_counted_from_the_findings(self):
        t = self.html()
        stats = re.search(r'class="stats">(.*?)</div></div>', t, re.S).group(1)
        self.assertEqual(re.findall(r"<b[^>]*>(\d+)</b>", stats), ["4", "1", "1", "2"])
        rep = r.Report(self.file)
        self.assertEqual([sum(n.values()) for _, n in r.counted(rep)], [3, 1])
        self.assertEqual(t.count('<details class="finding"'), 4)

    def test_numbers_as_people_write_them(self):
        rep = r.Report(self.file)
        self.assertEqual(rep.num(1284.5, " s"), ("1,284.5 s", "1\u2009284,5 s"))

    def test_axis_ends_on_a_round_number(self):
        self.assertEqual([r.nice(x) for x in (1, 3, 9, 41, 340, 1284)], [1, 4, 10, 50, 400, 2000])

    def test_faults(self):
        cut = lambda d, i: d["sections"].pop(i)
        self.assertIn("RPT-01", self.codes(lambda d: d.pop("purpose")))
        self.assertIn("RPT-02", self.codes(lambda d: d.pop("version")))
        self.assertIn("RPT-03", self.codes(lambda d: d["sections"].append(d["sections"][0])))
        self.assertIn("RPT-04", self.codes(lambda d: d["sections"][0].update(blocks=[{"kind": "text", "text": "x"}])))
        self.assertIn("RPT-05", self.codes(lambda d: [s.update(appendix=False, blocks=[{"kind": "table", "head": ["a"], "rows": [["b"]]}]) for s in d["sections"][3:]]))
        self.assertIn("RPT-06", self.codes(lambda d: d["sections"][3]["blocks"][0]["before"].update(file="nowhere.png")))
        self.assertIn("RPT-07", self.codes(lambda d: d["sections"][0].update(title={"en": "only English"})))
        self.assertIn("RPT-08", self.codes(lambda d: d["sections"][1]["blocks"][1].pop("source")))
        self.assertIn("RPT-09", self.codes(lambda d: d["sections"][3]["blocks"][0]["after"].update(caption="All stops are open (findings 6, 10, 15)")))
        self.assertIn("RPT-10", self.codes(lambda d: d.update(status="TODO")))
        self.assertIn("RPT-11", self.codes(lambda d: cut(d, 1)))
        self.assertIn("RPT-11", self.codes(lambda d: cut(d, 2)))
        self.assertIn("RPT-11", self.codes(lambda d: d["sections"].insert(1, dict(d["sections"].pop(4), appendix=False))))
        self.assertIn("RPT-12", self.codes(lambda d: d["findings"][0].pop("evidence")))
        self.assertIn("RPT-12", self.codes(lambda d: d["sections"][2]["blocks"][0]["items"][0].update(findings=["A", "Z"])))
        self.assertNotIn("RPT-11", self.codes(lambda d: (cut(d, 1), d.update(no_figures="Four talks, nothing to count"))))

    def test_each_kind_starts_whole_and_is_not_taken_for_finished(self):
        for kind in r.OUTLINES:
            self.assertEqual(run("start", self.dir / kind, "--kind", kind, "--lang", "en,de")[0], 0)
            code, said = run("build", self.dir / kind / "report.json", "--one-file", self.dir / "k.html")
            self.assertEqual(code, 1, said)
            self.assertIn("RPT-10", said)
            self.assertNotIn("RPT-11", said, kind)

    def test_without_a_logo_the_initials_of_the_company(self):
        self.assertEqual(r.initials("Mai Keller (invented)"), "MK")
        self.assertEqual(r.initials("Ünal"), "Ü")
        (self.dir / "brand.json").unlink()
        self.assertIn('aria-label="O"', self.html())

    def test_text_is_never_code(self):
        bad = "</script><img src=x onerror=alert(1)>"
        self.good["sections"][0]["title"] = {"en": bad, "de": "x"}
        self.good["findings"][0].update(title=bad, area=bad, evidence=bad)
        self.file.write_text(json.dumps(self.good), encoding="utf-8")
        self.assertNotIn("<img src=x", self.html())

    def test_wrong_files_are_said_and_not_a_crash(self):
        one = '{"title": "a", "sections": [{"id": "a", "title": "x", "blocks": [%s]}]}'
        for bad in ("{", "{}", '{"title": "a", "sections": [{"id": "A b", "title": "x"}]}', one % '{"kind": "pie"}', one % '{"kind": "compare"}', one % '{"kind": "stack", "series": ["1","2","3","4","5","6","7"], "items": []}', '{"title": "a", "findings": [{"id": "1", "title": "x", "level": "huge"}], "sections": [{"id": "a", "title": "x"}]}'):
            self.file.write_text(bad, encoding="utf-8")
            code, said = run("check", self.file)
            self.assertEqual(code, 2, bad)
            self.assertNotIn("Traceback", said)

    def test_devices(self):
        """Every kind of device is drawn, and the frames that can be copied by hand are the same as those of the script."""
        part = lambda x: x.split("/* devices", 1)[1].split("*/", 1)[1].split("/* end of devices */")[0].strip()
        for kind in r.DEVICES:
            self.assertIn(".device." + kind, r.CSS)
        for beside in (HERE.parent / "references" / "device-frames.html", HERE / "device-frames.html"):
            if beside.exists():
                self.assertEqual(part(beside.read_text(encoding="utf-8")), part(r.CSS))


if __name__ == "__main__":
    x = unittest.main(exit=False).result
    print("ALL PASSED" if x.wasSuccessful() else "FAILED")
    sys.exit(0 if x.wasSuccessful() else 1)
