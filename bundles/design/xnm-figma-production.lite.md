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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
