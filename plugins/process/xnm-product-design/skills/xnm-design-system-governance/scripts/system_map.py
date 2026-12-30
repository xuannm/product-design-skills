#!/usr/bin/env python3
"""Find what a design system could do better from how it is really used, and say what each proposed change touches.

  python system_map.py find map.json [map-2.json ...] [--least 3] [--json findings.json]
  python system_map.py impact proposals.json map.json [map-2.json ...] [--json impact.json]

The maps are the answers of system_map.js, read in the library file and in the files that use it. Give all of one question together. Somebody who has no Figma
can write the same form by hand or from code: parts, uses, hand, binds, shapes, detached, tokens.

find gives candidates in four groups, each with its places and with "certain", "likely" or "ask":
  DUP  two parts for one thing        GAP  a variant, state or property that is missing
  ROL  a token used against its role  REU  something built by hand that is, or could be, a part
--least is how many places make a repetition worth a look (3). It is a reason to look, not a rule.

proposals.json: [{"id": "P1", "change": "merge", "part": "Tag", "into": "Badge", "solves": ["DUP-1"]}, {"id": "P2", "change": "rebind", "token": "color/status/danger",
"to": "color/action/primary", "owners": ["Banner"]}]. change is one of: add-part, add-variant, add-property, add-token, use-part, rebind, change-value, change-look, change-default, change-behaviour,
rename, merge, split, remove. A variant alone: "variant": "Size=L". For add-part and use-part: "build" or "places" (ids) of the finding.
impact counts what the maps show and names what they cannot show. It gives no score: which proposal is worth it is decided by a person.
Exit code: 0 nothing found, or nothing breaks; 1 something found, or something breaks; 2 wrong call or file.
"""
import argparse, collections, itertools, json, pathlib, re, sys

KINDS = {"text": {"text", "foreground", "fg", "content", "on", "ink"}, "icon": {"icon", "icons", "glyph"}, "border": {"border", "outline", "stroke", "divider", "separator"},
         "ground": {"surface", "background", "bg", "container", "fill", "canvas", "page", "overlay", "scrim", "blanket", "backdrop"}}
FITS = {"text": {"text"}, "icon": {"icon", "text"}, "border": {"border"}, "ground": {"ground"}}
RAW = {"primitive", "primitives", "reference", "ref", "core", "global", "palette"}
STATUS = {"danger", "error", "critical", "destructive", "negative", "success", "positive", "warning", "caution"}
SAYS_STATUS = STATUS | {"alert", "invalid", "delete", "remove", "failed", "failure", "toast", "banner", "status", "badge", "validation", "message", "notice", "feedback", "danger", "info"}
STATES = {"disabled", "hover", "hovered", "pressed", "focus", "focused", "selected"}
STEM = {"hovered": "hover", "focused": "focus"}
BREAKS = {"rename", "merge", "split", "remove", "change-default", "change-behaviour"}
ADDS = {"add-part", "add-variant", "add-property", "add-token"}
LOCAL = {"use-part", "rebind"}
LOOKS = {"change-value", "change-look"}
DEMAND = {"fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", "height"}


def words(name):
    return [w for w in re.split(r"[^a-z0-9]+", re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name).lower()) if w]


def bare(name):
    return re.sub(r"(copy|old|new|legacy|deprecated|final|v?\d+)+$", "", "".join(words(name))) or "".join(words(name))


def props(variant):
    return dict([x.strip() for x in p.split("=", 1)] for p in variant.split(",") if "=" in p)


def screen(owner):
    return owner.split("#")[0].split(":", 1)[1] if owner.startswith("screen:") else ""


class Map:
    """Several readings as one. The same page twice would count twice, so that is refused."""
    def __init__(self, paths):
        self.uses, self.hand, self.binds, self.shapes, self.detached, self.parts, self.tokens, self.files, self.open, self.where = [], [], [], [], [], collections.defaultdict(list), {}, collections.defaultdict(set), [], {}
        seen, clash, roots = set(), set(), set()
        for path in paths:
            d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
            d = d.get("result", d) if isinstance(d, dict) else d
            if not isinstance(d, dict) or d.get("reader") != "system-map-1":
                raise ValueError("%s is no answer of system_map.js" % path)
            file = d.get("file", "")
            for kind in ("uses", "hand", "binds", "shapes"):
                for r in d.get(kind, []):
                    ids = {(file, kind, i, json.dumps({k: v for k, v in r.items() if k not in ("n", "at")}, sort_keys=True)) for i in r["at"]}
                    if ids & seen:
                        raise ValueError("%s: node %s was read in another file given here; it would count twice" % (path, r["at"][0]))
                    seen |= ids
                    getattr(self, kind).append(dict(r, file=file))
            self.detached += [dict(r, file=file) for r in d.get("detached", [])]
            for name, list_ in d.get("parts", {}).items():
                self.parts[name] += [dict(p, file=file, page=d.get("page", "")) for p in list_ if p["id"] not in {q["id"] for q in self.parts[name] if q["file"] == file}]
            for name, t in d.get("tokens", {}).items():
                if name in self.tokens and self.tokens[name]["values"] != t["values"]:
                    clash.add(name)
                self.tokens.setdefault(name, t)
            self.files[file].add(d.get("page", ""))
            self.where.setdefault(file, d.get("pages", []))
            self.open += [(file, d.get("page", ""), x[0] if isinstance(x, list) else x) for x in d.get("next", [])]
            roots |= {(file, x) for x in d.get("roots", [])}
        self.open = [(f, p) for f, p, x in self.open if (f, x) not in roots]
        self.clash = sorted(clash)

    def count(self, part):
        return sum(u["n"] for u in self.uses if u["part"] == part)

    def screens(self, rows):
        return sorted({(r["file"], r["owner"]) for r in rows if r["owner"].startswith("screen:")})

    def holders(self, part):
        """Parts that contain this part, also through others."""
        out, todo = set(), {part}
        while todo:
            now = {u["owner"][5:] for u in self.uses if u["part"] in todo and u["owner"].startswith("part:")}
            todo = now - out - {part}
            out |= todo
        return out

    def raw(self, token):
        t = self.tokens.get(token, {})
        return bool(RAW & set(words(t.get("collection", ""))) or words(token)[:1] and words(token)[0] in RAW)

    def value(self, token, mode, deep=0):
        v = self.tokens.get(token, {}).get("values", {})
        x = v.get(mode, next(iter(v.values()), None))
        return self.value(x[1:-1], mode, deep + 1) if isinstance(x, str) and x.startswith("{") and deep < 9 else x

    def modes(self, *tokens):
        out = []
        for t in tokens:
            for m, x in self.tokens.get(t, {}).get("values", {}).items():
                out += [m] if m not in out else []
                if isinstance(x, str) and x.startswith("{") and x[1:-1] in self.tokens and x[1:-1] != t:
                    out += [k for k in self.tokens[x[1:-1]]["values"] if k not in out and len(self.tokens[x[1:-1]]["values"]) > 1]
        return out

    def differ(self, a, b):
        modes = self.modes(a, b)
        return [m for m in modes if self.value(a, m) != self.value(b, m)], modes

    def unseen(self):
        out = ["%s: pages not read: %s" % (f, ", ".join(p for p in self.where[f] if p not in pages)) for f, pages in self.files.items() if set(self.where[f]) - pages]
        out += ["%s, %s: reading stopped before the end; run it again with next" % x for x in sorted(set(self.open))]
        out += ["%s: %d tokens have other values in another file given here (%s); the first was taken" % ("tokens", len(self.clash), ", ".join(self.clash[:4]))] if self.clash else []
        return out


def find(m, least=3):
    out, nr = [], collections.Counter()

    def say(group, sure, what, why, rows=(), ask=""):
        nr[group] += 1
        out.append({"id": "%s-%d" % (group, nr[group]), "sure": sure, "what": what, "evidence": why, "places": sum(r.get("n", 1) for r in rows), "screens": len(m.screens(rows)), "at": [i for r in rows for i in r.get("at", [r.get("id")])][:8], "ask": ask})
    used = lambda p: [u for u in m.uses if u["part"] == p]
    told = lambda p: "%s (%d used)" % (p, m.count(p))

    # Two parts for one thing
    names = sorted(set(m.parts) | {u["part"] for u in m.uses} - {"gone"})
    same = lambda a, b: "would a change to one always be right for the other? Then one part"
    for a, b in itertools.combinations(names, 2):
        built = [m.parts[x][0]["build"] if x in m.parts else "" for x in (a, b)]
        rows = used(a) + used(b)
        if bare(a) == bare(b):
            say("DUP", "likely", "%s and %s" % (told(a), told(b)), "same name apart from its ending or spelling" + (", built alike" if built[0] and built[0] == built[1] else ""), rows, same(a, b))
        elif built[0] and built[0] == built[1] and len(re.findall(r"T|P|G|<[^>]*>", built[0])) >= 2:
            say("DUP", "ask", "%s and %s" % (told(a), told(b)), "built alike: %s. Alike in build is not alike in purpose" % built[0], rows, same(a, b))
    for name, list_ in sorted(m.parts.items()):
        if len(list_) > 1:
            say("DUP", "likely", "%s stands %d times" % (name, len(list_)), "defined in " + "; ".join("%s, %s" % (p["file"], p["page"]) for p in list_), [dict(p, owner="") for p in list_], "which one is the source; which copies are used")
        elif any(u["library"] for u in used(name)) and any(not u["library"] and u["file"] == list_[0]["file"] for u in used(name)):
            say("DUP", "likely", "%s comes from a library and from this file" % name, "both are used under one name", used(name), "why the local one exists: what could the shared one not do")

    # Missing
    for name, list_ in sorted(m.parts.items()):
        drawn = [props(v) for v in list_[0]["variants"]]
        if len(drawn) < 2 or any(set(d) != set(drawn[0]) for d in drawn):
            continue
        axes = {p: list(dict.fromkeys(d[p] for d in drawn)) for p in drawn[0]}
        full = [dict(zip(axes, x)) for x in itertools.product(*axes.values())] if _size(axes) <= 5000 else []
        holes = [f for f in full if f not in drawn]
        if holes and len(drawn) >= len(full) / 2:
            tell = "; ".join(", ".join("%s=%s" % x for x in h.items()) for h in holes[:6]) + (" ..." if len(holes) > 6 else "")
            say("GAP", "likely", "%s: %d of %d combinations are not drawn" % (name, len(holes), len(full)), tell, [{"owner": "", "id": list_[0]["id"]}], "left out on purpose? Then write it down as not allowed; otherwise draw it")
        all_ = {STEM.get(w, w) for p, vs in axes.items() for v in vs for w in words(p) + words(v)} | {STEM.get(w, w) for x in list_[0].get("properties", []) for w in words(x)}
        if all_ & {"hover", "pressed"} and "focus" not in all_:
            say("GAP", "likely", "%s has no focus state" % name, "it can be pressed (%s) and no variant or property shows focus" % ", ".join(sorted(all_ & {"hover", "pressed"})), [{"owner": "", "id": list_[0]["id"]}], "is focus drawn in another way, for example a ring from outside")
    group = collections.defaultdict(list)
    for h in m.hand:
        if h["field"] in DEMAND and not h["owner"].startswith("part:"):
            group[h["part"], h["layer"], h["field"], h["to"]].append(h)
    for (part, layer, field, to), rows in sorted(group.items(), key=lambda x: -sum(r["n"] for r in x[1])):
        n = sum(r["n"] for r in rows)
        if n >= least and len(m.screens(rows)) > 1:
            say("GAP", "likely", "%s: %s%s changed by hand%s" % (part, layer + ", " if layer else "", field, " to " + to if to else ""), "the same change in %d of %d uses" % (n, max(n, m.count(part))), rows, "a need the part does not meet (variant, property, token), or a habit to correct")
    gone = collections.defaultdict(list)
    ids = {p["id"]: name for name, l in m.parts.items() for p in l}
    for d in m.detached:
        gone[ids.get(d["from"], d["name"])].append(d)
    for name, rows in sorted(gone.items(), key=lambda x: -len(x[1])):
        if len(rows) >= least:
            say("GAP", "likely", "%s: %d detached beside %d in use" % (name, len(rows), m.count(name)), "a part people take apart does not fit their case", rows, "what did they change after detaching")

    # Against its role
    raws = {t for t in m.tokens if m.raw(t)}
    layered = raws and len(raws) < len(m.tokens)
    grounds = {w for b in m.binds for w in words(b["token"] if b["on"] == "ground" else b.get("ground", ""))} - {"color", "colour", "container"}
    first = {"".join(words(p)) for p in m.parts} - {w for k in KINDS.values() for w in k} - STATUS
    group = collections.defaultdict(list)
    for b in m.binds:
        token, on, w = b["token"], b["on"], words(b["token"])
        owner = b["owner"].split("#")[0].split(":", 1)[1]
        kinds = {"text"} if "on" in w[:-1] else {k for k, v in KINDS.items() if v & set(w)}
        if token == "gone":
            group["certain", "a variable that no longer exists", "on " + on, "", ""].append(b)
            continue
        if token in raws:
            if layered:
                group["certain", token, "raw value used directly on " + {"ground": "a fill"}.get(on, on), "", "which role is meant here"].append(b)
            continue
        if on in FITS and kinds and not kinds & FITS[on]:
            group["likely", token, "a token for %s used on %s" % (" and ".join(sorted(kinds)), {"ground": "a fill"}.get(on, on)), "", "which role fits; is one missing"].append(b)
        ground = words(b.get("ground", ""))
        if on in ("text", "icon") and "on" in w[:-1] and ground and b["ground"] in m.tokens:
            pair, under = {x for x in w[w.index("on") + 1:] if x in grounds}, set(ground) | ({"surface"} if "background" in ground else set())
            if pair and (not pair <= under or "container" in under and "container" not in w and "surface" not in under):
                group["likely", token, "made to stand on %s, stands on %s" % (" ".join(w[w.index("on") + 1:]), b["ground"]), "", "contrast in every mode is only planned for the pair"].append(b)
        state = {STEM.get(x, x) for k, v in props(b.get("variant", "")).items() for x in words(k) + words(v)}
        mine = {STEM.get(x, x) for x in w} & {STEM.get(x, x) for x in STATES}
        has_state = any(x in ("state", "status", "interaction") for k in props(b.get("variant", "")) for x in words(k))
        if mine and has_state and not mine & state:
            group["likely", token, "a token for %s in %s" % ("/".join(sorted(mine)), b["variant"]), owner, "the token of this state, or one is missing"].append(b)
        context = set(words(owner + " " + b.get("variant", "")))
        if b["owner"].startswith("part:") and STATUS & set(w) and not context & SAYS_STATUS and on != "border":
            group["ask", token, "a status colour in %s, whose name and variants speak of no status" % owner, owner, "does it say something is wrong or right, or is it decoration"].append(b)
        if w and w[0] in first and w[0] not in "".join(words(owner)):
            group["likely", token, "a token of %s used in %s" % (w[0], owner), owner, "a shared role below both"].append(b)
    for (sure, token, what, _, ask), rows in sorted(group.items(), key=lambda x: (["certain", "likely", "ask"].index(x[0][0]), -sum(r["n"] for r in x[1]))):
        owners = sorted({r["owner"].split("#")[0].split(":", 1)[1] for r in rows})
        say("ROL", sure, "%s: %s" % (token, what), "in " + ", ".join(owners[:6]) + (" and %d more" % (len(owners) - 6) if len(owners) > 6 else ""), rows, ask)

    # Built by hand
    made, group = collections.defaultdict(list), collections.defaultdict(list)
    for name, list_ in m.parts.items():
        for p in list_:
            made[p["build"]].append(name)
    for s in m.shapes:
        group[s["build"]].append(s)
    told_ = set()
    for build, rows in sorted(group.items(), key=lambda x: (-len(x[0]), x[0])):
        n, loose = sum(r["n"] for r in rows), [r for r in rows if r["inside"] not in told_]
        if build in made:
            told_.add(build)
            say("REU", "likely", "%d frames built like %s without being it" % (n, " or ".join(sorted(set(made[build])))), build, rows, "same purpose? Then use the part; if it could not be used, why")
        elif sum(r["n"] for r in loose) >= least and len(m.screens(loose)) > 1:
            told_.add(build)
            say("REU", "ask", "the same build %d times and no part for it" % sum(r["n"] for r in loose), build, loose, "one purpose, or alike by chance; for one product a recipe, for several a part")
    return out


def _size(axes):
    n = 1
    for v in axes.values():
        n *= len(v)
    return n


def impact(m, proposals):
    out = []
    for p in proposals:
        kind = p.get("change")
        if kind not in BREAKS | ADDS | LOCAL | LOOKS:
            raise ValueError("%s: change is \"%s\", not one of %s" % (p.get("id"), kind, ", ".join(sorted(BREAKS | ADDS | LOCAL | LOOKS))))
        r = {"id": p["id"], "change": kind, "of": p.get("part") or p.get("token") or p.get("build", ""), "solves": p.get("solves", []), "notes": []}
        if not r["of"] and not p.get("places"):
            raise ValueError("%s names no part, token, build or places" % p["id"])
        limit = set(p.get("owners", []))
        mine = lambda row: not limit or row["owner"].split("#")[0].split(":", 1)[-1] in limit
        holders, rows = set(), []
        if p.get("token"):
            hang = {p["token"]}
            while kind != "rebind":
                more = {t for t, v in m.tokens.items() if any(x == "{%s}" % h for h in hang for x in v["values"].values())} - hang
                if not more:
                    break
                hang |= more
            if len(hang) > 1:
                r["notes"].append("tokens that point to it: " + ", ".join(sorted(hang - {p["token"]})))
            if p["token"] not in m.tokens and kind != "add-token":
                r["notes"].append("this token is in no map given: nothing was counted, which is not the same as unused")
            rows = [b for b in m.binds if b["token"] in hang and mine(b)] + [h for h in m.hand if h["to"] in hang and mine(h)]
            direct = {b["owner"][5:] for b in rows if b["owner"].startswith("part:")}
            holders = direct | {h for d in direct for h in m.holders(d)}
            if p.get("to") and p["token"] in m.tokens:
                if p["to"] not in m.tokens:
                    r["notes"].append("%s is in no map given: values not compared" % p["to"])
                else:
                    other, modes = m.differ(p["token"], p["to"])
                    r["notes"].append("looks the same in every mode read (%s)" % ", ".join(modes) if not other else "looks different in " + ", ".join(other) + (", the same in " + ", ".join(x for x in modes if x not in other) if len(other) < len(modes) else "") + ": look at contrast there")
        elif p.get("part"):
            name = p["part"]
            if name not in m.parts and not m.count(name):
                r["notes"].append("this part is in no map given: nothing was counted, which is not the same as unused")
            rows = [u for u in m.uses if u["part"] == name and mine(u) and (not p.get("variant") or props(p["variant"]).items() <= props(u["variant"]).items())]
            if kind != "use-part":
                holders = m.holders(name) if rows else set()
            lost = sum(h["n"] for h in m.hand if h["part"] == name and mine(h))
            if lost and kind in BREAKS:
                r["notes"].append("%d changes made by hand on it can be lost: try it on a copy" % lost)
            ids = {x["id"] for x in m.parts.get(name, [])}
            loose = [d for d in m.detached if d["from"] in ids or d["name"] == name]
            if loose and kind not in LOCAL:
                r["notes"].append("%d detached copies are not reached and stay as they are" % len(loose))
            if kind == "merge":
                if not p.get("into"):
                    raise ValueError("%s: merge needs \"into\"" % p["id"])
                a, b = [{(k, v) for x in m.parts.get(n, [{}])[0].get("variants", []) for k, v in props(x).items()} for n in (name, p["into"])]
                if name in m.parts and p["into"] in m.parts:
                    r["notes"].append("%s has no counterpart for: %s" % (p["into"], ", ".join("%s=%s" % x for x in sorted(a - b))) if a - b else "every value of its variants exists in " + p["into"] if a else "%s has no variants to carry over; compare parts and purpose by eye" % name)
                else:
                    r["notes"].append("variants not compared: both parts have to be in the maps")
        if p.get("build"):
            rows = [s for s in m.shapes if s["build"] == p["build"] and mine(s)]
        elif p.get("places") and not p.get("token") and kind in LOCAL | ADDS:
            rows = [{"n": 1, "owner": s["owner"], "file": s["file"]} for i in p["places"] for s in m.shapes + m.detached if i in s.get("at", [s.get("id")])][:len(p["places"])]
        # Screens that hold a part which holds it are reached as well, unless only single places are repaired there.
        through = [u for u in m.uses if u["part"] in holders and u["owner"].startswith("screen:")]
        r["places"] = sum(x["n"] for x in rows)
        r["parts"] = sorted(holders)
        r["screens"] = len(set(m.screens(rows)) | set(m.screens(through)))
        r["files"] = len({x["file"] for x in rows + through})
        r["way"] = "breaks" if kind in BREAKS else "adds" if kind in ADDS else "changes the look" if kind in LOOKS or holders or any("looks different" in x for x in r["notes"]) else "single places"
        if kind in ADDS:
            r["notes"].append("nothing that exists changes; the places counted are those that could move over")
        out.append(r)
    order = {"single places": 0, "adds": 1, "changes the look": 2, "breaks": 3}
    return sorted(out, key=lambda r: (order[r["way"]], r["screens"], r["places"]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("find"); a.add_argument("maps", nargs="+"); a.add_argument("--least", type=int, default=3); a.add_argument("--json")
    a = sub.add_parser("impact"); a.add_argument("proposals"); a.add_argument("maps", nargs="+"); a.add_argument("--json")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        m = Map(o.maps)
        if o.job == "find":
            rows = find(m, o.least)
            for r in rows:
                print("%-7s %-7s %s\n        %s. %s: %s%s" % (r["id"], r["sure"], r["what"], r["evidence"], "%d places on %d screens" % (r["places"], r["screens"]) if r["screens"] else "In the part itself", ", ".join(map(str, r["at"][:5])), "\n        Ask: " + r["ask"] if r["ask"] else ""))
            print("%d candidates from %d uses of %d parts. A person decides each by its purpose" % (len(rows), sum(u["n"] for u in m.uses), len({u["part"] for u in m.uses})))
            code = 1 if rows else 0
        else:
            rows = impact(m, json.loads(pathlib.Path(o.proposals).read_text(encoding="utf-8")))
            for r in rows:
                print("%-5s %s %s: %s. %d places, %d screens, %d files%s%s" % (r["id"], r["change"], r["of"], r["way"], r["places"], r["screens"], r["files"], "; inside " + ", ".join(r["parts"][:6]) if r["parts"] else "", "".join("\n      " + n for n in r["notes"])))
            print("Counted in the maps given. Code, other files and other products are not in these numbers. The order is by how much can go wrong, not by worth")
            code = 1 if any(r["way"] == "breaks" for r in rows) else 0
        for u in m.unseen():
            print("NOT SEEN  " + u)
        if o.json:
            pathlib.Path(o.json).write_text(json.dumps({"rows": rows, "not_seen": m.unseen()}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return code
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print("cannot do this: %s" % (err if isinstance(err, ValueError) else repr(err)))
        return 2


if __name__ == "__main__":
    sys.exit(main())
