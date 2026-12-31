#!/usr/bin/env python3
"""Draw a swimlane activity diagram from a small JSON description: as a picture, as a web page, or as layers in a Figma design file.

Usage:  python swimlane.py process.json process.svg       a picture
        python swimlane.py process.json process.html      a page: the diagram with its steps as a table, one file, nothing loaded from outside
        python swimlane.py process.json process.js        code that builds the diagram in a Figma design file: run it with the tool that
                                                          runs code in the file
        python swimlane.py process.json process.bpmn      a BPMN 2.0 file for other tools: see bpmn_file.py
The first three come from the same layout; the fourth has the lanes as rows, which every tool can read.

The JSON file:
{
  "title": "Refund an order",
  "subtitle": "To-be · v0.2 · 2026-01-15",            (optional)
  "lanes": ["Customer", "Support agent", "Finance system"],
  "nodes": [
    {"id": "start", "type": "start",    "lane": "Customer"},
    {"id": "a1",    "type": "action",   "lane": "Customer", "label": "Request a refund"},
    {"id": "d1",    "type": "decision", "lane": "Support agent", "label": "Within 30 days?"},
    {"id": "x1",    "type": "action",   "lane": "Support agent", "label": "Explain the refusal", "exception": true},
    {"id": "end",   "type": "end",      "lane": "Customer"}
  ],
  "edges": [{"from": "start", "to": "a1"}, {"from": "d1", "to": "x1", "label": "No"}]
}
Node types: start, end, action, decision, fork, join. "exception": true draws a node as an exception path
(dashed red outline as well as colour, so that it does not depend on colour alone). "object": true on an action node draws it as a
data object (green, square corners, bold): the thing the steps work on, with its status in brackets, such as "Post [Draft]".
Steps and decisions, not objects, are numbered as they are read, from the start on; the script prints the numbers for the step table.
"numbers": false leaves them out.
For the page a node can also carry "input", "output", "system", "rule", "time", "note": they become columns of the table.
"words" replaces the fixed words of the page (see WORDS), "lang" names its language, "font" another typeface.
BPMN, on top of the types above (decision is the exclusive gateway):
  {"type": "event", "event": "timer", "label": "3 days over"}    in the flow: message, timer, error, signal, escalation, condition,
      compensation or none; "send": true for one that is sent and not awaited. start and end take "event" and "label" too, end also "terminate"
  {"type": "gateway", "gate": "event"}                           parallel, event or inclusive
  {"type": "event", "event": "timer", "label": "10 days over", "on": "a2"}   on the edge of step a2, with one line of its own that leaves
      there; "goes_on": true when the step is not interrupted
  "outside": ["Manufacturer"] at the top names the lanes that are pools of their own: lines to and from them are message flows
  on a step: "task": user, service, rule, send, receive, manual, script, call (a shared process that is called) or sub (a process of its own
      drawn elsewhere); "many": "side by side" or "one by one" when it is done once for each item, with "until": when it is enough
  "notation": "bpmn" at the top when none of these is used and the file is still meant as BPMN
  "key" on an awaited message: the fact by which it finds its case; not drawn, process_check.py asks for it
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
A label that does not fit its shape stops the script with a message; text is never cut silently.

Layout: by default the diagram is portrait: lanes are columns and time runs from top to bottom, so that a long process
stays readable on a tall page or a phone screen instead of stretching sideways. Add "orientation": "landscape" for lanes as
rows with time running left to right. Every step stands after the steps that lead to it; within that, places are tried until lines
bend and cross as little as possible. Lines run at right angles around the steps; lines to the same step join.
Only the Python standard library is used.
"""
import heapq
import itertools
import json
import pathlib
import re
import sys
from html import escape

COLORS = {"ink": "#1B2538", "muted": "#5A6678", "line": "#475467", "paper": "#FFFFFF", "head": "#26334A", "headline": "#46556F", "edge": "#D3DAE4",
          "lane1": "#FFFFFF", "lane2": "#F5F7FA", "step": "#EAF2FF", "stepline": "#4A7BD0", "stepink": "#17305C",
          "object": "#E2F5ED", "objectline": "#1F8062", "objectink": "#0F4A39", "decision": "#FFF2D9", "decisionline": "#B7751A", "decisionink": "#573706",
          "failure": "#FDECEB", "failureline": "#C5352B", "failureink": "#7F1D1D"}
C = COLORS
WORDS = {"steps": "Steps", "no": "No.", "who": "Who", "step": "Step", "next": "Then", "end": "End", "input": "Input", "output": "Output", "system": "System",
         "rule": "Rule", "time": "Time or wait", "until": "Enough when", "note": "Note", "hint": "Point at a step to follow its lines; select it to go to its row."}
DETAILS = ("input", "output", "system", "rule", "time", "until", "note")
EVENTS = ("message", "timer", "error", "signal", "escalation", "condition", "compensation", "none")
GATES = ("parallel", "event", "inclusive")
TASKS = ("user", "service", "rule", "send", "receive", "manual", "script", "call", "sub")
RING, GATE = 16, 22                                   # half the size of an event and of a gateway
NODE_W, NODE_H, DEC_W, DEC_H = 168, 56, 164, 88
PAD, HEAD, SIDE = 32, 44, 132                         # margin of the picture; the lane names as a row on top, or as a column on the left
GAP, TRACK, EDGE = 48, 16, 28                         # between two steps; between two lines side by side; between a step and the rim
LABEL_H = 20


def stop(text):
    sys.exit(text)


def wrap(text, width_px, size=13):
    """Break text into lines that fit width_px, estimating the width of a character."""
    per = max(4, int(width_px / (size * 0.54)))
    lines, cur = [], ""
    for word in str(text).split():
        if cur and len(cur) + 1 + len(word) > per:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines or [""]


def round_one(n):
    """Drawn as a BPMN circle: an event, or a start or end that says which."""
    return n.get("type") == "event" or (n.get("type") in ("start", "end") and "event" in n)


def prepare(spec):
    """Check the BPMN parts. An event on the edge of a step has no place of its own: its line leaves the step, and it sits where the line begins."""
    for n in spec["nodes"]:
        t = n.get("type", "action")
        if t not in ("start", "end", "action", "decision", "fork", "join", "event", "gateway"):
            stop("node %s: there is no type '%s'" % (n["id"], t))
        if t == "gateway" and n.get("gate") not in GATES:
            stop("gateway %s: \"gate\" is one of %s; for one way out of several use a decision" % (n["id"], ", ".join(GATES)))
        if round_one(n) and n.get("event") not in EVENTS + (("terminate",) if t == "end" else ()):
            stop("event %s: \"event\" is one of %s" % (n["id"], ", ".join(EVENTS)))
        if n.get("task", "user") not in TASKS or n.get("many", "one by one") not in ("one by one", "side by side"):
            stop("step %s: \"task\" is one of %s; \"many\" is \"one by one\" or \"side by side\"" % (n["id"], ", ".join(TASKS)))
        if ("task" in n or "many" in n) and (t != "action" or n.get("object")):
            stop("%s: only a step has \"task\" or \"many\"" % n["id"])
    on = {n["id"]: n for n in spec["nodes"] if "on" in n}
    host = {n["id"]: n for n in spec["nodes"] if n.get("type", "action") == "action" and not n.get("object")}
    edges = []
    for i, n in on.items():
        if n.get("type") != "event" or n["on"] not in host or not n.get("label"):
            stop("%s: only an event with a label can sit on the edge, and only on a step" % i)
        if n["event"] == "none" or (n["event"] == "error" and n.get("goes_on")):
            stop("%s: %s" % (i, "an error always interrupts the step" if n["event"] == "error" else "an event on the edge needs a kind"))
        if sum(e["from"] == i for e in spec["edges"]) != 1:
            stop("%s: an event on the edge has one line out and none in" % i)
    lane, apart = {n["id"]: n["lane"] for n in spec["nodes"]}, spec.get("outside", [])
    for e in spec["edges"]:
        a, b = lane.get(e["from"]), lane.get(e["to"])
        if a != b and (a in apart or b in apart):
            e = dict(e, message=True)
        if e["to"] in on:                             # a message can come to it; it is drawn to its step
            if not e.get("message"):
                stop("%s: an event on the edge has one line out and none in; only a message from another organisation can go to it" % e["to"])
            e = dict(e, into=e["to"], to=on[e["to"]]["on"])
        edges.append(dict(e, label=on[e["from"]]["label"], attached=on[e["from"]], **{"from": on[e["from"]]["on"]}) if e["from"] in on else e)
    return dict(spec, nodes=[n for n in spec["nodes"] if n["id"] not in on], edges=edges)


def symbol(cx, cy, n, at="flow"):
    """Circles [x, y, radius, line, dashed, filled] and shapes [points, closed, filled] of an event or a gateway."""
    if n.get("type") == "gateway":
        g, r = n["gate"], GATE
        out = {"circles": [], "shapes": [[[[-r, 0], [0, -r], [r, 0], [0, r]], True, False]]}
        if g == "parallel":
            out["shapes"] += [[[[-9, 0], [9, 0]], False, False], [[[0, -9], [0, 9]], False, False]]
        else:
            out["circles"] = [[0, 0, 11 if g == "event" else 9, 1.5 if g == "event" else 2.5, False, False]]
            if g == "event":
                out["shapes"].append([[[0, -6.5], [6.2, -2], [3.8, 5.3], [-3.8, 5.3], [-6.2, -2]], True, False])
    else:
        k, r, dash = n["event"], RING if at != "edge" else 14, bool(n.get("goes_on"))
        end, full = n.get("type") == "end", n.get("type") == "end" or bool(n.get("send"))
        out = {"circles": [[0, 0, r, 3.2 if end else 1.5, dash, False]], "shapes": []}
        if n.get("type") == "event":
            out["circles"].append([0, 0, r - 3, 1.2, dash, False])
        if k == "timer":
            out["circles"].append([0, 0, 7, 1.2, False, False])
        if k == "terminate":
            out["circles"].append([0, 0, 9, 1, False, True])
        out["shapes"] += {
            "message": [[[[-7, -5], [7, -5], [7, 5], [-7, 5]], True, full], [[[-7, -5], [0, 1], [7, -5]], False, "paper" if full else False]],
            "timer": [[[[0, -4.5], [0, 0], [3.5, 1.5]], False, False]],
            "error": [[[[-6, 6], [-3, -6], [2, 0.5], [6, -6], [3, 6], [-2, -0.5]], True, full]],
            "signal": [[[[0, -7], [6.5, 5], [-6.5, 5]], True, full]],
            "escalation": [[[[0, -7], [5.5, 6], [0, 0.5], [-5.5, 6]], True, full]],
            "condition": [[[[-5, -6.5], [5, -6.5], [5, 6.5], [-5, 6.5]], True, False]] + [[[[-3, y], [3, y]], False, False] for y in (-3.5, 0, 3.5)],
            "compensation": [[[[0, -5], [0, 5], [-7, 0]], True, full], [[[7, -5], [7, 5], [0, 0]], True, full]]}.get(k, [])
    move = lambda x, y: [round(cx + x, 1), round(cy + y, 1)]
    return {"id": n["id"], "red": bool(n.get("exception")), "circles": [move(x, y) + rest for x, y, *rest in out["circles"]],
            "shapes": [[[move(*p) for p in points], closed, full] for points, closed, full in out["shapes"]]}


def marks(n, box, taken):
    """The small signs on a step: its kind at the top right, the way it is repeated and what lies behind it at the bottom."""
    x, y, w, h = box
    lines = lambda *ls: [[list(map(list, l)), False, False] for l in ls]
    sheet = [[-5, -5], [5, -5], [5, 5], [-5, 5]]
    signs = {"user": ([[0, -3, 2.8, 1.2, False, False]], [[[[-5.5, 6], [-5.5, 3.4], [-3, 1.4], [3, 1.4], [5.5, 3.4], [5.5, 6]], True, False]]),
             "service": ([[0, 0, 4.4, 1.2, False, False], [0, 0, 1.6, 1.2, False, False]], lines(*[[[4.4 * a, 4.4 * b], [6.6 * a, 6.6 * b]] for a, b in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))])),
             "rule": ([], [[sheet, True, False]] + lines([[-5, -2], [5, -2]], [[-5, 1.5], [5, 1.5]], [[-1.5, -2], [-1.5, 5]])),
             "send": ([], [[[[-6, -4], [6, -4], [6, 4], [-6, 4]], True, True], [[[-6, -4], [0, 1], [6, -4]], False, "paper"]]),
             "receive": ([], [[[[-6, -4], [6, -4], [6, 4], [-6, 4]], True, False], [[[-6, -4], [0, 1], [6, -4]], False, False]]),
             "script": ([], [[sheet, True, False]] + lines([[-2.5, -2], [2.5, -2]], [[-2.5, 0.5], [2.5, 0.5]], [[-2.5, 3], [1, 3]])),
             "manual": ([], [[[[-6, 0], [-2, -4], [0, -4], [-1.5, -2], [6, -2], [6, 0], [2, 0], [5, 0], [5, 2], [2, 2], [4, 2], [4, 4], [-3, 4], [-6, 2]], True, False]]),
             "more": ([], [[[[-4, -4], [4, -4], [4, 4], [-4, 4]], True, False]] + lines([[-2.5, 0], [2.5, 0]], [[0, -2.5], [0, 2.5]])),
             "side by side": ([], lines(*[[[a, -4], [a, 4]] for a in (-3, 0, 3)])),
             "one by one": ([], lines(*[[[-4, a], [4, a]] for a in (-3, 0, 3)]))}
    task, out = n.get("task"), []
    low = [k for k in ("more" if task in ("call", "sub") else None, n.get("many")) if k]
    spots = [(task, x + w - 14, y + 13)] * (task in signs) + [(k, x + w / 2 + (m - (len(low) - 1) / 2) * 14 - (34 if taken else 0), y + h - 7) for m, k in enumerate(low)]
    for k, cx, cy in spots:
        move = lambda a, b: [round(cx + a, 1), round(cy + b, 1)]
        out.append({"id": n["id"], "host": n["id"], "red": bool(n.get("exception")), "name": "Mark: " + (k if k != "more" else task), "label": "%s, %s" % (n.get("label", ""), k if k != "more" else task),
                    "circles": [move(a, b) + rest for a, b, *rest in signs[k][0]], "shapes": [[[move(*q) for q in points], closed, full] for points, closed, full in signs[k][1]]})
    return out


def ranks(nodes, edges):
    """Row of each node: longest path from a source, ignoring edges that go back (loops)."""
    out = {n["id"]: [] for n in nodes}
    for e in edges:
        out[e["from"]].append(e["to"])
    back, state = set(), {}

    def visit(u):
        state[u] = 1
        for v in out[u]:
            if state.get(v) == 1:
                back.add((u, v))
            elif v not in state:
                visit(v)
        state[u] = 2
    into = {e["to"] for e in edges}
    for n in [n for n in nodes if n["id"] not in into] + nodes:       # sources first, then anything a loop hides
        if n["id"] not in state:
            visit(n["id"])
    rank = {n["id"]: 0 for n in nodes}
    for _ in nodes:
        for e in edges:
            if (e["from"], e["to"]) not in back:
                rank[e["to"]] = max(rank[e["to"]], rank[e["from"]] + 1)
    return rank, back


# Everything up to the drawing works on two axes: "along" (time) and "across" (the lanes). Points of the routing grid are
# (across, along): odd numbers are places for steps, even numbers the channels between them. Directions: F forward in time, B back,
# P to a higher lane, M to a lower one.
STEP = {"F": (0, 1), "B": (0, -1), "P": (1, 0), "M": (-1, 0)}
OPPOSITE = {"F": "B", "B": "F", "P": "M", "M": "P"}


def route(size, blocked, used, sides, edge, src, dst, forward, kinds, message=False):
    """The cheapest way from src to dst. Joining a line that goes to the same step is cheap, sharing a way with any other line is dear."""
    a, b = edge
    heap, seen, count = [], {}, itertools.count()
    for d in "FPMB":
        side = 1 if kinds[0] == "decision" else 3
        cost = {"F": 0, "P": side, "M": side, "B": 9}[d] if forward else {"F": 6, "P": 0, "M": 0, "B": 4}[d]
        taken = sides.get((a, d), set())
        if kinds[0] in ("fork", "join"):              # a bar is left on its far side, by all lines
            cost += 0 if d == "F" else 200
        else:
            cost += 200 * (kinds[0] == "event" and d == "P")   # its words stand there
            cost += 60 * ("out" in taken) + 30 * ("in" in taken)
        heapq.heappush(heap, (cost, next(count), src, d, (src,)))
    while heap:
        cost, _, p, d, path = heapq.heappop(heap)
        if p == dst and len(path) > 1:
            return path
        if seen.get((p, d), 1e9) <= cost:
            continue
        seen[(p, d)] = cost
        for nd in ("FBPM" if len(path) > 1 else d):
            if len(path) > 1 and nd == OPPOSITE[d]:
                continue
            q = (p[0] + STEP[nd][0], p[1] + STEP[nd][1])
            if not (0 <= q[0] < size[0] and 0 <= q[1] < size[1]) or (q in blocked and q != dst):
                continue
            add = 1 + (0 if nd == d else 3)
            if q == dst:
                side = OPPOSITE[nd]
                add += {"B": 0, "P": 1, "M": 1, "F": 25}[side] if forward else {"B": 3, "P": 0, "M": 0, "F": 8}[side]
                add += 200 * ((kinds[1] in ("fork", "join") and side != "B") or (kinds[1] == "event" and side == "P")) + 30 * ("out" in sides.get((b, side), ()))
            others = used.get((min(p, q), max(p, q)), ())
            mine = (b, message)
            if mine in others:
                add -= 0.5
            channel = (p[0] % 2 == 0 and p[0] == q[0]) or (p[1] % 2 == 0 and p[1] == q[1])
            last = (p[0] == q[0] == dst[0]) or (p[1] == q[1] == dst[1])      # a message and another line may run in side by side
            add += sum(3 if channel or (last and x[0] == b) else 40 for x in others if x != mine and not (kinds[0] == "fork" and p == src))
            heapq.heappush(heap, (cost + add, next(count), q, nd, path + (q,)))
    return None


class Plan:
    """One way to place the steps, with its lines routed and measured."""

    def __init__(self, spec, col, row, first, n_cols, back, portrait, best=False):
        self.nodes = {n["id"]: n for n in spec["nodes"]}
        self.col, self.row, self.first, self.back, self.portrait = col, row, first, back, portrait
        n_rows = max(row.values()) + 1
        self.size = (2 * n_cols + 1, 2 * n_rows + 1)
        self.at = {i: (2 * col[i] + 1, 2 * row[i] + 1) for i in self.nodes}
        self.ok = self.lay(spec["edges"])
        if self.ok:
            self.measure(best)

    def half(self, i):
        """Half the size of a shape: across, along."""
        t = self.nodes[i].get("type", "action")
        if t == "gateway" or round_one(self.nodes[i]):
            return (GATE, GATE) if t == "gateway" else (RING, RING)
        if t in ("start", "end"):
            return 11, 11
        if t in ("fork", "join"):
            return 60 if self.portrait else 34, 3
        if "small" in self.nodes[i]:                  # a decision for a BPMN file: its question stands outside
            return GATE, GATE
        w, h = (DEC_W, DEC_H) if t == "decision" else (NODE_W, NODE_H)
        return (w / 2, h / 2) if self.portrait else (h / 2, w / 2)

    def room(self, i, ax):
        """What a shape takes with its words, along one axis."""
        words = round_one(self.nodes[i]) and self.nodes[i].get("label")
        return max(2 * self.half(i)[ax], (48 if ax else 0) if self.portrait else (max(map(len, wrap(words, 120, 12))) * 6.48 + 14 if ax else 134)) if words else 2 * self.half(i)[ax]

    def lay(self, edges):
        blocked, used, sides, self.paths = set(self.at.values()), {}, {}, []
        near = sorted(edges, key=lambda e: ((e["from"], e["to"]) in self.back, abs(self.at[e["from"]][0] - self.at[e["to"]][0]) + abs(self.at[e["from"]][1] - self.at[e["to"]][1])))
        for e in near:
            a, b = e["from"], e["to"]
            path = route(self.size, blocked, used, sides, (a, b), self.at[a], self.at[b], self.at[b][1] > self.at[a][1], ["event" if round_one(self.nodes[i]) else self.nodes[i].get("type", "action") for i in (a, b)], bool(e.get("message")))
            if path is None:
                return False
            way = lambda p, q: next(d for d, v in STEP.items() if v == (q[0] - p[0], q[1] - p[1]))
            d0, d1 = way(*path[:2]), OPPOSITE[way(*path[-2:])]
            sides.setdefault((a, d0), set()).add("out")
            sides.setdefault((b, d1), set()).add("in")
            for p, q in zip(path, path[1:]):
                used.setdefault((min(p, q), max(p, q)), []).append((b, bool(e.get("message"))))
            turns = [path[0]] + [q for p, q, r in zip(path, path[1:], path[2:]) if (p[0] == q[0]) != (q[0] == r[0])] + [path[-1]]
            self.paths.append({"edge": e, "turns": turns, "sides": (d0, d1)})
        self.sides = sides
        # where a message and another line come in at one side of a step, one of them moves aside
        ends = {}
        for k, p in enumerate(self.paths):
            ends.setdefault((p["edge"]["to"], p["sides"][1]), []).append(k)
        self.aside = set()
        for ks in ends.values():
            kinds = [[k for k in ks if bool(self.paths[k]["edge"].get("message")) == m] for m in (True, False)]
            if all(kinds):
                self.aside.update(next((g for g in kinds if all(len(self.paths[k]["turns"]) > 2 for k in g)), ()))
        return True

    def measure(self, best):
        # lines that share a channel get a track each; those that go to the same step share one
        channels = {}
        for k, p in enumerate(self.paths):
            for n, (a, b) in enumerate(zip(p["turns"], p["turns"][1:])):
                ax = 0 if a[0] == b[0] else 1         # the axis on which this piece stands still
                if a[ax] % 2 == 0:
                    lo, hi = sorted((a[1 - ax], b[1 - ax]))
                    channels.setdefault((ax, a[ax]), []).append([lo, hi, (p["edge"]["to"], bool(p["edge"].get("message"))), [(k, n)]])
        self.track, groups_of = {}, {}
        for key, pieces in channels.items():
            groups = []
            for lo, hi, to, who in sorted(pieces, key=lambda x: x[:3]):
                same = next((g for g in groups if g[2] == to and lo <= g[1] and hi >= g[0]), None)
                if same:
                    same[0], same[1] = min(lo, same[0]), max(hi, same[1])
                    same[3] += who
                else:
                    groups.append([lo, hi, to, list(who)])
            tracks = []
            for g in groups:
                free = next((t for t in tracks if all(g[0] > o[1] or g[1] < o[0] for o in t)), None)
                if free is None:
                    tracks.append(free := [])
                free.append(g)
            groups_of[key] = tracks
        self.tracks = groups_of
        self.place()
        if best:                                      # the order of the tracks decides which lines cross
            for key, tracks in groups_of.items():
                if 1 < len(tracks) <= 5:
                    options = []
                    for order in itertools.permutations(tracks):
                        groups_of[key] = list(order)
                        self.place()
                        options.append((self.cost, len(options), list(order)))
                    groups_of[key] = min(options)[2]
            self.place()

    def place(self):
        tracks = {k: len(t) for k, t in self.tracks.items()}
        self.mid = []
        for ax in (0, 1):
            pos, mid = 0.0, []
            extent = {}
            for i, p in self.at.items():
                extent[p[ax]] = max(extent.get(p[ax], 0), self.room(i, ax))
            decides = {self.at[i][1] for i, n in self.nodes.items() if n.get("type") == "decision"}
            says = {}                                 # the longest words on a line that leaves this row
            for p in self.paths:
                if "attached" in p["edge"] or self.at[p["edge"]["from"]][1] in decides:
                    r = self.at[p["edge"]["from"]][1]
                    says[r] = max(says.get(r, 0), len(p["edge"].get("label", "")))
            for g in range(self.size[ax]):
                if g % 2:
                    s = extent.get(g, 0) if ax else max(extent.get(g, 0), NODE_W if self.portrait else NODE_H)
                else:
                    t = tracks.get((ax, g), 0)
                    s = EDGE + TRACK * t if g in (0, self.size[ax] - 1) else GAP + TRACK * max(0, t - 1)
                    if ax and g - 1 in decides:
                        s += 12 if self.portrait else max(24, says.get(g - 1, 0) * 6.7 + 40 - GAP)
                    elif ax and g - 1 in says:        # an event sits on the edge there, with its words after it
                        s += 24 if self.portrait else says[g - 1] * 6.7 + 56 - GAP
                mid.append((pos, pos + s))
                pos += s
            self.mid.append(mid)
        self.total = (self.mid[0][-1][1], self.mid[1][-1][1])
        self.shift = {}
        for (ax, g), ts in self.tracks.items():
            lane_line = ax == 0 and g // 2 in self.first and 0 < g < self.size[0] - 1
            for n, t in enumerate(ts):                # never on the line between two lanes
                off = (n - (len(ts) - 1) / 2) * TRACK + (TRACK / 2 if lane_line and len(ts) % 2 else 0)
                for group in t:
                    for who in group[3]:
                        self.shift[who] = off
        centre = lambda ax, g: sum(self.mid[ax][g]) / 2
        rows_of = lambda p, ax: centre(ax, p["turns"][-3][ax])
        self.centre = {i: (centre(0, p[0]), centre(1, p[1])) for i, p in self.at.items()}
        for k, p in enumerate(self.paths):
            t, pts = p["turns"], []
            a, b = p["edge"]["from"], p["edge"]["to"]
            still = []
            for n, (u, v) in enumerate(zip(t, t[1:])):
                ax = 0 if u[0] == v[0] else 1
                still.append([ax, centre(ax, u[ax]) + self.shift.get((k, n), 0)])
            # a line in and a line out at the same side of a step stand beside each other
            for n, node, side, part in ((0, a, p["sides"][0], 1), (len(still) - 1, b, p["sides"][1], -1)):
                if len(self.sides[(node, side)]) > 1 and len(still) > 1 and self.nodes[node].get("type", "action") == "action":
                    still[n][1] += part * 12
                if len(still) > 1 and side in "FB" and self.nodes[node].get("type") in ("fork", "join"):
                    other = self.centre[a if node == b else b][0] - self.centre[node][0]
                    still[n][1] += (other > 1) * 36 - (other < -1) * 36 if self.portrait else (other > 1) * 20 - (other < -1) * 20
            slip = 0
            if k in self.aside:                       # towards the side it comes from, so that the two do not cross
                ax, was = still[-1]
                slip = 9 if len(still) < 2 or rows_of(p, ax) >= was else -9
                still[-1][1] += slip
            def end(i, d):
                h, c = self.half(i), self.centre[i]
                if slip and i == b and d == p["sides"][1] and round_one(self.nodes[i]):
                    h = [(RING ** 2 - slip ** 2) ** 0.5] * 2
                return {"F": (1, c[1] + h[1]), "B": (1, c[1] - h[1]), "P": (0, c[0] + h[0]), "M": (0, c[0] - h[0])}[d]
            rows = [end(a, p["sides"][0])] + still + [end(b, p["sides"][1])]
            for u, v in zip(rows, rows[1:]):
                pts.append((u[1], v[1]) if u[0] == 0 else (v[1], u[1]))
            p["points"] = pts
        self.score()

    def score(self):
        segs = [(k, p["edge"]["to"], a, b) for k, p in enumerate(self.paths) for a, b in zip(p["points"], p["points"][1:])]
        cross = 0
        for (k, to, a, b), (m, other, c, d) in itertools.combinations(segs, 2):
            if k == m or to == other or (a[0] == b[0]) == (c[0] == d[0]):
                continue
            if a[0] != b[0]:
                a, b, c, d = c, d, a, b               # a-b stands still across, c-d along
            if min(c[0], d[0]) < a[0] < max(c[0], d[0]) and min(a[1], b[1]) < c[1] < max(a[1], b[1]):
                cross += 1
        bends = sum(len(p["points"]) - 2 for p in self.paths)
        length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for _, _, a, b in segs)
        clash = sum(30 for s in self.sides.values() if len(s) > 1)
        uneven = sum(4 for i, n in self.nodes.items() if n.get("exception") and self.col[i] in self.first and self.col[i] + 1 not in self.first and self.col[i] + 1 < self.size[0] // 2)
        self.crossings = cross
        self.cost = 14 * cross + 4 * bends + length / 60 + clash + uneven + self.total[1] / 40 + self.total[0] / 30


def search(spec, portrait):
    """Start from the earliest row for each step, then move single steps to other places of their lane or later rows while that helps."""
    nodes, edges, lanes = spec["nodes"], spec["edges"], spec["lanes"]
    row, back = ranks(nodes, edges)
    lane = {n["id"]: lanes.index(n["lane"]) for n in nodes}
    ahead = [(e["from"], e["to"]) for e in edges if (e["from"], e["to"]) not in back]
    best = None

    def spread(most):
        """Rows so that no lane has more than `most` steps side by side: what is too many comes later, with all that follows it."""
        r2 = dict(row)
        for _ in range(len(nodes) ** 2):
            for a, b in ahead * 2:
                r2[b] = max(r2[b], r2[a] + 1)
            seen, late = {}, None
            for n in sorted(nodes, key=lambda n: bool(n.get("exception"))):
                key = (lane[n["id"]], r2[n["id"]])
                seen[key] = seen.get(key, 0) + 1
                if seen[key] > most:
                    late = n["id"]
                    break
            if late is None and all(r2[a] < r2[b] for a, b in ahead):
                return r2
            if late:
                r2[late] += 1
        return None

    def plan(col, row, wide, final=False):
        first = [sum(wide[:k]) for k in range(len(wide))]
        return Plan(spec, {i: first[lane[i]] + c for i, c in col.items()}, row, first, sum(wide), back, portrait, final)
    starts = []
    for most in (99, 2, 1):
        rows = spread(most)
        if rows is None:
            continue
        taken = {}
        for n in nodes:
            taken.setdefault((lane[n["id"]], rows[n["id"]]), []).append(n["id"])
        wide = [max([len(v) for (l, _), v in taken.items() if l == k] or [1]) for k in range(len(lanes))]
        if (rows, wide) not in [x[:2] for x in starts]:
            starts.append((rows, wide, {i: v.index(i) for v in taken.values() for i in v}))
    if all(w == 1 for w in starts[-1][1]):            # a second place in the busiest lane, if it saves crossings
        rows, wide, col = starts[-1]
        busy = max(range(len(lanes)), key=lambda k: sum(v == k for v in lane.values()))
        starts.append((rows, [w + (k == busy) for k, w in enumerate(wide)], col))
    for rows, w, col in starts:
        budget, rows, col = 500, dict(rows), dict(col)
        now, moved = plan(col, rows, w), True
        while moved and budget > 0:
            moved = False
            for n in nodes:
                i = n["id"]
                for dc, dr in itertools.product(range(w[lane[i]]), (-1, 0, 1)):
                    c2, r2 = dict(col), dict(rows)
                    c2[i], r2[i] = dc, rows[i] + dr
                    if (dc, dr) == (col[i], 0) or r2[i] < 0:
                        continue
                    other = next((j for j in col if j != i and lane[j] == lane[i] and c2[j] == dc and r2[j] == r2[i]), None)
                    if other:                         # change places
                        c2[other], r2[other] = col[i], rows[i]
                    if any(r2[a] >= r2[b] for a, b in ahead) or set(r2.values()) != set(range(max(r2.values()) + 1)):
                        continue
                    budget -= 1
                    new = plan(c2, r2, w)
                    if new.ok and (not now.ok or new.cost < now.cost - 0.01):
                        col, rows, now, moved = c2, r2, new, True
        if now.ok:
            done = plan(col, rows, w, True)
            if best is None or done.cost < best.cost:
                best = done
    if best is None:
        stop("no route for the lines; put lanes that exchange work next to each other, or split the process")
    return best


def layout(spec):
    """The finished drawing as numbers: lanes, steps, lines with their labels. The three outputs only draw it."""
    spec = prepare(spec)
    outside = spec.get("outside", [])
    for name in outside:
        if name not in spec["lanes"]:
            stop("outside: '%s' is not in lanes" % name)
    lanes, nodes, edges = spec["lanes"], spec["nodes"], spec["edges"]
    ids = {n["id"] for n in nodes}
    for n in nodes:
        if n["lane"] not in lanes:
            stop("node %s: lane '%s' is not in lanes" % (n["id"], n["lane"]))
    for e in edges:
        if e["from"] not in ids or e["to"] not in ids:
            stop("edge %s -> %s names a node that does not exist" % (e["from"], e["to"]))
    portrait = spec.get("orientation", "portrait") != "landscape"
    plan = search(spec, portrait)
    top = PAD + (64 if spec.get("subtitle") else 44 if spec.get("title") else 0)
    x0, y0 = (PAD, top + HEAD) if portrait else (PAD + SIDE, top)
    place = (lambda c, t: (round(x0 + c, 1), round(y0 + t, 1))) if portrait else (lambda c, t: (round(x0 + t, 1), round(y0 + c, 1)))
    right, bottom = place(*plan.total)
    out = {"title": spec.get("title", ""), "subtitle": spec.get("subtitle", ""), "font": spec.get("font", "Inter"), "mark": bool(spec.get("mark")), "width": right + PAD, "height": bottom + PAD,
           "pool": [PAD, top, right - PAD, bottom - top], "portrait": portrait, "lanes": [], "nodes": [], "attached": [], "lines": [], "crossings": plan.crossings}
    edge = [0] + [sum(plan.mid[0][2 * c]) / 2 for c in plan.first[1:]] + [plan.total[0]]
    for k, name in enumerate(lanes):
        a, b = edge[k], edge[k + 1]
        box = [x0 + a, top, b - a, bottom - top] if portrait else [PAD, y0 + a, right - PAD, b - a]
        head = [box[0], top, box[2], HEAD] if portrait else [PAD, box[1], SIDE, box[3]]
        text = wrap(name, head[2] - 24)
        if len(text) > (2 if portrait else 4):
            stop("lane '%s': the name is too long to fit; shorten it" % name)
        out["lanes"].append({"name": name, "text": text, "box": [round(v, 1) for v in box], "head": [round(v, 1) for v in head], "shade": k % 2,
                             "outside": name in outside, "apart": k > 0 and name != lanes[k - 1] and (name in outside or lanes[k - 1] in outside)})
    number = 0
    for n in sorted(nodes, key=lambda n: (round(plan.centre[n["id"]][1]), plan.centre[n["id"]][0])):
        t, i = n.get("type", "action"), n["id"]
        kind = t if t in ("start", "end", "fork", "join") else "failure" if n.get("exception") else "decision" if t == "decision" else "object" if n.get("object") else "step"
        cx, cy = place(*plan.centre[i])
        hc, ht = plan.half(i)
        hw, hh = (hc, ht) if portrait else (ht, hc)
        item = {"id": i, "type": t, "kind": kind, "label": n.get("label", ""), "lane": n["lane"], "box": [round(cx - hw, 1), round(cy - hh, 1), 2 * hw, 2 * hh]}
        if t == "gateway" or round_one(n):
            item["kind"], item["symbol"] = t, symbol(cx, cy, n)
            if item["label"] and t != "gateway":
                text = wrap(item["label"], 84 if portrait else 120, 12)
                if len(text) > 3 or max(map(len, text)) * 6.48 > (96 if portrait else 130):
                    stop("event '%s': the label is too long to fit (3 lines of about 13 characters); shorten it" % i)
                w = max(map(len, text)) * 6.48
                item["words"] = [round(v, 1) for v in ([cx + RING + 6, cy - 8 * len(text), w, 16 * len(text)] if portrait else [cx - w / 2, cy + RING + 5, w, 16 * len(text)])]
                item["symbol"]["text"] = text
        if t in ("action", "decision") and "small" not in n:
            number += kind != "object"                # an object is no step
            item["number"] = number if kind != "object" and spec.get("numbers", True) else 0
            size, width, most = (12, 98, 3) if t == "decision" else (13, NODE_W - 44, 2)
            text = wrap(item["label"], width, size)
            if len(text) > most and t == "action":    # a long label gets smaller type; longer than that is refused, never cut
                size, most, text = 11, 3, wrap(item["label"], NODE_W - 40, 11)
            if len(text) > most or max(map(len, text)) * size * 0.54 > width + 24:
                stop("%s '%s': the label is too long to fit (about %d characters at most); shorten it" % ("decision" if t == "decision" else "step", i, 40 if t == "decision" else 60))
            if n.get("many") or n.get("task") in ("call", "sub"):
                if len(text) > 2:
                    stop("step '%s': the label leaves no room for the sign below it; shorten it" % i)
            if n.get("task") == "call":
                item["thick"] = True
            item["text"], item["size"] = text, size
        out["nodes"].append(item)
    failed = {n["id"] for n in out["nodes"] if n["kind"] == "failure"}
    lane_of = {n["id"]: n["lane"] for n in nodes}
    for p in plan.paths:
        e = p["edge"]
        if "attached" in e:
            out["attached"].append(dict(symbol(*place(*p["points"][0]), e["attached"], "edge"), host=e["from"], label=e["label"]))
        a, b = lane_of[e["from"]], lane_of[e["to"]]
        out["lines"].append({"message": bool(e.get("message")), "from": e["from"], "to": e["to"], "label": e.get("label", ""), "failure": e["to"] in failed, "points": [list(place(*q)) for q in p["points"]]})
    signs = [m for item in out["nodes"] for n in nodes if n["id"] == item["id"] for m in marks(n, item["box"], any(abs(a["circles"][0][0] - item["box"][0] - NODE_W / 2) + abs(a["circles"][0][1] - item["box"][1] - NODE_H) < 20 for a in out["attached"]))]
    if signs:
        out["marks"] = signs
    labels(out)
    return out


def labels(d):
    """Put each outcome on its own line, near the decision, clear of steps, other lines and other outcomes."""
    hit = lambda a, b, m=0: a[0] < b[0] + b[2] + m and b[0] < a[0] + a[2] + m and a[1] < b[1] + b[3] + m and b[1] < a[1] + a[3] + m
    boxes = [n["box"] for n in d["nodes"]] + [n["words"] for n in d["nodes"] if "words" in n] + [[s["circles"][0][0] - 14, s["circles"][0][1] - 14, 28, 28] for s in d["attached"]]
    segs = [(k, [min(a[0], b[0]), min(a[1], b[1]), abs(a[0] - b[0]), abs(a[1] - b[1])]) for k, l in enumerate(d["lines"]) for a, b in zip(l["points"], l["points"][1:])]
    put = []
    for k, l in enumerate(d["lines"]):
        if not l["label"]:
            continue
        w, spots, gone = len(l["label"]) * 6.7 + 16, [], 0
        pts = l["points"]
        for n, (a, b) in enumerate(zip(pts, pts[1:])):
            long = abs(a[0] - b[0]) + abs(a[1] - b[1])
            need = (w if a[1] == b[1] else LABEL_H) / 2
            s = need + 6
            stop_at = long - need - (12 if n == len(pts) - 2 else 6)
            while s <= stop_at + 0.1:
                f = s / long
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                spots.append((gone + s, [round(x - w / 2, 1), round(y - LABEL_H / 2, 1), round(w, 1), LABEL_H]))
                s += 4
            gone += long + 10
        def bad(b):
            return 100 * sum(hit(b, x, 2) for x in boxes) + 60 * sum(hit(b, x, 4) for x in put) + 20 * sum(m != k and hit(b, s, 2) for m, s in segs)
        if not spots:
            a, b = pts[0], pts[1]
            spots = [(0, [round((a[0] + b[0]) / 2 + 6, 1), round((a[1] + b[1]) / 2 - LABEL_H / 2, 1), round(w, 1), LABEL_H])]
        gone, box = min(spots, key=lambda s: (bad(s[1]) + s[0] / 10, s[0]))
        if bad(box):
            sys.stderr.write("warning: the outcome '%s' of %s has no clear place; look at it\n" % (l["label"], l["from"]))
        l["at"] = box
        put.append(box)


def text_block(x, y, lines, size=13, weight=400, fill="", anchor="middle"):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2 + size * 0.36
    return "".join('<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="%s">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, anchor, escape(t)) for i, t in enumerate(lines))


def bend(points, r=10):
    """A path with rounded corners."""
    d = "M%.1f %.1f" % tuple(points[0])
    for (ax, ay), (bx, by), (cx, cy) in zip(points, points[1:], points[2:]):
        l1, l2 = max(abs(bx - ax) + abs(by - ay), 0.01), max(abs(cx - bx) + abs(cy - by), 0.01)
        q = min(r, l1 / 2, l2 / 2)
        d += "L%.1f %.1fQ%.1f %.1f %.1f %.1f" % (bx - (bx - ax) / l1 * q, by - (by - ay) / l1 * q, bx, by, bx + (cx - bx) / l2 * q, by + (cy - by) / l2 * q)
    return d + "L%.1f %.1f" % tuple(points[-1])


def drawn(s):
    """An event or a gateway as SVG."""
    ink = C["failureline" if s["red"] else "ink"]
    paint = lambda full: C["paper"] if full == "paper" else ink
    circle = lambda c: '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (c[0], c[1], c[2], ink if c[5] else C["paper"], ink, c[3], ' stroke-dasharray="4 2.5"' if c[4] else "")
    shape = lambda p, closed, full: '<path d="M%s%s" fill="%s" stroke="%s" stroke-width="1.2" stroke-linejoin="round"/>' % (
        "L".join("%s %s" % tuple(q) for q in p), "z" if closed else "", (ink if full else C["paper"]) if closed else "none", paint(full))
    parts = [shape(*x) for x in s["shapes"]]
    if s["circles"] and len(s["shapes"]) and len(s["shapes"][0][0]) == 4 and s["shapes"][0][0][0][0] == s["circles"][0][0] - GATE:
        return parts[0] + "".join(map(circle, s["circles"])) + "".join(parts[1:])
    return "".join(map(circle, s["circles"])) + "".join(parts)


def svg(d, on_page=False):
    w, h = d["width"], d["height"]
    font = "%s, 'Helvetica Neue', Arial, sans-serif" % d["font"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s" role="img" aria-label="%s">' % (w, h, w, h, escape(font), escape(d["title"] or "Process")),
           "<defs>%s<clipPath id=\"pool\"><rect x=\"%s\" y=\"%s\" width=\"%s\" height=\"%s\" rx=\"12\"/></clipPath></defs>" % ("".join(
               '<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 .8L10 5L0 9.2z" fill="%s"/></marker>' % (i, c)
               for i, c in (("arrow", C["line"]), ("arrow-failure", C["failureline"]))) + ("" if not any(l["message"] for l in d["lines"]) else
               '<marker id="message-end" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1L9 5L1 9z" fill="%s" stroke="%s"/></marker>'
               '<marker id="message-start" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><circle cx="5" cy="5" r="4" fill="%s" stroke="%s"/></marker>'
               % (C["paper"], C["line"], C["paper"], C["line"])), *d["pool"]),
           "" if on_page else '<rect width="100%%" height="100%%" fill="%s"/>' % C["paper"]]
    if d["title"]:
        out.append('<text x="%d" y="%d" font-size="20" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, PAD + 16, C["ink"], escape(d["title"])))
    if d["subtitle"]:
        out.append('<text x="%d" y="%d" font-size="13" fill="%s">%s</text>' % (PAD, PAD + 38, C["muted"], escape(d["subtitle"])))
    out.append('<g clip-path="url(#pool)">')
    rect = lambda b, fill: '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (*b, fill)
    for l in d["lanes"]:
        out += [rect(l["box"], C["lane%d" % (l["shade"] + 1)]), rect(l["head"], C["muted" if l["outside"] else "head"])]
    for l in d["lanes"][1:]:
        x, y, bw, bh = l["box"]
        hx, hy, hw, hh = l["head"]
        for end, color in (((x, y + bh) if d["portrait"] else (x + bw, y), C["edge"]), ((hx, hy + hh) if d["portrait"] else (hx + hw, hy), C["headline"])):
            out.append('<path d="M%s %sL%s %s" stroke="%s"/>' % (x, y, *end, color))
        if l["apart"]:                                # two pools, not two lanes of one
            out.append(rect([x - 4, y, 8, bh] if d["portrait"] else [x, y - 4, bw, 8], C["edge"]))
    out.append("</g>")
    out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="12" fill="none" stroke="%s"/>' % (*d["pool"], C["edge"]))
    for l in d["lanes"]:
        x, y, bw, bh = l["head"]
        out.append(text_block(x + bw / 2, y + bh / 2, l["text"], 13, 600, C["paper"]))
    for l in d["lines"]:
        if l["message"]:
            out.append('<path class="line" data-from="%s" data-to="%s" d="%s" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="6 4" marker-start="url(#message-start)" marker-end="url(#message-end)"/>'
                       % (escape(l["from"]), escape(l["to"]), bend(l["points"]), C["line"]))
            continue
        out.append('<path class="line" data-from="%s" data-to="%s" d="%s" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#%s)"/>'
                   % (escape(l["from"]), escape(l["to"]), bend(l["points"]), C["failureline" if l["failure"] else "line"], "arrow-failure" if l["failure"] else "arrow"))
    for n in d["nodes"]:
        x, y, bw, bh = n["box"]
        cx, cy, k = x + bw / 2, y + bh / 2, n["kind"]
        out.append('<g class="node" data-id="%s">' % escape(n["id"]))
        if "symbol" in n:
            out.append(drawn(n["symbol"]))
            if "words" in n:
                wx, wy, ww, wh = n["words"]
                out.append(text_block(wx if d["portrait"] else cx, wy + wh / 2, n["symbol"]["text"], 12, 600, C["ink"], "start" if d["portrait"] else "middle"))
        elif k == "start":
            out.append('<circle cx="%s" cy="%s" r="10" fill="%s"/>' % (cx, cy, C["ink"]))
        elif k == "end":
            out.append('<circle cx="%s" cy="%s" r="10.2" fill="%s" stroke="%s" stroke-width="1.6"/><circle cx="%s" cy="%s" r="6" fill="%s"/>' % (cx, cy, C["paper"], C["ink"], cx, cy, C["ink"]))
        elif k in ("fork", "join"):
            out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="%s"/>' % (x, y, bw, bh, C["ink"]))
        else:
            look = 'fill="%s" stroke="%s" stroke-width="%s"%s' % (C[k], C[k + "line"], "3.5" if n.get("thick") else "1.5", ' stroke-dasharray="5 3"' if k == "failure" else "")
            if on_page and n["number"]:
                out.append('<a href="#step-%d">' % n["number"])
            if n["type"] == "decision":
                out.append('<path d="M%s %sL%s %sL%s %sL%s %sz" stroke-linejoin="round" %s/>' % (x, cy, cx, y, x + bw, cy, cx, y + bh, look))
            else:
                out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%d" %s/>' % (x, y, bw, bh, 3 if k == "object" else 10, look))
            out.append(text_block(cx, cy, n["text"], n["size"], 700 if k == "object" else 600, C[k + "ink"]))
            if n["number"]:
                nx, ny = (x + 30, y + 14) if n["type"] == "decision" else (x + 9, y + 15)
                out.append('<text x="%s" y="%s" font-size="11" font-weight="600" fill="%s">%d</text>' % (nx, ny, C[k + "ink"], n["number"]))
            if on_page and n["number"]:
                out.append("</a>")
        out.append("</g>")
    for s in d["attached"] + d.get("marks", []):
        out.append('<g class="node" data-id="%s"><title>%s</title>%s</g>' % (escape(s["host"]), escape(s["label"]), drawn(s)))
    for l in d["lines"]:
        if l["label"]:
            x, y, bw, bh = l["at"]
            out.append('<g class="line" data-from="%s" data-to="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="%s" stroke="%s"/>' % (escape(l["from"]), escape(l["to"]), x, y, bw, bh, C["paper"], C["edge"])
                       + text_block(x + bw / 2, y + bh / 2, [l["label"]], 12, 600, C["failureink" if l["failure"] else "ink"]) + "</g>")
    if d["mark"]:                                     # opt-in: "mark": true in the description
        out.append('<text x="%d" y="%d" font-size="11" font-weight="600" letter-spacing="0.6" fill="%s" text-anchor="end">xnm</text>' % (w - PAD, h - 11, C["muted"]))
    return "\n".join(out + ["</svg>"])


def draw(spec):
    return svg(layout(spec))


def page(spec):
    """One HTML file: the diagram, and its steps as a table that says the same in words."""
    spec = prepare(spec)
    d, words, given = layout(spec), dict(WORDS, **spec.get("words", {})), {n["id"]: n for n in spec["nodes"]}
    d["title"], title, d["subtitle"], sub = "", d["title"], "", d["subtitle"]
    cut = d["pool"][1] - 1                            # the page carries the title, so the picture begins with the lanes
    picture = svg(d, True).replace('height="%d" viewBox="0 0 %d %d"' % (d["height"], d["width"], d["height"]), 'height="%d" viewBox="%d %d %d %d"' % (d["pool"][3] + 2, PAD - 1, cut, d["pool"][2] + 2, d["pool"][3] + 2), 1)
    picture = picture.replace('width="%d"' % d["width"], 'width="%d"' % (d["pool"][2] + 2), 1).replace('aria-label="Process"', 'aria-label="%s"' % escape(title or "Process"), 1)
    names = {n["id"]: n for n in d["nodes"]}

    def then(i, seen=()):
        found = []
        for e in spec["edges"]:
            if e["from"] != i:
                continue
            t, before = names[e["to"]], escape(e["label"]) + ": " if e.get("label") else ""
            if t.get("number"):
                found.append('<span class="then">%s<a href="#step-%d">%d</a></span>' % (before, t["number"], t["number"]))
            elif t["kind"] == "object" and e["to"] not in seen:
                found.append(before + escape(t["label"]) + ", " + then(e["to"], (*seen, i)))
            elif t["type"] == "end":
                found.append(before + escape(t["label"] or words["end"]))
            elif t["kind"] == "event" and t["label"] and e["to"] not in seen:
                found.append(before + escape(t["label"]) + ", " + then(e["to"], (*seen, i)))
            elif e["to"] not in seen:                 # a bar has no row: name what comes after it
                found.append(before + then(e["to"], (*seen, i)))
        return " ".join(found)
    more = [k for k in DETAILS if any(n.get(k) for n in spec["nodes"])]
    rows = []
    for n in d["nodes"]:
        if n.get("number"):
            cells = [str(n["number"]), escape(n["lane"]), '<span class="kind %s"></span>%s' % (n["kind"], escape(n["label"])), then(n["id"])] + [escape(str(given[n["id"]].get(k, ""))) for k in more]
            heads = [words["no"], words["who"], words["step"], words["next"]] + [words[k] for k in more]
            rows.append('<tr id="step-%d">%s</tr>' % (n["number"], "".join('<td data-head="%s">%s</td>' % (escape(h), c) for h, c in zip(heads, cells) if c or h != words["next"])))
    table = '<h2>%s</h2>\n<table><thead><tr>%s</tr></thead>\n<tbody>%s</tbody></table>' % (escape(words["steps"]), "".join("<th scope=\"col\">%s</th>" % escape(h) for h in heads), "\n".join(rows)) if rows else ""
    code = (pathlib.Path(__file__).resolve().parent / "swimlane_page.html").read_text(encoding="utf-8")
    fill = dict(C, lang=escape(spec.get("lang", "en")), title=escape(title or "Process"), subtitle=escape(sub), font=escape(d["font"]), hint=escape(words["hint"]) if rows else "", picture=picture, table=table)
    return re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)], code)


def figma(spec):
    """The code for a Figma design file: figma_swimlane.js with this drawing in it."""
    code = (pathlib.Path(__file__).resolve().parent / "figma_swimlane.js").read_text(encoding="utf-8")
    d = layout(spec)
    for item in d["nodes"] + d["lanes"]:              # Figma breaks the lines itself
        item.pop("text", None)
        item.pop("lane", None)
    model = json.dumps(dict(d, colors=C), ensure_ascii=False, separators=(",", ":"))
    code = code.replace("/*MODEL*/null", re.sub(r"(?<=\d)\.0(?=[,\]}])", "", model), 1)
    if len(code) > 50000:
        stop("the code is too long for one call (50 000 characters); split the process")
    return code


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        process = json.load(fh)
    kind = pathlib.Path(sys.argv[2]).suffix
    if kind == ".bpmn":
        from bpmn_file import write
        made = write(process)
    else:
        made = {".js": figma, ".html": page}.get(kind, draw)(process)
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(made)
    print("wrote", sys.argv[2])
    for item in layout(process)["nodes"]:
        if item.get("number"):
            print("%d\t%s\t%s" % (item["number"], item["lane"], item["label"]))
    try:                                              # the drawing is done; this only says what is wrong with the flow
        from process_check import report
        print("\n".join(report(prepare(process))[0]))
    except ImportError:
        print("flow: not checked, process_check.py is not beside this script")
