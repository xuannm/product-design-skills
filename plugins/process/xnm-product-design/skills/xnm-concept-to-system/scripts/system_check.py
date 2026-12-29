#!/usr/bin/env python3
"""Compare the components a design system describes with the ones its real screens use.

  python system_check.py components.json screen-1.html screen-2.html ... [--json report.json]

In the screens every component is marked where it begins: <button data-component="button" data-variant="primary" data-state="default">.
components.json: {"components": [{"name": "button", "purpose": "...", "not_for": "...", "interactive": true, "anatomy": ["label"],
 "properties": {"variant": ["primary", "quiet"]}, "states": ["default", "hover", "focus", "pressed", "disabled"],
 "keyboard": "Enter or Space", "name_from": "label", "content": "One to three words", "narrow": "Full width below 480"}]}
Screens may say what they show: <html data-screen="primary">, one of primary, secondary, data, empty, error, theme, narrow.

It reads files and judges no look. Exit code: 0 nothing failed, 1 something failed, 2 wrong call or file.
"""
import collections, html.parser, json, pathlib, sys

NEEDED = ("purpose", "not_for", "anatomy", "states", "content")
INTERACTIVE = ("default", "focus", "disabled")
KINDS = {"primary", "secondary", "data", "empty", "error", "theme", "narrow"}
CONTROLS = {"button", "input", "select", "textarea"}


class Page(html.parser.HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.used, self.bare, self.kinds, self.depth = [], [], set(), []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and a.get("data-screen"):
            self.kinds |= set(a["data-screen"].split())
        name = a.get("data-component")
        if name:
            self.used.append((name, {k[5:]: v or "" for k, v in a.items() if k.startswith("data-") and k != "data-component"}, self.getpos()[0]))
        elif tag in CONTROLS and a.get("type") != "hidden" and not any(self.depth):
            self.bare.append((tag, self.getpos()[0]))
        if tag not in ("input", "img", "br", "hr", "meta", "link", "path", "circle", "rect", "line", "col", "source", "wbr"):
            self.depth.append(bool(name))

    def handle_startendtag(self, tag, attrs):
        size = len(self.depth)
        self.handle_starttag(tag, attrs)
        del self.depth[size:]

    def handle_endtag(self, tag):
        if self.depth and tag not in ("input", "img", "br", "hr", "path", "circle", "rect", "line"):
            self.depth.pop()


def check(system, pages):
    found, table = [], collections.defaultdict(collections.Counter)
    def say(level, where, text):
        found.append({"level": level, "where": where, "text": text})
    known = {}
    for c in system["components"]:
        name = c.get("name", "?")
        if name in known:
            say("fail", name, "is described twice")
        known[name] = c
        for k in NEEDED + (("keyboard", "name_from") if c.get("interactive") else ()):
            if not c.get(k):
                say("fail", name, "has no %s" % k.replace("_", " "))
        for s in INTERACTIVE if c.get("interactive") else ():
            if c.get("states") and s not in c["states"]:
                say("fail", name, "can be operated and has no state %s" % s)
        if not c.get("narrow"):
            say("warn", name, "says nothing about narrow windows")
    seen, kinds = set(), set()
    for path in pages:
        page = Page(pathlib.Path(path).read_text(encoding="utf-8"))
        kinds |= page.kinds
        for k in page.kinds - KINDS:
            say("warn", path, "data-screen %s is not a known kind" % k)
        for tag, line in page.bare:
            say("warn", "%s:%d" % (path, line), "a %s that belongs to no component" % tag)
        for name, props, line in page.used:
            where = "%s:%d" % (path, line)
            table[name][pathlib.Path(path).name] += 1
            if name not in known:
                say("fail", where, "%s is used and not described" % name)
                continue
            c = known[name]
            for k, v in props.items():
                allowed = c.get("states", []) if k == "state" else (c.get("properties") or {}).get(k)
                if allowed is None:
                    say("fail", where, "%s has no property %s" % (name, k))
                elif isinstance(allowed, list) and v not in allowed:
                    say("fail", where, "%s: %s is %s, described are %s" % (name, k, v, ", ".join(map(str, allowed))))
                else:
                    seen.add((name, k, v))
    for name, c in known.items():
        if pages and name not in table:
            say("fail", name, "is described and stands on no screen. Take it out, or show the screen that needs it")
        for k, values in (c.get("properties") or {}).items():
            idle = [v for v in values if (name, k, v) not in seen] if isinstance(values, list) and name in table else []
            if idle:
                say("note", name, "%s never seen on a screen: %s" % (k, ", ".join(map(str, idle))))
    missing = sorted({"primary", "secondary", "data"} - kinds) + ([] if kinds & {"empty", "error"} else ["empty or error"]) + ([] if kinds & {"theme", "narrow"} else ["theme or narrow"])
    if missing:
        say("not shown", "screens", "the system was not shown on: " + ", ".join(missing))
    return found, {n: dict(v) for n, v in table.items()}


def main(argv):
    out = None
    if "--json" in argv:
        i = argv.index("--json")
        out, argv = argv[i + 1] if i + 1 < len(argv) else None, argv[:i] + argv[i + 2:]
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    try:
        system = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
        if not isinstance(system, dict) or not isinstance(system.get("components"), list) or not system["components"]:
            raise ValueError("%s holds no list of components" % argv[0])
        found, table = check(system, argv[1:])
    except (OSError, ValueError) as err:
        print("cannot read: %s" % err)
        return 2
    order = ("fail", "warn", "not shown", "note")
    for f in sorted(found, key=lambda f: order.index(f["level"])):
        print("%-9s %s: %s" % (f["level"].upper(), f["where"], f["text"]))
    n = collections.Counter(f["level"] for f in found)
    print("%d components on %d screens. %d failed, %d warnings, %d not shown, %d notes" % (len(system["components"]), len(argv) - 1, n["fail"], n["warn"], n["not shown"], n["note"]))
    if out:
        pathlib.Path(out).write_text(json.dumps({"findings": found, "used": table}, indent=1) + "\n", encoding="utf-8")
    return 1 if n["fail"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
