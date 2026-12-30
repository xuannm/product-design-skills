# xnm-figma-production

> Build, change or check a design in Figma as real layers: automatic layout, named layers, editable text, components with properties, variables, styles, prototype links, and proof of what was written. Also find out what the Figma connection here can do, and prepare a hand-over when it cannot write. Use for put this into Figma, build these screens in Figma, change this in our file, is this file editable or ready for developers, what was detached, clean this file up. Also for a document in Figma (strategy, findings, journey map, blueprint) as slides or A4 pages for PDF, and for the UX flows of a feature as boards with real screens (wireflow), one for each use case. Not for deciding the look (use xnm-art-direction), organising a library (use xnm-design-library-structure), checking against a design system (use xnm-design-system-lint), an HTML prototype (use xnm-figma-to-prototype) or only the texts in a frame (use xnm-figma-english-editor).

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
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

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

**A document, not a screen** (strategy, findings, roadmap, journey map, blueprint, spec, notes): it stands on pages of one size, slide or A4, with letters that can be read and a picture before a table. Rules, 17 kinds of pages and the script: `references/document-pages.md`.

**The flows of a feature** (wireflow, screen flow, flow for developers): an overview, then one short board for each use case with real screens, arrows from the control that is used, and its states beside it. Never one long flow. Rules and script: `references/flow-pages.md`.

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
| FGP-10 | A document stands on pages (1920 × 1080 or A4), never in one long frame; nothing is made smaller to fit. Flows stand on one board for each use case |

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

## File: `references/document-pages.md`

# A document in Figma stands on pages

For everything that is read or shown and not built: a strategy, findings, a roadmap, a journey map, a service blueprint, a spec, release notes. Screens of a product are not meant.

A long frame that is scrolled for minutes, with letters of 12, is the usual result when a document is written into Figma without a rule. Nobody can print it, show it or point at "page 4".

## Rules
| Code | Rule |
|---|---|
| PAG-01 | One format through the whole document: **slide** 1920 × 1080 for a meeting, **A4** 1240 × 1754 for reading and printing. Too much for a page: a further page, never a longer frame |
| PAG-02 | Letters at these sizes or larger: title 52, main text 32, dense cells of a table or a map 24, source and page number 20. If it does not fit, words go or the page is divided. Letters are never made smaller |
| PAG-03 | One statement a page, and the title says it as a sentence ("Customers leave because of cooking, not because of price"). About 85 words on a slide, 110 on A4; a map or a blueprint may carry more |
| PAG-04 | A picture before words: chart, map, journey, tree, screen. A table only where single values are looked up; one page in five at most |
| PAG-05 | Every number, comparison and quote has its source at the foot. What is assumed says so on the page |
| PAG-06 | The order leads to a decision: what is asked, why, the choice, what follows. What is not needed for it goes into an appendix |
| PAG-07 | "It exports as PDF" is said after one export was opened, or it is said that this was not tried |

**On a wall** letters are read from far away: New York City's guide to slide decks asks for 24 points when a deck is projected, which is 48 px on a page of 1920. Main text of 32 suits a screen, a call and a PDF. For a hall take the large kinds (statement, bars, line, quote, cards), and show a journey map or blueprint one part at a time.

**The look is the team's.** Colours and font come from its design system or its own slide template. Is there a template with pages: fill that one and keep to these rules. The logo goes once into the component `Page foot`, and onto the cover.

## Which picture
| To show | Kind |
|---|---|
| What is asked for, with two or three numbers | `statement` |
| What is largest, a ranking | `bars` |
| How it goes over time | `line` |
| Where we stand among others | `map` (two axes), `canvas` (what others offer, what we leave out) |
| From today to the target | `targets` |
| Principles, with what each costs | `tradeoffs` |
| What we do and what we leave | `choice` |
| From the goal to the work | `tree` |
| Now, next, later | `roadmap` |
| One person through time: does, feels, touches, goes wrong, chance | `journey` |
| Who does what behind it, where it fails | `blueprint` |
| A voice, a screen, three or four things side by side | `quote`, `picture`, `cards` |
| Values that are looked up | `table` |

Nothing measured: no `bars` and no `line`. A `map` or `canvas` from the team's own judgement says so in its source.

## With the script
Needs a connection that runs code in the file, and a yes for this file.
```
python scripts/pages.py example strategy.json      an invented strategy in 14 pages: change it or read its form
python scripts/pages.py check strategy.json        too long, too full, no picture, no source
python scripts/pages.py build strategy.json --out parts/
```
Run the parts in order in the same file; each is one call. They make a page of their own, named like the document, with real layers, colour variables, text styles, one component for the foot and PDF as export of every frame. A page of that name with something on it is not touched.

What comes back as `over` does not fit: shorten or divide and build again. Then **look at every page**: whether a line cuts a word and whether the statement is right is seen, not computed.

**The file:** `name`, `format` (`slide` or `a4`), `font`, `colors` (`primary`, `tint`, `accent`, `ink`, `soft`, `line`, `good`, `bad`), `words` (the fixed words in the language of the document) and `pages`. Each page has `kind`, `title`, `source` and the fields that the example shows. Lists that are too long are divided evenly. On A4 one or two smaller parts may stand below the first: `"also": [{"kind": "bars", ...}]`.

**Without a connection that writes:** give the pages as text, title and picture of each, or a deck in the form that was asked for. Do not say that something is in Figma.

## A document that is already there
`scripts/figma_document.js` reads the frames of a page in the file and names what is too long, too small, too full or cut off. It changes nothing. Then propose the pages; the old frame stays until somebody says that it may go.

## As PDF
In Figma: menu File, "Export frames to PDF", for all frames of the page. The names begin with 01, 02 …; look at the order of the finished file before it is sent.

**Sources:** letters for a projected deck: NYC Mayor's Office for People with Disabilities, "Accessible Slide Decks" (24 points, one idea a slide, little text). The sizes, the number of words and "one table in five" are our own rules.

---

## File: `references/flow-pages.md`

# The flows of a feature in Figma

For "document the UX flow", "wireflow", "screen flow for the team", "flow for developers". A feature is told use case by use case: a short overview, then one board for each use case. It is never one long line of screens.

## Rules
| Code | Rule |
|---|---|
| FLW-01 | **One use case, one board.** A use case ends with a result the person came for. At most 6 phone screens (4 wide ones) on the main path. A result reached on the way is a use case of its own; steps that several use cases take (signing in, paying) are a shared part, drawn once and linked |
| FLW-02 | **An overview comes first:** one page of 1920 × 1080 with the use cases by phase, their ID, status and size, each linked to its board. At most 12 use cases, 5 phases, 4 in a phase; more is more than one feature |
| FLW-03 | Each board says beside the screens who does it, what starts it, what is needed before and when it is done. Its name is a verb with its object |
| FLW-04 | The main path runs in one row from left to right. Other ways (A1, A2) and errors (E1, E2) stand in **one** row below, under the step they leave. From 4 screens on a branch becomes a use case and is linked |
| FLW-05 | Every branch says where it goes: back to a step, on to another use case, or the end. A use case with a request to a service has at least one error; if nothing can go wrong, it is said why |
| FLW-06 | An arrow begins at **the control that is used**, which is outlined, and carries the action in 6 words or fewer. What the system does alone is dashed and begins at no control. The condition of a branch: 14 words at most |
| FLW-07 | What developers need and no arrow shows (states, limits, what is kept) stands in a table next to the board. On the board itself 5 notes at most |

## What each reader opens
| Reader | Opens | Finds |
|---|---|---|
| Who decides | `00 Overview` | which use cases there are, how far each is, what belongs together |
| Design team | the board of a use case | real screens in order, the control, the branches |
| Developers and testers | the board and `States and rules` beside it | every state with its condition, what it shows, what follows |

Asked for one reader only: make that part, name the others in one line.

## The page
- **One Figma page for each feature,** one section for each use case, named `UC-01 Book a room`. A section can be linked to and marked as ready for development by itself, so a use case can be handed over while others are still a draft. A person sets that mark, not the assistant. For many features: a file for each area of the product.
- **Horizontal** for screens side by side. A diagram of boxes and decisions without screens stays upright: `xnm-interaction-flow-design`.
- **Board:** text column 720 wide, then columns of 390 for phones with 220 between them, 710 with 200 for wide screens. Space for the label of an arrow is planned, not found later. Boards have one height; the width follows the columns.
- **Letters** 32 or larger on a board, 20 or larger on overview and table. Boards are for reading in Figma or on a large print; in a meeting show the overview, then one use case at a time.
- **Colour means one thing:** blue what the person does, dark dashed what the system does, dark solid another way, red dashed what goes wrong. The line and the letter A or E say the same without colour. A key stands on every board.
- **No arrow back across the page.** "Back to step 2" stands under the last screen of the branch.
- **Screens stand once** as components or as the frames of the design; boards show copies. On a wide screen where only a part changes, showing that part beside the whole is enough.

## Several displays or devices at once
A phone and a door display, a till and a card reader, a watch and a phone: give the use case `lanes` (one for each display, one with `"words": true` for sound or voice) and `moments` as columns, at most 4. Read downwards it says what everything shows at the same moment; read across, what changes. Branches are then cards in words: what every display does.

## Making it
1. Read the use cases, or write them first (`xnm-use-case-writer`); a flow without its use cases is asked for in one line, or proposed and marked as a proposal.
2. Take the screens there are. No screens yet: sketches from the parts below, marked as sketches on the board. Nothing invented is shown as the product.
3. Write the file and check it. Every finding is solved in the content, by dividing, never by smaller letters.
```
python scripts/flows.py example flows.json
python scripts/flows.py check flows.json
python scripts/flows.py build flows.json --out parts/
```
4. Run `parts/1.js`, `2.js` … in order with the tool that runs code in the file. They write into a page of their own named after the feature and stop if it has content already. The answer names every board with its ID; `over` lists what does not fit, `missing` the controls that were not found by name. Both must be empty.
5. Look at a picture of every board: does each arrow leave the right control, is any label on a screen, is a branch without a way on? Then follow the links of the overview.

**Arrows are drawn lines.** A design file has no connectors for tools that write by code. If a screen is moved or changed, the arrows do not follow: change the file, build again on a new page, and take the old one out after a yes. In an existing flow page change only what was named.

**Without a connection that writes:** hand over the checked file, the parts and the rules above; say that nothing is in Figma yet.

## The file
`example` writes a full one. In short:

| Field | Holds |
|---|---|
| `name`, `title`, `goal`, `version`, `date`, `remark` | page name, headline and foot of every board. Say in `remark` if it is a proposal or invented |
| `device` | `w`, `h` of the screens. Wider than high: wide columns |
| `words`, `colors`, `font` | other language for the fixed words (`WORDS` in the script), the team's colours, its font |
| `screens` | key: `name` and either `node` (ID of a frame or component in this file) or `ui` (a sketch); `w`, `h`, `zoom`, `dark`, `mid` where they differ |
| `cases` | `id`, `name`, `phase` or `shared`, `status`, `goal`, `actor`, `trigger`, `before`, `result`, `notes`, `leads` |
| `main`, and `screens` of a branch | steps: `screen`, `tap` (**name of the layer** of the control), `does`; `system: true` when nobody taps |
| `branches` | `id`, `kind` (`alt`, `error`), `from` (step), `tap`, `when`, `screens`, `to` (step, use case or `end`), `then` for other words |
| `states` | rows of four: screen, when, what it shows, what follows |
| `lanes`, `moments` | in place of `main`, for several displays; branches then have `shows` in words |

Parts of a sketch (`k`): `bar`, `head`, `text`, `value`, `field`, `button` (`kind`: main, second, off, busy, bad, link), `rows`, `chips`, `pic`, `done`, `note` (`tone`: good, bad), `side`, `push`, `sheet`. In a sketch `tap` is the text of the part.

## Sources
Arrows that start at the hotspot, and showing only the changed part on large screens: [NN/g, Wireflows](https://www.nngroup.com/articles/wireflows/), which also says that they suit screens that change, less a site of many static pages. A main path of 3 to 9 steps, and taking complex parts out into use cases of their own: [A. Cockburn, Writing Effective Use Cases, draft](https://kurzy.kpi.fei.tuke.sk/zsi/resources/CockburnBookDraft.pdf). Working in parts that are each of value: [I. Jacobson and others, Use-Case 2.0](https://queue.acm.org/detail.cfm?id=2912151). Sections and their status: [Figma, sections](https://help.figma.com/hc/en-us/articles/9771500257687-Organize-your-canvas-with-sections) and [Dev Mode statuses](https://help.figma.com/hc/en-us/articles/26781702258583-Dev-Mode-statuses-and-notifications). The other numbers here (columns, letters, words, 6 screens, 12 use cases) are our own judgement.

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

## File: `scripts/example-flows.json`

```json
{"name": "Study rooms", "title": "Study rooms: one short flow for each use case", "goal": "Readers of a library find a free room, keep it, and get in without asking at the desk.", "version": "Version 0.1", "date": "2026-12-30", "remark": "Invented example", "device": {"w": 390, "h": 844},
  "screens": {
  "find": {"name": "Find a room", "ui": [{"k": "head", "t": "Study rooms"}, {"k": "field", "t": "Day", "v": "Thursday 14 January"}, {"k": "chips", "items": ["2 people", "4 people", "8 people"], "on": 1, "off": []}, {"k": "rows", "pic": "pin", "items": [["Room Oak", "Floor 2, screen", "Free"], ["Room Elm", "Floor 3, whiteboard", "Free"]]}]},
  "none": {"name": "No room left", "ui": [{"k": "head", "t": "Study rooms"}, {"k": "chips", "items": ["2 people", "4 people", "8 people"], "on": 2, "off": []}, {"k": "note", "t": "No room for 8 people on this day."}, {"k": "rows", "pic": "pin", "items": [["Friday 15 January", "3 rooms free", "Show"], ["Two rooms side by side", "4 people each", "Show"]]}]},
  "time": {"name": "Choose a time", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "text", "t": "Floor 2, 4 seats, screen"}, {"k": "chips", "items": ["09:00", "10:00", "10:30", "11:00", "13:00"], "on": 2, "off": [0]}, {"k": "push"}, {"k": "button", "t": "Book 10:30"}]},
  "done": {"name": "Room booked", "mid": true, "ui": [{"k": "done"}, {"k": "head", "t": "Room Oak is yours"}, {"k": "text", "t": "Thursday 14 January, 10:30 to 11:30. The door opens 10 minutes before."}, {"k": "button", "t": "See my bookings", "kind": "second"}]},
  "gone": {"name": "Time just taken", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "note", "t": "10:30 was just taken. Nothing is booked yet.", "tone": "bad"}, {"k": "text", "t": "Next free times"}, {"k": "chips", "items": ["11:00", "13:00", "13:30"], "on": 0, "off": []}, {"k": "push"}, {"k": "button", "t": "Book 11:00"}]},
  "unsure": {"name": "No answer yet", "mid": true, "ui": [{"k": "done", "tone": "bad"}, {"k": "head", "t": "We got no answer"}, {"k": "text", "t": "The room may be booked. Look at your bookings before you try again."}, {"k": "button", "t": "Look at my bookings"}]},
  "mine": {"name": "My bookings", "ui": [{"k": "head", "t": "My bookings"}, {"k": "rows", "pic": "pin", "items": [["Room Oak", "14 January, 10:30", "Open"], ["Room Elm", "18 January, 09:00", "Open"]]}]},
  "one": {"name": "One booking", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "push"}, {"k": "button", "t": "Cancel the booking", "kind": "link"}]},
  "sure": {"name": "Cancel it?", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "sheet", "t": "Question", "items": [{"k": "head", "t": "Cancel 10:30?", "size": 22}, {"k": "text", "t": "The time is free for others at once. This cannot be undone."}, {"k": "button", "t": "Cancel it", "kind": "bad"}, {"k": "button", "t": "Keep it", "kind": "second"}]}]},
  "off": {"name": "Cancelled", "ui": [{"k": "head", "t": "My bookings"}, {"k": "note", "t": "Room Oak on 14 January is cancelled.", "tone": "good"}, {"k": "rows", "pic": "pin", "items": [["Room Elm", "18 January, 09:00", "Open"]]}]},
  "stay": {"name": "Not cancelled", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "note", "t": "Not cancelled: no connection. Your booking still holds.", "tone": "bad"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "push"}, {"k": "button", "t": "Try again"}]},
  "sign": {"name": "Sign in", "ui": [{"k": "head", "t": "Sign in"}, {"k": "text", "t": "Your chosen time is kept for 5 minutes."}, {"k": "field", "t": "Email", "v": "lan@example.com"}, {"k": "push"}, {"k": "button", "t": "Send the code"}]},
  "code": {"name": "Enter the code", "ui": [{"k": "bar", "t": "Enter the code", "back": "Back"}, {"k": "field", "t": "Code from the email", "v": "482 913"}, {"k": "button", "t": "Confirm"}]},
  "wrong": {"name": "Wrong code", "ui": [{"k": "bar", "t": "Enter the code", "back": "Back"}, {"k": "field", "t": "Code from the email", "v": "482 918", "err": "This code is not right. 2 tries left."}, {"k": "button", "t": "Confirm"}]},
  "p1": {"name": "Phone, at the door", "h": 480, "ui": [{"k": "head", "t": "Room Oak is ready"}, {"k": "text", "t": "You are at the door, floor 2."}, {"k": "push"}, {"k": "button", "t": "Open the door"}]},
  "p2": {"name": "Phone, opening", "h": 480, "ui": [{"k": "head", "t": "Opening the door"}, {"k": "text", "t": "Asked, no answer yet."}, {"k": "push"}, {"k": "button", "t": "Asking the door", "kind": "busy"}]},
  "p3": {"name": "Phone, open", "h": 480, "ui": [{"k": "done"}, {"k": "head", "t": "The door is open"}, {"k": "text", "t": "The room is yours until 11:30."}]},
  "d1": {"name": "Door, reserved", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "10:30", "u": "reserved"}, {"k": "note", "t": "Open with the phone"}]},
  "d2": {"name": "Door, opening", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "Opening", "u": ""}, {"k": "note", "t": "Please wait"}]},
  "d3": {"name": "Door, in use", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "In use", "u": "until 11:30"}, {"k": "note", "t": "Opened at 10:28", "tone": "good"}]}},
  "cases": [{"id": "UC-01", "name": "Book a room", "phase": "Before", "status": "Draft", "goal": "A fitting room is kept in less than a minute.", "actor": "Reader with a library card", "trigger": "Opens Study rooms, or a link in an invitation", "before": "Nothing: free rooms are shown without signing in", "result": "The service confirmed the booking and it stands in My bookings", "notes": ["Signing in (S-01) is asked at Book only, then it goes on at step 2.", "Two taps on Book make one booking.", "Back from step 2 keeps day and number of people."], "leads": ["UC-02", "UC-03"], "main": [{"screen": "find", "tap": "Room Oak", "does": "chooses a room"}, {"screen": "time", "tap": "Book 10:30", "does": "books the time"}, {"screen": "done"}], "branches": [{"id": "A1", "kind": "alt", "from": 1, "when": "No room is large enough", "screens": [{"screen": "none"}], "to": "1"}, {"id": "E1", "kind": "error", "from": 2, "when": "Someone else took this time", "screens": [{"screen": "gone"}], "to": "2"}, {"id": "E2", "kind": "error", "from": 2, "when": "No answer after Book", "screens": [{"screen": "unsure", "tap": "Look at my bookings", "does": "looks at bookings"}, {"screen": "mine"}], "to": "end"}], "states": [["Find a room", "Still loading", "Day and people can be changed, rows as grey shapes", "Rows appear in place"], ["Find a room", "No connection", "The last list with its time, and Try again", "Same place after loading"], ["Choose a time", "Time in the past", "Struck through, cannot be chosen", "Stays"], ["Choose a time", "Not signed in", "Book is there as usual", "S-01, then back to step 2"], ["Room booked", "Email not sent yet", "The booking, and that the email follows", "My bookings"]]},
  {"id": "UC-02", "name": "Cancel a booking", "phase": "Before", "status": "Draft", "goal": "A room nobody needs is free for others.", "actor": "Reader who booked", "trigger": "Opens a booking in My bookings", "before": "The booking has not begun", "result": "The time is free again and the booking is gone from the list", "notes": ["It cannot be undone, so it is asked once, with the consequence."], "main": [{"screen": "one", "tap": "Cancel the booking", "does": "asks to cancel"}, {"screen": "sure", "tap": "Cancel it", "does": "confirms"}, {"screen": "off"}], "branches": [{"id": "E1", "kind": "error", "from": 2, "when": "No connection", "screens": [{"screen": "stay"}], "to": "2"}]},
  {"id": "UC-03", "name": "Get in at the door", "phase": "On the day", "status": "Draft", "goal": "The door opens, and phone and door display say the same.", "actor": "Reader who booked", "trigger": "Is at the door up to 10 minutes before", "before": "A confirmed booking", "result": "The door is open and its display says In use", "notes": ["The phone says open only after the lock has confirmed it."], "lanes": [{"name": "Phone", "w": 390, "h": 480}, {"name": "Door display", "w": 1280, "h": 720}, {"name": "Sound", "words": true}], "moments": [{"name": "At the door", "event": "The phone knows the booking", "lane": "Phone", "tap": "Open the door", "shows": {"Phone": "p1", "Door display": "d1"}}, {"name": "Opening", "event": "The reader taps Open the door", "shows": {"Phone": "p2", "Door display": "d2"}}, {"name": "Inside", "event": "The lock confirms", "shows": {"Phone": "p3", "Door display": "d3", "Sound": "One short tone from the lock"}}], "branches": [{"id": "A1", "kind": "alt", "when": "Nobody comes for 15 minutes", "shows": "The room is free for others, the phone says so.", "to": "UC-01"}, {"id": "E1", "kind": "error", "when": "The lock does not answer", "shows": "Both displays say it is still closed. The phone shows a code for the keypad.", "to": "1"}]},
  {"id": "S-01", "name": "Sign in with a code", "shared": true, "status": "Draft", "goal": "One way to sign in for every use case that needs an account.", "actor": "Reader who is not signed in", "trigger": "A step needs an account", "result": "Back at the same step, with everything entered", "main": [{"screen": "sign", "tap": "Send the code", "does": "asks for a code"}, {"screen": "code"}], "branches": [{"id": "E1", "kind": "error", "from": 2, "tap": "Confirm", "when": "Wrong code", "screens": [{"screen": "wrong"}], "to": "2"}]}]}
```

---

## File: `scripts/example-pages.json`

```json
{
 "name": "UX strategy: Greenbox",
 "format": "slide",
 "font": "Inter",
 "colors": {
  "primary": "#0F4C3A",
  "tint": "#EAF3EE",
  "accent": "#E2562B",
  "ink": "#14211C",
  "soft": "#56665F",
  "line": "#CFDCD5",
  "good": "#1F7A54",
  "bad": "#B3261E"
 },
 "pages": [
  {
   "kind": "cover",
   "title": "Dinner without thinking about it",
   "sub": "UX strategy for the vegetable box, next 18 months",
   "by": "Greenbox, an invented company",
   "date": "Draft for the decision in June"
  },
  {
   "kind": "statement",
   "title": "What we ask you to decide",
   "text": "Win the third box, not the first order.",
   "numbers": [
    {
     "value": "62%",
     "label": "leave before the third box"
    },
    {
     "value": "9/12",
     "label": "did not know what to cook"
    },
    {
     "value": "3",
     "label": "bets instead of eleven projects"
    }
   ],
   "source": "Invented example. Source: 12 interviews, May; order data, March to May"
  },
  {
   "kind": "bars",
   "title": "People leave because of the cooking, not because of the price",
   "unit": "%",
   "items": [
    {
     "label": "No idea what to cook",
     "value": 41,
     "mark": true
    },
    {
     "label": "Too much left over",
     "value": 27,
     "mark": true
    },
    {
     "label": "Delivery time",
     "value": 14
    },
    {
     "label": "Price",
     "value": 11
    },
    {
     "label": "Other",
     "value": 7
    }
   ],
   "source": "Invented example. Source: 12 interviews, May; order data, March to May"
  },
  {
   "kind": "line",
   "title": "After the third box, customers stay",
   "unit": "%",
   "max": 100,
   "x": [
    "Box 1",
    "Box 2",
    "Box 3",
    "Box 4",
    "Box 5",
    "Box 6",
    "Box 7"
   ],
   "series": [
    {
     "name": "All",
     "values": [
      100,
      58,
      38,
      35,
      33,
      32,
      31
     ]
    },
    {
     "name": "With recipe",
     "values": [
      100,
      79,
      66,
      63,
      61,
      60,
      59
     ],
     "mark": true
    }
   ],
   "source": "Invented example. Source: 12 interviews, May; order data, March to May"
  },
  {
   "kind": "quote",
   "title": "What it sounds like",
   "text": "The box is lovely. Then I stand there at six with a celeriac.",
   "who": "P7, two children, left after box two",
   "source": "Invented example. Source: 12 interviews, May; order data, March to May"
  },
  {
   "kind": "map",
   "title": "Nobody holds the place: fresh from the farm and decided for me",
   "x": [
    "I plan myself",
    "Planned for me"
   ],
   "y": [
    "Any origin",
    "From the farm"
   ],
   "points": [
    {
     "name": "Supermarket",
     "x": 0.15,
     "y": 0.2
    },
    {
     "name": "Meal kit",
     "x": 0.85,
     "y": 0.28
    },
    {
     "name": "Weekly market",
     "x": 0.08,
     "y": 0.85
    },
    {
     "name": "Greenbox",
     "x": 0.72,
     "y": 0.82,
     "us": true,
     "from": [
      0.3,
      0.66
     ]
    }
   ],
   "source": "Invented example. Judgement of the team, not yet tested with customers"
  },
  {
   "kind": "canvas",
   "title": "We give up choice in order to be better at the evening",
   "factors": [
    "Price",
    "Choice",
    "Freshness",
    "Ideas",
    "Little waste",
    "Effort"
   ],
   "series": [
    {
     "name": "Meal kit",
     "values": [
      2,
      3,
      2.5,
      4.5,
      4,
      4
     ]
    },
    {
     "name": "Supermarket",
     "values": [
      4.5,
      5,
      2,
      1,
      2,
      1.5
     ]
    },
    {
     "name": "Greenbox",
     "values": [
      3,
      1.5,
      5,
      4,
      4.5,
      3.5
     ],
     "us": true
    }
   ],
   "source": "Invented example. Judgement of the team, not yet tested with customers"
  },
  {
   "kind": "tradeoffs",
   "title": "Three principles, and what each one costs",
   "items": [
    {
     "left": "Decided for you",
     "right": "Everything adjustable",
     "at": 0.2,
     "why": "One suggestion first. Changing it takes a second step."
    },
    {
     "left": "Fits tonight",
     "right": "Special dishes",
     "at": 0.15,
     "why": "30 minutes at most, even if it looks less grand."
    },
    {
     "left": "New vegetables",
     "right": "Known vegetables",
     "at": 0.68,
     "why": "One surprise in a box, never three."
    }
   ]
  },
  {
   "kind": "tree",
   "title": "Three bets lead to the third box",
   "root": "Twice as many customers reach box three",
   "branches": [
    {
     "label": "Tonight",
     "leaves": [
      "Dish on the day",
      "Uses what is still there"
     ]
    },
    {
     "label": "Right amount",
     "leaves": [
      "Size by household",
      "Pause in one step"
     ]
    },
    {
     "label": "Rescue",
     "leaves": [
      "What spoils first",
      "Soup of the week"
     ]
    }
   ]
  },
  {
   "kind": "journey",
   "title": "The box is a joy at the door and a worry at six",
   "source": "Invented example. Source: 12 interviews, May; order data, March to May",
   "phases": [
    {
     "name": "Order",
     "does": "Compares sizes, takes the middle one",
     "feels": 0.6,
     "touch": [
      "web"
     ],
     "pain": "Which size is right for four?",
     "chance": "Ask for people, not for kilos",
     "basis": "researched"
    },
    {
     "name": "Receive",
     "does": "Unpacks with the children",
     "feels": 1.7,
     "touch": [
      "box",
      "person"
     ],
     "chance": "Name one dish on the lid",
     "basis": "researched"
    },
    {
     "name": "Six o'clock",
     "does": "Looks for a recipe on the phone",
     "feels": -1.6,
     "touch": [
      "phone",
      "clock"
     ],
     "pain": "Every recipe needs something else",
     "chance": "A dish from what is there",
     "basis": "researched"
    },
    {
     "name": "End of week",
     "does": "Throws away what is soft",
     "feels": -1.1,
     "touch": [
      "box"
     ],
     "pain": "Bad conscience",
     "chance": "Say on Thursday what to use first",
     "basis": "researched"
    },
    {
     "name": "Next box",
     "does": "Forgets to pause, then cancels",
     "feels": -0.4,
     "touch": [
      "mail",
      "phone"
     ],
     "pain": "Cancelling is easier than pausing",
     "chance": "Pause in the reminder itself",
     "basis": "assumed"
    }
   ]
  },
  {
   "kind": "blueprint",
   "title": "The dish for tonight fails where stock and recipe do not meet",
   "source": "Invented example. Judgement of the team, not yet tested with customers",
   "steps": [
    {
     "name": "Box is packed",
     "front": "Message: on its way",
     "back": "Packs what the harvest gives",
     "support": "Harvest list"
    },
    {
     "name": "Box arrives",
     "customer": "Takes it in",
     "front": "Driver, lid with a dish",
     "back": "Reports delivered",
     "support": "Route planning"
    },
    {
     "name": "Suggestion",
     "customer": "Opens the app at five",
     "front": "One dish, 30 minutes",
     "back": "Matches content and recipe",
     "support": "Real content of the box",
     "fail": "support"
    },
    {
     "name": "Cooking",
     "customer": "Cooks, says what is left",
     "front": "Steps, large letters",
     "back": "Updates what is left",
     "support": "Recipe library"
    },
    {
     "name": "Next box",
     "customer": "Keeps, changes, pauses",
     "front": "Reminder with a pause",
     "back": "Closes the order",
     "support": "Payment",
     "wait": "back"
    }
   ]
  },
  {
   "kind": "choice",
   "title": "What we do, and what we leave this year",
   "yes": [
    "One dish for tonight",
    "Size by household",
    "Pause in one step"
   ],
   "no": [
    "Points and rewards",
    "Own video channel",
    "Boxes put together freely"
   ]
  },
  {
   "kind": "targets",
   "title": "We know that it works when these three move",
   "items": [
    {
     "label": "Customers who reach box three",
     "from": 38,
     "to": 60,
     "unit": "%"
    },
    {
     "label": "Customers who cook on the day of delivery",
     "from": 22,
     "to": 50,
     "unit": "%"
    },
    {
     "label": "Vegetables thrown away",
     "from": 30,
     "to": 15,
     "unit": "%"
    }
   ],
   "source": "Invented example. Source: 12 interviews, May; order data, March to May"
  },
  {
   "kind": "roadmap",
   "title": "Learn first, then build, then widen",
   "lanes": [
    {
     "name": "Now",
     "items": [
      "Card with a dish in 200 boxes",
      "Pause link in the reminder"
     ]
    },
    {
     "name": "Next",
     "items": [
      "Dish from the real content",
      "Size by household"
     ]
    },
    {
     "name": "Later",
     "items": [
      "What spoils first",
      "Open only if box three rises"
     ]
    }
   ]
  }
 ]
}
```

---

## File: `scripts/figma_document.js`

// Reads a document that is already in a Figma file and says where it is no page: too long, letters too small, too full, cut off. Changes nothing.
// Run it with the tool that runs code in the file. IDS: frames to look at; empty: every frame that lies directly on the page PAGE (empty: the present page).
const PAGE = '', IDS = [];
if (PAGE) await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(PAGE));
const frames = IDS.length ? await Promise.all(IDS.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' || n.type === 'SECTION'), out = [];
for (const f of frames) {
  if (!f || !('findAllWithCriteria' in f)) { out.push({name: String(f && f.name), finding: 'not found or no frame'}); continue; }
  const tall = f.height > f.width, unit = (tall ? 1240 : 1920) / f.width, long = f.height / f.width, say = [];     // letters are compared as if the page were 1920 or 1240 wide
  if (long > 1.6) say.push('PAG-01 ' + Math.round(f.width) + ' x ' + Math.round(f.height) + ': ' + (long / 1.414).toFixed(1) + ' A4 pages in one frame; divide it');
  else if (f.width / f.height > 2.4) say.push('PAG-01 ' + (f.width / f.height / 1.778).toFixed(1) + ' slides side by side in one frame; divide it');
  let words = 0, small = 0, least = null, cut = 0; const box = f.absoluteBoundingBox;
  for (const t of f.findAllWithCriteria({types: ['TEXT']})) {
    if (!t.visible || !t.characters.trim()) continue;
    words += t.characters.trim().split(/\s+/).length;
    for (const g of t.getStyledTextSegments(['fontSize'])) { const s = g.fontSize * unit; if (s < 20) small++; if (!least || s < least.size) least = {size: Math.round(s * 10) / 10, text: g.characters.trim().slice(0, 40), id: t.id}; }
    const b = t.absoluteBoundingBox; if (b && box && (b.x + b.width > box.x + box.width + 2 || b.y + b.height > box.y + box.height + 2 || b.x < box.x - 2 || b.y < box.y - 2)) cut++;
  }
  if (small) say.push('PAG-02 ' + small + ' texts below 20 px (measured on a page ' + (tall ? 1240 : 1920) + ' wide); the smallest: ' + least.size + ' "' + least.text + '" ' + least.id);
  if (words > (tall ? 260 : 170)) say.push('PAG-03 ' + words + ' words on one page');
  if (cut) say.push('PAG-01 ' + cut + ' texts reach over the edge');
  out.push({id: f.id, name: f.name, size: Math.round(f.width) + ' x ' + Math.round(f.height), words, smallest: least && least.size, findings: say});
}
return {pages: out.length, good: out.filter(x => x.findings && !x.findings.length).length, look_at: out.filter(x => !x.findings || x.findings.length)};

---

## File: `scripts/figma_flows.js`

// Builds the flows of a feature in a Figma design file: one board for each use case, screens side by side, arrows from the control that is used, one overview. Real layers, colour variables, text styles, screens as components.
// Made ready by flows.py, which puts the content in place of DECK and the job in place of JOB. Needs a tool that runs code in the file and may write. Writes only into a page of its own.
const D = /*DECK*/null, JOB = /*JOB*/null, W = D.words, G = D.grid;
const HEX = Object.assign({ink: '#16202B', paper: '#FFFFFF', ground: '#F3F5F8', soft: '#55636F', line: '#CBD3DB', action: '#1D4ED8', tint: '#E8EFFD', bad: '#B91C1C', badtint: '#FDECEC', good: '#1F7A54', goodtint: '#E6F4EC', note: '#FFF7E0', dark: '#10161D', darkcard: '#1E2833', darkline: '#6B7A8A', darksoft: '#B4C0CC', ui: '#0F5C4D', uitint: '#E3F1EE', onui: '#FFFFFF', darkui: '#7FD6C2'}, D.colors || {});
const FAM = D.font || 'Inter', have = (await figma.listAvailableFontsAsync()).filter(f => f.fontName.family === FAM).map(f => f.fontName.style);
const pick = (...s) => s.find(x => have.includes(x)), R = pick('Regular', 'Book', 'Roman'), B = pick('Semi Bold', 'SemiBold', 'Bold', 'Medium');
if (!R || !B) throw new Error('The font ' + FAM + ' is not here in regular and bold. Name another in "font".');
await figma.loadFontAsync({family: FAM, style: R}); await figma.loadFontAsync({family: FAM, style: B});
const ROLE = {title: [72, 1], lead: [44, 0], name: [36, 1], body: [36, 0], strong: [36, 1], label: [32, 0], mark: [32, 1], ptitle: [52, 1], phead: [28, 1], pbody: [24, 0], pstrong: [24, 1], pnote: [20, 0]};
let page = figma.root.children.find(p => p.name === D.name);
if (JOB.first) { if (page) { await figma.setCurrentPageAsync(page); if (page.children.length) throw new Error('A page "' + D.name + '" with content is there already. Take another name, nothing was changed.'); } else { page = figma.createPage(); page.name = D.name; } }
if (!page) throw new Error('Run the first part first.');
await figma.setCurrentPageAsync(page);
const cols = await figma.variables.getLocalVariableCollectionsAsync(); let col = cols.find(c => c.name === 'Flows: ' + D.name); const V = {};
if (!col) { col = figma.variables.createVariableCollection('Flows: ' + D.name); for (const k in HEX) { const v = figma.variables.createVariable(k, col, 'COLOR'); v.scopes = ['ALL_FILLS', 'STROKE_COLOR']; v.setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); V[k] = v; } }
else for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
const C = k => figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[k])}, 'color', V[k]);
const styles = await figma.getLocalTextStylesAsync(), ST = {}, late = [], over = [], missing = [];
for (const k in ROLE) { const n = 'Flows ' + D.name + '/' + k; let s = styles.find(x => x.name === n); if (!s) { s = figma.createTextStyle(); s.name = n; s.fontName = {family: FAM, style: ROLE[k][1] ? B : R}; s.fontSize = ROLE[k][0]; s.lineHeight = {unit: 'PERCENT', value: ROLE[k][0] > 40 ? 115 : 130}; } ST[k] = s; }
// helpers: T text of the board, U text inside a drawn screen, A automatic layout
const put = (n, p, x, y) => { p.appendChild(n); if (x !== undefined) { n.x = x; n.y = y; } return n; };
function fit(t, p, o) { if (o.w) { t.textAutoResize = 'HEIGHT'; t.resize(o.w, t.height); } else if (p.layoutMode && p.layoutMode !== 'NONE' && !o.hug) { t.textAutoResize = 'HEIGHT'; t.layoutSizingHorizontal = 'FILL'; } if (o.a) t.textAlignHorizontal = o.a; return t; }
function T(p, s, role, o = {}) { const t = figma.createText(); t.fontName = ST[role].fontName; t.fontSize = ST[role].fontSize; t.lineHeight = ST[role].lineHeight; t.characters = String(s); t.fills = [C(o.c || 'ink')]; t.name = o.n || String(s).slice(0, 40); put(t, p, o.x, o.y); late.push([t, ST[role].id]); return fit(t, p, o); }
function U(p, s, size, bold, c, o = {}) { const t = figma.createText(); t.fontName = {family: FAM, style: bold ? B : R}; t.fontSize = size; t.lineHeight = {unit: 'PERCENT', value: size > 30 ? 112 : 135}; t.characters = String(s); t.fills = [C(c)]; t.name = o.n || String(s).slice(0, 40); put(t, p); return fit(t, p, o); }
function A(p, dir, o = {}) { const f = figma.createAutoLayout(dir === 'H' ? 'HORIZONTAL' : 'VERTICAL'); f.name = o.n || 'Group'; f.itemSpacing = o.g ?? 16; const q = o.p ?? 0; f.paddingLeft = f.paddingRight = o.px ?? q; f.paddingTop = f.paddingBottom = o.py ?? q; f.fills = o.f ? [C(o.f)] : []; if (o.s) { f.strokes = [C(o.s)]; f.strokeWeight = o.sw || 2; if (o.d) f.dashPattern = [10, 8]; } f.cornerRadius = o.r || 0;
  put(f, p, o.x, o.y); if (o.w) { f.resize(o.w, Math.max(f.height, 1)); f.layoutSizingHorizontal = 'FIXED'; f.layoutSizingVertical = 'HUG'; } if (o.h) { f.resize(f.width, o.h); f.layoutSizingVertical = 'FIXED'; }
  if (o.grow) f.layoutSizingHorizontal = 'FILL'; if (o.tall) f.layoutSizingVertical = 'FILL'; if (o.mid) f.counterAxisAlignItems = 'CENTER'; if (o.main) f.primaryAxisAlignItems = o.main; return f; }
function svg(p, body, w, h, c, n, x, y, sw = 4) { const f = figma.createNodeFromSvg('<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '" fill="none" stroke="#000" stroke-width="' + sw + '" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>'); f.name = n; f.fills = []; f.clipsContent = false;
  for (const v of f.findAll(q => 'strokes' in q && q.type !== 'FRAME' && q.type !== 'GROUP')) { if (v.strokes.length) v.strokes = [C(c)]; if (Array.isArray(v.fills) && v.fills.length) v.fills = [C(c)]; } return put(f, p, x, y); }
// an arrow through points, with rounded corners and a solid head; o.dot: it begins with a dot on the control
function Arrow(p, pts, c, n, o = {}) { const pad = 24, x0 = Math.min(...pts.map(q => q[0])) - pad, y0 = Math.min(...pts.map(q => q[1])) - pad, w = Math.max(...pts.map(q => q[0])) - x0 + pad, h = Math.max(...pts.map(q => q[1])) - y0 + pad, P = pts.map(q => [q[0] - x0, q[1] - y0]);
  const e = P[P.length - 1], b = P[P.length - 2], L = Math.hypot(e[0] - b[0], e[1] - b[1]) || 1, ux = (e[0] - b[0]) / L, uy = (e[1] - b[1]) / L; let d = 'M' + P[0].join(' ');
  for (let i = 1; i < P.length - 1; i++) { const a = P[i - 1], m = P[i], z = P[i + 1], l1 = Math.hypot(m[0] - a[0], m[1] - a[1]) || 1, l2 = Math.hypot(z[0] - m[0], z[1] - m[1]) || 1, r = Math.min(18, l1 / 2, l2 / 2); d += 'L' + (m[0] - (m[0] - a[0]) / l1 * r) + ' ' + (m[1] - (m[1] - a[1]) / l1 * r) + 'Q' + m.join(' ') + ' ' + (m[0] + (z[0] - m[0]) / l2 * r) + ' ' + (m[1] + (z[1] - m[1]) / l2 * r); }
  d += 'L' + (e[0] - ux * 16) + ' ' + (e[1] - uy * 16);
  const head = 'M' + e.join(' ') + 'L' + (e[0] - ux * 22 - uy * 12) + ' ' + (e[1] - uy * 22 + ux * 12) + 'L' + (e[0] - ux * 22 + uy * 12) + ' ' + (e[1] - uy * 22 - ux * 12) + 'Z';
  return svg(p, '<path d="' + d + '"' + (o.dash ? ' stroke-dasharray="14 12"' : '') + '/><path d="' + head + '" fill="#000"/>' + (o.dot ? '<circle cx="' + P[0][0] + '" cy="' + P[0][1] + '" r="7" fill="#000"/>' : ''), w, h, c, n, x0, y0); }
// a drawn screen: parts below each other. The words of a part are the name of its layer, so an arrow can begin there.
const ICON = {back: '<path d="M15 5l-7 7 7 7"/>', next: '<path d="M9 5l7 7-7 7"/>', yes: '<path d="M4 13l5 5L20 6"/>', stop: '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.2"/>', pin: '<path d="M12 21c7-8 7-11 7-12a7 7 0 0 0-14 0c0 1 0 4 7 12z"/><circle cx="12" cy="9" r="2.5"/>', left: '<path d="M20 20v-7a4 4 0 0 0-4-4H5M10 4L5 9l5 5"/>', bolt: '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>', wait: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>'};
const icon = (p, k, s, c) => { const f = svg(p, ICON[k] || ICON.next, 24, 24, c, 'Icon ' + k, undefined, undefined, 2); if (s !== 24) f.rescale(s / 24); return f; };
function parts(f, list, dark) { const K = dark ? {t: 'paper', s: 'darksoft', l: 'darkline', c: 'darkcard', u: 'darkui', on: 'dark', ut: 'darkcard'} : {t: 'ink', s: 'soft', l: 'line', c: 'ground', u: 'ui', on: 'onui', ut: 'uitint'};
  for (const p of list) { const k = p.k;
    if (k === 'bar') { const r = A(f, 'H', {n: 'Top bar', g: 12, mid: 1, grow: 1}); if (p.back) { const b = A(r, 'H', {n: p.back}); icon(b, 'back', 24, K.t); } U(r, p.t, 20, 1, K.t); if (p.right) U(r, p.right, 15, 1, K.u, {hug: 1}); }
    else if (k === 'head') U(f, p.t, p.size || 28, 1, K.t);
    else if (k === 'text') U(f, p.t, 16, 0, K.s);
    else if (k === 'value') { const r = A(f, 'H', {n: p.t, g: 10, grow: 1, main: p.a === 'CENTER' ? 'CENTER' : 'MIN'}); r.counterAxisAlignItems = 'BASELINE'; U(r, p.t, p.size || 64, 1, K.t, {hug: 1}); if (p.u) U(r, p.u, 24, 0, K.s, {hug: 1}); }
    else if (k === 'field') { const g = A(f, 'V', {n: p.t, g: 6, grow: 1}); U(g, p.t, 14, 1, K.t); const b = A(g, 'H', {n: 'Entry', px: 16, py: 13, r: 12, s: p.err ? 'bad' : K.l, sw: p.err ? 2 : 1, grow: 1}); U(b, p.v || ' ', 16, 0, p.v ? K.t : K.s); if (p.err) U(g, p.err, 14, 1, 'bad'); }
    else if (k === 'button') { const kind = p.kind || 'main', b = A(f, 'H', {n: p.t, px: 20, py: 15, r: 14, g: 10, main: 'CENTER', mid: 1, grow: 1, f: kind === 'main' || kind === 'busy' ? K.u : kind === 'off' ? K.c : kind === 'bad' ? 'bad' : null, s: kind === 'second' ? K.u : null, sw: 1.5}); if (kind === 'busy') icon(b, 'wait', 20, K.on); U(b, p.t, 17, 1, kind === 'second' || kind === 'link' ? K.u : kind === 'off' ? K.s : kind === 'bad' ? 'paper' : K.on, {hug: 1}); }
    else if (k === 'rows') for (const x of p.items) { const r = A(f, 'H', {n: x[0], g: 14, p: 14, r: 14, mid: 1, grow: 1, s: K.l, sw: 1, f: dark ? K.c : 'paper'}); if (p.pic) { const q = A(r, 'H', {n: 'Picture', w: 52, h: 52, r: 10, f: K.ut, main: 'CENTER', mid: 1}); icon(q, p.pic, 24, K.u); } const v = A(r, 'V', {n: 'Words', g: 2, grow: 1}); U(v, x[0], 17, 1, K.t); if (x[1]) U(v, x[1], 14, 0, K.s); if (x[2]) U(r, x[2], 15, 1, K.u, {hug: 1}); }
    else if (k === 'chips') { const r = A(f, 'H', {n: 'Choices', g: 10, grow: 1}); r.layoutWrap = 'WRAP'; r.counterAxisSpacing = 10; p.items.forEach((x, i) => { const on = p.on === i, off = (p.off || []).includes(i), b = A(r, 'H', {n: x, px: 16, py: 10, r: 12, f: on ? K.u : off ? K.c : null, s: on || off ? null : K.l, sw: 1}); const t = U(b, x, 15, 1, on ? K.on : off ? K.s : K.t, {hug: 1}); if (off) t.textDecoration = 'STRIKETHROUGH'; }); }
    else if (k === 'pic') { const q = A(f, 'H', {n: p.t || 'Picture', h: p.h || 160, r: 16, f: K.ut, main: 'CENTER', mid: 1, grow: 1}); icon(q, p.icon || 'pin', 48, K.u); }
    else if (k === 'done') { const q = A(f, 'H', {n: 'Sign', w: 72, h: 72, r: 36, f: p.tone === 'bad' ? 'badtint' : 'goodtint', main: 'CENTER', mid: 1}); icon(q, p.tone === 'bad' ? 'stop' : 'yes', 40, p.tone === 'bad' ? 'bad' : 'good'); }
    else if (k === 'note') { const c = {bad: ['badtint', 'bad', 'stop'], good: ['goodtint', 'good', 'yes']}[p.tone] || [dark ? 'darkcard' : 'note', dark ? 'paper' : 'ink', 'wait']; const r = A(f, 'H', {n: p.t.slice(0, 40), g: 10, p: 14, r: 14, f: c[0], grow: 1}); icon(r, c[2], 22, c[1]); U(r, p.t, 15, 1, c[1]); }
    else if (k === 'side') { const r = A(f, 'H', {n: 'Side by side', g: p.g || 32, grow: 1, tall: p.tall}); p.items.forEach(x => { const v = A(r, 'V', {n: 'Part', g: 14, grow: 1}); parts(v, x, dark); }); }
    else if (k === 'push') { const s = A(f, 'V', {n: 'Room'}); s.layoutSizingHorizontal = 'FILL'; s.layoutSizingVertical = 'FILL'; }
    else if (k === 'sheet') { const v = figma.createRectangle(); v.name = 'Dimmed'; f.appendChild(v); v.layoutPositioning = 'ABSOLUTE'; v.resize(f.width, f.height); v.x = v.y = 0; v.fills = [C('ink')]; v.opacity = .5; const b = A(f, 'V', {n: p.t || 'Sheet', g: 14, p: 24, f: dark ? 'darkcard' : 'paper'}); b.layoutPositioning = 'ABSOLUTE'; b.resize(f.width, 100); b.layoutSizingHorizontal = 'FIXED'; b.layoutSizingVertical = 'HUG'; b.topLeftRadius = b.topRightRadius = 24; parts(b, p.items, dark); b.x = 0; b.y = f.height - b.height; b.constraints = {horizontal: 'STRETCH', vertical: 'MAX'}; }
  } }
const made = [], section = (n, x, y) => { const s = figma.createSection(); s.name = n; page.appendChild(s); s.x = x; s.y = y; return s; };
const board = (p, n, w, h, x, y) => { const f = figma.createFrame(); f.name = n; f.resize(w, h); f.fills = [C('ground')]; put(f, p, x, y); f.exportSettings = [{format: 'PDF'}]; made.push([n, f.id]); return f; };
const pill = (p, s, f, c, o = {}) => { const b = A(p, 'H', Object.assign({n: s, px: 20, py: 8, r: 40, f, mid: 1, g: 10}, o)); if (o.icon) icon(b, o.icon, o.is || 28, c); T(b, s, o.role || 'mark', {c, hug: 1}); return b; };
const link = (b, id) => { for (const t of b.findAll(q => q.type === 'TEXT')) t.hyperlink = {type: 'NODE', value: id}; };
const source = {}; const known = () => { for (const c of page.findAllWithCriteria({types: ['COMPONENT']})) if (c.name.startsWith('Screen ')) source[c.name.slice(7).split(' · ')[0]] = c; };
async function screen(p, key, x, y, w) { const s = D.screens[key]; let n; if (s.node) { const q = await figma.getNodeByIdAsync(s.node); if (!q) throw new Error('No layer ' + s.node + ' for the screen "' + key + '"'); n = q.type === 'COMPONENT' ? q.createInstance() : q.clone(); } else n = source[key].createInstance(); put(n, p); n.rescale(w / n.width); n.x = x; n.y = y; n.name = 'Screen: ' + s.name; return n; }
function spot(b, s, name, where) { const q = s.findAll(z => z.name === name && z.visible); if (!q.length) { missing.push(where + ': no layer "' + name + '" in ' + s.name); return null; } const r = q[0].absoluteBoundingBox, o = b.absoluteBoundingBox; return {x: r.x - o.x, y: r.y - o.y, w: r.width, h: r.height}; }
const ring = (b, r, c, n) => { const q = figma.createRectangle(); q.resize(r.w + 12, r.h + 12); q.fills = []; q.strokes = [C(c)]; q.strokeWeight = 4; q.cornerRadius = 14; q.name = n; return put(q, b, r.x - 6, r.y - 6); };
// the screens, once each, as components
if (JOB.screens) { let s = page.children.find(n => n.type === 'SECTION' && n.name === W.screens); const i0 = JOB.screens[0]; if (!s) s = section(W.screens, 7400, 0); const names = Object.keys(D.screens).filter(k => !D.screens[k].node); let x = 120, y = 120, tall = 0;
  names.forEach((k, i) => { const q = D.screens[k], w = q.w || D.device.w, h = q.h || D.device.h; if (x + w > 4120 && x > 120) { x = 120; y += tall + 120; tall = 0; }
    if (i >= i0 && i < JOB.screens[1]) { const z = q.zoom || 1, c = figma.createComponent(); c.name = 'Screen ' + k + ' · ' + q.name; c.layoutMode = 'VERTICAL'; c.resize(w / z, h / z); c.primaryAxisSizingMode = c.counterAxisSizingMode = 'FIXED'; c.itemSpacing = q.gap ?? 16; c.paddingLeft = c.paddingRight = w > h ? 48 : 24; c.paddingTop = w > h ? 36 : 56; c.paddingBottom = w > h ? 36 : 32; c.cornerRadius = w > h ? 20 : 36; c.clipsContent = true; c.fills = [C(q.dark ? 'dark' : 'paper')]; c.strokes = [C(q.dark ? 'darkline' : 'line')]; c.strokeWeight = 2; if (q.mid) c.primaryAxisAlignItems = 'CENTER'; put(c, s, x, y); parts(c, q.ui, q.dark);
      const low = Math.max(0, ...c.children.filter(v => v.layoutPositioning !== 'ABSOLUTE').map(v => v.y + v.height)) * z; if (low > h - 8) over.push('screen ' + k + ': its content is ' + Math.round(low - h + 8) + ' px too high'); for (const t of c.findAll(v => v.type === 'TEXT')) { const m = t.absoluteBoundingBox, o = t.parent.absoluteBoundingBox; if (m.x + m.width > o.x + o.width + 2) over.push('screen ' + k + ': "' + t.characters.slice(0, 40) + '" is cut at the right'); } if (z !== 1) c.rescale(z); made.push([c.name, c.id]); }
    x += w + 80; tall = Math.max(tall, h); });
  s.resizeWithoutConstraints(4240, y + tall + 120); }
known();
// each use case: its board and its table of states
for (const [id, top0] of JOB.uses || []) { const u = D.cases.find(c => c.id === id), S = section(u.id + ' ' + u.name, 0, top0), lanes = u.lanes, H = u.height, b = board(S, u.id + ' ' + W.flow, u.width, H, 120, 120), X = 920;
  const side = A(b, 'V', {n: W.about, x: 120, y: 120, w: 720, g: 36}); const top = A(side, 'H', {n: 'ID', g: 16, mid: 1}); pill(top, u.id, 'ink', 'paper'); pill(top, u.status, 'paper', 'ink', {s: 'line'}); T(side, u.name, 'title'); T(side, u.goal, 'lead', {c: 'soft'});
  const facts = A(side, 'V', {n: W.facts, g: 28, p: 36, r: 24, f: 'paper', grow: 1}); for (const k of ['actor', 'trigger', 'before', 'result']) if (u[k]) { const g = A(facts, 'V', {n: W[k], g: 4, grow: 1}); T(g, W[k], 'mark', {c: 'soft'}); T(g, u[k], 'body'); }
  if (u.notes) { const g = A(side, 'V', {n: W.notes, g: 20, p: 36, r: 24, f: 'note', grow: 1}); T(g, W.notes, 'mark'); u.notes.forEach((x, i) => { const r = A(g, 'H', {n: 'Note ' + (i + 1), g: 16, grow: 1}); T(r, (i + 1) + '.', 'label', {hug: 1}); T(r, x, 'label'); }); }
  const key = A(b, 'V', {n: W.key, g: 14, x: 120, y: 0, w: 720}); const kr = (c, t, dash) => { const r = A(key, 'H', {n: t, g: 20, mid: 1, grow: 1}), h = figma.createFrame(); h.resize(96, 48); h.fills = []; h.name = 'Sample'; r.appendChild(h); Arrow(h, [[8, 24], [90, 24]], c, 'Arrow', {dash, dot: c === 'action'}); T(r, t, 'label', {c: 'soft'}); }; kr('action', W.k_action); if (u.uses.system) kr('ink', W.k_system, 1); if (u.uses.alt && !lanes) kr('ink', W.k_alt); if (u.uses.error && !lanes) kr('bad', W.k_error, 1); T(key, D.stamp, 'label', {c: 'soft'}); key.y = H - 100 - key.height; if (side.y + side.height > key.y - 40) over.push(u.id + ': the text on the left is ' + Math.round(side.y + side.height + 40 - key.y) + ' px too high');
  const badge = (p, s, c, x, y) => pill(p, s, c, 'paper', {x, y, px: 18, py: 6});
  if (!lanes) { const cw = G.cw, pitch = cw + G.gap, sh = G.sh, at = c => X + c * pitch, y1 = 208, y2 = y1 + sh + 308, seen = {};
    const cap = async (k, c, y, tag, color) => { const h = A(b, 'H', {n: 'Caption ' + tag, g: 14, mid: 1, x: at(c), y: y - 80, w: cw + 60}); pill(h, tag, color, 'paper', {px: 18, py: 6}); T(h, D.screens[k].name, 'name'); if (h.height > 74) { h.y = y - 14 - h.height; } return screen(b, k, at(c), y, cw); };
    const step = (s, m, c, y, color, dash, n) => { let sy = y + sh / 2, sx = at(c) + cw + 6, r = null, from = null; if (m.tap) { r = spot(b, s, m.tap, u.id + ' ' + n); if (r) { ring(b, r, color, 'Used: ' + m.tap); sy = r.y + r.h / 2; sx = r.x + r.w + 6; if (sx < at(c) + cw - 70) { sy = r.y + r.h + 20; from = [r.x + r.w / 2, r.y + r.h + 6]; } } } const sys = !m.tap; Arrow(b, from ? [from, [from[0], sy], [at(c + 1) - 8, sy]] : [[sx, sy], [at(c + 1) - 8, sy]], sys ? 'ink' : color, 'Arrow ' + n, {dash: sys || dash, dot: !sys}); const t = T(b, m.does, 'label', {x: at(c) + cw + 16, y: 0, w: G.gap - 34, c: sys ? 'ink' : color}); t.y = sy - 18 - t.height; if (t.y < y) t.y = sy + 18; };
    for (let i = 0; i < u.main.length; i++) { const m = u.main[i]; seen[i] = await cap(m.screen, i, y1, String(i + 1), 'action'); if (i < u.main.length - 1) step(seen[i], m, i, y1, 'action', 0, (i + 1) + ' to ' + (i + 2)); }
    for (const e of u.branches) { const err = e.kind === 'error', color = err ? 'bad' : 'ink', o = seen[e.from - 1], ox = at(e.from - 1) + 40 + e.k * 40, tx = at(e.col) + 40, y0 = y1 + sh, ty = y0 + 26 + e.track * 22; if (e.tap) { const r = spot(b, o, e.tap, u.id + ' ' + e.id); if (r) { ring(b, r, color, 'Used: ' + e.tap); const g = badge(b, e.id, color, 0, 0); g.x = r.x + r.w + 2; g.y = r.y + r.h / 2 - g.height / 2; } }
      Arrow(b, Math.abs(ox - tx) < 1 ? [[ox, y0 + 4], [ox, y2 - 96]] : [[ox, y0 + 4], [ox, ty], [tx, ty], [tx, y2 - 96]], color, 'Branch ' + e.id, {dash: err}); T(b, e.when, 'label', {c: color, x: tx + 22, y: y0 + 84, w: cw + G.gap - 80});
      for (let i = 0; i < e.screens.length; i++) { const m = e.screens[i], s = await cap(m.screen, e.col + i, y2, e.id + (e.screens.length > 1 ? '.' + (i + 1) : ''), color); if (i < e.screens.length - 1) step(s, m, e.col + i, y2, color, err, e.id + '.' + (i + 1)); }
      const t = A(b, 'H', {n: 'Then: ' + e.then, px: 20, py: 10, r: 14, g: 12, mid: 1, f: 'paper', s: color, x: at(e.col + e.screens.length - 1), y: y2 + sh + 22, w: cw}); icon(t, e.to === 'end' ? 'yes' : +e.to <= e.from ? 'left' : 'next', 28, color); T(t, e.then, 'mark', {c: color}); if (y2 + sh + 22 + t.height > H - 20) over.push(u.id + ' ' + e.id + ': the line under the screen is too long'); } }
  else { const n = u.moments.length, gap = 120, cw = (3440 - gap * (n - 1)) / n, at = i => X + i * (cw + gap); let y = 120, tall = 0; const heads = u.moments.map((m, i) => { const h = A(b, 'V', {n: 'Moment ' + (i + 1), g: 10, x: at(i), y, w: cw}); const r = A(h, 'H', {n: 'Number', g: 14, mid: 1, grow: 1}); pill(r, String(i + 1), 'action', 'paper', {px: 18, py: 6}); T(r, m.name, 'name'); T(h, m.event, 'label', {c: 'soft'}); tall = Math.max(tall, h.height); return h; }); y += tall + 40; const got = {};
    for (const l of lanes) { const h = l.words ? 0 : Math.min(l.h * cw / l.w, 640), lw = l.words ? cw : l.w * h / l.h; T(b, l.name, 'mark', {x: X, y, w: 3440, c: 'soft'}); y += 58; let low = h; for (let i = 0; i < n; i++) { const v = (u.moments[i].shows || {})[l.name]; if (l.words || !v || !D.screens[v]) { const f = A(b, 'V', {n: l.name + ' ' + (i + 1), p: 28, r: 20, main: 'CENTER', s: 'line', d: !l.words, f: l.words ? 'paper' : null, x: at(i), y, w: lw}); T(f, v || (l.words ? '–' : W.nothing), 'label', {c: v ? 'ink' : 'soft'}); if (h) { f.resize(lw, h); f.layoutSizingVertical = 'FIXED'; } low = Math.max(low, f.height); } else got[l.name + i] = await screen(b, v, at(i), y, lw); } y += low + 56; }
    for (let i = 0; i < n - 1; i++) { const m = u.moments[i]; const hy = heads[i].y + 26; if (m.tap && got[m.lane + i]) { const r = spot(b, got[m.lane + i], m.tap, u.id + ' ' + (i + 1)); if (r) { ring(b, r, 'action', 'Used: ' + m.tap); const ex = at(i + 1) - 8, ry = r.y + r.h / 2, under = r.y + r.h + 6, right = got[m.lane + i].x + got[m.lane + i].width; if (r.x + r.w > right - 160) Arrow(b, [[r.x + r.w + 6, ry], [ex, ry]], 'action', 'Arrow ' + (i + 1) + ' to ' + (i + 2), {dot: 1}); else { const low = got[m.lane + i].y + got[m.lane + i].height + 24, mid = right + 50; Arrow(b, [[r.x + r.w / 2, under], [r.x + r.w / 2, low], [mid, low], [mid, ry], [ex, ry]], 'action', 'Arrow ' + (i + 1) + ' to ' + (i + 2), {dot: 1}); } } } else Arrow(b, [[at(i) + cw * .75, hy], [at(i + 1) - 16, hy]], 'ink', 'Arrow ' + (i + 1) + ' to ' + (i + 2), {dash: 1}); }
    if (u.branches.length) { T(b, W.else, 'mark', {x: X, y, c: 'soft'}); y += 58; tall = 0; const w = (3440 - 40 * (u.branches.length - 1)) / u.branches.length; u.branches.forEach((e, i) => { const f = A(b, 'V', {n: e.id, g: 12, p: 28, r: 20, f: 'paper', s: e.kind === 'error' ? 'bad' : 'line', d: e.kind === 'error', x: X + i * (w + 40), y, w}); const r = A(f, 'H', {n: 'Head', g: 14, mid: 1, grow: 1}); pill(r, e.id, e.kind === 'error' ? 'bad' : 'ink', 'paper', {px: 18, py: 6}); T(r, e.when, 'strong'); T(f, e.shows, 'label'); T(f, e.then, 'mark', {c: e.kind === 'error' ? 'bad' : 'ink', n: 'Then: ' + e.then}); tall = Math.max(tall, f.height); }); y += tall; }
    if (y > H - 60) over.push(u.id + ': the rows are ' + Math.round(y - H + 60) + ' px too high'); }
  let right = u.width + 240; if (u.states) { u.states.forEach((rows, i) => { const f = board(S, u.id + ' ' + W.states + (u.states.length > 1 ? ' ' + (i + 1) : ''), 1920, 1080, right, 120 + i * 1200); f.fills = [C('paper')]; T(f, u.id + ' ' + W.states, 'ptitle', {x: 72, y: 64, w: 1776}); const t = A(f, 'V', {n: 'Table', g: 0, x: 72, y: 168, w: 1776}); const ws = [300, 440, 560, 0]; [W.head].concat(rows).forEach((r, j) => { const q = A(t, 'H', {n: j ? r[0] + ' ' + j : 'Head', g: 32, py: j ? 18 : 12, grow: 1}); if (j) { q.strokes = [C('line')]; q.strokeTopWeight = 2; q.strokeBottomWeight = q.strokeLeftWeight = q.strokeRightWeight = 0; } r.forEach((c, z) => T(q, c, j && z ? 'pbody' : 'pstrong', ws[z] ? {w: ws[z], c: j ? 'ink' : 'soft'} : {c: j ? 'ink' : 'soft'})); }); T(f, D.stamp, 'pnote', {c: 'soft', x: 72, y: 1020}); if (t.y + t.height > 1000) over.push(u.id + ' ' + W.states + ': the table is too high'); }); right += 1920 + 120; }
  S.resizeWithoutConstraints(right, Math.max(H + 240, u.states ? u.states.length * 1200 + 120 : 0)); }
// the overview comes last, because it leads to every board
if (JOB.overview) { const S = section('00 ' + W.overview, 0, 0), f = board(S, '00 ' + W.overview, 1920, 1080, 120, 120); f.fills = [C('paper')]; const all = {}; for (const s of page.children) if (s.type === 'SECTION') for (const c of D.cases) if (s.name === c.id + ' ' + c.name) all[c.id] = s.children.find(z => z.type === 'FRAME').id;
  T(f, D.title || D.name, 'ptitle', {x: 72, y: 60, w: 1776}); const g0 = T(f, D.goal, 'pbody', {x: 72, y: 128, w: 1500, c: 'soft'});
  const n = D.phases.length, g = 24, w = (1776 - g * (n - 1)) / n, y = g0.y + g0.height + 32; let low = 0; const card = (p, c, o) => { const k = A(p, 'V', Object.assign({n: c.id + ' ' + c.name, g: 10, p: 20, r: 16, f: 'paper', s: 'line'}, o)); const h = A(k, 'H', {n: 'Head', g: 10, mid: 1, grow: 1}); pill(h, c.id, c.shared ? 'soft' : 'action', 'paper', {role: 'pnote', px: 12, py: 4}); T(h, c.status, 'pnote', {c: 'soft'}); T(k, c.name, 'phead'); T(k, c.count, 'pnote', {c: 'soft'}); if (c.next) T(k, c.next, 'pnote'); if (all[c.id]) link(k, all[c.id]); return k; };
  D.phases.forEach((p, i) => { const v = A(f, 'V', {n: p, g: 16, p: 20, r: 20, f: 'ground', x: 72 + i * (w + g), y, w}); T(v, p, 'pstrong'); D.cases.filter(c => !c.shared && c.phase === p).forEach(c => card(v, c, {grow: 1})); low = Math.max(low, v.y + v.height); });
  const shared = D.cases.filter(c => c.shared); if (shared.length) { const r = A(f, 'V', {n: W.shared, g: 16, p: 20, r: 20, s: 'line', d: 1, x: 72, y: low + 24, w: 1776}); T(r, W.shared, 'pstrong'); const q = A(r, 'H', {n: 'Row', g: 24, grow: 1}); shared.forEach(c => card(q, c, {w: 420})); low = r.y + r.height; }
  T(f, D.stamp, 'pnote', {c: 'soft', x: 72, y: 1020}); if (low > 1000) over.push('overview: ' + Math.round(low - 1000) + ' px too high'); S.resizeWithoutConstraints(2160, 1320);
  for (const c of D.cases) if (all[c.id]) { const b = await figma.getNodeByIdAsync(all[c.id]); for (const e of c.branches || []) if (all[e.to]) for (const t of b.findAll(z => z.name === 'Then: ' + e.then)) { if (t.type === 'TEXT') t.hyperlink = {type: 'NODE', value: all[e.to]}; else link(t, all[e.to]); } } }
for (const [t, id] of late) await t.setTextStyleIdAsync(id);
return {page: page.id, made, over, missing};

---

## File: `scripts/figma_pages.js`

// Builds a document in a Figma design file as pages: 1920 x 1080 (slides) or 1240 x 1754 (A4). Real layers, colour variables, text styles, one component for the foot.
// Made ready by pages.py, which puts the content in place of DECK and FROM. Needs a tool that runs code in the file and may write. Writes only into a page of its own.
const D = /*DECK*/null, FROM = /*FROM*/0;
const [W, H] = D.format === 'a4' ? [1240, 1754] : [1920, 1080], M = 72, CW = W - 2 * M;
const HEX = Object.assign({ink: '#16202B', paper: '#FFFFFF', soft: '#55636F', line: '#D5DCE2', primary: '#0B3C5D', tint: '#EAF1F6', accent: '#E4572E', good: '#1F7A54', bad: '#B3261E'}, D.colors || {});
const FAM = D.font || 'Inter', all = await figma.listAvailableFontsAsync(), have = all.filter(f => f.fontName.family === FAM).map(f => f.fontName.style);
const pick = (...s) => s.find(x => have.includes(x)); const R = pick('Regular', 'Book', 'Roman'), B = pick('Bold', 'Semi Bold', 'SemiBold', 'Medium');
if (!R || !B) throw new Error('The font ' + FAM + ' is not here in regular and bold. Name another in "font".');
await figma.loadFontAsync({family: FAM, style: R}); await figma.loadFontAsync({family: FAM, style: B});
const ROLE = {cover: [96, 1], big: [76, 1], title: [52, 1], number: [88, 1], head: [36, 1], body: [32, 0], strong: [32, 1], cell: [24, 0], cellhead: [24, 1], note: [20, 0]};
// page, variables, styles
let page = figma.root.children.find(p => p.name === D.name);
if (page && FROM === 0) { await figma.setCurrentPageAsync(page); if (page.children.length) throw new Error('A page "' + D.name + '" with content is there already. Take another name, nothing was changed.'); }
if (!page) { page = figma.createPage(); page.name = D.name; }
await figma.setCurrentPageAsync(page);
const cols = await figma.variables.getLocalVariableCollectionsAsync(); let col = cols.find(c => c.name === 'Document: ' + D.name); const V = {};
if (!col) { col = figma.variables.createVariableCollection('Document: ' + D.name); for (const k in HEX) { const v = figma.variables.createVariable(k, col, 'COLOR'); v.scopes = ['ALL_FILLS', 'STROKE_COLOR']; v.setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); V[k] = v; } }
else for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
const C = k => figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[k])}, 'color', V[k]);
const styles = await figma.getLocalTextStylesAsync(), ST = {}, late = [];
for (const k in ROLE) { const n = 'Document ' + D.name + '/' + k; let s = styles.find(x => x.name === n); if (!s) { s = figma.createTextStyle(); s.name = n; s.fontName = {family: FAM, style: ROLE[k][1] ? B : R}; s.fontSize = ROLE[k][0]; s.lineHeight = {unit: 'PERCENT', value: ROLE[k][0] > 40 ? 112 : 130}; } ST[k] = s; }
// small helpers
const place = (n, p, x, y) => { p.appendChild(n); if (x !== undefined) { n.x = x; n.y = y; } return n; };
function T(p, s, role, o = {}) { const t = figma.createText(); t.fontName = ST[role].fontName; t.fontSize = ST[role].fontSize; t.lineHeight = ST[role].lineHeight; t.characters = String(s); t.fills = [C(o.c || 'ink')]; t.name = o.n || String(s).slice(0, 40);
  place(t, p, o.x, o.y); if (o.w) { t.textAutoResize = 'HEIGHT'; t.resize(o.w, t.height); } else if (p.layoutMode !== 'NONE' && !o.hug) { t.textAutoResize = 'HEIGHT'; t.layoutSizingHorizontal = 'FILL'; }
  if (o.a) t.textAlignHorizontal = o.a; late.push([t, ST[role].id]); return t; }
function A(p, dir, o = {}) { const f = figma.createAutoLayout(dir === 'H' ? 'HORIZONTAL' : 'VERTICAL'); f.name = o.n || 'Group'; f.itemSpacing = o.g ?? 16; const q = o.p ?? 0; f.paddingLeft = f.paddingRight = o.px ?? q; f.paddingTop = f.paddingBottom = o.py ?? q; f.fills = o.f ? [C(o.f)] : []; if (o.s) { f.strokes = [C(o.s)]; f.strokeWeight = o.sw || 2; } f.cornerRadius = o.r || 0;
  place(f, p, o.x, o.y); if (o.w) { f.resize(o.w, Math.max(f.height, 1)); f.layoutSizingHorizontal = 'FIXED'; f.layoutSizingVertical = 'HUG'; } if (o.h) { f.resize(f.width, o.h); f.layoutSizingVertical = 'FIXED'; }
  if (o.grow && p.layoutMode !== 'NONE') f.layoutSizingHorizontal = 'FILL'; if (o.tall && p.layoutMode !== 'NONE') f.layoutSizingVertical = 'FILL'; if (o.mid) f.counterAxisAlignItems = 'CENTER'; if (o.main) f.primaryAxisAlignItems = o.main; return f; }
const Box = (p, x, y, w, h, f, o = {}) => { const r = figma.createRectangle(); r.resize(Math.max(w, 1), Math.max(h, 1)); r.fills = f ? [C(f)] : []; r.cornerRadius = o.r || 0; r.name = o.n || 'Bar'; if (o.s) { r.strokes = [C(o.s)]; r.strokeWeight = o.sw || 2; if (o.d) r.dashPattern = [10, 8]; } return place(r, p, x, y); };
const Dot = (p, x, y, d, f, o = {}) => { const e = figma.createEllipse(); e.resize(d, d); e.fills = f ? [C(f)] : []; e.name = o.n || 'Point'; if (o.s) { e.strokes = [C(o.s)]; e.strokeWeight = o.sw || 4; } return place(e, p, x - d / 2, y - d / 2); };
const Line = (p, x1, y1, x2, y2, c, o = {}) => { const l = figma.createLine(); const w = Math.hypot(x2 - x1, y2 - y1); l.resize(Math.max(w, 1), 0); l.rotation = -Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI; l.strokes = [C(c)]; l.strokeWeight = o.w || 2; if (o.d) l.dashPattern = [10, 8]; l.name = o.n || 'Line'; return place(l, p, x1, y1); };
const Plot = (p, w, h, n) => { const f = figma.createFrame(); f.resize(w, h); f.fills = []; f.clipsContent = false; f.name = n; return place(f, p); };
function Svg(p, body, w, h, c, o = {}) { const n = figma.createNodeFromSvg('<svg xmlns="http://www.w3.org/2000/svg" width="' + (o.vw || 24) + '" height="' + (o.vh || 24) + '" viewBox="0 0 ' + (o.vw || 24) + ' ' + (o.vh || 24) + '" fill="none" stroke="#000" stroke-width="' + (o.sw || 1.8) + '" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>');
  n.name = o.n || 'Picture'; n.fills = []; if (!o.vw) n.rescale(w / 24); for (const v of n.findAll(x => 'strokes' in x && x.type !== 'FRAME')) { if (v.strokes.length) v.strokes = [C(c)]; if (v.fills.length && v.fills !== figma.mixed) v.fills = [C(c)]; } return place(n, p, o.x, o.y); }
const ICON = {person: '<circle cx="12" cy="7" r="4"/><path d="M4 21c0-9 16-9 16 0"/>', phone: '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18.5h2"/>', web: '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M2 8h20M8 22h8"/>', mail: '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M3 6l9 7 9-7"/>', chat: '<path d="M4 4h16v12H10l-5 5v-5H4z"/>', shop: '<path d="M4 10v10h16V10M2 10l2-6h16l2 6zM9 20v-6h6v6"/>', call: '<path d="M5 3l4 1 1 5-3 2c1 3 3 5 6 6l2-3 5 1 1 4c-9 3-19-7-16-16z"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>', target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>', shield: '<path d="M12 2l8 3v6c0 6-4 9-8 11-4-2-8-5-8-11V5z"/><path d="M8 12l3 3 5-6"/>', eye: '<path d="M2 12q10-13 20 0-10 13-20 0z"/><circle cx="12" cy="12" r="3"/>', money: '<circle cx="12" cy="12" r="9"/><path d="M15 9c-1-2-6-2-6 0s6 2 6 5-5 3-6 0M12 5v14"/>', flag: '<path d="M5 22V3h13l-3 5 3 5H5"/>', route: '<circle cx="5" cy="19" r="2"/><circle cx="19" cy="5" r="2"/><path d="M7 19h8a4 4 0 0 0 0-8H9a4 4 0 0 1 0-8h8"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>', heart: '<path d="M12 21C2 14 2 9 4 6s6-2 8 1c2-3 6-4 8-1s2 8-8 15z"/>', stop: '<circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/>', yes: '<path d="M4 13l5 5L20 6"/>', idea: '<path d="M9 18h6M10 22h4M8 14a6 6 0 1 1 8 0l-1 2H9z"/>', box: '<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>', car: '<path d="M3 17v-5l2-5h14l2 5v5zM3 12h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>'};
const Path = (p, pts, c, w, h, sw, n, d) => Svg(p, '<path d="M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L') + '"' + (d ? ' stroke-dasharray="10 9"' : '') + '/>', w, h, c, {vw: w, vh: h, sw, n, x: 0, y: 0});
const even = t => { const w = t.width, h = t.height; if (h < t.fontSize * 1.8) return t; let q = w; while (q > w * .5) { t.resize(q - 40, t.height); if (t.height > h + 2) { t.resize(q, h); break; } q -= 40; } return t; };
const Icon = (p, k, s, c, o) => Svg(p, ICON[k] || ICON.idea, s, s, c, Object.assign({n: 'Icon ' + k}, o));
const fmt = v => typeof v === 'number' ? String(Math.round(v * 100) / 100) : v;
// the foot, once as a component
let foot = page.findOne(n => n.type === 'COMPONENT' && n.name === 'Page foot');
if (!foot) { foot = figma.createComponent(); foot.name = 'Page foot'; foot.layoutMode = 'HORIZONTAL'; foot.resize(CW, 30); foot.primaryAxisSizingMode = 'FIXED'; foot.counterAxisSizingMode = 'AUTO'; foot.itemSpacing = 40; foot.fills = []; page.appendChild(foot); foot.x = -CW - 200; foot.y = 0;
  const s = T(foot, 'Source', 'note', {c: 'soft', n: 'source'}); const n = T(foot, '1', 'note', {c: 'soft', n: 'page', hug: 1}); s.componentPropertyReferences = {characters: foot.addComponentProperty('source', 'TEXT', 'Source')}; n.componentPropertyReferences = {characters: foot.addComponentProperty('page', 'TEXT', '1')}; }
const prop = Object.keys(foot.componentPropertyDefinitions);
// one function for each kind of page: b = body (automatic layout), h = its height, s = content
const cells = (n, gap, w = CW) => (w - gap * (n - 1)) / n, tall = H > W;
const KIND = {
  statement(b, h, s) { even(T(b, s.text, 'big', {c: 'primary', w: CW})); if (s.numbers) { const r = A(b, tall ? 'V' : 'H', {n: 'Numbers', g: 32, grow: 1}); const m = s.numbers.map(x => { const c = A(r, 'V', {n: x.label, g: 8, p: 36, f: 'tint', r: 20, grow: 1}); T(c, x.value, 'number', {c: 'accent'}); T(c, x.label, 'body'); return c; }); if (!tall) m.forEach(c => { c.layoutSizingVertical = 'FILL'; }); } },
  bars(b, h, s) { const n = s.items.length, step = Math.max(56, Math.min((h - 10) / n, 170)), lw = CW * (tall ? .34 : .28), max = Math.max(...s.items.map(x => x.value)), p = Plot(b, CW, step * n, 'Bar chart'); s.items.forEach((x, i) => { const y = i * step, bh = Math.min(step * .6, 92), w = (CW - lw - 200) * x.value / max; T(p, x.label, 'body', {x: 0, y: y + step / 2 - 19, w: lw - 28}); Box(p, lw, y + (step - bh) / 2, w, bh, x.mark ? 'accent' : 'primary', {r: 6, n: 'Bar ' + x.label}); T(p, fmt(x.value) + (s.unit || ''), 'strong', {x: lw + w + 18, y: y + step / 2 - 19, c: x.mark ? 'accent' : 'ink'}); }); },
  line(b, h, s) { const L = 90, r = 260, ph = Math.min(h, tall ? 800 : h), w = CW - L - r, hh = ph - 70, p = Plot(b, CW, ph, 'Line chart'), v = s.series.flatMap(x => x.values), top = s.max || Math.max(...v) * 1.1, X = i => L + w * i / (s.x.length - 1), Y = q => 10 + (hh - 10) * (1 - q / top);
    for (let i = 0; i <= 4; i++) { const q = top * i / 4; Line(p, L, Y(q), L + w, Y(q), 'line'); T(p, fmt(Math.round(q * 10) / 10) + (s.unit || ''), 'note', {x: 0, y: Y(q) - 13, c: 'soft', w: L - 14, a: 'RIGHT'}); } s.x.forEach((t, i) => T(p, t, 'note', {x: X(i) - 80, y: hh + 24, w: 160, a: 'CENTER', c: 'soft'}));
    for (const x of s.series) { const c = x.mark ? 'accent' : 'primary'; Path(p, x.values.map((q, i) => [X(i), Y(q)]), c, CW, ph, x.mark ? 8 : 5, x.name); x.values.forEach((q, i) => Dot(p, X(i), Y(q), 18, c)); T(p, fmt(x.values.at(-1)) + (s.unit || ''), 'head', {x: L + w + 24, y: Y(x.values.at(-1)) - 40, w: r - 24, c}); T(p, x.name, 'cellhead', {x: L + w + 24, y: Y(x.values.at(-1)) + 8, w: r - 24, c}); } },
  map(b, h, s) { const w = Math.min(CW, tall ? CW : h * 1.75), hh = tall ? Math.min(h, w) : h, p = Plot(b, CW, hh, 'Map'), x0 = (CW - w) / 2; Box(p, x0, 34, w, hh - 74, 'tint', {r: 16, n: 'Field'}); const cx = x0 + w / 2, t = 34, d = hh - 74; Line(p, cx, t, cx, t + d, 'line', {w: 3}); Line(p, x0, t + d / 2, x0 + w, t + d / 2, 'line', {w: 3});
    T(p, s.y[1], 'cellhead', {x: cx - 300, y: 0, w: 600, a: 'CENTER', c: 'soft'}); T(p, s.y[0], 'cellhead', {x: cx - 300, y: hh - 32, w: 600, a: 'CENTER', c: 'soft'}); T(p, s.x[0], 'cellhead', {x: x0 + 20, y: t + d / 2 + 10, w: 240, c: 'soft'}); T(p, s.x[1], 'cellhead', {x: x0 + w - 260, y: t + d / 2 + 10, w: 240, a: 'RIGHT', c: 'soft'});
    for (const q of s.points) { const px = x0 + 60 + (w - 120) * q.x, py = t + 40 + (d - 80) * (1 - q.y); if (q.from) { const fx = x0 + 60 + (w - 120) * q.from[0], fy = t + 40 + (d - 80) * (1 - q.from[1]); Line(p, fx, fy, px, py, 'accent', {w: 5, d: 1}); Dot(p, fx, fy, 30, 'paper', {s: 'accent'}); } Dot(p, px, py, q.us ? 56 : 34, q.us ? 'accent' : 'primary', {n: q.name}); const left = q.x > .72; T(p, q.name, q.us ? 'strong' : 'body', {x: left ? px - 340 : px + (q.us ? 40 : 28), y: py - 19, w: 300, a: left ? 'RIGHT' : 'LEFT', c: q.us ? 'accent' : 'ink'}); } },
  canvas(b, h, s) { const L = 90, r = tall ? 40 : 40, w = CW - L - r, ph = Math.min(h, 900), hh = ph - 110, p = Plot(b, CW, ph, 'Strategy canvas'), n = s.factors.length, X = i => L + w * (i + .5) / n, Y = q => 66 + (hh - 80) * (1 - q / 5); T(p, D.words?.high || 'high', 'note', {x: 0, y: Y(5) - 13, c: 'soft', w: 76}); T(p, D.words?.low || 'low', 'note', {x: 0, y: Y(0) - 13, c: 'soft', w: 76});
    s.factors.forEach((f, i) => { Line(p, X(i), Y(5), X(i), Y(0), 'line'); T(p, f, 'cellhead', {x: X(i) - w / n / 2 + 6, y: hh + 8, w: w / n - 12, a: 'CENTER'}); }); let lx = L; const them = s.series.filter(x => !x.us && !x.next); for (const x of s.series) { const c = x.us ? 'accent' : x.next ? 'good' : them.indexOf(x) % 2 ? 'primary' : 'soft'; Path(p, x.values.map((q, i) => [X(i), Y(q)]), c, CW, ph, x.us || x.next ? 7 : 4, x.name, !x.us && !x.next); x.values.forEach((q, i) => Dot(p, X(i), Y(q), x.us || x.next ? 24 : 16, c)); Box(p, lx, 12, 40, 8, c, {r: 4, n: 'Key'}); const t = T(p, x.name, 'cellhead', {x: lx + 52, y: 0, c, hug: 1}); lx += 52 + t.width + 48; } },
  targets(b, h, s) { const n = s.items.length, step = Math.max(180, Math.min(h / n, 270)), p = Plot(b, CW, step * n, 'From today to the target'); s.items.forEach((x, i) => { const y = i * step, m = x.max || 100, w = CW - 40, X = v => 20 + w * v / m, u = x.unit || ''; T(p, x.label, 'strong', {x: 0, y, w: CW}); const ly = y + step * .62; Box(p, 20, ly - 6, w, 12, 'tint', {r: 6, n: 'Scale'}); Box(p, Math.min(X(x.from), X(x.to)), ly - 6, Math.abs(X(x.to) - X(x.from)), 12, 'accent', {r: 6, n: 'Way'}); Dot(p, X(x.from), ly, 34, 'paper', {s: 'primary', sw: 6, n: 'Today'}); Dot(p, X(x.to), ly, 40, 'accent', {n: 'Target'});
    T(p, (D.words?.today || 'today') + ' ' + fmt(x.from) + u, 'cellhead', {x: Math.max(0, Math.min(CW - 260, X(x.from) - 130)), y: ly + 26, w: 260, a: 'CENTER', c: 'primary'}); T(p, fmt(x.to) + u, 'head', {x: Math.max(0, Math.min(CW - 200, X(x.to) - 100)), y: ly - 66, w: 200, a: 'CENTER', c: 'accent'}); }); },
  tradeoffs(b, h, s) { const n = s.items.length, step = Math.max(160, Math.min(h / n, 270)), p = Plot(b, CW, step * n, 'Principles as choices'), w = CW; s.items.forEach((x, i) => { const y = i * step, X = 24 + (w - 48) * x.at; T(p, x.left, 'head', {x: 0, y, w: w / 2 - 20, c: x.at < .5 ? 'primary' : 'soft'}); T(p, x.right, 'head', {x: w / 2 + 20, y, w: w / 2 - 20, a: 'RIGHT', c: x.at > .5 ? 'primary' : 'soft'}); Box(p, 0, y + 60, w, 12, 'tint', {r: 6, n: 'Scale'}); Line(p, w / 2, y + 52, w / 2, y + 80, 'line', {w: 4}); Dot(p, X, y + 66, 44, 'accent', {n: 'Our choice'}); if (x.why) T(p, x.why, 'body', {x: 0, y: y + 98, w, c: 'soft', a: x.at > .5 ? 'RIGHT' : 'LEFT'}); }); },
  cards(b, h, s) { const r = A(b, tall ? 'V' : 'H', {n: 'Cards', g: 32, grow: 1}); if (!tall) r.counterAxisAlignItems = 'MIN'; const made = s.items.map(x => { const c = A(r, 'V', {n: x.title, g: 18, p: 36, f: 'tint', r: 20, grow: 1}); if (x.number !== undefined) T(c, x.number, 'number', {c: 'accent'}); else Icon(c, x.icon || 'idea', 96, 'accent'); T(c, x.title, 'head', {c: 'primary'}); if (x.text) T(c, x.text, 'body'); return c; }); if (!tall) made.forEach(c => { c.layoutSizingVertical = 'FILL'; }); },
  choice(b, h, s) { const r = A(b, 'H', {n: 'What we do and leave', g: 40, grow: 1}); for (const [k, i, c, f] of [['yes', 'yes', 'good', s.yes], ['no', 'stop', 'bad', s.no]]) { const q = A(r, 'V', {n: k, g: 26, p: 40, f: 'tint', r: 20, grow: 1}); T(q, s[k + 'Title'] || D.words?.[k] || (k === 'yes' ? 'We do' : 'We do not'), 'head', {c}); for (const t of f) { const l = A(q, 'H', {n: t, g: 22, grow: 1}); Icon(l, i, 40, c); T(l, t, 'body'); } } },
  roadmap(b, h, s) { const n = s.lanes.length, r = A(b, tall ? 'V' : 'H', {n: 'Steps', g: 20, grow: 1}); s.lanes.forEach((x, i) => { const c = A(r, 'V', {n: x.name, g: 20, grow: 1}); const top = A(c, 'H', {n: 'When', g: 16, p: 24, f: i ? (i === n - 1 ? 'soft' : 'primary') : 'accent', r: 12, grow: 1, mid: 1}); T(top, x.name, 'head', {c: 'paper'}); if (i < n - 1) Svg(top, '<path d="M4 12h15M13 6l6 6-6 6"/>', 36, 36, 'paper', {n: 'Arrow'}); for (const t of x.items) { const k = A(c, 'V', {n: t, p: 26, s: 'line', r: 12, grow: 1, f: 'paper'}); T(k, t, 'body'); } }); },
  tree(b, h, s) { const n = s.branches.length, gap = 28, w = cells(n, gap), p = Plot(b, CW, 100, 'Tree'), rw = Math.min(CW * .62, 980); const root = A(p, 'V', {n: 'Goal', p: 28, f: 'primary', r: 16, x: (CW - rw) / 2, y: 0, w: rw}); T(root, s.root, 'head', {c: 'paper', a: 'CENTER'}); let low = 0; const y0 = root.height, y1 = y0 + 64, mid = y0 + 32; Line(p, CW / 2, y0, CW / 2, mid, 'soft', {w: 4}); if (n > 1) Line(p, w / 2, mid, CW - w / 2, mid, 'soft', {w: 4});
    s.branches.forEach((x, i) => { const X = i * (w + gap); Line(p, X + w / 2, mid, X + w / 2, y1, 'soft', {w: 4}); const c = A(p, 'V', {n: x.label, p: 24, f: 'tint', r: 14, x: X, y: y1, w}); T(c, x.label, 'strong', {c: 'primary', a: 'CENTER'}); let y = y1 + c.height + 20; for (const t of x.leaves || []) { const q = A(p, 'V', {n: t, p: 20, s: 'line', f: 'paper', r: 12, x: X, y, w}); T(q, t, w > 420 ? 'body' : 'cell', {a: 'CENTER'}); y += q.height + 18; } low = Math.max(low, y); }); p.resize(CW, low); },
  quote(b, h, s) { const d = tall ? 200 : 340, r = A(b, 'H', {n: 'Quote', g: tall ? 40 : 72, grow: 1, mid: 1}), f = Plot(r, d, d, 'Person'); Dot(f, d / 2, d / 2, d, 'tint'); Icon(f, 'person', d * .6, 'primary', {x: d * .2, y: d * .19}); const t = A(r, 'V', {n: 'Words', g: 24, grow: 1}); T(t, '“' + s.text + '”', tall ? 'head' : 'big', {c: 'primary'}); T(t, s.who, 'body', {c: 'soft'}); },
  picture(b, h, s) { const r = A(b, tall ? 'V' : 'H', {n: 'Picture and points', g: 48, grow: 1}), w = tall ? CW : CW * .62, f = figma.createFrame(); f.name = 'Put the picture here: ' + s.caption; f.resize(w, tall ? h * .55 : h - 10); f.fills = [C('tint')]; f.strokes = [C('line')]; f.strokeWeight = 3; f.dashPattern = [12, 10]; f.cornerRadius = 16; r.appendChild(f); T(f, s.caption, 'body', {x: 40, y: f.height / 2 - 20, w: w - 80, a: 'CENTER', c: 'soft'}); const q = A(r, 'V', {n: 'Points', g: 28, grow: 1}); s.points.forEach((t, i) => { const l = A(q, 'H', {n: t, g: 22, grow: 1}); const m = Plot(l, 52, 52, 'Mark'); Dot(m, 26, 26, 52, 'accent'); T(m, i + 1, 'cellhead', {x: 0, y: 11, w: 52, a: 'CENTER', c: 'paper'}); T(l, t, 'body'); }); },
  table(b, h, s) { const t = A(b, 'V', {n: 'Table', g: 0, grow: 1}); [s.head, ...s.rows].forEach((row, i) => { const r = A(t, 'H', {n: i ? 'Row ' + i : 'Head', g: 24, px: 20, py: 18, f: i ? (i % 2 ? 'paper' : 'tint') : 'primary', grow: 1}); row.forEach((x, k) => T(r, x, i && k ? 'cell' : 'cellhead', {c: i ? 'ink' : 'paper'})); }); },
  journey(b, h, s) { const L = 168, g = 14, n = s.phases.length, w = (CW - L - g * n) / n, p = Plot(b, CW, h, 'Journey map'), X = i => L + g + i * (w + g), wd = Object.assign({does: 'Does', feels: 'Feels', touch: 'Touches', pain: 'Goes wrong', chance: 'Chance', assumed: 'assumed'}, D.words); let y = 0;
    const lab = (t, yy) => T(p, t, 'cellhead', {x: 0, y: yy, w: L - 10, c: 'soft'}); let top = 0; const heads = s.phases.map((x, i) => { const c = A(p, 'V', {n: 'Phase ' + x.name, p: 16, f: 'primary', r: 12, x: X(i), y: 0, w}); T(c, x.name, 'strong', {c: 'paper'}); top = Math.max(top, c.height); return c; }); heads.forEach(c => { c.layoutSizingVertical = 'FIXED'; c.resize(w, top); }); y = top + 14;
    const row = (k, name, role, o = {}) => { if (!s.phases.some(x => x[k])) return; lab(name, y + (o.f ? 14 : 0)); let m = 0; const made = []; s.phases.forEach((x, i) => { if (!x[k]) return; const c = A(p, 'V', {n: name + ': ' + x.name, p: o.f ? 14 : 0, f: o.f, r: 10, x: X(i), y, w, g: 4}); T(c, x[k], role, {c: o.c}); if (o.basis && x.basis === 'assumed') T(c, '(' + wd.assumed + ')', 'note', {c: 'soft'}); made.push(c); m = Math.max(m, c.height); }); if (o.f) made.forEach(c => { c.layoutSizingVertical = 'FIXED'; c.resize(w, m); }); y += m + 16; };
    row('does', wd.does, 'cell'); const ch = Math.max(150, Math.min(tall ? 480 : 420, h - y - 340)); lab(wd.feels, y + ch / 2 - 14); Box(p, L + g, y, CW - L - g, ch, 'tint', {r: 12, n: 'Feeling: field'}); Line(p, L + g, y + ch / 2, CW, y + ch / 2, 'line', {w: 3, d: 1}); const Y = v => y + ch / 2 - v / 2 * (ch / 2 - 30), pt = s.phases.map((x, i) => [X(i) + w / 2, Y(x.feels)]);
    Path(p, pt, 'primary', CW, h, 6, 'Feeling'); pt.forEach((q, i) => { const v = s.phases[i].feels, c = v < 0 ? 'bad' : v > 0 ? 'good' : 'soft'; Dot(p, q[0], q[1], 46, c, {n: 'Feeling ' + s.phases[i].name}); Svg(p, '<path d="M8.5 9v1M15.5 9v1"/><path d="' + (v < 0 ? 'M8 17q4-4 8 0' : v > 0 ? 'M8 14q4 5 8 0' : 'M8 15.5h8') + '"/>', 46, 46, 'paper', {x: q[0] - 23, y: q[1] - 23, n: 'Face'}); }); y += ch + 16;
    if (s.phases.some(x => x.touch)) { lab(wd.touch, y + 8); s.phases.forEach((x, i) => { const c = A(p, 'H', {n: 'Touches ' + x.name, g: 14, x: X(i), y}); (x.touch || []).slice(0, 4).forEach(k => Icon(c, k, 44, 'primary')); }); y += 62; } row('pain', wd.pain, 'cell', {c: 'bad', basis: 1}); row('chance', wd.chance, 'cellhead', {f: 'tint', c: 'primary'}); p.resize(CW, Math.max(y, 1)); },
  blueprint(b, h, s) { const L = 210, g = 14, n = s.steps.length, w = (CW - L - g * n) / n, p = Plot(b, CW, h, 'Service blueprint'), X = i => L + g + i * (w + g), wd = Object.assign({customer: 'Customer', front: 'Seen by the customer', back: 'Not seen', support: 'Support', l1: 'line of interaction', l2: 'line of visibility', l3: 'line of internal interaction', fail: 'can fail', wait: 'wait'}, D.words); let y = 0, top = 0;
    s.steps.forEach((x, i) => { const t = T(p, x.name, 'strong', {x: X(i), y: 0, w, c: 'primary'}); top = Math.max(top, t.height); }); y = top + 16; const least = Math.max(0, Math.min(tall ? 210 : 158, (h - y - 144) / 4)), rows = [['customer', 'paper', 'ink'], ['front', 'primary', 'paper'], ['back', 'tint', 'ink'], ['support', 'line', 'ink']];
    rows.forEach(([k, f, c], r) => { T(p, wd[k], 'cellhead', {x: 0, y: y + 14, w: L - 10, c: 'soft'}); let m = least; const made = []; s.steps.forEach((x, i) => { if (!x[k]) return; const q = A(p, 'V', {n: wd[k] + ': ' + x.name, p: 16, g: 8, f, r: 10, s: r ? 0 : 'accent', sw: 4, x: X(i), y, w}); T(q, x[k], 'cell', {c}); const mark = x.fail === k ? wd.fail : x.wait === k ? wd.wait : ''; if (mark) { const z = A(q, 'H', {n: mark, g: 8, px: 10, py: 4, f: x.fail === k ? 'bad' : 'ink', r: 20, mid: 1}); Icon(z, x.fail === k ? 'stop' : 'clock', 22, 'paper'); T(z, mark, 'note', {c: 'paper', hug: 1}); } made.push([q, i]); m = Math.max(m, q.height); });
      made.forEach(([q, i]) => { q.layoutSizingVertical = 'FIXED'; q.resize(w, m); if (r && s.steps[i][rows[r - 1][0]]) { const l = Line(p, X(i) + w / 2, y - 48, X(i) + w / 2, y, 'soft', {w: 4, n: 'Passes on'}); p.insertChild(0, l); } }); y += m; if (r < 3) { Line(p, 0, y + 24, CW, y + 24, r === 1 ? 'ink' : 'soft', {w: r === 1 ? 4 : 2, d: 1, n: wd['l' + (r + 1)]}); const z = A(p, 'H', {n: wd['l' + (r + 1)], px: 8, py: 0, f: 'paper', x: 0, y: y + 11}); T(z, wd['l' + (r + 1)], 'note', {c: 'soft', hug: 1}); y += 48; } }); p.resize(CW, y); }
};
const made = [], report = [], cols4 = D.format === 'a4' ? 5 : 4;
for (let i = FROM; i < D.pages.length; i++) { if (D.upto !== undefined && i >= D.upto) break; const s = D.pages[i], f = figma.createAutoLayout('VERTICAL'); f.name = String(i + 1).padStart(2, '0') + ' ' + s.title; page.appendChild(f); f.resize(W, H); f.layoutSizingHorizontal = f.layoutSizingVertical = 'FIXED'; f.x = (i % cols4) * (W + 120); f.y = Math.floor(i / cols4) * (H + 160); f.paddingLeft = f.paddingRight = M; f.paddingTop = 64; f.paddingBottom = 40; f.itemSpacing = 36; f.clipsContent = true; f.exportSettings = [{format: 'PDF'}]; made.push(f.id);
  if (s.kind === 'cover') { f.fills = [C('primary')]; f.primaryAxisAlignItems = 'SPACE_BETWEEN'; f.paddingTop = f.paddingBottom = 110; for (const [d, o] of [[980, .06], [660, .08], [340, .12]]) { const e = figma.createEllipse(); e.resize(d, d); e.fills = [C('paper')]; e.opacity = o; e.name = 'Ring'; f.appendChild(e); e.layoutPositioning = 'ABSOLUTE'; e.x = W - 300 - d / 2; e.y = H * (tall ? .24 : .5) - d / 2; } T(f, s.by || '', 'body', {c: 'paper'}); const c = A(f, 'V', {n: 'Title', g: 32, grow: 1}); Box(c, undefined, undefined, 120, 12, 'accent', {r: 6, n: 'Mark'}); even(T(c, s.title, 'cover', {c: 'paper', w: CW * (tall ? 1 : .72)})); if (s.sub) even(T(c, s.sub, 'head', {c: 'paper', w: CW * (tall ? 1 : .66)})); T(f, s.date || '', 'body', {c: 'paper'}); report.push({page: i + 1, over: 0}); continue; }
  f.fills = [C('paper')]; T(f, s.title, 'title', {c: 'ink', n: 'Title'}); const b = A(f, 'V', {n: 'Body', g: 40, grow: 1, tall: 1}); const ft = foot.createInstance(); f.appendChild(ft); ft.layoutSizingHorizontal = 'FILL'; ft.setProperties({[prop.find(x => x.startsWith('source'))]: s.source || ' ', [prop.find(x => x.startsWith('page'))]: String(i + 1)}); const more = s.also || [], room = b.height - (s.note ? 60 : 0); KIND[s.kind](b, more.length ? room / (more.length + 1) : room, s); more.forEach((x, n) => { T(b, x.title, 'head', {c: 'ink'}); const left = room - b.children.reduce((q, c) => q + c.height + b.itemSpacing, 0); KIND[x.kind](b, Math.max(120, left / (more.length - n)), x); }); if (s.note) T(b, s.note, 'body', {c: 'soft', n: 'Note'});
  if (!tall && !['line', 'map', 'canvas'].includes(s.kind)) b.primaryAxisAlignItems = 'CENTER'; 
  const used = b.children.reduce((q, c) => q + c.height, 0) + b.itemSpacing * (b.children.length - 1); report.push({page: i + 1, over: Math.max(0, Math.round(used - b.height))}); }
for (const [t, id] of late) if (!t.removed) await t.setTextStyleIdAsync(id);
return {page: page.id, frames: made, over: report.filter(x => x.over > 2), note: 'over = pixels that do not fit: shorten or divide that page, never make the letters smaller'};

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

## File: `scripts/flows.py`

```python
#!/usr/bin/env python3
"""Turn the use cases of a feature into flow boards for a Figma design file: checks the content, places the branches, and writes the code that builds the boards. Standard library only, no network.

  python flows.py example flows.json                an invented feature with three use cases and one shared part, to begin from
  python flows.py check flows.json                  what is too long, has no way out, or belongs into a use case of its own
  python flows.py build flows.json --out parts/     1.js, 2.js ...: run them in order with the tool that runs code in a Figma file

The rules and the form of the file stand in references/flow-pages.md. It builds nothing itself and does not know whether a flow is right.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
WORDS = {"overview": "Overview", "screens": "Screens", "flow": "Flow", "states": "States and rules", "about": "About this use case", "facts": "Facts", "actor": "Who", "trigger": "Starts when", "before": "Needed before", "result": "Done when", "notes": "Notes for building", "key": "Key",
         "k_action": "What the person does", "k_system": "What the system does", "k_alt": "Another way (A)", "k_error": "Goes wrong (E)", "back": "Back to {}", "go": "Goes on in {}", "end": "Ends here", "count": "{} screens, {} branches", "moments": "{} moments, {} branches", "next": "Leads to {}",
         "shared": "Shared parts", "nothing": "Nothing shown", "else": "What else can happen", "sketch": "Screens are sketches", "head": ["Screen", "When", "What it shows", "What follows"]}
COLS, WIDE = {"count": 6, "least": 3, "cw": 390, "gap": 220}, {"count": 4, "least": 2, "cw": 710, "gap": 200}   # both fill the 3440 px beside the text of a board
CASES, PHASES, STACK, NOTES, ROWS, LABEL, MOMENTS = 12, 5, 4, 5, 7, 6, 4


class Wrong(Exception):
    pass


def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))
    return valid(d)


def need(x, where, *names):
    if not isinstance(x, dict):
        raise Wrong("%s: an object is expected" % where)
    for n in names:
        if x.get(n) in (None, "", []):
            raise Wrong('%s: "%s" is missing' % (where, n))


def valid(d):
    need(d, "the file", "name", "goal", "screens", "cases")
    d["words"] = dict(WORDS, **d.get("words", {}))
    d.setdefault("device", {"w": 390, "h": 844})
    need(d["device"], "device", "w", "h")
    for k, s in d["screens"].items():
        need(s, "screen " + k, "name")
        if bool(s.get("node")) == bool(s.get("ui")):
            raise Wrong('screen %s: either "node" (the ID of a frame or component in the file) or "ui" (a sketch)' % k)
    ids = [c.get("id") for c in d["cases"] if isinstance(c, dict)]
    if len(set(ids)) != len(d["cases"]):
        raise Wrong("every use case needs an id of its own")
    for c in d["cases"]:
        w = "use case %s" % c.get("id")
        need(c, w, "id", "name", "goal")
        c.setdefault("status", "Draft")
        c.setdefault("branches", [])
        if not c.get("shared"):
            need(c, w, "phase")
        if c.get("lanes"):
            need(c, w, "moments")
            for x in c["lanes"]:
                need(x, w + ", lane", "name", *(() if x.get("words") else ("w", "h")))
            names = {x["name"] for x in c["lanes"]}
            for m in c["moments"]:
                need(m, w + ", moment", "name", "event")
                if set(m.get("shows", {})) - names or m.get("tap") and m.get("lane") not in names:
                    raise Wrong("%s: moment %s names a lane that is not there" % (w, m["name"]))
                for x in c["lanes"]:
                    v = m.get("shows", {}).get(x["name"])
                    if v and not x.get("words") and v not in d["screens"]:
                        raise Wrong('%s: there is no screen "%s"' % (w, v))
            for e in c["branches"]:
                need(e, w + ", branch", "id", "kind", "when", "shows", "to")
            steps, main = [], len(c["moments"])
        else:
            need(c, w, "main")
            for e in c["branches"]:
                need(e, w + ", branch", "id", "kind", "from", "when", "screens", "to")
            steps, main = [m for part in [c["main"]] + [e["screens"] for e in c["branches"]] for m in part], len(c["main"])
            for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
                for m in part[:-1]:
                    need(m, w + ", step", "does")
        for m in steps:
            need(m, w + ", step", "screen")
            if m["screen"] not in d["screens"]:
                raise Wrong('%s: there is no screen "%s"' % (w, m["screen"]))
        for e in c["branches"]:
            if e["kind"] not in ("alt", "error"):
                raise Wrong('%s %s: kind is "alt" or "error"' % (w, e["id"]))
            if "from" in e and not 1 <= e["from"] <= main:
                raise Wrong("%s %s: there is no step %s" % (w, e["id"], e["from"]))
            to = str(e["to"])
            if not (to == "end" or to in ids or to.isdigit() and 1 <= int(to) <= main):
                raise Wrong('%s %s: "to" is a step, the ID of a use case or "end", not "%s"' % (w, e["id"], to))
            e["to"] = to
        for r in c.get("states", []):
            if len(r) != 4:
                raise Wrong("%s: a row of states has four cells" % w)
        for x in c.get("leads", []):
            if x not in ids:
                raise Wrong("%s leads to %s, which is not there" % (w, x))
    return d


def grid(d):
    g = dict(COLS if d["device"]["w"] <= d["device"]["h"] else WIDE)
    g["sh"] = round(d["device"]["h"] * g["cw"] / d["device"]["w"])
    return g


def place(case, count):
    """Gives every branch its column in the second row, as near below its step as there is room. Returns the branches without a place."""
    taken, left = set(), []
    for e in sorted(case["branches"], key=lambda e: e["from"]):
        n, free = len(e["screens"]), None
        for c in sorted(range(count - n + 1), key=lambda c: (abs(c - e["from"] + 1), c)):
            if not taken & set(range(c, c + n)):
                free = c
                break
        if free is None:
            left.append(e["id"])
            free = 0
        taken |= set(range(free, free + n))
        e["col"] = free
    for i, e in enumerate(sorted(case["branches"], key=lambda e: -abs(e["col"] - e["from"] + 1))):
        e["track"] = min(i, 2)                                                        # the farthest line runs highest, so lines from one screen do not cross
    for step in {e["from"] for e in case["branches"]}:
        for k, e in enumerate(sorted((e for e in case["branches"] if e["from"] == step), key=lambda e: e["col"])):
            e["k"] = k
    return left


def screens_of(c):
    return [x for m in c["moments"] for n, x in m.get("shows", {}).items() if not next(z for z in c["lanes"] if z["name"] == n).get("words") and x] if c.get("lanes") else [m["screen"] for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p]


def check(d):
    out, g, say = [], grid(d), lambda w, code, text: out.append({"where": w, "code": code, "finding": text})
    own, runs, words = [c for c in d["cases"] if not c.get("shared")], {}, lambda t: len(str(t).split())
    if len(own) > CASES:
        say("overview", "FLW-02", "%d use cases; more than %d is more than one feature: divide it" % (len(own), CASES))
    phases = list(dict.fromkeys(c["phase"] for c in own))
    if len(phases) > PHASES or any(sum(c["phase"] == p for c in own) > STACK for p in phases):
        say("overview", "FLW-02", "at most %d phases with %d use cases each" % (PHASES, STACK))
    for c in d["cases"]:
        i, main = c["id"], c.get("moments") or c["main"]
        most = MOMENTS if c.get("lanes") else g["count"]
        if len(main) > most:
            say(i, "FLW-01", "%d %s on the main path, %d at most: a goal reached on the way is a use case of its own, a part others use too is a shared part" % (len(main), "moments" if c.get("lanes") else "screens", most))
        if not c.get("shared"):
            for k in ("actor", "trigger", "result"):
                if not c.get(k):
                    say(i, "FLW-03", 'no "%s"' % k)
        if words(c["name"]) > 7:
            say(i, "FLW-03", "name with %d words; verb and object, 7 at most" % words(c["name"]))
        if not any(e["kind"] == "error" for e in c["branches"]) and not c.get("no_error"):
            say(i, "FLW-05", 'nothing goes wrong here? Add the branch, or say why there is none in "no_error"')
        if c.get("lanes"):
            if len(c["branches"]) > 3:
                say(i, "FLW-04", "%d branches below the moments, 3 at most" % len(c["branches"]))
        else:
            for e in c["branches"]:
                if len(e["screens"]) > 3:
                    say(i, "FLW-04", "%s has %d screens; from 4 on it is a use case of its own" % (e["id"], len(e["screens"])))
                if words(e["when"]) > 14:
                    say(i, "FLW-06", "%s: the condition has %d words, 14 at most" % (e["id"], words(e["when"])))
            left = place(c, g["count"]) if all(len(e["screens"]) <= g["count"] for e in c["branches"]) else ["the long one"]
            if left:
                say(i, "FLW-04", "no room in the row of branches for %s: %d screens fit" % (", ".join(left), g["count"]))
            for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
                for m in part[:-1]:
                    if words(m["does"]) > LABEL:
                        say(i, "FLW-06", "'%s' has %d words, %d at most on an arrow" % (m["does"], words(m["does"]), LABEL))
                    if not m.get("tap") and not m.get("system"):
                        say(i, "FLW-06", "'%s' begins at no control: name it in \"tap\", or set \"system\" if nobody does it" % m["does"])
                for a, b in zip(part, part[1:]):
                    runs.setdefault((a["screen"], b["screen"]), set()).add(i)
        if len(c.get("notes", [])) > NOTES:
            say(i, "FLW-07", "%d notes, %d at most; the rest belongs into the states" % (len(c["notes"]), NOTES))
        if c.get("status", "").lower().startswith("ready") and not c.get("states"):
            say(i, "FLW-07", "called ready, but it has no states and rules")
    for (a, b), who in runs.items():
        if len(who) > 1:
            say(", ".join(sorted(who)), "FLW-01", '"%s" and "%s" follow each other in more than one use case: make them a shared part' % (d["screens"][a]["name"], d["screens"][b]["name"]))
    used = {x for c in d["cases"] for x in screens_of(c)}
    for k in d["screens"]:
        if k not in used:
            say("screens", "FLW-01", '"%s" stands in no flow' % k)
    return out


def ready(d):
    """The content as figma_flows.js reads it: places, words, texts that are put together."""
    d, g = copy.deepcopy(d), grid(d)
    w, d["grid"] = d["words"], g
    own = [c for c in d["cases"] if not c.get("shared")]
    d["phases"] = d.get("phases") or list(dict.fromkeys(c["phase"] for c in own))
    sketch = any(s.get("ui") for s in d["screens"].values())
    d["stamp"] = " · ".join(str(x) for x in (d.get("version"), d.get("date"), d.get("remark"), w["sketch"] if sketch else None) if x)
    for c in d["cases"]:
        lanes = c.get("lanes")
        if not lanes:
            place(c, g["count"])
        steps = [] if lanes else [m for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p[:-1]]
        c["uses"] = {"system": any(not m.get("tap") for m in (c["moments"][:-1] if lanes else steps)), "alt": any(e["kind"] == "alt" for e in c["branches"]), "error": any(e["kind"] == "error" for e in c["branches"])}
        for e in c["branches"]:
            e["then"] = e.get("then") or (w["end"] if e["to"] == "end" else (w["back"] if e["to"].isdigit() else w["go"]).format(e["to"]))
        c["count"] = (w["moments"] if lanes else w["count"]).format(len(c["moments"]) if lanes else len(set(screens_of(c))), len(c["branches"]))
        to = list(dict.fromkeys(c.get("leads", []) + [e["to"] for e in c["branches"] if e["to"] != "end" and not e["to"].isdigit()]))
        c["next"] = w["next"].format(", ".join(to)) if to else ""
        c["height"] = 2424 if lanes else max(1800, 208 + 2 * g["sh"] + 308 + 220)
        used = g["count"] if lanes else max([g["least"], len(c["main"])] + [e["col"] + len(e["screens"]) for e in c["branches"]])
        c["width"] = 920 + used * (g["cw"] + g["gap"]) - g["gap"] + 120                # the boards have one height; the width follows the columns
        rows = c.get("states")
        if rows:
            n = -(-len(rows) // ROWS)
            c["states"] = [rows[i * len(rows) // n:(i + 1) * len(rows) // n] for i in range(n)]
    return d


def slim(d, job):
    """Only what one part needs, so that it fits into one call."""
    drawn, uses = [k for k, s in d["screens"].items() if not s.get("node")], {x[0] for x in job.get("uses", [])}
    keep = set(drawn[slice(*job["screens"])]) if job.get("screens") else set()
    light = lambda c: dict({k: v for k, v in c.items() if k in ("id", "name", "phase", "status", "shared", "count", "next")}, branches=[{"to": e["to"], "then": e["then"]} for e in c["branches"]])
    return dict(d, screens={k: s if k in keep else {x: y for x, y in s.items() if x != "ui"} for k, s in d["screens"].items()}, cases=[c if c["id"] in uses else light(c) for c in d["cases"] if c["id"] in uses or job.get("overview")])


def parts(d):
    """The code for Figma, in as few parts as the size of one call allows: the screens, each use case, the overview."""
    d = ready(d)
    code = "\n".join(l for l in (HERE / "figma_flows.js").read_text(encoding="utf-8").split("\n") if not l.startswith("//"))
    make = lambda job: code.replace("/*DECK*/null", json.dumps(slim(d, job), ensure_ascii=False, separators=(",", ":")), 1).replace("/*JOB*/null", json.dumps(job), 1)
    todo, y = [("screens", i) for i in range(sum(not s.get("node") for s in d["screens"].values()))], 1560
    for c in d["cases"]:
        todo.append(("uses", [c["id"], y]))
        y += max(c["height"] + 240, len(c.get("states") or []) * 1200 + 120) + 240
    todo.append(("overview", True))
    out, job, last = [], {"first": True}, None
    for kind, x in todo:
        new = copy.deepcopy(job)
        if kind == "screens":
            new["screens"] = [new.get("screens", [x])[0], x + 1]
        elif kind == "uses":
            new.setdefault("uses", []).append(x)
        else:
            new["overview"] = True
        text = make(new)
        if len(text) > SIZE and last:
            out.append(last)
            new = {"screens": [x, x + 1]} if kind == "screens" else {"uses": [x]} if kind == "uses" else {"overview": True}
            text = make(new)
        if len(text) > SIZE:
            raise Wrong("%s alone is too large for one call: shorten its texts" % ("the overview" if kind == "overview" else "a screen" if kind == "screens" else x[0]))
        job, last = new, text
    return out + [last]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    a = ap.parse_args()
    try:
        if a.job == "example":
            if a.file.exists():
                raise Wrong("%s is there already; it is not replaced" % a.file)
            a.file.write_text((HERE / "example-flows.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("Wrote %s" % a.file)
            return 0
        d = load(a.file)
        found = check(d)
        for x in found:
            print("%s  %s  %s" % (x["code"], x["where"], x["finding"]))
        print("%d use cases, %d screens: %s" % (len(d["cases"]), len(d["screens"]), "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            folder = a.out or a.file.with_suffix("")
            folder.mkdir(parents=True, exist_ok=True)
            for i, text in enumerate(parts(d), 1):
                (folder / ("%d.js" % i)).write_text(text, encoding="utf-8")
                print("Wrote %s (%d letters)" % (folder / ("%d.js" % i), len(text)))
        return 1 if found else 0
    except (Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/pages.py`

```python
#!/usr/bin/env python3
"""Turn a document into pages for a Figma design file: checks the content, divides what is too long, and writes the code that builds the pages. Standard library only, no network.

  python pages.py example strategy.json                an invented UX strategy in 14 pages, to begin from
  python pages.py check strategy.json                  what is too long, too small, without a picture or without a source
  python pages.py build strategy.json --out parts/     1.js, 2.js ...: run them one after the other with the tool that runs code in a Figma file

The kinds of pages and the form of the file stand in references/document-pages.md. It builds nothing itself and does not know whether a statement is true.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, re, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
NEEDS = {"cover": (), "statement": ("text",), "bars": ("items",), "line": ("x", "series"), "map": ("x", "y", "points"), "canvas": ("factors", "series"), "targets": ("items",), "tradeoffs": ("items",), "cards": ("items",),
         "choice": ("yes", "no"), "roadmap": ("lanes",), "tree": ("root", "branches"), "quote": ("text", "who"), "picture": ("caption", "points"), "table": ("head", "rows"), "journey": ("phases",), "blueprint": ("steps",)}
MOST = {"bars": ("items", 8, 12), "targets": ("items", 4, 6), "tradeoffs": ("items", 4, 6), "cards": ("items", 4, 4), "roadmap": ("lanes", 4, 3), "tree": ("branches", 5, 3), "table": ("rows", 6, 10), "journey": ("phases", 5, 3), "blueprint": ("steps", 5, 3)}   # list, most on a slide, most on an A4 page
FIELDS = {"bars": ("items", ("label", "value")), "targets": ("items", ("label", "from", "to")), "tradeoffs": ("items", ("left", "right", "at")), "cards": ("items", ("title",)), "roadmap": ("lanes", ("name", "items")), "tree": ("branches", ("label",)),
          "journey": ("phases", ("name", "feels")), "blueprint": ("steps", ("name",)), "map": ("points", ("name", "x", "y")), "line": ("series", ("name", "values")), "canvas": ("series", ("name", "values"))}
CELL = {"journey": 14, "blueprint": 11, "table": 12, "tree": 9, "roadmap": 14, "cards": 24}                             # most words in one cell
WORDS_IN = {"text", "title", "label", "does", "pain", "chance", "customer", "front", "back", "support", "why", "note", "caption", "name", "left", "right", "who", "root"}
BELOW = ("statement", "bars", "line", "map", "canvas", "targets", "tradeoffs", "cards", "choice", "roadmap", "tree", "quote", "table")         # may stand below another part on an A4 page
PICTURED = set(NEEDS) - {"cover", "statement", "quote", "table", "choice"}
FIGURE = re.compile(r"\d+(?:[.,]\d+)?\s?%|\b\d+ (?:of|in|von|trên) \d+\b", re.I)


class Wrong(Exception):
    pass


def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))
    return valid(d)


def valid(d):
    if not isinstance(d, dict) or not d.get("name") or not isinstance(d.get("pages"), list) or not d["pages"]:
        raise Wrong('the file needs "name" and a list "pages"')
    if d.setdefault("format", "slide") not in ("slide", "a4"):
        raise Wrong('format is "slide" (1920 x 1080) or "a4" (1240 x 1754)')
    for i, p in enumerate(d["pages"], 1):
        more = p.get("also", []) if isinstance(p, dict) else []
        if more and (d["format"] != "a4" or not isinstance(more, list) or len(more) > 2 or p.get("kind") == "cover"):
            raise Wrong('page %d: "also" holds one or two further parts, on A4 pages only' % i)
        if any(not isinstance(x, dict) or x.get("kind") not in BELOW for x in more):
            raise Wrong("page %d: below another part may stand %s" % (i, ", ".join(BELOW)))
    for i, p in [(i, x) for i, p in enumerate(d["pages"], 1) for x in [p] + (p.get("also", []) if isinstance(p, dict) else [])]:
        kind = p.get("kind") if isinstance(p, dict) else None
        if kind not in NEEDS:
            raise Wrong("page %d: kind must be one of %s" % (i, ", ".join(NEEDS)))
        for k in ("title",) + NEEDS[kind]:
            if not p.get(k):
                raise Wrong('page %d (%s): "%s" is missing' % (i, kind, k))
        if kind in FIELDS:
            name, need = FIELDS[kind]
            for x in p[name]:
                for k in need:
                    if not isinstance(x, dict) or x.get(k) is None:
                        raise Wrong('page %d (%s): every entry of "%s" needs "%s"' % (i, kind, name, k))
        if kind in ("line", "canvas"):
            n = len(p["x"] if kind == "line" else p["factors"])
            for x in p["series"]:
                if len(x["values"]) != n:
                    raise Wrong('page %d (%s): "%s" has %d values for %d places' % (i, kind, x["name"], len(x["values"]), n))
        if kind == "line" and len(p["x"]) < 2:
            raise Wrong("page %d (line): two points at least" % i)
        if kind == "table" and any(len(r) != len(p["head"]) for r in p["rows"]):
            raise Wrong("page %d (table): a row has not as many cells as the head" % i)
        if kind == "bars" and not max(x["value"] for x in p["items"]) > 0:
            raise Wrong("page %d (bars): one value above 0 at least" % i)
    return d


def divide(d):
    """The same document with long pages divided; nothing is made smaller."""
    d, out = copy.deepcopy(d), []
    for p in d["pages"]:
        if p["kind"] not in MOST or p.get("also"):
            out.append(p)
            continue
        name, slide, a4 = MOST[p["kind"]]
        most, rows = a4 if d["format"] == "a4" else slide, p[name]
        parts = -(-len(rows) // most)
        size, more, at = len(rows) // parts, len(rows) % parts, 0                       # evenly: 6 become 3 and 3, not 5 and 1
        for i in range(parts):
            n = size + (i < more)
            out.append(dict(p, **{name: rows[at:at + n]}, title=p["title"] + (" (%d/%d)" % (i + 1, parts) if parts > 1 else "")))
            at += n
    d["pages"] = out
    return d


def texts(x, key=""):
    """(name of the field, text) of everything that is read on a page"""
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in ("kind", "also", "source", "icon", "touch", "fail", "wait", "basis", "unit"):
                yield from texts(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from texts(v, key)
    elif isinstance(x, str):
        yield key, x


def check(d):
    out, count = [], lambda t: len(t.split())
    say = lambda i, code, text: out.append({"page": i, "code": code, "finding": text})
    pages = d["pages"]
    flat = [(i, x, p) for i, p in enumerate(pages, 1) for x in [p] + p.get("also", [])]
    for i, p, whole in flat:
        kind, all_text = p["kind"], list(texts(p))
        if count(p["title"]) > 16:
            say(i, "PAG-02", "title with %d words; 16 at most, one statement" % count(p["title"]))
        limit, total = {"journey": 170, "blueprint": 170, "table": 130, "tree": 110, "roadmap": 110}.get(kind, 85) * (1.3 if d["format"] == "a4" else 1), sum(count(t) for k, t in all_text if t != p["title"])
        if total > limit:
            say(i, "PAG-03", "%d words beside the title; about %d fit and are read" % (total, limit))
        cell = CELL.get(kind)
        if cell:
            for k, t in all_text:
                if count(t) > cell and t not in (p["title"], p.get("note")):
                    say(i, "PAG-03", "'%s...' has %d words; %d at most in one field here" % (" ".join(t.split()[:4]), count(t), cell))
        if whole.get("also") and kind in MOST and len(p[MOST[kind][0]]) > MOST[kind][2]:
            say(i, "PAG-03", "%d entries in a part that shares its page; give it a page of its own" % len(p[MOST[kind][0]]))
        if kind == "table" and len(p["head"]) > (6 if d["format"] == "slide" else 4):
            say(i, "PAG-04", "%d columns: divide, or show what matters as a picture" % len(p["head"]))
        if kind == "map" and len(p["points"]) > 9:
            say(i, "PAG-03", "%d points; nine at most can be told apart" % len(p["points"]))
        if kind == "canvas" and (len(p["factors"]) > 8 or len(p["series"]) > 4):
            say(i, "PAG-03", "eight factors and four lines at most")
        if kind != "cover" and not (p.get("source") or whole.get("source")) and (kind in ("bars", "line", "targets", "map", "canvas", "quote") or any(FIGURE.search(t) for _, t in all_text)):
            say(i, "PAG-05", "a number, a comparison or a quote without source")
        if kind == "journey" and any(x.get("basis") not in ("researched", "assumed") for x in p["phases"]):
            say(i, "PAG-05", "a phase does not say whether it is researched or assumed")
    inner = [p for _, p, _ in flat if p["kind"] != "cover"]
    tables, pictured = sum(p["kind"] == "table" for p in inner), sum(p["kind"] in PICTURED for p in inner)
    if tables > 1 and tables * 5 > len(inner):
        say(0, "PAG-04", "%d of %d pages are tables; one in five at most" % (tables, len(inner)))
    if len(inner) > 3 and pictured * 2 < len(inner):
        say(0, "PAG-04", "only %d of %d pages carry a chart, a map or a picture" % (pictured, len(inner)))
    if d["format"] == "slide" and len(pages) > 20:
        say(0, "PAG-06", "%d pages: what is not needed for the decision goes into an appendix of its own" % len(pages))
    return out


def parts(d):
    """The code for Figma, in as many parts as the size of one call asks for."""
    code, pages, out, first = (HERE / "figma_pages.js").read_text(encoding="utf-8"), d["pages"], [], 0
    code = "\n".join(l for l in code.split("\n") if not l.startswith("//"))
    while first < len(pages):
        for last in range(len(pages), first, -1):
            some = dict(d, pages=[p if first <= i < last else {} for i, p in enumerate(pages)], upto=last)
            text = code.replace("/*DECK*/null", json.dumps(some, ensure_ascii=False, separators=(",", ":"))).replace("/*FROM*/0", str(first), 1)
            if len(text) <= SIZE and last - first <= 15:
                break
        else:
            raise Wrong("page %d alone is too large" % (first + 1))
        out.append(text)
        first = last
    return out


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    a = ap.parse_args()
    try:
        if a.job == "example":
            if a.file.exists():
                raise Wrong("%s is there already; it is not replaced" % a.file)
            a.file.write_text((HERE / "example-pages.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("Wrote %s" % a.file)
            return 0
        d = divide(load(a.file))
        found = check(d)
        for x in found:
            print("%s  %s  %s" % (x["code"], "page %d" % x["page"] if x["page"] else "document", x["finding"]))
        print("%d pages, %s: %s" % (len(d["pages"]), "1920 x 1080" if d["format"] == "slide" else "1240 x 1754", "%d findings" % len(found) if found else "no finding"))
        if a.job == "build":
            folder = a.out or a.file.with_suffix("")
            folder.mkdir(parents=True, exist_ok=True)
            for i, text in enumerate(parts(d), 1):
                (folder / ("%d.js" % i)).write_text(text, encoding="utf-8")
                print("Wrote %s (%d letters)" % (folder / ("%d.js" % i), len(text)))
        return 1 if found else 0
    except (Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
