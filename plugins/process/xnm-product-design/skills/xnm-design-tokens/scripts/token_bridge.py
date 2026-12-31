#!/usr/bin/env python3
"""Bring tokens of another form into a token file, and lay design tokens beside those of the code.

  python token_bridge.py read variables.json --out tokens.json       variables of Figma, as its REST interface or a plugin of the same shape gives them
                                                                     (figma_variables.js of this skill reads them in the file; several answers: name all files)
  python token_bridge.py read theme.css --out tokens.json            custom properties of CSS; :root is the default, [data-theme="dark"] and .dark are modes;
                                                                     the css that token_tool.py writes, with its switches for nested areas, comes back whole
  python token_bridge.py compare design.json code.(json|css) [--map names.json] [--tier primitive=core] [--json table.json]

read keeps names, aliases, modes, descriptions, scopes and names for code, and lists everything it could not carry over. It guesses no tier: groups stay as
they are, and `token_tool.py --tier` says which is which. compare pairs by the name in code and, failing that, by names.json {"design name": "--code-name"};
it never pairs by value alone, because two tokens with one value are still two decisions: such pairs are only offered as "perhaps".
It reads files. Nothing in a design tool or in code is changed. Exit code: 0 all the same, 1 something differs or was left out, 2 wrong call or file.
"""
import argparse, importlib.util, json, pathlib, re, sys

_s = importlib.util.spec_from_file_location("token_tool", pathlib.Path(__file__).resolve().parent / "token_tool.py")
tt = importlib.util.module_from_spec(_s)
_s.loader.exec_module(tt)


def part(name):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name)).lower()).strip("-") or "x"


def put(tree, path, token):
    for p in path[:-1]:
        tree = tree.setdefault(p, {})
        if "$value" in tree:
            raise ValueError("%s is a token and a group at once" % ".".join(path))
    if path[-1] in tree:
        raise ValueError("%s stands twice after the names were made even" % ".".join(path))
    tree[path[-1]] = token


def together(parts):
    """Several answers of figma_variables.js as one. A gap is an error: tokens that are silently missing look like tokens that were deleted."""
    parts = [p["result"] if isinstance(p.get("result"), dict) else p for p in parts]
    out = {"variables": {}, "variableCollections": {}}
    for p in parts:
        meta = p.get("meta", p)
        for k in out:
            out[k].update(meta[k])
    total = max(p.get("total") or 0 for p in parts)
    if total > len(out["variables"]):
        raise ValueError("%d of %d variables are there: run figma_variables.js again with START = next and name all files" % (len(out["variables"]), total))
    return out


def from_figma(data):
    meta = data.get("meta", data)
    vs, cs, left = meta["variables"], meta["variableCollections"], []
    names = {}
    for i, v in vs.items():
        names[i] = [part(cs[v["variableCollectionId"]]["name"])] + [part(x) for x in v["name"].split("/")]
    def value(v, raw, mode):
        if isinstance(raw, dict) and raw.get("type") == "VARIABLE_ALIAS":
            if raw["id"] not in names:
                left.append("%s, %s: points to a variable of another file (%s) that is not in this export" % (v["name"], mode, raw["id"]))
                return None
            return "{%s}" % ".".join(names[raw["id"]])
        if v["resolvedType"] == "COLOR":
            c = [raw["r"], raw["g"], raw["b"]]
            return {"colorSpace": "srgb", "components": [round(x, 4) for x in c], "alpha": round(raw.get("a", 1), 4), "hex": "#%02x%02x%02x" % tuple(round(x * 255) for x in c)}
        return raw
    def kind(v):
        if v["resolvedType"] == "COLOR":
            return "color"
        if v["resolvedType"] != "FLOAT":
            return None
        s = set(v.get("scopes") or [])
        return "dimension" if s and s <= {"WIDTH_HEIGHT", "GAP", "CORNER_RADIUS", "STROKE_FLOAT", "EFFECT_FLOAT", "FONT_SIZE", "LINE_HEIGHT", "LETTER_SPACING", "PARAGRAPH_SPACING", "PARAGRAPH_INDENT"} else "number"
    tree, modes = {}, {}
    for i, v in vs.items():
        c = cs[v["variableCollectionId"]]
        if v.get("remote"):
            left.append("%s: belongs to a library and is only used here" % v["name"])
        k = kind(v)
        if not k:
            left.append("%s: %s has no type in the token format; kept without $type" % (v["name"], v["resolvedType"].lower()))
        elif k == "number":
            left.append("%s: a figure whose scopes do not say that it is a length; kept as number" % v["name"])
        dim, ms = part(c["name"]), c["modes"]
        if len(ms) > 1:
            modes[dim] = [part(m["name"]) for m in ms]
        got = {m["modeId"]: value(v, v["valuesByMode"].get(m["modeId"]), m["name"]) for m in ms}
        if k == "dimension":
            got = {m: {"value": x, "unit": "px"} if isinstance(x, (int, float)) else x for m, x in got.items()}
        first = c.get("defaultModeId", ms[0]["modeId"])
        if got.get(first) is None:
            left.append("%s: has no value in the default mode; left out" % v["name"])
            continue
        tok = {"$value": got[first]}
        if k:
            tok["$type"] = k
        if v.get("description"):
            tok["$description"] = v["description"]
        ext = {"com.figma": {f: v[f] for f in ("scopes", "codeSyntax", "hiddenFromPublishing") if v.get(f)} | {"name": v["name"], "id": i}}
        other = {part(m["name"]): got[m["modeId"]] for m in ms if m["modeId"] != first and got[m["modeId"]] is not None}
        if other:
            ext["xnm.modes"] = other
        tok["$extensions"] = ext
        put(tree, names[i], tok)
    if modes:
        tree["$extensions"] = {"xnm.modes": {d: ms for d, ms in modes.items()}}
    return tree, left


BLOCK = re.compile(r"([^{}]+)\{([^{}]*)\}")


MARK = re.compile(r'\[data-([\w-]+)(?:="?([\w-]+)"?)?\]')


def without_switches(blocks):
    """token_tool.py writes `--x: var(--_theme-light, A) var(--_theme-dark, B)` for what follows two dimensions: here it is A in :root and B in dark again."""
    of = {n: (d, m) for d, m, own in blocks for n, v in own.items() if n.startswith("--_") and v.strip() == "initial" and m}
    out, more = [], []
    for d, m, own in blocks:
        keep = {}
        for n, v in own.items():
            if n in of:
                continue
            at = [(x.start(), x.end(), x.group(1)) for x in re.finditer(r"var\((--_[\w-]+),\s*", v) if x.group(1) in of]
            if not at or at[0][0]:
                keep[n] = v
                continue
            for i, (_, start, name) in enumerate(at):
                part = v[start:at[i + 1][0] if i + 1 < len(at) else len(v)].strip()[:-1]
                if i:
                    more.append(of[name] + ({n: part},))
                else:
                    keep[n] = part
        out.append((d, m, keep))
    return out + more


def css_modes(text):
    """[(dimension, mode, {--name: value})], and what was passed over. Without a mode it is :root. Last: {dimension: name of its first mode}, where :root shares a block with it."""
    text, out, left, first = re.sub(r"(?s)/\*.*?\*/", "", text), [], [], {}
    if "@media" in text:
        left.append("rules inside @media are not told apart from the others; look at them by hand")
        text = re.sub(r"@media[^{]*\{((?:[^{}]*\{[^{}]*\})*)[^{}]*\}", " ", text)
    for sel, body in BLOCK.findall(text):
        sel, own = sel.strip(), dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", body))
        if not own:
            continue
        sels = [s.strip() for s in sel.split(",")]
        marks = [MARK.fullmatch(s) for s in sels if s not in (":root", "html", ":host")]
        if len(marks) < len(sels) and all(marks):
            out += [(x.group(1), x.group(2), {k: v for k, v in own.items() if k.startswith("--_")}) for x in marks if x.group(2)]
            first.update({x.group(1): x.group(2) for x in marks if x.group(2)})
            out.append((None, None, own))
            continue
        m = re.search(r'\[data-([\w-]+)="?([\w-]+)"?\]', sel) or re.search(r"(?:^|[\s,(])\.()(?:theme-|mode-)([\w-]+)", sel) or re.search(r"(?:^|[\s,(])\.()(dark|light|high-contrast|compact|dense)\b", sel)
        if m:
            out.append((m.group(1) or "theme", m.group(2), own))
        else:
            left.append("%s: %d properties in a place of their own; not read" % (sel, len(own)))
    return without_switches(out), left, first


def from_css(text):
    blocks, left, first = css_modes(text)
    base, modes = {}, {}
    for d, m, own in blocks:
        if m is None:
            base.update(own)
    def value(v):
        v = v.strip()
        a = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", v)
        return "{css.%s}" % a.group(1)[2:] if a else v
    def kind(v, seen=()):
        a = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", v.strip())
        if a:
            return kind(base[a.group(1)], seen + (a.group(1),)) if a.group(1) in base and a.group(1) not in seen else None
        return "color" if tt.colour(v) else "dimension" if re.fullmatch(r"-?\d*\.?\d+(px|rem)", v.strip()) else "duration" if re.fullmatch(r"\d*\.?\d+m?s", v.strip()) else "number" if re.fullmatch(r"-?\d*\.?\d+", v.strip()) else None
    group = {}
    for n, v in base.items():
        k = kind(v)
        tok = {"$value": float(v) if k == "number" else value(v)}
        if k:
            tok["$type"] = k
        else:
            left.append("%s: %s is of a kind this script does not name; kept as text without $type" % (n, v.strip()[:60]))
        group[n[2:]] = tok
    for d, m, own in blocks:
        if m is None or m == first.get(d) and not own:
            continue
        modes.setdefault(d, []).append(m) if m not in modes.get(d, []) else None
        for n, v in own.items():
            if n[2:] not in group:
                left.append("%s: stands only in %s %s, not in :root; left out" % (n, d, m))
                continue
            group[n[2:]].setdefault("$extensions", {}).setdefault("xnm.modes", {})[m] = value(v)
    tree = {"css": group}
    if modes:
        tree["$extensions"] = {"xnm.modes": {d: [first.get(d, "default")] + ms for d, ms in modes.items()}}
    return tree, left


def side(path, tiers):
    """{name in code: (own name, {mode: raw value}, points to)}"""
    if str(path).endswith(".css"):
        tree, left = from_css(pathlib.Path(path).read_text(encoding="utf-8"))
        t = tt.Tokens.__new__(tt.Tokens)
        t.twice, t.all, t.tier, t.left, t.pairs = [], {}, {"css": "semantic"}, [], []
        t.modes = (tree.get("$extensions") or {}).get("xnm.modes") or {}
        t.walk(tree, [], None)
    else:
        t, left = tt.Tokens(path, tiers), []
        left += ["%s uses %s, which is not followed" % x for x in t.left]
    out = {}
    for n in t.all:
        ways = {}
        for m in t.every_mode():
            try:
                chain, raw = t.chain(n, m)
                ways[m or "default"] = raw
            except LookupError as x:
                left.append("%s: %s" % (n, x))
        own = t.all[n]["$value"]
        ref = tt.REF.match(own).group(1) if isinstance(own, str) and tt.REF.match(own) else ""
        code = ((t.all[n].get("$extensions") or {}).get("com.figma") or {}).get("codeSyntax", {}).get("WEB", "")
        m = re.search(r"--[\w-]+", code)
        out[m.group(0) if m else tt.css_name(n, t.tier)] = (n, ways, tt.css_name(ref, t.tier) if ref else "")
    return out, left


def even(v):
    c = tt.colour(v)
    if c:
        return ("c",) + c[:3] + (round(c[3], 2),)
    p = tt.as_px(v) if not isinstance(v, (list, bool)) else None
    return ("n", round(p, 3)) if p is not None else json.dumps(v, sort_keys=True)


def compare(design, code, names):
    rows, taken = [], set()
    for d, (own, ways, ref) in design.items():
        c = names.get(own) or names.get(d) or d
        if c not in code:
            twin = [k for k, x in code.items() if k not in design and {m: even(v) for m, v in x[1].items()} == {m: even(v) for m, v in ways.items()}]
            rows.append({"design": own, "code": "", "state": "only in design", "text": "perhaps %s: the same value, a person decides" % ", ".join(twin[:3]) if twin else ""})
            continue
        taken.add(c)
        _, other, cref = code[c]
        diff = ["%s: %s in design, %s in code" % (m, json.dumps(ways[m]), json.dumps(other[m])) for m in ways if m in other and even(ways[m]) != even(other[m])]
        gone = [m for m in ways if m not in other] + ["%s (design has none)" % m for m in other if m not in ways]
        if diff:
            rows.append({"design": own, "code": c, "state": "other value", "text": "; ".join(diff)})
        elif gone:
            rows.append({"design": own, "code": c, "state": "mode not on both sides", "text": ", ".join(gone)})
        elif bool(ref) != bool(cref) or ref and names.get(ref, ref) != cref:
            rows.append({"design": own, "code": c, "state": "same value, other reference", "text": "%s in design, %s in code: a later change will part them" % (ref or "a raw value", cref or "a raw value")})
        else:
            rows.append({"design": own, "code": c, "state": "same", "text": ""})
    rows += [{"design": "", "code": c, "state": "only in code", "text": ""} for c in code if c not in taken]
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("read"); a.add_argument("file", nargs="+"); a.add_argument("--out", required=True)
    a = sub.add_parser("compare"); a.add_argument("design"); a.add_argument("code"); a.add_argument("--map"); a.add_argument("--json"); a.add_argument("--tier", action="append", default=[])
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "read":
            if pathlib.Path(o.out).exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            texts = [pathlib.Path(f).read_text(encoding="utf-8") for f in o.file]
            if o.file[0].endswith(".css"):
                if len(texts) > 1:
                    raise ValueError("one CSS file at a time")
                tree, left = from_css(texts[0])
            else:
                tree, left = from_figma(together([json.loads(x) for x in texts]))
            pathlib.Path(o.out).write_text(json.dumps(tree, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            n = json.dumps(tree).count('"$value"')
            for x in left:
                print("NOT CARRIED OVER, or changed  " + x)
            print("%s written: %d tokens, %d remarks. Say with --tier which group is which before checking" % (o.out, n, len(left)))
            return 1 if left else 0
        names = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else {}
        (d, l1), (c, l2) = side(o.design, o.tier), side(o.code, o.tier)
        rows = compare(d, c, names)
        for r in rows:
            if r["state"] != "same":
                print("%-28s %s%s%s" % (r["state"].upper(), r["design"] or r["code"], " = " + r["code"] if r["design"] and r["code"] else "", ": " + r["text"] if r["text"] else ""))
        for x in l1 + l2:
            print("NOT COMPARED                 " + x)
        count = {s: sum(r["state"] == s for r in rows) for s in dict.fromkeys(r["state"] for r in rows)}
        print("%d in design, %d in code. %s. Compared: these two files, no component and no page" % (len(d), len(c), ", ".join("%d %s" % (n, s) for s, n in count.items())))
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps({"rows": rows, "not_compared": l1 + l2}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0 if set(count) <= {"same"} and not l1 + l2 else 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
