#!/usr/bin/env python3
"""Keep count of the comments in a design file: which are new, where they point, which still wait for an answer. Standard library only, no network.

  python figma_comments.py new comments.json --log log.json [--pins pins.json]     what came since the last time, oldest first; pins for deck_look.js
  python figma_comments.py answer log.json ID done "the gap is 48 px on all pages"  one line for one comment: done, other, against or question
  python figma_comments.py check comments.json --log log.json                      every open comment with its line; which have none

comments.json is the answer of the tool that reads comments, saved as it came; several pages of it may be given one after the other. The log belongs to the project, beside the topic card, never into a library.
It writes nothing into the design file. Whether a comment is really answered, a person says.
Exit code: 0 nothing waits, 1 something is new or without a line, 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, sys

WAYS = {"done": "done", "other": "done another way", "against": "advised against", "question": "question"}


class Wrong(Exception):
    pass


def read(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def log_of(path):
    if not pathlib.Path(path).exists():
        return {}
    d = read(path)
    if not isinstance(d, dict) or any(not isinstance(v, dict) for v in d.values()):
        raise Wrong("%s is no log of comments" % path)
    return d


def place(c):
    """Both forms in use: that of the connection (position) and that of the web interface (client_meta)."""
    p = c.get("position") or c.get("client_meta") or {}
    at = p.get("node_offset") or {}
    node = p.get("nodeId") or p.get("node_id")
    if isinstance(node, list):
        node = node[0] if node else None
    return {"node": node, "x": p.get("regionX", at.get("x", p.get("x", 0))), "y": p.get("regionY", at.get("y", p.get("y", 0))), "w": p.get("regionWidth", p.get("region_width", 0)), "h": p.get("regionHeight", p.get("region_height", 0))}


def threads(paths):
    """Open threads, oldest first: the first comment and what was answered to it."""
    every = {}
    for path in paths:
        d = read(path)
        part = d.get("comments") if isinstance(d, dict) else d
        if not isinstance(part, list) or any(not isinstance(c, dict) or "id" not in c for c in part):
            raise Wrong("%s holds no comments" % path)
        for c in part:
            every[str(c["id"])] = c
    when = lambda c: str(c.get("createdAt") or c.get("created_at") or "")
    parent = lambda c: str(c.get("parentId") or c.get("parent_id") or "")
    out = []
    for i, c in every.items():
        if parent(c) in every or c.get("resolvedAt") or c.get("resolved_at"):
            continue
        answers = sorted((a for a in every.values() if parent(a) == i), key=when)
        out.append({"id": i, "at": when(c), "text": str(c.get("message", "")).strip(), "last": str(answers[-1]["id"]) if answers else i, "answers": [str(a.get("message", "")).strip() for a in answers], "alone": not parent(c), **place(c)})
    return sorted(out, key=lambda t: t["at"])


def news(found, log):
    """Never seen, or somebody wrote again below it after its line was written."""
    return [t for t in found if t["id"] not in log or log[t["id"]].get("last", t["id"]) != t["last"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    for name in ("new", "check"):
        p = sub.add_parser(name)
        p.add_argument("comments", nargs="+")
        p.add_argument("--log", required=True)
        if name == "new":
            p.add_argument("--pins")
    p = sub.add_parser("answer")
    p.add_argument("log")
    p.add_argument("id")
    p.add_argument("way", choices=tuple(WAYS))
    p.add_argument("what")
    p.add_argument("--last", help="ID of the newest answer below the comment, when there is one")
    a = ap.parse_args()
    try:
        log = log_of(a.log)
        if a.do == "answer":
            if not a.what.strip():
                raise Wrong("say what was done, or why not")
            log[a.id] = {"way": a.way, "what": a.what.strip(), "last": a.last or a.id}
            pathlib.Path(a.log).write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("%s: %s" % (a.id, WAYS[a.way]))
            return 0
        found = threads(a.comments)
        new = news(found, log)
        if a.do == "new":
            for t in new:
                print("%s  %s\n    %s" % (t["id"], "written below again" if t["id"] in log else t["at"][:16].replace("T", " "), t["text"].replace("\n", " ")))
                for s in t["answers"]:
                    print("    > " + s.replace("\n", " "))
                if t["last"] != t["id"]:
                    print("    newest answer: " + t["last"])
            if a.pins:
                pathlib.Path(a.pins).write_text(json.dumps([{k: t[k] for k in ("id", "node", "x", "y", "w", "h")} for t in new if t["node"]], separators=(",", ":")), encoding="utf-8")
            print("%d open, %d new" % (len(found), len(new)))
            return 1 if new else 0
        fresh = {t["id"] for t in new}
        for t in found:
            line = "NO LINE YET" if t["id"] in fresh else "%s: %s" % (WAYS[log[t["id"]]["way"]], log[t["id"]]["what"])
            print("| %s | %s |" % (t["text"].replace("\n", " ").replace("|", "/"), line.replace("|", "/")))
        print("%d open, %d without a line" % (len(found), len(new)))
        return 1 if new else 0
    except (Wrong, KeyError, TypeError, AttributeError) as x:
        print("WRONG:", x if isinstance(x, Wrong) else "the file is not in the right form: %r" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
