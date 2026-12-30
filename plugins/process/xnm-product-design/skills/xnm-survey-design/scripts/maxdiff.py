#!/usr/bin/env python3
"""MaxDiff (best-worst scaling): balanced sets, and count scores with intervals. Standard library only, no network.

  python maxdiff.py design items.txt --out design.csv [--per-set 4] [--times 3] [--versions 10]      one item a line; writes the sets
  python maxdiff.py score design.csv answers.csv [--by group] [--json]                               scores each item

answers.csv: one row for each person and set, columns person, version, set, best, worst (item IDs such as M01), and any column to compare groups by.
Score of an item for one person = (times best - times worst) / times shown, from -1 to 1; then the mean over people, with its interval.
The score compares the items of this list with each other. It does not say whether people want any of them.
What it cannot see: who was asked, whether an item was understood. For scores of single people or segments found in the data a hierarchical Bayes model is needed.
Exit code: 0 done, 2 wrong call or unusable data.
"""
import argparse, collections, csv, itertools, json, math, pathlib, random, sys
from statistics import NormalDist, mean, stdev

LEAST = 10                   # people below which no interval is given


class Bad(ValueError):
    pass


# --- the sets -------------------------------------------------------------------------------------------------------------------
def one_version(k, m, sets, seen, pairs, rnd):
    """One questionnaire: every item as often as the others, give or take one; pairs that met least are put together."""
    mine, out = [0] * k, []
    near = collections.Counter()
    for _ in range(sets):
        chosen = []
        while len(chosen) < m:
            free = [i for i in range(k) if i not in chosen]
            few = min(mine[i] for i in free)
            free = [i for i in free if mine[i] == few]
            chosen.append(min(free, key=lambda i: (sum(near[frozenset((i, j))] for j in chosen), sum(pairs[frozenset((i, j))] for j in chosen), seen[i], rnd.random())))
            mine[chosen[-1]] += 1
        for p in itertools.combinations(chosen, 2):
            near[frozenset(p)] += 1
        out.append(chosen)
    return out, mine, near


def linked(sets, k):
    """Can every item be compared with every other one, directly or by way of others?"""
    reach, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for s in sets:
            if i in s:
                todo += [j for j in s if j not in reach]
                reach |= set(s)
    return len(reach) == k


def design(k, m, times, versions, seed=1, tries=60):
    if not 3 <= m <= 6:
        raise Bad("3 to 6 items in a set; 4 or 5 is usual")
    if 2 * m > k:
        raise Bad("%d items in a set of %d in all: a set should hold at most half of the items. With fewer than about 8 items a plain ranking does" % (m, k))
    if times < 1 or not 1 <= versions <= 200:
        raise Bad("each item at least once for each person, and 1 to 200 versions")
    rnd, sets = random.Random(seed), math.ceil(k * times / m)
    seen, pairs, place, out = [0] * k, collections.Counter(), collections.Counter(), []
    for _ in range(versions):
        best = None
        for _ in range(tries):
            got = one_version(k, m, sets, seen, pairs, rnd)
            if not linked(got[0], k):
                continue
            rank = (max(got[2].values()), sum((pairs[p] + n) ** 2 for p, n in got[2].items()), sum((seen[i] + n) ** 2 for i, n in enumerate(got[1])))
            if best is None or rank < best[0]:
                best = (rank, got)
        if best is None:
            raise Bad("the items cannot be linked with so few sets; show each item more often")
        chosen, mine, near = best[1]
        rnd.shuffle(chosen)
        for s in chosen:                                   # every item about as often in each place
            free, line = list(range(m)), [None] * m
            for i in sorted(s, key=lambda i: rnd.random()):
                at = min(free, key=lambda p: (place[i, p], rnd.random()))
                free.remove(at)
                line[at] = i
                place[i, at] += 1
            s[:] = line
        for i, n in enumerate(mine):
            seen[i] += n
        pairs.update(near)
        out.append(chosen)
    all_pairs = [pairs[frozenset(p)] for p in itertools.combinations(range(k), 2)]
    return out, {"items": k, "in a set": m, "sets for each person": sets, "versions": versions, "shown in all versions": [min(seen), max(seen)], "pairs meet": [min(all_pairs), max(all_pairs)]}


# --- the scores -----------------------------------------------------------------------------------------------------------------
def t_quantile(p, df):
    """Student's t from the normal quantile (Cornish-Fisher expansion); good to about 0.005 from 9 degrees of freedom on."""
    z = NormalDist().inv_cdf(p)
    return z + (z ** 3 + z) / (4 * df) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / (96 * df ** 2) + (3 * z ** 7 + 19 * z ** 5 + 17 * z ** 3 - 15 * z) / (384 * df ** 3)


def table(path):
    with pathlib.Path(path).open(encoding="utf-8-sig", newline="") as f:
        first = f.readline()
        f.seek(0)
        rows = list(csv.DictReader(f, delimiter="\t" if "\t" in first else ";" if first.count(";") > first.count(",") else ","))
    return [{(k or "").strip().casefold(): (v or "").strip() if not isinstance(v, list) else "" for k, v in r.items()} for r in rows]


def read_design(path):
    rows = table(path)
    if not rows or not {"version", "set", "place", "item", "text"} <= set(rows[0]):
        raise Bad("the design needs the columns version, set, place, item, text, as this script writes them")
    sets, text = collections.defaultdict(list), {}
    for r in rows:
        sets[r["version"], r["set"]].append(r["item"])
        text[r["item"]] = r["text"]
    return dict(sets), text


def by_chance(sets, rnd, rounds=400):
    """Spread of scores that somebody reaches who clicks anywhere: the value that 95 of 100 such people stay below."""
    out = []
    for _ in range(rounds):
        n = collections.Counter()
        for s in sets:
            a, b = rnd.sample(s, 2)
            n[a] += 1
            n[b] -= 1
        out.append(sum(v * v for v in n.values()))
    return sorted(out)[int(0.95 * rounds) - 1]


def people(sets, rows, by=None):
    need = {"person", "version", "set", "best", "worst"} | ({by} if by else set())
    if not rows or not need <= set(rows[0]):
        raise Bad("the answers need the columns %s" % ", ".join(sorted(need)))
    versions = collections.defaultdict(dict)
    for (v, s), items in sets.items():
        versions[v][s] = items
    got, group = collections.defaultdict(dict), {}
    for n, r in enumerate(rows, 2):
        p, key = r["person"], (r["version"], r["set"])
        if not p:
            raise Bad("line %d: no person" % n)
        if key not in sets:
            raise Bad("line %d: version %s, set %s is not in the design" % (n, *key))
        if got[p] and next(iter(got[p]))[0] != key[0]:
            raise Bad("line %d: %s has answers from two versions; is this one person?" % (n, p))
        if key in got[p]:
            raise Bad("line %d: %s answered set %s twice" % (n, p, key[1]))
        if by:
            if group.setdefault(p, r[by]) != r[by]:
                raise Bad("line %d: %s is in two groups" % (n, p))
        if not r["best"] or not r["worst"]:
            continue
        for x in (r["best"], r["worst"]):
            if x not in sets[key]:
                raise Bad("line %d: %s was not shown in this set" % (n, x))
        if r["best"] == r["worst"]:
            raise Bad("line %d: the same item is best and worst" % n)
        got[p][key] = (r["best"], r["worst"])
    full, part, flat, rnd, limit = {}, [], [], random.Random(1), {}
    for p in dict.fromkeys(r["person"] for r in rows):
        v = next(iter(got[p]))[0] if got[p] else None
        if v is None or len(got[p]) < len(versions[v]):
            part.append(p)
            continue
        shown, net, best, worst = collections.Counter(i for s in versions[v].values() for i in s), collections.Counter(), collections.Counter(), collections.Counter()
        for b, w in got[p].values():
            net[b] += 1
            net[w] -= 1
            best[b] += 1
            worst[w] += 1
        if v not in limit:
            limit[v] = by_chance(list(versions[v].values()), rnd)
        if sum(x * x for x in net.values()) <= limit[v]:
            flat.append(p)
        full[p] = {"score": {i: net[i] / shown[i] for i in shown}, "shown": shown, "best": best, "worst": worst, "group": group.get(p, "")}
    return full, part, flat


def score(full, items, confidence=95):
    n, k = len(full), len(items)
    if n < 2:
        raise Bad("no scores from fewer than two people with complete answers")
    values = {i: [p["score"][i] for p in full.values() if i in p["score"]] for i in items}
    if any(len(v) < n for v in values.values()):
        raise Bad("not everybody saw every item, so people cannot be compared item by item")
    width = lambda v, share: t_quantile(1 - share / 2, n - 1) * stdev(v) / math.sqrt(n)
    a, rows = 1 - confidence / 100, []
    order = sorted(items, key=lambda i: -mean(values[i]))
    for r, i in enumerate(order, 1):
        m, shown = mean(values[i]), sum(p["shown"][i] for p in full.values())
        row = {"rank": r, "item": i, "score": m, "best": sum(p["best"][i] for p in full.values()) / shown, "worst": sum(p["worst"][i] for p in full.values()) / shown, "low": None, "high": None, "not told apart from": None}
        if n >= LEAST:
            h = width(values[i], a)
            row["low"], row["high"] = max(-1.0, m - h), min(1.0, m + h)
            tied = []
            for j in order:
                if j != i:
                    d = [x - y for x, y in zip(values[i], values[j])]
                    if abs(mean(d)) <= width(d, a / (k * (k - 1) / 2)):       # all pairs are looked at, so each has to pass a stricter limit
                        tied.append(j)
            row["not told apart from"] = tied
        rows.append(row)
    return rows


def show(rows, text, n, confidence):
    lines = ["%d people" % n]
    for r in rows:
        lines.append("%2d. %s %+.2f%s  best %2.0f %%, worst %2.0f %% of the times shown  %s" % (r["rank"], r["item"], r["score"], "" if r["low"] is None else " (%+.2f to %+.2f)" % (r["low"], r["high"]), 100 * r["best"], 100 * r["worst"], text[r["item"]]))
        if r["not told apart from"]:
            lines.append("      not told apart from: %s" % ", ".join(r["not told apart from"]))
    lines.append("Fewer than %d people: no interval and no order to rely on." % LEAST if n < LEAST else "In brackets the %g %% interval, chance alone. Pairs are compared more strictly, since there are many of them." % confidence)
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    p = sub.add_parser("design")
    p.add_argument("items")
    p.add_argument("--out", required=True)
    for name, value in (("--per-set", 4), ("--times", 3), ("--versions", 10), ("--seed", 1)):
        p.add_argument(name, type=int, default=value)
    p = sub.add_parser("score")
    p.add_argument("design")
    p.add_argument("answers")
    p.add_argument("--by")
    p.add_argument("--confidence", type=float, default=95)
    p.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.do == "design":
            texts = [x.strip() for x in pathlib.Path(a.items).read_text(encoding="utf-8-sig").splitlines() if x.strip()]
            if len({x.casefold() for x in texts}) < len(texts):
                raise Bad("an item stands twice in the list")
            if pathlib.Path(a.out).exists():
                raise Bad("%s exists already; it is not written over, since answers may belong to it" % a.out)
            made, facts = design(len(texts), a.per_set, a.times, a.versions, a.seed)
            with pathlib.Path(a.out).open("w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["version", "set", "place", "item", "text"])
                for v, sets in enumerate(made, 1):
                    for s, line in enumerate(sets, 1):
                        for at, i in enumerate(line, 1):
                            w.writerow([v, s, at, "M%02d" % (i + 1), texts[i]])
            for k, v in facts.items():
                print("%s: %s" % (k, v if not isinstance(v, list) else "%d times" % v[0] if v[0] == v[1] else "%d to %d times" % tuple(v)))
            if facts["pairs meet"][0] == 0:
                print("Some pairs never meet. More versions help.")
            if facts["sets for each person"] > 15:
                print("More than 15 sets tire people. Fewer items, or five in a set.")
            return 0
        if not 50 <= a.confidence < 100:
            raise Bad("the confidence has to lie between 50 and 100 per cent")
        sets, text = read_design(a.design)
        by = a.by.strip().casefold() if a.by else None
        full, part, flat = people(sets, table(a.answers), by)
        groups = {"": full}
        if by:
            groups.update({g or "(none)": {p: v for p, v in full.items() if v["group"] == g} for g in sorted({v["group"] for v in full.values()})})
        out = {g: score(f, list(text), a.confidence) for g, f in groups.items() if len(f) >= 2}
        if not out:
            raise Bad("fewer than two people with complete answers")
        if a.json:
            print(json.dumps({"people": {g: len(groups[g]) for g in out}, "incomplete": part, "like chance": flat, "scores": out}, indent=1, ensure_ascii=False))
        else:
            for g, rows in out.items():
                print(("\n%s = %s: " % (a.by, g) if g else "") + show(rows, text, len(groups[g]), a.confidence))
            print("\nLeft out, answers incomplete: %d" % len(part))
            print("Answers that look like clicking anywhere, still counted: %d%s. They may also be people to whom the items are all the same. Calculate once without them and say whether the order changes." % (len(flat), " (%s)" % ", ".join(flat[:20]) + ("…" if len(flat) > 20 else "") if flat else ""))
            print("The scores compare these items with each other; the last may still be wanted, the first may not be worth building.")
    except (Bad, OSError, UnicodeDecodeError, csv.Error) as e:
        print("Not done: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
