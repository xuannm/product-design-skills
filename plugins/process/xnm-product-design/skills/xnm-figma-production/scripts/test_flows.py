"""Tests of flows.py and flow_specs.py: example, pages, findings, wrong files, parts, history, tests, trace, hand-over, changes."""
import copy, json, pathlib, subprocess, sys, tempfile, unittest, zipfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flow_specs  # noqa: E402
import flows  # noqa: E402

GOOD = json.loads((HERE / "example-flows.json").read_text(encoding="utf-8"))


def changed(change):
    d = copy.deepcopy(GOOD)
    change(d)
    return d


def codes(d):
    return {x["code"] for x in flows.check(flows.valid(copy.deepcopy(d)))}


def job(text):
    return json.loads(text.split("JOB = ")[1].split(", W = D.words")[0])


class Flows(unittest.TestCase):
    def test_example_is_good_and_shows_every_form(self):
        self.assertEqual(codes(GOOD), set())
        self.assertTrue(any(c.get("lanes") for c in GOOD["cases"]) and any(c.get("shared") for c in GOOD["cases"]) and any(c.get("states") for c in GOOD["cases"]))

    def test_one_page_for_each_use_case(self):
        d = flows.ready(flows.valid(copy.deepcopy(GOOD)))
        self.assertEqual([p["no"] for p in d["pages"]], list(range(1, d["total"] + 1)))
        self.assertEqual([p.get("id") for p in d["pages"]], [None] * 3 + [c["id"] for c in GOOD["cases"]])
        self.assertEqual({b["kind"] for p in d["pages"] for b in p.get("blocks", [])}, set(flows.KINDS))
        for name, title, no, _ in d["pages"][0]["list"]:
            self.assertEqual((d["pages"][no - 1].get("id", ""), d["pages"][no - 1]["name"]), (name, " ".join(x for x in (name, title) if x)))
        for c, p in zip(d["cases"], d["pages"][3:]):
            shown = [e["id"] for b in p["blocks"] for e in b.get("groups", [])] or [r[0] for r in p["blocks"][-1]["tables"][0]["rows"]]
            self.assertEqual(shown, [e["id"] for e in c["branches"]])

    def test_a_table_fits_the_width(self):
        d = flows.ready(flows.valid(copy.deepcopy(GOOD)), flows.valid(copy.deepcopy(GOOD)))
        for t in (t for p in d["pages"] for b in p.get("blocks", []) for t in b.get("tables", [])):
            self.assertGreaterEqual(flows.WIDTH - sum(t["ws"]) - 32 * (len(t["ws"]) - 1), 110, t["head"])
            self.assertTrue(all(len(r) == len(t["head"]) == len(t["ws"]) for r in t["rows"]))

    def test_a_long_path_goes_on_with_its_last_screen(self):
        self.assertEqual(flows.runs(5, 5), [(0, 5)])
        self.assertEqual(flows.runs(6, 5), [(0, 5), (4, 6)])
        d = flows.ready(flows.valid(changed(lambda d: d["cases"][0].update(main=[{"screen": "find", "tap": "Room Oak", "does": "goes on"}] * 5 + [{"screen": "done"}]))))
        self.assertEqual([[m["no"] for m in b["steps"]] for b in d["pages"][3]["blocks"] if b["kind"] == "path"], [["1", "2", "3", "4", "5"], ["5", "6"]])

    def test_a_long_flow_is_reported(self):
        self.assertIn("FLW-01", codes(changed(lambda d: d["cases"][0].update(main=[{"screen": "find", "tap": "Room Oak", "does": "goes on"}] * 6 + [{"screen": "done"}]))))

    def test_the_same_steps_in_two_use_cases_are_a_shared_part(self):
        self.assertIn("FLW-01", codes(changed(lambda d: d["cases"][1].update(main=copy.deepcopy(d["cases"][0]["main"])))))

    def test_findings(self):
        def first(**k):
            return codes(changed(lambda d: d["cases"][0].update(k)))
        self.assertIn("FLW-03", first(result=""))
        self.assertIn("FLW-05", first(branches=[], accept=[], rules=[]))
        self.assertNotIn("FLW-05", first(branches=[], accept=[], rules=[], no_error="nothing is sent"))
        self.assertIn("FLW-07", first(notes=["x"] * 6))
        self.assertIn("FLW-07", first(status="Ready for dev", states=[]))
        self.assertIn("FLW-06", codes(changed(lambda d: d["cases"][0]["main"][0].pop("tap"))))
        self.assertIn("FLW-06", codes(changed(lambda d: d["cases"][0]["main"][0].update(does="a b c d e f g"))))
        self.assertIn("FLW-04", codes(changed(lambda d: d["cases"][0]["branches"][0].update(screens=[{"screen": "none", "tap": "x", "does": "y"}] * 4))))
        self.assertIn("FLW-02", codes(changed(lambda d: d["cases"].extend(dict(copy.deepcopy(d["cases"][1]), id="UC-%d" % i) for i in range(10, 22)))))

    def test_wrong_files(self):
        for change in (lambda d: d.pop("goal"), lambda d: d["cases"][0]["main"][0].update(screen="nowhere"), lambda d: d["cases"][0]["branches"][0].update(to="9"), lambda d: d["cases"][0]["branches"][0].update(kind="other"),
                       lambda d: d["cases"][1].update(id="UC-01"), lambda d: d["screens"]["find"].update(node="1:2"), lambda d: d["cases"][2]["moments"][0].update(lane="Watch"), lambda d: d["cases"][0].update(leads=["UC-99"]), lambda d: d["cases"][0].update(states=[["a", "b"]])):
            with self.assertRaises(flows.Wrong):
                flows.valid(changed(change))

    def test_everything_is_in_exactly_one_part(self):
        d = changed(lambda d: d["cases"].extend(dict(copy.deepcopy(d["cases"][0]), id="UC-%d" % i, notes=["n" * 1500] * 4) for i in range(10, 16)))
        made = flows.parts(flows.valid(d))
        jobs = [job(t) for t in made]
        self.assertGreater(len(made), 1)
        self.assertTrue(all(len(t) <= flows.SIZE and "/*DECK*/" not in t for t in made))
        self.assertEqual([i for j in jobs if j.get("pages") for i in range(*j["pages"])], list(range(flows.ready(d)["total"])))
        self.assertEqual([i for j in jobs if j.get("screens") for i in range(*j["screens"])], list(range(len(d["screens"]))))
        self.assertEqual([bool(j.get("first")) for j in jobs], [True] + [False] * (len(jobs) - 1))
        self.assertEqual([bool(j.get("last")) for j in jobs], [False] * (len(jobs) - 1) + [True])

    def test_frames_that_exist_are_used(self):
        d = flows.valid(changed(lambda d: d["screens"].update(find={"name": "Find a room", "node": "12:34"})))
        self.assertIn('"node":"12:34"', "".join(flows.parts(d)))

    def test_a_specification_is_checked(self):
        case = lambda **k: codes(changed(lambda d: d["cases"][0].update(k)))
        self.assertIn("FLW-09", case(accept=GOOD["cases"][0]["accept"][:1]))
        self.assertIn("FLW-08", codes(changed(lambda d: d["rules"][0].pop("source"))))
        self.assertIn("FLW-08", codes(changed(lambda d: d["rules"].append({"id": "BR-99", "rule": "Used nowhere", "source": "x"}))))
        for change in (lambda d: d["cases"][0]["rules"][0].update(id="BR-77"), lambda d: d["cases"][0]["accept"][0].update(proves=["E9"]), lambda d: d["screens"]["time"].update(id="SR-01")):
            with self.assertRaises(flows.Wrong):
                flows.valid(changed(change))

    def test_every_criterion_and_field_is_a_test(self):
        d = flows.valid(copy.deepcopy(GOOD))
        made = {t["id"]: t for t in flow_specs.tests(d)}
        self.assertEqual(len(made), sum(len(c["accept"]) + len(c["data"]) for c in d["cases"]))
        self.assertEqual(made["TC-UC-01-03"]["steps"], ["Find a room (SR-01): chooses a room", "Books 10:30"])
        self.assertEqual(made["TC-UC-01-03"]["rules"], ["BR-01"])

    def test_trace(self):
        d = flows.valid(copy.deepcopy(GOOD))
        self.assertEqual(flow_specs.touched(d, "BR-06"), {"tests": ["TC-UC-03-03"], "screens": [], "cases": ["UC-03"], "places": ["UC-03 A1"]})
        self.assertIn("TC-UC-01-01", flow_specs.touched(d, "SR-01")["tests"])

    def test_handover(self):
        look = lambda change: {x["code"] for x in flow_specs.handover(flows.valid(changed(change)))[0]}
        done = lambda d: (d["open"][0].update(answer="No"), [r.pop("proposed", 0) for r in d["rules"]], [s.pop("ui") and s.update(node="1:2", buttons=[]) for s in d["screens"].values()])
        self.assertEqual(look(lambda d: None), {"FLW-12", "FLW-13", "FLW-14"})
        self.assertNotIn("FLW-14", look(lambda d: d.update(history=[{"version": d["version"], "what": "First version"}])))
        self.assertIn("FLW-11", look(lambda d: d["screens"]["done"].pop("exits")))
        self.assertNotIn("FLW-13", look(done))
        self.assertEqual(len(flow_specs.handover(flows.valid(changed(lambda d: d["screens"].update(find={"name": "Find", "node": "1:2"}))))[1]), 1)

    def test_changes_are_found_and_marked(self):
        old, new = flows.valid(copy.deepcopy(GOOD)), flows.valid(changed(lambda d: (d["rules"][5].update(rule="After 20 minutes without anyone the room is free again."), d["cases"][0]["data"].pop(), d["cases"][1]["accept"].append({"id": "AC-04", "given": "a", "when": "b", "then": "c", "proves": ["main"]}))))
        self.assertEqual(flow_specs.changes(old, old), [])
        found = {x["id"]: x for x in flow_specs.changes(old, new)}
        self.assertEqual({k: x["tag"] for k, x in found.items()}, {"BR-06": "changed", "UC-02 AC-04": "new", "UC-01 People": "removed"})
        self.assertEqual((found["BR-06"]["tests"], bool(found["BR-06"]["why"]), found["UC-02 AC-04"]["why"]), (["TC-UC-03-03"], True, ""))
        d = flows.ready(new, old)
        self.assertEqual([p.get("tag") for p in d["pages"][3:]], ["changed", "changed", None, None])
        self.assertTrue(any(new["words"]["no_reason"] in r for r in d["pages"][1]["blocks"][1]["tables"][0]["rows"]))

    def test_the_history_writes_itself(self):
        with tempfile.TemporaryDirectory() as t:
            f = pathlib.Path(t) / "s.json"
            def build(change=lambda d: None):
                d = json.loads(f.read_text(encoding="utf-8")) if f.exists() else copy.deepcopy(GOOD)
                change(d)
                f.write_text(json.dumps(d), encoding="utf-8")
                old, note = flow_specs.record(f)
                return old, note, json.loads(f.read_text(encoding="utf-8"))["history"]
            old, _, rows = build()
            self.assertEqual((old, [r["version"] for r in rows]), (None, ["Version 0.1"]))
            old, _, rows = build(lambda d: (d.update(version="Version 0.2"), d["rules"][5].update(rule="After 20 minutes the room is free again.")))
            self.assertEqual((old["version"], [r["version"] for r in rows]), ("Version 0.1", ["Version 0.1", "Version 0.2"]))
            self.assertIn("BR-06: After 20 minutes", rows[1]["what"])
            self.assertEqual(rows[1]["tests"], ["TC-UC-03-03"])
            self.assertEqual(build()[2], rows)                                                    # building again adds no row
            def own(d):
                d["history"][1].update(what="In my words")
                d["history"][1].pop("auto")
            self.assertEqual(build(own)[2][1]["what"], "In my words")
            with self.assertRaises(flows.Wrong):
                build(lambda d: d.pop("version"))

    def test_workbook(self):
        with tempfile.TemporaryDirectory() as t:
            f, x, run = pathlib.Path(t) / "s.json", pathlib.Path(t) / "t.xlsx", lambda *a: subprocess.run([sys.executable, str(HERE / "flow_specs.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
            f.write_text(json.dumps(changed(lambda d: d["cases"][0]["accept"][0].update(given="=1+1 & <b>"))), encoding="utf-8")
            self.assertEqual(run("tests", f, "--out", x, "--since", HERE / "example-flows.json").returncode, 0)
            with zipfile.ZipFile(x) as z:
                first = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
                self.assertEqual(sum(n.startswith("xl/worksheets/") for n in z.namelist()), 6)
            self.assertIn("=1+1 &amp; &lt;b&gt;", first)
            self.assertNotIn("<f>", first)
            self.assertEqual((run("trace", f, "BR-01").returncode, run("trace", f, "BR-99").returncode, run("handover", f).returncode, run("compare", f, f).returncode, run("compare", f).returncode), (0, 2, 1, 0, 2))

    def test_wide_displays_stay_whole(self):
        def wide(d):
            c = next(c for c in d["cases"] if c.get("lanes"))
            for x in c["lanes"]:
                if not x.get("words"):
                    x.update(w=1920, h=720)
        d = flows.ready(flows.valid(changed(wide)))
        rows = [b for p in d["pages"] for b in p.get("blocks", []) if b["kind"] == "lanes"]
        self.assertTrue(rows and all(b["cols"] == 2 and len(b["moments"]) <= 2 for b in rows))
        self.assertEqual([m["no"] for b in rows for m in b["moments"]], [str(i + 1) for i in range(sum(len(b["moments"]) for b in rows))])
        key = next(k for k, s in GOOD["screens"].items() if s.get("ui"))
        with self.assertRaises(flows.Wrong):
            flows.valid(changed(lambda d: d["screens"][key].update(ui=[{"k": "card", "items": [{"k": "head", "t": "Stop?"}]}])))

    def test_call(self):
        with tempfile.TemporaryDirectory() as t:
            f, run = pathlib.Path(t) / "s.json", lambda *a: subprocess.run([sys.executable, str(HERE / "flows.py"), *map(str, a)], capture_output=True, text=True, encoding="utf-8")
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
