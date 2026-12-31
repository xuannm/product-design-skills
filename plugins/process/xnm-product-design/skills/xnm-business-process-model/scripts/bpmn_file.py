#!/usr/bin/env python3
"""Write a process as a BPMN 2.0 file (.bpmn) with its picture, so that other BPMN tools can open it and go on working.

Usage:  python swimlane.py process.json process.bpmn        (this module is called by swimlane.py)

The lanes are rows here, whatever the drawing has: many tools know no other way. The file is marked as not executable: it holds no
expressions, forms or service addresses, and what the step table says stands as documentation of each element.
From an activity diagram: a bar becomes a parallel gateway, a decision an exclusive gateway, and the end a plain end, or one that
terminates where process_check.py finds that it cuts other work off.
Not in the file: data objects (named when writing, and as documentation of the steps beside them), the steps inside a sub-process
or a called process, colours.
"""
import re
import sys
from xml.sax.saxutils import escape, quoteattr

import swimlane
from process_check import check, is_bpmn

KEEP = ("input", "output", "system", "rule", "time", "until", "key", "note")
TASK = {"user": "userTask", "service": "serviceTask", "rule": "businessRuleTask", "send": "sendTask", "receive": "receiveTask", "manual": "manualTask",
        "script": "scriptTask", "call": "callActivity", "sub": "subProcess"}
SPACES = ('xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL" xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
          'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')


def ready(spec):
    """The process as BPMN has it: gateways for bars and decisions, events for start and end, no data objects, outer pools above or below ours."""
    spec = swimlane.prepare(spec)
    cut = not is_bpmn(spec) and any(kind == "cut off" for kind, _ in check(spec)[0])
    things = {n["id"]: n for n in spec["nodes"] if n.get("object")}
    about, nodes, edges = {}, [], [dict(e) for e in spec["edges"]]
    for i, n in things.items():
        ins, outs = [e for e in edges if e["to"] == i], [e for e in edges if e["from"] == i]
        for e, way in [(e["from"], "writes") for e in ins] + [(e["to"], "reads") for e in outs]:
            about.setdefault(e, []).append("%s: %s" % (way, n.get("label", i)))
        edges = [e for e in edges if i not in (e["from"], e["to"])]
        for a in ins:                                 # the work goes on past the object, unless a line beside it does that already
            for b in outs:
                if not any(e["from"] == a["from"] and e["to"] == b["to"] for e in edges):
                    if any(e["from"] == a["from"] for e in edges) and any(e["to"] == b["to"] for e in edges):
                        continue
                    edges.append(dict(a, to=b["to"]))
    for n in spec["nodes"]:
        if n["id"] in things:
            continue
        n, t = dict(n), n.get("type", "action")
        if t in ("fork", "join"):
            n.update(type="gateway", gate="parallel")
        elif t == "decision":
            n["small"] = True
        elif t in ("start", "end") and "event" not in n:
            n["event"] = "terminate" if t == "end" and cut else "none"
        n["about"] = about.get(n["id"], [])
        nodes.append(n)
    outside = spec.get("outside", [])
    ours = [k for k, l in enumerate(spec["lanes"]) if l not in outside]
    first = ours[0] if ours else 0
    lanes = [l for k, l in enumerate(spec["lanes"]) if l in outside and k < first] + [spec["lanes"][k] for k in ours] + [l for k, l in enumerate(spec["lanes"]) if l in outside and k > first]
    return dict(spec, lanes=lanes, nodes=nodes, edges=edges, orientation="landscape", numbers=False), sorted(n.get("label", i) for i, n in things.items())


def write(spec):
    spec, left = ready(spec)
    if left:
        sys.stderr.write("not in the .bpmn file as symbols: the data objects %s; the steps beside them name them\n" % ", ".join(left))
    # swimlane.layout reads the file again: give it the events on the edges back as they were
    on = {e["attached"]["id"]: e["attached"] for e in spec["edges"] if "attached" in e}
    back = lambda e: {k: v for k, v in dict(e, **({"from": e["attached"]["id"]} if "attached" in e else {}), **({"to": e["into"]} if "into" in e else {})).items() if k not in ("attached", "into", "message")}
    d = swimlane.layout(dict(spec, nodes=spec["nodes"] + list(on.values()), edges=[back(e) for e in spec["edges"]]))
    nodes, outside = {n["id"]: n for n in spec["nodes"]}, spec.get("outside", [])
    place = {n["id"]: n for n in d["nodes"]}
    used, ids = set(), {}

    def name(key, start):
        """An id that XML allows, the same each time the file is written."""
        if key not in ids:
            base = "%s_%s" % (start, re.sub(r"\W", "_", str(key[-1]), flags=re.ASCII))
            got, k = base, 2
            while got in used:
                got, k = "%s_%d" % (base, k), k + 1
            used.add(got)
            ids[key] = got
        return ids[key]
    node = lambda i: name(("n", i), "Node")
    called = lambda n: " name=%s" % quoteattr(n["label"]) if n.get("label") else ""
    roots = {}                                        # messages, errors, signals, escalations: one for each name

    def root(kind, label):
        if (kind, label) not in roots:
            roots[kind, label] = name((kind, label), kind.capitalize())
        return roots[kind, label]

    def trigger(n):
        kind, label = n.get("event", "none"), n.get("label", "")
        if kind == "none":
            return ""
        i = name(("def", n["id"]), "Definition")
        if kind == "condition":
            return '<conditionalEventDefinition id="%s"><condition xsi:type="tFormalExpression">%s</condition></conditionalEventDefinition>' % (i, escape(label))
        if kind == "timer":
            return '<timerEventDefinition id="%s"/>' % i
        if kind in ("message", "error", "signal", "escalation") and label:
            return '<%sEventDefinition id="%s" %sRef="%s"/>' % (kind, i, kind, root(kind, label))
        return '<%s id="%s"/>' % ({"compensation": "compensateEventDefinition"}.get(kind, kind + "EventDefinition"), i)

    def notes(n):
        text = ["%s: %s" % (k, n[k]) for k in KEEP if n.get(k)] + n.get("about", [])
        return "<documentation>%s</documentation>" % escape("\n".join(text)) if text else ""

    pool, lines = [dict(l) for l in d["lines"]], []      # layout has its own order of the lines: find each by its ends
    for e in spec["edges"]:
        k = next(k for k, l in enumerate(pool) if l and l["from"] == e["from"] and l["to"] == e["to"] and l["label"] == e.get("label", "") and l["message"] == bool(e.get("message")))
        lines.append((e, pool[k], name(("l", len(lines)), "Flow")))
        pool[k] = None
    undo = {e["to"] for e, _, _ in lines if e.get("attached", {}).get("event") == "compensation"}
    mine = [l for l in spec["lanes"] if l not in outside]
    pools = ([(None, mine)] if mine else []) + [(l, [l]) for l in outside]
    title = spec.get("title") or "Process"
    process, shapes = [], []
    boxes = {l["name"]: l["box"] for l in d["lanes"]}
    shape = lambda i, of, b, more="", label="": '<bpmndi:BPMNShape id="%s" bpmnElement="%s"%s><dc:Bounds x="%s" y="%s" width="%s" height="%s"/>%s</bpmndi:BPMNShape>' % (i, of, more, *(round(v, 1) for v in b), label)
    bounds = lambda b: '<bpmndi:BPMNLabel><dc:Bounds x="%s" y="%s" width="%s" height="%s"/></bpmndi:BPMNLabel>' % tuple(round(v, 1) for v in b)
    people = []
    for p, lanes in pools:
        x, y, w, _ = boxes[lanes[0]]
        h = boxes[lanes[-1]][1] + boxes[lanes[-1]][3] - y
        here, party = name(("p", p), "Process"), name(("party", p), "Participant")
        people.append('<participant id="%s" name=%s processRef="%s"/>' % (party, quoteattr(p or title), here))
        gap = 6 if len(pools) > 1 else 0
        shapes.append(shape(party + "_di", party, (x, y + gap, w, h - 2 * gap), ' isHorizontal="true"'))
        own = [n for n in spec["nodes"] if n["lane"] in lanes]
        flows = [(e, l, i) for e, l, i in lines if not e.get("message") and nodes[e["from"]]["lane"] in lanes]
        body = []
        if p is None:
            row = []
            for k, lane in enumerate(lanes):
                i = name(("lane", lane), "Lane")
                refs = [node(n["id"]) for n in own if n["lane"] == lane] + [node(b) for b, n in on.items() if nodes[n["on"]]["lane"] == lane]
                row.append('<lane id="%s" name=%s>%s</lane>' % (i, quoteattr(lane), "".join("<flowNodeRef>%s</flowNodeRef>" % q for q in refs)))
                bx, by, bw, bh = boxes[lane]
                top, low = by + (gap if k == 0 else 0), by + bh - (gap if k == len(lanes) - 1 else 0)
                shapes.append(shape(i + "_di", i, (bx + 30, top, bw - 30, low - top), ' isHorizontal="true"'))
            body.append('<laneSet id="%s">%s</laneSet>' % (name(("set", p), "LaneSet"), "".join(row)))
        for n in own:
            i, t = node(n["id"]), n.get("type", "action")
            ins = "".join("<incoming>%s</incoming>" % f for e, _, f in flows if e["to"] == n["id"] and e.get("attached", {}).get("event") != "compensation")
            outs = "".join("<outgoing>%s</outgoing>" % f for e, _, f in flows if e["from"] == n["id"] and "attached" not in e)
            head, look, label = "", "", ""
            if t in ("start", "end"):
                tag, inner = t + "Event", trigger(n)
            elif t == "event":
                thrown = n.get("send") or n["event"] == "none"
                tag, inner = "intermediateThrowEvent" if thrown else "intermediateCatchEvent", trigger(n)
            elif t == "gateway" or t == "decision":
                gate = n.get("gate", "exclusive")
                tag, inner = {"event": "eventBasedGateway"}.get(gate, gate + "Gateway"), ""
                look = ' isMarkerVisible="true"' if gate == "exclusive" else ""
            else:
                tag, inner = TASK.get(n.get("task"), "task"), ""
                head = ' isForCompensation="true"' if n["id"] in undo else ""
                look = ' isExpanded="false"' if n.get("task") == "sub" else ""
                if n.get("many"):
                    enough = str(n.get("until", "all"))
                    inner = '<multiInstanceLoopCharacteristics isSequential="%s">%s</multiInstanceLoopCharacteristics>' % (
                        str(n["many"] == "one by one").lower(), "" if enough.lower() == "all" else '<completionCondition xsi:type="tFormalExpression">%s</completionCondition>' % escape(enough))
            body.append("<%s id=\"%s\"%s%s>%s%s%s%s</%s>" % (tag, i, called(n), head, notes(n), ins, outs, inner, tag))
            box = place[n["id"]]["box"]
            if "words" in place[n["id"]]:
                a, b, w, h = place[n["id"]]["words"]
                label = bounds((a - 10, b, w + 20, h))
            elif t == "decision":
                rows = swimlane.wrap(n.get("label", ""), 110, 12)      # above the line that comes in, left of one that goes up
                wide = max(map(len, rows)) * 6.5 + 8
                label = bounds((box[0] + 16 - wide, box[1] - 10 - 14 * len(rows), wide, 14 * len(rows)))
            shapes.append(shape(i + "_di", i, box, look, label))
        for b, n in on.items():
            if nodes[n["on"]]["lane"] in lanes:
                outs = "".join("<outgoing>%s</outgoing>" % f for e, _, f in flows if e.get("attached", {}).get("id") == b and n["event"] != "compensation")
                body.append('<boundaryEvent id="%s"%s cancelActivity="%s" attachedToRef="%s">%s%s%s</boundaryEvent>' % (
                    node(b), called(n), "false" if n.get("goes_on") else "true", node(n["on"]), notes(n), outs, trigger(n)))
                (cx, cy), (tx, ty) = next(l["points"][:2] for e, l, _ in lines if e.get("attached", {}).get("id") == b)
                words = swimlane.wrap(n["label"], 92, 12)
                wide, high = max(map(len, words)) * 6.5 + 8, 14 * len(words)      # outside the step, beside the line
                shapes.append(shape(node(b) + "_di", node(b), (cx - 18, cy - 18, 36, 36), "", bounds((cx - 20 - wide if tx < cx else cx + 20, cy - 20 - high if ty < cy else cy + 20, wide, high))))
        last = []
        for e, l, i in flows:
            a = node(e["attached"]["id"]) if "attached" in e else node(e["from"])
            if e.get("attached", {}).get("event") == "compensation":
                last.append('<association id="%s" associationDirection="One" sourceRef="%s" targetRef="%s"/>' % (i, a, node(e["to"])))
            else:
                text = "" if "attached" in e or not e.get("label") else " name=%s" % quoteattr(e["label"])
                body.append('<sequenceFlow id="%s"%s sourceRef="%s" targetRef="%s"/>' % (i, text, a, node(e["to"])))
        process.append('<process id="%s" name=%s isExecutable="false">%s</process>' % (here, quoteattr(p or title), "\n".join(body + last)))
    post, wires = [], []
    for e, l, i in lines:
        if e.get("message"):
            text = e.get("label") or ""
            post.append('<messageFlow id="%s"%s sourceRef="%s" targetRef="%s"/>' % (i, " name=%s" % quoteattr(text) if text else "", node(e["from"]), node(e.get("into", e["to"]))))
        points = list(l["points"])
        if e.get("into"):                             # drawn to the step; here to the event on its edge
            at = next(m["points"][0] for f, m, _ in lines if f.get("attached", {}).get("id") == e["into"])
            points = points[:-1] + [[points[-2][0], at[1] + 18 if points[-2][1] > at[1] else at[1] - 18]] + [[at[0], at[1] + 18 if points[-2][1] > at[1] else at[1] - 18]] if len(points) > 1 else points
        if "attached" in e:                           # the line leaves the rim of the event, not its middle
            (ax, ay), (bx, by) = points[0], points[1]
            points[0] = [ax + 18 * ((bx > ax) - (bx < ax)), ay + 18 * ((by > ay) - (by < ay))]
        at = ""
        if l.get("at") and "attached" not in e:       # beside the line: other tools put no paper behind the words
            x, y, w, h = l["at"]
            cx, cy = x + w / 2, y + h / 2
            level = any(a[1] == b[1] and abs(a[1] - cy) < 2 and min(a[0], b[0]) <= cx <= max(a[0], b[0]) for a, b in zip(points, points[1:]))
            at = bounds((x, cy - 18, w, 14) if level else (cx + 4, cy - 7, w, 14))
        wires.append('<bpmndi:BPMNEdge id="%s_di" bpmnElement="%s">%s%s</bpmndi:BPMNEdge>' % (i, i, "".join('<di:waypoint x="%s" y="%s"/>' % tuple(round(v, 1) for v in q) for q in points), at))
    heads = ['<%s id="%s" name=%s/>' % (kind, i, quoteattr(label)) for (kind, label), i in roots.items()]
    talk = name(("talk",), "Collaboration")
    return '\n'.join(['<?xml version="1.0" encoding="UTF-8"?>',
                      '<definitions %s id="Definitions_1" targetNamespace="http://bpmn.io/schema/bpmn" exporter="swimlane.py" exporterVersion="1">' % SPACES] + heads +
                     ['<collaboration id="%s">%s%s</collaboration>' % (talk, "".join(people), "".join(post))] + process +
                     ['<bpmndi:BPMNDiagram id="Diagram_1" name=%s><bpmndi:BPMNPlane id="Plane_1" bpmnElement="%s">' % (quoteattr(title), talk)] + shapes + wires +
                     ["</bpmndi:BPMNPlane></bpmndi:BPMNDiagram>", "</definitions>", ""])
