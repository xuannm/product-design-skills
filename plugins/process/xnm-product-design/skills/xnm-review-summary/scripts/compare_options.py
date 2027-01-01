#!/usr/bin/env python3
"""Turn a comparison of designs round: does the choice stand when importance or doubtful cells change? Standard library only.

  python compare_options.py options.json [--json result.json]      exit code 1 if something is missing, 2 if the file cannot be read

{"reference": "today", "options": ["today", "A", "B"],
 "musts": [{"name": "works by keyboard", "source": "contract, annex 2", "results": {"today": "holds", "A": "holds", "B": "fails"}}],
 "criteria": [{"name": "sees a clash before saving", "importance": "decisive | important | minor", "why": "each one cancels a class",
               "cells": {"A": {"is": "much better", "basis": "measured", "seen": "test of 3 May, 6 of 6"},
                         "B": {"is": ["same", "better"], "basis": "judgement", "seen": "the clash is a colour only"}}}],
 "views": {"support": {"sees a clash before saving": "minor"}}}
Results of a must: holds, fails, not known. "is", against the reference: much worse, worse, same, better, much better, or a range of two.
Basis: measured, observed elsewhere, constraint, judgement, not known (then "is" is left out: anything is possible).
The reference has no cells. "views": how somebody else sees the importance; what is not named stays.
The words are turned into marks only to find what turns the order. No totals are printed: they would look like a measurement.
"""
import json, pathlib, sys

WORDS = {"much worse": -2, "worse": -1, "same": 0, "better": 1, "much better": 2}
LEVELS, SPACINGS = ("minor", "important", "decisive"), ((1, 2, 4), (1, 2, 3), (1, 3, 9))
BASIS, RESULTS = ("measured", "observed elsewhere", "constraint", "judgement", "not known"), ("holds", "fails", "not known")


class Wrong(Exception):
    pass


def span(cell):
    """The lowest and highest mark a cell allows."""
    if cell.get("basis") == "not known":
        return (-2, 2)
    words = cell["is"] if isinstance(cell["is"], list) else [cell["is"]]
    marks = [WORDS[w] for w in words]
    return (min(marks), max(marks))


def faults(d):
    out, options = [], d["options"]
    if len(options) < 2 or len(set(options)) != len(options):
        out.append("two options or more, each with its own name")
    if d.get("reference") not in options:
        out.append("the reference is one of the options")
    for m in d.get("musts", []):
        if not str(m.get("source") or "").strip():
            out.append("must '%s': no source; without one it is a wish and belongs to the criteria" % m.get("name"))
        for o in options:
            if m.get("results", {}).get(o) not in RESULTS:
                out.append("must '%s', %s: holds, fails or not known" % (m.get("name"), o))
    names = [c.get("name") for c in d["criteria"]]
    if not names or None in names or len(set(names)) != len(names):
        out.append("one criterion or more, each with its own name")
    for c in d["criteria"]:
        if c.get("importance") not in LEVELS:
            out.append("criterion '%s': decisive, important or minor" % c.get("name"))
        if not str(c.get("why") or "").strip():
            out.append("criterion '%s': why it is that important" % c.get("name"))
        for o in options:
            if o == d.get("reference"):
                continue
            x, at = c.get("cells", {}).get(o), "'%s', %s" % (c.get("name"), o)
            if not isinstance(x, dict) or x.get("basis") not in BASIS:
                out.append("%s: a cell with its basis (%s)" % (at, ", ".join(BASIS)))
                continue
            words = x.get("is") if isinstance(x.get("is"), list) else [x.get("is")]
            if x["basis"] != "not known" and (len(words) not in (1, 2) or any(w not in WORDS for w in words)):
                out.append("%s: one of %s, or a range of two" % (at, ", ".join(WORDS)))
            if x["basis"] != "not known" and not str(x.get("seen") or "").strip():
                out.append("%s: what was seen" % at)
    for who, view in d.get("views", {}).items():
        out += ["view of %s: '%s' is no criterion with a level" % (who, k) for k, v in view.items() if k not in names or v not in LEVELS]
    return out


def leaders(options, spans, weights, push=None):
    """Who leads. push = (criterion or None for all, option): there the option gets its lowest mark, the others their highest."""
    total = {}
    for o in options:
        total[o] = 0
        for c, w in weights.items():
            low, high = spans[c][o]
            pushed = push and push[0] in (None, c)
            total[o] += w * (low + high if not pushed else 2 * low if o == push[1] else 2 * high)
    top = max(total.values())
    return [o for o in options if total[o] == top]


def study(d):
    ref = d["reference"]
    out = {o: [m["name"] for m in d.get("musts", []) if m["results"][o] == "fails"] for o in d["options"]}
    unknown = {o: [m["name"] for m in d.get("musts", []) if m["results"][o] == "not known"] for o in d["options"]}
    spans = {c["name"]: {o: (0, 0) if o == ref else span(c["cells"][o]) for o in d["options"]} for c in d["criteria"]}
    level = {c["name"]: LEVELS.index(c["importance"]) for c in d["criteria"]}
    live = [o for o in d["options"] if not out[o]]
    r = {"out": {o: m for o, m in out.items() if m}, "to check": {o: m for o, m in unknown.items() if m and o in live}, "live": live}
    if not live:
        return dict(r, verdict="none", leads=[], turns=[])
    alike = [c for c in spans if len({spans[c][o] for o in live}) == 1 and spans[c][live[0]][0] == spans[c][live[0]][1]]
    r["alike"] = alike if len(live) > 1 else []

    def weigh(levels, spacing=SPACINGS[0]):
        return {c: spacing[n] for c, n in levels.items()}
    base = leaders(live, spans, weigh(level))
    r["leads"], r["would lead"] = base, [o for o in leaders(d["options"], spans, weigh(level)) if o in r["out"]]
    r["beaten"] = {b: a for b in live for a in live if a != b and all(spans[c][a][0] >= spans[c][b][1] for c in spans)
                   and any(spans[c][a][0] > spans[c][b][1] for c in spans)}
    if len(live) == 1:
        return dict(r, verdict="only one left", turns=[], hangs={}, all_doubts=[])
    if len(base) > 1:
        return dict(r, verdict="close", turns=[], hangs={}, all_doubts=[])
    tries = [("all criteria count the same", "importance", {c: 1 for c in spans}, None)]
    tries += [("other distances between the levels", "importance", weigh(level, s), None) for s in SPACINGS[1:]]
    hangs = {}
    for c in spans:
        if c in alike:
            continue
        if level[c] < 2:
            tries.append(("'%s' counts more" % c, "importance", weigh(dict(level, **{c: level[c] + 1})), None))
        if level[c] > 0:
            tries.append(("'%s' counts less" % c, "importance", weigh(dict(level, **{c: level[c] - 1})), None))
        without = leaders(live, spans, dict(weigh(level), **{c: 0}))
        if without != base:
            hangs[c] = without
        if any(spans[c][o][0] != spans[c][o][1] for o in live):
            tries.append(("the doubt in '%s' goes against %s" % (c, base[0]), "cell", weigh(level), (c, base[0])))
    for who, view in d.get("views", {}).items():
        tries.append(("the importance as %s sees it" % who, "importance", weigh(dict(level, **{k: LEVELS.index(v) for k, v in view.items()})), None))
    turns = []
    for what, kind, weights, push in tries:
        now = leaders(live, spans, weights, push)
        if now != base and (what, kind, now) not in turns:
            turns.append((what, kind, now))
    every = leaders(live, spans, weigh(level), (None, base[0]))
    return dict(r, verdict="depends" if turns else "firm", turns=turns, hangs=hangs, tried=len(tries), all_doubts=every if every != base else [])


def show(d, r):
    names = lambda x: " and ".join(x)
    for o, m in r["out"].items():
        print("OUT       %s: fails %s%s" % (o, names(m), "; it would have led, so say this first" if o in r.get("would lead", []) else ""))
    for o, m in r["to check"].items():
        print("TO CHECK  %s: not known whether it holds: %s; only a condition can recommend it" % (o, names(m)))
    if r["verdict"] == "none":
        print("NONE      every option fails a must. Do not recommend the least bad one.")
        return
    for c in r["alike"]:
        print("ALIKE     '%s' does not tell the options apart: name it, decide nothing by it" % c)
    for b, a in r["beaten"].items():
        print("BEATEN    %s: nowhere better than %s, somewhere worse" % (b, a))
    if r["verdict"] == "only one left":
        print("LEFT      %s is the only one that holds every must. That does not make it good: look at it against %s." % (r["leads"][0], d["reference"]))
    elif r["verdict"] == "close":
        print("CLOSE     %s lead together. Take the one easier to undo, or try them." % names(r["leads"]))
    else:
        print("LEADS     %s" % r["leads"][0])
        for what, kind, now in r["turns"]:
            print("TURNS     %s -> %s (%s)" % (what, names(now), "ask who owns the goal" if kind == "importance" else "find this out"))
        for c, now in r["hangs"].items():
            print("HANGS ON  '%s': without it %s; so this criterion and its cells have to be right" % (c, names(now)))
        if r["all_doubts"]:
            print("DOUBTS    all of them against %s at once -> %s" % (r["leads"][0], names(r["all_doubts"])))
        print("%-9s %s" % (r["verdict"].upper(), "none of %d single changes turns it" % r["tried"] if r["verdict"] == "firm" else "on the lines marked TURNS"))
    cells = [c["cells"][o]["basis"] for c in d["criteria"] for o in r["live"] if o != d["reference"]]
    weak = sum(b in ("judgement", "not known") for b in cells)
    if cells:
        print("RESTS ON  %d of %d cells are judgement or not known%s" % (weak, len(cells), ": firm here means firm in opinion, not proven" if 2 * weak > len(cells) else ""))
    print("This works out what follows from the entries. Whether they are true was not checked.")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    try:
        d = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
        if not isinstance(d, dict) or not isinstance(d.get("options"), list) or not isinstance(d.get("criteria"), list):
            raise Wrong("it needs options and criteria")
        missing = faults(d)
    except (OSError, ValueError, TypeError, AttributeError, Wrong) as why:
        print("%s cannot be read as a comparison: %s" % (argv[0], why))
        return 2
    if missing:
        print("\n".join("MISSING   " + m for m in missing))
        return 1
    r = study(d)
    show(d, r)
    if "--json" in argv[1:-1]:
        pathlib.Path(argv[argv.index("--json") + 1]).write_text(json.dumps(dict({"script": "compare_options.py", "input": argv[0]}, **r), indent=1, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
