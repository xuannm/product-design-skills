#!/usr/bin/env python3
"""Draw a UML state machine diagram as SVG from a small JSON description.

Usage:  python state_diagram.py machine.json machine.svg

The JSON file:
{
  "title": "Refund: life cycle",
  "subtitle": "Business view · v0.2 · 2026-01-15",              (optional)
  "states": [
    {"id": "requested", "name": "Requested"},
    {"id": "approved",  "name": "Approved"},
    {"id": "paid",      "name": "Paid", "final": true},
    {"id": "refused",   "name": "Refused", "final": true, "exception": true}
  ],
  "initial": "requested",
  "transitions": [
    {"from": "requested", "to": "approved", "label": "agent approves [within 30 days]"},
    {"from": "requested", "to": "refused",  "label": "agent refuses [outside policy]"},
    {"from": "approved",  "to": "paid",     "label": "payment confirmed"}
  ]
}
"initial" names the state the object starts in (the start dot is drawn before it); "final": true marks an end state (an end
marker is drawn after it, so a final state should have no transition leaving to the right);
"exception": true draws a state with a dashed red outline. A transition whose "from" and "to" are the same is drawn as a loop.

Layout: by default the diagram is portrait and reads from top to bottom, so that a long life cycle stays readable on a tall
page or a phone screen instead of stretching sideways; add "orientation": "landscape" to read from left to right. A state's
place along the reading direction is the length of the longest path that reaches it. List the transitions of the normal path
first: a state is placed in line with the first transition that reaches it, so the normal path stays on one straight line and
the exceptions branch off to its side. Lines are routed at right angles around the states.
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
Only the Python standard library is used.
"""
import heapq
import json
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#111827", "#4B5563", "#1F2937"
FILL, STROKE, AINK = "#9BD3F7", "#3E6E8E", "#1F3B52"
EFILL, ESTROKE, EINK = "#8FD6C4", "#1F2937", "#111827"     # a final state that is not a failure
XFILL, XSTROKE, XINK = "#F9B9B7", "#B91C1C", "#7F1D1D"
NODE_W, NODE_H, GAP, ROW_H, PAD, TOP = 136, 50, 200, 112, 28, 70
KV, KH = 3, 2          # routing channels in each gap between columns, and between rows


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


def text_block(x, y, lines, size=13, weight=400, fill=INK, anchor="middle"):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2
    return "".join('<text x="%.1f" y="%.1f" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s" dominant-baseline="central">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, anchor, escape(t)) for i, t in enumerate(lines))


def ranks(nodes, edges):
    """Column of each node: longest path from a source, ignoring edges that go back (loops)."""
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
    indeg = {n["id"]: 0 for n in nodes}
    for e in edges:
        indeg[e["to"]] += 1
    for n in nodes:                                   # sources first, then anything a loop hides
        if indeg[n["id"]] == 0 and n["id"] not in state:
            visit(n["id"])
    for n in nodes:
        if n["id"] not in state:
            visit(n["id"])
    rank = {n["id"]: 0 for n in nodes}
    for _ in range(len(nodes)):
        changed = False
        for e in edges:
            if (e["from"], e["to"]) in back:
                continue
            if rank[e["to"]] < rank[e["from"]] + 1:
                rank[e["to"]] = rank[e["from"]] + 1
                changed = True
        if not changed:
            break
    return rank, back


def a_star(grid_w, grid_h, blocked, used, crossed, src, dst, exits, entries):
    """Search on the routing grid. A state is (point, direction); the goal is dst entered in an allowed direction.
    Sharing a segment with another line costs most, crossing one costs less, a bend costs a little."""
    DIRS = {"R": (1, 0), "L": (-1, 0), "D": (0, 1), "U": (0, -1)}
    allowed_in = dict(entries)
    heap, seen, count = [], {}, 0
    for d, pen in exits:
        heapq.heappush(heap, (pen, count, src, d, [src]))
        count += 1
    while heap:
        cost, _, p, d, path = heapq.heappop(heap)
        if p == dst and len(path) > 1:
            return path
        if seen.get((p, d), 1e9) <= cost:
            continue
        seen[(p, d)] = cost
        first = len(path) == 1
        for nd, (dx, dy) in DIRS.items():
            if first and nd != d:
                continue                               # leave the node in the chosen direction
            if not first and (dx, dy) == (-DIRS[d][0], -DIRS[d][1]):
                continue
            q = (p[0] + dx, p[1] + dy)
            if not (0 <= q[0] < grid_w and 0 <= q[1] < grid_h):
                continue
            step = 1 + (0 if (first or nd == d) else 3)
            if q == dst:
                if nd not in allowed_in:
                    continue
                step += allowed_in[nd]
            elif q in blocked:
                continue
            seg = (min(p, q), max(p, q))
            stub = p == src or q == dst                # the short piece that touches a state may be shared
            step += (2 if stub else SHARE) * used.get(seg, 0) + (4 if q in crossed and q != dst else 0)
            heapq.heappush(heap, (cost + step, count, q, nd, path + [q]))
            count += 1
    return None


SHARE = 40             # cost of running along a segment another line already uses


def draw(spec):
    states = {s["id"]: s for s in spec["states"]}
    trans = spec["transitions"]
    for t in trans:
        if t["from"] not in states or t["to"] not in states:
            sys.exit("transition %s -> %s names a state that does not exist" % (t["from"], t["to"]))
    initial = spec.get("initial") or spec["states"][0]["id"]
    if initial not in states:
        sys.exit("initial state '%s' does not exist" % initial)
    # the start dot and the end markers are drawn beside their states, outside the routing grid
    nodes = [dict(s, type="state") for s in spec["states"]]
    nodes.sort(key=lambda n: n["id"] != initial)
    edges = [t for t in trans if t["from"] != t["to"]]
    loops = [t for t in trans if t["from"] == t["to"]]
    rank, back = ranks(nodes, edges)
    # rows: a node takes the row of the first edge that reaches it, or the nearest free row below
    row, taken = {initial: 0}, {(rank[initial], 0)}
    order = [n["id"] for n in sorted(nodes, key=lambda n: rank[n["id"]])]
    first_pred = {}
    for e in edges:
        if (e["from"], e["to"]) not in back:
            first_pred.setdefault(e["to"], e["from"])
    for i in order:
        if i in row:
            continue
        want = row.get(first_pred.get(i), 0)
        r = want
        while (rank[i], r) in taken:
            r += 1
        row[i] = r
        taken.add((rank[i], r))
    n_cols, n_rows = max(rank.values()) + 1, max(row.values()) + 1
    # Orientation. Portrait (the default) reads top to bottom, so that a long life cycle fits a tall page or a phone screen;
    # landscape reads left to right. In both, "rank" is the place of a state along the reading direction.
    portrait = spec.get("orientation", "portrait") != "landscape"
    # a machine with many transitions for its states gets more room between the states, so that every label finds a free place
    busy = len([x for x in spec["transitions"] if x["from"] != x["to"]]) >= 1.5 * len(spec["states"])
    unit, gap_r, band = (NODE_H, 140 if busy else 108, NODE_W + (176 if busy else 116)) if portrait else (NODE_W, GAP, ROW_H)
    sp = 16 if portrait else 9                         # half the distance between the two channels that separate rows
    lead_in = 64                                       # room for the start dot before the first state

    def along(i, base):                                # a state position, or one of the KV channels in the gap before it
        c, k = divmod(i, KV + 1)
        start = base + lead_in + c * (unit + gap_r)
        if k == KV:
            return start + unit / 2
        if c == 0:
            return start - 14 * (KV - k)
        if c == n_cols:
            return start - gap_r + 62 + 14 * k
        return start - gap_r + gap_r * (k + 1) / (KV + 1)

    def across(j, base):                               # a row of states, or one of the KH channels before it
        rw, k = divmod(j, KH + 1)
        edge = base + rw * band
        if k == KH:
            return edge + band / 2
        if rw == 0:
            return edge + 6 + (sp + 3) * k
        if rw == n_rows:
            return edge - 9 - sp + (sp + 3) * k
        return edge - sp + 2 * sp * k
    x0, y0 = PAD, TOP + (26 if loops else 0)
    if portrait:
        gw, gh = n_rows * (KH + 1) + KH, n_cols * (KV + 1) + KV
        gp = {i: (row[i] * (KH + 1) + KH, rank[i] * (KV + 1) + KV) for i in row}
        x0, y0 = PAD + 26, TOP - 20
    else:
        gw, gh = n_cols * (KV + 1) + KV, n_rows * (KH + 1) + KH
        gp = {i: (rank[i] * (KV + 1) + KV, row[i] * (KH + 1) + KH) for i in row}

    def col_x(i):
        return across(i, x0) if portrait else along(i, x0)

    def gy(j):
        return along(j, y0) if portrait else across(j, y0)
    ra, aa = (1, 0) if portrait else (0, 1)            # index of the reading axis and of the other axis in a grid point
    step_ = (0, 1) if portrait else (1, 0)             # one grid step along the reading direction
    turn = {"R": "D", "L": "U", "D": "R", "U": "L"} if portrait else {"R": "R", "L": "L", "D": "D", "U": "U"}
    blocked = set(gp.values())
    for s in spec["states"]:                           # keep lines off the start dot and the end markers
        gx_, gy_ = gp[s["id"]]
        if s.get("final"):
            blocked.add((gx_ + step_[0], gy_ + step_[1]))
        if s["id"] == initial:
            blocked.update((gx_ - k * step_[0], gy_ - k * step_[1]) for k in range(1, KV + 1))
    long_side = lead_in + n_cols * (unit + gap_r) - gap_r + 62 + 14 * KV
    if portrait:
        width, height = int(x0 + n_rows * band + PAD + (150 if loops else 0)), int(y0 + long_side + PAD)
        width = max(width, int(len(spec.get("title", "")) * 9.5 + 2 * PAD))
    else:
        width, height = int(x0 + long_side + PAD), int(y0 + n_rows * band + PAD + 10)

    def half(i):
        return NODE_W / 2, NODE_H / 2
    used, crossed, paths = {}, set(), []
    for e in sorted(edges, key=lambda e: (abs(gp[e["to"]][0] - gp[e["from"]][0]) + abs(gp[e["to"]][1] - gp[e["from"]][1]))):
        a, b = gp[e["from"]], gp[e["to"]]
        down, up = (1, 6) if b[aa] > a[aa] else (6, 1) if b[aa] < a[aa] else (3, 3)   # leave towards the row of the target
        if b[ra] > a[ra]:
            exits, entries = [("R", 0), ("D", down), ("U", up)], [("R", 0), ("D", 1), ("U", 1)]
        elif b[ra] == a[ra]:
            exits, entries = [("D", down - 1), ("U", up - 1), ("R", 4)], [("D", 0), ("U", 0), ("L", 4)]
        else:
            exits, entries = [("D", 0), ("U", 0), ("L", 2)], [("U", 0), ("D", 0), ("L", 1)]
        exits = [(turn[d], c) for d, c in exits]       # written for left-to-right, turned for top-to-bottom
        entries = [(turn[d], c) for d, c in entries]
        path = a_star(gw, gh, blocked, used, crossed, a, b, exits, entries) or [a, b]
        for p, q in zip(path, path[1:]):
            seg = (min(p, q), max(p, q))
            used[seg] = used.get(seg, 0) + 1
        crossed.update(path[1:-1])
        paths.append((e, path))

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0.5 1L9.5 5L0.5 9z" fill="%s"/></marker></defs>' % LINE,
           '<rect width="100%" height="100%" fill="#FFFFFF"/>',
           '<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", "")))]
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))

    def side(p, q):
        return "R" if q[0] > p[0] else "L" if q[0] < p[0] else "D" if q[1] > p[1] else "U"

    def point(i, d, leaving):
        cx, cy = col_x(gp[i][0]), gy(gp[i][1])
        hw, hh = half(i)
        if d in "RL":
            return (cx + hw if (d == "R") == leaving else cx - hw, cy)
        return (cx, cy + hh if (d == "D") == leaving else cy - hh)
    # 1. where each line leaves and enters: one port per line on a side, so that two lines never share an end
    raw = []
    for e, path in paths:
        pts = [(col_x(p[0]), gy(p[1])) for p in path]
        raw.append([e, pts, side(path[0], path[1]), side(path[-2], path[-1])])
    ports = {}
    for k, (e, pts, d0, d1) in enumerate(raw):
        far0 = pts[-1][0] if d0 in "UD" else pts[-1][1]
        far1 = pts[0][0] if d1 in "UD" else pts[0][1]
        ports.setdefault((e["from"], d0), []).append((far0, k, "out"))
        enter = {"R": "L", "L": "R", "D": "U", "U": "D"}[d1]          # the side of the target that the line reaches
        ports.setdefault((e["to"], enter), []).append((far1, k, "in"))
    offset = {}
    for (node, sd), items in ports.items():
        span = (NODE_W - 44) if sd in "UD" else (NODE_H - 18)
        step = min(20, span / max(len(items) - 1, 1))
        for n, (_, k, end) in enumerate(sorted(items)):
            offset[(k, end)] = (n - (len(items) - 1) / 2) * step
    labels, drawn = [], []
    for k, (e, pts, d0, d1) in enumerate(raw):
        o0, o1 = offset[(k, "out")], offset[(k, "in")]
        ax0 = 0 if d0 in "UD" else 1                  # the coordinate that the port offset moves
        ax1 = 0 if d1 in "UD" else 1
        lead = 0
        while lead + 1 < len(pts) and abs(pts[lead + 1][ax0] - pts[0][ax0]) < 0.1:
            lead += 1
        trail = len(pts) - 1
        while trail - 1 >= 0 and abs(pts[trail - 1][ax1] - pts[-1][ax1]) < 0.1:
            trail -= 1
        if lead >= trail and ax0 == ax1:              # one straight run: both ends move together
            o1 = o0
        pts = [list(p) for p in pts]
        for n in range(0, lead + 1):
            pts[n][ax0] += o0
        for n in range(trail, len(pts)):
            if not (n <= lead and ax0 == ax1):
                pts[n][ax1] += o1
        pts = [tuple(p) for p in pts]
        sx, sy = point(e["from"], d0, True)
        ex, ey = point(e["to"], d1, False)
        pts[0] = (sx + o0, sy) if ax0 == 0 else (sx, sy + o0)
        pts[-1] = (ex + o1, ey) if ax1 == 0 else (ex, ey + o1)
        keep = [pts[0]]
        for i in range(1, len(pts) - 1):
            (ax, ay), (bx, by), (cx, cy) = keep[-1], pts[i], pts[i + 1]
            if not ((abs(ax - bx) < 0.1 and abs(bx - cx) < 0.1) or (abs(ay - by) < 0.1 and abs(by - cy) < 0.1)):
                keep.append(pts[i])
        keep.append(pts[-1])
        d = "M%.1f %.1f" % keep[0]
        for i in range(1, len(keep) - 1):
            (ax, ay), (bx, by), (cx, cy) = keep[i - 1], keep[i], keep[i + 1]
            r1 = min(8, (abs(bx - ax) + abs(by - ay)) / 2, (abs(cx - bx) + abs(cy - by)) / 2)
            ux, uy, vx, vy = bx - ax, by - ay, cx - bx, cy - by
            n1, n2 = max(abs(ux) + abs(uy), 0.01), max(abs(vx) + abs(vy), 0.01)
            d += " L%.1f %.1f Q%.1f %.1f %.1f %.1f" % (bx - ux / n1 * r1, by - uy / n1 * r1, bx, by, bx + vx / n2 * r1, by + vy / n2 * r1)
        d += " L%.1f %.1f" % keep[-1]
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linecap="round" marker-end="url(#arrow)"/>' % (d, LINE))
        drawn.append((e, keep))
    # 2. labels: every candidate place is scored; a label never sits on a state, on another label or on another line if a free place exists
    M = 4
    boxes = [(col_x(gp[i][0]) - NODE_W / 2 - M, gy(gp[i][1]) - NODE_H / 2 - M, col_x(gp[i][0]) + NODE_W / 2 + M, gy(gp[i][1]) + NODE_H / 2 + M) for i in gp]
    for s in spec["states"]:                           # the start dot and the end markers count as obstacles too
        cx, cy = col_x(gp[s["id"]][0]), gy(gp[s["id"]][1])
        if s["id"] == initial:
            boxes.append((cx - 12, cy - NODE_H / 2 - 56, cx + 12, cy - NODE_H / 2) if portrait else (cx - NODE_W / 2 - 56, cy - 12, cx - NODE_W / 2, cy + 12))
        if s.get("final"):
            boxes.append((cx - 14, cy + NODE_H / 2, cx + 14, cy + NODE_H / 2 + 56) if portrait else (cx + NODE_W / 2, cy - 14, cx + NODE_W / 2 + 56, cy + 14))
    for t in loops:                                    # the loop above a state and its label are obstacles as well
        cx, cy = col_x(gp[t["from"]][0]), gy(gp[t["from"]][1])
        boxes.append((cx + NODE_W / 2, cy - NODE_H / 2 - 30, cx + NODE_W / 2 + 170, cy + 4) if portrait else (cx - 33 - 90, cy - NODE_H / 2 - 44, cx - 33 + 90, cy - NODE_H / 2))
    vertical = [(p[0], min(p[1], q[1]), max(p[1], q[1]), id(keep)) for _, keep in drawn for p, q in zip(keep, keep[1:]) if abs(p[0] - q[0]) < 0.1]
    horizontal = [(p[1], min(p[0], q[0]), max(p[0], q[0]), id(keep)) for _, keep in drawn for p, q in zip(keep, keep[1:]) if abs(p[1] - q[1]) < 0.1]

    def cost(box, own):
        x1, y1, x2, y2 = box
        c = 100 * sum(1 for b in boxes if x1 < b[2] and b[0] < x2 and y1 < b[3] and b[1] < y2)
        c += 30 * sum(1 for x, lo, hi, owner in vertical if x1 < x < x2 and lo < y2 and y1 < hi)
        c += 30 * sum(1 for y, lo, hi, owner in horizontal if owner != own and y1 < y < y2 and lo < x2 and x1 < hi)
        if x1 < 4 or x2 > width - 4 or y1 < TOP - 14 or y2 > height - 14:
            c += 300
        return c
    undecided = 0
    for e, keep in sorted(drawn, key=lambda ek: -len(ek[0].get("label", ""))):
        if not e.get("label"):
            continue
        best = None
        runs = sorted(((abs(q[0] - p[0]) + abs(q[1] - p[1]), p, q) for p, q in zip(keep, keep[1:])), key=lambda s: -s[0])
        for rank_, (length, p, q) in enumerate(runs):
            flat = abs(p[1] - q[1]) < 0.1
            for wrap_w in ((max(length - 8, 100), 150, 100) if flat else (150, 100)):
                lines = wrap(e["label"], wrap_w, 11.5)
                w, h = max(len(s) for s in lines) * 6.3 + 10, 15 * len(lines) + 2
                for f in ((0.5, 0.35, 0.65, 0.2, 0.8) if flat else (0.5, 0.4, 0.6, 0.3, 0.7, 0.2, 0.8, 0.1, 0.9)):
                    for sgn in (-1, 1):
                        if flat:
                            lx, ly = p[0] + (q[0] - p[0]) * f, p[1] + sgn * (h / 2 + 3)
                        else:
                            lx, ly = p[0] + sgn * (w / 2 + 5), p[1] + (q[1] - p[1]) * f
                        c = cost((lx - w / 2, ly - h / 2, lx + w / 2, ly + h / 2), id(keep)) + 2 * rank_ + (0 if f == 0.5 else 1) + (len(lines) - 1) * 3
                        if best is None or c < best[0]:
                            best = (c, lx, ly, lines, w, h)
        c, lx, ly, lines, w, h = best
        undecided += c >= 30
        labels.append((lx, ly, lines, "middle", c >= 30))
        boxes.append((lx - w / 2, ly - h / 2, lx + w / 2, ly + h / 2))
    if undecided:
        sys.stderr.write("warning: %d label(s) could not be placed clear of everything; shorten the labels or split the diagram\n" % undecided)
    for t in loops:                                    # a transition from a state to itself: a loop above the state
        cx, cy = col_x(gp[t["from"]][0]), gy(gp[t["from"]][1])
        top = cy - NODE_H / 2
        if portrait:                                   # the loop sits on the top right corner, clear of the line coming in from above
            right = cx + NODE_W / 2
            out.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (right - 26, top, right - 26, top - 28, right + 30, top - 22, right, cy - 6, LINE))
            labels.append((right + 16, top - 12, wrap(t.get("label", ""), 150, 11.5), "start", False))
            continue
        out.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                   % (cx - 52, top, cx - 60, top - 30, cx - 6, top - 30, cx - 14, top, LINE))
        labels.append((cx - 33, top - 31, wrap(t.get("label", ""), 170, 11.5), "middle", False))
    for n in nodes:
        i = n["id"]
        cx, cy = col_x(gp[i][0]), gy(gp[i][1])
        exc = n.get("exception")
        fill, stroke, ink = (XFILL, XSTROKE, XINK) if exc else (EFILL, ESTROKE, EINK) if n.get("final") else (FILL, STROKE, AINK)
        out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="1.5"%s/>'
                   % (cx - NODE_W / 2, cy - NODE_H / 2, NODE_W, NODE_H, fill, stroke, ' stroke-dasharray="5 3"' if exc else ""))
        name = wrap(n.get("name", i), NODE_W - 18)
        size = 13
        if len(name) > 2:                              # a long name gets smaller type on three lines; longer than that is refused, never cut
            name, size = wrap(n.get("name", i), NODE_W - 12, 11), 11
        if len(name) > 3:
            sys.exit("state '%s': the name is too long to fit (about 55 characters at most); shorten it" % i)
        out.append(text_block(cx, cy, name, size, 600, ink))
        if i == initial and portrait:                  # start dot, just above the first state
            y = cy - NODE_H / 2
            out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/><path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (cx, y - 44, INK, cx, y - 36, y, LINE))
        elif i == initial:                             # start dot, just before the first state
            x = cx - NODE_W / 2
            out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/><path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>'
                       % (x - 44, cy, INK, x - 36, cy, x, LINE))
        if n.get("final") and portrait:                # end marker, just below a final state
            y = cy + NODE_H / 2
            out.append('<path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>' % (cx, y, y + 30, LINE))
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>'
                       % (cx, y + 41, INK, cx, y + 41, INK))
        elif n.get("final"):                           # end marker, just after a final state
            x = cx + NODE_W / 2
            out.append('<path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="1.5" marker-end="url(#arrow)"/>' % (x, cy, x + 30, LINE))
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>'
                       % (x + 41, cy, INK, x + 41, cy, INK))
    for lx, ly, lines, anchor, backed in labels:
        w = max(len(s) for s in lines) * 6.3 + 10
        h = 15 * len(lines) + 2
        bx = lx - w / 2 if anchor == "middle" else lx - 4
        # every label is a small chip, so that it reads as a label and stays legible where it has to sit on a line
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="#FFFFFF" fill-opacity="0.88"/>' % (bx - 2, ly - h / 2 - 1, w + 4, h + 2))
        out.append(text_block(lx, ly, lines, 11.5, 500, INK, anchor) if anchor == "middle" else
                   "".join('<text x="%.1f" y="%.1f" font-size="11.5" font-weight="500" fill="%s" dominant-baseline="central">%s</text>'
                           % (lx, ly - 7.5 * (len(lines) - 1) + 15 * k, INK, escape(s)) for k, s in enumerate(lines)))
    if spec.get("mark"):                              # opt-in: "mark": true in the description
        out.append('<text x="%d" y="%d" font-size="10" font-weight="600" letter-spacing="0.6" fill="#94A3B8" fill-opacity="0.75" text-anchor="end">xnm</text>' % (width - PAD, height - 9))
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as fh:
        svg = draw(json.load(fh))
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(svg)
    print("wrote", sys.argv[2])
