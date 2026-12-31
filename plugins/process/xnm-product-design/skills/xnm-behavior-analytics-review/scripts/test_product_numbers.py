#!/usr/bin/env python3
"""Tests of product_numbers.py on small invented data counted by hand. Run: python test_product_numbers.py"""
import contextlib, io, json, pathlib, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import product_numbers as n

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = n.main([str(a) for a in args])
    return code, out.getvalue() + err.getvalue()


tmp = pathlib.Path(tempfile.mkdtemp())


def file(name, text):
    (tmp / name).write_text(text, encoding="utf-8")
    return tmp / name


# cohorts: A returns in weeks 0 and 1, B in week 1, C begins late and has had one week only
ev = file("e.csv", """person,time,event
A,2026-01-01,sign
A,2026-01-03,use
A,2026-01-09,use
B,2026-01-01,sign
B,2026-01-08,use
C,2026-01-20,sign
C,2026-01-21,use
D,2026-01-02,use
""")
code, out = run("cohorts", ev, "--start", "sign", "--back", "use", "--periods", 2, "--group", "week", "--until", "2026-01-27", "--json")
r = json.loads(out)
cells = r["all"]["cells"]
check("cohorts: period 0", (cells[0]["count"], cells[0]["of"]) == (2, 3))
check("cohorts: exactly seven days later is period 1", (cells[1]["count"], cells[1]["of"]) == (2, 2))
check("cohorts: nobody without a start", r["all"]["people"] == 3)
check("cohorts: C is open in period 1 and not lost", [g["cells"][1]["whole"] for g in r["groups"]] == [True, False])
check("cohorts: open is written", "open" in run("cohorts", ev, "--start", "sign", "--back", "use", "--group", "week", "--until", "2026-01-27")[1])
check("cohorts: end of the day given counts", cells[0]["of"] == 3 and json.loads(run("cohorts", ev, "--start", "sign", "--back", "use", "--until", "2026-01-25", "--json")[1])["all"]["cells"][0]["of"] == 2)
same = json.loads(run("cohorts", ev, "--start", "use", "--back", "use", "--until", "2026-02-28", "--json")[1])
check("cohorts: the start itself is no return", same["all"]["cells"][0]["count"] == 1)     # A on 3 and 9 January

# balance, periods of 10 days back from the end: 1-10, 11-20, 21-30 (31 excluded by --until)
bal = file("b.csv", "person,time,event\n" + "".join("%s,2026-01-%02d,use\n" % x for x in [("A", 1), ("B", 2), ("A", 12), ("C", 13), ("B", 22), ("C", 23), ("D", 24), ("E", 31)]))
r = json.loads(run("balance", bal, "--event", "use", "--every", 10, "--until", "2026-01-30", "--json")[1])["periods"]
check("balance: second period", (r[0]["active"], r[0]["kept"], r[0]["new"], r[0]["back_after_a_pause"], r[0]["lost"]) == (2, 1, 1, 0, 1))
check("balance: third period", (r[1]["active"], r[1]["kept"], r[1]["new"], r[1]["back_after_a_pause"], r[1]["lost"]) == (3, 1, 1, 1, 1))
check("balance: adds up", all(p["active"] == p["active_before"] - p["lost"] + p["new"] + p["back_after_a_pause"] for p in r))
check("balance: too short a file is refused", run("balance", bal, "--event", "use", "--every", 14)[0] == 2)

# funnel: 1 all in order; 2 skips cart; 3 pays too late; 4 only looks; 5 too recent; 6 pays without a view
fu = file("f.csv", """person;time;event;device
1;2026-01-01T10:00:00;view;phone
1;2026-01-01T10:05:00;cart;phone
1;2026-01-01T10:06:00;pay;phone
2;2026-01-01;view;desk
2;2026-01-02;pay;desk
3;2026-01-01;view;phone
3;2026-01-02;cart;phone
3;2026-01-12;pay;phone
4;2026-01-03;view;phone
5;2026-01-28;view;phone
6;2026-01-05;pay;desk
""")
r = json.loads(run("funnel", fu, "--steps", "view,cart,pay", "--within", 7, "--by", "device", "--until", "2026-01-30", "--json")[1])
check("funnel: people", r["people"] == [4, 2, 1])
check("funnel: too recent and without a start", (r["too_recent"], r["reached_the_end_without_the_first_step"]) == (1, 1))
check("funnel: a step that can be skipped is named", r["reached_the_end"] == 2 and r["of_these_without"] == {"cart": 1})
check("funnel: groups", r["groups"] == {"phone": [3, 2, 1], "desk": [1, 0, 0]})
check("funnel: longer window", json.loads(run("funnel", fu, "--steps", "view,cart,pay", "--within", 12, "--until", "2026-01-30", "--json")[1])["people"] == [4, 2, 2])

# split: each group better, total worse
r = n.split([("phone", 100, 10, 300, 36), ("desk", 300, 90, 100, 32)])
check("split: parts add up", abs(r["inside"] + r["who_came"] - r["change"]) < 1e-12 and abs(r["change"] - (68 / 400 - 100 / 400)) < 1e-12)
check("split: inside by hand", abs(r["inside"] - (.5 * .02 + .5 * .02)) < 1e-12)
check("split: total against every group", r["total_runs_against_every_group"])
r = n.split([("old", 100, 20, 100, 20), ("new", 0, 0, 100, 5)])
check("split: a new group counts as who came", abs(r["inside"]) < 1e-12 and abs(r["change"] - r["who_came"]) < 1e-12 and not r["total_runs_against_every_group"])
sp = file("s.csv", "group,base_1,hits_1,base_2,hits_2\na,10,2,10,3\nb,10,5,10,11\n")
check("split: more hits than people is refused", run("split", sp)[0] == 2)

# size: 12 000 people, 62 to 67 of 100, half of them go on
r = n.size(12000, 62, [64, 67, 70], [40, 50, 60], 71, 400)
check("size: three cases", [round(r[k], 6) for k in ("low", "middle", "high")] == [96, 300, 576])
check("size: best group", round(r["if_all_were_like_the_best_group"]) == 540 and not r["high_goes_beyond_the_best_group"])
check("size: share needed", abs(r["share_needed"] - (62 + 400 / 60)) < 1e-9)
check("size: impossible need", n.size(100, 62, [64, 67, 70], need=90)["share_needed"] is None)
check("size: order is checked", run("size", "--people", 100, "--now", 50, "--to", 60, 55, 70)[0] == 2)

# rhythm: gaps of 1, 7, 7, 10 and 40 days, one person once, one too recent; two events on one day are no return
import datetime as dt
day = lambda k: (dt.date(2026, 1, 1) + dt.timedelta(days=k)).isoformat()
rh = file("r.csv", "person,time,event\n" + "".join("%s,%s,use\n" % (p, day(k)) for p, ks in {"A": (0, 0, 1), "B": (0, 7), "C": (2, 9), "D": (0, 10), "E": (0, 40), "F": (3,), "G": (55, 57)}.items() for k in ks))
r = json.loads(run("rhythm", rh, "--event", "use", "--watch", 50, "--until", day(60), "--json")[1])
check("rhythm: by hand", (r["people"], r["came_a_second_time"], r["half_within"], r["eighty_of_100_within"]) == (6, 5, 7, 10))

# depth: A on 3 days with 8 events, B on 1 day with 2
de = file("d.csv", "person,time,event\nZ,2026-01-01,other\n" + "A,2026-01-20,use\n" * 6 + "A,2026-01-22,use\nA,2026-01-25,use\nB,2026-01-25,use\nB,2026-01-25,use\n")
r = json.loads(run("depth", de, "--event", "use", "--days", 14, "--until", "2026-01-28", "--json")[1])
check("depth: by hand", r["people_by_number_of_days"] == {"1": 1, "3": 1} and abs(r["share_of_events_by_top_tenth"] - .8) < 1e-12)
check("depth: a file that is too short is refused", run("depth", de, "--event", "use", "--days", 90)[0] == 2)

# activation: 4 did it early, 3 of them stayed; 4 did not, 1 stayed; one did it on day 9, too late to count; one is too recent
who = {"a": (1, 1), "b": (1, 1), "c": (1, 0), "d": (1, 1), "e": (0, 1), "f": (0, 0), "g": (9, 0), "h": (0, 0)}
rows = []
for i, (p, (act, stay)) in enumerate(who.items()):
    rows += [(p, i, "in")] + ([(p, i + act, "act")] if act else []) + ([(p, i + 30, "use")] if stay else [(p, i + 20, "use")])
rows += [("late", 50, "in"), ("late", 51, "act")]
ac = file("a.csv", "person,time,event,plan\n" + "".join("%s,%s,%s,%s\n" % (p, day(k), e, "free" if p in "abef" else "paid") for p, k, e in rows))
args = ("activation", ac, "--start", "in", "--try", "act>=1", "--first", 7, "--back", "use", "--kept", "28-40", "--until", day(60))
r = json.loads(run(*args, "--by", "plan", "--json")[1])
a = r["acts"][0]
check("activation: by hand", (a["did"], a["did_and_stayed"], a["did_not"], a["did_not_and_stayed"], r["too_recent"]) == (4, 3, 4, 1, 1))
check("activation: use before the window is no staying", r["stayed"] == 4)
check("activation: halves", abs(a["older_half"]["difference"] if a["older_half"] else 0) < 1e-12 and a["newer_half"] is None)
check("activation: groups", a["groups"]["free"]["did"] == 2 and a["groups"]["paid"]["did"] == 2)
check("activation: windows that overlap are refused", run(*(args[:7] + ("40",) + args[8:]))[0] == 2)

# factors: only one moves, then two
r = n.factors([("people", 100, 200), ("share", .5, .5)])
check("factors: all of it on one", abs(r["factors"][0]["part_of_change"] - 50) < 1e-9 and abs(r["factors"][1]["part_of_change"]) < 1e-9)
r = n.factors([("people", 41000, 44000), ("share", 3.1, 2.6), ("worth", 40, 41)])
check("factors: parts add up", abs(sum(f["part_of_change"] for f in r["factors"]) - r["change"]) < 1e-6)
check("factors: no change", all(f["part_of_change"] == 0 for f in n.factors([("a", 2, 2), ("b", 3, 3)])["factors"]))

# what is refused, and what is read
check("unknown event", run("funnel", ev, "--steps", "sign,buy", "--within", 3)[0] == 2)
check("empty cell", run("balance", file("x.csv", "person,time,event\n,2026-01-01,use\n"), "--event", "use")[0] == 2)
check("mixed time zones", run("balance", file("z.csv", "person,time,event\nA,2026-01-01T10:00:00Z,use\nA,2026-01-02,use\n"), "--event", "use")[0] == 2)
check("other column names", run("cohorts", file("c.csv", "uid,ts,name\nA,2026-01-01T10:00:00Z,in\nA,2026-01-09T10:00:00Z,use\n"), "--columns", "uid,ts,name", "--start", "in", "--back", "use")[0] == 0)
for args in (("rhythm", rh, "--event", "use", "--watch", 50), ("depth", de, "--event", "use", "--days", 14), args + ("--by", "plan"), ("factors", "people 100 200", "share 3.1 2.6"), ("split", file("ok.csv", "group,base_1,hits_1,base_2,hits_2\na,10,2,10,3\nb,10,5,10,6\n")), ("size", "--people", 100, "--now", 50, "--to", 50, 55, 60, "--best", 58, "--need", 5),
             ("balance", bal, "--event", "use", "--every", 10, "--until", "2026-01-30"), ("funnel", fu, "--steps", "view,cart,pay", "--within", 7, "--by", "device")):
    check("text of %s" % args[0], run(*args)[0] == 0)

print("%d faults" % len(bad) if bad else "product_numbers.py: ALL PASSED")
for b in bad:
    print("  " + b)
sys.exit(bool(bad))
