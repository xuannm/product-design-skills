#!/usr/bin/env python3
"""Check a state machine for gaps, from the same JSON file that state_diagram.py draws.

Usage:  python flow_check.py machine.json            (exit code 1 when a problem of level "error" is found)

It reads "states", "initial" and "transitions". A transition label is read as  event [guard]  : the text before the bracket
is the event, the text inside is the guard. Optional fields make the check stricter:

  "events": ["connection lost", "session times out"]     events every state must answer; a state answers an event by a
                                                          transition for it, or by naming it in  "ignores": [...]
  on a state:   "waits": true          the state waits for a person: it needs a transition for a timeout or no response
                "ignores": ["..."]     events that are deliberately ignored in this state
                "not_possible": ["..."]  events that cannot happen in this state
  on a transition:  "feedback": "chime + banner"         what tells the user that the state changed
                    "timeout": true                      the transition fires when time runs out or nobody responds; this is
                                                         the reliable way to mark it. Without it the label is read: words such
                                                         as "times out" or "does not respond", or "after <number>" followed by
                                                         a unit of time, in the event or in the guard
  at the top:   "require_feedback": true                 every change of state must name its feedback

What it reports:
  error    a state that cannot be reached; a state with no way out that is not final; a state from which no final state
           can be reached; a failure state with no way back; two transitions for one event that can both apply;
           a transition without an event; a waiting state with no timeout; a silent change where feedback is required
  review   guards on one event that must be checked to exclude each other and to cover every case; a required event that
           a state neither answers nor ignores nor calls not possible
After the findings it prints ONE state-by-event table: states as rows, events as columns, each cell the next state,
"ignored", "not possible" or "?". Final states are named below it. The summary gives the number of "?" cells. A transition from a state to itself does not end a wait.
Last, it lists every transition that it took for a timeout because of its wording, so that a wrong reading can be seen.
A check that could not run is listed under "Not checked", with the reason.
The script checks structure. Whether a guard is right, or a missing transition matters, is for people to decide.
Only the Python standard library is used.
"""
import json
import re
import sys

# Words that mark a timeout, and "after <number> <time unit>". A number with no unit of time ("after 2 taps") is not a timeout.
TIMEOUT = re.compile(r"time\s?out|times out|timed out|no response|does not respond|no answer|no reply|expires?\b|expired|"
                     r"after\s+\d+(?:[.,]\d+)?\s*(?:ms|milliseconds?|s|secs?|seconds?|mins?|minutes?|h|hrs?|hours?|days?)\b", re.I)


def is_timeout(t):
    """A transition marks a timeout by "timeout": true (reliable) or by its event or guard text (a reading of words)."""
    return t.get("timeout") is True or bool(TIMEOUT.search(t.get("label", "") or ""))


def parse(label):
    m = re.match(r"\s*(.*?)\s*(?:\[(.*)\])?\s*$", label or "")
    return (m.group(1) or "").strip().lower(), (m.group(2) or "").strip().lower()


def reach(start, edges):
    seen, todo = set(), [start]
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        todo.extend(edges.get(s, ()))
    return seen


def check(spec):
    out = []

    def add(level, kind, where, text):
        out.append({"level": level, "kind": kind, "where": where, "text": text})
    states = {s["id"]: s for s in spec["states"]}
    name = lambda i: states[i].get("name", i) if i in states else i
    trans = spec.get("transitions", [])
    initial = spec.get("initial") or spec["states"][0]["id"]
    for t in trans:
        for end in ("from", "to"):
            if t[end] not in states:
                sys.exit("transition %s -> %s names a state that does not exist" % (t["from"], t["to"]))
    fwd, back = {}, {}
    for t in trans:
        fwd.setdefault(t["from"], set()).add(t["to"])
        back.setdefault(t["to"], set()).add(t["from"])
    finals = {i for i, s in states.items() if s.get("final")}
    reached = reach(initial, fwd)
    for i in states:
        if i not in reached:
            add("error", "unreachable", name(i), "No path from the initial state '%s' leads here." % name(initial))
    for i, s in states.items():
        leaving = [t for t in trans if t["from"] == i and t["to"] != i]
        if not leaving and not s.get("final"):
            add("error", "no way out", name(i), "No transition leaves this state and it is not marked final.")
    if finals:
        can_end = set()
        for f in finals:
            can_end |= reach(f, back)
        for i in states:
            if i in reached and i not in can_end and any(t["from"] == i and t["to"] != i for t in trans):
                add("error", "never ends", name(i), "No final state can be reached from here: the object can circle for ever.")
    normal = {i for i, s in states.items() if not s.get("exception")}
    for i, s in states.items():
        if s.get("exception") and not s.get("final") and not (reach(i, fwd) - {i}) & normal:
            add("error", "failure with no way back", name(i),
                "From this failure state no normal state can be reached and it is not a named end: the user is stuck.")
    by_state = {}
    for t in trans:
        event, guard = parse(t.get("label", ""))
        if not event:
            add("error", "no event", "%s → %s" % (name(t["from"]), name(t["to"])), "The transition has no event: nothing says what causes it.")
            continue
        by_state.setdefault(t["from"], {}).setdefault(event, []).append((guard, t["to"]))
    for i, events in by_state.items():
        for event, options in events.items():
            if len(options) < 2:
                continue
            guards = [g for g, _ in options]
            targets = ", ".join(sorted({name(to) for _, to in options}))
            if "" in guards or len(set(guards)) < len(guards):
                add("error", "conflict", name(i), "Event '%s' has %d transitions that can apply at once (to %s): give each a guard that excludes the others."
                    % (event, len(options), targets))
            else:
                add("review", "guards", name(i), "Event '%s' is split by guards [%s]: check that they exclude each other and cover every case."
                    % (event, "] [".join(guards)))
    all_events = sorted({e for ev in by_state.values() for e in ev})
    required = [e.lower() for e in spec.get("events", [])]
    for i, s in states.items():
        if s.get("final") or i not in reached:
            continue
        handled = set(by_state.get(i, {}))
        ignored = {e.lower() for e in s.get("ignores", [])}
        never = {e.lower() for e in s.get("not_possible", [])}
        for e in required:
            if e not in handled and e not in ignored and e not in never:
                add("review", "event not handled", name(i), "Required event '%s' has no transition here and is not listed as ignored." % e)
        for e in sorted(never & (handled | ignored)):
            add("review", "said twice", name(i), "Event '%s' is called not possible here, and is also answered or ignored." % e)
        if s.get("waits") and not any(is_timeout(t) for t in trans if t["from"] == i and t["to"] != i):
            add("error", "waits for ever", name(i), "The state waits for a person and has no transition for a timeout or no response.")
    if spec.get("require_feedback"):
        for t in trans:
            if t["from"] != t["to"] and not str(t.get("feedback", "")).strip():
                add("error", "silent change", "%s → %s" % (name(t["from"]), name(t["to"])),
                    "The state changes on '%s' and nothing is specified to tell the user." % parse(t.get("label", ""))[0])
    # one state-by-event table: every state that is not final, against every event that occurs or is required
    columns = sorted(set(all_events) | set(required))
    rows, unknown = [], 0
    for i, s in states.items():
        if s.get("final"):
            continue
        ignored = {e.lower() for e in s.get("ignores", [])}
        never = {e.lower() for e in s.get("not_possible", [])}
        cells = []
        for e in columns:
            targets = sorted({name(to) for _, to in by_state.get(i, {}).get(e, [])})
            cells.append(" / ".join(targets) if targets else "ignored" if e in ignored else "not possible" if e in never else "?")
        unknown += cells.count("?")
        rows.append((name(i), cells))
    worded = ["%s → %s: %s" % (name(t["from"]), name(t["to"]), t.get("label", "")) for t in trans
              if t.get("timeout") is not True and TIMEOUT.search(t.get("label", "") or "")]
    return out, (columns, rows, unknown, worded)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    found, (columns, rows, unknown, worded) = check(spec)
    errors = [f for f in found if f["level"] == "error"]
    unchecked = []
    if not any(s.get("final") for s in spec["states"]):
        unchecked.append("never ends: no state is marked \"final\": true")
    if not any(s.get("exception") for s in spec["states"]):
        unchecked.append("failure with no way back: no state is marked \"exception\": true")
    if not any(s.get("waits") for s in spec["states"]):
        unchecked.append("waits for ever: no state is marked \"waits\": true")
    if not spec.get("events"):
        unchecked.append("event not handled: no \"events\" list says which events every state must answer")
    if not spec.get("require_feedback"):
        unchecked.append("silent change: \"require_feedback\" is not set")
    print("# Flow check: %s\n" % spec.get("title", sys.argv[1]))
    print("%d states, %d transitions: %d errors, %d points to review, %d undecided cells in the state-by-event table.\n"
          % (len(spec["states"]), len(spec.get("transitions", [])), len(errors), len(found) - len(errors), unknown))
    if found:
        print("| # | Level | Kind | Where | Finding |\n|---|---|---|---|---|")
        for n, f in enumerate(sorted(found, key=lambda f: f["level"] != "error"), 1):
            print("| %d | %s | %s | %s | %s |" % (n, f["level"], f["kind"], f["where"], f["text"]))
    if columns and rows:
        print("\n## State-by-event table\n")
        print("Each `?` is a case nobody has decided: fill it as a next state, ignored (\"ignores\") or not possible (\"not_possible\"). Final states are left out.\n")
        print("| State | %s |\n|---|%s" % (" | ".join(columns), "---|" * len(columns)))
        for state, cells in rows:
            print("| %s | %s |" % (state, " | ".join(cells)))
        ends = [s.get("name", s["id"]) for s in spec["states"] if s.get("final")]
        if ends:
            print("\nFinal states, not in the table: %s. Ask of each event what happens when it comes then." % ", ".join(ends))
    if worded:
        print("\n## Read as a timeout from the wording\n")
        print("These transitions were taken for timeouts because of their words. Check each; mark the real ones with \"timeout\": true.\n")
        for line in worded:
            print("- " + line)
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    return 1 if errors else 0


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
