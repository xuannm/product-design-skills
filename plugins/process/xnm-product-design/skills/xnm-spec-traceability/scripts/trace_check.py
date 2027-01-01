#!/usr/bin/env python3
"""Check the trace between requirements, screens, tests and design changes.

Usage:  python trace_check.py trace.json            (exit code 1 when a gap is found)

The JSON file lists what exists and what points to what:
{
  "requirements": [{"id": "REQ-001", "title": "Save a card"}],
  "screens":      [{"id": "12:34", "name": "Payment", "requirements": ["REQ-001"]}],
  "tests":        [{"id": "TC-01", "requirements": ["REQ-001"], "screens": ["12:34"], "changes": ["CHG-014"]}],
  "changes":      [{"id": "CHG-014", "screens": ["12:34"], "requirements": ["REQ-001"]}]
}
A requirement that names no "targets" needs a screen. One that is met by something else says by what, and needs no screen:
  {"id": "REQ-007", "title": "Tell the user aloud", "targets": [{"kind": "voice", "id": "PROMPT-12"}]}
Kinds: screen, sound, voice, state, email, log, rule, interface, quality. Every target listed is needed: a sound and a screen are two targets.
For kind "screen" the link is the one in "screens"; for the others "id" names the sound, the turn of the dialogue, the state,
the email, the log record, the system rule, the interface, or for a quality (speed, availability) what it applies to.
Business and stakeholder requirements are met by other requirements, not by a screen. They stand in a list of their own:
  "goals": [{"id": "BRQ-01"}, {"id": "StR-001", "serves": ["BRQ-01"]}]
and a requirement says "serves": ["StR-001"], or "duty": "tax law, keeping invoices" when a law or contract asks for it.
A requirement or goal may carry "status" and "priority". One that is Deprecated, or Won't this time, is left out of the gaps and the coverage
and is named under "Left out".
Screens can come from a baseline inventory (the frame IDs and names), changes from a design change log.

What it reports:
  no requirements                  the file lists none, so nothing was traced
  requirement without a screen     it needs a screen and no screen names it
  requirement without its target   it is met by one of the other kinds, and none is named
  unknown target kind              the kind is none of the nine
  goal without a requirement       nothing serves the goal (only when "goals" is there)
  requirement without a goal       it serves no goal and names no duty (only when "goals" is there)
  requirement without a test       no test names the requirement; an empty or missing list of tests means every one
  screen without a requirement     the screen names no requirement: unrequested design, or a missing requirement
  change without a test            no test names the change
  test that checks nothing         the test names no requirement, screen or change
  unknown reference                something points to an ID that is not in the file (IDs are compared exactly)
  points to a dropped requirement  a screen or a test still names a requirement that is Deprecated
  duplicate ID                     the same ID is used twice in one list
A check that could not run is listed under "Not checked", with the reason.
The script checks that links exist. It cannot tell whether a screen really satisfies its requirement, or whether a
test really tests it: that is for a person to judge.
Only the Python standard library is used.
"""
import json
import sys

KINDS = ("screen", "sound", "voice", "state", "email", "log", "rule", "interface", "quality")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    reqs, screens = data.get("requirements") or [], data.get("screens") or []
    tests, changes = data.get("tests") or [], data.get("changes") or []
    goals = data.get("goals") or []
    found, unchecked = [], []
    if data.get("screens") is None:
        unchecked.append("requirements against screens: the file has no list of screens")
    if data.get("tests") is None:
        unchecked.append("what the tests cover: the file has no list of tests; every requirement and change is reported as untested")
    if data.get("changes") is None:
        unchecked.append("design changes against tests: the file has no list of changes")
    if data.get("goals") is None and any(r.get("serves") for r in reqs):
        unchecked.append("requirements against goals: requirements name what they serve, but the file has no list of goals")
    add = lambda kind, where, text: found.append((kind, where, text))
    for label, items in (("requirements", reqs), ("screens", screens), ("tests", tests), ("changes", changes), ("goals", goals)):
        seen = set()
        for x in items:
            if x["id"] in seen:
                add("duplicate ID", x["id"], "Used more than once in %s." % label)
            seen.add(x["id"])
    def left_out(x):
        status, priority = (str(x.get(k) or "").strip().lower().replace("\u2019", "'") for k in ("status", "priority"))
        return "Deprecated" if status.startswith("deprecated") else "Won't this time" if priority.startswith(("won't", "wont", "will not")) else ""
    aside = [(x, left_out(x)) for x in goals + reqs if left_out(x)]
    dropped = {x["id"] for x in reqs if left_out(x) == "Deprecated"}
    req_ids, screen_ids, change_ids = {r["id"] for r in reqs}, {s["id"] for s in screens}, {c["id"] for c in changes}
    name = lambda s: "%s (%s)" % (s.get("name", ""), s["id"]) if s.get("name") else s["id"]
    known = {"requirements": req_ids, "screens": screen_ids, "changes": change_ids}
    for kind_items, who in ((screens, name), (tests, lambda t: t["id"]), (changes, lambda c: c["id"])):
        for x in kind_items:
            for field, ids in known.items():
                for ref in x.get(field, []) or []:
                    if ref not in ids:
                        add("unknown reference", who(x), "Points to '%s', which is not in the list of %s." % (ref, field))
    with_screen = {r for s in screens for r in s.get("requirements", []) or [] if r in req_ids}
    for items, who in ((screens, name), (tests, lambda t: t["id"])):
        for x in items:
            for ref in x.get("requirements", []) or []:
                if ref in dropped:
                    add("points to a dropped requirement", who(x), "Still names %s, which is Deprecated." % ref)
    if not reqs:
        add("no requirements", "requirements", "The file lists no requirement: nothing was traced.")
    elif all(left_out(r) for r in reqs):
        add("no requirements", "requirements", "Every requirement in the file is left out: nothing was traced.")
    reqs = [r for r in reqs if not left_out(r)]
    if data.get("goals") is not None:
        goal_ids, served = {g["id"] for g in goals}, set()
        for x in goals + reqs:
            serves = x.get("serves") or []
            if isinstance(serves, str):
                serves = [serves]
            for ref in serves:
                if ref not in goal_ids or ref == x["id"]:
                    add("unknown reference", x["id"], "Serves '%s', which is not another entry in the list of goals." % ref)
                elif not left_out(x):
                    served.add(ref)
        for g in goals:
            if g["id"] not in served and not left_out(g):
                add("goal without a requirement", g["id"], "%s: nothing serves it." % (g.get("title") or "No title"))
        for r in reqs:
            if not r.get("serves") and not str(r.get("duty") or "").strip():
                add("requirement without a goal", r["id"], "%s: it serves no goal and names no duty: its reason is missing, or it is not needed." % (r.get("title") or "No title"))
    has_target = set()
    for r in reqs:
        targets = r.get("targets") or [{"kind": "screen"}]
        met = True
        for t in targets:
            kind = str(t.get("kind", "")).strip().lower()
            if kind not in KINDS:
                met = False
                add("unknown target kind", r["id"], "'%s' is not one of: %s." % (t.get("kind", ""), ", ".join(KINDS)))
            elif kind == "screen":
                if r["id"] not in with_screen:
                    met = False
                    if data.get("screens") is not None:
                        add("requirement without a screen", r["id"], "%s: no screen names it." % (r.get("title") or "No title"))
            elif not str(t.get("id") or "").strip():
                met = False
                add("requirement without its target", r["id"], "%s: its target is of kind %s, and none is named." % (r.get("title") or "No title", kind))
        if met:
            has_target.add(r["id"])
    with_test = {r for t in tests for r in t.get("requirements", []) or [] if r in req_ids}
    for r in reqs:
        if r["id"] not in with_test:
            add("requirement without a test", r["id"], "%s: no test names it." % (r.get("title") or "No title"))
    for s in screens:
        if not [r for r in s.get("requirements", []) or [] if r in req_ids]:
            add("screen without a requirement", name(s), "It names no known requirement: unrequested design, or a requirement nobody wrote.")
    tested_changes = {c for t in tests for c in t.get("changes", []) or []}
    for c in changes:
        if c["id"] not in tested_changes:
            add("change without a test", c["id"], "No test names this change.")
    for t in tests:
        if not any(t.get(f) for f in ("requirements", "screens", "changes")):
            add("test that checks nothing", t["id"], "It names no requirement, screen or change.")
    covered = len([r for r in reqs if r["id"] in has_target & with_test])
    what = "a screen or other target" if any(r.get("targets") for r in reqs) else "a screen"
    print("# Trace check\n")
    print("%d requirements, %d screens, %d tests, %d changes: %d gaps. %d of %d requirements have %s and a test.\n"
          % (len(reqs), len(screens), len(tests), len(changes), len(found), covered, len(reqs), what))
    if found:
        print("| # | Kind | Where | Finding |\n|---|---|---|---|")
        for n, (kind, where, text) in enumerate(found, 1):
            print("| %d | %s | %s | %s |" % (n, kind, where, text))
    if aside:
        print("\n## Left out\n")
        for x, why in aside:
            print("- %s: %s" % (x["id"], why))
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if found else 0


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    try:
        sys.exit(main())
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
    except (KeyError, TypeError, AttributeError) as why:
        print("The file does not have the expected form: %r" % why)
        sys.exit(2)
