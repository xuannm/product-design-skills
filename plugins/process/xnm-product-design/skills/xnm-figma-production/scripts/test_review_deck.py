"""Tests of review_deck.py. Run: python test_review_deck.py"""
import copy, json, pathlib, re, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import review_deck as r  # noqa: E402

GOOD = json.loads((HERE / "example-review-deck.json").read_text(encoding="utf-8"))
JS = (HERE / "review_deck.js").read_text(encoding="utf-8")


def codes(d):
    return {x["code"] for x in r.check(r.valid(d))}


class Deck(unittest.TestCase):
    def setUp(self):
        self.d = copy.deepcopy(GOOD)
        self.p = {p["kind"]: p for p in self.d["pages"]}

    def test_example_is_good_and_shows_every_kind(self):
        self.assertEqual(codes(GOOD), set())
        self.assertEqual(set(self.p), set(r.NEEDS))

    def test_every_kind_is_built(self):
        for k in r.NEEDS:
            self.assertRegex(JS, r"\n  (?:async )?%s\(s\) \{" % k)
        for k in r.SIDES + r.SKETCHES:
            self.assertRegex(JS, r"\n  (?:async )?%s\(q, x, y, w" % k)

    def test_faults_are_found(self):
        for change, code in ((lambda: self.d["pages"].pop(0), "DECK-01"), (lambda: self.d["pages"].remove(self.p["limits"]), "DECK-02"), (lambda: self.p["table"].update(title="x" * 80), "DECK-03"),
                             (lambda: self.p["overview"].update(pins=self.p["overview"]["pins"] * 2), "DECK-04"), (lambda: self.p["table"].update(title="The menu (findings 3, 4)"), "DECK-05"),
                             (lambda: self.p["conclusion"].update(note="word " * 50), "DECK-06"), (lambda: self.p["conclusion"].update(note="Repaired in week 3"), "DECK-07"),
                             (lambda: self.p["questions"]["groups"][0]["rows"][0].__setitem__(1, ""), "DECK-08"), (lambda: self.p["overview"]["screen"].pop("node"), "DECK-09"),
                             (lambda: self.d["pages"].insert(3, copy.deepcopy(self.p["overview"])), "DECK-10"),
                             (lambda: self.p["table"].pop("links"), "DECK-11"), (lambda: self.p["contrast"]["rows"][0].update(a="Says this"), "DECK-11"), (lambda: self.p["list"]["table"]["rows"][0].__setitem__(3, "the loans page"), "DECK-11"),
                             (lambda: self.p["list"]["table"]["rows"][0].__setitem__(2, "Frame 6836:11809"), "DECK-05"),
                             (lambda: self.p["table"].pop("level"), "DECK-12"), (lambda: self.p["priority"]["items"][0].update(column=4), "DECK-13"), (lambda: self.p["charts"]["items"][0].pop("source"), "DECK-14"), (lambda: self.p["beforeafter"]["after"].pop("node"), "DECK-09")):
            self.setUp()
            change()
            self.assertIn(code, codes(self.d))

    def test_a_time_of_day_is_no_code(self):
        self.p["conclusion"]["note"] = "The dark look begins at 19:00."
        self.assertEqual(codes(self.d), set())

    def test_wrong_files(self):
        for bad in ({}, {"name": "x", "pages": []}, {"name": "x", "pages": [{"kind": "poster"}]}, {"name": "x", "pages": [{"kind": "cover"}]}):
            self.assertRaises(r.Wrong, r.valid, bad)
        for change in (lambda: self.p["charts"]["items"][0].update(chart="pie"), lambda: self.p["charts"]["items"][0]["items"][0]["values"].pop(), lambda: self.d.update(device="watch")):
            self.setUp()
            change()
            self.assertRaises(r.Wrong, r.valid, self.d)
        self.setUp()
        self.p["table"]["table"]["rows"][0].pop()
        self.assertRaises(r.Wrong, r.valid, self.d)

    def test_long_decks_are_divided_and_no_page_is_lost(self):
        self.d["pages"] = self.d["pages"] * 6
        made = r.parts(self.d)
        self.assertGreater(len(made), 1)
        self.assertTrue(all(len(m) <= r.SIZE and "/*DECK*/" not in m for m in made))
        self.assertEqual(sum(m.count('"kind":"cover"') for m in made), 6)

    def test_a_part_carries_charts_only_when_it_has_some(self):
        self.d["pages"] = [p for p in self.d["pages"] if p["kind"] != "charts"]
        self.assertTrue(all("const CHART = {};" in m for m in r.parts(self.d)))
        self.d["pages"] = [self.p["cover"], self.p["charts"]]
        self.assertIn("heat(q, x, y, w, h)", r.parts(self.d)[0])

    def test_look(self):
        for k in r.CHARTS:
            self.assertRegex(JS, r"\n  %s\(q, x, y, w, h\) \{" % k)
        self.assertEqual(len(set(re.findall(r"\['(\w+)', '\w+', '<", JS))), 3)           # three levels, three colours, three shapes
        self.assertIn("i % 2 || (tb.bad || []).length ? 'paper'", JS)           # no stripes where a colour already has a meaning
        self.assertIn("!i ? 'head'", JS)
        self.assertEqual(JS.count("f.fills = S('main')"), 1)                    # only the cover is filled with the main colour
        self.assertIn("'<Company> Confidential'", JS)
        self.assertIn("signOf(q, q.tone", JS)                                   # good and bad are told apart by a sign too, not by colour alone
        self.assertIn("{signs: false}", JS)                                     # a level of a finding is no good or bad

    def test_call(self):
        with tempfile.TemporaryDirectory() as t:
            f, run = pathlib.Path(t) / "d.json", lambda *a: subprocess.run([sys.executable, str(HERE / "review_deck.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8").returncode
            self.assertEqual([run("example", f), run("example", f), run("check", f), run("build", f, "--out", pathlib.Path(t) / "p")], [0, 2, 0, 0])
            self.assertTrue((pathlib.Path(t) / "p" / "1.js").exists())
            f.write_text("{", encoding="utf-8")
            self.assertEqual(run("check", f), 2)


if __name__ == "__main__":
    done = unittest.main(exit=False, verbosity=0).result
    print("%d tests: %s" % (done.testsRun, "ALL PASSED" if done.wasSuccessful() else "FAILURES"))
    sys.exit(0 if done.wasSuccessful() else 1)
