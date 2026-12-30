#!/usr/bin/env python3
"""Tests of maxdiff.py. Standard library only; every answer is invented."""
import collections, contextlib, csv, io, itertools, json, pathlib, random, sys, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import maxdiff as m

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = m.main([str(a) for a in args])
    return code, out.getvalue()


for df, want in ((9, 2.262), (30, 2.042), (120, 1.980)):
    check("t, df %d" % df, abs(m.t_quantile(.975, df) - want) < .005)
check("t, strict limit", abs(m.t_quantile(.9995, 30) - 3.646) < .01)

for k, per, times in ((8, 4, 3), (12, 4, 3), (15, 5, 3), (13, 4, 3), (25, 5, 3)):
    made, facts = m.design(k, per, times, 10)
    for sets in made:
        n = collections.Counter(i for s in sets for i in s)
        check("%d/%d: each version shows all, evenly" % (k, per), len(n) == k and max(n.values()) - min(n.values()) <= 1 and min(n.values()) >= times)
        check("%d/%d: no item twice in a set, all linked" % (k, per), all(len(set(s)) == per for s in sets) and m.linked(sets, k))
    low, high = facts["pairs meet"]
    check("%d/%d: pairs meet about equally often %s" % (k, per, facts), low > 0 and high <= 2.5 * low + 2)
    places = collections.Counter((i, at) for sets in made for s in sets for at, i in enumerate(s))
    even = 10 * len(made[0]) / k
    check("%d/%d: places are even" % (k, per), all(abs(places[i, at] - even) <= 3 for i in range(k) for at in range(per)))
check("same seed, same sets", m.design(12, 4, 3, 3)[0] == m.design(12, 4, 3, 3)[0])
check("not linked is seen", not m.linked([[0, 1], [2, 3]], 4))

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    items, plan, answers = tmp / "items.txt", tmp / "design.csv", tmp / "answers.csv"
    items.write_text("\n".join("Item %d" % i for i in range(1, 13)) + "\n", encoding="utf-8")
    code, out = run("design", items, "--out", plan)
    check("design: " + out, code == 0 and "sets for each person: 9" in out)
    check("not written over", run("design", items, "--out", plan)[0] == 2)
    sets, text = m.read_design(plan)

    def write(rows, extra=()):
        with answers.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["person", "version", "set", "best", "worst", *extra])
            w.writerows(rows)
    # everybody prefers the lower number: known order, known ends
    rows = [[p, v, s, min(x), max(x)] for p in range(1, 21) for (v, s), x in sets.items() if v == str(p % 10 + 1)]
    write(rows)
    code, out = run("score", plan, answers, "--json")
    r = json.loads(out)
    top = r["scores"][""]
    check("order found", [x["item"] for x in top] == ["M%02d" % i for i in range(1, 13)] and top[0]["score"] == 1 and top[-1]["score"] == -1 and top[0]["best"] == 1)
    check("sum of the scores is nil", abs(sum(x["score"] for x in top)) < 1e-9 and r["like chance"] == [] and r["incomplete"] == [])
    # clicking anywhere: nothing is told apart, and it is noticed
    rnd = random.Random(5)
    noise = [[p, v, s, *rnd.sample(x, 2)] for p in range(1, 101) for (v, s), x in sets.items() if v == str(p % 10 + 1)]
    write(noise)
    r = json.loads(run("score", plan, answers, "--json")[1])
    check("noise is told apart from nothing", all(len(x["not told apart from"]) == 11 for x in r["scores"][""]) and len(r["like chance"]) >= 85)
    # by hand: one item, three people, shown 3 times each: nets 3, 0, -1
    full = {p: {"score": {"a": n / 3, "b": -n / 3}, "shown": {"a": 3, "b": 3}, "best": {"a": 0, "b": 0}, "worst": {"a": 0, "b": 0}} for p, n in enumerate((3, 0, -1))}
    r = m.score(full, ["a", "b"])
    check("mean by hand, no interval for three", abs(r[0]["score"] - 2 / 9) < 1e-12 and r[0]["low"] is None and "no order to rely on" in m.show(r, {"a": "", "b": ""}, 3, 95))
    full = {p: {"score": {"a": x, "b": -x}, "shown": {"a": 3, "b": 3}, "best": {"a": 0, "b": 0}, "worst": {"a": 0, "b": 0}} for p, x in enumerate([1, 0] * 8)}
    r = m.score(full, ["a", "b"])[0]       # mean .5, sd .5164, n 16, t 2.1314
    check("interval by hand", abs(r["high"] - (.5 + 2.1314 * .5164 / 4)) < .001 and r["not told apart from"] == [])
    # groups, incomplete answers
    write([[*x, "new" if x[0] < 11 else "old"] for x in rows[:-1]], ("group",))
    code, out = run("score", plan, answers, "--by", "Group")
    check("groups: " + out, code == 0 and "Group = new: 10 people" in out and "Left out, answers incomplete: 1" in out and "compare these items with each other" in out)
    first = rows[0]
    other = next(i for i in text if i not in sets[first[1], first[2]])
    for name, change in (("same twice", [first[:3] + [first[3], first[3]]]), ("not shown", [first[:3] + [other, first[4]]]), ("doubled", [first, first]), ("no such set", [[1, 99, 1, "M01", "M02"]]), ("two versions", [first, [first[0], *next(x for x in rows if x[1] != first[1])[1:]]]),
                         ("nobody complete", [first])):
        write(change)
        code, out = run("score", plan, answers)
        check("refused, %s: %s" % (name, out), code == 2 and "Not done" in out)
    items.write_text("a\nb\nc\nd\ne\nf\n", encoding="utf-8")
    check("too few items", "plain ranking" in run("design", items, "--out", tmp / "x.csv")[1])
    items.write_text("\n".join("abcdefgh") + "\nA\n", encoding="utf-8")
    check("item twice", "twice" in run("design", items, "--out", tmp / "x.csv")[1])

print("maxdiff: %s" % ("ALL PASSED" if not bad else "FAILED\n" + "\n".join(bad)))
sys.exit(1 if bad else 0)
