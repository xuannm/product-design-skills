#!/usr/bin/env python3
"""Judge the structure of Figma screens from what figma_read.js returned, and compare two readings of one file.

  python figma_qa.py check reading.json [reading-2.json ...] [--json report.json] [--wants frames=4,components=3]
  python figma_qa.py compare before.json after.json [--allowed 12:30,12:41]

`check` says whether the frames can be edited: layers instead of a picture, automatic layout, names, texts, components, variables,
links. `compare` lists what was added, changed and removed, and what lies outside of the layers that were allowed to change.
A large page comes in several answers: give all of them to `check`. For `compare` join them first:
  python figma_qa.py join whole.json reading.json reading-2.json
It needs a reading made in the file. Without one there is nothing to check, and the answer is not "passed".
Exit code: 0 nothing failed, 1 something failed, 2 wrong call or file.
"""
import argparse, collections, json, pathlib, re, sys

PLAIN = re.compile(r"^(Frame|Group|Rectangle|Ellipse|Line|Vector|Text|Component|Instance|Polygon|Star|Union|Subtract)(\s+\d+)?$")
BOXES = {"FRAME", "COMPONENT", "INSTANCE"}
DUMMY = re.compile(r"lorem ipsum|^(label|text|title|button|heading|type something)$", re.I)


def read(*paths):
    """One reading, or several answers of the reader that belong together."""
    d = one(paths[0])
    for p in paths[1:]:
        more = one(p)
        if more.get("reader") != d.get("reader"):
            raise ValueError("%s comes from another version of the reader" % p)
        here = {n["id"] for n in d["nodes"]}
        d = dict(d, nodes=d["nodes"] + [n for n in more["nodes"] if n["id"] not in here], next=d.get("next", []) + more.get("next", []), cut=d.get("cut", 0) + more.get("cut", 0))
    if "next" in d:                                             # what was left for the next run and came with it is not missing
        here = {n["id"] for n in d["nodes"]}
        d["next"] = [x for x in d["next"] if (x[0] if isinstance(x, list) else x) not in here]
        d["cut"] = len(d["next"])
    return d


def one(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    if isinstance(d, dict) and isinstance(d.get("result"), dict):
        d = d["result"]
    if not isinstance(d, dict) or not isinstance(d.get("nodes"), list) or not d["nodes"]:
        raise ValueError("%s is no reading of figma_read.js: no nodes" % path)
    return d


def area(b):
    return b[2] * b[3] if b else 0


def check(d, wants=None):
    found, nodes = [], {n["id"]: n for n in d["nodes"]}
    kids = collections.defaultdict(list)
    for n in d["nodes"]:
        kids[n.get("parent")].append(n)
    def say(code, level, n, text):
        found.append({"code": code, "level": level, "node": n["id"] if n else "", "name": n["name"] if n else "", "text": text})
    def below(n):
        for c in kids[n["id"]]:
            yield c
            yield from below(c)
    top = [n for n in d["nodes"] if n["type"] in ("FRAME", "INSTANCE") and (n.get("parent") is None or nodes.get(n["parent"], {}).get("type") in ("PAGE", "SECTION"))]
    for n in d["nodes"]:
        if n.get("detached") and not n.get("inInstance"):
            say("FGQ-12", "warn", n, "was an instance and is detached: a reason in its name or a note, or put the instance back")
        over = nodes.get(n.get("parent"), {})
        if n["type"] == "TEXT" and not n.get("inInstance") and not n.get("hidden") and not n.get("absolute") and over.get("layout", "NONE") != "NONE" and n.get("resize") == "NONE" and (n.get("sizing") or ["FIXED"])[0] == "FIXED":
            say("FGQ-13", "warn", n, "a text box of fixed size in a layout that grows: longer text runs out of it")
        if n.get("variants", 0) > 40:
            say("FGQ-14", "warn", n, "%d variants: see whether some are on and off, texts or exchanged parts" % n["variants"])
    if d.get("cut"):
        say("FGQ-00", "not checked", None, "the reading was cut: at least %d layers are missing. Run the reader again with what stands under next, or read the screens one by one" % d["cut"])
    if not top and not any(n["type"] in ("COMPONENT", "COMPONENT_SET") for n in d["nodes"]):
        say("FGQ-00", "fail", None, "no frame and no component in the reading")
    for s in top:
        inside = list(below(s))
        texts = [n for n in inside if n["type"] == "TEXT" and not n.get("hidden") and not (d.get("reader") == 2 and n.get("inInstance"))] + [w for n in inside for w in n.get("words", [])]
        pictures = [n for n in inside + [s] if n.get("image") and area(n.get("box")) >= 0.8 * area(s.get("box"))]
        if pictures and len(texts) < 3:
            say("FGQ-01", "fail", s, "a picture of a screen, not a screen: %d texts, one image over the whole frame" % len(texts))
        elif not texts and area(s.get("box")):
            say("FGQ-01", "warn", s, "holds no editable text")
    own = [n for n in d["nodes"] if not n.get("inInstance")]
    frames = [n for n in own if n["type"] in ("FRAME", "COMPONENT") and len([c for c in kids[n["id"]] if not c.get("absolute")]) > 1 and not all(c["type"] in ("VECTOR", "LINE", "ELLIPSE", "BOOLEAN_OPERATION", "RECTANGLE", "POLYGON", "STAR") for c in kids[n["id"]])]
    loose = [n for n in frames if n.get("layout", "NONE") == "NONE"]
    for n in loose:
        say("FGQ-02", "warn", n, "%d parts without automatic layout: longer text will not push the rest" % len(kids[n["id"]]))
    for n in own:
        if n["type"] == "GROUP" and any(c["type"] == "TEXT" for c in kids[n["id"]]):
            say("FGQ-02", "warn", n, "a group that holds text: a frame with automatic layout can grow")
    named = [n for n in own if n["type"] not in ("PAGE", "VECTOR")]
    # Screen by screen: one careless screen would disappear among many good ones.
    place = lambda n: next((p for p in [n["id"], *up(n, nodes)] if any(p == s["id"] for s in top)), None)
    by_screen = collections.defaultdict(list)
    for n in named:
        by_screen[place(n)].append(n)
    for some in by_screen.values():
        plain = [n for n in some if PLAIN.match(n["name"]) and not (n["type"] == "TEXT" and n["name"] == n.get("text"))]
        if len(plain) > 0.1 * len(some):
            say("FGQ-03", "warn", plain[0], "%d of %d layers have the name they were born with" % (len(plain), len(some)))
    raw = [n for n in own if (n.get("rawFill") or n.get("rawStroke")) and not n.get("hidden") and n["type"] != "PAGE"]
    painted = [n for n in own if n.get("rawFill") or n.get("rawStroke") or {"fills", "strokes"} & set(n.get("bound", []))]
    if raw:
        colours = collections.Counter(c for n in raw for c in n.get("rawFill", []) + n.get("rawStroke", []))
        say("FGQ-04", "warn", raw[0], "%d layers with a colour that is neither variable nor style: %s" % (len(raw), ", ".join(c for c, _ in colours.most_common(6))))
    text = [n for n in own if n["type"] == "TEXT"]
    bare = [n for n in text if not n.get("textStyle") and "fontSize" not in n.get("bound", [])]
    if bare:
        say("FGQ-05", "warn", bare[0], "%d of %d texts have no text style and no variable" % (len(bare), len(text)))
    for n in d["nodes"]:
        if n.get("missingFont"):
            say("FGQ-06", "fail", n, "the font is not there: the text looks different for others and cannot be edited")
        if n.get("placeholder"):
            say("FGQ-10", "fail", n, "is still marked as being worked on")
        if n["type"] == "TEXT" and not n.get("hidden"):
            if not n.get("text", "").strip():
                say("FGQ-10", "warn", n, "an empty text")
            elif DUMMY.search(n["text"]) and not any(nodes.get(p, {}).get("type") == "COMPONENT" for p in up(n, nodes)):
                say("FGQ-10", "warn", n, "text of a sample: %s" % n["text"][:40])
            if n.get("spills"):
                say("FGQ-07", "fail", n, "the words are %.0f px higher than their box and lie on what stands below" % n["spills"])
            if n.get("outside"):
                say("FGQ-07", "fail" if not n.get("truncates") else "note", n, "%.0f px of the text lie outside of %s, which cuts" % tuple(n["outside"]))
            for p in up(n, nodes) if d.get("reader") != 2 else ():
                q = nodes.get(p, {})
                if q.get("clips") and q.get("box") and n.get("box"):
                    a, b = n["box"], q["box"]
                    out = max(b[0] - a[0], b[1] - a[1], a[0] + a[2] - b[0] - b[2], a[1] + a[3] - b[1] - b[3])
                    if out > 1:
                        say("FGQ-07", "fail" if not n.get("truncates") else "note", n, "%.0f px of the text lie outside of %s, which cuts" % (out, q["name"]))
                    break
        for w in n.get("words", []):
            if not n.get("hidden") and DUMMY.search(w):
                say("FGQ-10", "warn", n, "text of a sample in an instance: %s" % w[:40])
        if n.get("hidden") and not n.get("inInstance") and not any(nodes.get(p, {}).get("type") in ("COMPONENT", "COMPONENT_SET") for p in up(n, nodes)):
            say("FGQ-16", "note", n, "a hidden layer in a screen: a leftover, or a state that should have its own frame")
        if n.get("byHand"):
            say("FGQ-15", "warn", n, "changed by hand on the instance: %s. A variant or a variable is missing, or it is a slip" % ", ".join(n["byHand"]))
        if "gone" in (n.get("links") or []):
            say("FGQ-09", "fail", n, "a link leads to a frame that is not there")
    shape = lambda n: (n["type"], tuple(shape(c) for c in kids[n["id"]]))
    alike = collections.defaultdict(list)
    for n in own:
        if n["type"] == "FRAME" and n not in top and len(kids[n["id"]]) > 1:
            alike[nodes.get(n.get("parent"), {}).get("id"), shape(n)].append(n)
    for same in alike.values():
        if len(same) > 2:
            say("FGQ-08", "warn", same[0], "%d frames beside each other are built alike and are no instances of one component" % len(same))
    for n in d["nodes"]:
        if n["type"] == "COMPONENT_SET":
            names = [c["name"] for c in kids[n["id"]]]
            if [x for x in names if not re.fullmatch(r"[^=,]+=[^=,]+(, [^=,]+=[^=,]+)*", x)]:
                say("FGQ-08", "fail", n, "variants without names of the form property=value")
            if len(set(names)) < len(names):
                say("FGQ-08", "fail", n, "two variants are the same: " + ", ".join(sorted({x for x in names if names.count(x) > 1})))
        if n["type"] == "COMPONENT_SET" or n["type"] == "COMPONENT" and nodes.get(n.get("parent"), {}).get("type") != "COMPONENT_SET":
            if not n.get("description"):
                say("FGQ-08", "note", n, "no description: what it is for and what not")
            if any(c["type"] == "TEXT" for c in below(n)) and not any(p.endswith(":TEXT") for p in n.get("properties", [])):
                say("FGQ-08", "note", n, "its words are no property: they are changed only by going into the layers")
        if n["type"] == "INSTANCE" and n.get("main", 1) is None:
            say("FGQ-08", "fail", n, "the component of this instance is gone")
    linked = {x for n in d["nodes"] for x in n.get("links") or []}
    if linked and len(top) > 1:
        lost = [s for s in top if s["id"] not in linked and not any(m.get("links") for m in [s] + list(below(s)))]
        if lost:
            say("FGQ-09", "note", lost[0], "%d frames are part of no link" % len(lost))
    instances = [n for n in own if n["type"] == "INSTANCE"]
    numbers = {"screens": len(top), "layers": len(own), "texts": len(text), "components": sum(n["type"] == "COMPONENT_SET" or n["type"] == "COMPONENT" and nodes.get(n.get("parent"), {}).get("type") != "COMPONENT_SET" for n in own),
               "instances": len(instances), "with_layout": "%d of %d" % (len(frames) - len(loose), len(frames)), "colour_from_system": "%d of %d" % (len(painted) - len(raw), len(painted)), "text_from_system": "%d of %d" % (len(text) - len(bare), len(text)), "links": len(linked - {"gone"})}
    for w in filter(None, (wants or "").split(",")):
        k, _, v = w.partition("=")
        k = {"frames": "screens"}.get(k, k)
        if k not in numbers or not v.isdigit():
            raise ValueError("--wants %s: use frames, components, instances, texts or links with a number" % w)
        if numbers[k] < int(v):
            say("FGQ-11", "fail", None, "%s: %s found, %s announced" % (k, numbers[k], v))
    return found, numbers


def up(n, nodes):
    p, seen = n.get("parent"), set()
    while p and p in nodes and p not in seen:
        seen.add(p)
        yield p
        p = nodes[p].get("parent")


def beside(d):
    """The layers with their place beside the layer that holds them: a screen that was moved on the canvas has not changed inside."""
    at = {n["id"]: n for n in d["nodes"]}
    def place(n):
        p = at.get(n.get("parent"), {}).get("box")
        return [round(n["box"][0] - p[0], 1), round(n["box"][1] - p[1], 1)] + n["box"][2:] if n.get("box") and p else n.get("box")
    return {i: dict(n, box=place(n)) if n.get("box") else n for i, n in at.items()}


def compare(a, b, allowed=()):
    if a.get("reader") != b.get("reader"):
        raise ValueError("the two readings come from different versions of the reader: read both again with one")
    old, new = beside(a), beside(b)
    def free(i, nodes):
        return i in allowed or any(p in allowed for p in up(nodes[i], nodes))
    changed = {}
    for i in old.keys() & new.keys():
        keys = sorted(k for k in (set(old[i]) | set(new[i])) - {"depth"} if old[i].get(k) != new[i].get(k))
        if keys:
            changed[i] = {"name": new[i]["name"], "what": {k: [old[i].get(k), new[i].get(k)] for k in keys}}
    added, removed = [i for i in new if i not in old], [i for i in old if i not in new]
    outside = []
    if allowed:
        for i in changed:
            only_moved = set(changed[i]["what"]) == {"box"}
            if not free(i, new):
                outside.append({"node": i, "name": new[i]["name"], "how": "moved or resized with the rest" if only_moved else "changed"})
        outside += [{"node": i, "name": new[i]["name"], "how": "added"} for i in added if not free(i, new)]
        outside += [{"node": i, "name": old[i]["name"], "how": "removed"} for i in removed if not free(i, old)]
    return {"added": [{"node": i, "name": new[i]["name"]} for i in added], "removed": [{"node": i, "name": old[i]["name"]} for i in removed], "changed": changed, "outside": outside, "cut": bool(a.get("cut") or b.get("cut"))}


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    c = sub.add_parser("check"); c.add_argument("reading", nargs="+"); c.add_argument("--json"); c.add_argument("--wants")
    k = sub.add_parser("compare"); k.add_argument("before"); k.add_argument("after"); k.add_argument("--allowed", default="")
    j = sub.add_parser("join"); j.add_argument("out"); j.add_argument("reading", nargs="+")
    try:
        a = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if a.job == "join":
            d = read(*a.reading)
            pathlib.Path(a.out).write_text(json.dumps(d, ensure_ascii=False) + "\n", encoding="utf-8")
            print("%d layers in %s%s" % (len(d["nodes"]), a.out, ". Not complete: %d parts are still to be read" % d["cut"] if d.get("cut") else ""))
            return 1 if d.get("cut") else 0
        if a.job == "check":
            found, numbers = check(read(*a.reading), a.wants)
            order = ("fail", "warn", "not checked", "note")
            for f in sorted(found, key=lambda f: (order.index(f["level"]), f["code"])):
                print("%-11s %s  %s %s: %s" % (f["level"].upper(), f["code"], f["node"], f["name"], f["text"]))
            print(", ".join("%s: %s" % (x.replace("_", " "), y) for x, y in numbers.items()))
            n = collections.Counter(f["level"] for f in found)
            print("%d failed, %d warnings, %d not checked, %d notes. This is structure; how it looks is seen in a picture" % (n["fail"], n["warn"], n["not checked"], n["note"]))
            if a.json:
                pathlib.Path(a.json).write_text(json.dumps({"numbers": numbers, "findings": found}, indent=1) + "\n", encoding="utf-8")
            return 1 if n["fail"] else 0
        r = compare(read(a.before), read(a.after), [x for x in a.allowed.split(",") if x])
        print(json.dumps(r, indent=1, ensure_ascii=False))
        return 1 if any(x["how"] != "moved or resized with the rest" for x in r["outside"]) or r["cut"] else 0
    except (OSError, ValueError, KeyError, TypeError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
