# xnm-figma-production

> Build, change or check a design in Figma as real layers: automatic layout, named layers, editable text, components with properties, variables, styles, prototype links, and proof of what was written. Also find out what the Figma connection here can do, and prepare a hand-over when it cannot write. Use for put this into Figma, build these screens in Figma, change this in our file, is this file editable or ready for developers, what was detached, clean this file up. Not for deciding the look (use xnm-art-direction), organising a library (use xnm-design-library-structure), checking against a design system (use xnm-design-system-lint), an HTML prototype (use xnm-figma-to-prototype) or only the texts in a frame (use xnm-figma-english-editor).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Figma Production

Use when a design has to live in Figma so that somebody else can go on with it. A frame is good when a colleague can change a text, a colour or a width without repairing the rest.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-figma-production.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## First: what can be done here
Look at the tools that are really there and sort them by `references/connection.md`. Say in one line what follows: **write**, **read only** or **none**. A tool's name in a skill or in memory is no proof that it is here.

"Is it ready for developers", "check the structure", "clean it up", points for the file: `references/production-ready.md`. With pictures only, nothing is said about layout, components, variables or names.

| Connection | Do |
|---|---|
| Writes layers | Build or change, then read back |
| Reads only | Check, measure, and hand over the changes: `references/without-writing.md` |
| None | Hand over; ask for an export or pictures if the present state matters |

## Whose file
- **Writing needs a yes for this file.** "Build it in Figma" with a link is a yes for that file. Without a link: a new file, and the question which team it belongs to when there are several.
- An existing file: read `references/changing.md` first. What was not named stays as it is.
- Never: write into a library that others use, publish, merge a branch, delete pages, or touch comments, unless that was asked for in these words.

## Process
1. **Read what is there:** pages, components, variables, styles, how layers are named. With a system: use its parts; search the connected libraries before drawing a button. Without one: only as much system as the screens need, from `xnm-concept-to-system`.
2. **Plan in a few lines:** screens, sizes, components, variables, pages. As many pages as the work has; one page is fine. No page for a cover, archive or notes nobody asked for.
3. **Variables and styles first,** then components, then screens from instances: `references/building.md`. If `token_tool.py export --to figma` of `xnm-design-tokens` wrote a plan, follow it.
4. **Build in steps that can be repeated,** each giving back the IDs it made. After an error look at what is there before trying again; a half-made step is finished or taken out, not built twice.
5. **Read back.** Run `scripts/figma_read.js` in the file with the tool that runs code, save the answer, then `python scripts/figma_qa.py check reading.json --wants frames=4,components=6`. A large page comes in several answers: while `next` is not empty, run it again with `ROOTS` = `next` and name all files behind `check`. A reading with something left to read is not complete.
6. **Look.** A picture of every screen, taken from the file, beside the source. Structure can be right and the screen wrong, and the other way round.
7. **Try it:** a text twice as long, a wider frame, the other theme, on a copy that is removed afterwards. That shows more than any list.
8. **Correct** in the component or variable, not on the instance. Three rounds at most, the rest is listed.

## Rules
| Code | Rule |
|---|---|
| FGP-01 | What the connection can do is found out here and said; no capability is invented |
| FGP-02 | "Created", "changed", "in Figma" only for what was read back from the file, with its link and numbers |
| FGP-03 | A screen is made of layers. A picture of a screen or an import is called that |
| FGP-04 | Parts that belong together stand in automatic layout; fixed places only for what lies above others |
| FGP-05 | What stands three times is a component; what changes in it is a property |
| FGP-06 | Colours, text and distances come from variables or styles where the file has them |
| FGP-07 | In an existing file only named layers are changed; before and after are compared by reading |
| FGP-08 | The way back exists before the first change and is told |
| FGP-09 | Checks that were not run, and tests that were only thought through, are listed as such |

## Weak and strong
| Weak | Strong |
|---|---|
| "I created the file in Figma" after writing a plan | "Nothing in Figma was changed. This plan holds 34 variables and 4 screens" |
| A screenshot in a frame | 41 layers, 12 of them instances, all texts editable |
| `Frame 213`, `Group 9` | `Order row`, `Delivery time` |
| 24 variants for two sizes and hidden icons | Property `size`, on and off for the icon, text as a property |
| "Updated the buttons" | "Changed: label of `Book` on 3 screens. Moved with it: the price. Everything else is as before (compared 212 layers)" |

## Answer
What was made or changed, with link · screens and parts in numbers · checked how: read, picture, tried out · differences from the source · what is not done and why · how to go back. For a check only: what stops others from working with the file, first.

---

## File: `references/building.md`

# Building with layers

## Order
1. **Variables:** raw values, then roles that point to them, modes for themes. Scope each one: a text colour is offered for text only. Give the name used in code.
2. **Text and effect styles.** Load each font first; if one is missing, stop and say it. Do not put another in silently.
3. **Components,** the small ones first. Name as in code.
4. **Screens** from instances.
5. **Links** between screens for the main way through, if a prototype is wanted.

## Automatic layout
| Case | Set |
|---|---|
| Text that may grow | width fills the parent, height follows the text |
| Button, chip | both follow the content, with padding |
| List | vertical, rows fill the width |
| Screen | fixed width, height follows the content or scrolls |
| Badge on a corner | absolute, tied to that corner |
| Bar at the edge of the window | tied to both sides |

Distances are gap and padding, not empty layers. Test: text twice as long, frame 20 % wider.

## Components
First look in the library for what is there (name, synonyms, purpose) and take it. A new component in a shared library waits for its owner: build it beside, marked as a proposal.

- **Variant** when the picture changes: size, tone, state. **On and off** for a part that may be missing. **Exchange** for an icon. **Text** for words.
- Names of variants: `size=M, state=focus`. Every combination that exists can be used; combinations nobody needs are left out and named.
- States that are seen only while using (hover, focus, busy) are drawn once in the component, not on every screen.
- Description: what it is for, what not.

## Names and pages
Layers by what they are: `Delivery time`, not `Text 4`. Screens in the order of use: `Booking 1 Choose a time`, with the state in the name when it is not the normal one. Windows of one screen stand beside each other.

Pages only when there is something for them. A usual order when there is much: screens, components, foundations.

## From an HTML page
Take values from the page itself (sizes, colours, fonts as computed), not from a picture. An import gives a quick picture to compare with; the design is then built from components beside it and the import is removed or marked as reference.

## Pictures and icons
Icons as vector shapes, one component each. Photographs as image fills, with a name that says what is in them. No picture yet: a marked empty place with its size.

---

## File: `references/changing.md`

# Changing a file that exists

1. **Say what will change,** as a list of layers with before and after, and what else will move. For a wish such as "shorten the title" this is one line. Go on when the user asked for exactly this; ask when the change reaches a component used elsewhere, a library, or more than was named.
2. **Way back first.** A named version, or a copy of the frame beside it, or the old values in the answer. Say which. Without any of them: only small changes whose old values are listed.
3. **Read before:** `scripts/figma_read.js` for the frames, kept as `before.json`. Compare its date with the last look: others may work in the file. What changed since is not overwritten.
4. **Change the layers by their IDs.** Text: load its present font first and keep mixed formats. A value that hangs on a variable stays on it. No detaching of instances to get a change through: set the property, or say that the component does not allow it.
5. **Read after** and compare:
   `python scripts/figma_qa.py compare before.json after.json --allowed 12:30,12:41`
   When a reading came in several answers, put them together first: `python scripts/figma_qa.py join before.json part-1.json part-2.json`.
   What is `outside` and more than moved is put right or told.
6. **Look at the picture** of each frame that changed, and of one that uses the same component.

## Summary for the owner
| Layer | Before | After | Moved with it |
|---|---|---|---|

Then: not touched, how to go back, open questions. "Everything else is as before" only with the number of layers compared.

## When it is not a change but a repair
Broken links, missing fonts, detached parts found on the way are listed, not mended on the side.

---

## File: `references/connection.md`

# What a Figma connection can do

Sort the tools you have by what they do. Names differ between connections and change; the table names tools of Figma's own server as they were in December 2026, to help to recognise them.

| Kind | What it gives | Known names | Watch for |
|---|---|---|---|
| Structure | layers, sizes, places | `get_metadata` | no colours, no styles; x and y count from the layer that holds it, not from the screen; the height of a text is the height of its line, not of its letters |
| Design with hints for code | values, components, text | `get_design_context` | a reference, not finished code |
| Pictures | what the frame looks like | `get_screenshot` | proof of the look, not of the structure |
| Variables | names and values used by a layer | `get_variable_defs` | not all variables of the file; one value each, in the mode that is set, without collection and other modes. For all of them: `figma_variables.js` of `xnm-design-tokens` |
| Libraries | published parts and styles | `search_design_system`, `get_libraries` | only what the account may see |
| Code in the file | reads and writes nearly everything: layers, automatic layout, components, variants, properties, variables with modes, styles, links between frames | `use_figma` | needs a seat that may edit; one page at a time; some calls are not there; an answer over 64 000 bytes is an error and the run counts for nothing: read in parts |
| Import of a page | plain layers from HTML | `html_to_figma` | uses no components, variables or library: not a finished design |
| New file | an empty file, in drafts or a project | `create_new_file` | ask for the team when there are several |
| Way back | a named version, a branch | `save_file_version`, `create_branch` | branches only in some plans; no tool is known here that brings an old version back: a person does it in the history |
| Pictures into the file | images for fills | `upload_assets` | rights to the picture |

**Account.** The seat decides: a view seat reads and may not write, and calls may be limited. Two connected accounts are two lists of tools; use the one that owns the file.

## What deceives when a file is read by code
Seen in a real file in December 2026:
- `absoluteRenderBounds` ends where a frame above cuts, and frames made by code cut by default. A text that is cut looks as if it fits: take `absoluteBoundingBox`.
- A text with several styles answers "mixed" for style, size and colour. That is not "no style": read its parts with `getStyledTextSegments`.
- Words set through a property of a component do not stand in `overrides` of the instance; links and sizes do.
- A variable copied as an object comes out empty: name each field.
- A frame with a link out and none in becomes a start "Flow 2" by itself. That proves no entry: it is often a screen nobody can reach.
- Notes (`annotations`) can be put on frames, texts and layers in instances, not on groups and sections. Setting them replaces the whole list: keep the old ones.
- The mark "ready for development" can be read; no call was found here that sets it.

## Not possible, or not known
Say it plainly instead of trying around it:
- Publishing a library, merging a branch, rights and sharing: no tool found means a person does it.
- Bringing back an old version.
- Whether a prototype feels right: links can be written and read; playing them is for a person or a browser.
- What a plugin or a script of another team would do.

A page that is open in a browser is not a connection. Do not write into it by clicking unless the user asked for exactly that.

---

## File: `references/production-ready.md`

# Is this file ready for others?

"Check the structure", "ready for developers", "clean it up before we publish". Judge what others have to do with it: change a text, use a part again, build it.

## What can be known from what
| At hand | Can be judged | Cannot |
|---|---|---|
| Reading made in the file | layout, names, variables, components, links, texts | whether it is right for the task, use in other files |
| Reading and a copy to try on | also: long text, narrow frame, other theme | |
| Pictures only | what is seen: `xnm-visual-design-review` | layout, components, variables, names. No points for them |
| Nothing | a plan, a list of what to look at | anything about the file |

## Layout
Right: direction, padding and gaps on the frame; what grows with its content hugs, what takes the room fills, few things are fixed: icons, pictures, a least width. A text whose width is fixed and whose height does not grow will be cut one day.
**Fixed or free on purpose:** a badge in a corner, points of a chart, pins on a map, a signature field, a printed poster, a sketch. Note them as meant (`--meant`), so that they do not come up again.
Try: text twice as long, empty, very large number, narrower and wider frame, larger letters, other direction. On a copy that is taken away. It tests the structure, not the translation.

## Components
| Found | Do |
|---|---|
| Three buttons with near names | see which is used and by whom; one stays, the others are led over step by step: `xnm-design-system-governance` |
| Many variants | on and off, texts, exchanged parts instead of more pictures: `variants.md` of `xnm-component-spec` |
| Texts changed on instances | normal, if they are properties. Changed colour, corner, padding by hand is drift: a value or a variant is missing |
| Detached | first look for the reason in name or note. None: put the instance back, keep the content |
| Something that stands once | stays as it is. Repeats, or has to change together: a component |

## Variables and system
A value written by hand that equals a variable gets it, **if the meaning fits**: the same green may be a park on a map. A value without a variable that comes up often is a request to the system, no private variable. "Uses our system" can be said only with the system at hand; "consistent in itself" always. A part the library lacks is no fault of the file.

## Files and names
Keep what the team has; numbers that developers search by are not touched. Where there is nothing: the library apart; a file for a feature or area; trials apart from what is agreed; one place that says which frames are current, who owns them and since when. Name frames by screen and state. History belongs to versions, not to names with "final2". Old pages are moved after a yes, not deleted.

## Links between frames
Each frame can be reached, each overlay can be closed, back leads back, one start is marked, error has a way on. A prototype shows a way through; it does not show how the product behaves.

## Handing over
| Holds | |
|---|---|
| what is current | frames, version, date, owner |
| parts and tokens by name | no values copied out |
| layout rules | what grows, what stays, least and largest, windows |
| states with what triggers them | also refused, no answer, empty, no right |
| content | longest text, limits, who writes |
| access | order, names, keyboard, focus |
| criteria | requirement → frame → component → state → criterion; only IDs that exist |
| open | questions with who answers, and what is assumed meanwhile |

Ready is what can be built without asking. Missing states, one window only and notes such as "API??" are named first; what is good in one line.

## Changing it
Look only · say what to change · change a copy · change what was agreed · read again. The first two need no yes. For the others `changing.md`. A file that others use, a library, pages that look old: list, ask, then do. Nobody but its owner publishes. "Clean it up" is a wish, not a leave to delete.

## With numbers
`python scripts/figma_score.py reading.json [--also hand.json] [--meant meant.json]` counts what the reading shows, for nine areas, and keeps three things apart: points of what was looked at, the share that was looked at, what failed. What a reading cannot show (does it follow the system, is it ready to hand over, does it hold long text) counts only with `--also`, by somebody who looked. The weights can be changed with `--weights`. Points are no release.

---

## File: `references/without-writing.md`

# When nothing can be written into Figma

Say it in the first sentence: nothing in Figma was made or changed. Then give what makes the work there short.

| Give | From | Form |
|---|---|---|
| Variables and styles | `tokens.json`, `token_tool.py export --to figma` | file |
| Screens | one line per layer: name, kind, layout, width and height behaviour, gap and padding, variable, text | table per screen, in the order of building |
| Components | names, properties, states, words that can change | table |
| Pictures | the built page or prototype in all needed windows | files |
| Measures | taken from the page in a browser, or from the picture as "about" | in the table |
| Changes to an existing file | layer, before, after | list to tick off |

A person builds from it in this order: variables, styles, components, screens, links. Name the two or three places where one can go wrong.

If only reading is possible, read first and give the difference to what is there, not a whole new design.

Later, when writing is possible, the same files are the plan. Until then no sentence says "synchronised", "imported" or "updated".

---

## File: `scripts/figma_qa.py`

```python
#!/usr/bin/env python3
"""Judge the structure of Figma screens from what figma_read.js returned, and compare two readings of one file.

  python figma_qa.py check reading.json [reading-2.json ...] [--json report.json] [--wants frames=4,components=3]
  python figma_qa.py compare before.json after.json [--allowed 12:30,12:41]

`check` says whether the frames can be edited: layers instead of a picture, automatic layout, names, texts, components, variables,
links. `compare` lists what was added, changed and removed, and what lies outside of the layers that were allowed to change.
A large page comes in several answers: give all of them to `check`. For `compare` join them first:
  python figma_qa.py join whole.json reading.json reading-2.json
It needs a reading made in the file. Without one there is nothing to check, and the answer is not "passed".
Exit code: 0 nothing failed, 1 something failed, 2 wrong call or file.
"""
import argparse, collections, json, pathlib, re, sys

PLAIN = re.compile(r"^(Frame|Group|Rectangle|Ellipse|Line|Vector|Text|Component|Instance|Polygon|Star|Union|Subtract)(\s+\d+)?$")
BOXES = {"FRAME", "COMPONENT", "INSTANCE"}
DUMMY = re.compile(r"lorem ipsum|^(label|text|title|button|heading|type something)$", re.I)


def read(*paths):
    """One reading, or several answers of the reader that belong together."""
    d = one(paths[0])
    for p in paths[1:]:
        more = one(p)
        if more.get("reader") != d.get("reader"):
            raise ValueError("%s comes from another version of the reader" % p)
        here = {n["id"] for n in d["nodes"]}
        d = dict(d, nodes=d["nodes"] + [n for n in more["nodes"] if n["id"] not in here], next=d.get("next", []) + more.get("next", []), cut=d.get("cut", 0) + more.get("cut", 0))
    if "next" in d:                                             # what was left for the next run and came with it is not missing
        here = {n["id"] for n in d["nodes"]}
        d["next"] = [x for x in d["next"] if (x[0] if isinstance(x, list) else x) not in here]
        d["cut"] = len(d["next"])
    return d


def one(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    if isinstance(d, dict) and isinstance(d.get("result"), dict):
        d = d["result"]
    if not isinstance(d, dict) or not isinstance(d.get("nodes"), list) or not d["nodes"]:
        raise ValueError("%s is no reading of figma_read.js: no nodes" % path)
    return d


def area(b):
    return b[2] * b[3] if b else 0


def check(d, wants=None):
    found, nodes = [], {n["id"]: n for n in d["nodes"]}
    kids = collections.defaultdict(list)
    for n in d["nodes"]:
        kids[n.get("parent")].append(n)
    def say(code, level, n, text):
        found.append({"code": code, "level": level, "node": n["id"] if n else "", "name": n["name"] if n else "", "text": text})
    def below(n):
        for c in kids[n["id"]]:
            yield c
            yield from below(c)
    top = [n for n in d["nodes"] if n["type"] in ("FRAME", "INSTANCE") and (n.get("parent") is None or nodes.get(n["parent"], {}).get("type") in ("PAGE", "SECTION"))]
    for n in d["nodes"]:
        if n.get("detached") and not n.get("inInstance"):
            say("FGQ-12", "warn", n, "was an instance and is detached: a reason in its name or a note, or put the instance back")
        over = nodes.get(n.get("parent"), {})
        if n["type"] == "TEXT" and not n.get("inInstance") and not n.get("hidden") and not n.get("absolute") and over.get("layout", "NONE") != "NONE" and n.get("resize") == "NONE" and (n.get("sizing") or ["FIXED"])[0] == "FIXED":
            say("FGQ-13", "warn", n, "a text box of fixed size in a layout that grows: longer text runs out of it")
        if n.get("variants", 0) > 40:
            say("FGQ-14", "warn", n, "%d variants: see whether some are on and off, texts or exchanged parts" % n["variants"])
    if d.get("cut"):
        say("FGQ-00", "not checked", None, "the reading was cut: at least %d layers are missing. Run the reader again with what stands under next, or read the screens one by one" % d["cut"])
    if not top and not any(n["type"] in ("COMPONENT", "COMPONENT_SET") for n in d["nodes"]):
        say("FGQ-00", "fail", None, "no frame and no component in the reading")
    for s in top:
        inside = list(below(s))
        texts = [n for n in inside if n["type"] == "TEXT" and not n.get("hidden") and not (d.get("reader") == 2 and n.get("inInstance"))] + [w for n in inside for w in n.get("words", [])]
        pictures = [n for n in inside + [s] if n.get("image") and area(n.get("box")) >= 0.8 * area(s.get("box"))]
        if pictures and len(texts) < 3:
            say("FGQ-01", "fail", s, "a picture of a screen, not a screen: %d texts, one image over the whole frame" % len(texts))
        elif not texts and area(s.get("box")):
            say("FGQ-01", "warn", s, "holds no editable text")
    own = [n for n in d["nodes"] if not n.get("inInstance")]
    frames = [n for n in own if n["type"] in ("FRAME", "COMPONENT") and len([c for c in kids[n["id"]] if not c.get("absolute")]) > 1 and not all(c["type"] in ("VECTOR", "LINE", "ELLIPSE", "BOOLEAN_OPERATION", "RECTANGLE", "POLYGON", "STAR") for c in kids[n["id"]])]
    loose = [n for n in frames if n.get("layout", "NONE") == "NONE"]
    for n in loose:
        say("FGQ-02", "warn", n, "%d parts without automatic layout: longer text will not push the rest" % len(kids[n["id"]]))
    for n in own:
        if n["type"] == "GROUP" and any(c["type"] == "TEXT" for c in kids[n["id"]]):
            say("FGQ-02", "warn", n, "a group that holds text: a frame with automatic layout can grow")
    named = [n for n in own if n["type"] not in ("PAGE", "VECTOR")]
    # Screen by screen: one careless screen would disappear among many good ones.
    place = lambda n: next((p for p in [n["id"], *up(n, nodes)] if any(p == s["id"] for s in top)), None)
    by_screen = collections.defaultdict(list)
    for n in named:
        by_screen[place(n)].append(n)
    for some in by_screen.values():
        plain = [n for n in some if PLAIN.match(n["name"]) and not (n["type"] == "TEXT" and n["name"] == n.get("text"))]
        if len(plain) > 0.1 * len(some):
            say("FGQ-03", "warn", plain[0], "%d of %d layers have the name they were born with" % (len(plain), len(some)))
    raw = [n for n in own if (n.get("rawFill") or n.get("rawStroke")) and not n.get("hidden") and n["type"] != "PAGE"]
    painted = [n for n in own if n.get("rawFill") or n.get("rawStroke") or {"fills", "strokes"} & set(n.get("bound", []))]
    if raw:
        colours = collections.Counter(c for n in raw for c in n.get("rawFill", []) + n.get("rawStroke", []))
        say("FGQ-04", "warn", raw[0], "%d layers with a colour that is neither variable nor style: %s" % (len(raw), ", ".join(c for c, _ in colours.most_common(6))))
    text = [n for n in own if n["type"] == "TEXT"]
    bare = [n for n in text if not n.get("textStyle") and "fontSize" not in n.get("bound", [])]
    if bare:
        say("FGQ-05", "warn", bare[0], "%d of %d texts have no text style and no variable" % (len(bare), len(text)))
    for n in d["nodes"]:
        if n.get("missingFont"):
            say("FGQ-06", "fail", n, "the font is not there: the text looks different for others and cannot be edited")
        if n.get("placeholder"):
            say("FGQ-10", "fail", n, "is still marked as being worked on")
        if n["type"] == "TEXT" and not n.get("hidden"):
            if not n.get("text", "").strip():
                say("FGQ-10", "warn", n, "an empty text")
            elif DUMMY.search(n["text"]) and not any(nodes.get(p, {}).get("type") == "COMPONENT" for p in up(n, nodes)):
                say("FGQ-10", "warn", n, "text of a sample: %s" % n["text"][:40])
            if n.get("spills"):
                say("FGQ-07", "fail", n, "the words are %.0f px higher than their box and lie on what stands below" % n["spills"])
            if n.get("outside"):
                say("FGQ-07", "fail" if not n.get("truncates") else "note", n, "%.0f px of the text lie outside of %s, which cuts" % tuple(n["outside"]))
            for p in up(n, nodes) if d.get("reader") != 2 else ():
                q = nodes.get(p, {})
                if q.get("clips") and q.get("box") and n.get("box"):
                    a, b = n["box"], q["box"]
                    out = max(b[0] - a[0], b[1] - a[1], a[0] + a[2] - b[0] - b[2], a[1] + a[3] - b[1] - b[3])
                    if out > 1:
                        say("FGQ-07", "fail" if not n.get("truncates") else "note", n, "%.0f px of the text lie outside of %s, which cuts" % (out, q["name"]))
                    break
        for w in n.get("words", []):
            if not n.get("hidden") and DUMMY.search(w):
                say("FGQ-10", "warn", n, "text of a sample in an instance: %s" % w[:40])
        if n.get("hidden") and not n.get("inInstance") and not any(nodes.get(p, {}).get("type") in ("COMPONENT", "COMPONENT_SET") for p in up(n, nodes)):
            say("FGQ-16", "note", n, "a hidden layer in a screen: a leftover, or a state that should have its own frame")
        if n.get("byHand"):
            say("FGQ-15", "warn", n, "changed by hand on the instance: %s. A variant or a variable is missing, or it is a slip" % ", ".join(n["byHand"]))
        if "gone" in (n.get("links") or []):
            say("FGQ-09", "fail", n, "a link leads to a frame that is not there")
    shape = lambda n: (n["type"], tuple(shape(c) for c in kids[n["id"]]))
    alike = collections.defaultdict(list)
    for n in own:
        if n["type"] == "FRAME" and n not in top and len(kids[n["id"]]) > 1:
            alike[nodes.get(n.get("parent"), {}).get("id"), shape(n)].append(n)
    for same in alike.values():
        if len(same) > 2:
            say("FGQ-08", "warn", same[0], "%d frames beside each other are built alike and are no instances of one component" % len(same))
    for n in d["nodes"]:
        if n["type"] == "COMPONENT_SET":
            names = [c["name"] for c in kids[n["id"]]]
            if [x for x in names if not re.fullmatch(r"[^=,]+=[^=,]+(, [^=,]+=[^=,]+)*", x)]:
                say("FGQ-08", "fail", n, "variants without names of the form property=value")
            if len(set(names)) < len(names):
                say("FGQ-08", "fail", n, "two variants are the same: " + ", ".join(sorted({x for x in names if names.count(x) > 1})))
        if n["type"] == "COMPONENT_SET" or n["type"] == "COMPONENT" and nodes.get(n.get("parent"), {}).get("type") != "COMPONENT_SET":
            if not n.get("description"):
                say("FGQ-08", "note", n, "no description: what it is for and what not")
            if any(c["type"] == "TEXT" for c in below(n)) and not any(p.endswith(":TEXT") for p in n.get("properties", [])):
                say("FGQ-08", "note", n, "its words are no property: they are changed only by going into the layers")
        if n["type"] == "INSTANCE" and n.get("main", 1) is None:
            say("FGQ-08", "fail", n, "the component of this instance is gone")
    linked = {x for n in d["nodes"] for x in n.get("links") or []}
    if linked and len(top) > 1:
        lost = [s for s in top if s["id"] not in linked and not any(m.get("links") for m in [s] + list(below(s)))]
        if lost:
            say("FGQ-09", "note", lost[0], "%d frames are part of no link" % len(lost))
    instances = [n for n in own if n["type"] == "INSTANCE"]
    numbers = {"screens": len(top), "layers": len(own), "texts": len(text), "components": sum(n["type"] == "COMPONENT_SET" or n["type"] == "COMPONENT" and nodes.get(n.get("parent"), {}).get("type") != "COMPONENT_SET" for n in own),
               "instances": len(instances), "with_layout": "%d of %d" % (len(frames) - len(loose), len(frames)), "colour_from_system": "%d of %d" % (len(painted) - len(raw), len(painted)), "text_from_system": "%d of %d" % (len(text) - len(bare), len(text)), "links": len(linked - {"gone"})}
    for w in filter(None, (wants or "").split(",")):
        k, _, v = w.partition("=")
        k = {"frames": "screens"}.get(k, k)
        if k not in numbers or not v.isdigit():
            raise ValueError("--wants %s: use frames, components, instances, texts or links with a number" % w)
        if numbers[k] < int(v):
            say("FGQ-11", "fail", None, "%s: %s found, %s announced" % (k, numbers[k], v))
    return found, numbers


def up(n, nodes):
    p, seen = n.get("parent"), set()
    while p and p in nodes and p not in seen:
        seen.add(p)
        yield p
        p = nodes[p].get("parent")


def beside(d):
    """The layers with their place beside the layer that holds them: a screen that was moved on the canvas has not changed inside."""
    at = {n["id"]: n for n in d["nodes"]}
    def place(n):
        p = at.get(n.get("parent"), {}).get("box")
        return [round(n["box"][0] - p[0], 1), round(n["box"][1] - p[1], 1)] + n["box"][2:] if n.get("box") and p else n.get("box")
    return {i: dict(n, box=place(n)) if n.get("box") else n for i, n in at.items()}


def compare(a, b, allowed=()):
    if a.get("reader") != b.get("reader"):
        raise ValueError("the two readings come from different versions of the reader: read both again with one")
    old, new = beside(a), beside(b)
    def free(i, nodes):
        return i in allowed or any(p in allowed for p in up(nodes[i], nodes))
    changed = {}
    for i in old.keys() & new.keys():
        keys = sorted(k for k in (set(old[i]) | set(new[i])) - {"depth"} if old[i].get(k) != new[i].get(k))
        if keys:
            changed[i] = {"name": new[i]["name"], "what": {k: [old[i].get(k), new[i].get(k)] for k in keys}}
    added, removed = [i for i in new if i not in old], [i for i in old if i not in new]
    outside = []
    if allowed:
        for i in changed:
            only_moved = set(changed[i]["what"]) == {"box"}
            if not free(i, new):
                outside.append({"node": i, "name": new[i]["name"], "how": "moved or resized with the rest" if only_moved else "changed"})
        outside += [{"node": i, "name": new[i]["name"], "how": "added"} for i in added if not free(i, new)]
        outside += [{"node": i, "name": old[i]["name"], "how": "removed"} for i in removed if not free(i, old)]
    return {"added": [{"node": i, "name": new[i]["name"]} for i in added], "removed": [{"node": i, "name": old[i]["name"]} for i in removed], "changed": changed, "outside": outside, "cut": bool(a.get("cut") or b.get("cut"))}


def main(argv):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    c = sub.add_parser("check"); c.add_argument("reading", nargs="+"); c.add_argument("--json"); c.add_argument("--wants")
    k = sub.add_parser("compare"); k.add_argument("before"); k.add_argument("after"); k.add_argument("--allowed", default="")
    j = sub.add_parser("join"); j.add_argument("out"); j.add_argument("reading", nargs="+")
    try:
        a = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if a.job == "join":
            d = read(*a.reading)
            pathlib.Path(a.out).write_text(json.dumps(d, ensure_ascii=False) + "\n", encoding="utf-8")
            print("%d layers in %s%s" % (len(d["nodes"]), a.out, ". Not complete: %d parts are still to be read" % d["cut"] if d.get("cut") else ""))
            return 1 if d.get("cut") else 0
        if a.job == "check":
            found, numbers = check(read(*a.reading), a.wants)
            order = ("fail", "warn", "not checked", "note")
            for f in sorted(found, key=lambda f: (order.index(f["level"]), f["code"])):
                print("%-11s %s  %s %s: %s" % (f["level"].upper(), f["code"], f["node"], f["name"], f["text"]))
            print(", ".join("%s: %s" % (x.replace("_", " "), y) for x, y in numbers.items()))
            n = collections.Counter(f["level"] for f in found)
            print("%d failed, %d warnings, %d not checked, %d notes. This is structure; how it looks is seen in a picture" % (n["fail"], n["warn"], n["not checked"], n["note"]))
            if a.json:
                pathlib.Path(a.json).write_text(json.dumps({"numbers": numbers, "findings": found}, indent=1) + "\n", encoding="utf-8")
            return 1 if n["fail"] else 0
        r = compare(read(a.before), read(a.after), [x for x in a.allowed.split(",") if x])
        print(json.dumps(r, indent=1, ensure_ascii=False))
        return 1 if any(x["how"] != "moved or resized with the rest" for x in r["outside"]) or r["cut"] else 0
    except (OSError, ValueError, KeyError, TypeError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

## File: `scripts/figma_read.js`

// Reads the structure of screens in a Figma file and changes nothing. Run it with the tool that runs plugin code in a file
// (such as use_figma). Put the IDs of the frames, or of one page, into ROOTS. Save what comes back as JSON for figma_qa.py.
// One answer of such a tool holds about 64 000 bytes. If `next` comes back, run it again with ROOTS = next, save the second answer in a
// second file and give all files to figma_qa.py together. `cut` is the number of parts that were left for the next run.
const ROOTS = ["0:1"];
const BYTES = 45000;
const rows = [], next = [];
let used = 0;
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
const has = (n, k) => k in n;
const short = v => Math.round(v * 10) / 10;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const PADS = ["paddingLeft", "paddingTop", "paddingRight", "paddingBottom"];
const BY_HAND = ["fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", ...PADS];
const where = n => n.absoluteBoundingBox ? [n.absoluteBoundingBox.x, n.absoluteBoundingBox.y, n.absoluteBoundingBox.width, n.absoluteBoundingBox.height].map(short) : [short(n.x), short(n.y), short(n.width), short(n.height)];
// How far a text reaches out of the first frame above it that cuts. The box is asked, not the drawn area: Figma gives the drawn area as already cut.
function outside(n) {
  const a = n.absoluteBoundingBox;
  for (let p = n.parent; a && p && p.type !== "PAGE" && p.type !== "SECTION"; p = p.parent) {
    const b = p.absoluteBoundingBox;
    if (!p.clipsContent || !b) continue;
    const screen = p.parent.type === "PAGE" || p.parent.type === "SECTION", way = p.overflowDirection || "NONE";
    const x = way === "HORIZONTAL" || way === "BOTH" ? 0 : Math.max(b.x - a.x, a.x + a.width - b.x - b.width);
    const y = screen || way === "VERTICAL" || way === "BOTH" ? 0 : Math.max(b.y - a.y, a.y + a.height - b.y - b.height);
    if (Math.max(x, y) > 1) return [short(Math.max(x, y)), p.name];
    if (way !== "NONE") return null;
  }
  return null;
}
const shown = n => { for (let p = n; p && p.type !== "PAGE"; p = p.parent) if (p.visible === false) return false; return true; };
function words(n, r) {
  r.text = n.characters.slice(0, 80);
  r.resize = n.textAutoResize;
  if (n.textTruncation === "ENDING") r.truncates = true;
  if (n.hasMissingFont) r.missingFont = true;
  // One text can hold several styles: then the text itself answers with "mixed", and its parts are asked.
  const parts = n.characters ? n.getStyledTextSegments(["textStyleId", "fills", "fillStyleId", "fontSize"]) : [];
  if (parts.length ? parts.every(p => p.textStyleId) : typeof n.textStyleId === "string" && n.textStyleId) r.textStyle = true;
  if (typeof n.fontSize === "number") r.size = n.fontSize; else if (parts.length) r.size = Math.min(...parts.map(p => p.fontSize));
  if (!Array.isArray(n.fills)) {
    const raw = parts.filter(p => !p.fillStyleId).flatMap(p => p.fills).filter(p => p.visible !== false && p.type === "SOLID" && !(p.boundVariables && p.boundVariables.color)).map(p => hex(p.color));
    if (raw.length) r.rawFill = [...new Set(raw)];
  }
  const out = shown(n) ? outside(n) : null, ink = n.absoluteRenderBounds, box = n.absoluteBoundingBox;
  if (out) r.outside = out;
  if (n.textAutoResize === "NONE" && ink && box && ink.y + ink.height > box.y + box.height + 2) r.spills = short(ink.y + ink.height - box.y - box.height);
}
async function links(n) {
  const to = [];
  for (const x of n.reactions || []) for (const a of x.actions || (x.action ? [x.action] : [])) if (a && a.type === "NODE") to.push(a.destinationId && (await figma.getNodeByIdAsync(a.destinationId)) ? a.destinationId : "gone");
  return to;
}
async function row(n, parent, inInstance) {
  const r = { id: n.id, name: n.name, type: n.type, parent };
  if (has(n, "width")) r.box = where(n);
  if (has(n, "visible") && !n.visible) r.hidden = true;
  if (inInstance) r.inInstance = true;
  if (has(n, "layoutMode")) r.layout = n.layoutMode;
  if (has(n, "layoutPositioning") && n.layoutPositioning === "ABSOLUTE") r.absolute = true;
  if (has(n, "layoutSizingHorizontal") && (n.layoutSizingHorizontal !== "FIXED" || n.layoutSizingVertical !== "FIXED")) r.sizing = [n.layoutSizingHorizontal, n.layoutSizingVertical];
  if (has(n, "constraints") && (n.constraints.horizontal !== "MIN" || n.constraints.vertical !== "MIN")) r.constraints = [n.constraints.horizontal, n.constraints.vertical];
  if (has(n, "clipsContent") && n.clipsContent) r.clips = true;
  if (has(n, "overflowDirection") && n.overflowDirection !== "NONE") r.scrolls = n.overflowDirection;
  if (n.detachedInfo) r.detached = true;
  if (has(n, "minWidth") && (n.minWidth || n.maxWidth)) r.least = [n.minWidth, n.maxWidth];
  if (n.type === "COMPONENT_SET") r.variants = n.children.length;
  if (has(n, "placeholder") && n.placeholder) r.placeholder = true;
  const bound = Object.keys(n.boundVariables || {}), pads = PADS.every(p => bound.includes(p));
  if (bound.length) r.bound = pads ? bound.filter(b => !PADS.includes(b)).concat("padding") : bound;
  for (const key of ["fills", "strokes"]) {
    if (!has(n, key) || !Array.isArray(n[key])) continue;
    const seen = n[key].filter(p => p.visible !== false);
    if (seen.some(p => p.type === "IMAGE")) r.image = true;
    const raw = seen.filter(p => p.type === "SOLID" && !(p.boundVariables && p.boundVariables.color)).map(p => hex(p.color));
    const style = key === "fills" ? n.fillStyleId : n.strokeStyleId;
    if (raw.length && !style) r[key === "fills" ? "rawFill" : "rawStroke"] = raw;
  }
  if (n.type === "TEXT") words(n, r);
  if (n.type === "INSTANCE") {
    const main = await n.getMainComponentAsync();
    r.main = main ? (main.parent && main.parent.type === "COMPONENT_SET" ? main.parent.name : main.name) : null;
    if (main && main.parent && main.parent.type === "COMPONENT_SET") r.variant = main.name;
    if (main && main.remote) r.library = true;
    // A text set as a property is no override; a link or a width is one. Only looks that were changed by hand are told.
    const hand = [...new Set((n.overrides || []).flatMap(o => o.overriddenFields).filter(f => BY_HAND.includes(f)))];
    if (hand.length) r.byHand = hand;
  }
  if (n.type === "COMPONENT_SET" || (n.type === "COMPONENT" && n.parent.type !== "COMPONENT_SET")) {
    r.description = (n.description || "").slice(0, 80);
    r.properties = Object.entries(n.componentPropertyDefinitions).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  }
  const to = await links(n);
  if (to.length) r.links = to;
  return r;
}
// What lies inside an instance belongs to its component. Its texts are kept on the instance, and only layers with a fault or a link get a row.
async function inner(n, holder, out) {
  for (const c of n.children || []) {
    if (!c.visible) continue;
    if (c.type === "TEXT") holder.words.push(c.characters.slice(0, 80));
    const r = await row(c, holder.id, true);
    if (r.missingFont || r.placeholder || r.outside || r.spills || r.links || r.main === null) out.push(r);
    await inner(c, holder, out);
  }
}
const stack = [];
for (const x of [...ROOTS].reverse()) {
  const [id, parent] = Array.isArray(x) ? x : [x, null];
  const n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  stack.push([n, parent]);
}
let page = stack[0][0];
while (page.type !== "PAGE") page = page.parent;
await figma.setCurrentPageAsync(page);
while (stack.length) {
  const [n, parent] = stack.pop();
  const r = await row(n, parent, false), more = [];
  if (n.type === "INSTANCE") { r.words = []; await inner(n, r, more); if (!r.words.length) delete r.words; }
  const b = [r, ...more].reduce((s, x) => s + size(x), 0);
  if (rows.length && used + b > BYTES) { stack.push([n, parent]); break; }
  used += b;
  rows.push(r, ...more);
  if (n.type !== "INSTANCE" && has(n, "children")) for (const c of [...n.children].reverse()) stack.push([c, n.id]);
}
for (const [n, parent] of stack.reverse()) next.push(parent ? [n.id, parent] : n.id);
const answer = { reader: 2, pages: figma.root.children.map(p => ({ id: p.id, name: p.name })), roots: ROOTS, cut: next.length, nodes: rows };
if (next.length) answer.next = next;
return answer;

---

## File: `scripts/figma_score.py`

```python
#!/usr/bin/env python3
"""How ready a Figma file is for others, by what a reading of it shows. Beside figma_qa.py, which finds the single places.

  python figma_score.py reading.json [reading-2.json ...] [--also hand.json] [--meant meant.json] [--weights weights.json] [--json r.json]

hand.json    what a reading cannot show, by somebody who looked: {"system": {"good": 70, "of": 84, "seen": "5 inputs of its own"}, "handover": {"good": 5, "of": 8, "seen": "..."}}
             Areas: files, layout, components, variables, system, content, interaction, handover, upkeep. An area can also be {"skip": "not applicable", "why": "no prototype wanted"}.
meant.json   {"4:15": "badge in the corner"}: layers that depart from the rule on purpose; told, not counted
Each area gets the share of things that are in order, 100 at most. Areas nobody looked at get no points and lower the share that was looked at; below 50 % there is no sum.
Weights: 8, 15, 15, 15, 12, 10, 8, 10, 7 in the order above. Exit code: 0 done, 1 something failed (see figma_qa.py), 2 wrong call or file.
"""
import argparse, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import figma_qa as fq

WEIGHTS = {"files": 8, "layout": 15, "components": 15, "variables": 15, "system": 12, "content": 10, "interaction": 8, "handover": 10, "upkeep": 7}
LEAST = 50


def count(d, meant):
    """{area: [in order, looked at, what]} for the areas a reading shows"""
    nodes = [n for n in d["nodes"] if not n.get("inInstance") and n["type"] != "PAGE"]
    kids = {}
    for n in nodes:
        kids.setdefault(n.get("parent"), []).append(n)
    out = {}
    named = [n for n in nodes if n["type"] in ("FRAME", "COMPONENT", "INSTANCE", "TEXT", "COMPONENT_SET")]
    out["files"] = [sum(not fq.PLAIN.match(n["name"]) for n in named), len(named), "layers with a name of their own"]
    boxes = [n for n in nodes if n["type"] in ("FRAME", "COMPONENT") and len(kids.get(n["id"], [])) > 1 and n["id"] not in meant and any(k["type"] in ("TEXT", "FRAME", "INSTANCE") for k in kids[n["id"]])]
    out["layout"] = [sum(n.get("layout", "NONE") != "NONE" for n in boxes), len(boxes), "frames with automatic layout"]
    parts = [n for n in nodes if n["type"] in ("INSTANCE", "COMPONENT_SET", "COMPONENT") or n.get("detached")]
    parts = [n for n in parts if n["id"] not in meant and not (n["type"] == "COMPONENT" and any(p["id"] == n.get("parent") and p["type"] == "COMPONENT_SET" for p in nodes))]
    fine = lambda n: not n.get("detached") and (n["type"] != "INSTANCE" or n.get("main")) and (n["type"] == "INSTANCE" or bool(n.get("description")))
    out["components"] = [sum(map(fine, parts)), len(parts), "instances with their component, components with a description"]
    coloured = [n for n in nodes if n["id"] not in meant and ("rawFill" in n or "rawStroke" in n or {"fills", "strokes"} & set(n.get("bound", [])))]
    out["variables"] = [sum("rawFill" not in n and "rawStroke" not in n for n in coloured), len(coloured), "coloured layers without a value written by hand"]
    links = [l for n in d["nodes"] for l in n.get("links", [])]
    out["interaction"] = [sum(l != "gone" for l in links), len(links), "links that lead somewhere"]
    texts = [n for n in nodes if n["type"] == "TEXT" and not n.get("hidden") and n["id"] not in meant]
    out["content"] = [sum(not n.get("missingFont") and n.get("resize") != "NONE" for n in texts), len(texts), "texts that can grow and have their font. Long text itself was not tried"]
    return {k: v for k, v in out.items() if v[1]}


def score(d, also=None, meant=None, weights=None):
    weights, also, areas = weights or WEIGHTS, also or {}, {}
    if set(weights) != set(WEIGHTS) or abs(sum(weights.values()) - 100) > 0.01:
        raise ValueError("the weights need the nine areas and add up to 100")
    unknown = set(also) - set(WEIGHTS)
    if unknown:
        raise ValueError("unknown areas: " + ", ".join(sorted(unknown)))
    read = count(d, meant or {})
    for a in WEIGHTS:
        h = also.get(a)
        if h and "skip" in h:
            if h["skip"] != "not applicable" or not h.get("why"):
                raise ValueError("%s: only 'not applicable' with 'why' can be left out" % a)
            areas[a] = {"state": "not applicable", "seen": h["why"]}
        elif h:
            if not h.get("seen") or not isinstance(h.get("of"), (int, float)) or not 0 <= h.get("good", -1) <= h["of"] or not h["of"]:
                raise ValueError("%s needs good, of and seen" % a)
            areas[a] = {"state": "by hand", "good": h["good"], "of": h["of"], "seen": h["seen"]}
        elif a in read:
            areas[a] = {"state": "read", "good": read[a][0], "of": read[a][1], "seen": read[a][2]}
        else:
            areas[a] = {"state": "not looked at"}
    fits = {a: w for a, w in weights.items() if areas[a]["state"] != "not applicable"}
    judged = {a: w for a, w in fits.items() if "of" in areas[a]}
    share = round(100 * sum(judged.values()) / sum(fits.values())) if fits else 0
    points = round(sum(w * 100 * areas[a]["good"] / areas[a]["of"] for a, w in judged.items()) / sum(judged.values())) if share >= LEAST else None
    fails = [f for f in fq.check(d)[0] if f["level"] == "fail" and f["node"] not in (meant or {})]
    return {"points": points, "looked_at": share, "areas": areas, "failed": fails, "meant": meant or {}, "cut": d.get("cut", 0)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("reading", nargs="+")
    for x in ("--also", "--meant", "--weights", "--json"):
        p.add_argument(x)
    o = p.parse_args(argv)
    get = lambda f: json.loads(pathlib.Path(f).read_text(encoding="utf-8")) if f else None
    try:
        r = score(fq.read(*o.reading), get(o.also), get(o.meant), get(o.weights))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    print("Points of what was looked at: %s. Looked at: %d %% of what counts" % ("none, too little was looked at" if r["points"] is None else "%d of 100" % r["points"], r["looked_at"]))
    for a, x in r["areas"].items():
        print("  %-12s %-15s %s" % (a, x["state"], "%d of %d %s" % (x["good"], x["of"], x["seen"]) if "of" in x else x.get("seen", "")))
    print("Failed: %s" % ("; ".join("%s %s" % (f["code"], f["name"] or f["text"]) for f in r["failed"][:8]) or "nothing in this reading"))
    if r["meant"]:
        print("Meant, not counted: " + "; ".join("%s (%s)" % x for x in r["meant"].items()))
    if r["cut"]:
        print("The reading was cut: %d layers are missing" % r["cut"])
    if o.json:
        pathlib.Path(o.json).write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if r["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
