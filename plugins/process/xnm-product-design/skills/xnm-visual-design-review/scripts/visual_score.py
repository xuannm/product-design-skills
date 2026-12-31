#!/usr/bin/env python3
"""Add up the points of a visual review, and compare the versions of a design. Standard library only.

  python visual_score.py review.json                         sum by weight, failed gates first
  python visual_score.py compare round-1.json round-2.json   which version to keep, and is another round worth it
  options: --weights weights.json   other weights, adding up to 100     --rounds 3   most rounds of correction     --goal 80   points that are enough

The form of review.json stands in references/rubric.md. Points need pictures that exist: without them nothing is added up. A failed gate is shown before
the sum and cannot be made up for by points. The sum is the estimate of one reviewer and proves nothing.
A criterion may be left out with its reason: {"skip": "not applicable", "why": "one window only"} takes its weight out of the sum; {"skip": "not checked", "why": "dark theme not
seen"} earns nothing and lowers "seen", the share of the weight that was judged. Below 70 % seen there are no points. Optional: "sure": "high", "medium" or "low" for a criterion.
Exit code 0: all gates passed. 1: a gate failed, or a critical finding is open. 2: the file is wrong. 3: gates not checked, or no points possible.
"""
import json, pathlib, sys

WEIGHTS = {"composition": 16, "typography": 16, "hierarchy": 12, "rhythm": 10, "colour": 8, "consistency": 8, "direction": 8, "originality": 6, "finish": 6, "usability": 10}
EARLIER = {"aesthetics": 20, "direction": 15, "composition": 15, "typography": 10, "colour": 10, "consistency": 10, "originality": 10, "usability": 5, "readiness": 5}
LEVELS, NOISE = ("critical", "major", "minor", "refinement"), 5
ENOUGH = 70                                                              # per cent of the weight that has to be judged


class Wrong(Exception):
    pass


def read(path):
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(data, dict):
        raise Wrong("%s holds no review" % path)
    return data


def judge(review, base, weights):
    """{version, points or None, why, gates, findings, open}"""
    name = review.get("version") or "?"
    if review.get("reviewer") not in ("separate session", "person", "self"):
        raise Wrong("%s: reviewer has to be 'separate session', 'person' or 'self'" % name)
    gates = {"pass": [], "fail": [], "not checked": []}
    for g in review.get("gates", []):
        if g.get("result") not in gates:
            raise Wrong("%s: the gate %r has no result" % (name, g.get("name")))
        if g["result"] != "not checked" and not str(g.get("evidence", "")).strip():
            raise Wrong("%s: the gate %r names no evidence" % (name, g.get("name")))
        gates[g["result"]].append(g["name"])
    levels = {l: [] for l in LEVELS}
    for f in review.get("findings", []):
        if f.get("level") not in levels or not f.get("where") or not f.get("seen"):
            raise Wrong("%s: finding %s needs level, where and seen" % (name, f.get("id")))
        if not f.get("closed"):
            levels[f["level"]].append(str(f.get("id")))
    pictures = review.get("pictures") or []
    lost = [p for p in pictures if not (base / p).is_file()]
    why = "no picture was opened: this is a static review, points are not possible" if not pictures else "pictures are missing: %s" % ", ".join(lost) if lost else ""
    points, seen, scores = None, None, review.get("scores", {})
    if not why:
        for key, s in scores.items():
            if key not in weights:
                raise Wrong("%s: %r is no criterion" % (name, key))
            if "skip" in s:
                if s["skip"] not in ("not applicable", "not checked") or not str(s.get("why", "")).strip() or "value" in s:
                    raise Wrong("%s: %s is left out as 'not applicable' or 'not checked', with 'why' and without a value" % (name, key))
                continue
            if s.get("sure") not in (None, "high", "medium", "low"):
                raise Wrong("%s: %s: 'sure' is high, medium or low" % (name, key))
            if not isinstance(s.get("value"), (int, float)) or isinstance(s.get("value"), bool) or not 0 <= s["value"] <= 4:
                raise Wrong("%s: %s needs a value from 0 to 4" % (name, key))
            if not str(s.get("seen", "")).strip():
                raise Wrong("%s: %s says nothing about what was seen" % (name, key))
        gaps = [k for k in weights if k not in scores]
        if gaps:
            why = "not judged: %s" % ", ".join(gaps)
        else:
            fits = {k: w for k, w in weights.items() if scores[k].get("skip") != "not applicable"}
            judged = {k: w for k, w in fits.items() if "skip" not in scores[k]}
            seen = round(100 * sum(judged.values()) / sum(fits.values())) if fits else 0
            if seen < ENOUGH:
                why = "only %d %% of what counts was seen; not checked: %s" % (seen, ", ".join(k for k in fits if k not in judged))
            else:
                points = round(100 * sum(w * scores[k]["value"] / 4 for k, w in judged.items()) / sum(judged.values()), 1)
    left = {k: s["skip"] for k, s in scores.items() if isinstance(s, dict) and "skip" in s}
    return {"left": left, "seen": seen, "unsure": [k for k, s in scores.items() if isinstance(s, dict) and s.get("sure") == "low"], "version": name, "reviewer": review["reviewer"], "points": points, "why": why, "gates": gates, "open": levels, "scores": {k: s["value"] for k, s in scores.items() if "skip" not in s} if not why else {}}


def tell(r):
    out = ["%s, reviewed by: %s" % (r["version"], "the maker, a self-review" if r["reviewer"] == "self" else r["reviewer"])]
    out += ["  GATE FAILED: %s" % g for g in r["gates"]["fail"]] + ["  not checked: %s" % g for g in r["gates"]["not checked"]]
    out += ["  no gate was named: nothing is known about task, contrast or requirements"] if not any(r["gates"].values()) else []
    out += ["  open: %s" % ", ".join("%d %s" % (len(v), k) for k, v in r["open"].items() if v)] if any(r["open"].values()) else ["  no open finding"]
    if r["points"] is None:
        out.append("  no points: %s" % r["why"])
    else:
        out.append("  %s of 100 points, an estimate%s" % (r["points"], "; the design is not ready, whatever the points say" if blocked(r) else ""))
        if level(r):
            out.append("  level: %s" % level(r))
        if r["left"]:
            out.append("  seen: %d %% of what counts; left out: %s" % (r["seen"], ", ".join("%s (%s)" % x for x in sorted(r["left"].items()))))
        if r["unsure"]:
            out.append("  judged with little certainty: %s" % ", ".join(r["unsure"]))
        out.append("  weakest: %s" % ", ".join("%s %g" % x for x in sorted(r["scores"].items(), key=lambda x: x[1])[:3]))
    return "\n".join(out)


def level(r):
    """correct, polished or distinctive, from the lines of the rubric (references/levels.md); "" where nothing can be said"""
    s, base, own = r["scores"], ("composition", "typography", "hierarchy", "usability"), ("direction", "originality")
    if r["points"] is None or not any(r["gates"].values()) or "aesthetics" in s or "readiness" in s:
        return ""
    if blocked(r) or any(s.get(k, 2) < 2 for k in base):
        return "not yet correct"
    if r["gates"]["not checked"]:
        return "open, gates were not checked"
    unseen = [k for k in WEIGHTS if r["left"].get(k) == "not checked"]
    if [k for k in base if k in unseen]:
        return "open, not checked: %s" % ", ".join(k for k in base if k in unseen)
    voice = all(s.get(k, 0) >= 3 for k in own)
    low = [k for k in WEIGHTS if k not in own and s.get(k, 3) < 3]
    if low or r["open"]["major"]:
        if len(low) == 1 and s[low[0]] >= 2 and not r["open"]["major"]:
            return "one line short of %s: %s" % ("distinctive" if voice else "polished", low[0])
        return "correct%s: %s" % (", with an idea of its own, held back by" if voice else "; to polished", ", ".join(low + r["open"]["major"])) + ("; if it is to be distinctive, the idea comes first" if s.get("direction", 2) < 2 else "")
    if [k for k in unseen if k not in own]:
        return "correct at least; for polished not checked: %s" % ", ".join(k for k in unseen if k not in own)
    if voice:
        return "distinctive"
    return "polished; to distinctive, where the screen needs it: %s" % ", ".join(k + (" (%s)" % r["left"][k] if k in r["left"] else "") for k in own if s.get(k, 0) < 3)


def blocked(r):
    return bool(r["gates"]["fail"] or r["open"]["critical"])


def rank(r):
    """Fewer failed gates, then fewer critical and major findings, then more points."""
    return (len(r["gates"]["fail"]), len(r["open"]["critical"]), len(r["open"]["major"]), -(r["points"] or 0))


def compare(reviews, rounds, goal):
    """(best, [sentences])"""
    best, out = reviews[0], []
    for new in reviews[1:]:
        worse = sorted(set(new["gates"]["fail"]) - set(best["gates"]["fail"]))
        gain = (new["points"] or 0) - (best["points"] or 0)
        if worse:
            out.append("%s breaks what %s kept (%s): a step back, %s stays" % (new["version"], best["version"], ", ".join(worse), best["version"]))
        elif new["points"] is not None and best["points"] is not None and new["left"] != best["left"]:
            out.append("%s and %s were not judged on the same criteria: no comparison by points" % (best["version"], new["version"]))
            best = new if rank(new)[:3] < rank(best)[:3] else best
        elif new["points"] is None or best["points"] is None:
            out.append("%s and %s cannot be compared by points" % (best["version"], new["version"]))
            best = new if rank(new)[:3] < rank(best)[:3] else best
        elif rank(new)[:3] < rank(best)[:3] or rank(new)[:3] == rank(best)[:3] and gain >= NOISE:
            out.append("%s is better than %s (%+.1f points, open majors %d instead of %d)" % (new["version"], best["version"], gain, len(new["open"]["major"]), len(best["open"]["major"])))
            best = new
        else:
            out.append("%s is not clearly better than %s (%+.1f points; below %d is noise): %s stays" % (new["version"], best["version"], gain, NOISE, best["version"]))
    out.append("Keep: %s" % best["version"])
    last = reviews[-1]
    if len({r["reviewer"] for r in reviews}) > 1:
        out.append("The reviewers were of different kinds, so the points are hardly comparable")
    if not blocked(best) and not best["gates"]["not checked"] and any(best["gates"].values()) and not best["open"]["major"] and (best["points"] or 0) >= goal:
        out.append("Stop: the goal of %g points is reached and no gate is open" % goal)
    elif len(reviews) - 1 >= rounds:
        out.append("Stop: %d rounds of correction are done. Report what is open" % rounds)
    elif len(reviews) > 1 and best is not last:
        out.append("Stop, or go on from %s with another idea: the last round did not help" % best["version"])
    else:
        out.append("Another round may help: begin with %s" % (", ".join(best["gates"]["fail"] + best["open"]["critical"] + best["open"]["major"]) or "the weakest criterion"))
    return best, out


def main(argv=None):
    argv, options = list(sys.argv[1:] if argv is None else argv), {"--weights": "", "--rounds": "3", "--goal": "80"}
    try:
        for name in options:
            if name in argv:
                i = argv.index(name)
                if i + 1 >= len(argv):
                    raise Wrong("%s needs a value" % name)
                options[name] = argv[i + 1]
                del argv[i:i + 2]
        weights = read(options["--weights"]) if options["--weights"] else None
        if weights and (set(weights) not in (set(WEIGHTS), set(EARLIER)) or abs(sum(weights.values()) - 100) > 0.01):
            raise Wrong("the weights need exactly the ten criteria and add up to 100")
        many = argv[:1] == ["compare"]
        paths = argv[1:] if many else argv
        if not paths or many and len(paths) < 2 or not many and len(paths) != 1:
            print(__doc__)
            return 2
        reviews = [read(p) for p in paths]
        kinds = {"earlier" if {"aesthetics", "readiness"} & set(x.get("scores") or {}) else "present" for x in reviews if x.get("scores")}
        if len(kinds) > 1:
            raise Wrong("one review has the nine earlier criteria, another the ten present ones: their points are not compared")
        weights = weights or (EARLIER if kinds == {"earlier"} else WEIGHTS)
        done = [judge(x, pathlib.Path(p).resolve().parent, weights) for x, p in zip(reviews, paths)]
        for r in done:
            print(tell(r))
        best = done[0]
        if many:
            best, lines = compare(done, int(options["--rounds"]), float(options["--goal"]))
            print("\n".join(lines))
        return 1 if blocked(best) else 3 if best["points"] is None or best["gates"]["not checked"] or not any(best["gates"].values()) else 0
    except (Wrong, ValueError, AttributeError, TypeError) as why:
        print("Not done: %s" % why)
        return 2


if __name__ == "__main__":
    sys.exit(main())
