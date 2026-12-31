#!/usr/bin/env python3
"""Walk a process through every way it can go and say where it goes wrong.

Usage:  python process_check.py process.json        the same file that swimlane.py draws; swimlane.py calls this by itself

Finds:  stuck      a join waits for a line that cannot come any more
        twice      a step can run twice at the same time for one case, since two lines that are both alive meet without a join
        no way out a loop that nothing leaves
        cut off    the process ends while another line is still at work
        never      a step that no way leads to
        dead end   a step that is no end and that no line leaves

Reading of the file: a step with several lines in runs for each of them; one with several lines out starts them all. A decision and
an event-based gateway take one line, an inclusive gateway one or more. A fork starts all lines, a join and a parallel gateway wait for all.
"end" without "event", and "terminate", stop everything; an end with another "event" ends only its own line.
Each organisation is walked for itself. Messages are taken to arrive, and any outcome to be possible after any other: a
finding that facts outside the file rule out is no error, but the facts belong into the model.

Exit: 0 nothing found, 1 something found, 2 the file cannot be read or has too many ways to walk them all.
"""
import itertools
import json
import sys
from collections import deque

LIMIT = 40000                                         # situations looked at for each organisation


def graph(spec):
    """Nodes by id, the lines of the flow [from, to, label, event on the edge], and who is reached by a message."""
    nodes = {n["id"]: n for n in spec["nodes"]}
    lines = [(e["from"], e["to"], e.get("label", ""), e.get("attached")) for e in spec["edges"] if not e.get("message")]
    told = {e["to"] for e in spec["edges"] if e.get("message")}
    for i, n in nodes.items():                        # a data object beside the flow carries no work
        if n.get("object"):
            ins, outs = [l for l in lines if l[1] == i], [l for l in lines if l[0] == i]
            if all(any(m[0] == l[0] and m[1] != i for m in lines) for l in ins) and all(any(m[1] == l[1] and m[0] != i for m in lines) for l in outs):
                lines = [l for l in lines if i not in l[:2]]
    linked = {i for l in lines for i in l[:2]}
    return {i: n for i, n in nodes.items() if not n.get("object") or i in linked}, lines, told


def walk(nodes, lines, told, outside):
    """Findings [kind, text] for one organisation. A situation is the set of lines on which work is waiting to go on."""
    found, kind = [], {i: n.get("type", "action") for i, n in nodes.items()}
    name = lambda i: "'%s'" % nodes[i]["label"] if nodes[i].get("label") else "%s %s" % (nodes[i].get("gate", "") + " gateway" if kind[i] == "gateway" else kind[i], i)
    names = lambda ids: ", ".join(name(i) for i in nodes if i in ids)
    into, out = {i: [] for i in nodes}, {i: [] for i in nodes}
    for k, l in enumerate(lines):
        out[l[0]].append(k)
        into[l[1]].append(k)
    undo = [k for k, l in enumerate(lines) if l[3] and l[3]["event"] == "compensation"]      # runs only later, when something is taken back
    waits = {i for i in nodes if kind[i] == "join" or (kind[i] == "gateway" and nodes[i]["gate"] == "parallel")}
    some = {i for i in nodes if kind[i] == "gateway" and nodes[i]["gate"] == "inclusive"}
    stops = {i for i in nodes if kind[i] == "end" and nodes[i].get("event", "terminate") == "terminate"}

    for i in nodes:
        if kind[i] != "end" and not out[i] and not outside and not (into[i] and all(k in undo for k in into[i])):
            found.append(("dead end", "no line leaves %s, and it is no end" % name(i)))
    begin = [i for i in nodes if kind[i] == "start"]
    if not outside and not begin:
        found.append(("never", "the process has no start"))
    for i in nodes:
        if kind[i] != "start" and not into[i] and (i in told or not begin):
            begin.append(i)
            if not outside and i in told:
                found.append(("never", "only a message leads to %s: no line of our own process goes there, so nothing waits for the message" % name(i)))
    near, todo = set(begin) | {lines[k][1] for k in undo}, deque(begin + [lines[k][1] for k in undo])
    while todo:
        for k in out[todo.popleft()]:
            if lines[k][1] not in near:
                near.add(lines[k][1])
                todo.append(lines[k][1])
    if set(nodes) - near:
        found.append(("never", "no way leads to %s" % names(set(nodes) - near)))

    def ahead(k, gate):
        """The lines that work on line k can still come to without passing the gate."""
        seen, todo = {k}, [k]
        while todo:
            to = lines[todo.pop()][1]
            for m in out[to] if to != gate else ():
                if m not in seen:
                    seen.add(m)
                    todo.append(m)
        return seen
    reach = {(k, g): ahead(k, g) for g in some if len(into[g]) > 1 for k in range(len(lines))}

    def leave(i):
        """The sets of lines on which work goes on after i, each with the choice that was made."""
        flow = [k for k in out[i] if not lines[k][3]]
        said = lambda k: lines[k][2] or name(lines[k][1])
        if kind[i] == "decision" or (kind[i] == "gateway" and nodes[i]["gate"] == "event"):
            return [((k,), "%s: %s" % (name(i), said(k)) if len(flow) > 1 else "") for k in flow] or [((), "")]
        if i in some and len(flow) > 1:
            return [(ks, "%s: %s" % (name(i), " and ".join(map(said, ks)))) for n in range(1, len(flow) + 1) for ks in itertools.combinations(flow, n)]
        ways = [(tuple(flow), "")]
        for k in out[i]:
            if lines[k][3] and k not in undo:
                add = lines[k][3].get("goes_on")
                ways += [(ks + (k,), (said_ + "; " if said_ else "") + "%s: %s" % (name(i), lines[k][2])) for ks, said_ in list(ways) if ks == tuple(flow) or add] if add else [((k,), "%s: %s" % (name(i), lines[k][2]))]
        return ways

    def fires(state, i):
        """The lines that i takes its work from, one set for each way it can run now."""
        here = [k for k in into[i] if k in state]
        if i in waits:
            return [here] if here and len(here) == len(into[i]) else []
        if i in some and len(into[i]) > 1:
            empty = [k for k in into[i] if k not in state]
            late = here and any(f in reach[k, i] and not any(h in reach[k, i] for h in here) for f in empty for k in state if k not in into[i])
            return [here] if here and not late else []
        return [[k] for k in here]

    ran, twice, stuck, cut = set(begin), {}, {}, {}
    seen, back, after, done, queue, whole = {}, {}, {}, set(), deque(), True

    def meet(new, before, choice):
        """Take note of a new situation."""
        if new not in seen:
            seen[new] = (before, choice)
            queue.append(new)
        if before is not None:
            back.setdefault(new, set()).add(before)
            after.setdefault(before, set()).add(new)

    def told_by(state, last=""):
        """The choices that led to a situation."""
        said = [last] if last else []
        while state is not None:
            state, choice = seen[state]
            if choice:
                said.append(choice)
        return " (when %s)" % "; ".join(reversed(said)) if said else ""

    def go(state, i, taken):
        for ks, choice in leave(i):
            rest = state - set(taken)
            for k in ks:
                to = lines[k][1]
                both = [m for m in ([k] if to in waits or (to in some and len(into[to]) > 1) else into[to]) if m in rest or (m != k and m in ks)]
                if both and kind[to] != "end" and to not in twice:
                    twice[to] = "%s can run twice for one case: lines from %s are alive at the same time and meet without a join%s" % (
                        name(to), " and ".join(sorted({name(lines[m][0]) for m in both + [k]})), told_by(state if state in seen else None, choice))
                    if both == [k]:
                        twice[to] = "%s gets the line from %s twice for one case%s" % (name(to), name(lines[k][0]), told_by(state if state in seen else None, choice))
            new = set(rest | set(ks))
            for to in {lines[k][1] for k in ks}:      # go on as if it ran once: what follows from the first fault is not a second one
                if to not in waits and to not in some and kind[to] != "end":
                    alive = [k for k in into[to] if k in new]
                    new -= set(alive[1:])
            yield frozenset(new), choice

    empty = frozenset()
    for i in begin:
        for new, choice in go(empty, i, []):
            meet(new, None, choice)
    for k in undo:
        meet(frozenset([k]), None, "")
    while queue:
        if len(seen) > LIMIT:
            whole = False
            break
        state = queue.popleft()
        moved = False
        for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
            for taken in fires(state, i):
                moved = True
                ran.add(i)
                if i in stops:
                    rest = state - set(taken)
                    if rest and i not in cut:
                        cut[i] = "%s ends everything while work is still under way before %s%s" % (name(i), names({lines[k][1] for k in rest}), told_by(state))
                    meet(empty, state, "")
                else:
                    for new, choice in go(state, i, taken):
                        meet(new, state, choice)
        if not state:
            done.add(state)
        elif not moved:
            done.add(state)                           # reported here, so it does not count as a loop as well
            for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
                if i not in stuck:
                    come, gone = [lines[k][0] for k in into[i] if k in state], [lines[k][0] for k in into[i] if k not in state]
                    stuck[i] = "%s waits for ever: the line from %s has come, the one from %s cannot come any more%s" % (name(i), " and ".join(map(name, come)), " and ".join(map(name, gone)), told_by(state))
    found += [("twice", t) for t in twice.values()] + [("stuck", t) for t in stuck.values()]
    for i, t in cut.items():
        found.append(("cut off", t + (". This may only follow from the step that runs twice: repair that and look again" if twice else ". Join the lines first, or give the end \"event\": \"none\" if the others go on" if "event" not in nodes[i] else ". Say in the model that this is meant")))
    if whole:
        ends, todo = set(done), list(done)            # from where an end can be reached
        while todo:
            for s in back.get(todo.pop(), ()):
                if s not in ends:
                    ends.add(s)
                    todo.append(s)
        lost = [s for s in seen if s not in ends]
        while lost:                                   # follow one to the loop that it stays in
            here, todo = {lost[0]}, [lost[0]]
            while todo:
                for s in after.get(todo.pop(), ()):
                    if s not in here:
                        here.add(s)
                        todo.append(s)
            loop = {lines[k][1] for s in here for k in s} - {i for i in waits if i in stuck}
            found.append(("no way out", "once there, nothing leaves the loop of %s%s" % (names(loop), told_by(lost[0]))))
            lost = [s for s in lost if s not in here and not (after.get(s, set()) & here) and not {lines[k][1] for k in s} & loop]
        idle = near - ran
        if idle:
            found.append(("never", "%s cannot run in any case%s" % (names(idle), ": it follows from what is said above" if stuck else "")))
    return found, whole


def check(spec):
    """All findings for a file that swimlane.prepare has read, and whether every way was walked."""
    nodes, lines, told = graph(spec)
    apart = spec.get("outside", [])
    found, whole = [], True
    for pool in [None] + list(apart):
        part = {i: n for i, n in nodes.items() if (n["lane"] == pool if pool else n["lane"] not in apart)}
        if part:
            f, w = walk(part, [l for l in lines if l[0] in part and l[1] in part], told, pool is not None)
            found += f
            whole = whole and w
    return found, whole


def report(spec):
    """The lines to print."""
    found, whole = check(spec)
    out = ["flow: %s: %s" % f for f in found]
    if not whole:
        out.append("flow: not all ways were walked, there are too many; split the process and check the parts")
    return out or ["flow: every way was walked: nothing stuck, doubled, endless, cut off or never reached"]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    from swimlane import prepare
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            process = json.load(fh)
        ids = [n["id"] for n in process["nodes"]]
        wrong = [i for e in process["edges"] for i in (e["from"], e["to"]) if i not in ids] + [i for i in ids if ids.count(i) > 1]
        if wrong:
            raise ValueError("a line names a node that does not exist, or two nodes share a name: %s" % ", ".join(sorted(set(wrong))))
        process = prepare(process)
        result = report(process)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("cannot read the process: %r" % error)
        sys.exit(2)
    except SystemExit as error:
        print(error)
        sys.exit(2)
    print("\n".join(result))
    sys.exit(2 if "not all ways" in result[-1] else 0 if "every way was walked" in result[0] else 1)
