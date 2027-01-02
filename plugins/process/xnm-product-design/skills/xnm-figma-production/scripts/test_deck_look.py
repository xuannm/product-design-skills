"""Tests of deck_look.js (on a drawn stand-in for a Figma file, needs Node) and of figma_comments.py."""
import json, pathlib, shutil, subprocess, sys, tempfile, unittest

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
NODE = shutil.which("node")
# a page is {name, kids}; a layer is [type, name or words, x, y, width, height, filled]
STAND_IN = """
const fs = require('fs'), [code, data] = [fs.readFileSync(process.argv[2], 'utf8'), JSON.parse(fs.readFileSync(process.argv[3], 'utf8'))];
const all = {}, box = (x, y, width, height) => ({x, y, width, height}); let no = 0;
const layer = ([type, name, x, y, w, h, filled, kids]) => { const n = {id: '1:' + ++no, type, clipsContent: /clips/.test(name), name: type === 'TEXT' && data.names && data.names[name] || name, characters: name, visible: true, opacity: 1, width: w, height: h, fills: filled ? [{type: 'SOLID'}] : [], absoluteBoundingBox: box(x, y, w, h), absoluteRenderBounds: box(x, y, w, h)}; if (type !== 'TEXT') n.children = (kids || []).map(layer); (n.children || []).forEach(c => { c.parent = n; }); all[n.id] = n; return n; };
const page = {id: '0:1', type: 'PAGE', children: data.pages.map(p => layer(['FRAME', p.name, 0, 0, 1920, 1080, 1, p.kids]))}; all['0:1'] = page; page.children.forEach(c => { c.parent = page; });
const figma = {currentPage: page, getNodeByIdAsync: async i => all[i] || null, setCurrentPageAsync: async () => {}};
const run = new (Object.getPrototypeOf(async () => {}).constructor)('figma', code.replace(/\\/\\*LOOK\\*\\/\\{.*?\\};/, JSON.stringify(data.look) + ';'));
run(figma).then(r => console.log(JSON.stringify(r)));
"""


def look(kids, name="05 A page", names=None, **how):
    with tempfile.TemporaryDirectory() as t:
        js, data = pathlib.Path(t) / "run.js", pathlib.Path(t) / "data.json"
        js.write_text(STAND_IN, encoding="utf-8")
        data.write_text(json.dumps({"pages": [{"name": name, "kids": kids}], "names": names or {}, "look": dict({"page": "0:1", "ids": [], "skip": "^Screen", "template": False, "pins": []}, **how)}), encoding="utf-8")
        r = subprocess.run([NODE, str(js), str(HERE / "deck_look.js"), str(data)], capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stderr
        return json.loads(r.stdout)


GOOD = [["RECTANGLE", "Box", 72, 200, 600, 90, 1], ["TEXT", "In the box", 92, 220, 300, 28], ["TEXT", "Label", 72, 54, 90, 20], ["TEXT", "Flow › Loans", 210, 54, 160, 20], ["TEXT", "5", 1800, 1030, 20, 20]]


@unittest.skipUnless(NODE, "Node is not here")
class Look(unittest.TestCase):
    def codes(self, *more, **how):
        return [x["code"] for x in look(GOOD + list(more), **how)["found"]]

    def test_a_good_page(self):
        self.assertEqual(self.codes(names={"5": "Page number"}), [])

    def test_faults(self):
        for layer, code in ((["TEXT", "UI", 374, 54, 60, 20], "LOOK-01"), (["TEXT", "On top", 100, 230, 200, 28], "LOOK-01"), (["TEXT", "Too much for it", 420, 250, 200, 60], "LOOK-02"),
                            (["TEXT", "Gone", 1850, 600, 120, 28], "LOOK-03"), (["RECTANGLE", "Lid", 80, 210, 300, 60, 1], "LOOK-04"), (["TEXT", "<Name>", 72, 700, 90, 20], "LOOK-05")):
            self.assertEqual(self.codes(layer), [code], layer)
        self.assertEqual(self.codes(["TEXT", "<Name>", 72, 700, 90, 20], template=True), [])
        self.assertEqual(self.codes(names={"5": "Page number"}, name="06 A page"), ["LOOK-06"])

    def test_a_text_cut_by_its_group(self):
        kid = lambda y: [["TEXT", "Mainstream", 820, y, 120, 24]]
        self.assertEqual(self.codes(["FRAME", "Body clips", 800, 200, 600, 400, 0, kid(588)]), ["LOOK-02"])
        self.assertEqual(self.codes(["FRAME", "Body clips", 800, 200, 600, 400, 0, kid(570)]), [])
        self.assertEqual(self.codes(["FRAME", "Body", 800, 200, 600, 400, 0, kid(588)]), [])

    def test_copied_screens_are_not_judged(self):
        self.assertEqual(self.codes(["FRAME", "Screen", 800, 200, 600, 400, 1, [["TEXT", "a", 820, 220, 80, 20], ["TEXT", "b", 830, 225, 80, 20]]]), [])
        self.assertEqual(self.codes(["FRAME", "Group", 800, 200, 600, 400, 0, [["TEXT", "a", 820, 220, 80, 20], ["TEXT", "b", 830, 225, 80, 20]]]), ["LOOK-01"])

    def test_pins(self):
        r = look(GOOD, pins=[{"id": "9", "node": "1:1", "x": 185, "y": 64}, {"id": "8", "node": "7:7"}])["pins"]
        self.assertEqual((r[0]["page"], [x["text"] for x in r[0]["near"]][:2]), ("05 A page", ["Label", "Flow › Loans"]))
        self.assertIn("gone", r[1]["place"])


COMMENTS = {"comments": [{"id": "2", "parentId": None, "createdAt": "2030-01-02T10:00:00Z", "resolvedAt": None, "message": "too close", "position": {"nodeId": "3:4", "x": 10, "y": 20}},
                         {"id": "1", "parentId": None, "createdAt": "2030-01-01T10:00:00Z", "resolvedAt": None, "message": "which one?", "position": {"nodeId": "3:5", "regionX": 5, "regionY": 6, "regionWidth": 7, "regionHeight": 8, "x": 99, "y": 99}},
                         {"id": "3", "parentId": None, "createdAt": "2030-01-01T09:00:00Z", "resolvedAt": "2030-01-03T10:00:00Z", "message": "old"}]}


class Comments(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.at = pathlib.Path(self.t.name)
        self.put(COMMENTS)

    def put(self, d):
        (self.at / "c.json").write_text(json.dumps(d), encoding="utf-8")

    def run_it(self, *a):
        r = subprocess.run([sys.executable, str(HERE / "figma_comments.py"), *a], capture_output=True, text=True, encoding="utf-8", cwd=self.at)
        return r.returncode, r.stdout

    def test_from_new_to_answered(self):
        code, said = self.run_it("new", "c.json", "--log", "l.json", "--pins", "p.json")
        self.assertEqual(code, 1)
        self.assertIn("2 open, 2 new", said)
        self.assertLess(said.index("which one?"), said.index("too close"))
        self.assertNotIn("old", said)
        self.assertEqual(json.loads((self.at / "p.json").read_text(encoding="utf-8"))[0], {"id": "1", "node": "3:5", "x": 5, "y": 6, "w": 7, "h": 8})
        self.assertEqual(self.run_it("answer", "l.json", "1", "question", "the left or the right one?")[0], 0)
        self.assertEqual(self.run_it("check", "c.json", "--log", "l.json")[0], 1)
        self.run_it("answer", "l.json", "2", "done", "48 px on all pages")
        code, said = self.run_it("check", "c.json", "--log", "l.json")
        self.assertEqual(code, 0)
        self.assertIn("done: 48 px on all pages", said)

    def test_an_answer_below_makes_it_new_again(self):
        for i in "12":
            self.run_it("answer", "l.json", i, "done", "x")
        self.put({"comments": COMMENTS["comments"] + [{"id": "5", "parentId": "2", "createdAt": "2030-01-04T10:00:00Z", "message": "still too close"}]})
        code, said = self.run_it("new", "c.json", "--log", "l.json")
        self.assertEqual(code, 1)
        self.assertIn("still too close", said)
        self.run_it("answer", "l.json", "2", "done", "again", "--last", "5")
        self.assertEqual(self.run_it("new", "c.json", "--log", "l.json")[0], 0)

    def test_the_form_of_the_web_interface_and_wrong_files(self):
        self.put({"comments": [{"id": "1", "parent_id": "", "created_at": "2030-01-01", "resolved_at": None, "message": "m", "client_meta": {"node_id": "3:4", "node_offset": {"x": 1, "y": 2}}}]})
        self.run_it("new", "c.json", "--log", "l.json", "--pins", "p.json")
        self.assertEqual(json.loads((self.at / "p.json").read_text(encoding="utf-8")), [{"id": "1", "node": "3:4", "x": 1, "y": 2, "w": 0, "h": 0}])
        self.put({"pages": []})
        self.assertEqual(self.run_it("new", "c.json", "--log", "l.json")[0], 2)
        self.assertEqual(self.run_it("answer", "l.json", "1", "done", " ")[0], 2)


if __name__ == "__main__":
    done = unittest.main(exit=False, verbosity=0).result
    print("%d tests: %s" % (done.testsRun, "ALL PASSED" if done.wasSuccessful() else "FAILURES"))
    sys.exit(0 if done.wasSuccessful() else 1)
