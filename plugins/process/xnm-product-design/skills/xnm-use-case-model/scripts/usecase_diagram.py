#!/usr/bin/env python3
"""Draw a UML use-case diagram as SVG from a small JSON description.

Usage:  python usecase_diagram.py model.json model.svg

The JSON file:
{
  "title": "Shop: orders and refunds",
  "subtitle": "System use cases · v0.3",                         (optional)
  "system": "Online shop",
  "actors": [
    {"id": "cust", "name": "Customer"},                           side "left" by default
    {"id": "pay",  "name": "Payment provider", "side": "right", "kind": "system"}
  ],
  "usecases": [{"id": "uc1", "name": "Place an order"}, {"id": "uc5", "name": "Check the order"}],
  "links": [["cust", "uc1"], ["pay", "uc1"]],
  "relations": [{"from": "uc3", "to": "uc5", "type": "include"}, {"from": "uc6", "to": "uc3", "type": "extend"}],
  "generalizations": [["vip", "cust"]]                            (optional: child actor, parent actor)
}
People are drawn as stick figures; an actor with "kind": "system" is drawn as a box marked «system».
By default the diagram is portrait: the use cases are stacked in one column in the order given, so that it fits a tall page
or a phone screen; list a use case that others include just after the ones that include it. Add "orientation": "landscape"
to put the use cases reached only through «include» or «extend» in a second column. Put primary actors on the left and
supporting actors and systems on the right. Only the Python standard library is used.
Add "mark": true to the description to draw a small visible mark, "xnm", in the bottom right corner; by default there is none.
"""
import json
import math
import sys
from html import escape

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK, MUTED, LINE = "#111827", "#4B5563", "#1F2937"
FILL, STROKE, BOX, BOX_EDGE = "#9BD3F7", "#3E6E8E", "#EEF0F2", "#9CA3AF"
ACTOR, SYS = "#111827", "#1F2937"
HEAD_BG, AINK = "#3B4048", "#1F3B52"
RX, RY, VGAP, COL_GAP, ACTOR_W, PAD, TOP = 96, 28, 22, 96, 150, 24, 64
LANE = 70              # distance between two lanes of relations: wider than a label


def wrap(text, per):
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


def text_block(x, y, lines, size=13, weight=400, fill=INK):
    lh = size * 1.3
    y0 = y - lh * (len(lines) - 1) / 2
    return "".join('<text x="%.1f" y="%.1f" font-size="%d" font-weight="%d" fill="%s" text-anchor="middle" dominant-baseline="central">%s</text>'
                   % (x, y0 + i * lh, size, weight, fill, escape(t)) for i, t in enumerate(lines))


def edge_of_ellipse(cx, cy, tx, ty):
    """Point on the ellipse (cx, cy, RX, RY) towards (tx, ty)."""
    dx, dy = tx - cx, ty - cy
    k = 1 / math.sqrt((dx / RX) ** 2 + (dy / RY) ** 2) if (dx or dy) else 0
    return cx + dx * k, cy + dy * k


def spread(wanted, gap, lo):
    """Place items near the y they want, at least gap apart, top to bottom."""
    order = sorted(wanted, key=lambda k: wanted[k])
    pos, y = {}, lo
    for k in order:
        pos[k] = max(wanted[k], y)
        y = pos[k] + gap
    return pos


def draw(spec):
    actors, ucs = spec.get("actors", []), spec["usecases"]
    links = [tuple(l) for l in spec.get("links", [])]
    rels = spec.get("relations", [])
    uc_ids, actor_ids = {u["id"] for u in ucs}, {a["id"] for a in actors}
    for a, u in links:
        if a not in actor_ids or u not in uc_ids:
            sys.exit("link %s - %s names something that does not exist" % (a, u))
    for r in rels:
        if r["from"] not in uc_ids or r["to"] not in uc_ids or r["type"] not in ("include", "extend"):
            sys.exit("relation %s -> %s (%s) is not valid" % (r["from"], r["to"], r.get("type")))
    linked = {u for _, u in links}
    # Portrait (the default): every use case in one column, so the picture grows downwards and fits a tall page or a phone
    # screen. Landscape: use cases reached only through «include» or «extend» go in a second column.
    if spec.get("orientation", "portrait") == "landscape":
        primary = [u for u in ucs if u["id"] in linked] or ucs
    else:
        primary = list(ucs)
    secondary = [u for u in ucs if u not in primary]
    step = 2 * RY + VGAP
    y_first = TOP + 56 + RY
    pos = {}
    x1 = PAD + ACTOR_W + 40 + RX
    for i, u in enumerate(primary):
        pos[u["id"]] = (x1, y_first + i * step)
    x2 = x1 + 2 * RX + COL_GAP
    wanted = {}
    for u in secondary:
        near = [pos[r["to"] if r["from"] == u["id"] else r["from"]][1] for r in rels
                if u["id"] in (r["from"], r["to"]) and (r["to"] if r["from"] == u["id"] else r["from"]) in pos]
        wanted[u["id"]] = sum(near) / len(near) if near else y_first
    for k, y in spread(wanted, step, y_first).items():
        pos[k] = (x2, y)
    # relations inside one column run down a lane beside the column; two relations share a lane when their spans do not meet,
    # and lanes are far enough apart for a label to sit on its own line without touching the next one
    lane_of, spans = {}, []
    for k, r in enumerate(rels):
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        if abs(fx - tx) > 0.1:
            continue
        lo, hi = min(fy, ty) - 12, max(fy, ty) + 12
        for n, used in enumerate(spans):
            if all(hi < a or lo > b for a, b in used):
                used.append((lo, hi)); lane_of[k] = n
                break
        else:
            spans.append([(lo, hi)]); lane_of[k] = len(spans) - 1
    right_edge = (x2 if secondary else x1) + RX + 40 + (LANE * len(spans) + 14 if spans else 0)
    bottom = max(y for _, y in pos.values()) + RY + 32 + (22 if secondary else 0)
    box = (PAD + ACTOR_W, TOP, right_edge - PAD - ACTOR_W, bottom - TOP)
    sides = {"left": PAD + ACTOR_W / 2 - 10, "right": right_edge + ACTOR_W / 2 + 10}
    apos = {}
    for side in ("left", "right"):
        want = {}
        for a in actors:
            if a.get("side", "left") != side:
                continue
            ys = [pos[u][1] for x, u in links if x == a["id"]]
            want[a["id"]] = sum(ys) / len(ys) if ys else y_first
        for k, y in spread(want, 104, TOP + 50).items():
            apos[k] = (sides[side], y)
    has_right = any(a.get("side", "left") == "right" for a in actors)
    width = right_edge + (ACTOR_W + 20 if has_right else 0) + PAD
    height = max([bottom] + [y + 62 for _, y in apos.values()]) + PAD

    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="%s">' % (width, height, width, height, FONT),
           '<defs><marker id="open" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="9" markerHeight="9" orient="auto">'
           '<path d="M1 1L11 6L1 11" fill="none" stroke="%s" stroke-width="1.5"/></marker>'
           '<marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto">'
           '<path d="M1 1L11 6L1 11z" fill="#FFFFFF" stroke="%s" stroke-width="1.2"/></marker>'
           '<filter id="lift" x="-12%%" y="-22%%" width="124%%" height="156%%"><feGaussianBlur in="SourceAlpha" stdDeviation="2.4"/><feOffset dy="1.6" result="b"/>'
           '<feComponentTransfer><feFuncA type="linear" slope="0.14"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>' % (LINE, LINE),
           '<rect width="100%" height="100%" fill="#FFFFFF"/>',
           '<text x="%d" y="30" font-size="18" font-weight="700" letter-spacing="-0.2" fill="%s">%s</text>' % (PAD, INK, escape(spec.get("title", "")))]
    if spec.get("subtitle"):
        out.append('<text x="%d" y="49" font-size="12" fill="%s">%s</text>' % (PAD, MUTED, escape(spec["subtitle"])))
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s" stroke="%s" stroke-width="1.2"/>' % (box + (BOX, BOX_EDGE)))
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="38" fill="%s"/>' % (box[0], box[1], box[2], HEAD_BG))
    out.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="%s" text-anchor="middle">%s</text>'
               % (box[0] + box[2] / 2, TOP + 24, "#FFFFFF", escape(spec.get("system", "System"))))
    def gaps(ys):
        """Heights at which a line can cross a column of use cases without passing behind one."""
        ys = sorted(ys)
        if not ys:
            return []
        return [ys[0] - RY - 18, ys[-1] + RY + 18] + [(p + q) / 2 for p, q in zip(ys, ys[1:]) if q - p >= 2 * RY + 30]
    col_y = {x1: [pos[u["id"]][1] for u in primary], x2: [pos[u["id"]][1] for u in secondary]}
    segs = []
    for a, u in links:                                   # associations first, under the shapes
        ax, ay = apos[a]
        ux, uy = pos[u]
        sx = ax + (26 if ux > ax else -26)
        other = x2 if ux == x1 else x1                   # the column the line would have to cross to reach the far side
        crosses = secondary and ((ax > ux and ux == x1) or (ax < ux and ux == x2))
        if crosses and col_y[other]:
            natural = uy + (ay - uy) * (other - ux) / (sx - ux)
            yg = min(gaps(col_y[other]), key=lambda y: abs(y - natural))
            near, far = (other - RX - 6, other + RX + 6) if ax > ux else (other + RX + 6, other - RX - 6)
            p1, p2 = (near, yg), (far, yg)
            pts = [(ux + (RX if ax > ux else -RX), uy), p1, p2, (sx, ay)]
        else:                                            # reach the side of the ellipse by a short level stub, so the slanted part stays outside the column
            edge = ux + (RX if ax > ux else -RX)
            pts = [(edge, uy), (edge + (20 if ax > ux else -20), uy), (sx, ay)]
        out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), LINE))
        segs.extend(zip(pts, pts[1:]))
    chips = []
    for k, r in enumerate(rels):                         # the level parts of the relations are lines a label must keep off as well
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        if k in lane_of:
            bx = fx + RX + 44 + LANE * lane_of[k]
            segs.extend([((fx + RX, fy), (bx, fy)), ((bx, ty), (tx + RX, ty))])

    def clear(mx, my, hw):
        x1_, y1_, x2_, y2_ = mx - hw - 3, my - 12, mx + hw + 3, my + 12
        for (ax, ay), (bx_, by) in segs:
            steps = max(2, int((abs(bx_ - ax) + abs(by - ay)) / 4))
            if any(x1_ < ax + (bx_ - ax) * s / steps < x2_ and y1_ < ay + (by - ay) * s / steps < y2_ for s in range(steps + 1)):
                return False
        return not any(abs(mx - x) < hw + w + 2 and abs(my - y) < 21 for x, y, w, _ in chips)
    for k, r in enumerate(rels):
        (fx, fy), (tx, ty) = pos[r["from"]], pos[r["to"]]
        label = "«%s»" % r["type"]
        if abs(fx - tx) < 0.1:                           # same column: go round the right side, never behind the use cases between
            bx = fx + RX + 44 + LANE * lane_of[k]
            d = "M%.1f %.1f H%.1f V%.1f H%.1f" % (fx + RX, fy, bx, ty, tx + RX)
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="6 4" stroke-linejoin="round" marker-end="url(#open)"/>' % (d, LINE))
            mx, hw = bx, len(label) * 3.4 + 6               # the label sits on its own line, at a height where it covers no other line
            mid, lo, hi = (fy + ty) / 2, min(fy, ty) + 16, max(fy, ty) - 16
            places = sorted((y for y in range(int(lo), int(hi) + 1, 4)), key=lambda y: abs(y - mid)) or [mid]
            my = next((y for y in places if clear(mx, y, hw)), mid)
        else:
            sx, sy = edge_of_ellipse(fx, fy, tx, ty)
            ex, ey = edge_of_ellipse(tx, ty, fx, fy)
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#open)"/>' % (sx, sy, ex, ey, LINE))
            mx, my = (sx + ex) / 2, (sy + ey) / 2
        hw = len(label) * 3.4 + 6
        chips.append((mx, my, hw, label))
    for mx, my, hw, label in chips:                      # the chips go on top of every line
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="4" fill="#FFFFFF" fill-opacity="0.9"/>' % (mx - hw, my - 9, 2 * hw))
        out.append('<text x="%.1f" y="%.1f" font-size="11.5" fill="%s" text-anchor="middle" dominant-baseline="central">%s</text>' % (mx, my, INK, escape(label)))
    for child, parent in spec.get("generalizations", []):
        (cx, cy), (px, py) = apos[child], apos[parent]
        if abs(cx - px) < 1:                             # one above the other: go round the outer side, never through a figure or its name
            o = -1 if cx < box[0] + box[2] / 2 else 1
            reach = max(len(s) for a in actors if a["id"] in (child, parent) for s in wrap(a["name"], 18)) * 3.6 + 10
            ox = cx + o * max(34, reach)
            ox = max(8, ox) if o < 0 else min(width - 8, ox)
            d = "M%.1f %.1f H%.1f V%.1f H%.1f" % (cx + o * 16, cy - 6, ox, py - 6, px + o * 17)
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linejoin="round" marker-end="url(#tri)"/>' % (d, LINE))
        else:                                            # side by side: a level or slanted line between the two figures, at arm height
            o = 1 if px > cx else -1
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6" marker-end="url(#tri)"/>' % (cx + o * 16, cy - 6, px - o * 17, py - 6, LINE))
    for u in ucs:
        x, y = pos[u["id"]]
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x, y, RX, RY, FILL, STROKE))
        name, size = wrap(u["name"], 22), 13
        if len(name) > 2:                                # a long name gets smaller type on three lines; longer is refused, never cut
            name, size = wrap(u["name"], 26), 11
        if len(name) > 3:
            sys.exit("use case '%s': the name is too long to fit (about 70 characters at most); shorten it" % u["id"])
        out.append(text_block(x, y, name, size, 600, AINK))
    for a in actors:
        x, y = apos[a["id"]]
        if a.get("kind") == "system":
            out.append('<rect x="%.1f" y="%.1f" width="52" height="40" rx="4" fill="#8FD6C4" stroke="%s" stroke-width="1.6"/>' % (x - 26, y - 20, SYS))
            out.append('<text x="%.1f" y="%.1f" font-size="9.5" font-weight="600" fill="%s" text-anchor="middle" dominant-baseline="central">«system»</text>' % (x, y, INK))
            label_y = y + 36
        else:
            out.append('<g stroke="%s" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                       '<circle cx="%.1f" cy="%.1f" r="8" fill="#FFFFFF"/><path d="M%.1f %.1fv22M%.1f %.1fh24M%.1f %.1fl-10 16M%.1f %.1fl10 16"/></g>'
                       % (ACTOR, x, y - 24, x, y - 16, x - 12, y - 6, x, y + 6, x, y + 6))
            label_y = y + 38
        out.append(text_block(x, label_y + 6 * (len(wrap(a["name"], 18)) - 1), wrap(a["name"], 18), 12.5, 600))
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
