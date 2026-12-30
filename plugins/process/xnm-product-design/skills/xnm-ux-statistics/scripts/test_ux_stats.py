#!/usr/bin/env python3
"""Tests of ux_stats.py against published figures. Run: python test_ux_stats.py

Sources of the figures: the adjusted Wald formula of Sauro and Lewis 2005, worked by hand (7 of 10); measuringu.com, "How to compare two
proportions with the N-1 two-proportion test" (11 of 12 against 5 of 10, 40 of 60 against 15 of 35); the usual tables of the t distribution;
6 people and 4 judges of Shrout and Fleiss 1979 with the figures of the R packages irr and psych (uvm.edu/~statdhtx, "icc-overall"): ICC(A,1) 0.29, 0.019 to 0.76;
ICC(C,k), which is alpha, 0.91, 0.676 to 0.99; 64 per group and 34 pairs for a difference of half a standard deviation at 80 % power (Cohen's tables).
"""
import contextlib, io, json, math, pathlib, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ux_stats as u

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def near(name, got, want, by):
    check("%s: %r, expected %r" % (name, got, want), abs(got - want) <= by)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = u.main([str(a) for a in args])
    return code, out.getvalue() + err.getvalue()


for df, want in ((1, 12.706), (4, 2.776), (9, 2.262), (30, 2.042), (120, 1.980)):
    near("t table, df %d" % df, u.t_quantile(0.975, df), want, 0.0006)
near("t for many people is z", u.t_quantile(0.975, 10 ** 6), 1.95996, 1e-4)

r = u.rate(7, 10)                    # (7 + 1.9207) / (10 + 3.8415) = 0.6445, plus or minus 1.96 * 0.1287
near("7 of 10, low", r["low"], .3923, .0002), near("7 of 10, high", r["high"], .8967, .0002)
check("interval stays within 0 and 1", u.rate(5, 5)["high"] == 1 and u.rate(0, 5)["low"] == 0)

r = u.compare_rates(11, 12, 5, 10)
near("small samples, p", r["p"], .033, .0006), near("low", r["low"], .022, .001), near("high", r["high"], .697, .001)
near("Fisher", u.fisher(11, 12, 5, 10), .056, .0006)
r = u.compare_rates(40, 60, 15, 35)
near("z", r["z"], 2.255, .001), near("p", r["p"], .0241, .0001), near("low", r["low"], .031, .001), near("high", r["high"], .428, .001)
check("nobody expected in a cell: Fisher", u.compare_rates(0, 5, 1, 40)["method"].startswith("Fisher"))
check("all succeeded in both groups", u.compare_rates(5, 5, 6, 6)["p"] == 1)
near("McNemar, 9 against 2", u.paired_rates(9, 2, 20)["p"], 2 * (1 + 11 + 55) / 2048, 1e-12)
r = u.agreement(18, 3, 2, 40)            # seen 58/63; by chance (21*20 + 42*43)/63^2 = 2226/3969
near("kappa", r["kappa"], (58 / 63 - 2226 / 3969) / (1 - 2226 / 3969), 1e-12), near("kappa, rounded", r["kappa"], .819, .001)
r = u.agreement(1, 2, 2, 58)
near("rare code: much agreement", r["share_agreed"], .9365, .0001), near("rare code: small kappa", r["kappa"], .30, .001)
check("nothing to tell apart", u.agreement(0, 0, 0, 9)["kappa"] is None and "No kappa" in run("agreement", 0, 0, 0, 9)[1])
check("nobody changed", u.paired_rates(0, 0, 8)["p"] == 1)

r = u.average([1, 2, 3, 4, 5])
near("mean, half width", r["high"] - 3, 2.7764 * math.sqrt(2.5 / 5), .001)
r = u.average([10, 100, 1000], times=True)
near("geometric mean", r["geometric_mean"], 100, 1e-9)
check("interval of times is not symmetrical", r["high"] - 100 > 100 - r["low"])
r = u.compare_means([1, 2, 3, 4, 5], [2, 4, 6, 8, 10])
near("Welch t", r["t"], -1.8974, .0001), near("Welch df", r["df"], 5.8824, .0001), near("Welch p", r["p"], .1075, .0005)
r = u.compare_means([5, 6, 9], [4, 4, 6], paired=True)
near("paired t", r["t"], 2 / math.sqrt(1 / 3), 1e-9)
near("ratio of times", u.compare_means([20, 40, 80], [10, 20, 40], times=True)["ratio"], 2, 1e-9)

near("F table, 5 and 10", u.f_quantile(.95, 5, 10), 3.326, .001), near("F is t squared", u.f_quantile(.95, 1, 9), u.t_quantile(.975, 9) ** 2, 1e-6)
judges = [[9, 2, 5, 8], [6, 1, 3, 2], [8, 4, 6, 8], [7, 1, 2, 6], [10, 5, 6, 9], [6, 2, 4, 7]]
r = u.retest(judges)
near("ICC", r["icc"], .29, .005), near("ICC, low", r["low"], .019, .0006), near("ICC, high", r["high"], .76, .005)
r = u.scale(judges, list("abcd"))
near("alpha", r["alpha"], .91, .005), near("alpha, low", r["low"], .676, .0006), near("alpha, high", r["high"], .99, .005)
r = u.scale([[1, 2], [2, 1], [3, 4], [4, 3]], ["a", "b"])      # r = 0.6, equal spread: alpha and Spearman-Brown are both 1.2 / 1.6
near("two items, alpha", r["alpha"], .75, 1e-12), near("two items, Spearman-Brown", r["spearman_brown"], .75, 1e-12)
check("a constant item", u.scale([[1, 3, 2], [2, 3, 2], [4, 3, 5]], list("abc"))["each_item"][1]["with_the_rest"] is None)
r = u.retest([[1, 1], [2, 2], [3, 3]])
check("no noise at all", r["icc"] == 1 and "low" not in r and r["smallest_change_of_one_person"] == 0)
r = u.retest([[1, 2], [2, 3], [3, 4]])                         # everybody one point higher: MSR 2, MSE 0, MSC 1.5
near("a shift lowers agreement", r["icc"], 2 / 3, 1e-12)

check("5 points", u.size_rate(5)["answers_needed"] == 385)
check("5 points of 640 people", u.size_rate(5, population=640)["answers_needed"] == 241)
check("too few can be reached", "not_reachable" in u.size_rate(5, population=640, answer=22))
check("50 against 60 per cent", u.size_compare_rates(50, 60)["per_version"] == 388)
check("half a standard deviation, two groups", u.size_compare_means(1, .5)["per_version"] == 64)
check("half a standard deviation, pairs", u.size_compare_means(1, .5, paired=True)["people"] == 34)
n = u.size_mean(20, 5)["people"]
half = lambda k: u.t_quantile(.975, k - 1) * 20 / math.sqrt(k)
check("smallest n for a mean", half(n) <= 5 < half(n - 1))
check("never fewer than two", u.size_mean(1, 1000)["people"] == 2)

for args, words in ((("rate", 8, 10), "95 % interval"), (("compare-rates", 5, 10, 6, 10), "not the same as no difference"),
                    (("size-rate", "--margin", 5), "answers needed: 385"), (("mean", "3, 4, 5.5"), "mean: 4.167"), (("mean", "3,4,5"), "mean: 4.000")):
    code, out = run(*args)
    check("%s: %s" % (args, out), code == 0 and words in out)
for args in (("rate", 11, 10), ("agreement", 0, 0, 0, 0), ("rate", 0, 0), ("mean", "4"), ("mean", "4,5 5,5 6"), ("mean", "3 x"), ("mean", "3 nan"), ("mean", "3 0 2", "--times"), ("compare-means", "1 1", "1 1"),
             ("compare-means", "1 2 3", "1 2", "--paired"), ("size-compare-rates", 40, 40), ("size-rate", "--margin", 0), ("size-mean", "--sd", 0, "--margin", 1),
             ("rate", 1, 2, "--confidence", 100), ("mean", "missing.csv:time")):
    code, out = run(*args)
    check("refused %s: %s" % (args, out), code == 2 and "Not calculated" in out)
check("json", json.loads(run("rate", 8, 10, "--json")[1])["count"] == 8)
with tempfile.TemporaryDirectory() as t:
    f = pathlib.Path(t) / "times.csv"
    f.write_text("person;time\nP1;10\nP2;20\nP3;30\n", encoding="utf-8")
    check("column of a file", "mean: 20.0" in run("mean", "%s:time" % f)[1])
    check("unknown column names the others", "person, time" in run("mean", "%s:seconds" % f)[1])
    f.write_text("lang,q1,q2,q3\nvi,5,1,4\nvi,4,2,4\nvi,2,4,1\nvi,1,5,2\nen,4,2,5\nen,2,5,2\nen,5,2,4\n", encoding="utf-8")
    code, out = run("scale", "%s:q1,q2,q3" % f)
    check("an item the other way round is noticed: " + out, code == 0 and "runs against the rest" in out)
    code, out = run("scale", "%s:q1,q2,q3" % f, "--reverse", "q2", "--range", "1-5", "--by", "lang")
    check("two groups, item turned: " + out, code == 0 and "vi: alpha" in out and "en: alpha" in out and "runs against" not in out and "no test of whether" in out)
    code, out = run("retest", "%s:q1,q3" % f)
    check("retest from a file: " + out, code == 0 and "icc" in out and "cannot be told from noise" in out)
    for args in (("scale", "%s:q1" % f), ("scale", "%s:q1,q1" % f), ("scale", "1 2 3"), ("scale", "%s:q1,q2" % f, "--reverse", "q2"), ("scale", "%s:q1,q2" % f, "--reverse", "q3", "--range", "1-5"),
                 ("scale", "%s:q1,q2" % f, "--reverse", "q2", "--range", "1-4"), ("scale", "%s:q1,q2" % f, "--by", "country"), ("retest", "%s:q1,lang" % f)):
        code, out = run(*args)
        check("refused %s: %s" % (args[2:], out), code == 2 and "Not calculated" in out)
    f.write_text("time\n10\n\"\"\n30\n", encoding="utf-8")
    check("an empty cell is not passed over", run("mean", "%s:time" % f)[0] == 2)

print("ux_stats: %s" % ("ALL PASSED" if not bad else "FAILED\n" + "\n".join(bad)))
sys.exit(1 if bad else 0)
