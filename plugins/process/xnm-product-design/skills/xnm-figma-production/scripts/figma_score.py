#!/usr/bin/env python3
"""How ready a Figma file is for others, by what a reading of it shows. Beside figma_qa.py, which finds the single places.

  python figma_score.py reading.json [reading-2.json ...] [--also hand.json] [--meant meant.json] [--weights weights.json] [--json r.json]

hand.json    what a reading cannot show, by somebody who looked: {"system": {"good": 70, "of": 84, "seen": "5 inputs of its own"}, "handover": {"good": 5, "of": 8, "seen": "..."}}
             Areas: files, layout, components, variables, system, content, interaction, handover, upkeep. An area can also be {"skip": "not applicable", "why": "no prototype wanted"}.
meant.json   {"4:15": "badge in the corner"}: layers that depart from the rule on purpose; told, not counted
Each area gets the share of things that are in order, 100 at most. Areas nobody looked at get no points and lower the share that was looked at; below 50 % there is no sum.
Weights: 8, 15, 15, 15, 12, 10, 8, 10, 7 in the order above. Exit code: 0 done, 1 something failed (see figma_qa.py), 2 wrong call or file.
"""
import argparse, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import figma_qa as fq

WEIGHTS = {"files": 8, "layout": 15, "components": 15, "variables": 15, "system": 12, "content": 10, "interaction": 8, "handover": 10, "upkeep": 7}
LEAST = 50


def count(d, meant):
    """{area: [in order, looked at, what]} for the areas a reading shows"""
    nodes = [n for n in d["nodes"] if not n.get("inInstance") and n["type"] != "PAGE"]
    kids = {}
    for n in nodes:
        kids.setdefault(n.get("parent"), []).append(n)
    out = {}
    named = [n for n in nodes if n["type"] in ("FRAME", "COMPONENT", "INSTANCE", "TEXT", "COMPONENT_SET")]
    out["files"] = [sum(not fq.PLAIN.match(n["name"]) for n in named), len(named), "layers with a name of their own"]
    boxes = [n for n in nodes if n["type"] in ("FRAME", "COMPONENT") and len(kids.get(n["id"], [])) > 1 and n["id"] not in meant and any(k["type"] in ("TEXT", "FRAME", "INSTANCE") for k in kids[n["id"]])]
    out["layout"] = [sum(n.get("layout", "NONE") != "NONE" for n in boxes), len(boxes), "frames with automatic layout"]
    parts = [n for n in nodes if n["type"] in ("INSTANCE", "COMPONENT_SET", "COMPONENT") or n.get("detached")]
    parts = [n for n in parts if n["id"] not in meant and not (n["type"] == "COMPONENT" and any(p["id"] == n.get("parent") and p["type"] == "COMPONENT_SET" for p in nodes))]
    fine = lambda n: not n.get("detached") and (n["type"] != "INSTANCE" or n.get("main")) and (n["type"] == "INSTANCE" or bool(n.get("description")))
    out["components"] = [sum(map(fine, parts)), len(parts), "instances with their component, components with a description"]
    coloured = [n for n in nodes if n["id"] not in meant and ("rawFill" in n or "rawStroke" in n or {"fills", "strokes"} & set(n.get("bound", [])))]
    out["variables"] = [sum("rawFill" not in n and "rawStroke" not in n for n in coloured), len(coloured), "coloured layers without a value written by hand"]
    links = [l for n in d["nodes"] for l in n.get("links", [])]
    out["interaction"] = [sum(l != "gone" for l in links), len(links), "links that lead somewhere"]
    texts = [n for n in nodes if n["type"] == "TEXT" and not n.get("hidden") and n["id"] not in meant]
    out["content"] = [sum(not n.get("missingFont") and n.get("resize") != "NONE" for n in texts), len(texts), "texts that can grow and have their font. Long text itself was not tried"]
    return {k: v for k, v in out.items() if v[1]}


def score(d, also=None, meant=None, weights=None):
    weights, also, areas = weights or WEIGHTS, also or {}, {}
    if set(weights) != set(WEIGHTS) or abs(sum(weights.values()) - 100) > 0.01:
        raise ValueError("the weights need the nine areas and add up to 100")
    unknown = set(also) - set(WEIGHTS)
    if unknown:
        raise ValueError("unknown areas: " + ", ".join(sorted(unknown)))
    read = count(d, meant or {})
    for a in WEIGHTS:
        h = also.get(a)
        if h and "skip" in h:
            if h["skip"] != "not applicable" or not h.get("why"):
                raise ValueError("%s: only 'not applicable' with 'why' can be left out" % a)
            areas[a] = {"state": "not applicable", "seen": h["why"]}
        elif h:
            if not h.get("seen") or not isinstance(h.get("of"), (int, float)) or not 0 <= h.get("good", -1) <= h["of"] or not h["of"]:
                raise ValueError("%s needs good, of and seen" % a)
            areas[a] = {"state": "by hand", "good": h["good"], "of": h["of"], "seen": h["seen"]}
        elif a in read:
            areas[a] = {"state": "read", "good": read[a][0], "of": read[a][1], "seen": read[a][2]}
        else:
            areas[a] = {"state": "not looked at"}
    fits = {a: w for a, w in weights.items() if areas[a]["state"] != "not applicable"}
    judged = {a: w for a, w in fits.items() if "of" in areas[a]}
    share = round(100 * sum(judged.values()) / sum(fits.values())) if fits else 0
    points = round(sum(w * 100 * areas[a]["good"] / areas[a]["of"] for a, w in judged.items()) / sum(judged.values())) if share >= LEAST else None
    fails = [f for f in fq.check(d)[0] if f["level"] == "fail" and f["node"] not in (meant or {})]
    return {"points": points, "looked_at": share, "areas": areas, "failed": fails, "meant": meant or {}, "cut": d.get("cut", 0)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("reading", nargs="+")
    for x in ("--also", "--meant", "--weights", "--json"):
        p.add_argument(x)
    o = p.parse_args(argv)
    get = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8")) if f else None
    try:
        r = score(fq.read(*o.reading), get(o.also), get(o.meant), get(o.weights))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    print("Points of what was looked at: %s. Looked at: %d %% of what counts" % ("none, too little was looked at" if r["points"] is None else "%d of 100" % r["points"], r["looked_at"]))
    for a, x in r["areas"].items():
        print("  %-12s %-15s %s" % (a, x["state"], "%d of %d %s" % (x["good"], x["of"], x["seen"]) if "of" in x else x.get("seen", "")))
    print("Failed: %s" % ("; ".join("%s %s" % (f["code"], f["name"] or f["text"]) for f in r["failed"][:8]) or "nothing in this reading"))
    if r["meant"]:
        print("Meant, not counted: " + "; ".join("%s (%s)" % x for x in r["meant"].items()))
    if r["cut"]:
        print("The reading was cut: %d layers are missing" % r["cut"])
    if o.json:
        pathlib.Path(o.json).write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if r["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
