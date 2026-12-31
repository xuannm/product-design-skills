#!/usr/bin/env python3
"""Walk a process through every way it can go and say where it goes wrong. A check of the flow logic, not a validation of BPMN.

Usage:  python process_check.py process.json        the same file that swimlane.py draws; swimlane.py calls this by itself

Three kinds of lines are printed, and they answer different questions:
  flow:   can the steps be gone through?   stuck, twice, no way out, cut off, never, dead end; between organisations: message
  bpmn:   is the notation used as BPMN 2.0.2 allows?   must (the standard), style (common practice). Only for a file in BPMN
  ask:    what the file does not say and somebody has to decide

flow, in detail
        stuck      a join waits for a line that cannot come any more
        twice      a step can run twice at the same time for one case, since two lines that are both alive meet without a join
        no way out a loop that nothing leaves
        cut off    the process ends while another line is still at work
        never      a step that no way leads to
        dead end   a step that is no end and that no line leaves
        message    somebody waits for a message that cannot come any more, also when two wait for each other

How the file is read: a step with several lines in runs for each of them; one with several lines out starts them all. A decision and
an event-based gateway take one line, an inclusive gateway one or more. A fork starts all lines, a join and a parallel gateway wait for all.
"end" without "event" stops everything in an activity diagram (it is drawn that way); in a file in BPMN it ends its own line only, and
"terminate" stops everything in its organisation. A file is in BPMN when it says "notation": "bpmn" or uses events, gateways, "outside",
"task" or "many".
First each organisation is walked for itself, with messages taken to arrive. When that is clean, all are walked together: a message
waits until it is read, a message start begins the next instance when the one before is over, a deadline can always pass.

What it does not see, so no result of it may be called "valid BPMN" or "the process is right"
  - conditions and data: any outcome is possible after any other. A finding that facts outside the file rule out is no error, but the
    facts belong into the model
  - time, and how likely something is; messages that get lost; the same message sent again before the first is read
  - several cases at once, and which case a message belongs to: it only asks for the key
  - a step done once for each item counts as one step: what happens to the items is a question for people
  - signals are taken to arrive; a message into an ordinary step informs it and does not hold it up
  - sub-processes, transactions, event sub-processes, link events, complex gateways: not in this file format

Exit: 0 no fault of the flow and nothing against the standard, 1 something found, 2 the file cannot be read or has too many ways to walk them all.
Lines with "style" and "ask" do not change the exit code.
"""
import itertools
import json
import sys
from collections import deque

LIMIT = 40000                                         # situations looked at for each organisation


THROWN = ("message", "signal", "escalation", "compensation", "none")        # what may be sent on the way
CAUGHT = ("message", "timer", "signal", "condition")                         # what may be awaited on the way
TASKS = ("user", "service", "rule", "send", "receive", "manual", "script", "call", "sub")


def is_bpmn(spec):
    return spec.get("notation") == "bpmn" or bool(spec.get("outside")) or any(
        n.get("type") in ("event", "gateway") or any(k in n for k in ("event", "task", "many")) for n in spec["nodes"]) or any("attached" in e for e in spec["edges"])


def graph(spec):
    """Nodes by id, the lines of the flow [from, to, label, event on the edge], and the messages [from, to, label, event on the edge]."""
    nodes = {n["id"]: n for n in spec["nodes"]}
    lines = [(e["from"], e["to"], e.get("label", ""), e.get("attached")) for e in spec["edges"] if not e.get("message")]
    mail = [(e["from"], e["to"], e.get("label", ""), e.get("into")) for e in spec["edges"] if e.get("message")]
    for i, n in nodes.items():                        # a data object beside the flow carries no work
        if n.get("object"):
            ins, outs = [l for l in lines if l[1] == i], [l for l in lines if l[0] == i]
            if all(any(m[0] == l[0] and m[1] != i for m in lines) for l in ins) and all(any(m[1] == l[1] and m[0] != i for m in lines) for l in outs):
                lines = [l for l in lines if i not in l[:2]]
    linked = {i for l in lines for i in l[:2]}
    return {i: n for i, n in nodes.items() if not n.get("object") or i in linked}, lines, mail


class Net:
    """What each node does with the work on its lines. A situation is the set of lines on which work is waiting to go on; with
    "mail" also the messages on the way, as negative numbers."""

    def __init__(self, nodes, lines, pool, bpmn, mail=()):
        self.nodes, self.lines, self.pool, self.mail = nodes, lines, pool, mail
        self.kind = kind = {i: n.get("type", "action") for i, n in nodes.items()}
        self.into, self.out = {i: [] for i in nodes}, {i: [] for i in nodes}
        for k, l in enumerate(lines):
            self.out[l[0]].append(k)
            self.into[l[1]].append(k)
        self.undo = [k for k, l in enumerate(lines) if l[3] and l[3]["event"] == "compensation"]      # runs only later, when something is taken back
        self.waits = {i for i in nodes if kind[i] == "join" or (kind[i] == "gateway" and nodes[i]["gate"] == "parallel")}
        self.some = {i for i in nodes if kind[i] == "gateway" and nodes[i]["gate"] == "inclusive"}
        plain = "none" if bpmn else "terminate"
        self.stops = {i for i in nodes if kind[i] == "end" and nodes[i].get("event", plain) == "terminate"}
        self.reach = {(k, g): self.ahead(k, g) for g in self.some if len(self.into[g]) > 1 for k in range(len(lines))}
        # messages that count: into an event that waits, a step that receives, a start, a step that begins by it, an event on the edge
        self.starts = {i for i in nodes if not self.into[i] and any(m[1] == i and m[3] is None for m in mail)}
        self.awaits = {i for i in nodes if i not in self.starts and awaits(nodes[i]) and any(m[1] == i and m[3] is None for m in mail)}
        self.posted = {i: [-1 - k for k, m in enumerate(mail) if m[0] == i and (m[3] or m[1] in self.starts | self.awaits)] for i in nodes}
        self.box = {i: [-1 - k for k, m in enumerate(mail) if m[1] == i and m[3] is None] for i in nodes}
        self.edge_box = {}
        for k, m in enumerate(mail):
            if m[3]:
                self.edge_box.setdefault(m[3], []).append(-1 - k)

    def name(self, i):
        n, kind = self.nodes[i], self.kind[i]
        return "'%s'" % n["label"] if n.get("label") else "%s %s" % (n.get("gate", "") + " gateway" if kind == "gateway" else kind, i)

    def names(self, ids):
        return ", ".join(self.name(i) for i in self.nodes if i in ids)

    def ahead(self, k, gate):
        """The lines that work on line k can still come to without passing the gate."""
        seen, todo = {k}, [k]
        while todo:
            to = self.lines[todo.pop()][1]
            for m in self.out[to] if to != gate else ():
                if m not in seen:
                    seen.add(m)
                    todo.append(m)
        return seen

    def leave(self, i, state=frozenset()):
        """The lines and messages on which work goes on after i, one tuple for each way, each with the choice that was made."""
        lines, name = self.lines, self.name
        flow = [k for k in self.out[i] if not lines[k][3]]
        said = lambda k: lines[k][2] or name(lines[k][1])
        if self.kind[i] == "decision" or (self.kind[i] == "gateway" and self.nodes[i]["gate"] == "event"):
            if self.kind[i] == "gateway":             # what is awaited has to be there: only then is the way taken
                flow = [k for k in flow if lines[k][1] not in self.awaits or any(m in state for m in self.box[lines[k][1]])]
                return [((k,), "%s: %s" % (name(i), said(k)) if len(self.out[i]) > 1 else "") for k in flow] or ([((), "")] if not self.out[i] else [])
            return [((k,), "%s: %s" % (name(i), said(k)) if len(flow) > 1 else "") for k in flow] or [((), "")]
        if i in self.some and len(flow) > 1:
            return [(ks, "%s: %s" % (name(i), " and ".join(map(said, ks)))) for n in range(1, len(flow) + 1) for ks in itertools.combinations(flow, n)]
        post = tuple(self.posted[i])
        ways = [(tuple(flow) + post, "")]
        for k in self.out[i]:
            event = lines[k][3]
            if event and k not in self.undo:
                come = [m for m in self.edge_box.get(event["id"], ())]
                if come and not any(m in state for m in come):
                    continue                          # it can only come by a message that is not there
                label = "%s: %s" % (name(i), lines[k][2])
                if event.get("goes_on"):
                    ways += [(ks + (k,), (choice + "; " if choice else "") + label) for ks, choice in list(ways) if ks[:len(flow)] == tuple(flow)]
                else:                                 # interrupted, before or after its message went out
                    ways += [((k,), label)] + ([((k,) + post, label)] if post else [])
        return ways

    def fires(self, state, i):
        """What i takes its work from, one set for each way it can run now."""
        into = self.into[i]
        here = [k for k in into if k in state]
        if i in self.waits:
            return [here] if here and len(here) == len(into) else []
        if i in self.some and len(into) > 1:
            empty = [k for k in into if k not in state]
            late = here and any(f in self.reach[k, i] and not any(h in self.reach[k, i] for h in here) for f in empty for k in state if k >= 0 and k not in into)
            return [here] if here and not late else []
        if i in self.awaits:
            return [[k, m] for k in here for m in self.box[i] if m in state]
        return [[k] for k in here]

    def merge(self, new, tos):
        """Go on as if a step that two lines reach ran once: what follows from the first fault is not a second one."""
        new = set(new)
        for to in tos:
            if to not in self.waits and to not in self.some and self.kind[to] != "end":
                new -= set([k for k in self.into[to] if k in new][1:])
        return frozenset(new)


def awaits(n):
    """It stands still until a message is there."""
    return (n.get("type") == "event" and n.get("event") == "message" and not n.get("send")) or n.get("task") == "receive"


class Trail:
    """The situations seen, how each was first reached, and which leads to which."""

    def __init__(self):
        self.seen, self.back, self.after, self.queue = {}, {}, {}, deque()

    def meet(self, new, before, choice):
        if new not in self.seen:
            self.seen[new] = (before, choice)
            self.queue.append(new)
        if before is not None:
            self.back.setdefault(new, set()).add(before)
            self.after.setdefault(before, set()).add(new)

    def told(self, state, last=""):
        """The choices that led to a situation."""
        said = [last] if last else []
        while state is not None:
            state, choice = self.seen[state]
            if choice:
                said.append(choice)
        return " (when %s)" % "; ".join(reversed(said)) if said else ""

    def lost(self, done):
        """The situations from which no end can be reached."""
        ends, todo = set(done), list(done)
        while todo:
            for s in self.back.get(todo.pop(), ()):
                if s not in ends:
                    ends.add(s)
                    todo.append(s)
        return [s for s in self.seen if s not in ends]


def walk(net, told, outside):
    """Findings [kind, text] for one organisation by itself; messages are taken to arrive."""
    found, nodes, lines, kind, into, out = [], net.nodes, net.lines, net.kind, net.into, net.out
    name, names, undo, waits, some = net.name, net.names, net.undo, net.waits, net.some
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

    ran, twice, stuck, cut = set(begin), {}, {}, {}
    trail, done, whole = Trail(), set(), True

    def go(state, i, taken):
        for ks, choice in net.leave(i):
            rest = state - set(taken)
            for k in ks:
                to = lines[k][1]
                both = [m for m in ([k] if to in waits or (to in some and len(into[to]) > 1) else into[to]) if m in rest or (m != k and m in ks)]
                if both and kind[to] != "end" and to not in twice:
                    how = trail.told(state if state in trail.seen else None, choice)
                    twice[to] = "%s can run twice for one case: lines from %s are alive at the same time and meet without a join%s" % (
                        name(to), " and ".join(sorted({name(lines[m][0]) for m in both + [k]})), how)
                    if both == [k]:
                        twice[to] = "%s gets the line from %s twice for one case%s" % (name(to), name(lines[k][0]), how)
            yield net.merge(rest | set(ks), {lines[k][1] for k in ks}), choice

    empty = frozenset()
    for i in begin:
        for new, choice in go(empty, i, []):
            trail.meet(new, None, choice)
    for k in undo:
        trail.meet(frozenset([k]), None, "")
    while trail.queue:
        if len(trail.seen) > LIMIT:
            whole = False
            break
        state = trail.queue.popleft()
        moved = False
        for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
            for taken in net.fires(state, i):
                moved = True
                ran.add(i)
                if i in net.stops:
                    rest = state - set(taken)
                    if rest and i not in cut:
                        cut[i] = "%s ends everything while work is still under way before %s%s" % (name(i), names({lines[k][1] for k in rest}), trail.told(state))
                    trail.meet(empty, state, "")
                else:
                    for new, choice in go(state, i, taken):
                        trail.meet(new, state, choice)
        if not moved:
            done.add(state)                           # an end, or stuck: reported here, so it does not count as a loop as well
            for i in dict.fromkeys(lines[k][1] for k in sorted(state)):
                if i not in stuck:
                    come, gone = [lines[k][0] for k in into[i] if k in state], [lines[k][0] for k in into[i] if k not in state]
                    stuck[i] = "%s waits for ever: the line from %s has come, the one from %s cannot come any more%s" % (name(i), " and ".join(map(name, come)), " and ".join(map(name, gone)), trail.told(state))
    found += [("twice", t) for t in twice.values()] + [("stuck", t) for t in stuck.values()]
    for i, t in cut.items():
        found.append(("cut off", t + (". This may only follow from the step that runs twice: repair that and look again" if twice else ". Join the lines first, or give the end \"event\": \"none\" if the others go on" if "event" not in nodes[i] else ". Say in the model that this is meant")))
    if whole:
        lost = trail.lost(done)
        while lost:                                   # follow one to the loop that it stays in
            here, todo = {lost[0]}, [lost[0]]
            while todo:
                for s in trail.after.get(todo.pop(), ()):
                    if s not in here:
                        here.add(s)
                        todo.append(s)
            loop = {lines[k][1] for s in here for k in s} - {i for i in waits if i in stuck}
            found.append(("no way out", "once there, nothing leaves the loop of %s%s" % (names(loop), trail.told(lost[0]))))
            lost = [s for s in lost if s not in here and not (trail.after.get(s, set()) & here) and not {lines[k][1] for k in s} & loop]
        idle = near - ran
        if idle:
            found.append(("never", "%s cannot run in any case%s" % (names(idle), ": it follows from what is said above" if stuck else "")))
    return found, whole


def halves(nodes, lines, pool, bpmn, mail):
    """A step that sends and can be interrupted by the answer is two for the walk: it has sent, then it is still at work."""
    nodes, pool = dict(nodes), dict(pool)
    for i in {m[1] for m in mail if m[3]} & {m[0] for m in mail}:
        rest = (i, "at work")
        nodes[rest], pool[rest] = dict(nodes[i]), pool[i]
        lines = [(rest,) + tuple(l[1:]) if l[0] == i else l for l in lines] + [(i, rest, "", None)]
    return nodes, lines, pool, bpmn, mail


def together(net):
    """All organisations at once, with the messages between them. Each is sound by itself. Findings, open questions, whether all was walked."""
    nodes, lines, kind, name = net.nodes, net.lines, net.kind, net.name
    pools = list(dict.fromkeys(net.pool[i] for i in nodes))
    trail, done, ran, whole = Trail(), set(), set(), True
    first = []
    for p in pools:                                   # who begins without being told
        own = [i for i in nodes if net.pool[i] == p]
        begin = [i for i in own if i not in net.starts and (kind[i] == "start" or (not net.into[i] and not any(kind[j] == "start" for j in own)))]
        first.append(begin + [None] * (not begin or any(i in net.starts for i in own)))
    after = lambda state, taken, i: ((net.merge((state - set(taken)) | set(ks), {lines[k][1] for k in ks if k >= 0}), choice) for ks, choice in net.leave(i, state))
    for combination in itertools.product(*first):
        states = [(frozenset(), "")]
        for i in filter(None, combination):
            ran.add(i)
            states = [(new, "; ".join(filter(None, (said, choice)))) for s, said in states for new, choice in after(s, (), i)]
        if any(combination):
            for s, said in states:
                trail.meet(s, None, said)
    if not trail.seen:
        return [("message", "nobody can begin: every organisation waits for a message from another")], [], True
    halt, late = {}, {}
    while trail.queue:
        if len(trail.seen) > LIMIT:
            whole = False
            break
        state, moved = trail.queue.popleft(), False
        for i in dict.fromkeys(lines[k][1] for k in sorted(state) if k >= 0):
            for taken in net.fires(state, i):
                if i in net.stops:
                    news = [(frozenset(k for k in state if k < 0 or net.pool[lines[k][0]] != net.pool[i]), "")]
                else:
                    news = list(after(state, taken, i))
                for new, choice in news:
                    moved = True
                    ran.add(i)
                    trail.meet(new, state, choice)
        for i in net.starts:
            for m in net.box[i]:
                if m in state and (kind[i] != "start" or not any(k >= 0 and net.pool[lines[k][0]] == net.pool[i] for k in state)):
                    for new, choice in after(state, [m], i):
                        moved = True
                        ran.add(i)
                        trail.meet(new, state, choice)
        if not moved:
            done.add(state)
            still = {lines[k][1] for k in state if k >= 0}
            waiting = {i for i in still if i in net.awaits} | {i for i in still if kind[i] == "gateway" and nodes[i]["gate"] == "event"}
            if still:
                key = frozenset(waiting or still)
                if key not in halt:
                    halt[key] = "%s: %s%s" % (net.names(key), "each waits for a message that only the other can send" if len({net.pool[i] for i in key}) > 1 else "the message that is awaited cannot come any more", trail.told(state))
            for k in state:
                if k < 0 and k not in late:
                    late[k] = "what happens to the message from %s to %s when nobody waits for it any more%s?" % (name(net.mail[-1 - k][0]), "the event on the edge of " + name(net.mail[-1 - k][1]) if net.mail[-1 - k][3] else name(net.mail[-1 - k][1]), trail.told(state))
    found = [("message", t) for t in halt.values()]
    if whole:
        lost = trail.lost(done)
        if lost:
            found.append(("message", "together the organisations never come to an end%s" % trail.told(lost[0])))
        idle = {i for i in nodes if i not in ran and (net.into[i] or i in net.starts) and not all(k in net.undo for k in net.into[i] or [-1])}
        follow = {i for i in idle if any(lines[k][0] in idle for k in net.into[i])}
        if idle and not halt:
            found.append(("message", "%s can never run: its message is not sent in any case where it is awaited" % net.names(idle - follow or idle)))
    return found, list(late.values()), whole


def rules(spec, net):
    """How the notation is used: [must or style, text], and open questions. Only what this file format can hold."""
    nodes, lines, kind, into, out, name, mail = net.nodes, net.lines, net.kind, net.into, net.out, net.name, net.mail
    must, style, ask = [], [], []
    edge = {l[3]["id"]: (l[3], l[0], l[1], k) for k, l in enumerate(lines) if l[3]}
    for i, n in nodes.items():
        k, e = kind[i], n.get("event")
        flow = [m for m in out[i] if not lines[m][3]]
        if k == "start":
            if into[i]:
                must.append("%s is a start and has a line in; loop back to the step after it" % name(i))
            if e in ("error", "escalation", "compensation"):
                must.append("%s: a process cannot start by %s; only an event sub-process can" % (name(i), e))
            if e != "message" and any(m[1] == i for m in mail):
                must.append("%s gets a message, so it has to be a message start" % name(i))
        if k == "end":
            if out[i]:
                must.append("%s is an end and has a line out" % name(i))
            if e in ("timer", "condition"):
                must.append("%s: an end sends something or is plain; a %s can only be awaited" % (name(i), e))
        if k == "event":
            if n.get("send") and e not in THROWN:
                must.append("%s: a %s cannot be sent on the way%s" % (name(i), e, "; an error is sent by an end" if e == "error" else ""))
            if not n.get("send") and e not in CAUGHT + ("none",):
                must.append("%s: %s in the flow can only be sent (\"send\": true)%s" % (name(i), e, " or stand on the edge of a step" if e != "error" else "; an error is caught on the edge of a step and sent by an end"))
        if k in ("event", "start", "end") or k == "gateway" or k in ("decision", "fork", "join"):
            sends, gets = any(m[0] == i for m in mail), any(m[1] == i and not m[3] for m in mail)
            if k in ("gateway", "decision", "fork", "join") and (sends or gets):
                must.append("%s: a gateway neither sends nor gets messages" % name(i))
            if sends and k in ("start",) or (sends and k in ("event", "end") and not (e == "message" and (k == "end" or n.get("send")))):
                must.append("%s sends a message, so it has to be a message event that sends" % name(i))
            if gets and k == "end" or (gets and k == "event" and (e != "message" or n.get("send"))):
                must.append("%s gets a message, so it has to be a message event that waits" % name(i))
        if k == "gateway" and n["gate"] == "event":
            to = [lines[m][1] for m in out[i]]
            if len(to) < 2:
                must.append("%s needs two or more events to choose from" % name(i))
            for j in to:
                if not (kind[j] == "event" and nodes[j].get("event") in CAUGHT and not nodes[j].get("send")) and nodes[j].get("task") != "receive":
                    must.append("%s leads to %s: only awaited messages, deadlines, signals, conditions or a receive task may follow" % (name(i), name(j)))
                elif len(into[j]) > 1:
                    must.append("%s follows %s and may have no other line in" % (name(j), name(i)))
                elif nodes[j].get("task") == "receive" and any(lines[m][3] for m in out[j]):
                    must.append("%s follows an event-based gateway and may have no event on its edge" % name(j))
            if any(nodes[j].get("task") == "receive" for j in to) and any(nodes[j].get("event") == "message" for j in to):
                must.append("%s: message events and receive tasks may not be mixed" % name(i))
        if k in ("gateway", "fork") and n.get("gate", "parallel") in ("parallel", "event") and any(lines[m][2] for m in flow):
            (must if n.get("gate", "parallel") == "parallel" else style).append("%s: its lines carry no conditions" % name(i))
        if (k == "decision" or n.get("gate") == "inclusive") and len(flow) > 1 and sum(not lines[m][2] for m in flow) > 1:
            style.append("%s: more than one line has no outcome written on it" % name(i))
        if k in ("gateway", "decision") and len(into[i]) > 1 and len(flow) > 1:
            style.append("%s joins and splits: use two gateways" % name(i))
        if k == "action":
            if len(flow) > 1:
                style.append("%s: several lines out start all of them; show it with a parallel gateway%s" % (name(i), ", or a decision if only one is meant" if any(lines[m][2] for m in flow) else ""))
            if n.get("many") and not n.get("until"):
                ask.append("%s, once for each item: when is it enough, and what if one fails?" % name(i))
        if e == "message" and k == "start" and n.get("send"):
            must.append("%s: a start waits, it does not send" % name(i))
    for event, host, handler, k in edge.values():
        if event.get("send"):
            must.append("'%s' stands on the edge of a step: it is awaited there and cannot be sent" % event["label"])
        if event["event"] == "compensation" and (event.get("goes_on") or out[handler] or len(into[handler]) > 1 or kind[handler] != "action"):
            must.append("'%s': compensation leads to one step outside the flow, with no other line in or out" % event["label"])
    for i, j, label, at in mail:
        if at and edge[at][0]["event"] != "message":
            must.append("'%s' gets a message, so it has to be a message event" % edge[at][0]["label"])
    old = [i for i in nodes if kind[i] in ("fork", "join") or (kind[i] in ("start", "end") and "event" not in nodes[i])]
    if old:
        style.append("drawn as in an activity diagram: %s. In BPMN: start and end with \"event\" (\"none\" for plain), parallel gateway for fork and join" % net.names(old))
    same = lambda ks, key=lambda n: 1: sorted({nodes[i]["label"] for i in nodes if kind[i] in ks and nodes[i].get("label") and sum(nodes[j].get("label") == nodes[i]["label"] and kind[j] in ks and net.pool[j] == net.pool[i] for j in nodes) > 1})
    if same(("end",)):
        style.append("two ends with one name: %s. Join them, or name what differs" % ", ".join(same(("end",))))
    if same(("action",)):
        style.append("two steps with one name: %s. The same work is one shared process that is called; other work gets another name" % ", ".join(same(("action",))))
    lost = [name(i) for i, n in nodes.items() if awaits(n) and into[i] and not n.get("key")] + ["'%s'" % v[0]["label"] for v in edge.values() if v[0]["event"] == "message" and not v[0].get("key")]
    if lost:
        ask.append("by what does the message find its case (\"key\"): %s?" % ", ".join(lost))
    return [("must", x) for x in must] + [("style", x) for x in style], ask


def check(spec):
    """For a file that swimlane.prepare has read: faults of the flow, remarks on the notation, open questions, whether every way was walked."""
    nodes, lines, mail = graph(spec)
    apart, bpmn = spec.get("outside", []), is_bpmn(spec)
    pool = {i: n["lane"] if n["lane"] in apart else None for i, n in nodes.items()}
    found, said, ask, whole = [], [], [], True
    for p in [None] + list(apart):
        part = {i: n for i, n in nodes.items() if pool[i] == p}
        if part:
            f, w = walk(Net(part, [l for l in lines if l[0] in part and l[1] in part], pool, bpmn), {m[1] for m in mail if not m[3]}, p is not None)
            found += f
            whole = whole and w
    net = Net(nodes, lines, pool, bpmn, [m for m in mail if m[0] in nodes and m[1] in nodes])
    if bpmn:
        said, ask = rules(spec, net)
    if net.mail and whole and not [f for f in found if f[0] != "cut off"]:
        f, late, whole = together(Net(*halves(nodes, lines, pool, bpmn, net.mail)))
        found += f
        ask += late
    return found, said, ask, whole


def report(spec):
    """The lines to print, and whether there is a fault: 0 none, 1 found, 2 not all ways walked."""
    found, said, ask, whole = check(spec)
    out = ["flow: %s: %s" % f for f in found]
    if not whole:
        out.append("flow: not all ways were walked, there are too many; split the process and check the parts")
    elif not found:
        out.append("flow: every way was walked: nothing stuck, doubled, endless, cut off or never reached")
    out += ["bpmn: %s: %s" % s for s in said] + ["ask: " + a for a in ask]
    out.append("scope: this is the logic of the flow%s. Not looked at: conditions, data, times, several cases at once, and whether the process is right" % (
        " and the use of the symbols in this file, no full validation of BPMN" if is_bpmn(spec) else ""))
    return out, 2 if not whole else int(bool(found) or any(s[0] == "must" for s in said))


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
        result, code = report(process)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("cannot read the process: %r" % error)
        sys.exit(2)
    except SystemExit as error:
        print(error)
        sys.exit(2)
    print("\n".join(result))
    sys.exit(code)
