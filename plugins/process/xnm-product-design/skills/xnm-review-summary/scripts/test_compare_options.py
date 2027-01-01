#!/usr/bin/env python3
"""Tests of compare_options.py on made-up comparisons.  Run: python test_compare_options.py"""
import contextlib, copy, io, json, pathlib, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compare_options as co


def cell(word, basis="measured"):
    return {"is": word, "basis": basis, "seen": "x"} if basis != "not known" else {"basis": basis}


def job(rows, musts=(), **more):
    """rows: (name, importance, {option: cell})"""
    return dict({"reference": "today", "options": ["today", "A", "B"], "musts": list(musts),
                 "criteria": [{"name": n, "importance": i, "why": "w", "cells": c} for n, i, c in rows]}, **more)


def must(source="contract", **results):
    return {"name": "keyboard", "source": source, "results": dict({"today": "holds", "A": "holds", "B": "holds"}, **results)}


def main():
    clear = job([("clash", "decisive", {"A": cell("much better"), "B": cell("same")}), ("speed", "minor", {"A": cell("better"), "B": cell("better")})])
    assert not co.faults(clear)
    r = co.study(clear)
    assert r["verdict"] == "firm" and r["leads"] == ["A"] and r["beaten"] == {"today": "B", "B": "A"}, r
    assert r["hangs"] == {"clash": ["A", "B"]}, r

    split = job([("clash", "decisive", {"A": cell("better"), "B": cell("same")}), ("speed", "important", {"A": cell("same"), "B": cell("better")})])
    r = co.study(split)
    assert r["leads"] == ["A"] and r["verdict"] == "depends" and r["hangs"] == {"clash": ["B"]}, r
    assert ("all criteria count the same", "importance", ["A", "B"]) in r["turns"], r
    seen = co.study(dict(split, views={"planners": {"clash": "minor", "speed": "decisive"}}))
    assert any("planners" in w and now == ["B"] for w, _, now in seen["turns"]), seen

    # the best one fails a must: it is out, and that is said
    r = co.study(dict(clear, musts=[must(A="fails")]))
    assert r["out"] == {"A": ["keyboard"]} and r["leads"] == ["B"] and r["would lead"] == ["A"], r
    assert co.study(dict(clear, musts=[must(today="fails", A="fails", B="fails")]))["verdict"] == "none"
    assert co.study(dict(clear, musts=[must(today="fails", B="fails")]))["verdict"] == "only one left"
    r = co.study(dict(clear, musts=[must(A="not known")]))
    assert r["leads"] == ["A"] and r["to check"] == {"A": ["keyboard"]}, r

    # a doubtful cell turns it, and is named as something to find out
    doubt = job([("clash", "decisive", {"A": cell(["same", "much better"], "judgement"), "B": cell("same")}), ("speed", "minor", {"A": cell("same"), "B": cell("better")})])
    assert ("the doubt in 'clash' goes against A", "cell", ["B"]) in co.study(doubt)["turns"]
    unknown = job([("clash", "important", {"A": cell("", "not known"), "B": cell("better")})])
    assert not co.faults(unknown) and co.span({"basis": "not known"}) == (-2, 2)

    alike = job([("clash", "important", {"A": cell("better"), "B": cell("same")}), ("price", "decisive", {"A": cell("same"), "B": cell("same")})])
    assert co.study(alike)["alike"] == ["price"]
    assert co.study(job([("clash", "important", {"A": cell("better"), "B": cell("better")})]))["verdict"] == "close"

    def said(change):
        d = copy.deepcopy(dict(clear, musts=[must()]))
        change(d)
        return " / ".join(co.faults(d))
    assert "it is a wish" in said(lambda d: d["musts"][0].update(source=""))
    assert "holds, fails or not known" in said(lambda d: d["musts"][0]["results"].pop("B"))
    assert "a cell with its basis" in said(lambda d: d["criteria"][0]["cells"].pop("B"))
    assert "what was seen" in said(lambda d: d["criteria"][0]["cells"]["A"].update(seen=""))
    assert "a range of two" in said(lambda d: d["criteria"][0]["cells"]["A"].update({"is": 4}))
    assert "decisive, important or minor" in said(lambda d: d["criteria"][0].update(importance="30 %"))
    assert "why it is" in said(lambda d: d["criteria"][0].update(why=""))
    assert "the reference is" in said(lambda d: d.update(reference="C"))
    assert "is no criterion" in said(lambda d: d.update(views={"support": {"other": "minor"}}))

    with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as shown:
        p = pathlib.Path(t) / "o.json"
        p.write_text(json.dumps(dict(clear, musts=[must(A="fails")])), encoding="utf-8")
        assert co.main([str(p), "--json", t + "/r.json"]) == 0 and json.loads((pathlib.Path(t) / "r.json").read_text())["leads"] == ["B"]
        p.write_text(json.dumps(dict(clear, reference="C")), encoding="utf-8")
        assert co.main([str(p)]) == 1
        for bad in ("[]", "{}", "no", '{"options": 3, "criteria": []}', '{"options": ["a", "b"], "criteria": [3]}'):
            p.write_text(bad, encoding="utf-8")
            assert co.main([str(p)]) == 2, bad
    assert "it would have led" in shown.getvalue() and "not checked" in shown.getvalue(), shown.getvalue()
    print("compare_options: ALL PASSED")


if __name__ == "__main__":
    main()
