"""Tests of presentation_site.py: example, both builds, findings, brand, escaping, wrong files."""
import copy, json, pathlib, re, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import presentation_site as p  # noqa: E402


def run(*a):
    r = subprocess.run([sys.executable, "-B", str(HERE / "presentation_site.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    return r.returncode, r.stdout + r.stderr


class Site(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.assertEqual(run("example", self.dir / "s")[0], 0)
        self.file = self.dir / "s" / "site.json"
        self.good = json.loads(self.file.read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self, change=None, brand=None):
        d = copy.deepcopy(self.good)
        if change:
            change(d)
        self.file.write_text(json.dumps(d), encoding="utf-8")
        if brand:
            f = self.dir / "s" / "brand.json"
            f.write_text(json.dumps(dict(json.loads(f.read_text(encoding="utf-8")), **brand)), encoding="utf-8")
        return {str(x[0]) if isinstance(x, (tuple, list)) else x["code"] for x in p.findings(p.Site(self.file))}

    def test_example_has_no_finding(self):
        self.assertEqual(run("check", self.file)[0], 0)

    def test_folder_holds_what_the_page_names(self):
        self.assertEqual(run("build", self.file, "--out", self.dir / "o")[0], 0)
        t = (self.dir / "o" / "index.html").read_text(encoding="utf-8")
        for u in self.good["use_cases"]:
            self.assertIn('id="%s"' % u["id"].lower(), t)
        for f in set(re.findall(r'(?:src|href)="((?:media|prototypes)/[^"#]+)"', t)):
            self.assertTrue((self.dir / "o" / f).is_file(), f)
        self.assertTrue(list((self.dir / "o" / "prototypes").iterdir()))

    def test_one_file_needs_nothing_else(self):
        self.assertEqual(run("build", self.file, "--one-file", self.dir / "one.html")[0], 0)
        t = (self.dir / "one.html").read_text(encoding="utf-8")
        self.assertNotRegex(t, r'(?:src|href)="(?:media|prototypes)/')
        self.assertNotRegex(t, r'(?:src|href)="https?:')

    def test_findings(self):
        def first(k, v):
            return lambda d: d["use_cases"][0].__setitem__(k, v)
        self.assertIn("WEB-01", self.codes(lambda d: d["use_cases"].append(d["use_cases"][0])))
        self.assertIn("WEB-02", self.codes(first("trigger", "")))
        self.assertIn("WEB-03", self.codes(first("otherwise", [])))
        self.assertIn("WEB-04", self.codes(first("decisions", [{"choice": "x"}])))
        self.assertIn("WEB-05", self.codes(first("basis", "sure")))
        self.assertIn("WEB-05", self.codes(first("goal", {"en": "only English"})))
        self.assertIn("WEB-06", self.codes(first("flow", [{"by": "person", "text": "a", "go": "nowhere-at-all"}, {"by": "system", "text": "b"}])))
        self.assertIn("WEB-07", self.codes(first("video", {"file": "a.mp4"})))
        self.assertIn("WEB-09", self.codes(lambda d: d.pop("author")))

    def test_network_in_a_prototype_is_found(self):
        f = self.dir / "s" / "prototype.html"
        f.write_text(f.read_text(encoding="utf-8") + '<script src="https://example.com/a.js"></script>', encoding="utf-8")
        self.assertIn("WEB-08", self.codes())

    def test_brand_is_a_file_of_its_own(self):
        self.assertIn("WEB-10", self.codes(brand={"colours": {"accent": "#ffff66"}}))
        other = self.dir / "other.json"
        other.write_text(json.dumps({"name": "Lumen <b>", "copyright": "(c) Lumen", "colours": {"accent": "#7a1f5c"}}), encoding="utf-8")
        run("build", self.file, "--brand", other, "--out", self.dir / "o")
        t = (self.dir / "o" / "index.html").read_text(encoding="utf-8")
        self.assertIn("#7a1f5c", t)
        self.assertIn("Lumen &lt;b&gt;", t)
        self.assertNotIn("© 2026 Greenbox", t)

    def test_text_is_never_code(self):
        d = copy.deepcopy(self.good)
        d["use_cases"][0]["name"] = {"en": "</script><img src=x onerror=alert(1)>", "fr": "x"}
        self.file.write_text(json.dumps(d), encoding="utf-8")
        run("build", self.file, "--out", self.dir / "o")
        self.assertNotIn("<img src=x", (self.dir / "o" / "index.html").read_text(encoding="utf-8"))

    def test_wrong_files_are_said_and_not_a_crash(self):
        self.file.write_text("{", encoding="utf-8")
        code, said = run("check", self.file)
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", said)


if __name__ == "__main__":
    r = unittest.main(exit=False).result
    print("ALL PASSED" if r.wasSuccessful() else "FAILED")
    sys.exit(0 if r.wasSuccessful() else 1)
