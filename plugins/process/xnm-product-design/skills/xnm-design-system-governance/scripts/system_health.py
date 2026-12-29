#!/usr/bin/env python3
"""Shares for the health of a design system from a table that somebody has filled in by looking.

  python system_health.py table.csv [--before older.csv] [--json r.json]

One row for each thing that was to be looked at (a component, a screen, a value), first column its name. Each further column is one question with the answers
yes, no, unknown, not applicable; an empty cell is unknown. "good" is always yes: ask "Uses a token", not "Is hard-coded". A column whose name begins with
"(" holds notes and is not counted. Vietnamese words are read too: có, không, không rõ, không áp dụng.

For each question: share = yes / (yes + no), and beside it how much of what applies was looked at. While something is unknown the true share lies between
yes / applies and (yes + unknown) / applies; both ends are given. No target is built in. Exit code: 0 all looked at, 1 something unknown, 2 cannot be read.
"""
import argparse, csv, json, pathlib, sys

SAY = {"yes": "yes", "y": "yes", "có": "yes", "x": "yes", "true": "yes", "no": "no", "n": "no", "không": "no", "false": "no", "unknown": "unknown", "?": "unknown", "": "unknown", "không rõ": "unknown", "not checked": "unknown", "no access": "unknown",
       "not applicable": "na", "n/a": "na", "na": "na", "-": "na", "không áp dụng": "na"}


def measure(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    rows = [r for r in csv.reader(text.splitlines(), delimiter=";" if text.split("\n")[0].count(";") > text.split("\n")[0].count(",") else ",") if any(x.strip() for x in r)]
    if len(rows) < 2:
        raise ValueError("no rows below the headings")
    names = [r[0].strip() for r in rows[1:]]
    twice = sorted({n for n in names if names.count(n) > 1})
    if twice:
        raise ValueError("counted twice: " + ", ".join(twice[:5]))
    out = {}
    for i, h in enumerate(rows[0][1:], 1):
        if not h.strip() or h.strip().startswith("("):
            continue
        n = {"yes": 0, "no": 0, "unknown": 0, "na": 0}
        bad = []
        for r in rows[1:]:
            w = (r[i] if i < len(r) else "").strip().lower()
            if w not in SAY:
                raise ValueError("%s, %s: \"%s\" is none of yes, no, unknown, not applicable" % (r[0], h, w))
            n[SAY[w]] += 1
            if SAY[w] == "no":
                bad.append(r[0].strip())
        seen, applies = n["yes"] + n["no"], len(names) - n["na"]
        out[h.strip()] = dict(n, share=round(n["yes"] / seen, 3) if seen else None, looked_at=round(seen / applies, 3) if applies else None, least=round(n["yes"] / applies, 3) if applies else None, most=round((n["yes"] + n["unknown"]) / applies, 3) if applies else None, no_at=bad)
    return {"listed": len(names), "measures": out}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table"); p.add_argument("--before"); p.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        now, old = measure(o.table), measure(o.before) if o.before else None
        pc = lambda x: "-" if x is None else "%.0f %%" % (100 * x)
        for h, m in now["measures"].items():
            applies = m["yes"] + m["no"] + m["unknown"]
            line = "%s: %s" % (h, "nothing was looked at" if m["share"] is None else "%d of %d looked at, %s" % (m["yes"], m["yes"] + m["no"], pc(m["share"])))
            if m["unknown"] and m["share"] is not None:
                line += "; %d of %d unknown, so between %s and %s" % (m["unknown"], applies, pc(m["least"]), pc(m["most"]))
            if m["na"]:
                line += "; %d not applicable" % m["na"]
            b = old["measures"].get(h) if old else None
            if b:
                line += ". Before: %s%s" % (pc(b["share"]), "" if m["looked_at"] == b["looked_at"] == 1 and now["listed"] == old["listed"] else ", with other things looked at: no trend can be read from the two shares alone")
            print(line)
        print("%d things listed. What is not in the list was not measured" % now["listed"])
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(now, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if any(m["unknown"] for m in now["measures"].values()) else 0
    except (OSError, ValueError, UnicodeDecodeError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
