#!/usr/bin/env python3
"""Tests of review_check.py: a sound review passes, and each planted gap is found.  Run: python test_review_check.py"""
import copy, json, pathlib, sys, tempfile, io, contextlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import review_check as rc


def finding(i, level="major", **more):
    f = {"id": i, "level": level, "where": "summary, line 2", "source": "P1", "seen": "the fee appears here for the first time",
         "effect": "whoever compared prices pays more than expected", "basis": "observed",
         "refuted": {"looked": "P1", "against": "it could stand on the listing: it does not", "result": "stands"}}
    f.update(more)
    return f


GOOD = {
    "material": [{"id": "P1", "what": "screen 4"}],
    "findings": [finding(1, "critical"), finding(2), finding(3, "minor", refuted={"looked": "P1", "against": "it is meant", "result": "dropped"}),
                 finding(4, basis="inferred", refuted={"looked": "P1", "against": "no build to try", "result": "to verify"})],
    "causes": [{"id": "A", "text": "price put together at the end", "layer": "structure", "findings": [1, 2], "sure": "likely", "rivals": ["unclear text"], "check": "ask"}],
    "improvements": [{"id": "I1", "change": "full price from the listing on", "resolves": [1, 2], "cause": "A", "impact": "high", "impact_why": "all who compare",
                      "effort": "large", "effort_by": "estimate", "order": 1},
                     {"id": "I2", "change": "try it on the build", "resolves": [4], "impact": "low", "impact_why": "few", "effort": "small", "effort_by": "team", "order": 2}],
    "steps": [{"step": "manager approves", "for": "not double booked", "do": "take out", "protects": "double use", "instead": "the calendar refuses"},
              {"step": "reason", "for": "", "do": "ask"}],
    "alternatives": [{"name": "as it is", "goal": "x", "worse": "y", "needs": "z"}, {"name": "less", "goal": "x", "worse": "y", "needs": "z"}]}


def said(change, kind="FAULT"):
    d = copy.deepcopy(GOOD)
    change(d)
    return [w for k, _, w in rc.check(d) if k == kind]


def expect(name, change, part, kind="FAULT"):
    got = said(change, kind)
    assert any(part in w for w in got), "%s: expected '%s', got %s" % (name, part, got)


def main():
    assert rc.check(GOOD) == [], rc.check(GOOD)
    assert rc.check({"findings": []}) == [], "nothing found is a full result"
    F = lambda n, **k: (lambda d: d["findings"][n].update(k))
    I = lambda n, **k: (lambda d: d["improvements"][n].update(k))
    expect("place", F(1, where=" "), "no place")
    expect("seen", F(1, seen=""), "nothing seen")
    expect("effect", F(1, effect=None), "no effect")
    expect("source", F(1, source="P9"), "not in the material")
    expect("measured, no value", F(1, basis="measured"), "without the value")
    expect("measured, no number", F(1, basis="measured", evidence="low contrast"), "no number")
    expect("inferred", F(1, basis="inferred"), "only inferred")
    expect("not refuted", F(1, refuted=None), "nobody tried")
    expect("not looked", F(1, refuted={"against": "x", "result": "stands"}), "without going back")
    expect("risk dropped", F(2, risk=True), "not dropped")
    expect("taste", F(1, seen="the header looks dated"), "taste", "LOOK")
    expect("same number", F(1, id=1), "no number of its own")
    expect("no rival", lambda d: d["causes"][0].update(rivals=[]), "no rival")
    expect("no check", lambda d: d["causes"][0].update(check=""), "no way to check")
    expect("confirmed", lambda d: d["causes"][0].update(sure="confirmed"), "not said where")
    expect("dropped in cause", lambda d: d["causes"][0].update(findings=[1, 3]), "which is dropped")
    expect("critical left", I(0, resolves=[2]), "critical, and no improvement")
    expect("critical, no improvements at all", lambda d: d.update(improvements=[]), "critical, and no improvement")
    expect("critical late", lambda d: (I(0, order=2)(d), I(1, order=1)(d)), "settles a critical")
    expect("impact", I(0, impact_why=""), "impact without")
    expect("effort", I(0, effort_by=None), "effort without")
    expect("same place", I(1, order=1), "same place")
    expect("protects", lambda d: d["steps"][0].update(instead=""), "protects something")
    expect("purpose unknown", lambda d: d["steps"][1].update(do="take out"), "not said what it was for")
    expect("no drawback", lambda d: d["alternatives"][1].update(worse=""), "nothing gets worse")
    expect("one alternative", lambda d: d["alternatives"].pop(), "no comparison")
    many = {"material": GOOD["material"], "findings": [finding(i) for i in range(1, 9)]}
    assert [k for k, _, _ in rc.check(many)] == ["LOOK"], rc.check(many)

    def better_later(d):
        d["findings"].append(finding(5))
        d["improvements"][1].update(impact="low", effort="large")
        d["improvements"].append({"id": "I3", "change": "c", "resolves": [5], "impact": "high", "impact_why": "most", "effort": "small", "effort_by": "team", "order": 3})
    expect("order", better_later, "more for less", "LOOK")
    assert not said(lambda d: (better_later(d), d["improvements"][1].update(order_why="release of the service"))), "a reason is enough"
    assert rc.place(GOOD["improvements"][0], {"1"}).startswith("now, with")
    with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as shown:
        p = pathlib.Path(t) / "r.json"
        p.write_text(json.dumps(GOOD), encoding="utf-8")
        assert rc.main([str(p), "--json", t + "/o.json"]) == 0 and json.loads((pathlib.Path(t) / "o.json").read_text())["found"] == []
        p.write_text('{"findings": [{"id": 1}]}', encoding="utf-8")
        assert rc.main([str(p)]) == 1
        for bad in ("[]", "{}", "no", '{"findings": 3}'):
            p.write_text(bad, encoding="utf-8")
            assert rc.main([str(p)]) == 2, bad
    assert "2 stands, 1 to verify, 1 dropped" in shown.getvalue(), shown.getvalue()
    print("review_check: ALL PASSED")


if __name__ == "__main__":
    main()
