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
