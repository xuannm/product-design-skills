#!/usr/bin/env python3
"""Check the screen flow of a baseline inventory: screens nobody can reach, dead ends, links that leave the baseline.

Usage:  python screen_flow_check.py inventory.json [--start <frame id>]      (exit code 1 when a problem is found)

It reads the inventory that the xnm-design-baseline skill takes from the Figma file (references/inventory-format.md): every
frame with its "id", "name" and "links", the frames its prototype connections lead to. Nobody has to write a flow by hand.
Two optional marks on a frame make the result exact:
  "start": true   a frame where a user can enter the flow (several are allowed)
  "end": true     a frame where the flow is meant to end (a confirmation, a closed dialog). It counts as an end even
                  when it has links out, such as "Back to home"
With no start marked, the first frame of the inventory is taken as the start and the report says so.

What it reports:
  not reachable            no path of links leads to the frame from any start
  dead end                 the frame has no link out and is not marked as an end. "back": true (a link of the kind Back or
                           Close, which names no frame) counts as a way out
  closed loop              a group of frames that lead only to each other, that a path enters from outside, and that
                           holds no end: once inside, the user cannot get out. A whole app that is one loop (tabs that
                           all link to each other) is not reported, and neither is a loop that holds an end.
                           With no end marked anywhere, a trap cannot be told from a normal home loop (Splash → Home ⇄
                           Pay): such loops are then listed under "Not checked" and are not counted as problems. A frame
                           that links only to itself is always reported
  link leaves the baseline a link points to a frame that is not in the inventory (deleted, or out of scope)
A check that could not run is listed under "Not checked", with the reason.
The script sees prototype links only. A frame reached by a system event, a deep link or a state change that nobody drew
as a link will be listed as not reachable: read each line with the designer before treating it as a defect. It does not
know what a link is triggered by, nor whether the right screen is reached.
Only the Python standard library is used.
"""
import json
import sys


def reach(starts, edges):
    seen, todo = set(), list(starts)
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        todo.extend(edges.get(s, ()))
    return seen


def main():
    args = [a for a in sys.argv[1:] if a != "--start"]
    chosen = None
    if "--start" in sys.argv:
        chosen = sys.argv[sys.argv.index("--start") + 1]
        args.remove(chosen)
    if len(args) != 1:
        sys.exit(__doc__)
    with open(args[0], encoding="utf-8") as fh:
        data = json.load(fh)
    frames = {f["id"]: f for f in data.get("frames", [])}
    if not frames:
        sys.exit("the inventory holds no frames")
    label = lambda i: "%s (%s)" % (frames[i].get("name", ""), i) if i in frames else i
    note = ""
    if chosen is not None:
        if chosen not in frames:
            sys.exit("--start %s is not a frame of the inventory" % chosen)
        starts = [chosen]
    else:
        starts = [i for i, f in frames.items() if f.get("start")]
        if not starts:
            starts = [next(iter(frames))]
            note = "No frame is marked \"start\": true, so the first frame, %s, was taken as the start.\n" % label(starts[0])
    found = []
    fwd, back = {}, {}
    for i, f in frames.items():
        for to in f.get("links", []) or []:
            if to not in frames:
                found.append(("link leaves the baseline", label(i), "A link points to %s, which is not in the inventory." % to))
                continue
            fwd.setdefault(i, set()).add(to)
            back.setdefault(to, set()).add(i)
    reached = reach(starts, fwd)
    for i in frames:
        if i not in reached:
            found.append(("not reachable", label(i), "No path of links leads here from %s.%s" % (", ".join(label(s) for s in starts),
                          " Figma marked it as a start by itself, because it has a link out and none in: a real entry, or a forgotten link?" if frames[i].get("maybe_start") else "")))
    enders = {i for i, f in frames.items() if f.get("end")}
    for i, f in frames.items():
        if not fwd.get(i) and i not in enders and not f.get("back"):
            found.append(("dead end", label(i), "No link leaves this frame and it is not marked as an end."))
    # strongly connected groups (Tarjan, iterative): a group is a trap when it is a loop, a path enters it from outside,
    # no link leaves it and none of its frames is an end
    index, low, on, stack, groups, n = {}, {}, set(), [], [], [0]
    for root in frames:
        if root in index:
            continue
        work = [(root, iter(sorted(fwd.get(root, ()))))]
        index[root] = low[root] = n[0]; n[0] += 1; stack.append(root); on.add(root)
        while work:
            v, it = work[-1]
            for w in it:
                if w not in index:
                    index[w] = low[w] = n[0]; n[0] += 1; stack.append(w); on.add(w)
                    work.append((w, iter(sorted(fwd.get(w, ())))))
                    break
                if w in on:
                    low[v] = min(low[v], index[w])
            else:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == index[v]:
                    group = []
                    while True:
                        w = stack.pop(); on.discard(w); group.append(w)
                        if w == v:
                            break
                    groups.append(group)
    order, open_loops, unchecked = list(frames), [], []
    for group in groups:
        members = set(group)
        loops = len(group) > 1 or group[0] in fwd.get(group[0], ())
        leaves = any(to not in members for i in group for to in fwd.get(i, ())) or any(frames[i].get("back") for i in group)
        entered = any(src not in members for i in group for src in back.get(i, ())) and members & reached
        if loops and not leaves and entered and not enders and len(group) > 1:
            open_loops.append(", ".join(label(i) for i in sorted(group, key=order.index)))
        elif loops and not leaves and entered and not members & enders:
            found.append(("closed loop", ", ".join(label(i) for i in sorted(group, key=order.index)),
                          "A path leads into these frames, they lead only to each other, and none is marked as an end."))
    if not enders:
        unchecked.append("closed loops: no frame is marked \"end\": true, so a trap cannot be told from a normal home loop."
                         + (" Loops to look at: %s." % "; ".join(open_loops) if open_loops else " No loop is entered from outside."))
    if not any("links" in f for f in frames.values()):
        unchecked.append("links: no frame of the inventory records any, so every finding on reachability and dead ends only says that")
    print("# Screen flow check: %s\n" % data.get("baseline", args[0]))
    if note:
        print(note)
    print("%d frames, %d links, %d starts, %d marked ends: %d problems.\n"
          % (len(frames), sum(len(v) for v in fwd.values()), len(starts), len(enders), len(found)))
    if found:
        print("| # | Kind | Where | Finding |\n|---|---|---|---|")
        for n, (kind, where, text) in enumerate(found, 1):
            print("| %d | %s | %s | %s |" % (n, kind, where, text))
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
