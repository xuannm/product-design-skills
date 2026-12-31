#!/usr/bin/env python3
"""Count what the properties of components multiply to, find parts that may be doubles, and lay design beside code.

  python component_tool.py variants components.json [--limit 30]
  python component_tool.py similar components.json
  python component_tool.py compare design.json code.json [--json table.json]

components.json is the form of system_check.py in xnm-concept-to-system: {"components": [{"name", "purpose", "anatomy": [], "properties": {"size": ["s", "m"]},
"states": []}]}. Optional for each: "defaults": {"size": "m"}, "drawn": 24 (variants that exist in the file), "not_allowed": [{"tone": "link", "size": "l"}],
"status": "deprecated", "replaced_by": "...". A property with ["true", "false"] is on or off; an empty list is free text, a slot or an exchange.

similar offers candidates, never a verdict: whether two parts are one is decided by their purpose, by a person. Nothing is merged or deleted.
The limit is a reason to look, not a rule. Exit code: 0 nothing to look at, 1 something, 2 wrong call or file.
"""
import argparse, itertools, json, pathlib, re, sys

THEMES = {"theme", "mode", "colormode", "color-mode", "colour-mode", "brand", "density", "platform", "direction", "rtl", "dark"}
STATES = {"state", "status", "interaction"}
WORDS = {"label", "text", "content", "title", "icon", "language", "locale"}


def load(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    parts = data["components"] if isinstance(data, dict) else data
    if not parts:
        raise ValueError("%s lists no components, so nothing was compared" % path)
    for c in parts:
        c["name"], c.setdefault("properties", {})
        if isinstance(c["properties"], list):
            raise ValueError("%s: properties is a list; write {\"name\": [values]}" % c["name"])
    return parts


def flat(x):
    return re.sub(r"[^a-z0-9]", "", str(x).lower())


def onoff(values):
    return {flat(v) for v in values} <= {"true", "false", "yes", "no", "on", "off"} and bool(values)


def variants(parts, limit):
    out = []
    for c in parts:
        many = {p: v for p, v in c["properties"].items() if len(v) > 1}
        all_ = 1
        for v in many.values():
            all_ *= len(v)
        ban, allowed = c.get("not_allowed", []), all_
        for b in ban:
            for p, v in b.items():
                if v not in c["properties"].get(p, []):
                    raise ValueError("%s: not_allowed names %s=%s, which is no value of it" % (c["name"], p, v))
        if ban:
            if all_ > 200000:
                raise ValueError("%s: %d combinations are too many to go through; split the component first" % (c["name"], all_))
            keys = list(many)
            allowed = sum(not any(all(dict(zip(keys, x)).get(p, v) == v for p, v in b.items()) for b in ban) for x in itertools.product(*many.values()))
        tips, core = [], 1
        for p, v in many.items():
            low = p.lower()
            if low in THEMES or flat(low) in {flat(t) for t in THEMES}:
                tips.append("%s: by modes of the variables, not by variants" % p)
            elif onoff(v):
                tips.append("%s: a property on or off, unless the picture is built otherwise" % p)
            elif low in WORDS:
                tips.append("%s: words or an exchange of the icon, not a variant for each" % p)
            else:
                core *= len(v)
                if low in STATES and len(v) > 4:
                    tips.append("%s: %d states; draw those that look different, say where they hold" % (p, len(v)))
        out.append({"component": c["name"], "multiplied": all_, "allowed": allowed, "left_after_the_hints": core, "drawn": c.get("drawn"), "hints": tips, "look": allowed > limit or bool(c.get("drawn") and c["drawn"] > allowed)})
    return out


def similar(parts):
    out = []
    words = lambda c: {w for w in re.findall(r"[a-z]{4,}", (c.get("purpose") or "").lower())}
    for a, b in itertools.combinations(parts, 2):
        why = []
        na, nb = [re.sub(r"(v?\d+|new|old|copy|legacy|default|base)$", "", flat(x["name"])) for x in (a, b)]
        if na == nb or len(min(na, nb, key=len)) > 4 and (na in nb or nb in na):
            why.append("names")
        pa, pb = set(map(flat, a.get("anatomy", []))), set(map(flat, b.get("anatomy", [])))
        if len(pa) > 1 and len(pa & pb) / len(pa | pb) >= 0.75:
            why.append("same parts: " + ", ".join(sorted(pa & pb)))
        qa, qb = ({(flat(p), flat(v)) for p, vs in x["properties"].items() for v in vs} for x in (a, b))
        if len(qa) > 2 and len(qa & qb) / len(qa | qb) >= 0.75:
            why.append("same properties")
        wa, wb = words(a), words(b)
        if len(wa) > 2 and len(wb) > 2 and len(wa & wb) / len(wa | wb) >= 0.5:
            why.append("purposes sound alike")
        if len(why) >= 2 or why == ["names"] and na == nb:
            out.append({"pair": [a["name"], b["name"]], "why": why})
    return out


def compare(design, code):
    d, k, rows = {flat(c["name"]): c for c in design}, {flat(c["name"]): c for c in code}, []
    say = lambda c, what, text: rows.append({"component": c, "what": what, "text": text})
    for n, a in d.items():
        b = k.get(n)
        if not b:
            say(a["name"], "only in design", "")
            continue
        if a["name"] != b["name"]:
            say(a["name"], "name", "%s in code" % b["name"])
        pa, pb = {flat(p): p for p in a["properties"]}, {flat(p): p for p in b["properties"]}
        for p in pa:
            if p not in pb:
                twin = [pb[q] for q in pb if q not in pa and {flat(v) for v in b["properties"][pb[q]]} == {flat(v) for v in a["properties"][pa[p]]} and a["properties"][pa[p]]]
                say(a["name"], "property only in design", pa[p] + (", perhaps %s in code" % twin[0] if twin else ""))
                continue
            va, vb = [{flat(v): v for v in x} for x in (a["properties"][pa[p]], b["properties"][pb[p]])]
            if set(va) != set(vb):
                say(a["name"], "values of " + pa[p], "; ".join(x for x in ("only in design: " + ", ".join(va[v] for v in va if v not in vb) if set(va) - set(vb) else "", "only in code: " + ", ".join(vb[v] for v in vb if v not in va) if set(vb) - set(va) else "") if x))
            da, db = a.get("defaults", {}).get(pa[p]), b.get("defaults", {}).get(pb[p])
            if da and db and flat(da) != flat(db):
                say(a["name"], "default of " + pa[p], "%s in design, %s in code" % (da, db))
        for q in pb:
            if q not in pa:
                say(a["name"], "property only in code", pb[q])
        if a.get("states") and b.get("states"):
            sa, sb = set(map(flat, a["states"])), set(map(flat, b["states"]))
            if sa != sb:
                say(a["name"], "states", "; ".join(x for x in ("only in design: " + ", ".join(sorted(sa - sb)) if sa - sb else "", "only in code: " + ", ".join(sorted(sb - sa)) if sb - sa else "") if x))
        elif a.get("states") or b.get("states"):
            say(a["name"], "states not compared", "one side does not list them")
        if (a.get("status") or "") != (b.get("status") or ""):
            say(a["name"], "status", "%s in design, %s in code" % (a.get("status") or "none", b.get("status") or "none"))
    rows += [{"component": k[n]["name"], "what": "only in code", "text": ""} for n in k if n not in d]
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("variants"); a.add_argument("file"); a.add_argument("--limit", type=int, default=30)
    a = sub.add_parser("similar"); a.add_argument("file")
    a = sub.add_parser("compare"); a.add_argument("design"); a.add_argument("code"); a.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "variants":
            rows = variants(load(o.file), o.limit)
            for r in rows:
                print("%-6s %s: %d if multiplied, %d allowed%s, %d after the hints%s" % ("LOOK" if r["look"] else "ok", r["component"], r["multiplied"], r["allowed"], "" if r["drawn"] is None else ", %d drawn" % r["drawn"], r["left_after_the_hints"], "".join("\n         " + h for h in r["hints"]) if r["look"] else ""))
            print("%d components, %d to look at" % (len(rows), sum(r["look"] for r in rows)))
            return 1 if any(r["look"] for r in rows) else 0
        if o.job == "similar":
            rows = similar(load(o.file))
            for r in rows:
                print("PERHAPS ONE  %s and %s: %s" % (r["pair"][0], r["pair"][1], "; ".join(r["why"])))
            print("%d pairs to look at. A person decides by purpose" % len(rows))
            return 1 if rows else 0
        rows = compare(load(o.design), load(o.code))
        for r in rows:
            print("%-24s %s%s" % (r["component"], r["what"], ": " + r["text"] if r["text"] else ""))
        print("%d differences. Names, properties, values, defaults, states and status were compared; behaviour, look and access were not" % len(rows))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 1 if rows else 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %r" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
