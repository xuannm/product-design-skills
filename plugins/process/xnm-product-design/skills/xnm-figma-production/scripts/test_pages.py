"""Tests of pages.py: example, division, findings, wrong files, parts."""
import copy, json, pathlib, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pages  # noqa: E402

GOOD = json.loads((HERE / "example-pages.json").read_text(encoding="utf-8"))


def codes(d):
    return {x["code"] for x in pages.check(pages.divide(pages.valid(copy.deepcopy(d))))}


def doc(*p, **k):
    return dict({"name": "T", "format": "slide", "pages": list(p)}, **k)


class Pages(unittest.TestCase):
    def test_example_is_good_and_shows_most_kinds(self):
        self.assertEqual(codes(GOOD), set())
        self.assertGreaterEqual(len({p["kind"] for p in GOOD["pages"]}), 12)

    def test_long_lists_are_divided_evenly_and_nothing_is_lost(self):
        rows = [[str(i), "x"] for i in range(13)]
        d = pages.divide(pages.valid(doc({"kind": "table", "title": "Who", "head": ["a", "b"], "rows": rows})))
        self.assertEqual([len(p["rows"]) for p in d["pages"]], [5, 4, 4])
        self.assertEqual([r for p in d["pages"] for r in p["rows"]], rows)
        self.assertTrue(d["pages"][0]["title"].endswith("(1/3)"))

    def test_findings(self):
        bars = {"kind": "bars", "title": "Why", "items": [{"label": "a", "value": 1}]}
        self.assertIn("PAG-05", codes(doc(bars)))
        self.assertNotIn("PAG-05", codes(doc(dict(bars, source="s"))))
        self.assertIn("PAG-02", codes(doc(dict(bars, source="s", title="w " * 17))))
        self.assertIn("PAG-03", codes(doc({"kind": "statement", "title": "t", "text": "w " * 90})))
        table = {"kind": "table", "title": "t", "head": ["a"], "rows": [["x"]]}
        self.assertIn("PAG-04", codes(doc(table, table, table)))
        self.assertIn("PAG-05", codes(doc({"kind": "journey", "title": "t", "phases": [{"name": "a", "feels": 1}]})))

    def test_parts_below_each_other(self):
        bars = {"kind": "bars", "title": "Why", "items": [{"label": "a", "value": 1}], "source": "s"}
        page = dict({"kind": "statement", "title": "t", "text": "x"}, also=[bars])
        self.assertEqual(codes(doc(page, format="a4")), set())
        for bad in (doc(page), doc(dict(page, also=[{"kind": "cover", "title": "t"}]), format="a4"), doc(dict(page, also=[bars] * 3), format="a4")):
            with self.assertRaises(pages.Wrong):
                pages.valid(bad)

    def test_review_shows_before_and_after(self):
        pair = {"kind": "compare", "title": "The skip is found", "before": {"caption": "last line"}, "after": {"caption": "beside the date"}, "points": ["one press"], "role": "finding"}
        table = {"kind": "table", "title": "All", "head": ["a"], "rows": [["x"]], "label": "Appendix"}
        self.assertEqual(codes(doc(pair, table, about="review", format="report")), set())
        self.assertIn("PAG-04", codes(doc(table, pair, about="review", format="report")))
        self.assertIn("PAG-08", codes(doc({"kind": "statement", "title": "t", "text": "x"}, about="review", format="report")))
        self.assertIn("PAG-10", codes(doc(dict(pair, points=["All are open (findings 6, 10, 15)"]), format="report")))
        for bad in (dict(pair, after={}), dict(pair, before={"caption": "c", "marks": [{"x": 2, "y": 0, "w": 1, "h": 1}]})):
            with self.assertRaises(pages.Wrong):
                pages.valid(doc(bad))

    def test_report_has_small_letters_and_room(self):
        words = {"kind": "statement", "title": "t", "text": "w " * 150}
        self.assertIn("PAG-03", codes(doc(words)))
        self.assertNotIn("PAG-03", codes(doc(words, format="report")))
        self.assertEqual(pages.valid({"name": "T", "pages": [words]})["format"], "report")

    def test_report_page_grows_and_slides_are_divided(self):
        table = {"kind": "table", "title": "All", "head": ["a", "b"], "rows": [["w " * 8, "x"] for _ in range(30)]}
        self.assertEqual(len(pages.divide(pages.valid(doc(table, format="report")))["pages"]), 1)
        self.assertEqual(len(pages.divide(pages.valid(doc(table)))["pages"]), 5)
        self.assertNotIn("PAG-03", codes(doc(table, format="report")))

    def test_kind_of_page_and_change_of_layout(self):
        text = {"kind": "statement", "title": "t", "text": "x"}
        self.assertIn("PAG-11", codes(doc(text, about="review", format="report")))
        self.assertNotIn("PAG-11", codes(doc(dict(text, role="limit"), about="review", format="report")))
        self.assertIn("PAG-12", codes(doc(text, text, text)))
        self.assertNotIn("PAG-12", codes(doc(text, text)))
        with self.assertRaises(pages.Wrong):
            pages.valid(doc(dict(text, role="other")))

    def test_wrong_files(self):
        for bad in ({}, doc(), doc({"kind": "pie", "title": "t"}), doc({"kind": "bars", "title": "t"}), doc({"kind": "line", "title": "t", "x": ["a", "b"], "series": [{"name": "n", "values": [1]}]}),
                    doc({"kind": "bars", "title": "t", "items": [{"label": "a", "value": 0}]}), dict(doc({"kind": "cover", "title": "t"}), format="a5")):
            with self.assertRaises(pages.Wrong):
                pages.valid(bad)

    def test_every_page_is_in_one_part_and_no_part_is_too_large(self):
        d = pages.valid(copy.deepcopy(GOOD))
        d["pages"] = d["pages"] * 4
        made, firsts = pages.parts(d), []
        for text in made:
            self.assertLessEqual(len(text), pages.SIZE)
            self.assertNotIn("/*DECK*/", text)
            firsts.append(int(text.split("FROM = ")[1].split(";")[0]))
        self.assertEqual(firsts[0], 0)
        self.assertGreater(len(made), 1)
        self.assertEqual(firsts, sorted(set(firsts)))

    def test_every_kind_can_be_built(self):
        code = (HERE / "figma_pages.js").read_text(encoding="utf-8")
        for k in pages.NEEDS:
            self.assertTrue("\n  %s(b, h, s)" % k in code or k == "cover", k)

    def test_author_and_department_reach_the_foot(self):
        d = copy.deepcopy(GOOD); d["author"], d["department"] = "<Name>", "<Department>"
        self.assertIn('"<Department>"', pages.parts(d)[0])
        code = (HERE / "figma_pages.js").read_text(encoding="utf-8")
        self.assertIn("T(foot, D.author", code)
        self.assertIn("T(foot, D.department", code)
        self.assertIn("D.classification || '<Company> Confidential'", code)

    def test_weights_and_only_the_cover_is_filled(self):
        code = (HERE / "figma_pages.js").read_text(encoding="utf-8")
        self.assertIn("B = pick('Medium'", code)
        self.assertIn("k === 'cover' ? {family: TF, style: TM}", code)
        self.assertEqual(code.count("f.fills = [C('primary')]"), 1)

    def test_call(self):
        with tempfile.TemporaryDirectory() as t:
            f, run = pathlib.Path(t) / "s.json", lambda *a: subprocess.run([sys.executable, str(HERE / "pages.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(run("example", f).returncode, 0)
            self.assertEqual(run("example", f).returncode, 2)
            self.assertEqual(run("build", f, "--out", pathlib.Path(t) / "p").returncode, 0)
            self.assertTrue((pathlib.Path(t) / "p" / "1.js").exists())
            f.write_text("{", encoding="utf-8")
            self.assertEqual(run("check", f).returncode, 2)


if __name__ == "__main__":
    done = unittest.main(exit=False, verbosity=0).result
    print("%d tests: %s" % (done.testsRun, "ALL PASSED" if done.wasSuccessful() else "FAILURES"))
    sys.exit(0 if done.wasSuccessful() else 1)
