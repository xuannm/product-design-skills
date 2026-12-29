#!/usr/bin/env python3
"""Open a prototype or page in a real browser, take pictures, carry out scenarios, and write down what was seen.

    python page_run.py prototype/index.html
    python page_run.py index.html --view desktop,mobile --view 1024x600 --scenarios scenarios.json --out run
    python page_run.py http://localhost:5173/ --out run          a server that is already running on this computer

  --view NAME|WxH      a profile of profiles.json or a size; repeat it or separate with commas (default: desktop)
  --scenarios FILE     what to do and what has to be seen afterwards; the format stands in references/scenarios.md
  --ready CSS          the page counts as loaded when this element is visible (also "ready" in the file of scenarios)
  --only ID            only this scenario; repeat it for more
  --theme light|dark   what the browser says the user prefers       --reduced-motion   the same for less motion
  --locale vi-VN       language of the browser (default en-US)       --scale 2          device pixels for each CSS pixel
  --timeout 10         seconds for loading, and at most for each step
  --out FOLDER         run.json and pictures (default: page-run); --format jpeg for smaller pictures
  --profiles-file F    more window sizes, for example those of a companion library
  --authorized URL     open this address although it is not on this computer; only with the consent of whoever runs it
  --allow-origin URL   let the page load from this origin too, for example a font server

Needs Python 3.9 and the package playwright with a Chromium or Chrome. Without them nothing is run: the result is "unverified", exit code 3.
Exit code 0: everything that was asked for was run and seen. 1: something failed, or a part could not be run. 2: the call or a file is wrong.

A local file is not served by a server. The browser asks for http://prototype.invalid/, and this script answers from the folder of the file and from
nowhere else. Every other address is refused and listed. Each scenario gets a new browser context without cookies, storage or sign-ins, and the
browser gets none of the environment variables of this computer. Nothing is installed and no script of a project is run.

What it does not say: whether the page looks good, whether people can use it, whether anybody approved it. A click that did not fail is no result;
only an "expect" that held is.
"""
import argparse
import datetime
import hashlib
import json
import mimetypes
import os
import pathlib
import platform
import re
import shutil
import sys
import tempfile
import time
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ORIGIN = "http://prototype.invalid"
FORMAT = "page-run/1"
ACTIONS = {"click": (), "tap": (), "double-click": (), "hover": (), "focus": (), "type": ("text",), "clear": (), "select": ("value",), "check": (), "uncheck": (),
           "press": ("key",), "go": ("to",), "back": (), "emit": ("event",), "advance": ("ms",), "reload": ()}
NO_TARGET = {"press", "go", "back", "emit", "advance", "reload"}
EXPECT = {"visible": (), "hidden": (), "text": ("is",), "contains": ("is",), "value": ("is",), "enabled": (), "disabled": (), "checked": (), "unchecked": (), "focused": (),
          "count": ("is",), "attribute": ("name", "is"), "address": ("is",), "state": ("key", "is"), "title": ("is",)}
WITHOUT = {"address", "state", "title"}
TARGETS = ("role", "label", "text", "testid", "css")
LOCAL = re.compile(r"^https?://(localhost|127\.0\.0\.1|\[::1\]|[\w-]+\.localhost)(:\d+)?(/|$)", re.I)


class Wrong(Exception):
    """The call, a file or a scenario is not right. Exit code 2."""


class Unavailable(Exception):
    """No browser can be started here. Exit code 3: nothing was seen."""


# ---------------------------------------------------------------- what was asked for

def read_profiles(extra=None):
    out = {}
    for path in [HERE / "profiles.json"] + ([pathlib.Path(extra)] if extra else []):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))["profiles"]
            assert isinstance(data, dict)
        except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
            raise Wrong("%s holds no profiles: %s" % (path, e))
        out.update(data)
    return out


def view(name, known):
    """{name, width, height, scale, touch} of a profile name or a size such as 1440x900."""
    m = re.fullmatch(r"(\d+)[x×](\d+)", name.strip())
    p = {"width": int(m.group(1)), "height": int(m.group(2))} if m else known.get(name.strip())
    if p is None:
        raise Wrong("'%s' is neither a size such as 1440x900 nor one of: %s" % (name, ", ".join(sorted(known))))
    size = [p.get(k) for k in ("width", "height")]
    if any(not isinstance(x, int) or isinstance(x, bool) or not 100 <= x <= 10000 for x in size):
        raise Wrong("the size %s is not between 100 and 10000 pixels" % "x".join(map(str, size)))
    return {"scale": 1, "touch": False, **p, "name": name.strip().replace("×", "x")}


def check_step(step, where):
    if not isinstance(step, dict) or sum(k in step for k in ("do", "expect", "shot")) != 1:
        raise Wrong("%s: a step has exactly one of do, expect, shot" % where)
    if "shot" in step:
        if not re.fullmatch(r"[\w-]{1,60}", str(step["shot"])):
            raise Wrong("%s: the name of a picture has letters, digits and hyphens only" % where)
        return
    kind, known, free = ("do", ACTIONS, NO_TARGET) if "do" in step else ("expect", EXPECT, WITHOUT)
    word = step[kind]
    if word not in known:
        raise Wrong("%s: '%s' is not one of: %s" % (where, word, ", ".join(known)))
    lack = [k for k in known[word] if k not in step]
    if lack:
        raise Wrong("%s: '%s' needs %s" % (where, word, " and ".join(lack)))
    target = step.get("target")
    if word in free and target is None:
        return
    if not isinstance(target, dict) or sum(k in target for k in TARGETS) != 1:
        raise Wrong("%s: '%s' needs a target with exactly one of: %s" % (where, word, ", ".join(TARGETS)))
    if set(target) - set(TARGETS) - {"name", "exact", "nth", "in"}:
        raise Wrong("%s: the target has unknown fields: %s" % (where, ", ".join(sorted(set(target) - set(TARGETS)))))


def read_scenarios(path):
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Wrong("the scenarios cannot be read: %s" % e)
    found = data.get("scenarios") if isinstance(data, dict) else None
    if not isinstance(found, list) or not found:
        raise Wrong("%s holds no list `scenarios`" % path)
    seen = set()
    for s in found:
        who = s.get("id") if isinstance(s, dict) else None
        if not isinstance(who, str) or not re.fullmatch(r"[\w-]{1,60}", who):
            raise Wrong("a scenario has no id of letters, digits and hyphens")
        if who in seen:
            raise Wrong("the scenario %s stands twice" % who)
        seen.add(who)
        steps = s.get("steps")
        if not isinstance(steps, list) or not steps:
            raise Wrong("%s: it has no steps" % who)
        for n, step in enumerate(steps, 1):
            check_step(step, "%s, step %d" % (who, n))
        if not any("expect" in x for x in steps):
            raise Wrong("%s: nothing is expected, so it could not fail; add a step with `expect`" % who)
    return found


# ---------------------------------------------------------------- the browser

def start_browser(play):
    """(browser, description). The environment of this computer is not handed on."""
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "LANG", "LC_ALL", "DISPLAY", "FONTCONFIG_PATH", "FONTCONFIG_FILE", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "LD_LIBRARY_PATH")}
    errors = []
    root = hasattr(os, "geteuid") and os.geteuid() == 0           # Chromium refuses its sandbox to the root user
    for how in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        for sandbox in ((False,) if root else (True, False)):
            try:
                b = play.chromium.launch(env=env, chromium_sandbox=sandbox, args=["--disable-background-networking"], **how)
                return b, {"name": how.get("channel", "chromium"), "version": b.version, "sandbox": sandbox}
            except Exception as e:                                 # each way fails with another class
                errors.append(str(e).strip().split("\n")[0][:200])
    raise Unavailable("no browser could be started: %s" % errors[0])


class Browser:
    """Playwright with one browser, closed whatever happens. `with Browser() as b:`"""

    def __enter__(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise Unavailable("the Python package playwright is not installed")
        self.play = sync_playwright().start()
        try:
            self.browser, self.about = start_browser(self.play)
        except BaseException:
            self.play.stop()
            raise
        return self

    def __exit__(self, *_):
        try:
            self.browser.close()
        finally:
            self.play.stop()


class Source:
    """Where the page comes from: a folder that this script answers from, or an address."""

    def __init__(self, given, authorized=(), origins=()):
        self.used, self.failed, self.blocked = {}, [], []
        self.origins = {o.rstrip("/") for o in origins}
        if re.match(r"https?://", given, re.I):
            if not LOCAL.match(given) and given not in authorized:
                raise Wrong("%s is not on this computer. If you may open it, add --authorized with the same address" % given)
            if "@" in urllib.parse.urlsplit(given).netloc:
                raise Wrong("an address with a user name or password is not opened")
            self.root, self.address, self.name = None, given, given
            u = urllib.parse.urlsplit(given)
            self.origins.add("%s://%s" % (u.scheme, u.netloc))
            return
        path = pathlib.Path(given)
        path = path / "index.html" if path.is_dir() else path
        if not path.is_file():
            raise Wrong("there is no file %s" % path)
        if path.suffix.lower() not in (".html", ".htm", ".xhtml", ".svg"):
            raise Wrong("%s is no page that a browser can open" % path.name)
        self.root, self.name = path.resolve().parent, path.name
        self.address = "%s/%s" % (ORIGIN, urllib.parse.quote(path.name))

    def answer(self, route):
        """Every request of the page passes here."""
        url = route.request.url
        if url.startswith(("data:", "blob:", "about:")):
            return route.continue_()
        base = url.split("#")[0].split("?")[0]
        if self.root is not None and base.startswith(ORIGIN + "/"):
            wanted = urllib.parse.unquote(base[len(ORIGIN) + 1:]) or self.name
            path = (self.root / wanted).resolve()
            if self.root not in path.parents:
                self.blocked.append({"address": wanted, "reason": "outside the folder of the prototype"})
                return route.abort("accessdenied")
            if any(p.startswith(".") for p in path.relative_to(self.root).parts):
                self.blocked.append({"address": wanted, "reason": "a hidden file"})
                return route.abort("accessdenied")
            if not path.is_file():
                if wanted != "favicon.ico":
                    self.failed.append({"address": wanted, "reason": "no such file"})
                return route.fulfill(status=404, body="")
            data = path.read_bytes()
            self.used[path.relative_to(self.root).as_posix()] = hashlib.sha256(data).hexdigest()
            kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            kind = {"text/javascript": "text/javascript", "application/javascript": "text/javascript"}.get(kind, kind)
            return route.fulfill(status=200, body=data, content_type=kind + ("; charset=utf-8" if kind.startswith("text/") else ""))
        if any(url == o or url.startswith(o + "/") for o in self.origins):
            return route.continue_()
        self.blocked.append({"address": urllib.parse.urlunsplit(urllib.parse.urlsplit(url)[:3] + ("", "")), "reason": "not allowed: only the prototype itself is loaded"})
        return route.abort("blockedbyclient")

    def digest(self):
        """One sum over all files that the page used, or an empty string for an address."""
        if self.root is None or not self.used:
            return ""
        return hashlib.sha256("".join("%s %s\n" % x for x in sorted(self.used.items())).encode()).hexdigest()


# what a person would call an empty page: nothing visible that carries content
BLANK = """() => {
  const seen = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05; };
  const walk = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) { const t = walk.currentNode, p = t.parentElement;
    if (t.data.trim() && p && !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(p.tagName) && seen(p)) return false; }
  return ![...document.querySelectorAll('img,svg,canvas,video,input,button,select,textarea,iframe')].some(seen);
}"""
SIZE = "() => ({width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight, seen_width: document.documentElement.clientWidth, seen_height: innerHeight})"
READY = "() => (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(true)))))"


class Tab:
    """One page in a context of its own, with what went wrong in it."""

    def __init__(self, browser, source, v, theme="light", locale="en-US", scale=None, reduced=False, timeout=10.0, clock=False):
        self.source, self.view, self.timeout = source, v, timeout
        self.console, self.errors, self.crashed = [], [], False
        source.failed, source.blocked = [], []
        self.context = browser.browser.new_context(
            viewport={"width": v["width"], "height": v["height"]}, device_scale_factor=scale or v["scale"], has_touch=bool(v["touch"]), color_scheme=theme, locale=locale,
            reduced_motion="reduce" if reduced else "no-preference", accept_downloads=False, service_workers="block", permissions=[], timezone_id="UTC")
        self.context.set_default_timeout(timeout * 1000)
        self.context.route("**/*", source.answer)
        self.page = self.context.new_page()
        self.clock = clock
        if clock:
            self.page.clock.install(time=datetime.datetime(2026, 1, 15, 9, 0))
        self.page.on("console", lambda m: self.console.append(m.text[:500]) if m.type == "error" and not m.text.startswith("Failed to load resource") else None)
        self.page.on("pageerror", lambda e: self.errors.append(str(e)[:500]))
        self.page.on("crash", lambda *_: setattr(self, "crashed", True))
        self.page.on("dialog", lambda d: d.dismiss())                 # an alert would stop everything
        if source.root is None:
            self.page.on("requestfailed", lambda r: source.failed.append({"address": r.url.split("?")[0], "reason": (r.failure or "failed")}) if r.url not in [b["address"] for b in source.blocked] else None)
            self.page.on("response", lambda r: source.failed.append({"address": r.url.split("?")[0], "reason": "status %d" % r.status}) if r.status >= 400 else None)

    def open(self, start=""):
        """Load the page. An error text when it did not come up, otherwise an empty string."""
        try:
            self.page.goto(self.source.address + start, wait_until="load", timeout=self.timeout * 1000)
            self.settle()
        except Exception as e:
            return "the page did not finish loading in %g seconds: %s" % (self.timeout, str(e).split("\n")[0][:200])
        return ""

    def wait_for(self, css):
        """An error text when the element does not become visible in time."""
        try:
            if css:
                self.page.locator(css).first.wait_for(state="visible", timeout=self.timeout * 1000)
        except Exception:
            return "nothing visible fits %s after %g seconds" % (css, self.timeout)
        return ""

    def settle(self):
        """Fonts loaded and two frames drawn. With a stopped clock frames come only when it is moved."""
        if self.clock:
            self.page.clock.run_for(50)
            return
        self.page.evaluate(READY)

    def shot(self, path, full=False, kind="png"):
        self.page.screenshot(path=str(path), full_page=full, animations="disabled", caret="hide", type=kind, **({"quality": 80} if kind == "jpeg" else {}))

    def find(self, target):
        scope = self.find(target["in"]) if "in" in target else self.page
        exact = target.get("exact", True)
        if "role" in target:
            found = scope.get_by_role(target["role"], **({"name": target["name"], "exact": exact} if "name" in target else {}))
        elif "label" in target:
            found = scope.get_by_label(target["label"], exact=exact)
        elif "text" in target:
            found = scope.get_by_text(target["text"], exact=exact)
        elif "testid" in target:
            found = scope.get_by_test_id(target["testid"])
        else:
            found = scope.locator(target["css"])
        return found.nth(target["nth"]) if "nth" in target else found

    def close(self):
        self.context.close()


def named(target):
    if not target:
        return "the page"
    key = next(k for k in TARGETS if k in target)
    return ("%s \"%s\"" % (target["role"], target["name"]) if key == "role" and "name" in target else "%s \"%s\"" % (key, target[key])) + (" number %d" % (target["nth"] + 1) if "nth" in target else "")


def act(tab, step, limit):
    word, page, ms = step["do"], tab.page, limit * 1000
    if word == "press" and "target" not in step:
        page.keyboard.press(step["key"])
    elif word == "go":
        page.goto(urllib.parse.urljoin(page.url, step["to"]), timeout=ms)
    elif word == "back":
        page.go_back(timeout=ms)
    elif word == "reload":
        page.reload(timeout=ms)
    elif word == "emit":                                            # an event from outside the page: a message, a changed state
        page.evaluate("([n, d]) => window.dispatchEvent(new CustomEvent(n, {detail: d}))", [step["event"], step.get("detail")])
    elif word == "advance":
        if not tab.clock:
            raise Wrong("'advance' needs \"clock\": true in the scenario")
        page.clock.run_for(step["ms"])
    else:
        one = tab.find(step["target"])
        call = {"click": lambda: one.click(timeout=ms), "tap": lambda: one.tap(timeout=ms) if tab.view["touch"] else one.click(timeout=ms), "double-click": lambda: one.dblclick(timeout=ms),
                "hover": lambda: one.hover(timeout=ms), "focus": lambda: one.focus(timeout=ms), "type": lambda: one.fill(step["text"], timeout=ms), "clear": lambda: one.fill("", timeout=ms),
                "select": lambda: one.select_option(step["value"], timeout=ms), "check": lambda: one.check(timeout=ms), "uncheck": lambda: one.uncheck(timeout=ms), "press": lambda: one.press(step["key"], timeout=ms)}
        call[word]()


def look(tab, step):
    """(held, what was seen) for an expectation, at this moment."""
    word, page = step["expect"], tab.page
    if word == "address":
        seen = page.url.replace(ORIGIN, "")
        return step["is"] in seen, seen
    if word == "title":
        return page.title() == step["is"], page.title()
    if word == "state":
        seen = page.evaluate("k => { let v = window.prototypeState; for (const p of k.split('.')) v = v == null ? undefined : v[p]; return v === undefined ? null : v; }", step["key"])
        return seen == step["is"], seen
    found = tab.find(step["target"])
    n = found.count()
    if word == "count":
        shown = sum(found.nth(i).is_visible() for i in range(n))
        return shown == step["is"], shown
    if word == "hidden":
        shown = sum(found.nth(i).is_visible() for i in range(n))
        return shown == 0, "%d visible" % shown
    if n != 1:
        return False, "%d elements fit" % n
    if word == "visible":
        ok = found.is_visible()
        return ok, "visible" if ok else "there, but not visible"
    if word in ("enabled", "disabled"):
        on = found.is_enabled()
        return on == (word == "enabled"), "enabled" if on else "disabled"
    if word in ("checked", "unchecked"):
        on = found.is_checked()
        return on == (word == "checked"), "checked" if on else "not checked"
    if word == "focused":
        ok = found.evaluate("e => e === document.activeElement")
        return ok, "focused" if ok else "the focus is on %s" % page.evaluate("() => { const e = document.activeElement; return e ? (e.getAttribute('aria-label') || e.innerText || e.tagName).trim().slice(0, 60) : 'nothing'; }")
    if word == "attribute":
        seen = found.get_attribute(step["name"])
        return seen == step["is"], seen
    seen = found.input_value() if word == "value" else re.sub(r"\s+", " ", found.inner_text()).strip()
    return (step["is"] in seen if word == "contains" else seen == step["is"]), seen[:200]


def carry_out(tab, steps, folder=None, prefix="", kind="png"):
    """(records, status) of the steps. After a step that failed the rest is not run."""
    out, status = [], "passed"
    for n, step in enumerate(steps, 1):
        word = "do" if "do" in step else "expect" if "expect" in step else "shot"
        rec = {"step": n, word: step[word], **({"target": named(step["target"])} if "target" in step else {}), **{k: step[k] for k in ("is", "text", "value", "key", "to", "event", "ms", "name") if k in step}}
        out.append(rec)
        if status != "passed":
            rec["result"] = "skipped"
            continue
        limit = min(float(step.get("within", 3)), tab.timeout)
        try:
            if word == "shot":
                if folder is not None:
                    name = "%s-%s.%s" % (prefix, step["shot"], "jpg" if kind == "jpeg" else "png")
                    tab.shot(folder / name, step.get("full", False), kind)
                    rec["picture"] = name
                rec["result"] = "done"
            elif word == "do":
                act(tab, step, limit)
                rec["result"] = "done"
            else:
                end = time.monotonic() + (0.3 if tab.clock else limit)
                while True:
                    held, seen = look(tab, step)
                    if held or time.monotonic() > end:
                        break
                    tab.page.wait_for_timeout(50) if not tab.clock else time.sleep(0.05)
                rec.update(result="passed" if held else "failed", seen=seen)
        except Wrong:
            raise
        except Exception as e:
            text = str(e)
            if word == "expect":
                rec.update(result="failed", seen=text.split("\n")[0][:200])
            else:
                try:
                    n_found = tab.find(step["target"]).count() if "target" in step else 1
                except Exception:
                    n_found = 0
                why = "no element fits" if n_found == 0 else "%d elements fit, so it is not clear which one is meant" % n_found if n_found > 1 else \
                      "something else lies on top of it" if "intercepts pointer events" in text else "it is disabled" if "not enabled" in text else "it is not visible" if "not visible" in text else text.split("\n")[0][:200]
                rec.update(result="failed", seen=why)
        if rec["result"] == "failed":
            status = "failed"
            if folder is not None:
                name = "%s-failed-at-%d.%s" % (prefix, n, "jpg" if kind == "jpeg" else "png")
                try:
                    tab.shot(folder / name, kind=kind)
                    rec["picture"] = name
                except Exception:
                    pass
    return out, status


# ---------------------------------------------------------------- a whole run

def problems_of(tab, opened):
    """What went wrong without anybody clicking."""
    out = {"console_errors": tab.console[:], "page_errors": tab.errors[:], "failed_files": tab.source.failed[:], "refused": tab.source.blocked[:]}
    out["fault"] = opened or ("the page crashed" if tab.crashed else "")
    return out


def bad(p):
    return bool(p["fault"] or p["console_errors"] or p["page_errors"] or p["failed_files"] or p["refused"])


def run(browser, source, views, scenarios, folder, theme="light", locale="en-US", scale=None, reduced=False, timeout=10.0, kind="png", ready=None):
    """The pages and scenarios as records."""
    pages, done = [], []
    settings = dict(theme=theme, locale=locale, scale=scale, reduced=reduced, timeout=timeout)
    for v in views:
        tab = Tab(browser, source, v, **settings)
        try:
            opened = tab.open() or tab.wait_for(ready)
            rec = {"view": v["name"], "width": v["width"], "height": v["height"], "loaded": not opened, "rendered": False}
            if not opened:
                rec.update(blank=tab.page.evaluate(BLANK), document=tab.page.evaluate(SIZE))
                rec["rendered"] = not rec["blank"]
                name = "%s.%s" % (v["name"], "jpg" if kind == "jpeg" else "png")
                tab.shot(folder / name, kind=kind)
                rec["picture"] = name
                if rec["document"]["height"] > v["height"] + 1:
                    tab.shot(folder / ("full-" + name), True, kind)
                    rec["whole_page"] = "full-" + name
            rec.update(problems_of(tab, opened))
            rec["status"] = "failed" if bad(rec) or rec.get("blank") else "passed"
        except Exception as e:
            rec = {"view": v["name"], "width": v["width"], "height": v["height"], "loaded": False, "rendered": False, "status": "blocked", "fault": str(e).split("\n")[0][:300]}
        finally:
            tab.close()
        pages.append(rec)
    for s in scenarios:
        wanted = s.get("views")
        for v in views:
            rec = {"scenario": s["id"], "title": s.get("title", ""), "view": v["name"]}
            done.append(rec)
            if wanted and v["name"] not in wanted:
                rec.update(status="skipped", reason="made for: %s" % ", ".join(wanted), steps=[])
                continue
            tab = Tab(browser, source, v, clock=bool(s.get("clock")), **settings)
            try:
                opened = tab.open(s.get("start", ""))
                if opened:
                    rec.update(status="blocked", reason=opened, steps=[])
                    continue
                steps, status = carry_out(tab, s["steps"], folder, "%s-%s" % (s["id"], v["name"]), kind)
                p = problems_of(tab, "")
                rec.update(steps=steps, status="failed" if bad(p) and not s.get("errors_expected") else status, **{k: x for k, x in p.items() if x})
            except Wrong:
                raise
            except Exception as e:
                rec.update(status="blocked", reason=str(e).split("\n")[0][:300], steps=rec.get("steps", []))
            finally:
                tab.close()
    return pages, done


def levels(pages, done):
    """How far the evidence goes. Every line stands for itself; none follows from another."""
    steps = [x for s in done for x in s.get("steps", [])]
    checks = [x for x in steps if "expect" in x]
    acts = [x for x in steps if "do" in x]
    part = lambda ok, of: "none asked for" if not of else "no" if not ok else "yes" if ok == of else "%d of %d" % (ok, of)
    return {"code executed": part(sum(p["loaded"] for p in pages), len(pages)), "page rendered": part(sum(p["rendered"] for p in pages), len(pages)),
            "actions carried out": part(sum(x["result"] == "done" for x in acts), len(acts)), "expected results seen": part(sum(x["result"] == "passed" for x in checks), len(checks)),
            "look reviewed": "no: this script does not judge it", "approved by a person": "no: this script cannot say so"}


def overall(pages, done):
    words = [x["status"] for x in pages + done]
    if "failed" in words:
        return "failed"
    if not words or all(w == "blocked" for w in words):
        return "blocked"
    never = {d["scenario"] for d in done} - {d["scenario"] for d in done if d["status"] != "skipped"}       # made for views that were not asked for
    return "partial" if "blocked" in words or never else "passed"


def limits(done, theme):
    out = ["One browser engine, Chromium. Other browsers, real devices and assistive technology were not used.", "Sizes are CSS pixels of a window, not the size of a device."]
    if not done:
        out.append("No scenario was run: that the page comes up says nothing about what its controls do.")
    for s in done:
        steps, last = s.get("steps", []), None
        for x in steps:
            last = x if "do" in x and x["do"] not in ("advance",) else None if "expect" in x else last
        if last:
            out.append("%s, %s: after the last action (%s) nothing was expected, so its effect is not verified." % (s["scenario"], s["view"], last["do"]))
    return out


def evidence(source, about, pages, done, asked):
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    status = overall(pages, done)
    digest = source.digest()
    return {"format": FORMAT, "run": "%s-%s" % (now.strftime("%Y%m%dT%H%M%SZ"), (digest or hashlib.sha256(source.address.encode()).hexdigest())[:8]),
            "page": source.name, "digest": digest, "files": dict(sorted(source.used.items())), "time": now.isoformat().replace("+00:00", "Z"),
            "runtime": {"browser": about["name"], "browser_version": about["version"], "browser_sandbox": about["sandbox"], "python": platform.python_version(), "system": platform.system()},
            "settings": asked, "status": status, "levels": levels(pages, done), "pages": pages, "scenarios": done, "not_verified": limits(done, asked["theme"])}


def text_of(e):
    out = ["%s: %s" % (e["page"], e["status"].upper())]
    for p in e["pages"]:
        size = p.get("document") or {}
        out.append("  %-9s %s %dx%d%s" % (p["status"], p["view"], p["width"], p["height"], ", page is %dx%d" % (size["width"], size["height"]) if size else ""))
        out += ["            " + x for x in ([p["fault"]] if p.get("fault") else []) + (["the page is empty"] if p.get("blank") else []) + ["error: " + x for x in p.get("page_errors", []) + p.get("console_errors", [])]
                + ["missing: %(address)s (%(reason)s)" % x for x in p.get("failed_files", [])] + ["refused: %(address)s (%(reason)s)" % x for x in p.get("refused", [])]]
    for s in e["scenarios"]:
        out.append("  %-9s %s, %s%s" % (s["status"], s["scenario"], s["view"], ": " + s["reason"] if s.get("reason") else ""))
        out += ["            step %d, %s %s%s: seen: %s" % (x["step"], x.get("do") or x.get("expect"), x.get("target", ""), " = %r" % x["is"] if "is" in x else "", x.get("seen")) for x in s.get("steps", []) if x.get("result") == "failed"]
        out += ["            error: " + x for x in s.get("page_errors", []) + s.get("console_errors", [])] + ["            missing: %(address)s (%(reason)s)" % x for x in s.get("failed_files", [])]
        out += ["            refused: %(address)s (%(reason)s)" % x for x in s.get("refused", [])]
    out += ["  %s: %s" % x for x in e["levels"].items()]
    return "\n".join(out)


def prepare(folder):
    """An empty folder for the results. A folder with other things in it is left alone."""
    folder = pathlib.Path(folder)
    if folder.exists() and any(folder.iterdir()) and not (folder / "run.json").exists() and not (folder / "report.json").exists():
        raise Wrong("%s holds other files; name a new folder for the results" % folder)
    if folder.exists():
        for f in folder.iterdir():
            if f.is_file() and (f.suffix in (".png", ".jpg") or f.name in ("run.json", "report.json", "report.md")):
                f.unlink()
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--view", action="append", default=[])
    ap.add_argument("--scenarios")
    ap.add_argument("--ready")
    ap.add_argument("--only", action="append", default=[])
    ap.add_argument("--theme", choices=("light", "dark"), default="light")
    ap.add_argument("--locale", default="en-US")
    ap.add_argument("--scale", type=float)
    ap.add_argument("--reduced-motion", action="store_true")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--out", default="page-run")
    ap.add_argument("--format", choices=("png", "jpeg"), default="png")
    ap.add_argument("--profiles-file")
    ap.add_argument("--authorized", action="append", default=[])
    ap.add_argument("--allow-origin", action="append", default=[])
    a = ap.parse_args(argv)
    scratch = tempfile.mkdtemp(prefix="page-run-")
    try:
        if not 0.5 <= a.timeout <= 120:
            raise Wrong("the time limit has to be between 0.5 and 120 seconds")
        if a.scale is not None and not 0.5 <= a.scale <= 4:
            raise Wrong("the scale has to be between 0.5 and 4")
        known = read_profiles(a.profiles_file)
        views = [view(n, known) for part in a.view or ["desktop"] for n in part.split(",") if n.strip()]
        source = Source(a.page, a.authorized, a.allow_origin)
        scenarios = read_scenarios(a.scenarios) if a.scenarios else []
        ready = a.ready or (json.loads(pathlib.Path(a.scenarios).read_text(encoding="utf-8")).get("ready") if a.scenarios else None)
        if a.only:
            if set(a.only) - {s["id"] for s in scenarios}:
                raise Wrong("no such scenario: %s" % ", ".join(sorted(set(a.only) - {s["id"] for s in scenarios})))
            scenarios = [s for s in scenarios if s["id"] in a.only]
        folder = prepare(a.out)
        asked = {"views": [v["name"] for v in views], "theme": a.theme, "locale": a.locale, "scale": a.scale, "reduced_motion": a.reduced_motion, "timeout": a.timeout,
                 "scenarios": pathlib.Path(a.scenarios).name if a.scenarios else None}
        try:
            with Browser() as b:
                pages, done = run(b, source, views, scenarios, pathlib.Path(scratch), a.theme, a.locale, a.scale, a.reduced_motion, a.timeout, a.format, ready)
                e = evidence(source, b.about, pages, done, asked)
        except Unavailable as why:
            e = {"format": FORMAT, "page": source.name, "status": "unverified", "reason": str(why), "settings": asked, "pages": [], "scenarios": [],
                 "levels": {k: "no" for k in ("code executed", "page rendered", "actions carried out", "expected results seen", "look reviewed", "approved by a person")},
                 "not_verified": ["Nothing was opened, run or seen."]}
            (folder / "run.json").write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("%s: UNVERIFIED. %s. Nothing was opened, run or seen.\nTo change that: pip install playwright, then playwright install chromium." % (source.name, str(why)[0].upper() + str(why)[1:]))
            return 3
        for f in pathlib.Path(scratch).iterdir():
            shutil.move(str(f), str(folder / f.name))
        (folder / "run.json").write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(text_of(e) + "\n  written: %s" % (folder / "run.json"))
        return 0 if e["status"] == "passed" else 1
    except Wrong as why:
        print("cannot run: %s" % why, file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
