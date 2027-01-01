# xnm-design-baseline

> Freeze a design in Figma as a named baseline: version name, a saved Figma version, an inventory of every frame, and a baseline record. Use each time a design is released for review, development or sign-off. Not for listing what changed since the last one (xnm-design-change-log) or the document that announces it (xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design Baseline

Use when a design reaches a point that others will rely on: a review, a handover to development, a sign-off. A baseline is a design that has a name, a date, a content that can no longer shift silently, and a record of what it contains. Everything said later about "what changed" is measured against it.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-baseline.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The Figma file and the pages or sections that are in scope of the baseline.
- The reason for the baseline (review, handover, sign-off) and who it is for.
- The previous baseline record, if there is one.
- The team's rules for versions and approvals, if they exist.

## Process
1. **Fix the scope.** List the pages and sections that belong to the baseline and those that do not (explorations, archive, component playground). Only frames marked ready are included; say how readiness is marked in this file (a section, a status, a naming prefix).
2. **Name the baseline** by one scheme and keep it for the life of the project:
   | Part | Rule | Example |
   |---|---|---|
   | Product or feature | Short, stable | `Checkout` |
   | Version | `major.minor`: major when flows or scope change, minor for changes inside existing screens | `2.1` |
   | Purpose | `review`, `dev`, `signoff` | `dev` |
   | Date | ISO date | `2026-03-14` |
   Full name: `Checkout 2.1 dev 2026-03-14`. A baseline name is never reused.
3. **Check that the file is fit to freeze:** frames named, no unnamed "Frame 123" in scope, no hidden leftovers inside frames, every in-scope frame reachable from the flow or listed as a state, texts final or marked as placeholder, open comments either resolved or listed as open items.
4. **Take the inventory.** For every in-scope frame record what `references/inventory-format.md` defines: node ID, page, name, size, every text with its node ID, the components used, the frames it links to, and an image of the frame. The inventory is what the next baseline is compared with, so it must be complete and taken by reading the file, never from memory. Where a tool runs code in the file: `scripts/figma_inventory.js`, once for each page and again while `next` is not empty, then `python scripts/inventory_join.py inventory.json --baseline "<name>" part-1.json part-2.json`, which stops when a frame is missing.
   Then check the flow of what was just recorded, where code can run: `python scripts/screen_flow_check.py inventory.json`. From the frames and their links alone it lists screens that no path of links reaches, screens with no way out that are not ends, groups of screens that a path enters and that lead only to each other with no end among them, and links that point outside the baseline. Mark the entry frames with `"start": true` and the intended last frames with `"end": true` in the inventory to make the result exact (a frame marked as an end stays an end when it has links out, such as "Back to home"; an app whose screens all link to each other is not reported as a loop; with no end marked at all, loops are listed as not checked and are not problems); with no start marked the first frame is taken and the report says so. The script sees prototype links only: a screen reached by a system event or a deep link that nobody drew as a link is listed as not reachable, so read each line with the designer before treating it as a defect. A check that could not run is printed under "Not checked" with the reason: copy those lines into the report, never count them as passed. List what remains as open items of the baseline.
5. **Save the version in Figma,** after the user approves: a named version in the file's version history with the baseline name as title and the scope and reason in the description. Where the plan offers branches, a baseline is taken on the main file after merging.
6. **Write the baseline record:** name, date, author, Figma file and version link, scope, frame count, what it supersedes, open items, who must approve. Store the record and the inventory outside the design tool as well (a document store or a repository), so that they survive file reorganisation.
7. **State what is frozen and what is not.** After the baseline, in-scope frames change only through a recorded change; see `xnm-design-change-log`. Work in progress continues elsewhere in the file or on a branch.
8. **Announce it** to the people who rely on it, with the link to the version, not to the live file.

## Rules
| Code | Rule |
|---|---|
| DBL-01 | Every baseline has a unique name built by the project's one scheme |
| DBL-02 | The scope lists what is in and what is out; only frames marked ready are in |
| DBL-03 | The inventory covers every in-scope frame and is read from the file at the moment of the baseline |
| DBL-04 | Frames are identified by node ID, never by name alone |
| DBL-05 | A named version is saved in the design tool, and the record links to that version |
| DBL-06 | Nothing is written to the Figma file without the user's approval |
| DBL-07 | The record and inventory are also stored outside the design tool |
| DBL-08 | Open comments and placeholder content are listed as open items, not hidden |
| DBL-09 | People are pointed to the saved version, not to the live file |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Name | "final", "final v2", "final FINAL" | `Checkout 2.1 dev 2026-03-14` |
| Scope | "The whole file" | "Pages Checkout and Errors; sections marked Ready. Out: Explorations, Archive" |
| Identity | Frames tracked by name; a rename looks like delete plus add | Frames tracked by node ID; a rename is recorded as a rename |
| Record | A chat message "design is ready" | A record with version link, 42 frames, 3 open items, approvers |
| Link | The live file, which changes the next day | The saved version |
| Loose ends | 14 open comments nobody mentions | "Open items: delivery-slot wording (comment by PM), empty basket illustration is a placeholder" |

## Output
```
# Baseline record – <baseline name>
## Purpose and audience
## File, version link, author, date
## Scope: included pages and sections · excluded
## Inventory summary: pages · frames · states · components used (the full inventory is the attached JSON)
## Supersedes: <previous baseline>
## Readiness check: result per item
## Open items
## Approvals needed and given
```

---

## File: `references/before-the-date.md`

# Before the date of a baseline

Read this when a baseline is due on a day and the question is whether the design is ready, what is missing, and what goes in. How it is frozen stands in the process of the skill.

**Contents:** The list · Ready, for each thing · The decision · After a baseline that had gaps

## The list
What was promised for this baseline: functions, change requests, corrections, each with its source and ID. From the plan, the tickets and the last baseline with its open items. Then look into the file and not into the plan: a row that says "done" is a claim.

## Ready, for each thing
| Look | Ready means |
|---|---|
| Requirement | there, with its version; the design answers it |
| UX | every state and failure drawn; open comments answered or listed |
| UI | every UX screen, in every theme and size that is due; the library's parts; no stand-in |
| Texts | final, with IDs; languages sent or back, as agreed |
| Pictures, icons, motion | the right product and version shown; file and size as agreed |
| Products or versions | each one named: same, different, not fitted |
| Approval | by whom, on which version |

State of each thing: **ready · ready with a gap** (say which, and whom it stops) **· not ready · not looked at.** Nobody knows is not ready.

## The decision
Put first: how many are ready, what is not, what that means for the people who receive it, and what can still be done before the date with the people there. Then one proposal for each thing that is not ready:
- **In, with the gap written down:** the receiver can begin, and the gap cannot mislead them.
- **Out, into the next one:** half a function costs the receiver more than none.
- **Move the date:** only where something without which the rest is useless is missing.

The person responsible decides. Then freeze what was decided, and send the list with it: in, out, gaps with an owner and a day.

## After a baseline that had gaps
The open items are the first rows of the next list. A gap closed later is a recorded change (`xnm-design-change-log`), not a silent correction of the frozen version.

---

## File: `references/inventory-format.md`

# Baseline inventory format

One JSON file per baseline. It holds what is needed to tell, later, exactly what changed: structure and content, not pixels alone.

```json
{
  "baseline": "Checkout 2.1 dev 2026-03-14",
  "file": "<Figma file key or link>",
  "figma_version": "<id or link of the saved version>",
  "taken": "2026-03-14T10:20:00Z",
  "frames": [
    {
      "id": "12:34",
      "page": "Checkout",
      "section": "Ready",
      "name": "Payment / default",
      "width": 390,
      "height": 844,
      "texts": { "12:40": "Pay now", "12:41": "Card number" },
      "components": ["Button/primary", "Text field", "Text field"],
      "links": ["12:90"],
      "image": "frames/12-34.png",
      "image_hash": "9f2c…"
    }
  ]
}
```

| Field | Meaning | Rule |
|---|---|---|
| `id` | Node ID of the frame | The identity of the frame across baselines |
| `page`, `section` | Where the frame sits | A move is a change of these with the same `id` |
| `name` | Frame name | Use `Screen / state` naming, so that states sort together |
| `width`, `height` | Size in the file's units | |
| `texts` | Every text node inside the frame: node ID → characters | Include hidden text only if it is shown in some state; never real personal data |
| `components` | Main component name of every instance inside the frame, one entry per instance; for a variant `Set (property=value)` | Order does not matter; counts do |
| `links` | Node IDs of frames this frame's prototype connections lead to | Read by `scripts/screen_flow_check.py` to find screens nobody reaches and dead ends |
| `start`, `end` | Optional marks: `"start": true` on a frame where a user can enter the flow, `"end": true` where the flow is meant to end | Taken from the prototype's starting points in the file, or set with the designer; they make the flow check exact |
| `back` | Optional, `true`: a link of the kind Back or Close, which names no frame | Counts as a way out |
| `maybe_start` | Optional, `true`: Figma made this frame a start by itself, because it has a link out and none in | Not taken as an entry; ask whether a link was forgotten |
| `status` | Optional: the mark for development the frame has in the file | |
| `image` | Path of an exported image of the frame | Same scale for every baseline (1x or 2x), for before and after pictures |
| `image_hash` | A hash of that image | Lets a visual change be noticed when nothing else differs |

Taking it: `scripts/figma_inventory.js` with a tool that runs code in the file, then `scripts/inventory_join.py`. It gives `image_hash` without storing the picture: export the pictures as well when they are to be shown. Otherwise read the file through the Figma connection or plugin interface, frame by frame; do not type an inventory by hand. Without a connection, the inventory cannot be taken reliably: say so, and fall back to exported images plus a hand-written list marked as incomplete.

---

## File: `scripts/figma_inventory.js`

// Takes the inventory of a baseline from a Figma file and changes nothing. Run it with the tool that runs plugin code in a file (such as use_figma).
// Put the IDs of pages, sections or frames into ROOTS, of one page for each run. Save what comes back as JSON, then:
//   python inventory_join.py inventory.json --baseline "<name>" part-1.json part-2.json
// One answer of such a tool holds about 64 000 bytes. If `next` is not empty, run it again with ROOTS = next.
// PICTURES: a number for the picture of each frame, so that a change shows that is only seen (a colour, an icon). It takes time: false for very many frames.
const ROOTS = ["0:1"];
const PICTURES = true;
const BYTES = 45000;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const mark = bytes => { let h = 0x811c9dc5; for (const b of bytes) h = Math.imul(h ^ b, 0x01000193) >>> 0; return h.toString(16).padStart(8, "0") + "-" + bytes.length; };
const screens = [], frames = [], next = [];
const gather = n => { if (n.type === "PAGE" || n.type === "SECTION") n.children.forEach(gather); else if (n.type === "FRAME" || n.type === "INSTANCE") screens.push(n); };
let page = null;
for (const id of ROOTS) {
  const n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  let p = n; while (p.type !== "PAGE") p = p.parent;
  if (page && page.id !== p.id) return { error: "one page for each run: " + id + " stands on " + p.name };
  if (!page) { page = p; await figma.setCurrentPageAsync(p); }
  gather(n);
}
// Figma itself makes a start called "Flow 2" of every frame that has a link out and none in. Such a frame may be one nobody can reach:
// a start is one that somebody named or, where nobody named any, the first.
const flows = page.flowStartingPoints || [], named = flows.filter(f => !/^Flow \d+$/.test(f.name));
const starts = new Set((named.length ? named : flows.slice(0, 1)).map(f => f.nodeId)), perhaps = new Set(flows.map(f => f.nodeId));
const home = async id => { let n = await figma.getNodeByIdAsync(id); while (n && n.parent && n.parent.type !== "PAGE" && n.parent.type !== "SECTION") n = n.parent; return n ? n.id : id; };
let used = 0;
for (const f of screens) {
  if (used > BYTES) { next.push(f.id); continue; }
  const r = { id: f.id, page: page.name, section: "", name: f.name, width: Math.round(f.width * 100) / 100, height: Math.round(f.height * 100) / 100, texts: {}, components: [], links: [] };
  for (let p = f.parent; p.type === "SECTION"; p = p.parent) r.section = r.section ? p.name + " / " + r.section : p.name;
  if (f.devStatus) r.status = f.devStatus.type;
  if (starts.has(f.id)) r.start = true; else if (perhaps.has(f.id)) r.maybe_start = true;
  const visit = async n => {
    if (n.visible === false) return;
    if (n.type === "TEXT") r.texts[n.id] = n.characters;
    if (n.type === "INSTANCE") {
      const m = await n.getMainComponentAsync();
      r.components.push(m ? (m.parent && m.parent.type === "COMPONENT_SET" ? m.parent.name + " (" + m.name + ")" : m.name) : "(component is gone)");
    }
    for (const x of n.reactions || []) for (const a of x.actions || (x.action ? [x.action] : [])) {
      if (a && a.type === "NODE" && a.destinationId) r.links.push(await home(a.destinationId));
      if (a && (a.type === "BACK" || a.type === "CLOSE")) r.back = true;
    }
    for (const c of n.children || []) await visit(c);
  };
  await visit(f);
  r.links = [...new Set(r.links)];
  if (PICTURES) try { r.image_hash = mark(await f.exportAsync({ format: "PNG" })); } catch (e) { r.image_note = "no picture: " + String(e).slice(0, 80); }
  const b = size(r);
  if (frames.length && used + b > BYTES) { used = BYTES + 1; next.push(f.id); continue; }
  used += b;
  frames.push(r);
}
return { frames, next };

---

## File: `scripts/inventory_join.py`

```python
#!/usr/bin/env python3
"""Make one baseline inventory from what figma_inventory.js returned.

Usage:  python inventory_join.py inventory.json --baseline "<name>" [--file <Figma link>] [--version <id or link>] [--end 1:20,1:31] part-1.json [part-2.json ...]

It puts the parts together, adds the name, the time and the marks for intended last frames, and stops when frames are missing or stand twice
with different content. The result follows references/inventory-format.md. Only the Python standard library is used.
Exit code: 0 complete, 1 something is still to be read, 2 wrong call or file.
"""
import argparse, datetime, json, sys


def join(parts, ends=()):
    frames, wanted = {}, []
    for name, d in parts:
        d = d.get("result", d) if isinstance(d.get("result"), dict) else d
        if not isinstance(d.get("frames"), list):
            raise ValueError("%s is no answer of figma_inventory.js: %s" % (name, d.get("error", "no frames")))
        wanted += d.get("next") or []
        for f in d["frames"]:
            if frames.get(f["id"], f) != f:
                raise ValueError("%s (%s) stands in two parts and differs: the file was changed between them. Read again" % (f.get("name"), f["id"]))
            frames[f["id"]] = f
    unknown = [e for e in ends if e not in frames]
    if unknown:
        raise ValueError("--end %s: no such frame" % ", ".join(unknown))
    for e in ends:
        frames[e] = dict(frames[e], end=True)
    return list(frames.values()), [w for w in wanted if w not in frames]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out"); p.add_argument("parts", nargs="+")
    p.add_argument("--baseline", required=True); p.add_argument("--file", default=""); p.add_argument("--version", default=""); p.add_argument("--end", default="")
    o = p.parse_args(argv)
    try:
        frames, missing = join([(x, json.load(open(x, encoding="utf-8"))) for x in o.parts], [e for e in o.end.split(",") if e])
    except (OSError, ValueError, KeyError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(o.out, "w", encoding="utf-8") as fh:
        json.dump({"baseline": o.baseline, "file": o.file, "figma_version": o.version, "taken": now, "frames": frames}, fh, ensure_ascii=False, indent=1)
    print("%d frames in %s%s" % (len(frames), o.out, ". Not complete, still to be read: " + ", ".join(missing) if missing else ""))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/screen_flow_check.py`

```python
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
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
