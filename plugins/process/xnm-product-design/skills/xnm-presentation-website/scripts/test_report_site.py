"""Tests of report_site.py: example, both builds, findings, mark without a logo, escaping, wrong files."""
import copy, json, pathlib, re, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import report_site as r  # noqa: E402


def run(*a):
    x = subprocess.run([sys.executable, "-B", str(HERE / "report_site.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    return x.returncode, x.stdout + x.stderr


class Site(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.assertEqual(run("example", self.dir / "s")[0], 0)
        self.file = self.dir / "s" / "report.json"
        self.good = json.loads(self.file.read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self, change):
        d = copy.deepcopy(self.good)
        change(d)
        self.file.write_text(json.dumps(d), encoding="utf-8")
        return {x["code"] for x in r.findings(r.Report(self.file))}

    def test_example_has_no_finding(self):
        code, said = run("check", self.file)
        self.assertEqual(code, 0, said)

    def test_one_file_needs_nothing_else_and_has_its_frame(self):
        self.assertEqual(run("build", self.file, "--one-file", self.dir / "one.html")[0], 0)
        t = (self.dir / "one.html").read_text(encoding="utf-8")
        self.assertNotRegex(t, r'(?:src|href)="(?:media/|https?:)')
        for x in ('id="bar"', 'id="side"', 'id="foot"', 'data-lang="1"', "Mai Keller", "2026-03-02", 'class="logo"'):
            self.assertIn(x, t)

    def test_every_marked_text_has_its_words_in_every_language(self):
        run("build", self.file, "--one-file", self.dir / "one.html")
        t = (self.dir / "one.html").read_text(encoding="utf-8")
        words = json.loads(re.search(r'id="data">(.*?)</script>', t, re.S).group(1))["words"]
        for lang, w in words.items():
            self.assertLess(max(map(int, re.findall(r'data-t="(\d+)"', t))), len(w), lang)

    def test_folder_holds_what_the_page_names(self):
        self.assertEqual(run("build", self.file, "--out", self.dir / "o")[0], 0)
        t = (self.dir / "o" / "index.html").read_text(encoding="utf-8")
        for f in set(re.findall(r'src="(media/[^"]+)"', t)):
            self.assertTrue((self.dir / "o" / f).is_file(), f)

    def test_findings(self):
        first = lambda d: d["sections"][1]["blocks"][0]
        self.assertIn("RPT-01", self.codes(lambda d: d.pop("purpose")))
        self.assertIn("RPT-02", self.codes(lambda d: d.pop("version")))
        self.assertIn("RPT-03", self.codes(lambda d: d["sections"].append(d["sections"][0])))
        self.assertIn("RPT-04", self.codes(lambda d: d["sections"][0].update(blocks=[{"kind": "text", "text": "x"}])))
        self.assertIn("RPT-05", self.codes(lambda d: [s.update(appendix=False, blocks=d["sections"][-1]["blocks"]) for s in d["sections"][3:]]))
        self.assertIn("RPT-06", self.codes(lambda d: first(d)["before"].update(file="nowhere.png")))
        self.assertIn("RPT-07", self.codes(lambda d: d["sections"][0].update(title={"en": "only English"})))
        self.assertIn("RPT-08", self.codes(lambda d: d["sections"][0]["blocks"].append({"kind": "bars", "items": [{"label": "a", "value": 1}]})))
        self.assertIn("RPT-09", self.codes(lambda d: first(d)["after"].update(caption="All stops are open (findings 6, 10, 15)")))

    def test_without_a_logo_the_initials_of_the_author(self):
        self.assertEqual(r.initials("Mai Keller (invented)"), "MK")
        self.assertEqual(r.initials("Ünal"), "Ü")
        (self.dir / "s" / "brand.json").unlink()
        run("build", self.file, "--one-file", self.dir / "one.html")
        self.assertIn('aria-label="MK"', (self.dir / "one.html").read_text(encoding="utf-8"))

    def test_text_is_never_code(self):
        self.good["sections"][0]["title"] = {"en": "</script><img src=x onerror=alert(1)>", "fr": "x"}
        self.file.write_text(json.dumps(self.good), encoding="utf-8")
        run("build", self.file, "--one-file", self.dir / "one.html")
        self.assertNotIn("<img src=x", (self.dir / "one.html").read_text(encoding="utf-8"))

    def test_wrong_files_are_said_and_not_a_crash(self):
        for bad in ("{", "{}", '{"title": "a", "sections": [{"id": "A b", "title": "x"}]}', '{"title": "a", "sections": [{"id": "a", "title": "x", "blocks": [{"kind": "pie"}]}]}', '{"title": "a", "sections": [{"id": "a", "title": "x", "blocks": [{"kind": "compare"}]}]}'):
            self.file.write_text(bad, encoding="utf-8")
            code, said = run("check", self.file)
            self.assertEqual(code, 2, bad)
            self.assertNotIn("Traceback", said)


if __name__ == "__main__":
    x = unittest.main(exit=False).result
    print("ALL PASSED" if x.wasSuccessful() else "FAILED")
    sys.exit(0 if x.wasSuccessful() else 1)
