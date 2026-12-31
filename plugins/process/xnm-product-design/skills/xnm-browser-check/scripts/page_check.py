#!/usr/bin/env python3
"""Measure a page or prototype in a real browser and report what is wrong with it: layout, cut text, contrast, names, keyboard, targets, motion.

    python page_check.py prototype/index.html                             everyday check, desktop and mobile
    python page_check.py index.html --set quick --view mobile
    python page_check.py index.html --set comprehensive --config check.json --out report
    python page_check.py index.html --only BRC-11,BRC-13 --theme dark      single questions
    python page_check.py index.html --retest report/report.json            are the earlier findings gone?

  --set quick|standard|comprehensive   how much is checked (default: standard); the catalogue is checks.json
  --config FILE    states, themes, exceptions, thresholds and levels of the project; the format stands in references/checks.md
  --axe FILE       axe.min.js of axe-core 4; also found in node_modules of this folder. Without it its rules are "unverified"
  --view, --theme, --locale, --ready, --timeout, --out, --authorized, --allow-origin, --profiles-file   as in page_run.py, which does the opening

It reads and measures. It changes no file of the page. Results of a check: pass, fail, warning (look at it), inconclusive (cannot be measured here),
not applicable, skipped (left out on purpose), blocked (the page or state did not come up), unverified (something needed is missing).
Only "pass" is a pass. Exit code 0: no "fail" and every state came up. 1: a "fail" or "blocked". 2: the call is wrong. 3: no browser, nothing was measured.

What it cannot say: that a page is accessible, that it looks good, that people can use it. The list "by hand" in the report names what is left.
"""
import argparse
import base64
import collections
import hashlib
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile

import importlib.util

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("page_run", HERE / "page_run.py")
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
Wrong = pr.Wrong

FORMAT = "page-check/1"
SETS = ("quick", "standard", "comprehensive")
LEVELS = ("critical", "major", "minor", "note")
KEYS = {"set", "checks", "views", "themes", "locale", "states", "ready", "primary", "exceptions", "thresholds", "levels", "fixed_display", "stretch", "dialogs", "design", "about"}
DESIGN = ("colors", "sizes", "fonts", "spacing", "corners")
STRETCH = {"long": "longer texts, simulated", "vietnamese": "Vietnamese letters, simulated", "large-text": "text at 200 %", "rtl": "written from right to left, simulated"}
# rules of the engine that ask what a check here asks already
SAME = {"color-contrast": "BRC-11", "button-name": "BRC-18", "link-name": "BRC-18", "label": "BRC-19", "select-name": "BRC-19", "html-has-lang": "BRC-21", "target-size": "BRC-22"}
FIELD = ("INPUT", "SELECT", "TEXTAREA")
NO_FIELD = ("submit", "button", "reset", "image")


def catalogue():
    return json.loads((HERE / "checks.json").read_text(encoding="utf-8"))


def read_config(path, known):
    if not path:
        return {}
    try:
        c = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Wrong("the configuration cannot be read: %s" % e)
    if not isinstance(c, dict) or set(c) - KEYS:
        raise Wrong("unknown in the configuration: %s" % (", ".join(sorted(set(c) - KEYS)) if isinstance(c, dict) else "it is no object"))
    for x in c.get("exceptions", []):
        if x.get("check") not in known or not x.get("where") or not x.get("reason") or not x.get("by"):
            raise Wrong("an exception needs check, where, reason and by (who agreed to it)")
    for k, v in c.get("levels", {}).items():
        if k not in known or v not in LEVELS:
            raise Wrong("levels: %s = %s is not known" % (k, v))
    if set(c.get("checks", [])) - set(known):
        raise Wrong("checks: not known: %s" % ", ".join(sorted(set(c["checks"]) - set(known))))
    if set(c.get("stretch", [])) - set(STRETCH):
        raise Wrong("stretch: there are %s" % ", ".join(STRETCH))
    limits, given = catalogue()["limits"], c.get("thresholds", {})
    if set(given) - set(limits) - {k + "_source" for k in limits}:
        raise Wrong("thresholds: there are %s, each with its source (such as target_source)" % ", ".join(limits))
    if any(k in limits and (isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0) for k, v in given.items()):
        raise Wrong("thresholds: each is a number")
    d = c.get("design", {})
    if not isinstance(d, dict) or set(d) - set(DESIGN) - {"source"} or any(not isinstance(d[k], list) or not d[k] for k in DESIGN if k in d):
        raise Wrong("design: lists named %s, and source" % ", ".join(DESIGN))
    if any(not re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", str(x)) for x in d.get("colors", [])):
        raise Wrong("design: colors are written as #rrggbb")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for k in ("sizes", "spacing", "corners") for x in d.get(k, [])) or any(not isinstance(x, str) for x in d.get("fonts", [])):
        raise Wrong("design: sizes, spacing and corners are numbers in CSS pixels, fonts are names")
    names = set()
    for s in c.get("states", []):
        if not s.get("name") or s["name"] in names or not isinstance(s.get("steps", []), list):
            raise Wrong("each state needs a name of its own and a list of steps")
        names.add(s["name"])
        for n, step in enumerate(s.get("steps", []), 1):
            pr.check_step(step, "state %s, step %d" % (s["name"], n))
    for d in c.get("dialogs", []):
        pr.check_step({"do": "click", "target": d.get("open")}, "dialogs")
    return c


def find_axe(given):
    for p in [given] + [pathlib.Path(x) / "node_modules" / "axe-core" / "axe.min.js" for x in (".", os.environ.get("AXE_HOME", "."))]:
        if p and pathlib.Path(p).is_file():
            return pathlib.Path(p).read_text(encoding="utf-8")
    if given:
        raise Wrong("there is no file %s" % given)
    return ""


def limit(config, name):
    """The number a check compares with: that of the project, else that of the catalogue."""
    return config.get("thresholds", {}).get(name, LIMITS[name]["value"])


def source_of(config, name):
    said = config.get("thresholds", {}).get(name + "_source")
    return " (%s)" % said if said else ""


LIMITS = catalogue()["limits"]


class Book:
    """Results and findings of a run."""

    def __init__(self, checks, wanted, config):
        self.checks, self.wanted, self.config = checks, wanted, config
        self.results = collections.defaultdict(dict)                 # check → {context: status}
        self.found, self.notes = [], []

    def on(self, *ids):
        return any(i in self.wanted for i in ids)

    def set(self, check, context, status):
        order = ("fail", "blocked", "unverified", "inconclusive", "warning", "pass", "not applicable")
        if check in self.wanted:
            old = self.results[check].get(context)
            self.results[check][context] = status if old is None else min(old, status, key=order.index)

    def judge(self, check, context, items, asked=True, status=None):
        """Items are faults; none means passed. `asked` False: there was nothing to look at."""
        if check not in self.wanted:
            return
        kind = "warning" if self.checks[check]["kind"] == "observation" else "fail"
        left = []
        for i in items:
            word, excuse = i.pop("status", None) or status or kind, self.excused(check, i)
            if excuse:
                i["excuse"] = excuse
            else:
                left.append(word)
            self.found.append(dict(i, check=check, context=context, status="accepted" if excuse else word))
        self.set(check, context, "not applicable" if not asked else "pass")
        for word in left:
            self.set(check, context, word)

    def excused(self, check, item):
        return next((x for x in self.config.get("exceptions", []) if x["check"] == check and x["where"] in (item.get("where"), item.get("kin"), item.get("label"))), None)


def item(f, seen, expected, key=None, **more):
    keep = {k: f[k] for k in ("where", "kin", "shape", "label", "box", "pinned") if k in f}
    return dict(keep, seen=seen, expected=expected, key=key or "", **more)


# ---------------------------------------------------------------- what the measurements mean

def static_checks(book, tab, ctx, config, width, stretched=False, touch=False):
    ask = lambda what, arg=None: tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", [what, arg])
    J = book.judge
    rt = ask("runtime")
    J("BRC-21", ctx, [] if rt["lang"] else [{"where": "html", "kin": "html", "label": "", "seen": "no lang attribute", "expected": "the language of the texts"}])
    J("BRC-09", ctx, [{"where": "html", "kin": "font", "label": n, "key": n, "seen": "the font \"%s\" did not load; another one is shown" % n, "expected": "the font, or no request for it"} for n in rt["fonts"]])
    if book.on("BRC-01"):
        s = ask("sideways")
        J("BRC-01", ctx, [item(f, "%d pixels wider than the window of %d" % (f["over"], width), "nothing wider than the window", f["where"]) for f in s["items"]]
          or ([{"where": "html", "kin": "html", "label": "", "seen": "the page is %d pixels wider than the window" % s["extra"], "expected": "nothing wider than the window"}] if s["extra"] > 1 else []))
    if book.on("BRC-03", "BRC-08"):
        cut = ask("cut")
        J("BRC-03", ctx, [item(f, "\"%s\" is cut by %s" % (f["text"], " and ".join(["%d pixels at the side" % f["x"]] * (f["x"] > 0) + ["%d pixels in height" % f["y"]] * (f["y"] > 0))), "all of the text can be read") for f in cut if not f["dots"]])
        J("BRC-08", ctx, [item(f, "\"%s\" ends with dots; no full text was found on the element" % f["text"], "a way to the full text") for f in cut if f["dots"] and not f["full"]])
    if book.on("BRC-04"):
        J("BRC-04", ctx, [item(f, "%s pixels of the marks in \"%s\" are cut (letters %s, line %s pixels)" % (f["lost"], f["text"], f["size"], f["line"]), "the whole letters") for f in ask("marks")])
    if book.on("BRC-10"):
        long = ask("lines")
        J("BRC-10", ctx, [item(f, "line height %s of the letter size" % f["rel"], "room between the lines of a longer text") for f in long if f["rel"] < 1.3], bool(long))
    if book.on("BRC-11"):
        parts, bad = ask("contrast"), []
        for f in parts:
            if f["exempt"]:
                continue
            if "why" in f:
                bad.append(item(f, "cannot be measured: %s" % f["why"], "at least %s:1; check by eye at the lightest and darkest place" % f["need"], f["why"], status="inconclusive"))
            elif f["ratio"] < f["need"]:
                bad.append(item(f, "%s on %s: %.2f:1 (\"%s\", %g pixels)" % (f["ink"], f["back"], f["ratio"], f["text"], f["size"]), "at least %s:1" % f["need"], f["ink"] + f["back"], measured={k: f[k] for k in ("ink", "back", "ratio", "need", "size", "weight")}))
        J("BRC-11", ctx, bad, any(not f["exempt"] for f in parts))
    if book.on("BRC-12"):
        fields = ask("edges")
        J("BRC-12", ctx, [item(f, "cannot be measured: %s" % f["why"], "at least 3:1", status="inconclusive") if "why" in f else item(f, "best contrast of border or fill %.2f:1 (%s on %s)" % (f["ratio"], f["edge"], f["back"]), "at least 3:1", f["edge"] + f["back"])
                           for f in fields if "why" in f or f["ratio"] < 3], bool(fields))
    if book.on("BRC-23"):
        J("BRC-23", ctx, [item(f, "%s has no value (rule %s, %s)" % (f["variable"], f["rule"], f["property"]), "a value in this theme", f["variable"]) for f in ask("variables")])
    if book.on("BRC-29"):
        J("BRC-29", ctx, [item(f, "the picture %s is not shown%s" % (f["src"], "; its text is \"%s\"" % f["alt"] if f["alt"] else ""), "the picture, or something made for its place", f["src"]) for f in ask("pictures")])
    if book.on("BRC-30"):
        J("BRC-30", ctx, [item(f, "the font \"%s\" is not on this computer; the next one of the list is shown" % f["family"], "the chosen font comes with the page, or the replacement was looked at", f["family"]) for f in ask("families")])
    if book.on("BRC-31"):
        J("BRC-31", ctx, [item(f, "its left edge is %g pixels away from that of %s" % (f["off"], f["to"]), "the same edge, or a distance that is meant", f["to"]) for f in ask("nearly")])
    if book.on("BRC-32") and not stretched:
        v, many = ask("values"), []
        for what, key, most in (("sizes of letters", "sizes", 9), ("kinds of corners", "corners", 4), ("kinds of shadows", "shadows", 3), ("families of letters", "families", 3)):
            if len(v[key]) > most:
                many.append({"where": "html", "kin": "html " + key, "label": what, "key": key, "seen": "%d %s: %s" % (len(v[key]), what, ", ".join("%s (%d)" % tuple(x) for x in v[key][:12])), "expected": "a few, each with a job; more than %d is worth a look" % most})
        J("BRC-32", ctx, many)
        rt["values"] = v
    if book.on("BRC-34"):
        J("BRC-34", ctx, [item(f, "\"%s\" breaks into %d lines" % (f["text"], f["n"]), "one line, or fewer things in the row", f["text"]) for f in ask("squeezed")])
    if book.on("BRC-35"):
        J("BRC-35", ctx, [item(f, "%d pixels to what stands before, %d to its own content" % (f["above"], f["below"]), "nearer to its own content") for f in ask("adrift")])
    if book.on("BRC-36") and not stretched:
        J("BRC-36", ctx, [item(f, "the middle of the small picture lies %g pixels %s that of the text" % (abs(f["off"]), "below" if f["off"] > 0 else "above"), "the same middle; for a drawing with its weight to one side by eye") for f in ask("middles")])
    if book.on("BRC-37") and not stretched:
        J("BRC-37", ctx, [item(f, "corner %g inside of corner %g, %d pixels apart" % (f["inner"], f["outer"], f["gap"]), "about %d, the outer corner less the distance" % f["fit"]) for f in ask("nested")])
    if book.on("BRC-38") and not stretched:
        J("BRC-38", ctx, [item(f, "the last of %d lines holds only \"%s\"" % (f["n"], f["word"]), "lines of like length: text-wrap: balance, or a break by hand") for f in ask("lone")])
    if book.on("BRC-39"):
        J("BRC-39", ctx, [item(f, "column \"%s\": %s" % (f["head"], " and ".join(["the numbers do not stand at the right edge"] * (not f["right"]) + ["the figures differ in width"] * (not f["even"]))), "aligned at the right or the decimal, figures of one width", f["head"]) for f in ask("columns")])
    if book.on("BRC-40") and not stretched:
        f = ask("leads")
        flat = f and (f["same"] > 2 or f["next"] and f["top"] < f["next"] * 1.15 or f["top"] < f["body"] * 1.25)
        J("BRC-40", ctx, [item(f["item"], "largest letters %g pixels, %d texts share them (%s); next %g, running text %g" % (f["top"], f["same"], "; ".join(f["first"]), f["next"], f["body"]), "one thing leads, by size, weight, ground or room; if it does so in another way, all is well")] if flat else [], bool(f))
    if book.on("BRC-33"):
        a = ask("answers")
        J("BRC-33", ctx, [item(f, "no rule for :hover or :active applies to it", "something changes when it is pointed at or pressed; a script may do that") for f in a["items"]] if not a["blind"] else [], bool(a["asked"]) and not a["blind"])
    if book.on("BRC-42"):
        h = ask("levels")
        J("BRC-42", ctx, [item(f, "level %d comes after level %d (\"%s\")" % (f["level"], f["last"], f["before"]), "level %d; the size is set in the style" % (f["last"] + 1)) for f in h["items"]], h["asked"])
    if book.on("BRC-43") and not stretched:
        bad, least, source = [], limit(config, "text"), source_of(config, "text")
        for f in ask("small", least):
            if f["runs"]:
                bad.append(item(f, "\"%s\" is set in %g pixels" % (f["text"], f["size"]), "text to read in at least %g CSS pixels%s; 14 to 16 is usual" % (least, source), "%g" % f["size"], measured={"size": f["size"], "need": least}))
            elif f["size"] < least - 1:
                bad.append(item(f, "the short text \"%s\" is set in %g pixels" % (f["text"], f["size"]), "larger, or not needed to be read", "short %g" % f["size"], status="warning"))
        J("BRC-43", ctx, bad)
    if book.on("BRC-44"):
        J("BRC-44", ctx, [item(f, "the letters of \"%s\" are filled with a gradient" % f["text"], "one colour, unless the gradient says something here") for f in ask("gradientText")])
    if book.on("BRC-45"):
        J("BRC-45", ctx, [item(f, "a stripe of %g pixels at its %s edge (%s)" % (f["wide"], f["side"], f["ink"]), "a sign that says what it means, or no stripe", f["ink"]) for f in ask("stripes")])
    if book.on("BRC-46"):
        J("BRC-46", ctx, [item(f, "boxes three deep, for example %s" % f["inner"], "one box; inside it headings, room and lines") for f in ask("boxes")])
    if book.on("BRC-47"):
        J("BRC-47", ctx, [item(f, "%d equal blocks, each with a small picture above a heading and a text" % f["n"], "size and place by weight, or a plain list; if they are equal and the pictures help, all is well") for f in ask("triplets")])
    if not stretched:
        craft_checks(book, ask, ctx, config, width, touch)
    if book.on("BRC-02", "BRC-05", "BRC-06", "BRC-18", "BRC-19", "BRC-22", "BRC-26"):
        cs = ask("controls")
        live = [c for c in cs if (c["drawn"] or c["stand"]) and not c["disabled"]]
        J("BRC-02", ctx, [item(c, "it lies outside the area that can be seen or scrolled to" if c.get("lost") else "more than half of it is cut off, and the area does not scroll", "it can be reached") for c in live if c.get("lost") or c.get("partly")]
          + [item(c, "it moved out of the page", "it can be reached") for c in cs if stretched and c["off"] and not c["disabled"]], bool(live))
        J("BRC-06", ctx, [item(c, "%s lies on top of its middle" % c["cover"]["where"], "a press in the middle reaches it", c["cover"]["where"]) for c in live if not c.get("lost") and not c.get("partly") and not c.get("middle", True) and "cover" in c], bool(live))
        J("BRC-05", ctx, overlaps(live), len(live) > 1)
        real = [c for c in live if c["tag"] not in FIELD or c["type"] in NO_FIELD]
        fields = [c for c in cs if (c["drawn"] or c["stand"]) and c["tag"] in FIELD and c["type"] not in NO_FIELD]
        J("BRC-18", ctx, [item(c, "no text, no aria-label, no title", "a name that says what it does", c["where"]) for c in real if not c["name"]], bool(real))
        J("BRC-19", ctx, [item(c, "no label" + (", only the placeholder \"%s\"" % c["placeholder"] if c["placeholder"] else ""), "a label connected to the field", c["where"]) for c in fields if not c["name"]], bool(fields))
        least = limit(config, "target")
        J("BRC-22", ctx, small_targets(live, least, config.get("thresholds", {}).get("target_source")), bool(live))
        J("BRC-26", ctx, odd_ones(live), len(live) > 3)
    return rt


def craft_checks(book, ask, ctx, config, width, touch):
    """Type, colour and room. The numbers come from the catalogue or the project, never from here."""
    J, n, said = book.judge, lambda *names: [limit(config, x) for x in names], lambda x: source_of(config, x)
    if not book.on(*("BRC-%d" % i for i in range(48, 72))):
        return
    has = ask("subjects")
    if book.on("BRC-48"):
        J("BRC-48", ctx, [item(f, "about %d letters in the widest of %d lines" % (f["letters"], f["n"]), "at most %g%s; 45 to 75 is usual, and a table or code may be wider" % (f["most"], said("line"))) for f in ask("longLines", n("line", "line_wide"))], has["text"])
    if book.on("BRC-49"):
        J("BRC-49", ctx, [item(f, "%g pixels (%d texts) beside %g (%d), %.2f times" % (f["large"], f["b"], f["small"], f["a"], f["large"] / f["small"]), "one size, or a step of at least %g times%s; a dense screen may want finer ones" % (limit(config, "step"), said("step")), "%g %g" % (f["small"], f["large"])) for f in ask("steps", limit(config, "step"))], has["text"])
    if book.on("BRC-50"):
        J("BRC-50", ctx, [item(f, "level %d in %g pixels, level %d in %g" % (f["n"], f["size"], f["other"], f["bigger"]) if f["kind"] == "order" else "level %d looks like the text below it, %g pixels" % (f["n"], f["size"]), "a higher rank looks at least as strong, and a heading differs from its text") for f in ask("ranks")], has["heads"])
    if book.on("BRC-51"):
        J("BRC-51", ctx, [item(f, "%d letters in capitals: \"%s\"" % (f["n"], f["text"]), "sentence case for more than %g letters%s" % (limit(config, "capitals"), said("capitals"))) for f in ask("shouting", limit(config, "capitals"))], has["text"])
    if book.on("BRC-52"):
        why = {"joined": "none: the letters of this script are joined", "loose": "at most %g in running text" % limit(config, "loose"), "tight": "no less than -%g in running text" % limit(config, "tight"), "title": "no less than -%g in a title" % limit(config, "tight_title")}
        J("BRC-52", ctx, [item(f, "%g of the size between the letters of \"%s\"" % (f["em"], f["text"]), why[f["why"]], "%s %g" % (f["why"], f["em"])) for f in ask("spacing", n("loose", "tight", "tight_title"))], has["text"])
    if book.on("BRC-53"):
        J("BRC-53", ctx, [item(f, "set to both edges, without hyphens, about %d letters in a line" % f["letters"], "aligned at the start; to both edges from about %g letters on" % limit(config, "justified")) for f in ask("justified", limit(config, "justified"))], has["text"])
    if book.on("BRC-54"):
        J("BRC-54", ctx, [item(f, "line height %g of the size" % f["rel"], "between %g and %g for this text" % (f["least"], f["high"]), "%g" % f["rel"]) for f in ask("titles", n("title_low", "title_marks", "title_high"))], has["heads"])
    if book.on("BRC-55"):
        J("BRC-55", ctx, [item(f, "%d centred lines" % f["n"], "at most %g%s, or aligned at the start" % (limit(config, "centred"), said("centred"))) for f in ask("centred", limit(config, "centred"))], has["text"])
    if book.on("BRC-56"):
        J("BRC-56", ctx, [item(f, "text of %g pixels in a field" % f["size"], "at least %g on a phone%s" % (limit(config, "field_text"), said("field_text"))) for f in ask("fieldText", limit(config, "field_text"))] if touch else [], touch)
    if book.on("BRC-57"):
        J("BRC-57", ctx, [item(f, "%s beside %s, %.2f:1, and no underline or other sign" % (f["ink"], f["beside"], f["ratio"]), "an underline, or at least %g:1 between the two and a sign under pointer and focus" % limit(config, "link"), f["ink"] + f["beside"]) for f in ask("quietLinks", limit(config, "link"))], has["links"])
    if book.on("BRC-58"):
        J("BRC-58", ctx, [item(f, "the hint \"%s\" cannot be measured: %s" % (f["hint"], f["why"]), "at least %g:1" % limit(config, "hint"), f["why"], status="inconclusive") if "why" in f else item(f, "the hint \"%s\", %s on %s: %.2f:1" % (f["hint"], f["ink"], f["back"], f["ratio"]), "at least %g:1" % limit(config, "hint"), f["ink"] + f["back"]) for f in ask("hints", limit(config, "hint"))], has["fields"])
    own = config.get("design", {})
    ref = " (%s)" % own["source"] if own.get("source") else ""
    if book.on("BRC-59"):
        J("BRC-59", ctx, [item(f, "%s as %s, %d places" % (f["ink"], f["job"], f["n"]), "a colour of the project%s; the nearest is %s" % (ref, f["near"]), f["job"] + f["ink"]) for f in ask("offPalette", own["colors"])] if "colors" in own else [], "colors" in own)
    if book.on("BRC-60"):
        have = {k: own[k] for k in ("sizes", "fonts") if k in own}
        J("BRC-60", ctx, [item(f, "%s %s" % (f["what"], f["value"]), "one of the project%s: %s" % (ref, ", ".join(map(str, own["sizes" if f["what"] == "size" else "fonts"]))), f["what"] + f["value"]) for f in ask("offType", have)] if have else [], bool(have))
    if book.on("BRC-61"):
        have = {k: own[k] for k in ("spacing", "corners") if k in own}
        J("BRC-61", ctx, [item(f, "%s of %g pixels, %d places" % (f["what"], f["value"], f["n"]), "a step of the project%s: %s" % (ref, ", ".join("%g" % x for x in own["corners" if f["what"] == "corner" else "spacing"])), "%s %g" % (f["what"], f["value"])) for f in ask("offScale", have)] if have else [], bool(have))
    if book.on("BRC-62"):
        J("BRC-62", ctx, [item(f, "%s (%d places) and %s (%d), both as %s" % (f["a"], f["na"], f["b"], f["nb"], f["job"]), "one colour, or a difference that is seen", f["job"] + f["a"] + f["b"]) for f in ask("twins", limit(config, "twins"))], has["text"])
    if book.on("BRC-63"):
        f = ask("hues")
        J("BRC-63", ctx, [item(f["item"], "%d families of strong hues: %s" % (f["n"], ", ".join(f["first"])), "at most %g%s, unless each stands for something, as in a chart or a map" % (limit(config, "hues"), said("hues")), "hues")] if f["n"] > limit(config, "hues") else [], f["n"] > 0)
    if book.on("BRC-64"):
        J("BRC-64", ctx, [item(f, "grey %s on %s" % (f["ink"], f["back"]), "quiet text in the hue of its ground", f["ink"] + f["back"]) for f in ask("greyOnColour")], has["text"])
    if book.on("BRC-65"):
        J("BRC-65", ctx, [item(f, "a gradient from %s to %s" % (f["from"], f["to"]), "a ground with a reason in the subject or the brand", f["from"] + f["to"]) for f in ask("violet")], has["boxes"])
    if book.on("BRC-66"):
        J("BRC-66", ctx, [item(f, "a shadow of %g pixels in %s on all sides" % (f["blur"], f["ink"]), "no glow, unless something here gives light", f["ink"]) for f in ask("glow")], has["boxes"])
    if book.on("BRC-67"):
        J("BRC-67", ctx, [item(f, "%d headings, each with a small label above it: %s" % (f["n"], ", ".join("\"%s\"" % x for x in f["first"])), "a label only where it says something the heading does not") for f in ask("kickers")], has["heads"])
    if book.on("BRC-68"):
        J("BRC-68", ctx, [item(f, "%g pixels between letters of %g and the side of %s" % (f["room"], f["size"], f["by"]), "at least %g of the size%s; %g pixels are enough for any size" % (limit(config, "cramped"), said("cramped"), limit(config, "edge_large"))) for f in ask("cramped", [limit(config, "cramped"), limit(config, "edge_large")])], has["text"])
    if book.on("BRC-69"):
        J("BRC-69", ctx, [item(f, "%d pixels to the edge of the window" % f["room"], "at least %g" % f["least"]) for f in ask("windowEdge", n("edge_small", "edge_large"))], has["text"])
    if book.on("BRC-70"):
        J("BRC-70", ctx, [item(f, "%d of %d headings have the same room above and below, for example %d pixels" % (f["n"], f["of"], f["room"]), "clearly more above than below") for f in ask("evenRoom")], has["heads"])
    if book.on("BRC-71"):
        J("BRC-71", ctx, [item(f, "%d filled buttons of one look: %s" % (f["n"], ", ".join("\"%s\"" % x for x in f["names"])), "one that leads, if one is meant to") for f in ask("rivals")], has["buttons"])


def overlaps(live):
    out = []
    for n, a in enumerate(live):
        for b in live[n + 1:]:
            x, y, p, q = a.get("area"), b.get("area"), a["box"], b["box"]
            if not x or not y or a["where"] in b["where"] or b["where"] in a["where"] or a["pinned"] != b["pinned"] or a.get("lost") or b.get("lost"):
                continue
            w, h = min(p["x"] + p["w"], q["x"] + q["w"]) - max(p["x"], q["x"]), min(p["y"] + p["h"], q["y"] + q["h"]) - max(p["y"], q["y"])
            small = min(p["w"] * p["h"], q["w"] * q["h"])
            if w > 2 and h > 2 and 0.1 * small < w * h < 0.98 * small:           # one wholly inside the other is a pattern, such as a button in a field
                out.append(item(a, "it shares %d by %d pixels with \"%s\"" % (w, h, b["label"] or b["where"]), "each has its own place", " ".join(sorted((a["where"], b["where"])))))
    return out


def small_targets(live, least, source=None):
    """WCAG 2.5.8: below the size only with room around it: a circle of that size on its middle meets no other target and no other such circle."""
    t = [c for c in live if c.get("area") and not c.get("lost")]
    mid = lambda a: (a["x"] + a["w"] / 2, a["y"] + a["h"] / 2)
    little = lambda c: c["area"]["w"] < least - 0.5 or c["area"]["h"] < least - 0.5
    out = []
    for c in t:
        if not little(c) or c["inline"]:
            continue
        x, y = mid(c["area"])
        for o in t:
            if o is c or o["where"] == c["where"]:
                continue
            a = o["area"]
            if little(o):
                close = ((mid(a)[0] - x) ** 2 + (mid(a)[1] - y) ** 2) ** 0.5 < least - 0.5
            else:
                dx, dy = max(a["x"] - x, 0, x - a["x"] - a["w"]), max(a["y"] - y, 0, y - a["y"] - a["h"])
                close = (dx * dx + dy * dy) ** 0.5 < least / 2 - 0.5
            if close:
                out.append(item(c, "%d by %d pixels, and \"%s\" is close" % (round(c["area"]["w"]), round(c["area"]["h"]), o["label"] or o["where"]), "%g by %g CSS pixels or that much room%s" % (least, least, " (%s)" % source if source else "")))
                break
    return out


def odd_ones(live):
    """One of at least four controls of the same make whose look differs, while all the others agree."""
    kin = collections.defaultdict(list)
    for c in live:
        if c["drawn"] and "." in c["kin"]:
            kin[c["kin"]].append(c)
    out = []
    for group in kin.values():
        for prop, word in (("radius", "corner radius"), ("size", "letter size"), ("side", "inner space at the side")):
            n = collections.Counter(c["look"][prop] for c in group)
            if len(group) >= 4 and len(n) == 2 and min(n.values()) == 1:
                odd, usual = n.most_common()[1][0], n.most_common()[0][0]
                out.append(item(next(c for c in group if c["look"][prop] == odd), "%s %s; the other %d have %s" % (word, odd, len(group) - 1, usual), "a possible slip; it may be meant", prop))
    return out


def keyboard_checks(book, tab, ctx):
    ask, page = (lambda what: tab.page.evaluate("w => window.__pageCheck(w)", what)), tab.page
    ids = ("BRC-07", "BRC-13", "BRC-14", "BRC-15", "BRC-16")
    if not book.on(*ids):
        return
    cs = [c for c in ask("controls") if (c["drawn"] or c["stand"]) and not c["disabled"] and not c.get("lost")]
    page.evaluate("() => { if (document.activeElement) document.activeElement.blur(); getSelection().removeAllRanges(); scrollTo(0, 0); }")
    in_dialog, seen, order, unseen, hidden, blind = ask("dialog"), {}, [], [], [], []
    trap, left = None, 0
    for n in range(min(len(cs) * 2 + 12, 200)):
        page.keyboard.press("Tab")
        f = ask("focused")
        if f is None:
            left += bool(order)                                           # the browser may begin in the middle of the page: go on once, up to the first one again
            if left > 1:
                break
            continue
        if f["where"] in seen:
            if f["where"] != order[0] or in_dialog:                      # not once around the page, but back to a part of it
                trap = order[order.index(f["where"]):]
            break
        seen[f["where"]] = f
        order.append(f["where"])
        if not f["drawn"] and not any(c["where"] == f["where"] and c["stand"] for c in cs):
            unseen.append(f)
        elif f["hidden"]:
            hidden.append(f)
        elif book.on("BRC-13") and len(order) <= 60 and f["drawn"]:
            v, size = f["view"], page.viewport_size
            x, y = max(0, v["x"] - 8), max(0, v["y"] - 8)
            clip = {"x": x, "y": y, "width": min(size["width"], v["x"] + v["w"] + 8) - x, "height": min(size["height"], v["y"] + v["h"] + 8) - y}
            if clip["width"] > 1 and clip["height"] > 1:
                take = lambda: page.screenshot(clip=clip, animations="disabled", caret="hide")
                with_focus = take()
                page.evaluate("() => { window.__was = document.activeElement; window.__was.blur(); }")
                without = take()
                page.evaluate("() => window.__was.isConnected && window.__was.focus({preventScroll: true})")
                if with_focus == without:
                    blind.append(f)
    if trap and in_dialog and all(seen[w]["dialog"] for w in trap):
        trap = None                                                       # a modal dialog is meant to keep the focus
    if trap and len(trap) < len([c for c in cs if c["tab"] >= 0]):
        for _ in range(len(trap) + 2):
            page.keyboard.press("Shift+Tab")
        f = ask("focused")
        if f is None or f["where"] not in trap:
            trap = None
    else:
        trap = None
    book.judge("BRC-15", ctx, [item(seen[trap[0]], "Tab and Shift+Tab stay between: %s" % ", ".join("\"%s\"" % (seen[w]["label"] or w) for w in trap[:5]), "Tab leaves it")] if trap else [], bool(order))
    book.judge("BRC-07", ctx, [item(f, "it gets the focus and cannot be seen", "visible while it has the focus", f["where"]) for f in unseen], bool(order))
    book.judge("BRC-16", ctx, [item(f, "nothing of it can be seen while it has the focus", "at least a part is visible", f["where"]) for f in hidden], bool(order))
    book.judge("BRC-13", ctx, [item(f, "no pixel in and around it changes when it gets the focus", "a visible change") for f in blind], bool(order))
    if trap:
        book.set("BRC-14", ctx, "inconclusive")
        return
    names = {c["where"] for c in cs}
    radios = lambda c: c["type"] == "radio" or c["role"] == "radio"
    missed = [c for c in cs if c["where"] not in seen and not c.get("composite") and not (radios(c) and any(radios(o) and o["where"] in seen for o in cs))]
    book.judge("BRC-14", ctx, [item(c, "Tab never reaches it%s" % (" (tabindex is %d)" % c["tab"] if c["tab"] < 0 else ""), "it can be reached and used without a mouse", c["where"]) for c in missed], bool(names))


def pointer_checks(book, ctx, view, config, make, most=60):
    """Contrast of texts while a pointer rests on them, in a fresh page. What is too pale without a pointer is BRC-11."""
    if not book.on("BRC-41", "BRC-72"):
        return
    if view["touch"]:
        book.set("BRC-41", ctx, "not applicable")                         # nothing hovers there
        book.set("BRC-72", ctx, "not applicable")
        return
    tab = make()
    try:
        ask, bad, jumps, looked = lambda what, arg=None: tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", [what, arg]), [], [], 0
        n = ask("hoverable")
        if n > most:
            book.notes.append("%s: %d kinds of things to point at; the first %d were looked at for contrast under a pointer." % (ctx, n, most))
        for i in range(min(n, most)):
            tab.page.mouse.move(0, 0)
            rest = {f["where"]: f for f in ask("hoverSeen", i)["parts"]}
            at = ask("hoverAt", i)
            if not at:
                continue                                                  # it is gone or covered: BRC-06
            stood = ask("around", i) if book.on("BRC-72") else {}
            tab.page.mouse.move(at["x"], at["y"])
            now = ask("hoverSeen", i)
            if not now["on"]:
                continue
            looked += 1
            if stood:
                moved = [(w, max(abs(b[0] - stood[w][0]), abs(b[1] - stood[w][1]))) for w, b in ask("around", i).items() if w in stood]
                moved = [m for m in moved if m[1] >= limit(config, "jump")]
                if moved:
                    jumps.append(item(ask("hovered", i), "%s moves by %g pixels when a pointer rests here%s" % (moved[0][0], round(moved[0][1], 1), "; %d more move" % (len(moved) - 1) if len(moved) > 1 else ""), "the neighbours stay where they are"))
            for f in now["parts"]:
                was = rest.get(f["where"], {})
                if f["exempt"] or was.get("ratio", 99) < was.get("need", 0):
                    continue
                if "why" in f:
                    if "why" not in was:
                        bad.append(item(f, "cannot be measured under a pointer: %s" % f["why"], "at least %s:1" % f["need"], f["why"], status="inconclusive"))
                elif f["ratio"] < f["need"] and (f["ink"], f["back"]) != (was.get("ink"), was.get("back")):
                    bad.append(item(f, "under a pointer %s on %s: %.2f:1 (\"%s\"%s)" % (f["ink"], f["back"], f["ratio"], f["text"], "; before %.2f:1" % was["ratio"] if "ratio" in was else ""), "at least %s:1 there too" % f["need"], f["ink"] + f["back"], measured={k: f[k] for k in ("ink", "back", "ratio", "need", "size", "weight")}))
        same = {(f["where"], f["key"]): f for f in bad}
        book.judge("BRC-41", ctx, list(same.values()), looked > 0)
        book.judge("BRC-72", ctx, jumps, looked > 0)
    finally:
        tab.close()


def dialog_checks(book, browser, source, setting, ctx, config, make):
    """Each dialog in a fresh page: open with the keyboard, walk, close with Escape."""
    if not book.on("BRC-17"):
        return
    tab = make()
    try:
        found = tab.page.evaluate("() => [...document.querySelectorAll('[aria-haspopup=dialog]')].filter(e => e.checkVisibility()).map(e => (e.getAttribute('aria-label') || e.innerText).trim())")
    finally:
        tab.close()
    openers = [d["open"] for d in config.get("dialogs", [])] or [{"role": "button", "name": n} for n in dict.fromkeys(found) if n]
    bad = []
    for target in openers:
        tab = make()
        try:
            one = tab.find(target)
            if one.count() != 1:
                book.notes.append("The control for a dialog, %s, was found %d times in %s." % (pr.named(target), one.count(), ctx))
                continue
            f = {"where": pr.named(target), "kin": "dialog", "label": pr.named(target)}
            one.focus()
            tab.page.keyboard.press("Enter")
            tab.page.wait_for_timeout(250)
            ask = lambda what: tab.page.evaluate("w => window.__pageCheck(w)", what)
            if not ask("dialog"):
                bad.append(item(f, "Enter opened no modal dialog", "the dialog opens", "open", status="inconclusive"))
                continue
            here = lambda: (ask("focused") or {"dialog": False})["dialog"]
            wrong = [] if here() else ["the focus stays behind the dialog"]
            for key in ["Tab"] * 12 + ["Shift+Tab"] * 3:
                tab.page.keyboard.press(key)
                now = ask("focused")
                if now is not None and not now["dialog"]:
                    wrong.append("%s leads out of it to \"%s\"" % (key, now["label"]))
                    break
            tab.page.keyboard.press("Escape")
            tab.page.wait_for_timeout(250)
            if ask("dialog"):
                wrong.append("Escape does not close it")
            elif not tab.find(target).evaluate("e => e === document.activeElement"):
                wrong.append("after closing, the focus is not back on the control that opened it")
            bad += [item(f, "; ".join(wrong), "focus inside, Escape closes, focus back", "keep")] if wrong else []
        finally:
            tab.close()
    book.judge("BRC-17", ctx, bad, bool(openers))


def engine_checks(book, tab, ctx, axe):
    if not book.on("BRC-20"):
        return
    if not axe:
        book.set("BRC-20", ctx, "unverified")
        return
    tab.page.evaluate(axe)
    r = tab.page.evaluate("() => axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}, resultTypes: ['violations','incomplete']}).then(r => ({version: r.testEngine.version, "
                          "violations: r.violations.map(v => ({id: v.id, help: v.help, tags: v.tags, impact: v.impact, nodes: v.nodes.map(n => ({target: n.target.flat().join(' '), why: n.failureSummary}))})), "
                          "incomplete: r.incomplete.map(v => ({id: v.id, help: v.help, nodes: v.nodes.map(n => ({target: n.target.flat().join(' ')}))}))}))")
    book.engine = r["version"]
    bad = []
    for v in r["violations"]:
        crit = [t for t in v["tags"] if t.startswith("wcag") and t[4:].isdigit()]
        for n in v["nodes"]:
            if SAME.get(v["id"]) not in book.wanted:
                bad.append({"where": n["target"], "kin": v["id"], "label": "", "key": v["id"], "seen": "%s (rule %s%s)" % (v["help"], v["id"], ", " + ", ".join(crit) if crit else ""), "expected": (n["why"] or "").split("\n")[-1].strip()[:200], "impact": v["impact"]})
    for v in r["incomplete"]:
        if SAME.get(v["id"]) not in book.wanted:
            bad.append({"where": v["nodes"][0]["target"] if v["nodes"] else "", "kin": v["id"], "label": "", "key": v["id"], "seen": "%s: the engine could not decide for %d elements" % (v["help"], len(v["nodes"])), "expected": "look at it by hand", "status": "inconclusive"})
    book.judge("BRC-20", ctx, bad)


# ---------------------------------------------------------------- one run

def run(browser, source, views, themes, states, book, config, axe, folder, locale, timeout, ready, stretch):
    pictures, contexts = {}, []
    script = (HERE / "measure.js").read_text(encoding="utf-8")

    def make(v, theme, state, reduced=False, where=None):
        tab = pr.Tab(browser, source, v, theme=theme, locale=locale, reduced=reduced, timeout=timeout, clock=bool(state.get("clock")))
        why = tab.open(state.get("start", "")) or tab.wait_for(state.get("ready", ready if not state.get("start") else None))
        if not why and state.get("steps"):
            steps, status = pr.carry_out(tab, [s for s in state["steps"] if "shot" not in s])
            bad = [s for s in steps if s["result"] == "failed"]
            why = "step %d of the state did not work: %s" % (bad[0]["step"], bad[0]["seen"]) if status != "passed" else ""
        if why:
            tab.close()
            raise pr.Unavailable(why)
        # an entrance that ends is taken to its end, so that nothing is measured halfway
        tab.page.evaluate("() => { for (const a of document.getAnimations()) try { if (a.effect && a.effect.getComputedTiming().endTime !== Infinity) a.finish(); } catch (e) { /* cannot be finished */ } }")
        tab.page.evaluate(script)
        return tab

    for v in views:
        for theme in themes:
            for state in states:
                ctx = ", ".join([v["name"], theme] + ([state["name"]] if state["name"] else []))
                contexts.append(ctx)
                try:
                    tab = make(v, theme, state)
                except pr.Unavailable as why:
                    for c in book.wanted:
                        book.set(c, ctx, "blocked")
                    book.notes.append("%s: %s" % (ctx, why))
                    continue
                try:
                    p = pr.problems_of(tab, "")
                    blank = tab.page.evaluate(pr.BLANK)
                    top = {"where": "html", "kin": "html", "label": ""}
                    book.judge("BRC-28", ctx, [item(top, "nothing can be seen", "content")] if blank else [])
                    book.judge("BRC-27", ctx, [item(top, x, "no error", x) for x in p["page_errors"] + p["console_errors"]] + [item(top, "missing: %s (%s)" % (x["address"], x["reason"]), "the file", x["address"]) for x in p["failed_files"]]
                               + [item(top, "refused: %s (%s)" % (x["address"], x["reason"]), "a page that works by itself, or the origin allowed on purpose", x["address"], status="inconclusive") for x in p["refused"]])
                    if blank:
                        for c in book.wanted - {"BRC-27", "BRC-28"}:
                            book.set(c, ctx, "blocked")                   # nothing there to look at is no pass
                        continue
                    name = ctx.replace(", ", "-").replace(" ", "-")
                    static_checks(book, tab, ctx, config, v["width"], touch=v["touch"])
                    if any(f["context"] == ctx for f in book.found):
                        tab.shot(folder / (name + ".png"), True)
                        pictures[ctx] = name + ".png"
                    keyboard_checks(book, tab, ctx)
                    if ctx not in pictures and any(f["context"] == ctx for f in book.found):
                        tab.page.evaluate("() => scrollTo(0, 0)")
                        tab.shot(folder / (name + ".png"), True)
                        pictures[ctx] = name + ".png"
                    engine_checks(book, tab, ctx, axe)
                finally:
                    tab.close()
                pointer_checks(book, ctx, v, config, lambda: make(v, theme, state))
                if not state["name"]:
                    dialog_checks(book, browser, source, None, ctx, config, lambda: make(v, theme, state))
                if state["name"] or theme != themes[0]:
                    continue
                if book.on("BRC-24", "BRC-25"):
                    tab = make(v, theme, state, reduced=True)
                    try:
                        tab.page.wait_for_timeout(1200)
                        moving, there = [tab.page.evaluate("w => window.__pageCheck(w)", w) for w in ("motion", "visibleText")]
                    finally:
                        tab.close()
                    tab = make(v, theme, state)
                    try:
                        tab.page.wait_for_timeout(1200)
                        before = tab.page.evaluate("w => window.__pageCheck(w)", "visibleText")
                    finally:
                        tab.close()
                    book.judge("BRC-24", ctx, [item(f, "\"%s\" goes on without end" % f["animation"], "it stops, or it tells something that is needed", f["animation"], **({"status": "warning"} if f["busy"] else {})) for f in moving])
                    have = {t["text"] for t in there}
                    book.judge("BRC-25", ctx, [{"where": t["where"], "kin": "text", "label": t["text"], "key": t["where"], "seen": "\"%s\" is only there with motion" % t["text"], "expected": "the same content"} for t in before if t["text"] not in have])
                usual = {(f["check"], f.get("where")) for f in book.found if f["context"] == ctx}
                for how in stretch:
                    tab, sub = make(v, theme, state), Book(book.checks, {c for c in ("BRC-01", "BRC-02", "BRC-03", "BRC-04", "BRC-06") if c in book.wanted}, config)
                    at = "%s, %s" % (ctx, STRETCH[how])
                    try:
                        tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", ["stretch", how])
                        tab.settle()
                        static_checks(sub, tab, at, config, v["width"], True)
                        sub.found = [f for f in sub.found if (f["check"], f.get("where")) not in usual]
                        if sub.found:
                            name = (ctx + "-" + how).replace(", ", "-").replace(" ", "-")
                            tab.shot(folder / (name + ".png"), True)
                            pictures[at] = name + ".png"
                    finally:
                        tab.close()
                    contexts.append(at)
                    for f in sub.found:
                        book.found.append(dict(f, simulated=STRETCH[how]))
                    for c, r in sub.results.items():
                        book.set(c, at, r[at] if r[at] != "fail" or any(f["check"] == c and f["status"] == "fail" for f in sub.found) else "pass")
    return contexts, pictures


# a habit of the whole page: one finding for each value, whatever carries it
ONE_CAUSE = ("BRC-48", "BRC-51", "BRC-52", "BRC-53", "BRC-54", "BRC-55", "BRC-56", "BRC-57", "BRC-58", "BRC-64", "BRC-66", "BRC-68", "BRC-69")


def consolidate(book, primary=()):
    """One finding for one cause: the same check on the same component with the same values. The places stay listed."""
    groups = collections.OrderedDict()
    for f in book.found:
        generic = "." not in f.get("kin", "") or book.checks[f["check"]]["area"] in ("layout",) and f["check"] != "BRC-05"
        who = f.get("kin") if not generic or f["check"] in ("BRC-11", "BRC-20", "BRC-23", "BRC-09", "BRC-41", *ONE_CAUSE) else f.get("shape") if f["check"] in ("BRC-03", "BRC-13") and f.get("shape") else f.get("where")
        key = (f["check"], f["status"], f.get("key") or "", who)
        groups.setdefault(key, []).append(f)
    out = []
    for (check, status, key, who), items in groups.items():
        c, first = book.checks[check], items[0]
        level = book.config.get("levels", {}).get(check) or ("note" if status in ("warning", "inconclusive") else c["level"])
        main = [i for i in items if i.get("where") in primary or i.get("label") in primary]
        if main and status == "fail" and level in ("major", "minor") and check not in book.config.get("levels", {}):
            level = LEVELS[LEVELS.index(level) - 1]
        places = list(collections.OrderedDict.fromkeys(i.get("where", "") for i in items))
        out.append({"id": "F-" + hashlib.sha256("|".join((check, key if isinstance(key, str) else "", str(who))).encode()).hexdigest()[:6], "check": check, "name": c["name"], "area": c["area"], "kind": c["kind"], "status": status, "level": level,
                    "label": first.get("label", ""), "seen": first["seen"], "expected": first["expected"], "places": places, "contexts": list(collections.OrderedDict.fromkeys(i["context"] for i in items)), "occurrences": len(items),
                    "component": first.get("kin", ""), "standard": c.get("standard", ""), "fix": c["fix"], "again": c["again"], **({"measured": first["measured"]} if "measured" in first else {}),
                    **({"simulated": first["simulated"]} if "simulated" in first else {}), **({"primary": True} if main else {}), **({"accepted": {k: first["excuse"][k] for k in ("reason", "by")}} if "excuse" in first else {}),
                    "boxes": [{"context": i["context"], **i["box"]} for i in items if i.get("box") and not i.get("pinned")][:40]})
    rank = {"fail": 0, "warning": 1, "inconclusive": 2, "accepted": 3}
    # the same id twice, for example measured in one theme and not measurable in the other: keep both apart
    seen = collections.Counter()
    for f in sorted(out, key=lambda f: (rank[f["status"]], f["id"])):
        seen[f["id"]] += 1
        f["id"] += "-%d" % seen[f["id"]] if seen[f["id"]] > 1 else ""
    return sorted(out, key=lambda f: (rank[f["status"]], LEVELS.index(f["level"]), f["check"], f["id"]))


def annotate(browser, folder, findings, pictures):
    """Copies of the pictures with a frame and the number of each finding. The pictures themselves stay as they are."""
    done = {}
    for ctx, name in pictures.items():
        marks = [(f["id"], f["level"], b) for f in findings if f["status"] in ("fail", "warning") for b in f["boxes"] if b["context"] == ctx][:60]
        if not marks:
            continue
        data = base64.b64encode((folder / name).read_bytes()).decode()
        page = browser.browser.new_page(viewport={"width": 1200, "height": 800})
        try:
            page.set_content("<body style='margin:0;position:relative;width:max-content'><img id=i src='data:image/png;base64,%s'></body>" % data)
            scale = next((v["scale"] for v in [{"scale": 1}]), 1)
            page.evaluate("""([marks]) => { const i = document.getElementById('i'), used = [];
              for (const [id, level, b, s] of marks) { const c = {critical:'#b00020', major:'#c2410c', minor:'#6d28d9', note:'#0369a1'}[level], d = document.createElement('div');
                d.style.cssText = `position:absolute;box-sizing:border-box;left:${(b.x - 3) * s}px;top:${(b.y - 3) * s}px;width:${(b.w + 6) * s}px;height:${(b.h + 6) * s}px;border:${2 * s}px solid ${c}`;
                const t = document.createElement('span'); t.textContent = id; let y = Math.max(0, (b.y - 3) * s - 16 * s); const x = Math.max(0, (b.x - 3) * s);
                while (used.some(u => Math.abs(u[0] - x) < 70 * s && Math.abs(u[1] - y) < 15 * s)) y += 16 * s; used.push([x, y]);
                t.style.cssText = `position:absolute;left:${x}px;top:${y}px;font:600 ${12 * s}px/${16 * s}px sans-serif;background:${c};color:#fff;padding:0 ${4 * s}px;white-space:nowrap`;
                document.body.append(d, t); } }""", [[[i, l, b, SCALE.get(ctx, scale)] for i, l, b in marks]])
            out = "marked-" + name
            page.locator("body").screenshot(path=str(folder / out))
            done[ctx] = out
        finally:
            page.close()
    return done


SCALE = {}


def readiness(findings, results):
    """A suggestion in words. Never a score, never an approval."""
    fails = [f for f in findings if f["status"] == "fail"]
    all_results = [s for r in results.values() for s in r.values()]
    if not all_results or sum(s in ("blocked", "unverified") for s in all_results) > len(all_results) / 2:
        return "not enough was seen to say anything"
    if any(f["level"] == "critical" for f in fails):
        return "critical faults: not ready to be shown or handed over"
    if any(f["level"] == "major" for f in fails):
        return "changes recommended before the next step"
    if any(s == "blocked" for s in all_results):
        return "a state or a page did not come up, so nothing is said about it; the rest is ready for a review by people"
    if fails:
        return "%d minor fault%s left, otherwise ready for a review by people" % (len(fails), "s" if len(fails) > 1 else "")
    if any(s in ("unverified", "inconclusive") for s in all_results):
        return "ready for a review by people, with the limits named here"
    return "these checks found nothing; ready for a review by people"


def retest(old, findings, results, contexts):
    """What became of earlier findings. Gone counts only where the same check looked at the same situation again."""
    now, out = {f["id"]: f for f in findings if f["status"] in ("fail", "warning")}, []
    for f in old.get("findings", []):
        if f["status"] not in ("fail", "warning"):
            continue
        again = [c for c in f["contexts"] if results.get(f["check"], {}).get(c) in ("pass", "fail", "warning", "not applicable")]
        same = now.get(f["id"]) or next((n for n in now.values() if n["check"] == f["check"] and set(n["places"]) & set(f["places"])), None)
        if same:
            fewer = set(f["contexts"]) - set(same["contexts"])
            word, why = ("partly resolved", "gone in: %s" % "; ".join(sorted(fewer))) if fewer and set(again) >= set(f["contexts"]) else ("still there", same["seen"])
        elif len(again) == len(f["contexts"]):
            word, why = "resolved and checked", "the same check found nothing in: %s" % "; ".join(again)
        else:
            word, why = "cannot be judged", "not looked at again in: %s" % "; ".join(c for c in f["contexts"] if c not in again)
        out.append({"id": f["id"], "check": f["check"], "name": f["name"], "now": word, "why": why})
    known = {f["id"] for f in old.get("findings", [])} | {n["id"] for n in now.values() for f in old.get("findings", []) if n["check"] == f["check"] and set(n["places"]) & set(f["places"])}
    return out, [f["id"] for f in now.values() if f["id"] not in known]


def markdown(r):
    n = lambda **k: [f for f in r["findings"] if all(f[a] == b for a, b in k.items())]
    cell = lambda x: str(x).replace("|", "\\|").replace("\n", " ")
    fails, out = n(status="fail"), ["# Check of %s" % r["page"], ""]
    out += ["**%s.** %d faults: %s. %d to look at, %d could not be measured." % (r["readiness"][0].upper() + r["readiness"][1:], len(fails), ", ".join("%d %s" % (sum(f["level"] == l for f in fails), l) for l in LEVELS[:3]), len(n(status="warning")), len(n(status="inconclusive")))]
    out += ["", "Looked at: %s. Set: %s, %d of %d checks. Page %s, %s %s, %s." % ("; ".join(r["contexts"]), r["set"], len(r["checks"]), r["catalogue"], (r["digest"] or "at an address")[:12], r["runtime"]["browser"], r["runtime"]["browser_version"], r["time"][:10])]
    if r.get("retest"):
        out += ["", "## Earlier findings", "", "| Finding | What | Now | Why |", "| --- | --- | --- | --- |"] + ["| %s | %s | %s | %s |" % tuple(map(cell, (x["id"], x["name"], x["now"], x["why"]))) for x in r["retest"]]
        out += ["", "New since then: %s." % (", ".join(r["new"]) or "nothing")]
    for title, status in (("Faults", "fail"), ("To look at", "warning"), ("Could not be measured", "inconclusive"), ("Agreed exceptions", "accepted")):
        rows = n(status=status)
        if not rows:
            continue
        out += ["", "## " + title, "", "| # | Level | What | Where | Seen | Expected | How to fix |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for f in rows:
            place = (("\"%s\", " % f["label"]) if f["label"] else "") + "`%s`" % f["places"][0] + (" and %d more" % (len(f["places"]) - 1) if len(f["places"]) > 1 else "") + "; " + ("; ".join(f["contexts"]) if len(f["contexts"]) < 4 else "%d situations" % len(f["contexts"]))
            out.append("| %s | %s | %s, %s%s | %s | %s | %s | %s |" % tuple(map(cell, (f["id"], f["level"], f["name"], f["check"], " (simulated)" if "simulated" in f else "", place, f["seen"], f["expected"], "agreed: %(reason)s (%(by)s)" % f["accepted"] if "accepted" in f else f["fix"]))))
    if r["pictures"]:
        out += ["", "## Pictures", ""] + ["- %s: %s%s" % (c, p["plain"], ", with marks: " + p["marked"] if "marked" in p else "") for c, p in r["pictures"].items()]
    words = collections.Counter(s for x in r["results"].values() for s in x.values())
    out += ["", "## What was checked", "", "%s. Counted for each check in each situation." % ", ".join("%d %s" % (words[w], w) for w in ("pass", "fail", "warning", "inconclusive", "not applicable", "blocked", "unverified") if words[w])]
    lack = [c for c, x in r["results"].items() if set(x.values()) & {"blocked", "unverified"}]
    out += ["Not verified: %s." % "; ".join("%s (%s)" % (r["names"][c], c) for c in lack)] if lack else []
    out += ["- " + x for x in r["notes"]]
    out += ["", "## Left for people", ""] + ["- " + x for x in r["by_hand"]] + ["", "No scan shows that a page is accessible or good. This one shows what it measured, in one browser."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--set", choices=SETS)
    ap.add_argument("--only")
    ap.add_argument("--config")
    ap.add_argument("--axe")
    ap.add_argument("--retest")
    ap.add_argument("--view", action="append", default=[])
    ap.add_argument("--theme", action="append", default=[], choices=("light", "dark"))
    ap.add_argument("--locale")
    ap.add_argument("--ready")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--out", default="page-check")
    ap.add_argument("--profiles-file")
    ap.add_argument("--authorized", action="append", default=[])
    ap.add_argument("--allow-origin", action="append", default=[])
    a = ap.parse_args(argv)
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="page-check-"))
    try:
        book_data = catalogue()
        checks = book_data["checks"]
        config = read_config(a.config, checks)
        size = a.set or config.get("set", "standard")
        wanted = {c for c, d in checks.items() if SETS.index(d["set"]) <= SETS.index(size)}
        if a.only or config.get("checks"):
            wanted = set(x.strip().upper() for x in a.only.split(",")) if a.only else set(config["checks"])
            if wanted - set(checks):
                raise Wrong("no such check: %s" % ", ".join(sorted(wanted - set(checks))))
        needs = {"BRC-59": ("colors",), "BRC-60": ("sizes", "fonts"), "BRC-61": ("spacing", "corners")}
        if a.only or config.get("checks"):
            for c in sorted(wanted & set(needs)):
                if not set(needs[c]) & set(config.get("design", {})):
                    raise Wrong("%s compares with the project: give design.%s in --config" % (c, " or design.".join(needs[c])))
        old = None
        if a.retest:
            try:
                old = json.loads(pathlib.Path(a.retest).read_text(encoding="utf-8"))
                assert old["format"] == FORMAT
            except (OSError, ValueError, KeyError, TypeError, AssertionError):
                raise Wrong("%s is no report of this script" % a.retest)
        known = pr.read_profiles(a.profiles_file)
        fixed = config.get("fixed_display", False)
        names = [n for part in a.view for n in part.split(",") if n.strip()] or config.get("views") or (["mobile"] if size == "quick" else ["desktop", "mobile"] if size == "standard" else ["desktop", "tablet", "mobile"])
        if size == "comprehensive" and not fixed and not a.only and not a.view and "views" not in config:
            names.append("small-mobile")                                      # 320 pixels: the width that WCAG 1.4.10 speaks about
        views = [pr.view(n, known) for n in names]
        themes = a.theme or config.get("themes") or ["light"]
        if set(themes) - {"light", "dark"}:
            raise Wrong("themes: light and dark are what a browser can ask for; reach others through a state")
        states = [{"name": "", "steps": []}] + ([] if size == "quick" and not a.config else config.get("states", []))
        stretch = config.get("stretch", ["long", "vietnamese"] + ([] if fixed else ["large-text"])) if size == "comprehensive" or "stretch" in config else []
        source, axe = pr.Source(a.page, a.authorized, a.allow_origin), find_axe(a.axe)
        folder = pr.prepare(a.out)
        book = Book(checks, wanted, config)
        try:
            with pr.Browser() as b:
                for v in views:
                    for t in themes:
                        for s in states:
                            base = ", ".join([v["name"], t] + ([s["name"]] if s["name"] else []))
                            SCALE[base] = v["scale"]
                            SCALE.update({"%s, %s" % (base, x): v["scale"] for x in STRETCH.values()})
                contexts, pictures = run(b, source, views, themes, states, book, config, axe, scratch, a.locale or config.get("locale", "en-US"), a.timeout, a.ready or config.get("ready"), stretch)
                findings = consolidate(book, config.get("primary", []))
                marked = annotate(b, scratch, findings, pictures)
                about = b.about
        except pr.Unavailable as why:
            print("%s: UNVERIFIED. %s. Nothing was measured.\nTo change that: pip install playwright, then playwright install chromium." % (source.name, why))
            (folder / "report.json").write_text(json.dumps({"format": FORMAT, "page": source.name, "status": "unverified", "reason": str(why), "findings": [], "results": {c: {"all": "unverified"} for c in sorted(wanted)}}, indent=1) + "\n", encoding="utf-8")
            return 3
        e = pr.evidence(source, about, [], [], {"theme": themes})
        r = {"format": FORMAT, "page": source.name, "digest": e["digest"], "time": e["time"], "runtime": dict(e["runtime"], axe=getattr(book, "engine", None)), "set": size if not a.only else "single checks", "status": "failed" if any(f["status"] == "fail" for f in findings) else "passed",
             "settings": {"views": names, "themes": themes, "locale": a.locale or config.get("locale", "en-US"), "config": pathlib.Path(a.config).name if a.config else None}, "contexts": contexts, "readiness": readiness(findings, book.results),
             "findings": findings, "results": {c: book.results[c] for c in sorted(book.results)}, "checks": sorted(wanted), "skipped": sorted(set(checks) - wanted), "catalogue": len(checks), "names": {c: checks[c]["name"] for c in checks},
             "pictures": {c: dict({"plain": p}, **({"marked": marked[c]} if c in marked else {})) for c, p in pictures.items()}, "notes": book.notes, "by_hand": book_data["by_hand"]}
        if old:
            r["retest"], r["new"] = retest(old, findings, book.results, contexts)
        for f in scratch.iterdir():
            shutil.move(str(f), str(folder / f.name))
        (folder / "report.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (folder / "report.md").write_text(markdown(r), encoding="utf-8")
        fails = [f for f in findings if f["status"] == "fail"]
        print("%s: %s" % (source.name, r["readiness"]))
        for f in findings:
            print("  %-12s %-8s %s %s: %s [%s%s]" % (f["status"], f["level"], f["id"], f["name"], f["seen"], f["places"][0], ", %d times" % f["occurrences"] if f["occurrences"] > 1 else ""))
        for x in r.get("retest", []):
            print("  earlier %s, %s: %s (%s)" % (x["id"], x["name"], x["now"], x["why"]))
        for x in book.notes:
            print("  note: " + x)
        lack = sorted(c for c, x in book.results.items() if "unverified" in x.values() or "blocked" in x.values())
        print("  not verified: %s" % ", ".join(lack) if lack else "  every chosen check could look")
        print("  written: %s" % (folder / "report.md"))
        return 1 if fails or any("blocked" in x.values() for x in book.results.values()) else 0
    except Wrong as why:
        print("cannot check: %s" % why, file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
