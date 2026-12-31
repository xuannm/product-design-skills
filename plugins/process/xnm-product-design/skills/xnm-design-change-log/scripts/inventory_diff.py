#!/usr/bin/env python3
"""Compare two baseline inventories and list what changed.

Usage:  python inventory_diff.py old.json new.json [changes.json]

The inventories follow the format of the xnm-design-baseline skill (references/inventory-format.md). Frames are matched by node ID.
The script prints a Markdown table and, with a third argument, writes the same list as JSON. It reports facts only: what was added,
removed or altered. What one
of the inventories did not record for a frame is not compared: it is listed under "Not checked". Why something changed, and what it affects, is for people to add.
Only the Python standard library is used.
"""
import json
import sys
from collections import Counter


def load(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data, {f["id"]: f for f in data.get("frames", [])}


def diff(old, new):
    changes = []

    def add(kind, frame, detail, before="", after=""):
        changes.append({"kind": kind, "frame_id": frame["id"], "frame": frame.get("name", ""), "page": frame.get("page", ""),
                        "detail": detail, "before": before, "after": after})
    for i, f in new.items():
        if i not in old:
            add("frame added", f, "new frame")
    for i, f in old.items():
        if i not in new:
            add("frame removed", f, "frame no longer in the baseline")
    for i in sorted(set(old) & set(new)):
        a, b = old[i], new[i]
        if a.get("name") != b.get("name"):
            add("frame renamed", b, "name", a.get("name", ""), b.get("name", ""))
        if (a.get("page"), a.get("section")) != (b.get("page"), b.get("section")):
            add("frame moved", b, "page / section", "%s / %s" % (a.get("page", ""), a.get("section", "")),
                "%s / %s" % (b.get("page", ""), b.get("section", "")))
        if (a.get("width"), a.get("height")) != (b.get("width"), b.get("height")):
            add("frame resized", b, "size", "%s × %s" % (a.get("width"), a.get("height")), "%s × %s" % (b.get("width"), b.get("height")))
        both = lambda key: a.get(key) is not None and b.get(key) is not None          # recorded on both sides
        ta, tb = (a["texts"], b["texts"]) if both("texts") else ({}, {})
        for n in sorted(set(ta) | set(tb)):
            if n not in ta:
                add("text added", b, "text node %s" % n, "", tb[n])
            elif n not in tb:
                add("text removed", b, "text node %s" % n, ta[n], "")
            elif ta[n] != tb[n]:
                add("text changed", b, "text node %s" % n, ta[n], tb[n])
        ca, cb = (Counter(a["components"]), Counter(b["components"])) if both("components") else (Counter(), Counter())
        for name in sorted(set(ca) | set(cb)):
            if ca[name] != cb[name]:
                add("component added" if cb[name] > ca[name] else "component removed", b, name, "× %d" % ca[name], "× %d" % cb[name])
        la, lb = (set(a["links"]), set(b["links"])) if both("links") else (set(), set())
        for target in sorted(lb - la):
            add("link added", b, "leads to %s" % target, "", target)
        for target in sorted(la - lb):
            add("link removed", b, "no longer leads to %s" % target, target, "")
        touched = any(c["frame_id"] == i and c["kind"].split()[0] in ("text", "component") or c["frame_id"] == i and c["kind"] == "frame resized" for c in changes)   # a new name or link does not change the picture
        if not touched and a.get("image_hash") and b.get("image_hash") and a["image_hash"] != b["image_hash"]:
            add("visual change", b, "the picture differs and no text, component or size does: compare the two images")
    return changes


def not_compared(old, new):
    """What could not be compared, because one of the inventories does not record it, and for which frames."""
    out = []
    for key, what in (("texts", "texts"), ("components", "components"), ("links", "links"), ("image_hash", "picture (image_hash)")):
        ids = [i for i in sorted(set(old) & set(new)) if old[i].get(key) in (None, "") or new[i].get(key) in (None, "")]
        if ids:
            out.append("%s of %d frames, not recorded in both inventories: %s%s"
                       % (what, len(ids), ", ".join("%s (%s)" % (new[i].get("name", ""), i) for i in ids[:5]), " …" if len(ids) > 5 else ""))
    return out


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    old_data, old = load(sys.argv[1])
    new_data, new = load(sys.argv[2])
    changes = diff(old, new)
    print("# Changes from %s to %s\n" % (old_data.get("baseline", "old"), new_data.get("baseline", "new")))
    print("%d frames before, %d after, %d differences in %d frames.\n"
          % (len(old), len(new), len(changes), len({c["frame_id"] for c in changes})))
    print("| # | Kind | Page | Frame | Node ID | Detail | Before | After |")
    print("|---|---|---|---|---|---|---|---|")
    for n, c in enumerate(changes, 1):
        print("| %d | %s | %s | %s | %s | %s | %s | %s |" % (n, c["kind"], cell(c["page"]), cell(c["frame"]), c["frame_id"],
                                                         cell(c["detail"]), cell(c["before"]), cell(c["after"])))
    unchecked = not_compared(old, new)
    if unchecked:
        print("\n## Not checked\n")
        for line in unchecked:
            print("- not checked: " + line)
    if len(sys.argv) == 4:
        with open(sys.argv[3], "w", encoding="utf-8") as fh:
            json.dump({"from": old_data.get("baseline"), "to": new_data.get("baseline"), "changes": changes}, fh, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as why:
        print("The file cannot be read: %s" % why)
        sys.exit(2)
    except (KeyError, TypeError, AttributeError) as why:
        print("The file does not have the expected form: %r" % why)
        sys.exit(2)
