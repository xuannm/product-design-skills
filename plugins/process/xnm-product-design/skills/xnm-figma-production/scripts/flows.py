#!/usr/bin/env python3
"""Turn the use cases of a feature into a flow document in a Figma design file: checks the content, lays it out on numbered pages of one width, one for each use case, writes the history of versions, and makes the code that builds the pages. Standard library only, no network.

  python flows.py example flows.json                an invented feature with three use cases and one shared part, to begin from
  python flows.py check flows.json                  what is too long, has no way out, or belongs into a use case of its own
  python flows.py build flows.json --out parts/     1.js, 2.js ...: run them in order with the tool that runs code in a Figma file

The rules and the form of the file stand in references/flow-pages.md. It builds nothing itself and does not know whether a flow is right.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
WORDS = {"overview": "Overview", "screens": "Screens", "flow": "Flow", "states": "States", "about": "About this use case", "facts": "Facts", "actor": "Who", "trigger": "Starts when", "before": "Needed before", "result": "Done when", "notes": "Notes for building", "key": "Key",
         "k_action": "What the person does", "k_system": "What the system does", "k_alt": "Another way (A)", "k_error": "Goes wrong (E)", "back": "Back to {}", "go": "Goes on in {}", "end": "Ends here", "count": "{} screens, {} branches", "moments": "{} moments, {} branches", "next": "Leads to {}",
         "shared": "Shared parts", "nothing": "Nothing shown", "else": "What else can happen", "sketch": "Screens are sketches", "head": ["Screen", "When", "What it shows", "What follows"],
         "fail": "If it fails", "rules": "Rules and data", "rule": "Business rules", "data": "Data that is entered", "accept": "Acceptance criteria", "criteria": "{} criteria", "rights": "Who may do what", "case": "Use case", "yes": "Yes", "no": "No", "open": "Open questions", "object": "States of {}", "proves": "Main path",
         "rule_head": ["ID", "Rule", "Source", "Applies at", "If it is not met"], "data_head": ["Field", "Needed", "What is accepted", "Message if not"], "accept_head": ["ID", "Given", "When", "Then", "Proves"], "open_head": ["Question", "Who decides", "Concerns"], "move_head": ["No.", "From", "What happens", "Condition", "To", "Use case"],
         "new": "New", "changed": "Changed", "removed": "Removed", "changes": "Changes", "since": "compared with {}", "no_reason": "Reason not recorded", "looks": "Only the look has changed", "again": "Run again",
         "change_head": ["Kind", "ID", "Before", "Now", "Reason", "Tests to run"], "cover": "Cover", "kind": "UX/UI flow", "contents": "Contents", "history": "Version history", "first": "First version", "no_compare": "Not compared: the file of the version before is missing", "no_change": "No change in the content", "more": "and {} more", "no_row": "This version has no row in the history yet: build it once",
         "cover_facts": ["Version", "Status", "Date", "Made by", "Approved by", "Holds"], "not_yet": "Not yet", "holds": "{} use cases, {} screens, {} tests", "history_head": ["Version", "Date", "By", "What changed", "Tests to run"],
         "page": "Page {} of {}", "from": "From step {}", "whole": "The whole feature", "else_head": ["ID", "When", "What every display does", "Then"],
         "hand": "Before the hand-over", "hand_head": ["Looked at", "Result", "Where"], "good": "Good", "points": "{} points", "unseen": "{} not looked at",
         "checks": ["Each use case has a short flow of its own", "Branches and errors have a way on", "Every button leads somewhere", "Rules are applied and have a source", "Every branch and rule has a criterion", "Questions are answered, rules are agreed", "Screens are the design, not a sketch", "Cover and history are complete"],
         "f_lead": '"{}" leads nowhere: name its target in "exits"', "f_dead": "A dead end: nothing leads on from here", "f_prop": "A proposal, nobody has agreed to it yet", "f_sketch": "{} screens are sketches, not the design",
         "k_main": "Main path", "k_other": "Other way", "k_err": "Error", "k_rule": "Rule", "k_data": "Wrong value", "wrong": "{}: enter a value that is not allowed (allowed: {})",
         "x_tests": "Test cases", "x_test_head": ["Test", "Use case", "Kind", "Given", "Steps", "Expected", "Screens", "Rules", "Criterion", "Change", "Result", "Tester", "Date", "Note"], "x_results": ["Passed", "Failed", "Blocked"],
         "x_trace": "Trace", "x_trace_head": ["ID", "Rule or branch", "Source or use case", "Use cases", "Applies at", "Screens", "Tests"], "x_screens": "Screens", "x_screen_head": ["Screen", "Name", "Used at", "Tests", "Other ways out"], "x_hand": "Before hand-over", "x_hand_head": ["Code", "Where", "Finding"]}
PER = {"tall": (5, 4, 6), "wide": (2, 2, 4)}                                           # screens side by side on the main path and in the branches, and at most on a main path: phones, wide screens
CASES, PHASES, STACK, NOTES, LABEL, MOMENTS = 12, 5, 4, 5, 6, 4
KINDS = ("overview", "about", "path", "branches", "lanes", "tables")
WIDTH, ROLES, STATES, MOVES = 1776, 6, 5, 8                                        # what a page holds between its margins; columns of the rights; size of the picture of states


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
        if s.get("ui") and all(p.get("k") == "card" for p in s["ui"]):
            raise Wrong('screen %s: a card alone is a part of a screen. Draw what it stands on before it ("map", "strip" or other parts)' % k)
    marks = [s.get("id", k) for k, s in d["screens"].items()]
    if len(set(marks)) != len(marks):
        raise Wrong("every screen needs an id of its own")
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
    business(d, ids)
    return d


def business(d, ids):
    """The parts that make the flows a specification: rules, rights, states of the object, data, criteria, open questions. All of them may be absent."""
    known = []
    for r in d.setdefault("rules", []):
        need(r, "rules", "id", "rule")
        known.append(r["id"])
    if len(set(known)) != len(known):
        raise Wrong("every rule needs an id of its own")
    for c in d["cases"]:
        w, places = "use case %s" % c["id"], {str(i + 1) for i in range(len(c.get("moments") or c["main"]))} | {e["id"] for e in c["branches"]}
        for r in c.setdefault("rules", []):
            need(r, w + ", rules", "id")
            if r["id"] not in known:
                raise Wrong("%s: there is no rule %s" % (w, r["id"]))
            r["at"] = [str(x) for x in r.get("at", [])]
            if set(r["at"]) - places:
                raise Wrong("%s: %s applies at a step or branch that is not there" % (w, r["id"]))
        for r in c.setdefault("data", []):
            if len(r) != 4:
                raise Wrong("%s: a row of data has four cells" % w)
        may = {"main"} | {e["id"] for e in c["branches"]} | {r["id"] for r in c["rules"]}
        for a in c.setdefault("accept", []):
            need(a, w + ", accept", "id", "given", "when", "then", "proves")
            if set(a["proves"]) - may:
                raise Wrong('%s %s: "proves" names a branch or a rule that this use case does not have' % (w, a["id"]))
        if len({a["id"] for a in c["accept"]}) != len(c["accept"]):
            raise Wrong("%s: every criterion needs an id of its own" % w)
        if set(c.get("rights", {})) - set(d.get("roles", [])):
            raise Wrong("%s: rights name a role that is not in \"roles\"" % w)
    for q in d.setdefault("open", []):
        need(q, "open", "question", "who")
    o = d.get("object")
    if o:
        need(o, "object", "name", "states", "moves")
        for s in o["states"]:
            need(s, "object, states", "name")
        names = [s["name"] for s in o["states"]]
        for m in o["moves"]:
            need(m, "object, moves", "from", "event", "to")
            if m["from"] not in names or m["to"] not in names or m.get("case") and m["case"] not in ids:
                raise Wrong("object: the move '%s' names a state or use case that is not there" % m["event"])


def grid(d):
    return PER["tall" if d["device"]["w"] <= d["device"]["h"] else "wide"]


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
    lost = [k for k in ("version", "date", "author") if not d.get(k)]
    if lost:
        say("cover", "FLW-14", "the cover and the history need: %s" % ", ".join(lost))
    for c in d["cases"]:
        i, main = c["id"], c.get("moments") or c["main"]
        most = MOMENTS if c.get("lanes") else g[2]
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
    specify(d, say)
    used = {x for c in d["cases"] for x in screens_of(c)}
    for k in d["screens"]:
        if k not in used:
            say("screens", "FLW-01", '"%s" stands in no flow' % k)
    return out


def specify(d, say):
    """What a specification needs. With "spec": true every use case has to have it; without, only what is there is looked at."""
    spec, applied = d.get("spec"), {r["id"] for c in d["cases"] for r in c["rules"]}
    for r in d["rules"]:
        if r["id"] not in applied:
            say("rules", "FLW-08", "%s is applied in no use case" % r["id"])
        if not r.get("source"):
            say("rules", "FLW-08", "%s has no source: name it, or say that it is proposed and who decides" % r["id"])
    for c in d["cases"]:
        i, proved = c["id"], {x for a in c["accept"] for x in a["proves"]}
        if spec and not c["accept"]:
            say(i, "FLW-09", "a specification without acceptance criteria")
        if c["accept"]:
            rest = [x for x in ["main"] + [e["id"] for e in c["branches"]] + [r["id"] for r in c["rules"]] if x not in proved]
            if rest:
                say(i, "FLW-09", "no criterion proves %s" % ", ".join("the main path" if x == "main" else x for x in rest))
        if spec and not c.get("states"):
            say(i, "FLW-07", "a specification without its states")
        if spec and not c.get("shared") and d.get("roles") and not c.get("rights"):
            say(i, "FLW-08", "it is not said which role may do it")
    if spec and not d.get("roles"):
        say("overview", "FLW-08", 'no "roles": who may do what is not said')
    if len(d.get("roles", [])) > ROLES:
        say("overview", "FLW-08", "%d roles, %d at most in one table" % (len(d["roles"]), ROLES))
    if "[TO CONFIRM" in json.dumps({k: v for k, v in d.items() if k != "open"}, ensure_ascii=False) and not d["open"]:
        say("overview", "FLW-10", 'something is marked [TO CONFIRM], but "open" does not say who decides')
    o = d.get("object")
    if o:
        for k, s in enumerate(o["states"]):
            if k and not any(m["to"] == s["name"] != m["from"] for m in o["moves"]):
                say("object", "FLW-10", '"%s" is never reached' % s["name"])
            if not s.get("final") and not any(m["from"] == s["name"] != m["to"] for m in o["moves"]):
                say("object", "FLW-10", '"%s" has no way out; mark it "final" if it is an end' % s["name"])
        if len(o["states"]) > STATES or len(o["moves"]) > MOVES:
            say("object", "FLW-10", "%d states and %d moves; %d and %d fit on the page" % (len(o["states"]), len(o["moves"]), STATES, MOVES))


def runs(n, per):
    """First and last of what stands in one row; the last screen of a row is the first of the next, so no arrow is lost."""
    out, a = [], 0
    while True:
        b = min(a + per, n)
        out.append((a, b))
        if b == n:
            return out
        a = b - 1


def sheets(d, c):
    """What developers and testers need of one use case, as tables: other ways (of moments), rules, data, states, criteria."""
    w, rule = d["words"], {r["id"]: r for r in d["rules"]}
    tag = lambda i: d["tags"].get("%s %s" % (c["id"], i))
    out = [{"title": w["rule"], "head": w["rule_head"], "ws": [90, 760, 300, 140, 0], "rows": [[r["id"], rule[r["id"]]["rule"], rule[r["id"]].get("source", "–"), ", ".join(r["at"]) or "–", r.get("broken", "–")] for r in c["rules"]], "tags": [d["tags"].get(r["id"]) for r in c["rules"]]},
           {"title": w["data"], "head": w["data_head"], "ws": [260, 110, 760, 0], "rows": c["data"], "tags": [tag(r[0]) for r in c["data"]]},
           {"title": w["states"], "head": w["head"], "ws": [300, 420, 620, 0], "rows": c.get("states", []), "tags": [tag("%s: %s" % (r[0], r[1])) for r in c.get("states", [])]},
           {"title": w["accept"], "head": w["accept_head"], "ws": [90, 440, 380, 560, 0], "rows": [[a["id"], a["given"], a["when"], a["then"], ", ".join(w["proves"] if x == "main" else x for x in a["proves"])] for a in c["accept"]], "tags": [tag(a["id"]) for a in c["accept"]]}]
    if c.get("lanes"):
        out.insert(0, {"title": w["else"], "head": w["else_head"], "ws": [90, 420, 820, 0], "rows": [[e["id"], e["when"], e["shows"], e["then"]] for e in c["branches"]], "tags": [tag(e["id"]) for e in c["branches"]]})
    return [t for t in out if t["rows"]]


def feature(d, old):
    """The pages before the use cases: cover, history with changes, overview with rights, states of the object, open questions and the look before the hand-over."""
    import flow_specs
    w, o, roles = d["words"], d.get("object"), d.get("roles")
    table = lambda title, head, ws, rows, **more: dict({"kind": "tables", "title": title, "tables": [{"head": head, "ws": ws, "rows": rows}]}, **more)
    state = d.get("status") or ", ".join(dict.fromkeys(c["status"] for c in d["cases"]))
    holds = w["holds"].format(len(d["cases"]), len(d["screens"]), len(flow_specs.tests(d)))
    cover = {"name": w["cover"], "facts": [[a, str(b or "–")] for a, b in zip(w["cover_facts"], (d.get("version"), state, d.get("date"), d.get("author"), d.get("approved") or w["not_yet"], holds))]}
    past = [table("", w["history_head"], [150, 130, 230, 1000, 0], [[r["version"], r.get("date") or "–", r.get("by") or "–", r["what"], "\n".join(r.get("tests", [])) or "–"] for r in reversed(d.get("history", []))])]
    if old:
        past.append(table("%s %s" % (w["changes"], w["since"].format(old.get("version", "–"))), w["change_head"], [70, 230, 400, 420, 330, 0], [r[:-1] + [r[-1].replace(", ", "\n")] for r in d["changes"]]))
    view = [{"kind": "overview", "title": "", "phases": d["phases"]}]
    if roles:
        cell = lambda v: w["yes"] if v is True else w["no"] if v in (None, False) else v
        view.append(table(w["rights"], [w["case"]] + roles, [520] + [(1256 - 32 * len(roles)) // len(roles)] * (len(roles) - 1) + [0], [["%s %s" % (c["id"], c["name"])] + [cell(c.get("rights", {}).get(r)) for r in roles] for c in d["cases"] if not c.get("shared")]))
    if o:
        names = [s["name"] for s in o["states"]]
        view.append(table(w["object"].format(o["name"]), w["move_head"], [50, 240, 460, 440, 240, 0], [[str(i + 1), m["from"], m["event"], m.get("guard", "–"), m["to"], m.get("case", "–")] for i, m in enumerate(o["moves"])],
                          chart={"states": [{"n": s["name"], "f": bool(s.get("final"))} for s in o["states"]], "moves": [[names.index(m["from"]), names.index(m["to"])] for m in o["moves"]]}))
    if d["open"]:
        view.append(table(w["open"], w["open_head"], [1000, 400, 0], [[q["question"] + (" " + q["answer"] if q.get("answer") else ""), q["who"], ", ".join(q.get("cases", [])) or "–"] for q in d["open"]]))
    if d.get("spec"):
        view.append(table(w["hand"], w["hand_head"], [820, 320, 0], flow_specs.board(d)))
    return [cover, {"name": w["history"], "title": w["history"], "over": w["whole"], "blocks": past}, {"name": w["overview"], "title": d.get("title") or w["overview"], "over": w["whole"], "blocks": view}]


def page_of(d, c):
    """The one page of a use case, from top to bottom: what it is about, the path, the branches, the tables."""
    w, (per, few, _), at = d["words"], grid(d), {}
    for r in c["rules"]:
        for x in r["at"]:
            at.setdefault(x, []).append(r["id"])
    lanes, steps = c.get("lanes"), [] if c.get("lanes") else [m for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p[:-1]]
    key = [["action", w["k_action"], 0, 1]] + ([["ink", w["k_system"], 0 if lanes else 1, 0]] if any(not m.get("tap") for m in (c["moments"][:-1] if lanes else steps)) else [])
    if not lanes:
        key += ([["ink", w["k_alt"], 0, 1]] if any(e["kind"] == "alt" for e in c["branches"]) else []) + ([["bad", w["k_error"], 1, 1]] if any(e["kind"] == "error" for e in c["branches"]) else [])
    out = [{"kind": "about", "goal": c["goal"], "notes": c.get("notes", []), "facts": [[w[k], c[k]] for k in ("actor", "trigger", "before", "result", "fail") if c.get(k)]}]
    whole = c["moments"] if lanes else c["main"]
    broad = lanes and any(x.get("w", 0) > 2 * x.get("h", 1) for x in lanes)              # very wide displays: two moments in a row, or nothing on them can be read
    for i, (a, b) in enumerate([(n, min(n + 2, len(whole))) for n in range(0, len(whole), 2)] if broad else runs(len(whole), 3 if lanes else per)):
        some = [dict(m, no=str(a + k + 1), rules=at.get(str(a + k + 1))) for k, m in enumerate(whole[a:b])]
        if broad and b < len(whole):
            some[-1]["on"] = str(b + 1)
        for k, m in enumerate([] if lanes else some):
            go = [{"id": e["id"], "kind": e["kind"], "tap": e.get("tap")} for e in c["branches"] if e["from"] == a + k + 1] if k or not i else []       # a screen shown twice names its branches once
            if go:
                m["go"] = go
        out.append(dict({"kind": "lanes" if lanes else "path", "name": c["id"], "lanes" if lanes else "steps": lanes or some}, **({"moments": some, "cols": 2 if broad else 3} if lanes else {}), **({} if i else {"title": w["proves"], "key": key})))
    if not lanes and c["branches"]:
        groups, room = [[]], few
        for e in c["branches"]:
            n = len(e["screens"])
            if n > room and groups[-1]:
                groups.append([])
                room = few
            room -= n
            groups[-1].append({"id": e["id"], "kind": e["kind"], "where": w["from"].format(e["from"]), "when": e["when"], "to": e["to"], "back": e["to"].isdigit() and int(e["to"]) <= e["from"], "then": e["then"], "tag": d["tags"].get("%s %s" % (c["id"], e["id"])), "rules": at.get(e["id"]), "steps": [dict(m, no=e["id"] + (".%d" % (k + 1) if n > 1 else "")) for k, m in enumerate(e["screens"])]})
        out += [dict({"kind": "branches", "name": c["id"], "groups": g, "cols": max(few, sum(len(e["steps"]) for e in g))}, **({} if i else {"title": w["else"]})) for i, g in enumerate(groups)]
    found = sheets(d, c)
    if found:
        out.append({"kind": "tables", "tables": found})
    return {"id": c["id"], "name": "%s %s" % (c["id"], c["name"]), "title": c["name"], "over": c.get("phase") or w["shared"], "status": c["status"], "tag": d["tags"].get(c["id"]), "blocks": out}


def ready(d, old=None):
    """The content as figma_flows.js reads it: every page with its number, its place and its texts."""
    d = copy.deepcopy(d)
    w, d["tags"] = d["words"], {}
    if old:
        import flow_specs
        diff = flow_specs.changes(old, d)
        d["changes"] = flow_specs.change_rows(d, diff) or [["–", "–", "–", w["no_change"], "–", "–"]]
        d["tags"] = {x["id"]: x["tag"] for x in diff if x["tag"] != "removed"}
        for x in diff:
            i = x["id"].split(" ")[0]
            if any(c["id"] == i for c in d["cases"]):
                d["tags"].setdefault(i, "changed")
    for k, s in d["screens"].items():
        s["id"], s["tag"] = s.get("id", k), d["tags"].get(s.get("id", k))
    d["phases"] = d.get("phases") or list(dict.fromkeys(c["phase"] for c in d["cases"] if not c.get("shared")))
    sketch = any(s.get("ui") for s in d["screens"].values())
    d["topic"] = "%s · %s" % (d["name"], w["kind"])
    d["stamp"] = " · ".join(str(x) for x in (d.get("version"), d.get("date"), d.get("remark"), w["sketch"] if sketch else None) if x)
    for c in d["cases"]:
        for e in c["branches"]:
            e["then"] = e.get("then") or (w["end"] if e["to"] == "end" else (w["back"] if e["to"].isdigit() else w["go"]).format(e["to"]))
    d["pages"] = [dict(p, no=i) for i, p in enumerate(feature(d, old) + [page_of(d, c) for c in d["cases"]], 1)]
    d["total"], first, small = len(d["pages"]), {p["id"]: p["no"] for p in d["pages"] if p.get("id")}, []
    for c in d["cases"]:
        to = list(dict.fromkeys(c.get("leads", []) + [e["to"] for e in c["branches"] if e["to"] != "end" and not e["to"].isdigit()]))
        count = (w["moments"] if c.get("lanes") else w["count"]).format(len(c["moments"]) if c.get("lanes") else len(set(screens_of(c))), len(c["branches"])) + (" · " + w["criteria"].format(len(c["accept"])) if c["accept"] else "")
        small.append({"id": c["id"], "name": c["name"], "phase": c.get("phase"), "shared": c.get("shared"), "status": c["status"], "tag": d["tags"].get(c["id"]), "count": count, "next": w["next"].format(", ".join(to)) if to else "", "no": first[c["id"]]})
    for p in d["pages"]:
        for b in p.get("blocks", []):
            if b["kind"] == "overview":
                b["cases"] = small
            for e in b.get("groups", []):
                e["no"] = first.get(e["to"])
    d["pages"][0]["list"] = [["", p["name"], p["no"], None] for p in d["pages"][1:3]] + [[x["id"], x["name"], x["no"], x["tag"]] for x in small]
    return d


def parts(d, old=None):
    """The code for Figma, in as few parts as the size of one call allows: the screens, then the pages; the last part links them."""
    d = ready(d, old)
    code = "\n".join(l for l in (HERE / "figma_flows.js").read_text(encoding="utf-8").split("\n") if not l.startswith("//"))
    drawn = [k for k, s in d["screens"].items() if not s.get("node")]
    said = ("page", "kind", "contents", "shared", "facts", "notes", "key", "rule", "else", "nothing", "screens", "new", "changed")
    def make(job):
        keep = set(drawn[slice(*job["screens"])]) if job.get("screens") else set()
        some = dict({k: d[k] for k in ("name", "topic", "goal", "remark", "stamp", "device", "total", "colors", "font") if d.get(k)}, words={k: d["words"][k] for k in said}, **({"watermark": False} if d.get("watermark") is False else {}), pages=d["pages"][slice(*job["pages"])] if job.get("pages") else [],
                    screens={k: {x: y for x, y in s.items() if y is not None and x not in ("exits", "buttons") and (x != "ui" or k in keep)} for k, s in d["screens"].items()})
        return code.replace("/*DECK*/null", json.dumps(some, ensure_ascii=False, separators=(",", ":")), 1).replace("/*JOB*/null", json.dumps(job), 1)
    todo, out, job, last = [("screens", i) for i in range(len(drawn))] + [("pages", i) for i in range(d["total"])], [], {"first": True}, None
    for n, (kind, i) in enumerate(todo, 1):
        end = {"last": True} if n == len(todo) else {}
        new = dict(job, **{kind: [job.get(kind, [i])[0], i + 1]}, **end)
        text = make(new)
        if len(text) > SIZE and last:
            out.append(last)
            new = dict({kind: [i, i + 1]}, **end)
            text = make(new)
        if len(text) > SIZE:
            raise Wrong("%s alone is too large for one call: shorten its texts" % ("a screen" if kind == "screens" else "page %d, %s," % (i + 1, d["pages"][i]["name"])))
        job, last = new, text
    return out + [last]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--since", type=pathlib.Path, help="the file of the version before; without it the copy is taken that the last build kept")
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
            import flow_specs
            old, note = flow_specs.record(a.file, a.since)
            print(note)
            for i, text in enumerate(parts(load(a.file), old), 1):
                (folder / ("%d.js" % i)).write_text(text, encoding="utf-8")
                print("Wrote %s (%d letters)" % (folder / ("%d.js" % i), len(text)))
        return 1 if found else 0
    except (Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
