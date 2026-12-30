# xnm-survey-design

> Design or review a survey for product research. Use when the team needs numbers from many people: how many, how often, how satisfied, or which items of a list matter most and least (MaxDiff, best-worst scaling). Not for understanding reasons in depth (use xnm-user-interviews) or for finding usability problems (use xnm-usability-test-plan).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Survey Design

Use when the question is "how many" or "how much" and the people can report the answer accurately about themselves. A survey measures what people say; it cannot observe behaviour and is poor at explaining why.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), find each pack, `xnm-<industry>-pack` or a file the user attached, and apply its `references/xnm-survey-design.md`, or else its `references/domain-brief.md`, on top: the stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should check. Ask once if the industry is unclear and would change the result.

## The answer
- The result first, then what to do first, in the user's language and the form asked for. The template is for a full report; otherwise leave out what is empty or only shows the work.
- Nothing wrong: say so plainly. An optional check does not hold up a yes.
- Always in: the evidence, risks to safety, privacy or money, contradictions, and what could not be judged.

## Inputs
- The decision to inform and the few numbers that would change it.
- The population, how it can be reached, and the expected response rate.
- Where the survey sits in the product cycle (before design, during testing, after release).

## Process
1. **Method check.** For each thing to be learned, can people report it about themselves? "Why" goes to interviews, "can they use it" to a test, what a log already holds to the log.
2. **Analysis first.** For every question: how the answer is analysed and which decision it feeds. No use, no question.
3. **Questions.** Order: screening, behaviour, attitude, personal details last unless they decide who takes part. An open question on a topic stands before the closed ones that would name the answers. As short as the decisions allow; state the expected time.
   Which of many items matter most: people rate nearly everything as important. From about 8 items on, let them choose the most and the least important in small sets: `references/maxdiff.md`, sets and scores with `scripts/maxdiff.py`.
4. **Sampling.** Who is invited, how, and what bias that brings: `choosing-people.md` in the references of `xnm-discovery-plan`. The size for the precision wanted, per group if groups are compared, calculated with `xnm-ux-statistics` and set against how many will answer.
5. **Pilot** with a few people from the population: let them say in their own words what each question asks and how they came to their answer. Revise. If the options of a closed question are a guess, ask it openly in the pilot and take them from the answers.
6. **Analysis plan.** Tables per question, cross-tabs named in advance, how open answers will be coded (`xnm-qualitative-analysis`).

## Rules for questions
| Code | Rule | Weak | Strong |
|---|---|---|---|
| SUR-01 | One idea per question | "Rate the speed and accuracy of results." | Two questions |
| SUR-02 | Neutral wording that still measures the same thing: useful stays useful and does not become easy | "How useful do you find our improved search?" | "How useful or not useful is the search for what you need to do?" |
| SUR-03 | Options complete, not overlapping, with "none" or "does not apply" where real | "Which device do you use?" Phone / Laptop | …plus Tablet, Other, "I don't use it" |
| SUR-04 | Scales balanced, labelled, the same way throughout | Excellent / Very good / Good / Fair | Very difficult / Difficult / Neither / Easy / Very easy |
| SUR-05 | A specific short period or the last occasion | "How many times did you contact support last year?" | "In the last 30 days, did you contact support?" then how many times |
| SUR-06 | An answer about the future is no forecast | "Would you use it?" as demand | What they did, paid or gave up last time |
| SUR-07 | Nothing required that people may not know or want to say | Income, required | "Prefer not to say" |
| SUR-08 | Standard instruments (SUS, NPS, SEQ) unchanged, or not called by those names | SUS with eight items | All ten, word for word |
| SUR-09 | Personal data only when needed, with the purpose | Date of birth "for statistics" | Age group, and what it is for |
| SUR-10 | The general rating before the particular ones; nothing earlier names the answer to a later question | Ten complaints, then "How satisfied are you?" | The rating first |
| SUR-11 | Where one answer looks better (health, money, diligence), both are made acceptable | "Do you read the terms?" | "Some people read them, others skip them. What did you do last time?" |
| SUR-12 | Ask about the thing itself, not for agreement with a statement: people tend to agree. A standard instrument keeps its form | "The app is easy to use. Agree?" | "How easy or difficult is the app to use?" |
| SUR-13 | Options without a natural order change place from person to person; scales keep theirs | The same brand always first | Order drawn for each person |
| SUR-14 | To measure change, the words, the place in the questionnaire, the way of asking and the group stay the same | A better wording in the second wave | The old one kept; the new one beside it once |

## Analysing results that are provided
Check completion, speeders and straight-lining. Sample size and response rate stand with every figure, ranges beside point values, the whole distribution rather than only a mean. Weak differences are labelled so, and nothing is said about people who were not sampled: "62% of the 214 newsletter subscribers who answered (9% response rate) chose dark mode; subscribers are not typical of all customers", not "customers want dark mode (62%)". To be read beside other data: `xnm-research-synthesis`, with the exact question, who was invited and who answered.

Those who gave up before the question, answers that sound good, and memory: signs and checks in `biases.md` in the references of `xnm-research-review`.

When reviewing a questionnaire, change only what breaks a rule, and say which questions can stay. A corrected question still measures what the decision needs; if the old one measured the wrong thing, say so and name the change.

## Output
```
# Survey – <topic> – <date>
## Decision to inform · what a survey can and cannot answer here
## Questionnaire (question, type, options, why it is asked, how it is analysed)
## Sampling, sample size and known bias
## Pilot notes
## Analysis plan
## Findings (only when data is provided), with sample sizes and limits
```

**Sources:** Pew Research Center, "Writing Survey Questions" (order, agreement, options, pretest, change over time).

---

## File: `references/maxdiff.md`

# MaxDiff: what matters most and least

Read with `xnm-survey-design` when many people are to say which of a list of features, needs, messages or problems matter most to them. In each question a person sees four or five items and picks **the most and the least important**. Rated one by one, nearly everything is "very important"; here nobody can give everything the top mark.

## Does it fit?
| Situation | Take |
|---|---|
| About 8 to 25 items of one kind, a choice to be made between them, 200 or more people can be reached | **MaxDiff** |
| Up to about 7 items | Let people rank them, or pick their top three |
| Fewer people than that | Interviews about real cases. The list can be sorted by hand while talking: the reasons are the result, no scores |
| How good, how satisfied, better than last year | A rating scale. MaxDiff has no absolute level |
| Important **and** badly served today | `opportunity-score.md` in the references of `xnm-persona-jtbd`, or MaxDiff for importance beside a question on satisfaction |
| What a feature does to satisfaction: expected, or a delight | Kano, see `xnm-prioritization` |
| Combinations and prices ("this with that for so much") | Conjoint analysis: a specialist, software made for it, and usually hundreds of people. Not imitated with MaxDiff |
| What people really do | Behaviour. This is what they say |

## Items
The result can be no better than the list. It comes from interviews, tickets and data, not from the team's wish list alone.

| Rule | Weak | Strong |
|---|---|---|
| One thing each | "Fast and safe payment" | Two items |
| All of one kind and one size | "Dark mode" beside "a better experience" | "Change the colours to dark" beside "See the total before paying" |
| Clear without explanation, in the people's words | "Smart sync" | "The list is the same on my phone and my computer" |
| What it gives, without praise | "Lightning-fast search" | "Find an old order in a few seconds" |
| No two that say the same | "Cheaper delivery", "Low shipping costs" | One of them: two take the choices from each other |
| About the same length | One of two words, one of three lines | |

What has to be there anyway (law, safety, access, privacy) is **not** put to the vote. An item that somebody cannot use or does not know: explain it before, or ask only those whom it concerns.

## Building it
1. **The question,** the same throughout and tied to a situation: "When you order for your team: which of these is **most** important to you, which **least**?" One meaning only: important, or likely to make me change, or annoying. Not "best".
2. **Sets.** Four or five items, never more than half of the list. Each person sees each item about three times. Sets for each person = items × 3 ÷ items in a set: 12 items in fours are 9 sets, 20 in fives are 12. More than about 15 tire people: shorten the list.
3. **Balance.** Each item as often as the others, each pair about as often, each in every place, and several versions of the questionnaire. Do not do this by hand, and do not draw at random without checking:
   `python scripts/maxdiff.py design items.txt --out design.csv` (one item a line; 10 versions; `--per-set 5`, `--times 3`). It prints how often items and pairs appear. A survey tool with a MaxDiff question does the same by itself: use its design and its export.
4. **Around it.** One trial set on another subject. Before or after: what the person did lately on the subject, so that groups can be formed. After it one open question on the choice at the top: "What makes this so important to you?"
5. **For an absolute sense,** which MaxDiff cannot give, ask at the end for each of the top items, or a few: "Would you miss it if it were not there?" with a real answer for "no". Specialists build this in as an "anchored" MaxDiff.
6. **Accessible and small screens:** one set for each screen, each item a full line with two choices, usable by keyboard and with a screen reader. Two columns of tiny circles in a table are not.
7. **Pilot** with five to ten people thinking aloud: do they understand each item in the same way, are there sets where everything is alike to them, how long does it take?

**How many people?** At least about 200, and 200 for **each** group that is to be compared, is the rule of thumb of the makers of such software; others say 100 as the least or 300 in all. To calculate it: the score of a person mostly spreads by about 0.5, so 200 people give a margin of about ±0.07 (`ux_stats.py size-mean --sd 0.5 --margin 0.07` in `xnm-ux-statistics`); take the spread from your pilot. Many people do not repair a list that was badly chosen or the wrong people asked: `choosing-people.md` in the references of `xnm-discovery-plan`.

## Scoring
`python scripts/maxdiff.py score design.csv answers.csv` with one row for each person and set: person, version, set, best, worst.

**Score = (times best − times worst) ÷ times shown,** for each person, then the mean: +1 always best, 0 as often best as worst, or never chosen, −1 always worst. The script gives the interval over **people** (sets of one person are not independent), names items that are not told apart, leaves out incomplete answers and says how many, and names answers that look like clicking anywhere. Groups named beforehand: `--by group`.

This count is enough for the order of a balanced list in a whole group. **Not enough** for the score of single persons, for segments looked for in the data, for "which three features together reach most people" (TURF), and for designs with forbidden pairs or uneven sets. That needs a hierarchical Bayes model, in survey software or by a statistician. Never call the count a share of preference.

## Reading it
| Do | Not |
|---|---|
| "Of these 12, people choose 'see the total' most often as most important: +0.46 (0.39 to 0.53)" | "46% want it" |
| Speak of blocks: "the first three are not told apart from each other" | A rank for every item, or the second decimal |
| "Last **in this list**": it may still be wanted. "First": the best of these, perhaps not worth building | "Nobody needs it", "users demand it" |
| Look at best and worst apart. Often both best and worst: people are divided, look at the groups | Only the difference, in which a divided item looks like one nobody cares about |
| Compare groups by the order and the gaps, with intervals | A higher score in group A as "A wants it more": it is higher only against the other items |
| Compare with another survey only if the list was the same. One item more or less changes all scores | Scores from two lists in one chart |

Before a decision: effort, strategy and duties are not in here; the result is **one** column of evidence for `xnm-prioritization`. Set the top against behaviour, and hold on to an item that matters much to a small group, above all for access or safety.

## Hand over
Question and list word for word and where the items came from; who was asked, how many answered, how many were left out and why; sets, versions; the table with best, worst, score and interval; the blocks; groups that were named beforehand; what the reasons say; what it does not say.

**Sources:** items in a set, balance, linking, counting against models, the relative scale and anchoring: Sawtooth Software, "The MaxDiff System Technical Paper" (version 9, 2020), and its "MaxDiff Calculator & Design Guidelines" (three times each, under half the list, 200 people). 300 in all, 8 to 25 items: Qualtrics, "MaxDiff Analysis Technical Overview". 100 as the least, and that it gives no reasons: Bentley University User Experience Center. Ratings tell items apart less well, best-worst takes about three times as long: "How Good Is Best-Worst Scaling?", Quirk's (the magazine of the trade). Normalised best-worst scores rest on the maxdiff model, though a closed-form solution fitted several data sets better: Marley, Islam and Hawkins, Journal of Choice Modelling (2016; summary read). Several of these firms sell such software. The rules for items, the spread of 0.5 and the reading table are our own.

---

## File: `scripts/maxdiff.py`

```python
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
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
