#!/usr/bin/env python3
"""Turn the use cases of a feature into flow boards for a Figma design file: checks the content, places the branches, and writes the code that builds the boards. Standard library only, no network.

  python flows.py example flows.json                an invented feature with three use cases and one shared part, to begin from
  python flows.py check flows.json                  what is too long, has no way out, or belongs into a use case of its own
  python flows.py build flows.json --out parts/     1.js, 2.js ...: run them in order with the tool that runs code in a Figma file

The rules and the form of the file stand in references/flow-pages.md. It builds nothing itself and does not know whether a flow is right.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
WORDS = {"overview": "Overview", "screens": "Screens", "flow": "Flow", "states": "States and rules", "about": "About this use case", "facts": "Facts", "actor": "Who", "trigger": "Starts when", "before": "Needed before", "result": "Done when", "notes": "Notes for building", "key": "Key",
         "k_action": "What the person does", "k_system": "What the system does", "k_alt": "Another way (A)", "k_error": "Goes wrong (E)", "back": "Back to {}", "go": "Goes on in {}", "end": "Ends here", "count": "{} screens, {} branches", "moments": "{} moments, {} branches", "next": "Leads to {}",
         "shared": "Shared parts", "nothing": "Nothing shown", "else": "What else can happen", "sketch": "Screens are sketches", "head": ["Screen", "When", "What it shows", "What follows"]}
COLS, WIDE = {"count": 6, "least": 3, "cw": 390, "gap": 220}, {"count": 4, "least": 2, "cw": 710, "gap": 200}   # both fill the 3440 px beside the text of a board
CASES, PHASES, STACK, NOTES, ROWS, LABEL, MOMENTS = 12, 5, 4, 5, 7, 6, 4


class Wrong(Exception):
    pass


def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))
    return valid(d)


def need(x, where, *names):
    if not isinstance(x, dict):
        raise Wrong("%s: an object is expected" % where)
    for n in names:
        if x.get(n) in (None, "", []):
            raise Wrong('%s: "%s" is missing' % (where, n))


def valid(d):
    need(d, "the file", "name", "goal", "screens", "cases")
    d["words"] = dict(WORDS, **d.get("words", {}))
    d.setdefault("device", {"w": 390, "h": 844})
    need(d["device"], "device", "w", "h")
    for k, s in d["screens"].items():
        need(s, "screen " + k, "name")
        if bool(s.get("node")) == bool(s.get("ui")):
            raise Wrong('screen %s: either "node" (the ID of a frame or component in the file) or "ui" (a sketch)' % k)
    ids = [c.get("id") for c in d["cases"] if isinstance(c, dict)]
    if len(set(ids)) != len(d["cases"]):
        raise Wrong("every use case needs an id of its own")
    for c in d["cases"]:
        w = "use case %s" % c.get("id")
        need(c, w, "id", "name", "goal")
        c.setdefault("status", "Draft")
        c.setdefault("branches", [])
        if not c.get("shared"):
            need(c, w, "phase")
        if c.get("lanes"):
            need(c, w, "moments")
            for x in c["lanes"]:
                need(x, w + ", lane", "name", *(() if x.get("words") else ("w", "h")))
            names = {x["name"] for x in c["lanes"]}
            for m in c["moments"]:
                need(m, w + ", moment", "name", "event")
                if set(m.get("shows", {})) - names or m.get("tap") and m.get("lane") not in names:
                    raise Wrong("%s: moment %s names a lane that is not there" % (w, m["name"]))
                for x in c["lanes"]:
                    v = m.get("shows", {}).get(x["name"])
                    if v and not x.get("words") and v not in d["screens"]:
                        raise Wrong('%s: there is no screen "%s"' % (w, v))
            for e in c["branches"]:
                need(e, w + ", branch", "id", "kind", "when", "shows", "to")
            steps, main = [], len(c["moments"])
        else:
            need(c, w, "main")
            for e in c["branches"]:
                need(e, w + ", branch", "id", "kind", "from", "when", "screens", "to")
            steps, main = [m for part in [c["main"]] + [e["screens"] for e in c["branches"]] for m in part], len(c["main"])
            for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
                for m in part[:-1]:
                    need(m, w + ", step", "does")
        for m in steps:
            need(m, w + ", step", "screen")
            if m["screen"] not in d["screens"]:
                raise Wrong('%s: there is no screen "%s"' % (w, m["screen"]))
        for e in c["branches"]:
            if e["kind"] not in ("alt", "error"):
                raise Wrong('%s %s: kind is "alt" or "error"' % (w, e["id"]))
            if "from" in e and not 1 <= e["from"] <= main:
                raise Wrong("%s %s: there is no step %s" % (w, e["id"], e["from"]))
            to = str(e["to"])
            if not (to == "end" or to in ids or to.isdigit() and 1 <= int(to) <= main):
                raise Wrong('%s %s: "to" is a step, the ID of a use case or "end", not "%s"' % (w, e["id"], to))
            e["to"] = to
        for r in c.get("states", []):
            if len(r) != 4:
                raise Wrong("%s: a row of states has four cells" % w)
        for x in c.get("leads", []):
            if x not in ids:
                raise Wrong("%s leads to %s, which is not there" % (w, x))
    return d


def grid(d):
    g = dict(COLS if d["device"]["w"] <= d["device"]["h"] else WIDE)
    g["sh"] = round(d["device"]["h"] * g["cw"] / d["device"]["w"])
    return g


def place(case, count):
    """Gives every branch its column in the second row, as near below its step as there is room. Returns the branches without a place."""
    taken, left = set(), []
    for e in sorted(case["branches"], key=lambda e: e["from"]):
        n, free = len(e["screens"]), None
        for c in sorted(range(count - n + 1), key=lambda c: (abs(c - e["from"] + 1), c)):
            if not taken & set(range(c, c + n)):
                free = c
                break
        if free is None:
            left.append(e["id"])
            free = 0
        taken |= set(range(free, free + n))
        e["col"] = free
    for i, e in enumerate(sorted(case["branches"], key=lambda e: -abs(e["col"] - e["from"] + 1))):
        e["track"] = min(i, 2)                                                        # the farthest line runs highest, so lines from one screen do not cross
    for step in {e["from"] for e in case["branches"]}:
        for k, e in enumerate(sorted((e for e in case["branches"] if e["from"] == step), key=lambda e: e["col"])):
            e["k"] = k
    return left


def screens_of(c):
    return [x for m in c["moments"] for n, x in m.get("shows", {}).items() if not next(z for z in c["lanes"] if z["name"] == n).get("words") and x] if c.get("lanes") else [m["screen"] for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p]


def check(d):
    out, g, say = [], grid(d), lambda w, code, text: out.append({"where": w, "code": code, "finding": text})
    own, runs, words = [c for c in d["cases"] if not c.get("shared")], {}, lambda t: len(str(t).split())
    if len(own) > CASES:
        say("overview", "FLW-02", "%d use cases; more than %d is more than one feature: divide it" % (len(own), CASES))
    phases = list(dict.fromkeys(c["phase"] for c in own))
    if len(phases) > PHASES or any(sum(c["phase"] == p for c in own) > STACK for p in phases):
        say("overview", "FLW-02", "at most %d phases with %d use cases each" % (PHASES, STACK))
    for c in d["cases"]:
        i, main = c["id"], c.get("moments") or c["main"]
        most = MOMENTS if c.get("lanes") else g["count"]
        if len(main) > most:
            say(i, "FLW-01", "%d %s on the main path, %d at most: a goal reached on the way is a use case of its own, a part others use too is a shared part" % (len(main), "moments" if c.get("lanes") else "screens", most))
        if not c.get("shared"):
            for k in ("actor", "trigger", "result"):
                if not c.get(k):
                    say(i, "FLW-03", 'no "%s"' % k)
        if words(c["name"]) > 7:
            say(i, "FLW-03", "name with %d words; verb and object, 7 at most" % words(c["name"]))
        if not any(e["kind"] == "error" for e in c["branches"]) and not c.get("no_error"):
            say(i, "FLW-05", 'nothing goes wrong here? Add the branch, or say why there is none in "no_error"')
        if c.get("lanes"):
            if len(c["branches"]) > 3:
                say(i, "FLW-04", "%d branches below the moments, 3 at most" % len(c["branches"]))
        else:
            for e in c["branches"]:
                if len(e["screens"]) > 3:
                    say(i, "FLW-04", "%s has %d screens; from 4 on it is a use case of its own" % (e["id"], len(e["screens"])))
                if words(e["when"]) > 14:
                    say(i, "FLW-06", "%s: the condition has %d words, 14 at most" % (e["id"], words(e["when"])))
            left = place(c, g["count"]) if all(len(e["screens"]) <= g["count"] for e in c["branches"]) else ["the long one"]
            if left:
                say(i, "FLW-04", "no room in the row of branches for %s: %d screens fit" % (", ".join(left), g["count"]))
            for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
                for m in part[:-1]:
                    if words(m["does"]) > LABEL:
                        say(i, "FLW-06", "'%s' has %d words, %d at most on an arrow" % (m["does"], words(m["does"]), LABEL))
                    if not m.get("tap") and not m.get("system"):
                        say(i, "FLW-06", "'%s' begins at no control: name it in \"tap\", or set \"system\" if nobody does it" % m["does"])
                for a, b in zip(part, part[1:]):
                    runs.setdefault((a["screen"], b["screen"]), set()).add(i)
        if len(c.get("notes", [])) > NOTES:
            say(i, "FLW-07", "%d notes, %d at most; the rest belongs into the states" % (len(c["notes"]), NOTES))
        if c.get("status", "").lower().startswith("ready") and not c.get("states"):
            say(i, "FLW-07", "called ready, but it has no states and rules")
    for (a, b), who in runs.items():
        if len(who) > 1:
            say(", ".join(sorted(who)), "FLW-01", '"%s" and "%s" follow each other in more than one use case: make them a shared part' % (d["screens"][a]["name"], d["screens"][b]["name"]))
    used = {x for c in d["cases"] for x in screens_of(c)}
    for k in d["screens"]:
        if k not in used:
            say("screens", "FLW-01", '"%s" stands in no flow' % k)
    return out


def ready(d):
    """The content as figma_flows.js reads it: places, words, texts that are put together."""
    d, g = copy.deepcopy(d), grid(d)
    w, d["grid"] = d["words"], g
    own = [c for c in d["cases"] if not c.get("shared")]
    d["phases"] = d.get("phases") or list(dict.fromkeys(c["phase"] for c in own))
    sketch = any(s.get("ui") for s in d["screens"].values())
    d["stamp"] = " · ".join(str(x) for x in (d.get("version"), d.get("date"), d.get("remark"), w["sketch"] if sketch else None) if x)
    for c in d["cases"]:
        lanes = c.get("lanes")
        if not lanes:
            place(c, g["count"])
        steps = [] if lanes else [m for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p[:-1]]
        c["uses"] = {"system": any(not m.get("tap") for m in (c["moments"][:-1] if lanes else steps)), "alt": any(e["kind"] == "alt" for e in c["branches"]), "error": any(e["kind"] == "error" for e in c["branches"])}
        for e in c["branches"]:
            e["then"] = e.get("then") or (w["end"] if e["to"] == "end" else (w["back"] if e["to"].isdigit() else w["go"]).format(e["to"]))
        c["count"] = (w["moments"] if lanes else w["count"]).format(len(c["moments"]) if lanes else len(set(screens_of(c))), len(c["branches"]))
        to = list(dict.fromkeys(c.get("leads", []) + [e["to"] for e in c["branches"] if e["to"] != "end" and not e["to"].isdigit()]))
        c["next"] = w["next"].format(", ".join(to)) if to else ""
        c["height"] = 2424 if lanes else max(1800, 208 + 2 * g["sh"] + 308 + 220)
        used = g["count"] if lanes else max([g["least"], len(c["main"])] + [e["col"] + len(e["screens"]) for e in c["branches"]])
        c["width"] = 920 + used * (g["cw"] + g["gap"]) - g["gap"] + 120                # the boards have one height; the width follows the columns
        rows = c.get("states")
        if rows:
            n = -(-len(rows) // ROWS)
            c["states"] = [rows[i * len(rows) // n:(i + 1) * len(rows) // n] for i in range(n)]
    return d


def slim(d, job):
    """Only what one part needs, so that it fits into one call."""
    drawn, uses = [k for k, s in d["screens"].items() if not s.get("node")], {x[0] for x in job.get("uses", [])}
    keep = set(drawn[slice(*job["screens"])]) if job.get("screens") else set()
    light = lambda c: dict({k: v for k, v in c.items() if k in ("id", "name", "phase", "status", "shared", "count", "next")}, branches=[{"to": e["to"], "then": e["then"]} for e in c["branches"]])
    return dict(d, screens={k: s if k in keep else {x: y for x, y in s.items() if x != "ui"} for k, s in d["screens"].items()}, cases=[c if c["id"] in uses else light(c) for c in d["cases"] if c["id"] in uses or job.get("overview")])


def parts(d):
    """The code for Figma, in as few parts as the size of one call allows: the screens, each use case, the overview."""
    d = ready(d)
    code = "\n".join(l for l in (HERE / "figma_flows.js").read_text(encoding="utf-8").split("\n") if not l.startswith("//"))
    make = lambda job: code.replace("/*DECK*/null", json.dumps(slim(d, job), ensure_ascii=False, separators=(",", ":")), 1).replace("/*JOB*/null", json.dumps(job), 1)
    todo, y = [("screens", i) for i in range(sum(not s.get("node") for s in d["screens"].values()))], 1560
    for c in d["cases"]:
        todo.append(("uses", [c["id"], y]))
        y += max(c["height"] + 240, len(c.get("states") or []) * 1200 + 120) + 240
    todo.append(("overview", True))
    out, job, last = [], {"first": True}, None
    for kind, x in todo:
        new = copy.deepcopy(job)
        if kind == "screens":
            new["screens"] = [new.get("screens", [x])[0], x + 1]
        elif kind == "uses":
            new.setdefault("uses", []).append(x)
        else:
            new["overview"] = True
        text = make(new)
        if len(text) > SIZE and last:
            out.append(last)
            new = {"screens": [x, x + 1]} if kind == "screens" else {"uses": [x]} if kind == "uses" else {"overview": True}
            text = make(new)
        if len(text) > SIZE:
            raise Wrong("%s alone is too large for one call: shorten its texts" % ("the overview" if kind == "overview" else "a screen" if kind == "screens" else x[0]))
        job, last = new, text
    return out + [last]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    a = ap.parse_args()
    try:
        if a.job == "example":
            if a.file.exists():
                raise Wrong("%s is there already; it is not replaced" % a.file)
            a.file.write_text((HERE / "example-flows.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("Wrote %s" % a.file)
            return 0
        d = load(a.file)
        found = check(d)
        for x in found:
            print("%s  %s  %s" % (x["code"], x["where"], x["finding"]))
        print("%d use cases, %d screens: %s" % (len(d["cases"]), len(d["screens"]), "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            folder = a.out or a.file.with_suffix("")
            folder.mkdir(parents=True, exist_ok=True)
            for i, text in enumerate(parts(d), 1):
                (folder / ("%d.js" % i)).write_text(text, encoding="utf-8")
                print("Wrote %s (%d letters)" % (folder / ("%d.js" % i), len(text)))
        return 1 if found else 0
    except (Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
