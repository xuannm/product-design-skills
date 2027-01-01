# xnm-concept-to-system

> Turn an agreed look into a working design system, from a brief, concept, screenshot, moodboard or finished screen: decisions with reasons, tokens with themes, the few components needed, proof on real screens; or find what an existing system covers and extend it as little as possible. Use for make a design system from this, does our system cover this, we need dark mode. Not for finding the look (xnm-art-direction), a system programme (xnm-design-system-foundations), token naming alone (xnm-design-tokens), one component in depth (xnm-component-spec) or carrying a page into Figma (xnm-figma-production).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# From Concept to System

Use when a look has to become something a team can build with. A system is ready when screens nobody planned for can be made from it and still belong together, not when a page of samples looks complete.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-concept-to-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## First: which mode
Look for a system before making one: token files, variables, a library, a brand book, repeated classes in the code. Say in the first lines which mode you took and what shows it.

| Found | Mode | What you may change |
|---|---|---|
| A system in use that covers the need | **A. Use it** | Nothing. Build with it, and say which parts you used |
| A system in use with a gap | **B. Extend it** | Only add. What exists stays as it is |
| No system, or only a concept | **C. Create it** | Everything, from the concept |
| Traces of one: repeated values, no names | **C**, from `inventory` | What is used most is kept, unless the concept says otherwise |
| A sound system and a wish to "modernise" | **A** | Nothing until the need is known. Say that it is sound, and what shows it |

An approved system is not replaced because another would look better. Whoever asks for a new look on top of it gets B, and the reason and the cost of a change as a separate proposal for its owner. The user's word goes before this table. If two systems are found, ask which one counts; if they are to be joined: `living-system.md` in the references of `xnm-design-system-governance`, part 5.

For A and B read `references/existing-system.md`. For C read `references/decisions.md`.

## Process
1. **Read the source for what it says.** From a brief: facts and limits. From a picture: what can be seen, with sizes measured and colours read; what cannot be known from it (states, other sizes, fonts, dark) is written down as open. From a moodboard: qualities, not its values. Without an agreed look, get one first with `xnm-art-direction`.
2. **Decide,** in the order of `references/decisions.md`: principles, colour, type, space and grid, shape, depth, icons and pictures, motion, density, narrow windows, languages. Each decision has a value, a reason from the concept, and what it rules out. No reason: leave the default of the platform and say so.
3. **Write the tokens** in the tiers this project needs (raw values and roles; component tokens only by TOK-09), by `xnm-design-tokens`. Only the themes somebody asked for. Then `python <xnm-design-tokens>/scripts/token_tool.py check tokens.json`.
4. **Choose the components from the screens,** not from a list of what systems have. Draw the main tasks, mark what comes back, and take that. A thing that stands once is part of a screen. For each: purpose, what it is not for, anatomy, properties, states, keyboard and name, content, narrow windows (`xnm-component-spec`; write `components.json` in the form of `scripts/system_check.py`).
5. **Prove it on screens with real content:** the main one, a second task, one with much data, one empty or with an error, and one in another theme or a narrow window. Built from tokens and components only, `data-component` on each part.
6. **Measure and look.** `token_tool.py check --pages`, `python scripts/system_check.py components.json <screens>`, `xnm-browser-check` for the open pages, and your eyes: do the five screens belong to one family, and to the concept?
7. **Repair the system, not the screen.** If a screen needs an exception, a token or a variant is missing, or the screen is wrong. Decide which, change it in one place, run step 6 again. At most three rounds; what is left is listed.
8. **Write it for design and code** from the one file: `references/handing-over.md`.

## Rules
| Code | Rule |
|---|---|
| CTS-01 | The mode is named with its evidence. An existing system is changed only by additions, unless its owner agreed |
| CTS-02 | Every decision has a value, a reason and something it rules out |
| CTS-03 | What a source cannot show is open, not invented |
| CTS-04 | Each component stands on at least one of the shown screens and is described as used |
| CTS-05 | The system is shown on five screens with real content, one of them with much data and one empty or wrong |
| CTS-06 | Screens hold no raw colours and sizes; the check was run, and its numbers are given |
| CTS-07 | An inconsistency is repaired in the token or component, not on the screen |
| CTS-08 | Synchronised, imported, published is said only of what was done and read back here |

## Weak and strong
| Weak | Strong |
|---|---|
| "Primary: blue. Trustworthy." | "Moss green only on what can still be booked. Rules out: green headings, green icons" |
| 48 components from a list | 9 components, each on two or more of the five screens |
| A page of samples as proof | An order list with 60 rows, a long name and one late order |
| Screenshot shows a button, hover and focus are "extracted" | "Hover, focus and disabled are not in the picture. Proposed: ..." |
| `padding: 13px` on one screen | The row was too tight for two lines: `space.row` changed, all lists checked |

## Answer
Mode and evidence · the idea in one sentence · decisions with reasons (table) · files: tokens, components, screens, exports · what was measured, with numbers · what was repaired · open points and who decides. For mode B first of all: what is there already, the gap, the smallest addition, what it touches.

---

## File: `references/decisions.md`

# Decisions, in order

Each line of the result: decision · value · reason from the concept · rules out. Earlier lines bind later ones.

| Part | Decide | Test |
|---|---|---|
| Principles | Two to four sentences that settle a dispute | The opposite is reasonable too |
| Identity | The one thing that is recognised without the name: a shape, a way to set numbers, a line, a colour with a job | Take the logo away: whose is it |
| Colour | Grounds first, then text, lines, the one colour for action, then states. Each colour has a job; most of the surface has none | Grey picture: still clear what leads |
| Type | Families with all needed letters, 5 to 7 roles, line heights, how numbers are set | The longest text and the largest number |
| Space and grid | One base step, inside a part less than between parts, width of reading, columns for the window classes | Squint: groups are seen without lines |
| Shape | One rule for corners and lines, and where it is broken on purpose | Two parts side by side look like relatives |
| Depth | What may lie above what, and how it is shown: ground, line or shadow, not all three; `surfaces.md` in the references of `xnm-visual-hierarchy-design` | Dark theme: still seen |
| Material and texture | Only when the idea needs one, and where | Text on it stays readable |
| Icons and pictures | Weight, corners, size; what a picture may show; what stands there when there is none. How they and motion are chosen: `imagery-and-motion.md` in the references of `xnm-art-direction` | Next to the text: same weight |
| Motion | What moves and what it explains; durations; what happens with reduced motion | Without it nothing is lost |
| Interaction | How the parts say "I can be used", focus, selected, busy | Keyboard only |
| Density | One, or two with a reason: many rows a day against once a week | Targets keep their size |
| Themes | Which ones, for which place or hour. Dark is decided again, not turned round | Same roles, own contrast |
| Windows | What moves, what is folded, what goes | 320 wide and the largest one |
| Languages | Growth of short texts, marks above capitals, right to left, formats of numbers and dates | Longest language in the narrowest place |
| Accessibility | Contrast per pair, target size, focus, text at 200 % | Measured, not promised |

## From a picture
Read at most what the picture holds: proportions, order of sizes, share of each ground, corner to height, weight of lines, what repeats. Values read from a compressed picture are close, not exact: say "about". Not in the picture: the font's name (say what it resembles), states, behaviour, what happens with other content, and whether its colours were ever approved.

## From a moodboard
Write what the pictures share, in words for weight, distance, light, order. Choose one quality that suits the product and give it a value. Leave the rest. A layout or a mark of one of the pictures is not taken over.

## Languages in the tokens
Font stacks per script, line height for scripts with marks above and below, and space that is named by start and end belong to the system. Numbers for growth of text come from real translations where there are some.

---

## File: `references/existing-system.md`

# When a system exists

## Take stock
1. `token_tool.py inventory <pages and css> --tokens tokens.json` counts the values in use and lists those without a token. Other names for tiers: `--tier primitive=core`.
2. Components: name, variants, states, where used. In Figma, read variables, styles and components with the connection's tools; a picture of a library page is not an inventory.
3. Read what is approved and by whom. No date and no owner: say so.

Counting shows what is there. A value used 40 times may be a mistake 40 times. What was read, what is only seen in a picture and what could not be opened stay three different things; names of tokens and detached parts are never read from a picture.

**The team's own word first:** its documentation, decisions, exceptions, a configuration file (`design-config.md` in the references of `xnm-design-system-foundations`). What is agreed is kept, also where you would have done it otherwise.

## Is there a gap
Try in this order, and stop at the first that works:
1. An existing part as it is.
2. An existing part with other content, or two existing parts together.
3. An existing property used for the first time here.
4. A new value for an existing property (a variant, a size).
5. A new semantic token that points to an existing raw value.
6. A new component made from existing tokens.
7. A new raw value (reference token).

From 4 on it is a change to the system: need, at least two places or a strong reason for one, and who decides. A new shared component asks for more: `new-or-not.md` in the references of `xnm-component-spec`, also for replacing and forking.

**Nothing to add** is a good answer: show the existing part filled in for this case.

## When a new part is needed
- **One language of signs.** The large and the small form use the same marks; what tells the points apart in one tells them apart in the other.
- **Made for its kind, not for this one list.** Its points come in as data; it holds for the next case as well, or say why not.
- **The hard cases first:** goes back, stands still for long, late, left out, a value nobody knows. These need to stand out more than the normal way.
- **In a list** the marks of all rows stand under each other, also when a row has fewer points.
- **Existing roles before new ones.** A new token only where shape, word and an existing role do not do. A token that only passes on another is left out.
- **Hand over the additions alone,** not a copy of the whole system with the new ones somewhere in it; beside them the table of what is touched, and who decides.

## Say what it touches
`token_tool.py diff old.json new.json --pages <all pages>` lists added, changed, removed and perhaps renamed tokens and the lines that use them. Adding breaks nothing. Changing a value reaches everything that points to it. Removing or renaming breaks: keep the old name as an alias for a stated time.

| Item | Before | After | Reaches | Who has to act |
|---|---|---|---|---|

Not looked at: pages and products whose files were not given.

## A new theme for a system without one
Colours in the semantic tier get a second value; the primitives grow where needed. Raw values in the pages have to go first: they stay light in the dark. Count them before you promise a date.

---

## File: `references/handing-over.md`

# For design and for code

One file, `tokens.json`, is the source. Everything else is written from it and not edited by hand.

| For | How | Is it done here |
|---|---|---|
| CSS | `token_tool.py export tokens.json --to css` | yes, a file |
| JavaScript, frameworks | `--to js`: names that point to the CSS properties | yes, a file |
| Tools that want plain values | `--to flat`: every mode resolved | yes, a file |
| Figma | `--to figma`: collections, modes, variables, aliases, names for code, styles | **a plan only** |
| iOS, Android | from the flat file with the team's own tool; sizes become pt or dp, text sp on Android and scaling text styles on iOS | no |

## Into Figma
With a connection that may write, and after the user named the file: create collections and modes, then primitives, then semantic with aliases, then component tokens; text and effect styles; then components with properties of the same names as in `components.json`. Read back what is there and compare counts, modes and five values. Only then say it is in Figma, with the file and the numbers.

Without write access: hand over the plan and say that nothing in Figma was changed.

Variables do not hold everything. What the plan lists under `left_out` or `styles` is told, not dropped.

## Components
| | Figma | Code |
|---|---|---|
| Name | `Button` | `Button` |
| Property | variant property `variant` | prop `variant` |
| State | variant or interaction | attribute or pseudo-class |
| Words | text property | prop or slot |

A pair that has no other half is listed. Which side leads is decided for each kind of fact: `design-and-code.md` in the references of `xnm-design-system-governance`.

## Said and not said
"Exported", "written" for files made here. "Synchronised" only after both sides were read and compared. "Approved" only with the name of who approved.

---

## File: `scripts/system_check.py`

```python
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
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
