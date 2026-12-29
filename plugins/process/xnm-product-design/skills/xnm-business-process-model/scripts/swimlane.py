#!/usr/bin/env python3
"""Draw a swimlane activity diagram as SVG from a small JSON description.

Usage:  python swimlane.py process.json process.svg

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
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
A label that does not fit its shape stops the script with a message; text is never cut silently.

Layout: by default the diagram is portrait: lanes are columns and time runs from top to bottom, so that a long process
stays readable on a tall page or a phone screen instead of stretching sideways. Add "orientation": "landscape" for lanes as
rows with time running left to right. A node's place along the time axis is the length of the longest path that reaches it,
so the order of the JSON does not matter. Lines are routed at right angles around the nodes.
Only the Python standard library is used.
"""
import heapq
import json
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#111827", "#4B5563", "#1F2937"
LANE_A, LANE_B, LANE_EDGE, HEAD = "#F1F2F4", "#E6E8EB", "#9CA3AF", "#3B4048"
# lanes are bands of grey, lighter from the first lane to the last, under one dark header
SHADES = ["#D9DBDF", "#E6E8EB", "#F1F2F4", "#F8F9FA"]
HEAD_BG, HEAD_INK = "#3B4048", "#FFFFFF"
OFILL, OSTROKE = "#8FD6C4", "#1F2937"                       # a data object: the thing the steps work on
DFILL, DSTROKE, DINK = "#FDDCA9", "#1F2937", "#111827"     # a decision
FILL, STROKE, AINK = "#9BD3F7", "#3E6E8E", "#1F3B52"      # an action: filled blue
XFILL, XSTROKE, XINK = "#F9B9B7", "#B91C1C", "#7F1D1D"
COL_W, GAP, ROW_H, HEAD_W, PAD, TOP = 152, 44, 104, 132, 24, 64
HEAD_H = 52            # height of the lane names when the lanes are columns
NODE_W, NODE_H = 148, 52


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
            stub = p == src or q == dst                # the short piece that touches a step may be shared; ports keep the ends apart
            step += (2 if stub else 40) * used.get(seg, 0) + (4 if q in crossed and q != dst else 0)
            heapq.heappush(heap, (cost + step, count, q, nd, path + [q]))
            count += 1
    return None


def draw(spec):
    lanes, nodes, edges = spec["lanes"], spec["nodes"], spec["edges"]
    ids = {n["id"] for n in nodes}
    for n in nodes:
        if n["lane"] not in lanes:
            sys.exit("node %s: lane '%s' is not in lanes" % (n["id"], n["lane"]))
    for e in edges:
        if e["from"] not in ids or e["to"] not in ids:
            sys.exit("edge %s -> %s names a node that does not exist" % (e["from"], e["to"]))
    rank, back = ranks(nodes, edges)
    # rows: one per lane, more when two nodes of a lane fall in the same column
    sub, lane_rows = {}, {l: 1 for l in lanes}
    taken = {}
    for n in nodes:
        key = (n["lane"], rank[n["id"]])
        sub[n["id"]] = taken.get(key, 0)
        taken[key] = sub[n["id"]] + 1
        lane_rows[n["lane"]] = max(lane_rows[n["lane"]], taken[key])
    row0, r = {}, 0
    for l in lanes:
        row0[l] = r
        r += lane_rows[l]
    n_rows, n_cols = r, max(rank.values()) + 1
    cell = {n["id"]: (rank[n["id"]], row0[n["lane"]] + sub[n["id"]]) for n in nodes}
    # Orientation. Portrait (the default) reads top to bottom with the lanes as columns, so that a process fits a tall page
    # or a phone screen; landscape reads left to right with the lanes as rows.
    portrait = spec.get("orientation", "portrait") != "landscape"
    unit, gap_r, band = (NODE_H, 52, NODE_W + 48) if portrait else (COL_W, GAP, ROW_H)
    n_bands = n_rows
    # routing grid: odd indexes are cells, even indexes are the channels between them
    if portrait:
        gw, gh = 2 * n_bands + 1, 2 * n_cols + 1
        gp = {i: (2 * rw + 1, 2 * c + 1) for i, (c, rw) in cell.items()}
        x0, y0 = PAD, TOP + HEAD_H
    else:
        gw, gh = 2 * n_cols + 1, 2 * n_bands + 1
        gp = {i: (2 * c + 1, 2 * rw + 1) for i, (c, rw) in cell.items()}
        x0, y0 = PAD + HEAD_W, TOP
    blocked = set(gp.values())

    def along(i, base):                               # the axis that time runs on
        return base + (i // 2) * (unit + gap_r) + (gap_r / 2 if i % 2 == 0 else gap_r + unit / 2)

    def across(j, base):                              # the axis the lanes are spread on
        if j % 2:
            return base + (j // 2) * band + band / 2
        # channels between bands run just inside a band, never on the line between two lanes
        return base + n_bands * band - 13 if j == 2 * n_bands else base + (j // 2) * band + 13

    def gx(i):
        return across(i, x0) if portrait else along(i, x0)

    def gy(j):
        return along(j, y0) if portrait else across(j, y0)
    long_side = n_cols * (unit + gap_r) + gap_r
    if portrait:
        width, height = x0 + n_bands * band + PAD, y0 + long_side + PAD + 8
    else:
        width, height = x0 + long_side + PAD, y0 + n_bands * band + PAD + 8
    ra = 1 if portrait else 0                         # index of the time axis in a grid point
    turn = {"R": "D", "L": "U", "D": "R", "U": "L"} if portrait else {"R": "R", "L": "L", "D": "D", "U": "U"}
    kind = {n["id"]: n.get("type", "action") for n in nodes}

    def half(i):
        t = kind[i]
        if t in ("start", "end"):
            return 11, 11
        if t == "decision":
            return 70, 38
        if t in ("fork", "join"):
            return (26, 4) if portrait else (4, 26)
        return NODE_W / 2, NODE_H / 2
    used, crossed, paths = {}, set(), []
    order = sorted(edges, key=lambda e: (abs(cell[e["to"]][0] - cell[e["from"]][0]) + abs(cell[e["to"]][1] - cell[e["from"]][1])))
    for e in order:
        a, b = gp[e["from"]], gp[e["to"]]
        fwd = b[ra] > a[ra]
        if kind[e["from"]] == "decision":
            exits = [("R", 0), ("D", 0), ("U", 0)] if fwd else [("D", 0), ("U", 0), ("L", 1)]
        else:
            exits = [("R", 0), ("D", 2), ("U", 2)] if b[ra] >= a[ra] else [("D", 0), ("U", 0), ("L", 2)]
        entries = [("R", 0), ("D", 1), ("U", 1)] if fwd else [("D", 0), ("U", 0), ("L", 1), ("R", 2)]
        exits = [(turn[d], c) for d, c in exits]      # written for left-to-right, turned for top-to-bottom
        entries = [(turn[d], c) for d, c in entries]
        # do not leave a decision by a side another edge already took
        taken_sides = {p[1] for p in paths if p[0]["from"] == e["from"]}
        exits = [x for x in exits if x[0] not in taken_sides] or exits
        path = a_star(gw, gh, blocked, used, crossed, a, b, exits, entries)
        if path is None:
            sys.exit("no route for the line %s -> %s; put lanes that exchange work next to each other, or split the process" % (e["from"], e["to"]))
        d0 = ("R" if path[1][0] > path[0][0] else "L" if path[1][0] < path[0][0] else "D" if path[1][1] > path[0][1] else "U")
        for p, q in zip(path, path[1:]):
            seg = (min(p, q), max(p, q))
            used[seg] = used.get(seg, 0) + 1
        crossed.update(path[1:-1])
        paths.append((e, d0, path))

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0.5 1L9.5 5L0.5 9z" fill="%s"/></marker></defs>' % LINE,
           '<rect width="100%" height="100%" fill="#FFFFFF"/>']
    out.append('<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", ""))))
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))
    for k, l in enumerate(lanes):
        if portrait:                                   # lanes as columns, with the lane name on top
            x, w = x0 + row0[l] * band, lane_rows[l] * band
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="%.1f" fill="%s" stroke="%s"/>' % (x, TOP, w, height - TOP - PAD, SHADES[min(k, len(SHADES) - 1)], LANE_EDGE))
            out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="%s"/>' % (x, TOP, w, HEAD_H - 14, HEAD_BG, HEAD_BG))
            out.append(text_block(x + w / 2, TOP + (HEAD_H - 14) / 2, wrap(l, w - 20)[:2], 13, 700, HEAD_INK))
            continue
        y = y0 + row0[l] * ROW_H
        h = lane_rows[l] * ROW_H
        out.append('<rect x="%d" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s"/>' % (PAD, y, width - 2 * PAD, h, SHADES[min(k, len(SHADES) - 1)], LANE_EDGE))
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s" stroke="%s"/>' % (PAD, y, HEAD_W - 16, h, HEAD_BG, HEAD_BG))
        out.append(text_block(PAD + (HEAD_W - 16) / 2, y + h / 2, wrap(l, HEAD_W - 36), 13, 700, HEAD_INK))

    def point(i, d, leaving):
        cx, cy = gx(gp[i][0]), gy(gp[i][1])
        hw, hh = half(i)
        if d == "R":
            return (cx + hw, cy) if leaving else (cx - hw, cy)
        if d == "L":
            return (cx - hw, cy) if leaving else (cx + hw, cy)
        if d == "D":
            return (cx, cy + hh) if leaving else (cx, cy - hh)
        return (cx, cy - hh) if leaving else (cx, cy + hh)
    labels = []
    # one port per line on each side of an action step, so that a line going in and a line going out never share an end
    ends, ports, offset = [], {}, {}
    for k, (e, d0, path) in enumerate(paths):
        last = path[-2], path[-1]
        d1 = ("R" if last[1][0] > last[0][0] else "L" if last[1][0] < last[0][0] else "D" if last[1][1] > last[0][1] else "U")
        ends.append(d1)
        far0 = gx(path[-1][0]) if d0 in "UD" else gy(path[-1][1])
        far1 = gx(path[0][0]) if d1 in "UD" else gy(path[0][1])
        if kind[e["from"]] == "action":
            ports.setdefault((e["from"], d0), []).append((far0, k, "out"))
        if kind[e["to"]] == "action":
            ports.setdefault((e["to"], {"R": "L", "L": "R", "D": "U", "U": "D"}[d1]), []).append((far1, k, "in"))
    for (node, sd), items in ports.items():
        span = (NODE_W - 48) if sd in "UD" else (NODE_H - 20)
        gap_ = min(20, span / max(len(items) - 1, 1))
        for n, (_, k, end) in enumerate(sorted(items)):
            offset[(k, end)] = (n - (len(items) - 1) / 2) * gap_
    for k, (e, d0, path) in enumerate(paths):
        pts = [(gx(p[0]), gy(p[1])) for p in path]
        d1 = ends[k]
        o0, o1 = offset.get((k, "out"), 0), offset.get((k, "in"), 0)
        ax0, ax1 = (0 if d0 in "UD" else 1), (0 if d1 in "UD" else 1)
        lead = 0
        while lead + 1 < len(pts) and abs(pts[lead + 1][ax0] - pts[0][ax0]) < 0.1:
            lead += 1
        trail = len(pts) - 1
        while trail - 1 >= 0 and abs(pts[trail - 1][ax1] - pts[-1][ax1]) < 0.1:
            trail -= 1
        straight = lead >= trail and ax0 == ax1
        if straight:                                   # one straight run: both ends move together, by an offset both ends can take
            o0 = o1 = o0 if kind[e["to"]] == "action" or not o1 else 0
            if kind[e["from"]] != "action" or kind[e["to"]] != "action":
                o0 = o1 = 0
        pts = [list(p) for p in pts]
        for n in range(0, lead + 1):
            pts[n][ax0] += o0
        if not straight:
            for n in range(trail, len(pts)):
                pts[n][ax1] += o1
        pts = [tuple(p) for p in pts]
        (sx, sy), (ex, ey) = point(e["from"], d0, True), point(e["to"], d1, False)
        pts[0] = (sx + o0, sy) if ax0 == 0 else (sx, sy + o0)
        pts[-1] = (ex + o1, ey) if ax1 == 0 else (ex, ey + o1)
        # drop points on a straight run, then round the corners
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
            ux, uy = (bx - ax, by - ay)
            n1 = max(abs(ux) + abs(uy), 0.01)
            vx, vy = (cx - bx, cy - by)
            n2 = max(abs(vx) + abs(vy), 0.01)
            d += " L%.1f %.1f Q%.1f %.1f %.1f %.1f" % (bx - ux / n1 * r1, by - uy / n1 * r1, bx, by, bx + vx / n2 * r1, by + vy / n2 * r1)
        d += " L%.1f %.1f" % keep[-1]
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.7" stroke-linecap="round" marker-end="url(#arrow)"/>' % (d, LINE))
        if e.get("label"):
            (ax, ay), (bx, by) = keep[0], keep[1]
            if abs(ay - by) < 0.1:                     # leaves sideways
                lx, ly = ax + (14 if bx > ax else -14), ay - 10
                anchor = "start" if bx > ax else "end"
            else:
                lx, ly = ax + 8, ay + (14 if by > ay else -14)
                anchor = "start"
            labels.append((lx, ly, e["label"], anchor))
    for n in nodes:
        i, t = n["id"], kind[n["id"]]
        cx, cy = gx(gp[i][0]), gy(gp[i][1])
        exc = n.get("exception")
        obj = n.get("object")                          # "object": true draws a data object: the thing the steps work on
        fill, stroke, ink = (XFILL, XSTROKE, XINK) if exc else (OFILL, OSTROKE, INK) if obj else (FILL, STROKE, AINK)
        dash = ' stroke-dasharray="5 3"' if exc else ""
        if t == "start":
            out.append('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (cx, cy, INK))
        elif t == "end":
            out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#FFFFFF" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>' % (cx, cy, INK, cx, cy, INK))
        elif t == "decision":
            out.append('<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fz" fill="%s" stroke="%s" stroke-width="1.6" stroke-linejoin="round"%s/>'
                       % (cx - 70, cy, cx, cy - 38, cx + 70, cy, cx, cy + 38, XFILL if exc else DFILL, stroke if exc else DSTROKE, dash))
            text = wrap(n.get("label", ""), 84, 12)
            if len(text) > 3:
                sys.exit("decision '%s': the question is too long to fit (about 40 characters at most); shorten it" % i)
            out.append(text_block(cx, cy, text, 12, 600, ink if exc else DINK))
        elif t in ("fork", "join"):
            bw, bh = (52, 8) if portrait else (8, 52)
            out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="2" fill="%s"/>' % (cx - bw / 2, cy - bh / 2, bw, bh, INK))
        else:
            out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%s"%s/>'
                       % (cx - NODE_W / 2, cy - NODE_H / 2, NODE_W, NODE_H, 4 if obj else 10, fill, stroke, "2" if obj else "1.6", dash))
            text, size = wrap(n.get("label", ""), NODE_W - 20), 13
            if len(text) > 3:                          # a long label gets smaller type; longer than that is refused, never cut
                text, size = wrap(n.get("label", ""), NODE_W - 12, 11), 11
            if len(text) > 3 + (size == 11):
                sys.exit("step '%s': the label is too long to fit (about 85 characters at most); shorten it" % i)
            out.append(text_block(cx, cy, text, size, 700 if obj else 600, ink))
    for lx, ly, label, anchor in labels:
        w = len(label) * 6.6 + 8
        bx = lx - 4 if anchor == "start" else lx - w + 4
        if bx + w > width - 6:                         # keep a label inside the picture
            lx -= bx + w - (width - 6)
            bx = width - 6 - w
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="4" fill="#FFFFFF" fill-opacity="0.82"/>' % (bx, ly - 9, w))
        out.append('<text x="%.1f" y="%.1f" font-size="11.5" font-weight="600" fill="%s" text-anchor="%s" dominant-baseline="central">%s</text>' % (lx, ly, INK, anchor, escape(label)))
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
