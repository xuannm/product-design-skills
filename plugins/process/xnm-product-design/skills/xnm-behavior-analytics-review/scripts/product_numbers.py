#!/usr/bin/env python3
"""How a live product does, counted from an export: who comes back, who is gained and lost, where people stop, what moved a share, what a repair could bring.
Standard library only, no network, changes no file.

  python product_numbers.py rhythm events.csv --event order --watch 60
        how long until people do it a second time: the period in which "active" makes sense
  python product_numbers.py cohorts events.csv --start sign_up --back order --every 7 --periods 8 [--group month]
        of those who began, how many did it again in each period after their own start
  python product_numbers.py balance events.csv --event order --every 28
        people active in each period: kept, new, back after a pause, lost
  python product_numbers.py depth events.csv --event order --days 28
        on how many days people did it, and how much of the use hangs on a few
  python product_numbers.py activation events.csv --start sign_up --try "import>=1,share>=1,edit>=5" --first 7 --back edit --kept 28-56 [--by plan]
        which early act goes with staying, checked in the older and in the newer half of the people. A hypothesis, never a cause
  python product_numbers.py funnel events.csv --steps view,cart,pay --within 7 [--by device]
        people, not events; steps in this order, counted from the first step of each person
  python product_numbers.py split groups.csv
        why a share moved between two periods: the groups themselves, or who came. Columns: group,base_1,hits_1,base_2,hits_2
  python product_numbers.py factors "visitors 41000 44000" "share that buys 0.031 0.026" "worth of an order 40 41"
        a result that is a product of factors: how much of its change each one carries
  python product_numbers.py size --people 12000 --now 62 --to 64 67 70 [--then 40 50 60] [--best 71] [--need 400]
        what lifting one step could bring in a period: low, middle, high

events.csv holds one row for each event, with the columns person, time (2026-03-14 or 2026-03-14T10:22:00) and event; other names: --columns user_id,ts,name.
--until 2026-06-30 says up to when the export is complete; without it the last event in the file counts. Shares are given in per cent. --json gives the figures.
People whose time is not over yet are left out of a cell and never counted as lost.
What it cannot see: whether an event means what its name says, one person with two accounts, people who refused tracking, why anything happened.
Exit code: 0 calculated, 2 wrong call or unusable data.
"""
import argparse, csv, json, math, pathlib, re, sys
from datetime import datetime, timedelta, timezone


class Bad(ValueError):
    pass


# --- reading ----------------------------------------------------------------------------------------------------------------------
def rows_of(path):
    path = pathlib.Path(path)
    with path.open(encoding="utf-8-sig", newline="") as f:
        first = f.readline()
        f.seek(0)
        sign = "\t" if path.suffix.lower() == ".tsv" else ";" if first.count(";") > first.count(",") else ","
        reader = csv.DictReader(f, delimiter=sign)
        rows = list(reader)
    if not rows:
        raise Bad("no rows in %s" % path.name)
    return rows, reader.fieldnames


def moment(text):
    try:
        t = datetime.fromisoformat(text.strip().replace("Z", "+00:00"))
    except ValueError:
        raise Bad("not a time I can read: %r; write 2026-03-14 or 2026-03-14T10:22:00" % text)
    return t


def events_of(path, names="person,time,event", by=None):
    """[(person, time, event, group)], in order of time."""
    rows, there = rows_of(path)
    wanted = [n.strip() for n in names.split(",")]
    if len(wanted) != 3:
        raise Bad("--columns needs three names: person, time, event")
    for n in wanted + ([by] if by else []):
        if n not in there:
            raise Bad("no column %r; there are: %s" % (n, ", ".join(there)))
    out = []
    for i, r in enumerate(rows, 2):
        cells = [(r[n] or "").strip() for n in wanted]
        if "" in cells:
            raise Bad("line %d: person, time or event is empty; decide first what such rows are" % i)
        out.append((cells[0], moment(cells[1]), cells[2], (r[by] or "").strip() or "(empty)" if by else None))
    aware = {e[1].tzinfo is not None for e in out}
    if len(aware) > 1:
        raise Bad("some times have a time zone and some have none")
    if aware == {True}:
        out = [(p, t.astimezone(timezone.utc).replace(tzinfo=None), e, g) for p, t, e, g in out]
    return sorted(out, key=lambda e: e[1])


def up_to(events, until):
    """The events of the time in which the export is complete, and its end."""
    if not until:
        return events, events[-1][1]
    end = moment(until)
    if end.tzinfo:
        end = end.astimezone(timezone.utc).replace(tzinfo=None)
    if len(until.strip()) == 10:                            # a day counts to its end
        end += timedelta(days=1)
    events = [e for e in events if e[1] < end]
    if not events:
        raise Bad("no event before the end given")
    return events, end


def known(events, *names):
    there = {e[2] for e in events}
    for n in names:
        if n not in there:
            raise Bad("no event %r; there are: %s" % (n, ", ".join(sorted(there)[:20])))


def above_zero(**named):
    for n, v in named.items():
        if v <= 0:
            raise Bad("%s has to be above zero" % n)


# --- calculations: each gives a dictionary ------------------------------------------------------------------------------------------
def firsts(events, start):
    began = {}
    for p, t, e, _ in events:
        if e == start:
            began.setdefault(p, t)
    return began


def rhythm(events, event, watch=60, until=None):
    """Days from the first to the second day with the event, for people who were watched long enough."""
    above_zero(watch=watch)
    events, end = up_to(events, until)
    known(events, event)
    days = {}
    for p, t, e, _ in events:
        if e == event:
            days.setdefault(p, set()).add(t.date())
    began = firsts(events, event)
    ripe = [p for p in began if began[p] + timedelta(days=watch) <= end]
    if not ripe:
        raise Bad("nobody could be watched for %g days" % watch)
    gaps = []
    for p in ripe:
        d = sorted(days[p])
        if len(d) > 1 and (d[1] - d[0]).days <= watch:
            gaps.append((d[1] - d[0]).days)
    gaps.sort()
    at = lambda q: gaps[max(0, math.ceil(q * len(gaps)) - 1)] if gaps else None
    return {"event": event, "watched_days": watch, "people": len(ripe), "came_a_second_time": len(gaps), "half_within": at(.5), "eighty_of_100_within": at(.8), "ninety_of_100_within": at(.9)}


def depth(events, event, days=28, until=None):
    above_zero(days=days)
    events, end = up_to(events, until)
    known(events, event)
    if end - timedelta(days=days) < events[0][1].replace(hour=0, minute=0, second=0, microsecond=0):
        raise Bad("the file covers fewer than %d days" % days)
    on, times = {}, {}
    for p, t, e, _ in events:
        if e == event and t >= end - timedelta(days=days):
            on.setdefault(p, set()).add(t.date())
            times[p] = times.get(p, 0) + 1
    if not on:
        raise Bad("nobody did it in these days")
    order = sorted(times.values(), reverse=True)
    top = max(1, math.ceil(len(order) / 10))
    lengths = [min(len(d), days) for d in on.values()]
    return {"event": event, "days": days, "people": len(on), "people_by_number_of_days": {str(k): lengths.count(k) for k in sorted(set(lengths))},
            "middle_number_of_days": sorted(lengths)[(len(lengths) - 1) // 2], "top_tenth_people": top, "share_of_events_by_top_tenth": sum(order[:top]) / sum(order)}


def gap(x1, n1, x2, n2):
    """Difference of two shares with its 95 % interval (Agresti-Caffo)."""
    if not n1 or not n2:
        return None
    a, b = (x1 + 1) / (n1 + 2), (x2 + 1) / (n2 + 2)
    e = 1.959964 * math.sqrt(a * (1 - a) / (n1 + 2) + b * (1 - b) / (n2 + 2))
    return {"difference": x1 / n1 - x2 / n2, "low": max(-1.0, a - b - e), "high": min(1.0, a - b + e)}


def activation(events, start, tries, first, back, kept, until=None):
    """Early acts beside later use. The later window begins after the early one, and only people who were watched to its end count."""
    if not 0 < first <= kept[0] < kept[1]:
        raise Bad("the window of staying has to begin when the first days are over: --first 7 --kept 28-56")
    events, end = up_to(events, until)
    known(events, start, back, *(t[0] for t in tries))
    began = firsts(events, start)
    ripe = [p for p in began if began[p] + timedelta(days=kept[1]) <= end]
    if len(ripe) < 2:
        raise Bad("fewer than two people were watched for %g days" % kept[1])
    early, stayed, group = {}, set(), {}
    for p, t, e, g in events:
        if p in began and t >= began[p]:
            age = (t - began[p]).total_seconds() / 86400
            if e == start and p not in group:
                group[p] = g
            if age < first:
                early[(p, e)] = early.get((p, e), 0) + 1
            if e == back and kept[0] <= age < kept[1]:
                stayed.add(p)
    ripe.sort(key=lambda p: began[p])
    half = len(ripe) // 2

    def table(people, act, least):
        did = [p for p in people if early.get((p, act), 0) >= least]
        rest = [p for p in people if early.get((p, act), 0) < least]
        x, y = sum(p in stayed for p in did), sum(p in stayed for p in rest)
        return {"did": len(did), "did_and_stayed": x, "did_not": len(rest), "did_not_and_stayed": y, "gap": gap(x, len(did), y, len(rest))}
    out = []
    for act, least in tries:
        r = {"act": "%s at least %d times" % (act, least), **table(ripe, act, least), "older_half": table(ripe[:half], act, least)["gap"], "newer_half": table(ripe[half:], act, least)["gap"]}
        names = {group[p] for p in ripe}
        if names != {None}:
            r["groups"] = {g: table([p for p in ripe if group[p] == g], act, least) for g in sorted(names)}
        out.append(r)
    return {"start": start, "first_days": first, "back": back, "kept": list(kept), "people": len(ripe), "stayed": sum(p in stayed for p in ripe), "too_recent": len(began) - len(ripe), "acts": out}


def factors(items):
    """A product of factors, before and after. The change is divided by logarithms, so that the parts add up."""
    if len(items) < 2:
        raise Bad("at least two factors are needed")
    if any(v <= 0 for _, a, b in items for v in (a, b)):
        raise Bad("every factor has to be above zero before and after")
    a, b = math.prod(i[1] for i in items), math.prod(i[2] for i in items)
    whole = a if math.isclose(a, b) else (b - a) / math.log(b / a)
    return {"before": a, "after": b, "change": b - a, "factors": [{"factor": n, "before": x, "after": y, "ratio": y / x, "part_of_change": whole * math.log(y / x)} for n, x, y in items]}


def cohorts(events, start, back, every=7, periods=8, group="month", until=None):
    above_zero(every=every, periods=periods)
    events, end = up_to(events, until)
    known(events, start, back)
    began, did = firsts(events, start), {}
    for p, t, e, _ in events:
        if e == back and p in began and t >= began[p] and not (start == back and t == began[p]):
            did.setdefault(p, set()).add(int((t - began[p]).total_seconds() // (every * 86400)))

    def name(t):
        return t.strftime("%Y-%m") if group == "month" else (t - timedelta(days=t.weekday())).strftime("%Y-%m-%d")

    def line(people):
        cells = []
        for k in range(periods + 1):
            ripe = [p for p in people if began[p] + timedelta(days=every * (k + 1)) <= end]
            cells.append({"period": k, "of": len(ripe), "count": sum(k in did.get(p, ()) for p in ripe), "whole": len(ripe) == len(people)})
        return cells
    groups = {}
    for p, t in began.items():
        groups.setdefault(name(t), []).append(p)
    return {"start": start, "back": back, "every": every, "file_begins": str(events[0][1]), "complete_until": str(end),
            "groups": [{"began": g, "people": len(ps), "cells": line(ps)} for g, ps in sorted(groups.items())], "all": {"people": len(began), "cells": line(list(began))}}


def balance(events, event, every=28, until=None):
    above_zero(every=every)
    events, end = up_to(events, until)
    known(events, event)
    first, times = events[0][1], [(p, t) for p, t, e, _ in events if e == event]
    count = int((end - first).total_seconds() // (every * 86400))
    if count < 3:
        raise Bad("the file covers fewer than three whole periods of %g days; take a shorter period or a longer export" % every)
    active = [set() for _ in range(count)]
    before, begin = set(), end - timedelta(days=every * count)          # seen before the first whole period
    for p, t in times:
        if t < begin:
            before.add(p)
        else:
            active[min(count - 1, int((t - begin).total_seconds() // (every * 86400)))].add(p)
    seen, out = before | active[0], []
    for i in range(1, count):
        now, last = active[i], active[i - 1]
        new = now - seen
        out.append({"ends": str(end - timedelta(days=every * (count - 1 - i))), "active": len(now), "kept": len(now & last), "new": len(new),
                    "back_after_a_pause": len(now - last - new), "lost": len(last - now), "active_before": len(last)})
        seen |= now
    return {"event": event, "every": every, "file_begins": str(first), "periods": out}


def funnel(events, steps, within, by=None, until=None):
    above_zero(within=within)
    if len(steps) < 2 or len(set(steps)) != len(steps):
        raise Bad("at least two different steps are needed")
    events, end = up_to(events, until)
    known(events, *steps)
    span = timedelta(days=within)
    mine = {}
    for p, t, e, g in events:
        if e in steps:
            mine.setdefault(p, []).append((t, e, g))
    reached, groups, young, outside = {}, {}, 0, 0
    for p, list_ in mine.items():
        first = next(((t, g) for t, e, g in list_ if e == steps[0]), None)
        if not first:
            outside += any(e == steps[-1] for _, e, _ in list_)
            continue
        if first[0] + span > end:
            young += 1
            continue
        window = [(t, e) for t, e, _ in list_ if first[0] <= t <= first[0] + span]
        depth, at = 1, first[0]
        for s in steps[1:]:
            hit = next((t for t, e in window if e == s and t >= at), None)
            if hit is None:
                break
            depth, at = depth + 1, hit
        reached[p] = (depth, {e for _, e in window})
        groups.setdefault(first[1], []).append(p)
    if not reached:
        raise Bad("nobody has had the whole %g days yet" % within)

    def line(people):
        return [sum(reached[p][0] > i for p in people) for i in range(len(steps))]
    finished = [p for p in reached if steps[-1] in reached[p][1]]
    out = {"steps": steps, "within": within, "people": line(list(reached)), "too_recent": young, "reached_the_end_without_the_first_step": outside,
           "reached_the_end": len(finished), "of_these_without": {s: sum(s not in reached[p][1] for p in finished) for s in steps[1:-1]}}
    if by:
        out["by"], out["groups"] = by, {str(g): line(ps) for g, ps in sorted(groups.items(), key=lambda x: -len(x[1]))}
    return out


def split(rows):
    """Parts of the change of a share: inside the groups, and by who came. They add up exactly."""
    n1, n2 = sum(r[1] for r in rows), sum(r[3] for r in rows)
    if len(rows) < 2 or len({r[0] for r in rows}) != len(rows):
        raise Bad("at least two groups are needed, each once")
    for g, b1, h1, b2, h2 in rows:
        if not (0 <= h1 <= b1 and 0 <= h2 <= b2):
            raise Bad("group %r: hits have to lie between 0 and the base" % g)
    if not n1 or not n2:
        raise Bad("one of the two periods is empty")
    t1, t2 = sum(r[2] for r in rows) / n1, sum(r[4] for r in rows) / n2
    middle, out = (t1 + t2) / 2, []
    for g, b1, h1, b2, h2 in rows:
        if not b1 and not b2:
            continue
        r1 = h1 / b1 if b1 else h2 / b2                     # a group that is new or gone changes who came, not how a group behaves
        r2 = h2 / b2 if b2 else r1
        s1, s2 = b1 / n1, b2 / n2
        out.append({"group": g, "share_of_base_1": s1, "share_of_base_2": s2, "rate_1": r1 if b1 else None, "rate_2": r2 if b2 else None,
                    "inside": (s1 + s2) / 2 * (r2 - r1), "who_came": (s2 - s1) * ((r1 + r2) / 2 - middle)})
    moves = [r["rate_2"] - r["rate_1"] for r in out if None not in (r["rate_1"], r["rate_2"])]
    change = t2 - t1
    against = bool(moves) and change != 0 and all(m * change <= 0 for m in moves) and any(m * change < 0 for m in moves)
    return {"rate_1": t1, "rate_2": t2, "change": change, "inside": sum(r["inside"] for r in out), "who_came": sum(r["who_came"] for r in out),
            "total_runs_against_every_group": against, "groups": sorted(out, key=lambda r: -abs(r["inside"] + r["who_came"]))}


def size(people, now, to, then=None, best=None, need=None):
    then = then or [100.0]
    above_zero(people=people)
    if len(to) != 3 or len(then) not in (1, 3):
        raise Bad("give low, middle and high: --to 64 67 70, and one or three values for --then")
    if any(not 0 <= v <= 100 for v in [now, *to, *then] + ([best] if best is not None else [])):
        raise Bad("shares lie between 0 and 100 per cent")
    if sorted(to) != to or sorted(then) != then:
        raise Bad("low, middle and high have to rise")
    then = then * 3 if len(then) == 1 else then
    gain = lambda t, d: people * (t - now) * d / 1e4
    out = {"low": gain(to[0], then[0]), "middle": gain(to[1], then[1]), "high": gain(to[2], then[2]),
           "width_from": {"the lift": gain(to[2], then[1]) - gain(to[0], then[1]), "what follows": gain(to[1], then[2]) - gain(to[1], then[0])}}
    if best is not None:
        out["if_all_were_like_the_best_group"] = gain(best, then[1])
        out["high_goes_beyond_the_best_group"] = to[2] > best
    if need is not None:
        if not then[1]:
            raise Bad("nothing follows from the step, so no lift is enough")
        wanted = now + need * 1e4 / (people * then[1])
        out["share_needed"] = wanted if wanted <= 100 else None
    return out


# --- output -------------------------------------------------------------------------------------------------------------------------
def pc(a, b):
    return "%.1f %%" % (100 * a / b) if b else "–"


def lines_of(kind, r):
    if kind == "cohorts":
        ks = range(len(r["all"]["cells"]))
        yield "Did %r again, by period of %g days after the own %r. Period 0 is the first one." % (r["back"], r["every"], r["start"])
        yield "began | people | " + " | ".join(str(k) for k in ks)
        for g in r["groups"]:
            yield "%s | %d | %s" % (g["began"], g["people"], " | ".join(pc(c["count"], c["of"]) if c["whole"] else "open" for c in g["cells"]))
        yield "all whose time is over | %d | %s" % (r["all"]["people"], " | ".join("%s of %d" % (pc(c["count"], c["of"]), c["of"]) for c in r["all"]["cells"]))
        yield "open: not everybody of this group has had the time yet. In the last line the people differ from cell to cell: compare groups down a column, not this line with itself."
        yield "The file begins %s and is taken as complete until %s. Who began before that is unknown here and may look new." % (r["file_begins"], r["complete_until"])
        if r["start"] == r["back"]:
            yield "Start and return are the same event, so period 0 counts only a second time within the first period."
    elif kind == "rhythm":
        yield "%d people were watched for %g days after their first %r; %s did it on a second day." % (r["people"], r["watched_days"], r["event"], "%d (%s)" % (r["came_a_second_time"], pc(r["came_a_second_time"], r["people"])))
        if r["half_within"] is not None:
            yield "Of those, half within %d days, 80 of 100 within %d, 90 of 100 within %d." % (r["half_within"], r["eighty_of_100_within"], r["ninety_of_100_within"])
            if r["eighty_of_100_within"] > r["watched_days"] / 2:
                yield "The 80 lie late in the time watched: watch longer, the true rhythm may be slower."
        yield "Only people who came back are in these days. The rhythm of the task itself is asked of people, not read here."
    elif kind == "depth":
        yield "%d people with %r in the last %d days; the middle one on %d day(s)" % (r["people"], r["event"], r["days"], r["middle_number_of_days"])
        yield "days: people | " + " | ".join("%s: %d" % x for x in r["people_by_number_of_days"].items())
        yield "The most active tenth (%d people) did %s of it." % (r["top_tenth_people"], "%.0f %%" % (100 * r["share_of_events_by_top_tenth"]))
    elif kind == "activation":
        span = lambda g: "–" if not g else "%+.1f points (%+.1f to %+.1f)" % (100 * g["difference"], 100 * g["low"], 100 * g["high"])
        yield "%d people, watched to day %g after %r; %d (%s) did %r in days %g to %g. Not yet watched long enough: %d." % (r["people"], r["kept"][1], r["start"], r["stayed"], pc(r["stayed"], r["people"]), r["back"], r["kept"][0], r["kept"][1], r["too_recent"])
        yield "act in the first %g days | did it | stayed of these | stayed of the others | difference | part of all who stayed" % r["first_days"]
        for a in r["acts"]:
            yield "%s | %d (%s) | %s | %s | %s | %s" % (a["act"], a["did"], pc(a["did"], r["people"]), pc(a["did_and_stayed"], a["did"]), pc(a["did_not_and_stayed"], a["did_not"]), span(a["gap"]), pc(a["did_and_stayed"], r["stayed"]))
            yield "   older half %s · newer half %s" % (span(a["older_half"]), span(a["newer_half"]))
            for g, t in a.get("groups", {}).items():
                yield "   %s: %s of %d · %s of %d · %s" % (g, pc(t["did_and_stayed"], t["did"]), t["did"], pc(t["did_not_and_stayed"], t["did_not"]), t["did_not"], span(t["gap"]))
        if len(r["acts"]) > 1:
            yield "%d acts were tried. The best of many looks better than it is: trust only what holds in both halves." % len(r["acts"])
        yield "Keen people do more and stay longer. This does not show that leading others to the act makes them stay."
    elif kind == "factors":
        yield "From %.6g to %.6g: %+.6g" % (r["before"], r["after"], r["change"])
        yield "factor | before | after | times | part of the change"
        for f in r["factors"]:
            yield "%s | %g | %g | %.3f | %+.6g" % (f["factor"], f["before"], f["after"], f["ratio"], f["part_of_change"])
        yield "Right only if the factors really multiply to the result. It says where the change sits, not why."
    elif kind == "balance":
        yield "People with %r in periods of %g days" % (r["event"], r["every"])
        yield "period ends | active | kept | new | back after a pause | lost | kept of those before"
        for p in r["periods"]:
            yield "%s | %d | %d | %d | %d | %d | %s" % (p["ends"][:10], p["active"], p["kept"], p["new"], p["back_after_a_pause"], p["lost"], pc(p["kept"], p["active_before"]))
        yield "New means not seen before in this file, which begins %s: the first lines count old customers as new." % r["file_begins"][:10]
    elif kind == "funnel":
        def one(name, n):
            return "%s | %s" % (name, " | ".join("%d (%s, step %s)" % (v, pc(v, n[0]), pc(v, n[i - 1])) if i else str(v) for i, v in enumerate(n)))
        yield "People who got this far within %g days of their first %r" % (r["within"], r["steps"][0])
        yield "group | " + " | ".join(r["steps"])
        yield one("all", r["people"])
        for g, n in r.get("groups", {}).items():
            yield one(g, n)
        yield "Left out, time not over: %d. Reached the end without the first step: %d." % (r["too_recent"], r["reached_the_end_without_the_first_step"])
        for s, n in r["of_these_without"].items():
            if n:
                yield "%d of %d who reached the end never had %r: it can be skipped, or it is not always recorded. The loss there is no real loss." % (n, r["reached_the_end"], s)
    elif kind == "split":
        p = lambda v: "%+.2f points" % (100 * v)
        yield "From %.2f %% to %.2f %%: %s" % (100 * r["rate_1"], 100 * r["rate_2"], p(r["change"]))
        yield "inside the groups: %s · by who came: %s" % (p(r["inside"]), p(r["who_came"]))
        yield "group | share of base | rate | inside | who came"
        rate = lambda v: "–" if v is None else "%.1f %%" % (100 * v)
        for g in r["groups"]:
            yield "%s | %s to %s | %s to %s | %s | %s" % (g["group"], rate(g["share_of_base_1"]), rate(g["share_of_base_2"]), rate(g["rate_1"]), rate(g["rate_2"]), p(g["inside"]), p(g["who_came"]))
        if r["total_runs_against_every_group"]:
            yield "The total moves against every single group. Report the groups, not the total."
        yield "This divides the change by the groups given. Another division gives another picture, and none of them says why."
    else:
        n = lambda v: "{:,.0f}".format(v).replace(",", " ")
        yield "More people with the result in a period: low %s · middle %s · high %s" % (n(r["low"]), n(r["middle"]), n(r["high"]))
        wide = r["width_from"]
        if max(wide.values()) > 0:
            yield "Most of the width comes from %s: find that out first." % max(wide, key=wide.get)
        if "if_all_were_like_the_best_group" in r:
            yield "If everybody were like the best group: %s. A ceiling to compare with, no forecast." % n(r["if_all_were_like_the_best_group"])
            if r["high_goes_beyond_the_best_group"]:
                yield "The high value goes beyond the best group there is. Say why that should be possible."
        if "share_needed" in r:
            yield "To bring what is needed, the step has to reach %s." % ("%.1f %%" % r["share_needed"] if r["share_needed"] is not None else "more than 100 %: it cannot")
        if r["low"] <= 0:
            yield "The low case brings nothing or a loss: say so beside the middle one."
        yield "Holds only for the figures put in. Low and high are chosen by somebody and are no confidence interval."


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="kind", required=True)

    def add(name, file=True):
        p = sub.add_parser(name)
        if file:
            p.add_argument("file")
        if file and name != "split":
            p.add_argument("--columns", default="person,time,event")
            p.add_argument("--until")
        p.add_argument("--json", action="store_true")
        return p
    p = add("cohorts")
    p.add_argument("--start", required=True)
    p.add_argument("--back", required=True)
    p.add_argument("--every", type=float, default=7)
    p.add_argument("--periods", type=int, default=8)
    p.add_argument("--group", choices=("week", "month"), default="month")
    p = add("rhythm")
    p.add_argument("--event", required=True)
    p.add_argument("--watch", type=float, default=60)
    p = add("depth")
    p.add_argument("--event", required=True)
    p.add_argument("--days", type=int, default=28)
    p = add("activation")
    p.add_argument("--start", required=True)
    p.add_argument("--try", dest="acts", required=True)
    p.add_argument("--first", type=float, required=True)
    p.add_argument("--back", required=True)
    p.add_argument("--kept", required=True)
    p.add_argument("--by")
    p = add("factors", file=False)
    p.add_argument("items", nargs="+")
    p = add("balance")
    p.add_argument("--event", required=True)
    p.add_argument("--every", type=float, default=28)
    p = add("funnel")
    p.add_argument("--steps", required=True)
    p.add_argument("--within", type=float, required=True)
    p.add_argument("--by")
    add("split")
    p = add("size", file=False)
    p.add_argument("--people", type=float, required=True)
    p.add_argument("--now", type=float, required=True)
    p.add_argument("--to", type=float, nargs="+", required=True)
    p.add_argument("--then", type=float, nargs="+")
    p.add_argument("--best", type=float)
    p.add_argument("--need", type=float)
    a = ap.parse_args(argv)
    try:
        if a.kind == "cohorts":
            r = cohorts(events_of(a.file, a.columns), a.start, a.back, a.every, a.periods, a.group, a.until)
        elif a.kind == "rhythm":
            r = rhythm(events_of(a.file, a.columns), a.event, a.watch, a.until)
        elif a.kind == "depth":
            r = depth(events_of(a.file, a.columns), a.event, a.days, a.until)
        elif a.kind == "activation":
            tries, kept = [re.fullmatch(r"\s*(.+?)\s*(?:>=\s*([1-9]\d*))?\s*", x) for x in a.acts.split(",")], re.fullmatch(r"([\d.]+)-([\d.]+)", a.kept)
            if not all(tries) or not kept:
                raise Bad("write --try \"import>=1,edit>=5\" and --kept 28-56")
            r = activation(events_of(a.file, a.columns, a.by), a.start, [(m.group(1), int(m.group(2) or 1)) for m in tries], a.first, a.back, tuple(map(float, kept.groups())), a.until)
        elif a.kind == "factors":
            found = [re.fullmatch(r"(.+?)\s+([\d.]+)\s+([\d.]+)", x.strip()) for x in a.items]
            if not all(found):
                raise Bad("write each factor as \"name before after\", with 1000.5 and not 1,000.5")
            r = factors([(m.group(1), float(m.group(2)), float(m.group(3))) for m in found])
        elif a.kind == "balance":
            r = balance(events_of(a.file, a.columns), a.event, a.every, a.until)
        elif a.kind == "funnel":
            r = funnel(events_of(a.file, a.columns, a.by), [s.strip() for s in a.steps.split(",")], a.within, a.by, a.until)
        elif a.kind == "split":
            rows, there = rows_of(a.file)
            wanted = ["group", "base_1", "hits_1", "base_2", "hits_2"]
            if set(wanted) - set(there):
                raise Bad("the columns have to be: %s" % ", ".join(wanted))
            try:
                r = split([(x["group"], *(int(x[c]) for c in wanted[1:])) for x in rows])
            except (TypeError, ValueError) as e:
                raise e if isinstance(e, Bad) else Bad("bases and hits have to be whole numbers without separators")
        else:
            r = size(a.people, a.now, a.to, a.then, a.best, a.need)
    except (Bad, OSError, UnicodeDecodeError) as e:
        print("Not calculated: %s" % e, file=sys.stderr)
        return 2
    print(json.dumps(r, indent=1) if a.json else "\n".join(lines_of(a.kind, r)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
