#!/usr/bin/env python3
"""Check the form of the writing cases, read the brands through the reader that ships with the skills, and count stored marks again.
It runs no model and judges no text.

  python evals/writing/check_writing.py
"""
import collections, importlib.util, json, pathlib, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("project_book", next(ROOT.glob("plugins/*/*/skills/xnm-ux-writing/scripts/project_book.py")))
pb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pb)
bad = done = 0


def case(name, ok, seen=""):
    global bad, done
    done += 1
    bad += not ok
    print("PASS" if ok else "FAIL", name, "" if ok else str(seen)[:400])


def book(path, brand):
    """The voice of one invented brand as a workbook, the way a user would keep it."""
    pb.write_book(path, [{"name": "Project", "rows": [["Field", "Value"], ["Project ID", path.stem]], "head": 1}, {"name": "Voice", "rows": [["Attribute", "Value"]] + brand["voice"], "head": 1}, {"name": "Tone", "rows": [["Situation", "Value"]] + brand["tone"], "head": 1},
                         {"name": "Restricted expressions", "rows": [["Forbidden", "Note"]] + [[w, ""] for w in brand["never"]], "head": 1}, {"name": "Terms", "rows": [["Source", "Definition"]] + brand["terms"], "head": 1}])
    return path


def count(cases, marks):
    out = collections.defaultdict(collections.Counter)
    for c in cases:
        m = marks[c["id"]]
        a = out[c["id"][:2]]
        a["cases"] += 1
        a["points"] += len(c["must"])
        a["met"] += sum(map(bool, m["met"]))
        a["all points"] += all(m["met"])
    return {k: dict(v) for k, v in out.items()}


def main():
    data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    cs = data["cases"]
    n = collections.Counter(c["id"][:2] for c in cs)
    case("enough cases in every area", n["BV"] >= 20 and n["TC"] >= 20 and n["ML"] >= 15 and n["RV"] >= 15, n)
    case("no ID twice, about half held out", len({c["id"] for c in cs}) == len(cs) and sum(c["set"] == "held-out" for c in cs) * 2 >= len(cs) - 5)
    case("every case says what has to be true, and brands exist", all(c["must"] for c in cs) and {c["brand"] for c in cs if "brand" in c} <= set(data["brands"]))
    case("good texts stand among the faulty ones", sum(c.get("expected") == "good" for c in cs) >= 4)
    with tempfile.TemporaryDirectory() as t:
        for name, b in data["brands"].items():
            p = pb.Project(book(pathlib.Path(t) / (name.split()[0] + ".xlsx"), b))
            rows, faults, _ = p.load()
            kinds = collections.Counter(r["_kind"] for r in rows)
            case("%s: voice, tone, words and terms come out of the workbook" % name, kinds == {"voice": len(b["voice"]), "tone": len(b["tone"]), "restricted": len(b["never"]), "terms": len(b["terms"])} and not faults and not pb.conflicts(rows, "2026-12-28"), (kinds, faults))
    for f in sorted((HERE.parent / "results").glob("*/writing-marks*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        marks = {m["id"]: m for m in r["marks"]}
        case("%s, %s: every case marked, count as published" % (f.parent.name, f.name), set(marks) == {c["id"] for c in cs} and count(cs, marks) == r["count"])
    print("%d tests: %s. No model was asked" % (done, "ALL PASSED" if not bad else "%d FAILURES" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
