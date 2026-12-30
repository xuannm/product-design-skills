"""Tests of flows.py: example, places of branches, findings, wrong files, parts."""
import copy, json, pathlib, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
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

    def test_branches_stand_near_their_step_and_never_on_each_other(self):
        c = {"branches": [{"id": "A1", "from": 1, "screens": [0]}, {"id": "E1", "from": 3, "screens": [0]}, {"id": "E2", "from": 3, "screens": [0, 0]}]}
        self.assertEqual(flows.place(c, 6), [])
        self.assertEqual([e["col"] for e in c["branches"]], [0, 2, 3])
        c["branches"].append({"id": "E3", "from": 1, "screens": [0, 0, 0]})
        self.assertEqual(flows.place(c, 6), ["E2"])

    def test_a_long_flow_is_reported(self):
        self.assertIn("FLW-01", codes(changed(lambda d: d["cases"][0].update(main=[{"screen": "find", "tap": "Room Oak", "does": "goes on"}] * 6 + [{"screen": "done"}]))))

    def test_the_same_steps_in_two_use_cases_are_a_shared_part(self):
        self.assertIn("FLW-01", codes(changed(lambda d: d["cases"][1].update(main=copy.deepcopy(d["cases"][0]["main"])))))

    def test_findings(self):
        def first(**k):
            return codes(changed(lambda d: d["cases"][0].update(k)))
        self.assertIn("FLW-03", first(result=""))
        self.assertIn("FLW-05", first(branches=[]))
        self.assertNotIn("FLW-05", first(branches=[], no_error="nothing is sent"))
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
        self.assertEqual([x[0] for j in jobs for x in j.get("uses", [])], [c["id"] for c in d["cases"]])
        self.assertEqual([i for j in jobs if j.get("screens") for i in range(*j["screens"])], list(range(len(d["screens"]))))
        self.assertEqual([bool(j.get("first")) for j in jobs], [True] + [False] * (len(jobs) - 1))
        self.assertEqual([bool(j.get("overview")) for j in jobs], [False] * (len(jobs) - 1) + [True])

    def test_boards_do_not_lie_on_each_other(self):
        d, at = flows.ready(flows.valid(copy.deepcopy(GOOD))), {}
        for t in flows.parts(flows.valid(copy.deepcopy(GOOD))):
            at.update(dict(job(t).get("uses", [])))
        for a, b in zip(d["cases"], d["cases"][1:]):
            self.assertGreaterEqual(at[b["id"]] - at[a["id"]], a["height"] + 240)

    def test_frames_that_exist_are_used(self):
        d = flows.valid(changed(lambda d: d["screens"].update(find={"name": "Find a room", "node": "12:34"})))
        self.assertIn('"node":"12:34"', "".join(flows.parts(d)))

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
