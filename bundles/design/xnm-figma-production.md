# xnm-figma-production

> Build, change or check a design in Figma as real layers: automatic layout, named layers, editable text, components with properties, variables, styles, prototype links, with proof of what was written, or a hand-over when Figma cannot be written. Use for put this into Figma, what can the Figma connection here do, change this in our file, is this file editable or ready for developers, what was detached, clean this file up; also documents in Figma (strategy, findings, journey map, blueprint) as slides or A4 pages for PDF, and the UX flows of a feature as numbered pages with real screens (wireflow). Not for the look (xnm-art-direction), organising a library (xnm-design-library-structure), checking against a design system (xnm-design-system-lint), an HTML prototype (xnm-figma-to-prototype) or only the texts in a frame (xnm-figma-english-editor).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Figma Production

Use when a design has to live in Figma so that somebody else can go on with it. A frame is good when a colleague can change a text, a colour or a width without repairing the rest.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-figma-production.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## First: what can be done here
Look at the tools that are really there and sort them by `references/connection.md`. Say in one line what follows: **write**, **read only** or **none**. A tool's name in a skill or in memory is no proof that it is here.

"Is it ready for developers", "check the structure", "clean it up", points for the file: `references/production-ready.md`. With pictures only, nothing is said about layout, components, variables or names.

| Connection | Do |
|---|---|
| Writes layers | Build or change, then read back |
| Reads only | Check, measure, and hand over the changes: `references/without-writing.md` |
| None | Hand over; ask for an export or pictures if the present state matters |

**A document, not a screen** (strategy, findings, roadmap, journey map, blueprint, spec, notes): results of research and reviews go out as an HTML report (`report.md` in the references of `xnm-presentation-website`) unless Figma, slides or PDF were asked for. In Figma it stands on pages of one size, slide or A4, with main text of about 20 for a report and 32 for a projected deck, always in the one look of that page, and a picture before a table; a review shows each larger finding before and after. Rules, 18 kinds of pages and the script: `references/document-pages.md`. Open it before the first page is drawn, also when another skill sent you here. **Results of a review or an audit in Figma:** `references/review-deck.md` and `scripts/review_deck.py`, always, so that every review looks and reads alike.

**The flows of a feature** (wireflow, screen flow, flow for developers): a document of numbered pages of one width, with cover, a history that writes itself and an overview, then one page for each use case: real screens, arrows from the control that is used, branches, states. Never one long flow, and one PDF at the end. Rules and script: `references/flow-pages.md`. For developers and testers it carries business rules, data, rights and acceptance criteria under one chain of IDs, gives test cases in Excel, is checked before the hand-over and marks what changed between two versions: `references/flow-specs.md`.

## Whose file
- **Writing needs a yes for this file.** "Build it in Figma" with a link is a yes for that file. Without a link: a new file, and the question which team it belongs to when there are several.
- An existing file: read `references/changing.md` first. What was not named stays as it is.
- Never: write into a library that others use, publish, merge a branch, delete pages, or touch comments, unless that was asked for in these words.

## The look, before and after
This table goes into the hand-over, filled in. Load each **before** the action beside it; "not run" needs its reason.

| Load | When | Ran? | What came out |
|---|---|---|---|
| `references/review-deck.md` | before the results of a review go into Figma | | the example deck, each kind of page |
| `references/document-pages.md` | before the first page of a document | | format, pages with a picture |
| `visual-gate.md` of `xnm-visual-design-review` | before the first screen (parts 1 and 2) and after building (part 3) | | the three lines; the gate in one line; what was corrected |
| `references/new-in-system.md` | before a new function in a system that is there | | the ideas compared, what is new and why |
| `sound-haptic.md` of `xnm-figma-to-prototype` | only when the brief, the specification or the present product has a sound or vibration at a moment of these screens; otherwise this row is left out | | the cues, and where each is marked |
| `imagery-and-motion.md` in the references of `xnm-art-direction` | only when a photograph, illustration or larger movement is chosen or made; otherwise this row is left out | | where each comes from, what is still open |
| `xnm-design-system-lint` | after building with a system | | values that are not from it |

This skill makes sound layers, not a good screen: that comes from `visual-gate.md` of `xnm-visual-design-review`, the same for Figma and HTML. A design system does not answer it; how a new function keeps to one and is still the best page: `references/new-in-system.md`. Not installed: do it by hand, and say so. The answer names what ran.

## Process
1. **Read what is there:** pages, components, variables, styles, how layers are named. With a system: use its parts; search the connected libraries before drawing a button. **List its text styles and colour variables before the first layer and use only those:** every text gets a style, every colour a variable; a size or colour the system lacks is a proposal to its owner. Sizes and contrast are settled by this, not by a later check. Without one: only as much system as the screens need, from `xnm-concept-to-system`.
2. **Try the typeface** with the language of the screens before anything is built: one line with its hardest letters and signs (stacked accents, long s, currency signs, other scripts), looked at in a picture. Missing letters, or letters from another typeface: say so and propose one that has them; the team's choice stands.
3. **Plan in a few lines:** screens, sizes, components, variables, pages. As many pages as the work has; one page is fine. No page for a cover, archive or notes nobody asked for.
4. **Variables and styles first,** then components, then screens from instances: `references/building.md`. If `token_tool.py export --to figma` of `xnm-design-tokens` wrote a plan, follow it.
5. **Build in steps that can be repeated,** each giving back the IDs it made. After an error look at what is there before trying again; a half-made step is finished or taken out, not built twice.
6. **Read back.** Run `scripts/figma_read.js` in the file with the tool that runs code, save the answer, then `python scripts/figma_qa.py check reading.json --wants frames=4,components=6`. A large page comes in several answers: while `next` is not empty, run it again with `ROOTS` = `next` and name all files behind `check`. A reading with something left to read is not complete.
7. **Look.** A picture of every screen, taken from the file, beside the source; then the gate. Structure can be right and the screen wrong, and the other way round.
8. **Try it:** a text twice as long, a wider frame, the other theme, on a copy that is removed afterwards. That shows more than any list.
9. **Correct** in the component or variable, not on the instance. Three rounds at most, the rest is listed.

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
| FGP-10 | A document stands on pages (1920 × 1080 or A4; a page of a report may be higher, never lower), never in one long frame; nothing is made smaller than its format says. Flows: one page for each use case, 1920 wide, as high as it needs |
| FGP-11 | A screen that is new or arranged anew is directed and arranged before it is built and goes through the gate after: `visual-gate.md` of `xnm-visual-design-review`; the answer says what ran, or that nothing did |
| FGP-12 | One theme through a flow, chosen from the scene; the other theme stands as pairs in a part of its own. Before the hand-over the theme (variable mode) of every frame is read and the odd one named |
| FGP-13 | Every prototype link is read back: which layer carries it, how large it is, where it leads. A link found by its text alone can sit on another layer with the same word |
| FGP-15 | Sound and vibration stand beside the screens and on a page of their own if and only if the design asks for them: `sound-haptic.md` in the references of `xnm-figma-to-prototype` |
| FGP-14 | New screens and finished ones look like one product: colours, theme, type, corners, bars, density and icons were compared by value, by the gate in `references/new-in-system.md`. What differs without a reason is corrected before the hand-over |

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
Icons as vector shapes, one component each. Photographs as image fills, with a name that says what is in them. Which picture, and where it comes from: `imagery-and-motion.md` in the references of `xnm-art-direction`. No picture yet: a calm stand-in in the right size and tone, its layer named as open, the finished prompt in the hand-over.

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

## From comments in the file
Read the open comments of the page with their place, also without being asked when the talk comes back to a file that was handed over; each gets a line: done, done another way, advised against, question. What is new, what stands at the pin and what has no line yet: `scripts/figma_comments.py` and `scripts/deck_look.js`, steps in `review-deck.md`. Resolving or answering in the file needs the user's yes. The whole loop: `topic-life.md` of `xnm-design-workflows`.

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
| New pictures in the file | a photograph or illustration made from a prompt | `generate_image`; `generate_vector_illustration` for simple shapes that stay editable | costs credits: ask first, by `making-pictures.md` in the references of `xnm-art-direction` |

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

Two usual results are not wanted: one long frame that is scrolled for minutes with letters of 12, and a stack of pages that all look alike, title, table, text. Nobody can point into the first, nobody remembers the second.

**Contents:** Which format · One look for every deck · Rules · Cover, title, logo · Four kinds of page, four looks · Which picture · A design review on pages · With the script · A document that is already there · As PDF

## Which format
| Format | For | Main text |
|---|---|---|
| **report**, 1920 wide, at least 1080 high, higher when its content needs it | read by each person on a screen, in Figma or as PDF: a design review, findings, a strategy, a spec. **Nothing said: this one** | 20 |
| **slide**, 1920 × 1080 | shown to a room or in a call, somebody speaks to it | 32 |
| **A4**, 1240 × 1754 | printed, filed | 32, which is about 15 pt on paper |

The small letters of a report leave room for large pictures, not for more text. It is no slide: before it is projected, build it anew as `slide`.

## One look for every deck
Research, strategy, roadmap, benchmark, review, in Figma, PowerPoint or any other slides: **the same cover, faces, colours, tables and foot**, so that what a team shows looks like one series. A template of the team changes the values, not the layout.

| Thing | Value on a page of 1920 |
|---|---|
| Faces | cover, titles, heads, large numbers in a serif (Source Serif 4); all else plain (Be Vietnam Pro). Not there: another serif and plain face that carry the accents of the language |
| Main colour `#0A6E78`, light one `#85CED1` | cover, bar on top, label, large numbers, and **the one thing a chart points out; everything else in it is grey** `#A9B2BE` |
| Neutral | text `#1F2632`, second text `#5B6573`, grounds `#F4F5F7`, lines `#DDE1E7`, head of a table `#2B3442` with white letters |
| Marks on a screen | `#DB2777` |
| Levels (critical, major, minor) | a shape and a colour each, the same on every page: red octagon, amber triangle, light round; what a level means is said once |
| Good, bad, not decided | a tick, a cross, "?" in a filled circle beside the word, in green, red, amber: told apart without seeing colour, also in print |
| Cover | filled with the main colour, thin rings on the right with one large number if there is one, title 124, cards for author and approver with name, role, department, and the mark of confidence |
| Page | bar 8 high, label in spaced capitals 20, title 50 semibold, 72 free at each side, logo at the top right |
| Foot | a thin line, name and department, "`<Company>` Confidential", source, page number in two digits |
| Mark | `XNM`, 11 high, pale, in the corner at the bottom right, below everything else; `"watermark": false` leaves it out. By hand or in PowerPoint the same |

| What it is | Built with |
|---|---|
| Results of a review or an audit | `review-deck.md`, `scripts/review_deck.py` |
| Everything else in a Figma design file | `scripts/pages.py`, below |
| PowerPoint, Google Slides, a Figma Slides file | these values and the rules of this page with the tool that is there; on slides of 13.33 inches a pixel here is half a point |

## Rules
| Code | Rule |
|---|---|
| PAG-01 | One width through the whole document. **A report page is 1080 high and grows when its content needs more; it never shrinks below 1080.** One table stays whole on one page. Pages of one row that end at different heights below 1080 look like a mistake. Slides and A4 have a fixed height; what does not fit goes onto a further page. One subject a page in every format: a high page is no place for a second subject |
| PAG-02 | Letters by format. **Report:** title 50 under a small label of 20, heads 26, main text 20, tables 18, source and page number 17. **Slide and A4:** title 52, main text 32, dense cells of a table or a map 24, source and page number 20. If it does not fit, words go or the page is divided. Letters are never made smaller. **Weights:** the title of a page semibold, heads and what has to stand out medium, running text regular, the title of the cover medium because its size is enough. Only a very large number may be heavy. Rank comes from size, colour and room |
| PAG-03 | One statement a page, and the title says it as a sentence ("Customers leave because of cooking, not because of price"). About 85 words on a slide, 110 on A4, 190 in a report; a map or a blueprint may carry more |
| PAG-04 | A picture before words: chart, map, journey, tree, screen. A table only where single values are looked up; one page in five at most, and in a review only behind the pictures |
| PAG-05 | Every number, comparison and quote has its source at the foot. What is assumed says so on the page |
| PAG-06 | The order leads to a decision: what is asked, why, the choice, what follows. What is not needed for it goes into an appendix |
| PAG-07 | "It exports as PDF" is said after one export was opened, or it is said that this was not tried |
| PAG-08 | **A finding stands beside its picture.** Each larger finding of a review has a page with the screen before and after, side by side, the place marked on it, what it does to people and what was changed. A new screen without an old one: the screen, large, and one sentence why |
| PAG-09 | **The page is used.** On every page content reaches down to two thirds at least. Emptier: the picture grows, or two pages become one; no text is added to fill it |
| PAG-10 | **Nobody has to look anything up.** No codes and no numbers of findings in captions, titles or running text ("(findings 6, 10, 15)"). Say the thing itself in words and show it. Numbers and codes stand in the full list at the end |
| PAG-11 | **What kind of page it is shows before a word is read.** Finding, question, idea and limit each have a label above the title and a look of their own (below). A page whose purpose somebody has to ask about is built anew or goes |
| PAG-12 | **No two pages in a row with the same layout.** The layout comes from what is said: a gap is a flow with a hole in it, a contradiction two boxes with ≠ between them, a wrong word the word struck out beside the right one, a count a very large number. Picture left and three paragraphs right, page after page, is no design |
| PAG-13 | **Tables have lines between the columns** as well as between the rows, thin and light, a dark head with white letters that stands out, a line around the whole table, left and right too, and light grey stripes. **Where a row is coloured because it means something, no stripes:** two meanings of colour fight each other. Without them the eye slips into the next column |
| PAG-14 | **No dates that nobody gave.** No weeks, sprints, hours or people on a page unless they come from the team; what waits for what may stand there, because it is a fact |
| PAG-15 | **One family of colour.** The full main colour fills the cover and nothing else; inside it is for letters, lines and small marks. Used sparingly: grounds, lines and tables are white and neutral grey. No dark page, no large filled block and no second strong colour in between; red and amber only for what they mean |
| PAG-16 | **Pictures in one scale.** A part of a screen is shown in its screen, with the place marked, as wide as the other screens of the document (half the page or more). Cut out it stands beside that screen and not much larger than in it. A small part blown up next to small screens turns the importance round |
| PAG-17 | **Sentences people would say.** Written in the language of the document: English, unless the project is set up in another language or the user names one; not translated word by word and not shortened to notes: who does what, in full, with the same word for the same thing on every page. Read each title and each line aloud once; what one would not say to a colleague is written anew |

**On a wall** letters are read from far away: New York City's guide to slide decks asks for 24 points when a deck is projected, which is 48 px on a page of 1920. Main text of 32 suits a screen, a call and a PDF. For a hall take the large kinds (statement, bars, line, quote, cards), and show a journey map or blueprint one part at a time.

**The look is the team's.** Colours and font come from its design system or its own slide template. The main colour is one variable with its tints beside it, so that one change recolours the document; nobody named one: a deep, calm colour that the shown screens do not use themselves. A light colour of the year serves as the tone beside it, in its deep version as the main colour: white letters on the light one cannot be read. **Two faces at most:** for a scholarly or festive look a serif for cover, titles and large numbers, a plain face for everything small. Look at the accents of the language in that face before choosing. Is there a template with pages, or a deck it likes: take over its cover, title, foot, colours and type, never its content, names or logo.

## Cover, title, logo
- **Cover:** the whole page in the main colour, a very large title (at least twice the title of a page), one line on what it is about, version and date, two cards for author and approver, each with name, role and department, and one sign for the subject, such as the one number that matters in a circle. What nobody gave stays `<Name>`, `<Role>`, `<Department>`. **Foot of a page:** name and department of the author, standing out; "`<Company>` Confidential", or the mark the company uses, quiet; the page number; the source where there is one. The cover carries the mark too. A company nobody named stays `<Company>`. No title and no version there: both are on the cover.
- **Title of a page:** a thin bar of the main colour at the top edge, a label in capitals with wide spacing in the main colour, below it the title in semibold, 50 or larger. Always in the same place.
- **Logo:** no file from the team, no logo. A dashed box "LOGO" marks its place on the cover and at the top right. It is one component, so that it is filled in once. Never draw one or take one from the web.
- **Parts:** from about 12 pages on each part begins with a page of its own, and it does not look like the cover: **only the cover is filled with the main colour.** Light ground; on the left the number in the main colour, very large and heavy, the title in capitals or clearly larger than any other text there, and one sentence; on the right what the part holds, each with its page.

- **Room at the sides:** 72 on a page of 1920. More is given away; pictures and tables take the width.
- **Marks on a screen** (frames, numbers) have one colour in the whole document that the screen itself does not use, such as pink on a blue one, and the same number stands in the same colour beside its text.

## Four kinds of page, four looks
| Kind | Seen at once by | Holds |
|---|---|---|
| **Finding** | white ground, one large picture or diagram, the place marked | what is wrong, what it does to people, the wanted state beside it |
| **Question** | a list grouped by subject, the subjects in tinted fields on the left, numbers in circles | the question, the department that can answer it, what waits for it. More than four equal cards are hard to read |
| **Idea** | a light grey ground, white cards, each with a large number, a head and a sketch of today and proposal. The strongest one or two are large, the others small: five equal columns convince nobody | what gets better; "not tried with people" where that holds |
| **Limit** | grey ground, dashed frame, a title such as "This report does not say anything about ..." | what was not judged, large, and why, under it, as easy to read as anything else. A limit that belongs to one finding stands at that finding instead |

A full-size screen with numbered places early in the document, each number with four words beside it, shows more than a page of totals.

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
| What was wrong and what it is now | `compare` |
| A voice, a screen, three or four things side by side | `quote`, `picture`, `cards` |
| Values that are looked up | `table` |

Nothing measured: no `bars` and no `line`. A `map` or `canvas` from the team's own judgement says so in its source.

## A design review on pages
**In a Figma file there is a ready way: `review-deck.md`** with `scripts/review_deck.py`, one look and one order for every review. What follows holds for other documents and by hand.

It is read like a presentation of a design, not like a test record.

| Page | Holds |
|---|---|
| 1 | The conclusion in two sentences, what is good and stays, the new design as one large picture |
| 2 to 4, at most 6 | One larger finding each, as `compare`. Several findings with one cause share a page |
| next | The new way through: the screens in order, each with one line on what is better for the person |
| next | What has to be decided, by whom |
| Appendix | The full list with levels and codes, what was checked, what could not be judged |

The screens are real: copies of the frames in the file, or exports. The pages carry no more than the reader needs to agree or object; whoever repairs works from the appendix or the tracker.

| Weak | Strong |
|---|---|
| Nine pages, eight of them tables | Three pairs of screens, then one table at the end |
| Under a screen: "Filter improved. (findings 3, 8, 12)" | Under a screen: "The filter stays while the list moves; before, people scrolled back up to change it" |
| A plan with weeks that nobody asked for | The questions that are open, with what waits for each |
| Page after page of title, table, text | A cover, a screen with five marked places, a flow with a hole, a list at the end |
| A small part blown up to a third of the page, the whole screens as thumbnails | Every screen 850 to 1100 wide, the place marked in it |
| "No confirmation step noted" | "The document does not say whether people have to confirm" |
| A table above, the lower half empty | Two screens of 850 wide, two lines under each |

## With the script
Needs a connection that runs code in the file, and a yes for this file.
```
python scripts/pages.py example strategy.json      an invented strategy in 14 pages: change it or read its form
python scripts/pages.py check strategy.json        too long, too full, no picture, no source
python scripts/pages.py build strategy.json --out parts/
```
Run the parts in order in the same file; each is one call. They make a page of their own, named like the document, with real layers, colour variables, text styles, one component for the foot and PDF as export of every frame. A page of that name with something on it is not touched.

What comes back as `over` does not fit: shorten or divide and build again. `empty` names pages that are used by less than two thirds. Then **look at every page**: whether a line cuts a word and whether the statement is right is seen, not computed.

`compare` has `before` and `after`, each with `caption` and, best, `node`: the ID of a frame in the same file, which is copied into the page at the right size (the original is not touched). `marks` are places on it from 0 to 1: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`. `points` (three at most) say what it does to people and what changed. `picture` takes `node` and `marks` too. Without `node` a marked empty place is drawn; what comes back as `no_picture` still needs one. On any page `label` is the line above the title and `role` its kind: `finding`, `question`, `idea` or `limit`. `"about": "review"` in the file checks the pages against the order above.

On the cover `author` and `approver` take `name`, `role`, `department`; `number` takes `value` and `label`. **The file:** `name`, `format` (`report`, `slide` or `a4`; without it `report`), `author`, `department` and `classification` (for the foot; without it "`<Company>` Confidential"), `title_font` and `font` (without them the two faces above), `colors` (`primary`, `second`, `tint`, `muted`, `head`, `mark`, `ink`, `soft`, `line`, `good`, `bad`; without them the look above), `logo` (`color` and `white`: hashes of pictures uploaded before), `words` (the fixed words in the language of the document) and `pages`. Each page has `kind`, `title`, `source` and the fields that the example shows. Lists that are too long are divided evenly; a table in a report stays whole. On A4 one or two smaller parts may stand below the first: `"also": [{"kind": "bars", ...}]`.

**Without a connection that writes:** give the pages as text, title and picture of each, or a deck in the form that was asked for. Do not say that something is in Figma.

## A document that is already there
`scripts/deck_look.js` looks over the pages of any deck for texts that touch, leave their box or are covered, after building and after each change ("After building" in `review-deck.md`). `scripts/figma_document.js` reads the frames of a page in the file and names what is too long, too small, too full, too empty, cut off, without a picture, or full of codes. Set `READ` to `slide` when it is projected. Letters inside copied screens are not counted. It changes nothing. Then propose the pages; the old frame stays until somebody says that it may go.

## As PDF
In Figma: menu File, "Export frames to PDF", for all frames of the page. The names begin with 01, 02 …; look at the order of the finished file before it is sent.

**Sources:** letters for a projected deck: NYC Mayor's Office for People with Disabilities, "Accessible Slide Decks" (24 points, one idea a slide, little text). The other sizes, the number of words, "one table in five" and the order of a review are our own rules.

---

## File: `references/flow-pages.md`

# The flows of a feature in Figma

For "document the UX flow", "wireflow", "screen flow for the team", "flow for developers". A feature is told use case by use case, as a document of numbered pages of one width: cover, history, overview, then **one page for each use case**. It is never one long line of screens for the whole feature.

**Contents:** Rules · What each reader opens · The pages · Several displays · History · PDF · Making it · The file

## Rules
| Code | Rule |
|---|---|
| FLW-01 | **One use case, one page.** A use case ends with a result the person came for. At most 6 phone screens (4 wide ones) on the main path. A result reached on the way is a use case of its own; steps that several use cases take (signing in, paying) are a shared part, drawn once and linked |
| FLW-02 | **An overview comes first:** one page with the use cases by phase, their ID, status and size, each linked to its page. At most 12 use cases, 5 phases, 4 in a phase; more is more than one feature |
| FLW-03 | The page of a use case begins with who does it, what starts it, what is needed before and when it is done. Its name is a verb with its object |
| FLW-04 | The main path runs in one row from left to right. Other ways (A1, A2) and errors (E1, E2) stand beside or below it, each in a field of its own that names the step it leaves; under that step stands the ID of the branch. From 4 screens on a branch becomes a use case and is linked |
| FLW-05 | Every branch says where it goes: back to a step, on to another use case, or the end. A use case with a request to a service has at least one error; if nothing can go wrong, it is said why |
| FLW-06 | An arrow begins at **the control that is used**, which is outlined, and carries the action in 6 words or fewer. What the system does alone is dashed and begins at no control. The condition of a branch: 14 words at most |
| FLW-07 | What developers need and no arrow shows (states, limits, what is kept) stands in tables below the screens. Notes for building: 5 at most |
| FLW-08 to 13 | The flow as a specification: rules, data, rights, criteria, open questions, hand-over. In `flow-specs.md` |
| FLW-14 | **Every document has a cover and a history.** The cover names version, status, date, author and who approved it. Each version has a row in the history that says in a few words what changed; the script writes it |

## What each reader opens
| Reader | Opens | Finds |
|---|---|---|
| Who decides | cover, history, overview | which use cases there are, how far each is, what belongs together |
| Design team | the path and the branches of a use case | real screens in order, the control, where each branch goes |
| Developers and testers | the same, and the tables below them: rules, data, states, acceptance criteria | what must hold, every state with its condition, what is tested. Test cases come as an Excel file |

Asked for one reader only: make that part, name the others in one line.

For developers and testers the flow is their specification: set `"spec": true` and follow `flow-specs.md`.

## The pages
- **One Figma page for each feature, and on it one page (frame) for each use case,** all in one row from left to right: `01 Cover`, `02 History`, `03 Overview`, `04 UC-01 Book a room`. A use case is not cut into several pages; one that gets too long is two use cases.
- **Every page is 1920 wide.** The height follows the content and is at least 1080, so the PDF has one width and nothing is made smaller to fit. Margins 72.
- **Letters:** title 36, headings 24, text and tables 18, labels and foot 16; the lead line 22. That reads well on a laptop and on a 25-inch screen when the page fills the width, and leaves the room to the screens. Larger letters only waste it.
- **Foot of every page:** topic and kind of document on the left, version, date and remark in the middle, `Page 4 of 8` on the right. The cover has none.

| Page | Holds |
|---|---|
| Cover | topic, goal, version, status, date, author, approval, size; contents with page numbers, each a link |
| History | a row for each version, newest first; below it what changed since the version before, old beside new |
| Overview | use cases by phase; then rights, states of the object, open questions, the look before the hand-over |
| `UC-01` and each other use case, from top to bottom | who, trigger, before, result, if it fails, beside the notes for building; the main path with its key; the other ways, beside a short path or below it; rules, data, states and acceptance criteria as tables |

Up to 5 phone screens or 2 wide ones stand in a row. A longer path goes on in a second row that begins with the last screen of the first. Branches stand 4 screens in a row.

- **Horizontal** for screens side by side. A diagram of boxes and decisions without screens stays upright: `xnm-interaction-flow-design`.
- **Colour means one thing:** blue what the person does, dark dashed what the system does, dark solid another way, red dashed what goes wrong. The line and the letter A or E say the same without colour. A key stands beside the main path.
- **No arrow back across the page.** "Back to step 2" stands under the last screen of the branch.
- **Screens stand once** as components or as the frames of the design; the pages show copies. **Every screen is shown whole,** with its bars and what lies behind. A dialog or a card stands at its place and in its size on the screen it covers; never the dialog alone. If its words get too small, it stands a second time, larger, beside the whole.

## Several displays or devices at once
A phone and a door display, a till and a card reader, a watch and a phone: give the use case `lanes` (one for each display, one with `"words": true` for sound or voice) and `moments` as columns, at most 4, 3 of them in a row; 2 in a row when a display is more than twice as wide as high, so that the whole display can still be read. The displays keep their own proportions; the script reports a screen that is only a part of one. Read downwards it says what everything shows at the same moment; read across, what changes. Branches are then cards in words: what every display does.

## History that writes itself
1. Raise `version` and `date` in the file, change the content, add the reason under `why`.
2. `build` compares with the version before, writes one row into `history` (what was changed, new, removed, by whom, which tests to run again), adds the list of changes to the page of the history and marks the parts.
3. It keeps a copy of every version in `<file>-versions/` next to the file. Keep that folder with it; without it there is nothing to compare.

Building the same version again changes its own row and adds none. Words of your own: write them in the row and take `"auto"` out, then it is left alone. The version before lies elsewhere: `--since old.json`.

## PDF
Open the Figma page of the feature and take File, Export frames to PDF. All pages come into one file. Figma orders frames from top left to bottom right, so the row on the canvas is the reading order: do not move pages, and put nothing else on that Figma page. The drawn screens stand on another one for this reason. Look once at the order and the number of pages in the PDF; both are printed in the foot.

## Making it
1. Read the use cases, or write them first (`xnm-use-case-writer`); a flow without its use cases is asked for in one line, or proposed and marked as a proposal.
2. Take the screens there are. No screens yet: sketches from the parts below, marked as sketches in the foot of every page. Nothing invented is shown as the product.
3. Write the file and check it. Every finding is solved in the content, by dividing, never by smaller letters.
```
python scripts/flows.py example flows.json
python scripts/flows.py check flows.json
python scripts/flows.py build flows.json --out parts/
```
4. Run `parts/1.js`, `2.js` … in order with the tool that runs code in the file. They write into a Figma page named after the feature and stop if it has content already; the screens stand on a second page, `Screens`. The answer names every page with its ID; `over` lists what does not fit, `missing` the controls that were not found by name. Both must be empty.
5. Look at a picture of every page: does each arrow leave the right control, is any label on a screen, is a branch without a way on? Then follow the links of the cover and the overview.

**Arrows are drawn lines.** A design file has no connectors for tools that write by code. If a screen is moved or changed, the arrows do not follow: change the file, build again on a new page, and take the old one out after a yes. In an existing flow page change only what was named.

**Without a connection that writes:** hand over the checked file, the parts and the rules above; say that nothing is in Figma yet.

## The file
`example` writes a full one. In short:

| Field | Holds |
|---|---|
| `name`, `title`, `goal`, `version`, `date`, `remark` | name of the topic, headline, and what stands in the foot of every page. Say in `remark` if it is a proposal or invented |
| `watermark` | `false` leaves out the small pale `XNM` in the corner of each page |
| `author`, `approved`, `status` | for the cover. Nobody has approved it: leave `approved` out, the cover says so |
| `history` | written by the script, see below |
| `device` | `w`, `h` of the screens. Wider than high: wide columns |
| `words`, `colors`, `font` | other language for the fixed words (`WORDS` in the script), the team's colours, its font |
| `screens` | key: `name` and either `node` (ID of a frame or component in this file) or `ui` (a sketch); `w`, `h`, `zoom`, `dark`, `mid` where they differ |
| `cases` | `id`, `name`, `phase` or `shared`, `status`, `goal`, `actor`, `trigger`, `before`, `result`, `notes`, `leads` |
| `main`, and `screens` of a branch | steps: `screen`, `tap` (**name of the layer** of the control), `does`; `system: true` when nobody taps |
| `branches` | `id`, `kind` (`alt`, `error`), `from` (step), `tap`, `when`, `screens`, `to` (step, use case or `end`), `then` for other words |
| `states` | rows of four: screen, when, what it shows, what follows |
| `lanes`, `moments` | in place of `main`, for several displays; branches then have `shows` in words |

Parts of a sketch (`k`): `bar`, `head`, `text`, `value`, `field`, `button` (`kind`: main, second, off, busy, bad, link), `rows`, `chips`, `pic`, `done`, `note` (`tone`: good, bad), `side`, `push`, `sheet`. For a whole wide screen: `map` (fills it; `route`, `mark`), `strip` (a bar over the full width, `at`: top, bottom), `card` (a panel over the rest, `at`: left, middle, right; `w` as a share of the width). In a sketch `tap` is the text of the part.

Rules, data, rights, criteria, object states, open questions, screen IDs and other ways out: the fields in `flow-specs.md`.

## Sources
Arrows that start at the hotspot: [NN/g, Wireflows](https://www.nngroup.com/articles/wireflows/). It allows to show only the changed part of a large screen; here the whole stays, because who builds it must see where the part stands. It also says that wireflows suit screens that change, less a site of many static pages. A main path of 3 to 9 steps, and taking complex parts out into use cases of their own: [A. Cockburn, Writing Effective Use Cases, draft](https://kurzy.kpi.fei.tuke.sk/zsi/resources/CockburnBookDraft.pdf). Working in parts that are each of value: [I. Jacobson and others, Use-Case 2.0](https://queue.acm.org/detail.cfm?id=2912151). The order of the pages in a PDF: [an answer in the Figma forum](https://forum.figma.com/ask-the-community-7/figma-project-export-pdf-page-order-issue-16242), not the manual, so look at the result. The other numbers here (width of page and size of letters, words, screens in a row, 6 screens, 12 use cases) are our own judgement.

---

## File: `references/flow-specs.md`

# A flow as a specification for developers and testers

For "specs on the flow", "business rules on the screens", "test cases from the flow", "what does this rule touch", "is this ready to hand over", "what changed since the last version". The pages come from `flow-pages.md`; here is what is added when people build and test from them.

One file holds it all, so the pages, the test cases and the list of changes cannot say different things. Correct the file, not one of its copies.

## Rules
| Code | Rule |
|---|---|
| FLW-08 | **A rule stands once,** with an ID, one sentence and its source. The use case says at which step or branch it applies and what happens if it is broken. A rule nobody has agreed to is marked as proposed. Who may do what is a table: use cases by role |
| FLW-09 | **Every main path, branch and rule has a criterion:** given, when, then, and what it proves. One criterion, one result that can be seen. A limit gets two: just inside and just outside |
| FLW-10 | **What is not known is an open question** with the one who decides. It is never filled with a likely number. An object that lives longer than one screen (a booking, an order) has its states on one page |
| FLW-11 | Every button leads somewhere: used in a flow, or named under `exits` with its target. The last screen of a path has a way on |
| FLW-12 | Before the hand-over questions are answered and proposed rules agreed. Until then the cover says draft |
| FLW-13 | Screens of a hand-over are the design (`node`), not sketches |

**IDs never change and are never used again:** `UC-01`, `S-01` for a shared part, `A1` and `E1` in their use case, `BR-01`, a screen ID of the team (`BK-03`), `AC-01` in its use case. The test follows from the criterion: `UC-01` with `AC-02` is `TC-UC-01-02`. What goes keeps its number, and the number stays empty.

**What the files do not hold is not invented.** Requests to a server, their addresses and answers, measured times: only from the user's own documents. Without them the page says what the person sees, for example "no answer after 10 seconds", and the number has a source or is an open question.

## Where it stands
| On the page of | Tables |
|---|---|
| each use case, below the screens | rules with source, place and what happens if broken; fields with allowed values and the message; states; acceptance criteria |
| the overview | who may do what, and open questions; the states of the object with their moves; the look before the hand-over. Changes and history stand on the page before it |

The IDs of the rules stand above the step where they apply. No table stands between the screens.

## Fields
| Field | Holds |
|---|---|
| `spec` | `true`: the rules above are checked too |
| `roles`, and `rights` of a use case | names; role: `true` or a limit in words ("own bookings"). Where the state of a machine decides and not the person, use the states as columns and set the word `rights` to "When it can be used" |
| `rules` | `id`, `rule`, `source`, `proposed` |
| `rules` of a use case | `id`, `at` (steps or branches), `broken` |
| `data` of a use case | rows of four: field, needed, allowed values, message |
| `accept` of a use case | `id`, `given`, `when`, `then`, `proves` (`main`, a branch, a rule), `steps` if the way there is not the main path |
| `fail` of a use case | what holds if it does not end well |
| `open` | `question`, `who`, `cases`, `answer` |
| `object` | `name`, `states` (`name`, `final`), `moves` (`from`, `event`, `guard`, `to`, `case`) |
| `id`, `exits`, `buttons` of a screen | its ID; button: target; the buttons of a screen that comes from the design, so that they can be checked |
| `why` | ID: reason of the change with its source |

## Jobs
```
python scripts/flow_specs.py tests flows.json --out tests.xlsx --since old.json
python scripts/flow_specs.py trace flows.json BR-01
python scripts/flow_specs.py trace flows.json --out trace.json
python scripts/flow_specs.py handover flows.json
python scripts/flow_specs.py compare old.json flows.json
python scripts/flows.py build flows.json --out parts/
```
- **tests:** one test for each criterion, with the steps of the main path up to its branch, and one wrong value for each field. Sheets for tests, changes, trace, screens and what is open. Read every test once: steps are taken from the flow, so an unclear `does` gives an unclear step. Limits (59, 60, 61 letters) are criteria to write, the script does not find them.
- **trace:** what one ID touches. Ask it **before** a rule is changed, and say the answer: these screens, these tests. With `--out` it writes what `trace_check.py` of `xnm-spec-traceability` reads; use cases and rules are its requirements.
- **handover:** dead ends, buttons that lead nowhere, rules without a test, open points. It names the screens it could not look at. It says what is missing; ready or not is decided by a person. The full look at a design before the hand-over (accessibility, texts, consistency) is `xnm-review-summary`.
- **compare**, and `build` of a new version: new and changed parts are marked on cover, overview, screens and tables; the list of changes shows the removed ones as well, with the tests to run again. A reason that is not in `why` is written as not recorded, never guessed. How `build` finds the version before and writes the history: `flow-pages.md`.

What changed in the drawn screens themselves (position, size, wording in the design) is not in this file: `xnm-design-baseline` and `xnm-design-change-log`.

## What feeds it
Rules with several conditions: `xnm-business-rules-decision-model`. The life of an object: `xnm-state-machine-model`. Use cases in full: `xnm-use-case-writer`. A long specification with requirement IDs: `xnm-spec-writer`; the flow then names them under `req`. Where one of them exists already, take its IDs and words, do not write a second version.

## Sources
Given, when, then, and a result that can be seen from outside, not a record in a database: [Cucumber, Gherkin reference](https://cucumber.io/docs/gherkin/reference/). A test on each side of a limit is boundary value analysis, one of the black-box techniques of the [ISTQB Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level). The IDs, the pages and the look before the hand-over are our own arrangement.

---

## File: `references/new-in-system.md`

# A new function in a design system that is there

The new part has to look as if it had always been there, and be the best page in the product. Both come from the same work: the system gives the material, the design gives the idea. A page made only of existing parts is correct and forgettable; a page with a look of its own is a foreign body.

## What is fixed, what is open
| From the system, unchanged | Open, and worth the work |
|---|---|
| Colours, type, spacing, corners, icons, buttons, bars, themes | What stands first, how large, and what is left out |
| Places people know: where Back is, where messages come | The arrangement: the one large thing, the rhythm, the room around it |
| Words and names of the product | The picture: an illustration, a map, a chart, a real object made for this function |
| Warnings and their colours, always | The moment it is remembered by: arriving, finishing, turning a page |

## Way
1. **Look before drawing.** Open the three best finished screens of the product and name what makes them good: size of the largest thing, density, how pictures are used, how much is empty. The new part has to stand beside them.
2. **List what the function needs,** and next to each: part that is there · variant · extension · new. New only when the first three fail at the task, with the reason.
3. **Two or three ideas** that differ in what comes first and how it is told, all in the same system, each as one screen with real content. Not three colours. Rules: `xnm-art-direction`; arrangement: `xnm-visual-hierarchy-design`. Choose by the task and say why.
4. **Give the new parts the most care.** Drawn to the end, in the colours of the system, one light and one line for all; every state; both themes. A drawing carries something: place, progress, meaning. Decoration goes.
5. **Beside the originals.** One picture with an old screen on each side of the new one, same size. Can one tell which is new? By a wrong corner, grey or distance: correct it. By a better idea: right.
6. **Check:** values against the system with `xnm-design-system-lint`; the look with `visual-gate.md` of `xnm-visual-design-review`.
7. **New parts are a proposal** to whoever owns the system: name, reason, states, where else they could serve.

**Part of line 5 there. A new screen that looks like another product is not handed over.** Read these from two finished screens and from the new one, and compare values, not impressions:

| Read | Must |
|---|---|
| Ground, panels, text, accent; theme | be the same variables, in the same theme |
| Typeface, sizes, weights | come from the same steps; no size that stands nowhere else |
| Corners, lines, shadows, transparency | have the same values |
| Bars at the edge, Back, Close, main button | stand in the same place, same size, same part |
| Distances and density | lie between the calmest and the fullest finished screen |
| Icons and drawings | have the same line, weight and way of filling |

One line differs without a written reason from the task: correct it, then build on. Beauty never comes from leaving the system.

| Weak | Strong |
|---|---|
| A grid of equal cards, because the library has a card | One large picture of today's meal, the rest of the week small beneath it |
| New pastel tones brought in for friendliness | New tones inside the illustration only; the page keeps the colours of the system |
| "All parts from the library", nothing remembered | All parts from the library, one new drawing that explains the function at a glance |

Order and limits are our own judgement. That people expect a product to work like what they know: Nielsen Norman Group, usability heuristic 4, "Consistency and standards".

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

## File: `references/review-deck.md`

# A review as a deck in Figma

For the results of a review, an audit or a comparison of two design files that go into a Figma design file. One look and one way of telling, built by a script, so that two reviews made on two days look and read like one series.

**Contents:** The way · After building, and when remarks come · Order of the pages · How it is written · The look · A team's own template · Form of the file

## The way
1. Finish the review first: findings proved, joined, weighed. The deck invents nothing and repeats no list.
2. `python scripts/review_deck.py example deck.json`, then replace every word of the example by the content, in the language of the document (English, unless the project is set up in another language or the user names one), `words` too. Leave out pages that have nothing to say; repeat `screen`, `table` and `part` as often as needed.
3. Screens: `node` is the ID of a frame in the same file, which is copied at the right size; `hash` is the picture of a screen from another file, uploaded before with the tool that uploads pictures. `marks` and `pins` are places from 0 to 1.
4. `check` until nothing is found that is not meant. `build`, then run each part in order with the tool that runs code in a Figma file, on a new page. Nothing that is there is changed.
5. **Look over the pages** as the next part says, and at each as a picture: marks beside their place, empty halves. Then hand over the link and two sentences.

Without a connection that writes, or without Python: build the same pages by hand from this page and the example.

## After building, and when remarks come
**Look over the pages** after building, after each change and after a translation: run `scripts/deck_look.js` in the file, its first line filled in (`page`; for a template `template: true`). It changes nothing and names texts that touch or cover each other, leave their box or their page, places nobody filled in and wrong page numbers. Mend what is meant by nobody, run it again, then look at each page as a picture: taste and sense it does not see.

**Comments in the file are read without being asked:** each time the talk comes back to a deck that was handed over, and before it is called finished.
1. Save the answer of the tool that reads comments. `python scripts/figma_comments.py new comments.json --log log.json --pins pins.json` says what came since the last time. No Python: compare with your own last list.
2. Put the pins into `deck_look.js`: it says which page, and which words stand at the pin. "This is too close" is measured there, not guessed.
3. Mend it, and the same fault on every other page. Then one line for each: `python scripts/figma_comments.py answer log.json ID done "what changed"`, or `other`, `against`, `question`.
4. `check` names comments without a line; none may be left. Show the lines. Resolving or answering in the file needs the user's yes.

A remark that holds for more than this deck is a rule: offer to keep it for the next one. The log and the comments stay with the project.

## Order of the pages
| Page | `kind` | Says |
|---|---|---|
| Cover | `cover` | what was reviewed, the one number that matters, author and approver with role and department |
| Conclusion | `conclusion` | the answer in the title, count by level, three things in order of weight with their pages |
| At a glance | `overview` | one whole screen, four to six numbered places, four words each |
| A part begins | `part` | number, title, one sentence, what is in it with page numbers; from about 12 pages on |
| A finding | `screen`, `screens`, `table`, `contrast` | one finding a page, the serious ones first |
| Before and after | `beforeafter` | the same screen twice, large: as it is and as proposed, each changed place numbered on both, below it what the change does |
| Evidence | `charts` | one to four charts, the one that carries the title is the largest |
| What comes first | `priority` | nine fields: how much it hurts against how much of the design has to change; beside them the two to four to correct first |
| Questions | `questions` | what only the team can decide, by subject, with the department and what waits for it |
| Ideas | `ideas` | the two strongest large, the others small, each with today and proposal as a sketch |
| Limits | `limits` | what was not judged, and why |
| Appendix | `list` | every finding with level, a link that opens its place, and repair |

Which form for a finding: a rule is missing → `screen` with `gap` · one step too few or too many → `steps`, today and proposal · several places on one screen → `list`, numbers on the picture · behaviour differs by state → `screens` with a table · something is missing for some groups → `table` with a large number · the source says two opposite things → `contrast`. Never the same form twice in a row.

**Level of a finding:** `level` 1, 2 or 3 on its page, `{"text", "level"}` in the list, `levels: true` in a `stack` chart. 1 critical: people cannot go on, or are misled. 2 major: they lose time or make mistakes. 3 minor: they notice it. The conclusion says under each number what it means (`means`).

**Before and after:** the proposal is a real screen, not words: copy the frame, change what the finding asks for, give its ID. Cannot be drawn: `steps` with today and proposal instead.

**What comes first** is placed by what anybody can see in the design: a word or a value, one screen, a rule or several screens. Days and people are not there; the team says them.

| Chart | Answers |
|---|---|
| `bars` | which is the largest; `mark` the one that counts |
| `stack` | where they gather, and how serious they are there |
| `share` | how much of the whole; two to four parts |
| `line` | how it went over versions or time; the first series counts |
| `heat` | where two things meet: page and state, group and task |
| `change` | from today to the target |

A chart has a title that says what it shows, and its `source`; numbers nobody counted are not drawn. Fewer than three numbers: a sentence.

## How it is written
- **The title is the finding,** one sentence a colleague would say: "One tap gives a reserved book away", not "Return flow issue".
- **Full sentences, short ones:** who does what, what happens, whom it troubles. No notes, no word-by-word translation, the same word for the same thing on every page. Read each line aloud once.
- **Nobody asks "where is that?"** Each finding names its place as people see it in the file ("Flow v1.2 › Loans › Extend") and this name is a link that opens it: `links` beside the label, `from` under each statement, the column "Open in Figma" in the list. An ID of a frame is no place; nobody can look it up.
- **A page put into another language is looked at again:** longer words make a label run into the link beside it and a line run out of its box. Look for texts that touch each other or the edge.
- **Quote, do not describe:** the words of the source in quotation marks, in its language, with what they mean for the reader. "The change log says the opposite" tells nobody anything; "Extend removed" does.
- **Say what the document does not say as such:** "The flow does not say what the app checks first." Missing is not wrong.
- Under a picture stands what one sees there; beside it what is wrong and what would be right; below it who has to add what.
- A question is a question, with a question mark, and can be answered by one department.
- An idea names what people gain. "Not tried" stands in the label until somebody tried it.
- No codes and no numbers of findings except in the appendix. No dates, effort or people that nobody gave.

## The look
| Thing | Rule |
|---|---|
| Page | 1920 wide, at least 1080 high, higher when needed, never lower; 72 free at each side |
| Faces | titles and large numbers in a serif (Source Serif 4), all else in a plain face (Be Vietnam Pro); both carry Vietnamese accents. Page title 50 semibold, cover 134 medium, text 20 regular, heads medium |
| Main colour | the cover, the bar on top, labels, large numbers, arrows, the proposal. **Nowhere else:** grounds, lines and tables are neutral grey |
| Marks | frames and numbers on a screen in one colour the screen does not use (pink), the same beside the text |
| Red, green, amber | only for what they mean, and **never colour alone: a sign stands beside it**, a tick for good, a cross for bad, "?" for not decided. The script sets tick and cross by `tone`; `"sign"` (`good`, `bad`, `ask`, or `false` for none) sets another |
| Levels | each has a shape and a colour of its own, the same on every page: red octagon, amber triangle, light round |
| Charts | the main colour for what counts, grey for the rest, the number at the mark |
| Table | dark head with white letters, lines between columns and around the whole, light stripes. **A row coloured for its meaning: no stripes** |
| Screens | in the frame of their device (`device` for the deck or one screen: `display` in a vehicle or a machine, `phone`, `tablet`, `laptop`, `monitor`, `browser`, `none`; without it a tall screen stands in a phone, a wide one in a display), plain, no maker's design. Whole, all about equally wide, the place marked; a part cut out stands beside its screen and not much larger than in it |
| Foot | name and department, "`<Company>` Confidential", page number. Title and version only on the cover |
| Logo | the team's own picture, or a dashed place. Never drawn |

A light colour of the year serves as `second`, its deep version as `main`: white letters cannot be read on the light one.

## A team's own template
Does the team have one, or a deck it likes: read its main colour, faces, logo and the mark in its foot, and set `colors`, `fonts`, `logo` and `classification`; the layout stays. Logo: upload both pictures (coloured, white) into the target file and give their hashes: `"logo": {"color": "...", "white": "..."}`. These values belong to the team's file and are written nowhere else.

## Form of the file
`name` (of the Figma page), `author` (`name`, `department`), `classification`, `device`, `watermark` (`false`: without the small `XNM` in the corner), `colors` (`main`, `second`, `ground`, `ground2`, `line`, `head`, `ink`, `soft`, `muted`, `mark`, `bad`, `good`, `mid`, `device`, `rim`), `fonts` (`title`, `text`), `logo`, `words` (the fixed words: `part`, `inpart`, `page`, `author`, `approver`, `topic`, `question`, `department`, `waits`, `why`, `open`, `today`, `next`, `first`, `small`, `target`, `logo`, `screen`) and `pages`; every kind with its fields is in the example. The colours become variables in the Figma file: one change recolours the deck.

Parts of `side`: `gap`, `steps` (`tone` `bad` or `next`), `list`, `note`, `table`, `part`. Sketches of an idea: `change` (words or a `node` each), `flow`, `bars`. `links` is a list of `{"text", "url"}`; in a design file the address of a frame is `https://www.figma.com/design/<key>/?node-id=<id with a hyphen>`. In `contrast`, `a` and `b` are `{"text", "from": {"text", "url"}}`. A cell is text, `{"links"}` or `{"text", "tone", "sign", "level", "strong", "strike"}`; `bad` in a table names the rows that are coloured, from 0.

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

## File: `scripts/deck_look.js`

// Looks over the pages of a deck that stands in a Figma file and says what the eye stumbles over: texts that touch, a text that leaves its box or its page or is cut by its group, a text that is covered, a place nobody filled in, a wrong page number. Changes nothing.
// Run it with the tool that runs code in the file, after building, after each change and after a translation. page: ID of the Figma page (empty: the present one). ids: only these frames (empty: all frames of the page).
// skip: copied screens, whose own letters are not judged. template: true when places to fill in are meant to be there.
// pins: comments of the file as {id, node, x, y, w, h}; figma_comments.py writes them. For each comes back what stands under it and beside it.
// It measures places, not taste, and does not see whether a sentence is right: look at every page as a picture all the same.
const LOOK = /*LOOK*/{page: '', ids: [], skip: '^Screen', template: false, pins: []};
const NEAR = 8, FILL = /<[^<>]{2,30}>|^LOGO$|lorem ipsum|^(Place the screen here|Screen)$/i, skip = new RegExp(LOOK.skip || '^$', 'i');
const home = LOOK.page && await figma.getNodeByIdAsync(LOOK.page);
if (LOOK.page && (!home || home.type !== 'PAGE')) throw new Error('page is not the ID of a page');
if (home) await figma.setCurrentPageAsync(home);
const wanted = LOOK.ids && LOOK.ids.length ? await Promise.all(LOOK.ids.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' && n.visible);
const paints = n => Array.isArray(n.fills) && n.fills.some(p => p.visible !== false && (p.opacity ?? 1) > .9) && (n.opacity ?? 1) > .9;
const right = b => b.x + b.width, low = b => b.y + b.height, over = (a, b) => [Math.min(right(a), right(b)) - Math.max(a.x, b.x), Math.min(low(a), low(b)) - Math.max(a.y, b.y)];
const has = (b, x, y) => x >= b.x && x <= right(b) && y >= b.y && y <= low(b), cutTo = (s, n = 42) => { s = String(s).replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1) + '…' : s; };
const read = f => { const texts = [], shapes = []; let at = 0; const walk = (n, up, lid) => { if (!n.visible || (n.opacity ?? 1) < .05) return; const i = at++, b = n.absoluteBoundingBox; if (!b) return;
    if (n.type === 'TEXT') { if (n.characters.trim()) texts.push({n, at: i, up, lid, whole: b, s: n.characters, box: n.absoluteRenderBounds || b}); return; }
    const copy = n !== f && skip.test(n.name); if (n !== f && (paints(n) || copy)) shapes.push({n, at: i, box: b, copy}); if (!copy) for (const c of n.children || []) walk(c, up.concat(n.id), n !== f && n.clipsContent ? n : lid); };
  walk(f, [], null); return {texts, shapes}; };
const pages = [], found = [], say = (f, code, what, ...n) => found.push({page: f.name, code, what, nodes: n.map(x => x.id)});
for (const f of wanted) {
  if (!f || !('children' in f)) { found.push({page: '', code: 'LOOK-00', what: 'a frame that was named is not there', nodes: []}); continue; }
  const P = f.absoluteBoundingBox, {texts, shapes} = read(f); pages.push({f, texts, shapes});
  texts.forEach((a, i) => { for (const b of texts.slice(i + 1)) { const [x, y] = over(a.box, b.box), line = y > .4 * Math.min(a.box.height, b.box.height); if (x > 2 && y > 3) say(f, 'LOOK-01', '"' + cutTo(a.s) + '" and "' + cutTo(b.s) + '" lie on each other', a.n, b.n); else if (line && x > -NEAR) say(f, 'LOOK-01', '"' + cutTo(a.s) + '" and "' + cutTo(b.s) + '" touch: ' + Math.max(0, Math.round(-x)) + ' px between them', a.n, b.n); } });
  for (const t of texts) { const b = t.box, cx = b.x + b.width / 2, cy = b.y + b.height / 2;
    const room = shapes.filter(s => !s.copy && s.at < t.at && s.box.height >= 24 && s.box.width >= 40 && (has(s.box, cx, cy) || has(s.box, b.x + 2, b.y + 2))).sort((p, q) => p.box.width * p.box.height - q.box.width * q.box.height)[0];
    if (room) { const out = Math.round(Math.max(low(b) - low(room.box), room.box.y - b.y, right(b) - right(room.box), room.box.x - b.x)); if (out > 1) say(f, 'LOOK-02', '"' + cutTo(t.s) + '" leaves its box by ' + out + ' px', t.n, room.n); }
    if (t.lid) { const c = t.lid.absoluteBoundingBox, w = t.whole, less = Math.round(Math.max(low(w) - low(c), c.y - w.y, right(w) - right(c), c.x - w.x)); if (less > 2) say(f, 'LOOK-02', '"' + cutTo(t.s) + '" is cut by "' + cutTo(t.lid.name) + '", ' + less + ' px are missing', t.n, t.lid); }
    const gone = Math.round(Math.max(low(b) - low(P), P.y - b.y, right(b) - right(P), P.x - b.x)); if (gone > 1) say(f, 'LOOK-03', '"' + cutTo(t.s) + '" leaves the page by ' + gone + ' px', t.n);
    const lid = shapes.find(s => { const [x, y] = over(s.box, b); return s.at > t.at && !t.up.includes(s.n.id) && x > 0 && y > 0 && x * y > .15 * b.width * b.height; }); if (lid) say(f, 'LOOK-04', '"' + cutTo(t.s) + '" is covered by "' + cutTo(lid.n.name) + '"', t.n, lid.n); }
  const empty = [...new Set(texts.filter(t => FILL.test(t.s.trim())).map(t => cutTo(t.s)))]; if (empty.length && !LOOK.template) say(f, 'LOOK-05', 'not filled in: ' + empty.join(', '), ...texts.filter(t => FILL.test(t.s.trim())).map(t => t.n));
  const no = texts.find(t => /^page( number)?$/i.test(t.n.name) && /^\d+$/.test(t.s.trim())), own = /^\d+/.exec(f.name); if (no && own && +no.s !== +own[0]) say(f, 'LOOK-06', 'the foot says ' + no.s.trim() + ', the name of the page ' + own[0], no.n);
}
const pins = []; for (const p of LOOK.pins || []) { const n = p.node && await figma.getNodeByIdAsync(p.node); if (!n || !n.absoluteBoundingBox) { pins.push({id: p.id, place: 'the layer it was pinned to is gone'}); continue; }
  let f = n; while (f.parent && f.parent.type !== 'PAGE' && f.parent.type !== 'SECTION') f = f.parent; const q = n.absoluteBoundingBox, x = q.x + (p.x || 0), y = q.y + (p.y || 0), area = {x, y, width: p.w || 0, height: p.h || 0};
  const {texts, shapes} = read(f), far = b => Math.hypot(Math.max(b.x - right(area), 0, area.x - right(b)), Math.max(b.y - low(area), 0, area.y - low(b)));
  const near = texts.map(t => [far(t.box), t]).filter(t => t[0] < 160).sort((a, b) => a[0] - b[0]).slice(0, 4), under = shapes.filter(s => has(s.box, x, y) && s.box.width * s.box.height < .9 * f.width * f.height).sort((a, b) => a.box.width * a.box.height - b.box.width * b.box.height)[0];
  pins.push({id: p.id, page: f.name, on: under ? under.n.name : 'the page itself', near: near.map(([d, t]) => ({text: cutTo(t.s, 60), px: Math.round(d), node: t.n.id}))}); }
return {looked_at: pages.length, found, pins};

---

## File: `scripts/example-flows.json`

```json
{"name": "Study rooms", "title": "Study rooms: one short flow for each use case", "goal": "Readers of a library find a free room, keep it, and get in without asking at the desk.", "version": "Version 0.1", "date": "2026-12-30", "remark": "Invented example", "device": {"w": 390, "h": 844},
  "screens": {
  "find": {"name": "Find a room", "ui": [{"k": "head", "t": "Study rooms"}, {"k": "field", "t": "Day", "v": "Thursday 14 January"}, {"k": "chips", "items": ["2 people", "4 people", "8 people"], "on": 1, "off": []}, {"k": "rows", "pic": "pin", "items": [["Room Oak", "Floor 2, screen", "Free"], ["Room Elm", "Floor 3, whiteboard", "Free"]]}], "id": "SR-01"},
  "none": {"name": "No room left", "ui": [{"k": "head", "t": "Study rooms"}, {"k": "chips", "items": ["2 people", "4 people", "8 people"], "on": 2, "off": []}, {"k": "note", "t": "No room for 8 people on this day."}, {"k": "rows", "pic": "pin", "items": [["Friday 15 January", "3 rooms free", "Show"], ["Two rooms side by side", "4 people each", "Show"]]}], "id": "SR-02"},
  "time": {"name": "Choose a time", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "text", "t": "Floor 2, 4 seats, screen"}, {"k": "chips", "items": ["09:00", "10:00", "10:30", "11:00", "13:00"], "on": 2, "off": [0]}, {"k": "push"}, {"k": "button", "t": "Book 10:30"}], "id": "SR-03"},
  "done": {"name": "Room booked", "mid": true, "ui": [{"k": "done"}, {"k": "head", "t": "Room Oak is yours"}, {"k": "text", "t": "Thursday 14 January, 10:30 to 11:30. The door opens 10 minutes before."}, {"k": "button", "t": "See my bookings", "kind": "second"}], "id": "SR-04", "exits": {"See my bookings": "SR-08"}},
  "gone": {"name": "Time just taken", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "note", "t": "10:30 was just taken. Nothing is booked yet.", "tone": "bad"}, {"k": "text", "t": "Next free times"}, {"k": "chips", "items": ["11:00", "13:00", "13:30"], "on": 0, "off": []}, {"k": "push"}, {"k": "button", "t": "Book 11:00"}], "id": "SR-05"},
  "unsure": {"name": "No answer yet", "mid": true, "ui": [{"k": "done", "tone": "bad"}, {"k": "head", "t": "We got no answer"}, {"k": "text", "t": "The room may be booked. Look at your bookings before you try again."}, {"k": "button", "t": "Look at my bookings"}], "id": "SR-06"},
  "mine": {"name": "My bookings", "ui": [{"k": "head", "t": "My bookings"}, {"k": "rows", "pic": "pin", "items": [["Room Oak", "14 January, 10:30", "Open"], ["Room Elm", "18 January, 09:00", "Open"]]}], "id": "SR-07"},
  "one": {"name": "One booking", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "push"}, {"k": "button", "t": "Cancel the booking", "kind": "link"}], "id": "SR-08"},
  "sure": {"name": "Cancel it?", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "pic", "t": "Photo of the room"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "sheet", "t": "Question", "items": [{"k": "head", "t": "Cancel 10:30?", "size": 22}, {"k": "text", "t": "The time is free for others at once. This cannot be undone."}, {"k": "button", "t": "Cancel it", "kind": "bad"}, {"k": "button", "t": "Keep it", "kind": "second"}]}], "id": "SR-09", "exits": {"Keep it": "SR-09"}},
  "off": {"name": "Cancelled", "ui": [{"k": "head", "t": "My bookings"}, {"k": "note", "t": "Room Oak on 14 January is cancelled.", "tone": "good"}, {"k": "rows", "pic": "pin", "items": [["Room Elm", "18 January, 09:00", "Open"]]}], "id": "SR-10"},
  "stay": {"name": "Not cancelled", "ui": [{"k": "bar", "t": "Room Oak", "back": "Back"}, {"k": "note", "t": "Not cancelled: no connection. Your booking still holds.", "tone": "bad"}, {"k": "rows", "pic": "pin", "items": [["10:30 to 11:30", "Thursday 14 January"]]}, {"k": "push"}, {"k": "button", "t": "Try again"}], "id": "SR-11"},
  "sign": {"name": "Sign in", "ui": [{"k": "head", "t": "Sign in"}, {"k": "text", "t": "Your chosen time is kept for 5 minutes."}, {"k": "field", "t": "Email", "v": "lan@example.com"}, {"k": "push"}, {"k": "button", "t": "Send the code"}], "id": "SR-12"},
  "code": {"name": "Enter the code", "ui": [{"k": "bar", "t": "Enter the code", "back": "Back"}, {"k": "field", "t": "Code from the email", "v": "482 913"}, {"k": "button", "t": "Confirm"}], "id": "SR-13"},
  "wrong": {"name": "Wrong code", "ui": [{"k": "bar", "t": "Enter the code", "back": "Back"}, {"k": "field", "t": "Code from the email", "v": "482 918", "err": "This code is not right. 2 tries left."}, {"k": "button", "t": "Confirm"}], "id": "SR-14"},
  "p1": {"name": "Phone, at the door", "h": 480, "ui": [{"k": "head", "t": "Room Oak is ready"}, {"k": "text", "t": "You are at the door, floor 2."}, {"k": "push"}, {"k": "button", "t": "Open the door"}], "id": "SR-15"},
  "p2": {"name": "Phone, opening", "h": 480, "ui": [{"k": "head", "t": "Opening the door"}, {"k": "text", "t": "Asked, no answer yet."}, {"k": "push"}, {"k": "button", "t": "Asking the door", "kind": "busy"}], "id": "SR-16"},
  "p3": {"name": "Phone, open", "h": 480, "ui": [{"k": "done"}, {"k": "head", "t": "The door is open"}, {"k": "text", "t": "The room is yours until 11:30."}], "id": "SR-17"},
  "d1": {"name": "Door, reserved", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "10:30", "u": "reserved"}, {"k": "note", "t": "Open with the phone"}], "id": "SR-18"},
  "d2": {"name": "Door, opening", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "Opening", "u": ""}, {"k": "note", "t": "Please wait"}], "id": "SR-19"},
  "d3": {"name": "Door, in use", "w": 1280, "h": 720, "zoom": 2, "dark": true, "mid": true, "ui": [{"k": "text", "t": "Room Oak"}, {"k": "value", "t": "In use", "u": "until 11:30"}, {"k": "note", "t": "Opened at 10:28", "tone": "good"}], "id": "SR-20"}},
  "cases": [{"id": "UC-01", "name": "Book a room", "phase": "Before", "status": "Draft", "goal": "A fitting room is kept in less than a minute.", "actor": "Reader with a library card", "trigger": "Opens Study rooms, or a link in an invitation", "before": "Nothing: free rooms are shown without signing in", "result": "The service confirmed the booking and it stands in My bookings", "notes": ["Signing in (S-01) is asked at Book only, then it goes on at step 2.", "Two taps on Book make one booking.", "Back from step 2 keeps day and number of people."], "leads": ["UC-02", "UC-03"], "main": [{"screen": "find", "tap": "Room Oak", "does": "chooses a room"}, {"screen": "time", "tap": "Book 10:30", "does": "books the time"}, {"screen": "done"}], "branches": [{"id": "A1", "kind": "alt", "from": 1, "when": "No room is large enough", "screens": [{"screen": "none"}], "to": "1"}, {"id": "E1", "kind": "error", "from": 2, "when": "Someone else took this time", "screens": [{"screen": "gone"}], "to": "2"}, {"id": "E2", "kind": "error", "from": 2, "when": "No answer after Book", "screens": [{"screen": "unsure", "tap": "Look at my bookings", "does": "looks at bookings"}, {"screen": "mine"}], "to": "end"}], "states": [["Find a room", "Still loading", "Day and people can be changed, rows as grey shapes", "Rows appear in place"], ["Find a room", "No connection", "The last list with its time, and Try again", "Same place after loading"], ["Choose a time", "Time in the past", "Struck through, cannot be chosen", "Stays"], ["Choose a time", "Not signed in", "Book is there as usual", "S-01, then back to step 2"], ["Room booked", "Email not sent yet", "The booking, and that the email follows", "My bookings"]], "fail": "Nothing is booked, day and people are kept", "rights": {"Visitor": "Looks only", "Reader": true, "Desk": true},
  "rules": [{"id": "BR-01", "at": ["2"], "broken": "E1, the nearest free time"}, {"id": "BR-02", "at": ["1"], "broken": "A1, other days"}, {"id": "BR-03", "at": ["2"], "broken": "Opens S-01"}], "data": [["Day", "Yes", "Today up to 30 days ahead", "Choose a day in the next 30 days"], ["People", "Yes", "Whole number from 1 to 12", "Choose 1 to 12 people"]], "accept": [{"id": "AC-01", "given": "Room Oak is free at 10:30, signed in", "when": "Books 10:30", "then": "Room booked is shown, the booking stands in My bookings", "proves": ["main"]}, {"id": "AC-02", "given": "No room has 12 seats free that day", "when": "Chooses 12 people", "then": "Says so and offers other days", "proves": ["A1", "BR-02"]}, {"id": "AC-03", "given": "Someone else has just booked 10:30", "when": "Books 10:30", "then": "Says nothing was booked, there is one booking for 10:30", "proves": ["E1", "BR-01"]}, {"id": "AC-04", "given": "The connection is lost after Book", "when": "Waits 10 seconds", "then": "Says there was no answer and leads to My bookings, never says it failed", "proves": ["E2"]}, {"id": "AC-05", "given": "Not signed in, 10:30 chosen", "when": "Books, then signs in", "then": "Back at step 2 with room and time kept", "proves": ["BR-03"]}]},
  {"id": "UC-02", "name": "Cancel a booking", "phase": "Before", "status": "Draft", "goal": "A room nobody needs is free for others.", "actor": "Reader who booked", "trigger": "Opens a booking in My bookings", "before": "The booking has not begun", "result": "The time is free again and the booking is gone from the list", "notes": ["It cannot be undone, so it is asked once, with the consequence."], "main": [{"screen": "one", "tap": "Cancel the booking", "does": "asks to cancel"}, {"screen": "sure", "tap": "Cancel it", "does": "confirms"}, {"screen": "off"}], "branches": [{"id": "E1", "kind": "error", "from": 2, "when": "No connection", "screens": [{"screen": "stay"}], "to": "2"}], "fail": "The booking still holds", "rights": {"Reader": "Own bookings", "Desk": true},
  "rules": [{"id": "BR-04", "at": ["1"], "broken": "No button to cancel"}], "states": [["One booking", "It has begun", "No button to cancel", "My bookings"], ["Cancel it?", "Request on its way", "Button says so, a second tap does nothing", "Cancelled"]], "accept": [{"id": "AC-01", "given": "A booking for 10:30, it is 10:29", "when": "Cancels and confirms", "then": "It is cancelled, 10:30 is free again", "proves": ["main", "BR-04"]}, {"id": "AC-02", "given": "A booking for 10:30, it is 10:30", "when": "Opens the booking", "then": "There is no button to cancel", "proves": ["BR-04"]}, {"id": "AC-03", "given": "No connection", "when": "Confirms", "then": "Says not cancelled, the booking still holds", "proves": ["E1"]}]},
  {"id": "UC-03", "name": "Get in at the door", "phase": "On the day", "status": "Draft", "goal": "The door opens, and phone and door display say the same.", "actor": "Reader who booked", "trigger": "Is at the door up to 10 minutes before", "before": "A confirmed booking", "result": "The door is open and its display says In use", "notes": ["The phone says open only after the lock has confirmed it."], "lanes": [{"name": "Phone", "w": 390, "h": 480}, {"name": "Door display", "w": 1280, "h": 720}, {"name": "Sound", "words": true}], "moments": [{"name": "At the door", "event": "The phone knows the booking", "lane": "Phone", "tap": "Open the door", "shows": {"Phone": "p1", "Door display": "d1"}}, {"name": "Opening", "event": "The reader taps Open the door", "shows": {"Phone": "p2", "Door display": "d2"}}, {"name": "Inside", "event": "The lock confirms", "shows": {"Phone": "p3", "Door display": "d3", "Sound": "One short tone from the lock"}}], "branches": [{"id": "A1", "kind": "alt", "when": "Nobody comes for 15 minutes", "shows": "The room is free for others, the phone says so.", "to": "UC-01"}, {"id": "E1", "kind": "error", "when": "The lock does not answer", "shows": "Both displays say it is still closed. The phone shows a code for the keypad.", "to": "1"}], "fail": "The door stays closed, a code for the keypad is shown", "rights": {"Reader": "Own bookings", "Desk": true},
  "rules": [{"id": "BR-05", "at": ["1"], "broken": "No button yet, the time is shown"}, {"id": "BR-06", "at": ["A1"], "broken": "The room is given back"}], "states": [["Phone", "More than 10 minutes early", "From when the door opens, no button", "Button appears"], ["Door display", "No connection", "Time of the last update, asks for the code", "Updates by itself"]], "accept": [{"id": "AC-01", "given": "A booking for 10:30, it is 10:20", "when": "Taps Open the door", "then": "The door opens, both displays say so", "proves": ["main", "BR-05"]}, {"id": "AC-02", "given": "A booking for 10:30, it is 10:19", "when": "Looks at the phone at the door", "then": "No button, the time from which it opens", "proves": ["BR-05"]}, {"id": "AC-03", "given": "A booking for 10:30, nobody came", "when": "It turns 10:45", "then": "The room is free, the reader is told", "proves": ["A1", "BR-06"]}, {"id": "AC-04", "given": "The lock does not answer", "when": "Taps Open the door", "then": "Both displays say still closed, the phone shows the code", "proves": ["E1"]}]},
  {"id": "S-01", "name": "Sign in with a code", "shared": true, "status": "Draft", "goal": "One way to sign in for every use case that needs an account.", "actor": "Reader who is not signed in", "trigger": "A step needs an account", "result": "Back at the same step, with everything entered", "main": [{"screen": "sign", "tap": "Send the code", "does": "asks for a code"}, {"screen": "code"}], "branches": [{"id": "E1", "kind": "error", "from": 2, "tap": "Confirm", "when": "Wrong code", "screens": [{"screen": "wrong"}], "to": "2"}], "fail": "Not signed in, the chosen time is kept", "rules": [{"id": "BR-07", "at": ["2"], "broken": "E1, how many tries are left"}], "data": [["Code", "Yes", "6 digits, valid for 10 minutes", "This code is not right"]], "states": [["Enter the code", "The code is too old", "Says so, offers a new one", "New code"]], "accept": [{"id": "AC-01", "given": "The code has arrived", "when": "Enters it", "then": "Signed in, back at the same step", "proves": ["main"]}, {"id": "AC-02", "given": "The code has arrived", "when": "Enters a wrong one", "then": "Says it is not right and that 2 tries are left", "proves": ["E1", "BR-07"]}, {"id": "AC-03", "given": "Two wrong tries", "when": "Enters a third wrong one", "then": "The code is no longer valid, a new one is offered", "proves": ["BR-07"]}]}], "author": "Design team (invented)", "spec": true, "roles": ["Visitor", "Reader", "Desk"], "rules": [{"id": "BR-01", "rule": "A room has one booking for the same time.", "source": "House rules (invented)"}, {"id": "BR-02", "rule": "The number of people is not above the seats of the room.", "source": "House rules (invented)"}, {"id": "BR-03", "rule": "Booking needs an account. Looking at free rooms does not.", "source": "House rules (invented)"}, {"id": "BR-04", "rule": "A booking can be cancelled until it begins.", "source": "House rules (invented)"}, {"id": "BR-05", "rule": "The door opens from 10 minutes before the time, the tenth minute included.", "source": "House rules (invented)"}, {"id": "BR-06", "rule": "After 15 minutes without anyone the room is free again.", "source": "House rules (invented)"}, {"id": "BR-07", "rule": "A code has 6 digits. After 3 wrong tries a new one is needed.", "source": "Proposal", "proposed": true}], "open": [{"question": "May the desk cancel for a reader without a reason?", "who": "Head of the library", "cases": ["UC-02"]}], "object": {"name": "a booking", "states": [{"name": "Booked"}, {"name": "In use"}, {"name": "Finished", "final": true}, {"name": "Cancelled", "final": true}, {"name": "Given back", "final": true}], "moves": [{"from": "Booked", "event": "The lock confirms", "guard": "From 10 minutes before (BR-05)", "to": "In use", "case": "UC-03"}, {"from": "In use", "event": "The time is over", "to": "Finished"}, {"from": "Booked", "event": "The reader cancels", "guard": "Not begun (BR-04)", "to": "Cancelled", "case": "UC-02"}, {"from": "Booked", "event": "Nobody comes", "guard": "After 15 minutes (BR-06)", "to": "Given back", "case": "UC-03"}]},
  "why": {"BR-06": "Desk notes: groups often come 12 minutes late"}}
```

---

## File: `scripts/example-pages.json`

```json
{
 "name": "UX strategy: Greenbox",
 "format": "slide",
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

## File: `scripts/example-review-deck.json`

```json
{"name": "Example: review of an invented library app", "author": {"name": "<Name>", "department": "<Department>"}, "classification": "<Company> Confidential", "pages": [
  {"kind": "cover", "title": "Review of the\nlibrary app", "sub": "Home and loans, compared with the approved flow, with faults and ideas. An invented example", "version": "v1.0", "number": {"value": "14", "label": "Findings"}},
  {"kind": "conclusion", "label": "Conclusion", "title": "The loans page is not ready to be handed over", "total": {"value": "14", "text": "findings on home and loans"}, "levels": [{"value": 2, "label": "critical", "means": "people cannot go on"}, {"value": 7, "label": "major", "means": "people lose time"}, {"value": 5, "label": "minor", "means": "people notice it"}], "note": "Both critical findings lie in the flow, not in how the screens are drawn.", "points": [{"title": "Rules are missing", "text": "The flow does not say what happens when a book is returned late while the app is offline.", "pages": "Page 05"}, {"title": "The screens lag behind the flow", "text": "Six screens still show the old menu without the search.", "pages": "Pages 06–08"}, {"title": "The flow contradicts itself", "text": "Two places say opposite things about who may extend a loan.", "pages": "Page 10"}]},
  {"kind": "overview", "label": "At a glance", "title": "Four things one sees at once on the home page", "screen": {"node": "1:2", "caption": "From the design file, light theme"}, "pins": [{"x": 0.2, "y": 0.2, "title": "Search", "text": "Hidden behind the menu"}, {"x": 0.5, "y": 0.4, "title": "Due date", "text": "Too pale on the light ground"}, {"x": 0.8, "y": 0.5, "title": "Extend", "text": "No rule for reserved books"}, {"x": 0.4, "y": 0.8, "title": "Menu", "text": "Still the old version"}]},
  {"kind": "part", "no": 1, "title": "Rules are\nmissing", "text": "Three actions need a clear rule before the handover.", "items": [{"title": "Extending a reserved book", "page": "05"}, {"title": "Returning while offline", "page": "06"}, {"title": "The edit page of the shelf", "page": "07"}]},
  {"kind": "screen", "label": "Critical", "title": "Nobody wrote down when a loan can be extended", "screen": {"node": "1:3", "caption": "The button is always active. Only one state is drawn.", "marks": [{"x": 0.6, "y": 0.5, "w": 0.3, "h": 0.15}]}, "side": [{"kind": "gap", "from": "A reader taps Extend", "question": "What does the app check first?\nThe flow does not say", "to": [{"text": "Loan extended", "tone": "good"}, "Refused, with the reason"]}], "under": [{"title": "The flow needs", "text": "The conditions for extending and a message for each refusal."}, {"title": "The screens need", "text": "The states waiting, refused and not available."}, {"title": "To be confirmed", "text": "The rule may stand in the lending terms. The lending team can check it."}], "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=1-1"}, {"text": "Screens: Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=2-1"}], "level": 1},
  {"kind": "screen", "label": "Critical", "title": "One tap gives a reserved book away", "screen": {"node": "1:4", "caption": "Return stands beside Extend and looks the same.", "marks": [{"x": 0.1, "y": 0.6, "w": 0.3, "h": 0.15}]}, "side": [{"kind": "steps", "head": "Today", "tone": "bad", "items": ["One tap", {"text": "Returned", "tone": "bad"}]}, {"kind": "steps", "head": "Proposal", "tone": "next", "items": ["Tap", "Confirm", "Returned"], "note": "The reader can undo it for ten seconds."}, {"kind": "note", "text": "If a reservation follows, the lending terms decide whether undo is allowed. The lending team has to confirm it."}], "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=1-2"}, {"text": "Screens: Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=2-2"}], "level": 1},
  {"kind": "screen", "label": "Major", "title": "The edit page does not follow three rules of the flow", "wide": 1160, "screen": {"node": "1:5", "caption": "The third one is not in the picture because it was never drawn.", "marks": [{"x": 0.1, "y": 0.1, "w": 0.2, "h": 0.12, "no": 1}, {"x": 0.4, "y": 0.5, "w": 0.3, "h": 0.1, "no": 2}]}, "side": [{"kind": "list", "items": [{"title": "Delete on the last shelf", "text": "The flow hides it. The screen shows it greyed out, so people will still tap it."}, {"title": "The help line", "text": "The flow took it out, but four screens still show it."}, {"title": "Message for a full shelf", "text": "The flow has the sentence. No screen shows it yet."}]}], "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=1-3"}, {"text": "Screens: Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=2-3"}], "level": 2},
  {"kind": "screens", "label": "Major", "title": "Two actions have no rule while the app is offline", "screens": [{"node": "1:6", "caption": "Edit the shelf"}, {"node": "1:7", "caption": "Return a book"}], "table": {"widths": [6, 4, 6], "bad": [2, 3], "head": ["Action", "Online", "Offline"], "rows": [["Search", "Works", "Locked, with the reason"], ["Read a loaned book", "Works", "Works"], ["Edit the shelf", "Works", {"text": "No rule yet", "tone": "bad", "sign": "ask", "strong": true}], ["Return a book", "Works", {"text": "No rule yet", "tone": "bad", "sign": "ask", "strong": true}]]}, "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=1-4"}, {"text": "Screens: Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=2-4"}], "level": 2},
  {"kind": "table", "label": "Major", "title": "Six screens still use the old menu", "number": {"value": "6", "text": "screens with the old menu"}, "table": {"row": 66, "head": ["Group of readers", "The flow asks for", "The screens have"], "rows": [["Adults", "Search and loans", {"text": "Search is missing", "tone": "bad", "strong": true}], ["Children", "Loans only", {"text": "Complete", "tone": "good", "strong": true}], ["Schools", "Search, loans and lists", {"text": "Lists are missing", "tone": "bad", "strong": true}]]}, "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=1-5"}, {"text": "Screens: Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=2-5"}], "level": 2},
  {"kind": "contrast", "label": "Major", "title": "Two places of the flow say opposite things", "rows": [{"name": "Extending a loan", "a": {"text": "The change log: “Extend removed”", "from": {"text": "Flow v1.2 › History", "url": "https://www.figma.com/design/EXAMPLE/?node-id=3-1"}}, "b": {"text": "The page still says: “Readers can extend twice”", "from": {"text": "Flow v1.2 › Loans", "url": "https://www.figma.com/design/EXAMPLE/?node-id=3-2"}}}, {"name": "Reading offline", "a": {"text": "The name of the page: “Offline (rejected)”", "from": {"text": "Flow v1.2 › Offline", "url": "https://www.figma.com/design/EXAMPLE/?node-id=3-3"}}, "b": {"text": "A note: “available offline, if chosen”", "from": {"text": "Flow v1.2 › Settings", "url": "https://www.figma.com/design/EXAMPLE/?node-id=3-4"}}}], "under": [{"title": "Not written clearly", "text": "“When all conditions are met” stands there five times, without a list of them."}], "level": 2},
  {"kind": "beforeafter", "label": "Before and after", "title": "The app says why a loan cannot be extended", "links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=4-1"}], "before": {"node": "4:10", "caption": "The button is grey. Nobody learns why, so people tap it again.", "marks": [{"no": 1, "x": 0.05, "y": 0.6, "w": 0.4, "h": 0.16}]}, "after": {"node": "4:11", "caption": "The reason stands in the button, and the next date is there.", "marks": [{"no": 1, "x": 0.05, "y": 0.6, "w": 0.4, "h": 0.16}]}, "changes": [{"title": "The reason is there", "text": "People see at once that somebody else has reserved the book."}]},
  {"kind": "charts", "label": "Evidence", "title": "Most findings gather on the loans page", "items": [{"chart": "stack", "levels": true, "title": "Loans holds more than half of all findings", "series": ["critical", "major", "minor"], "items": [{"label": "Loans", "values": [2, 4, 2]}, {"label": "Home", "values": [0, 2, 2]}, {"label": "Menu", "values": [0, 1, 1]}], "source": "Count of this review"}, {"chart": "share", "title": "Half of it is a missing rule", "items": [{"label": "A rule is missing", "value": 7}, {"label": "Two places differ", "value": 4}, {"label": "Hard to read", "value": 3}], "source": "Count of this review"}, {"chart": "heat", "title": "The dark look is drawn least", "columns": ["Light", "Dark", "Offline"], "rows": [{"label": "Loans", "values": [6, 2, 1]}, {"label": "Home", "values": [5, 1, 0]}], "source": "Screens drawn for each state"}]},
  {"kind": "priority", "label": "Priority", "title": "Two corrections come first, one only needs a few words", "columns": ["A word or a value", "One screen", "A rule or several screens"], "rows": [{"name": "Critical", "text": "people cannot go on, or are misled"}, {"name": "Major", "text": "people lose time or make mistakes"}, {"name": "Minor", "text": "people notice it"}], "items": [{"no": 1, "text": "Extending is refused without a reason", "row": 1, "column": 1}, {"no": 2, "text": "One tap returns a reserved book", "row": 1, "column": 2}, {"no": 3, "text": "Search is missing on six screens", "row": 2, "column": 3}, {"no": 4, "text": "Two words for the same list", "row": 2, "column": 1}, {"no": 5, "text": "The list ends without a sign", "row": 3, "column": 2}], "first": [{"no": 1, "title": "Say why it is refused", "text": "One line of text ends the repeated tapping.", "page": "Page 05"}, {"no": 2, "title": "Ask before a return", "text": "A reserved book cannot be taken back.", "page": "Page 06"}], "note": "Placed by what can be seen in the design. How long each correction takes, the team says."},
  {"kind": "questions", "label": "Questions to decide", "title": "Four questions only the project team can answer", "groups": [{"name": "Rules of\nlending", "rows": [["When may a loan be extended?", "Lending", "Loans page"], ["May a return be undone when somebody waits for the book?", "Lending, Legal", "Return"]]}, {"name": "Scope", "rows": [["Which menu entries does each group of readers get?", "Product", "Six screens"], ["From which version on is the help line gone?", "UX", "Edit page"]]}]},
  {"kind": "ideas", "label": "Ideas · not tried with readers", "title": "Three ideas that make the loans page better", "items": [{"title": "Say which book is late", "text": "Readers see it at once and need not compare dates.", "sketch": {"kind": "change", "today": {"text": "2 books are late"}, "next": {"text": "“The Harbour” is 3 days late"}}}, {"title": "A locked button explains itself", "text": "One sentence, the same for every locked action.", "sketch": {"kind": "flow", "from": "Extend", "to": "Reserved by someone else"}}, {"title": "One menu for all groups", "text": "A new group needs no copies of the screens.", "sketch": {"kind": "flow", "from": ["A", "B", "C"], "to": "One menu"}}]},
  {"kind": "limits", "label": "Limits of this report", "title": "What this report does not conclude", "intro": "These were not checked. Not being named elsewhere does not mean they are right.", "items": [{"title": "Translations", "why": "No file yet"}, {"title": "Speed of the app", "why": "Only designs were reviewed"}, {"title": "Lending terms", "why": "The legal team has to check them"}]},
  {"kind": "list", "label": "Appendix · to look things up", "title": "All findings and where they are", "table": {"widths": [1, 2.4, 8, 5, 5], "head": ["#", "Level", "Finding", "Open in Figma", "Repair"], "rows": [["1", {"text": "Critical", "level": 1}, "No conditions for extending a loan", {"links": [{"text": "Flow: Loans › Extend", "url": "https://www.figma.com/design/EXAMPLE/?node-id=4-1"}]}, "Add the conditions and the refusals"], ["2", {"text": "Critical", "level": 1}, "A single tap returns a reserved book", {"links": [{"text": "Flow: Return", "url": "https://www.figma.com/design/EXAMPLE/?node-id=4-1"}, {"text": "Screens: Return", "url": "https://www.figma.com/design/EXAMPLE/?node-id=4-2"}]}, "Add a confirmation"], ["3", {"text": "Major", "level": 2}, "Six screens with the old menu", {"links": [{"text": "Screens: Home", "url": "https://www.figma.com/design/EXAMPLE/?node-id=4-1"}]}, "Use one component"]]}}
]}
```

---

## File: `scripts/figma_comments.py`

```python
#!/usr/bin/env python3
"""Keep count of the comments in a design file: which are new, where they point, which still wait for an answer. Standard library only, no network.

  python figma_comments.py new comments.json --log log.json [--pins pins.json]     what came since the last time, oldest first; pins for deck_look.js
  python figma_comments.py answer log.json ID done "the gap is 48 px on all pages"  one line for one comment: done, other, against or question
  python figma_comments.py check comments.json --log log.json                      every open comment with its line; which have none

comments.json is the answer of the tool that reads comments, saved as it came; several pages of it may be given one after the other. The log belongs to the project, beside the topic card, never into a library.
It writes nothing into the design file. Whether a comment is really answered, a person says.
Exit code: 0 nothing waits, 1 something is new or without a line, 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, sys

WAYS = {"done": "done", "other": "done another way", "against": "advised against", "question": "question"}


class Wrong(Exception):
    pass


def read(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def log_of(path):
    if not pathlib.Path(path).exists():
        return {}
    d = read(path)
    if not isinstance(d, dict) or any(not isinstance(v, dict) for v in d.values()):
        raise Wrong("%s is no log of comments" % path)
    return d


def place(c):
    """Both forms in use: that of the connection (position) and that of the web interface (client_meta)."""
    p = c.get("position") or c.get("client_meta") or {}
    at = p.get("node_offset") or {}
    node = p.get("nodeId") or p.get("node_id")
    if isinstance(node, list):
        node = node[0] if node else None
    return {"node": node, "x": p.get("regionX", at.get("x", p.get("x", 0))), "y": p.get("regionY", at.get("y", p.get("y", 0))), "w": p.get("regionWidth", p.get("region_width", 0)), "h": p.get("regionHeight", p.get("region_height", 0))}


def threads(paths):
    """Open threads, oldest first: the first comment and what was answered to it."""
    every = {}
    for path in paths:
        d = read(path)
        part = d.get("comments") if isinstance(d, dict) else d
        if not isinstance(part, list) or any(not isinstance(c, dict) or "id" not in c for c in part):
            raise Wrong("%s holds no comments" % path)
        for c in part:
            every[str(c["id"])] = c
    when = lambda c: str(c.get("createdAt") or c.get("created_at") or "")
    parent = lambda c: str(c.get("parentId") or c.get("parent_id") or "")
    out = []
    for i, c in every.items():
        if parent(c) in every or c.get("resolvedAt") or c.get("resolved_at"):
            continue
        answers = sorted((a for a in every.values() if parent(a) == i), key=when)
        out.append({"id": i, "at": when(c), "text": str(c.get("message", "")).strip(), "last": str(answers[-1]["id"]) if answers else i, "answers": [str(a.get("message", "")).strip() for a in answers], "alone": not parent(c), **place(c)})
    return sorted(out, key=lambda t: t["at"])


def news(found, log):
    """Never seen, or somebody wrote again below it after its line was written."""
    return [t for t in found if t["id"] not in log or log[t["id"]].get("last", t["id"]) != t["last"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="do", required=True)
    for name in ("new", "check"):
        p = sub.add_parser(name)
        p.add_argument("comments", nargs="+")
        p.add_argument("--log", required=True)
        if name == "new":
            p.add_argument("--pins")
    p = sub.add_parser("answer")
    p.add_argument("log")
    p.add_argument("id")
    p.add_argument("way", choices=tuple(WAYS))
    p.add_argument("what")
    p.add_argument("--last", help="ID of the newest answer below the comment, when there is one")
    a = ap.parse_args()
    try:
        log = log_of(a.log)
        if a.do == "answer":
            if not a.what.strip():
                raise Wrong("say what was done, or why not")
            log[a.id] = {"way": a.way, "what": a.what.strip(), "last": a.last or a.id}
            pathlib.Path(a.log).write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("%s: %s" % (a.id, WAYS[a.way]))
            return 0
        found = threads(a.comments)
        new = news(found, log)
        if a.do == "new":
            for t in new:
                print("%s  %s\n    %s" % (t["id"], "written below again" if t["id"] in log else t["at"][:16].replace("T", " "), t["text"].replace("\n", " ")))
                for s in t["answers"]:
                    print("    > " + s.replace("\n", " "))
                if t["last"] != t["id"]:
                    print("    newest answer: " + t["last"])
            if a.pins:
                pathlib.Path(a.pins).write_text(json.dumps([{k: t[k] for k in ("id", "node", "x", "y", "w", "h")} for t in new if t["node"]], separators=(",", ":")), encoding="utf-8")
            print("%d open, %d new" % (len(found), len(new)))
            return 1 if new else 0
        fresh = {t["id"] for t in new}
        for t in found:
            line = "NO LINE YET" if t["id"] in fresh else "%s: %s" % (WAYS[log[t["id"]]["way"]], log[t["id"]]["what"])
            print("| %s | %s |" % (t["text"].replace("\n", " ").replace("|", "/"), line.replace("|", "/")))
        print("%d open, %d without a line" % (len(found), len(new)))
        return 1 if new else 0
    except (Wrong, KeyError, TypeError, AttributeError) as x:
        print("WRONG:", x if isinstance(x, Wrong) else "the file is not in the right form: %r" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/figma_document.js`

// Reads a document that is already in a Figma file and says where it is no page: too long, letters too small, too full, too empty, cut off, without a picture, full of codes. Changes nothing.
// Run it with the tool that runs code in the file. IDS: frames to look at; empty: every frame that lies directly on the page PAGE (empty: the present page).
// READ: 'report' (each person reads it on a screen, main text about 16) or 'slide' (projected). Letters inside copied screens (frames named "Screen: ...") are not counted.
const PAGE = '', IDS = [], READ = 'report';
const LEAST = READ === 'slide' ? 20 : 14, MANY = READ === 'slide' ? 170 : 380, CODE = /[(\[](?:[^()\[\]]*[^\p{L}])?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]/iu;
if (PAGE) await figma.setCurrentPageAsync(await figma.getNodeByIdAsync(PAGE));
const frames = IDS.length ? await Promise.all(IDS.map(i => figma.getNodeByIdAsync(i))) : figma.currentPage.children.filter(n => n.type === 'FRAME' || n.type === 'SECTION'), out = [];
for (const f of frames) {
  if (!f || !('findAllWithCriteria' in f)) { out.push({name: String(f && f.name), finding: 'not found or no frame'}); continue; }
  const tall = f.height > f.width, unit = (tall ? 1240 : 1920) / f.width, long = f.height / f.width, say = [];     // letters are compared as if the page were 1920 or 1240 wide
  const whole = READ === 'report' && f.width >= 1900 && f.findOne(n => /^(table|bảng)/i.test(n.name) && n.height > f.height * .6);     // one table may make a report page high
  if (long > 1.6 && !whole) say.push('PAG-01 ' + Math.round(f.width) + ' x ' + Math.round(f.height) + ': ' + (long / 1.414).toFixed(1) + ' A4 pages in one frame; one subject a page');
  else if (f.width / f.height > 2.4) say.push('PAG-01 ' + (f.width / f.height / 1.778).toFixed(1) + ' slides side by side in one frame; divide it');
  let words = 0, small = 0, least = null, cut = 0, codes = 0, low = 0; const box = f.absoluteBoundingBox;
  const inScreen = n => { for (let q = n.parent; q && q !== f; q = q.parent) if (q.name.startsWith('Screen: ')) return true; return false; };
  const shows = f.findOne(n => n.visible && (n.name.startsWith('Screen: ') || n.type === 'VECTOR' && n.width > 200 || Array.isArray(n.fills) && n.fills.some(p => p.type === 'IMAGE' && p.visible !== false) && n.width * n.height > f.width * f.height * .04));
  for (const n of f.findAll(n => n.visible && !('children' in n) || n.name.startsWith('Screen: '))) { const b = n.absoluteBoundingBox; if (b && box && b.y + b.height < box.y + box.height * .94) low = Math.max(low, (b.y + b.height - box.y) / box.height); }
  for (const t of f.findAllWithCriteria({types: ['TEXT']})) {
    if (!t.visible || !t.characters.trim() || inScreen(t)) continue;
    if (CODE.test(t.characters)) codes++;
    words += t.characters.trim().split(/\s+/).length;
    for (const g of t.getStyledTextSegments(['fontSize'])) { const s = g.fontSize * unit; if (s < LEAST - .01) small++; if (!least || s < least.size) least = {size: Math.round(s * 10) / 10, text: g.characters.trim().slice(0, 40), id: t.id}; }
    const b = t.absoluteBoundingBox; if (b && box && (b.x + b.width > box.x + box.width + 2 || b.y + b.height > box.y + box.height + 2 || b.x < box.x - 2 || b.y < box.y - 2)) cut++;
  }
  if (small) say.push('PAG-02 ' + small + ' texts below ' + LEAST + ' px (measured on a page ' + (tall ? 1240 : 1920) + ' wide); the smallest: ' + least.size + ' "' + least.text + '" ' + least.id);
  if (words > (tall ? 260 : MANY)) say.push('PAG-03 ' + words + ' words on one page');
  if (low && low < .62 && long <= 1.6) say.push('PAG-09 content ends at ' + Math.round(low * 100) + ' % of the height; a larger picture, or two pages in one');
  if (codes) say.push('PAG-10 ' + codes + ' texts send the reader to look up a number; say and show the thing itself');
  if (cut) say.push('PAG-01 ' + cut + ' texts reach over the edge');
  out.push({id: f.id, name: f.name, size: Math.round(f.width) + ' x ' + Math.round(f.height), words, smallest: least && least.size, picture: !!shows, findings: say});
}
const bare = out.filter(x => x.picture === false).length;
return {pages: out.length, without_picture: bare, note: bare * 2 > out.length ? 'PAG-04 more than half of the pages show no picture' : '', good: out.filter(x => x.findings && !x.findings.length).length, look_at: out.filter(x => !x.findings || x.findings.length)};

---

## File: `scripts/figma_flows.js`

// Builds the flows of a feature in a Figma design file: pages of one width (1920) in a row, as high as they need: cover, history, overview, then one page for each use case with its facts, path, branches, rules, states and criteria. Real layers, colour variables, text styles, no pictures.
// Made ready by flows.py, which puts the content in place of DECK and the job in place of JOB. Needs a tool that runs code in the file and may write. Writes only into a page of its own.
const D = /*DECK*/null, JOB = /*JOB*/null, W = D.words;
const HEX = Object.assign({ink: '#16202B', paper: '#FFFFFF', ground: '#F3F5F8', soft: '#55636F', line: '#CBD3DB', action: '#1D4ED8', tint: '#E8EFFD', bad: '#B91C1C', badtint: '#FDECEC', good: '#1F7A54', goodtint: '#E6F4EC', note: '#FFF7E0', dark: '#10161D', darkcard: '#1E2833', darkline: '#6B7A8A', darksoft: '#B4C0CC', ui: '#0F5C4D', uitint: '#E3F1EE', onui: '#FFFFFF', darkui: '#7FD6C2', edit: '#8A4B00'}, D.colors || {});
const FAM = D.font || 'Inter', have = (await figma.listAvailableFontsAsync()).filter(f => f.fontName.family === FAM).map(f => f.fontName.style);
const pick = (...s) => s.find(x => have.includes(x)), R = pick('Regular', 'Book', 'Roman'), B = pick('Semi Bold', 'SemiBold', 'Bold', 'Medium');
if (!R || !B) throw new Error('The font ' + FAM + ' is not here in regular and bold. Name another in "font".');
await figma.loadFontAsync({family: FAM, style: R}); await figma.loadFontAsync({family: FAM, style: B});
const ROLE = {title: [64, 1], ptitle: [36, 1], phead: [24, 1], plead: [22, 0], pbody: [18, 0], pstrong: [18, 1], act: [16, 0], pnote: [16, 0], pmark: [16, 1]};
let page = figma.root.children.find(p => p.name === D.name), shelf = figma.root.children.find(p => p.name === W.screens);
if (JOB.first) { if (page) { await figma.setCurrentPageAsync(page); if (page.children.length) throw new Error('A page "' + D.name + '" with content is there already. Take another name, nothing was changed.'); } else { page = figma.createPage(); page.name = D.name; } if (Object.values(D.screens).some(s => !s.node)) { if (!shelf) { shelf = figma.createPage(); shelf.name = W.screens; } await shelf.loadAsync(); if (shelf.children.some(n => n.name === D.name)) throw new Error('The page "' + W.screens + '" has a section "' + D.name + '" already. Nothing was changed.'); } }
if (!page) throw new Error('Run the first part first.');
if (shelf) await shelf.loadAsync();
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
    else if (k === 'map') { const w = f.width, h = f.height, at = l => 'M' + l.map(([x, y]) => (x * w).toFixed(1) + ' ' + (y * h).toFixed(1)).join('L'), lay = (l, c, n, sw) => { const v = svg(f, l.map(z => '<path d="' + at(z) + '"/>').join(''), w, h, c, n, undefined, undefined, sw); v.layoutPositioning = 'ABSOLUTE'; v.x = v.y = 0; return v; };
      lay([[[0, .3], [.35, .42], [1, .2]], [[0, .82], [.4, .7], [1, .78]], [[.12, 0], [.2, 1]], [[.45, 0], [.4, 1]], [[.72, 0], [.8, 1]]], K.l, 'Streets', 5).opacity = .55; if (p.route !== false) lay([[[.18, .8], [.24, .38], [.35, .42], [.43, .39], [.45, .12]]], K.u, 'Route', 7);
      const dot = (x, y, s, i, c, d) => { const b = A(f, 'H', {n: d, w: s, h: s, r: s / 2, f: c, main: 'CENTER', mid: 1}); b.layoutPositioning = 'ABSOLUTE'; b.x = x * w - s / 2; b.y = y * h - s / 2; if (i) icon(b, i, s * .6, K.on); }; dot(.18, .8, 20, null, K.t, 'Position'); if (p.mark) dot(.35, .42, 34, p.mark, K.u, 'Mark'); }
    else if (k === 'strip') { const low = p.at === 'bottom', h = low ? 38 : 30, b = A(f, 'H', {n: low ? 'Bottom strip' : 'Top strip', px: 24, w: f.width, h, f: K.c, mid: 1, main: 'SPACE_BETWEEN'}); b.layoutPositioning = 'ABSOLUTE'; b.x = 0; b.y = low ? f.height - h : 0; p.items.forEach((x, i) => U(b, x, 14, p.on === i, p.on === i ? K.u : K.t, {hug: 1})); if (low) f.paddingBottom = Math.max(f.paddingBottom, h + 10); else f.paddingTop = Math.max(f.paddingTop, h + 10); }
    else if (k === 'card') { const b = A(f, 'V', {n: p.t || 'Card', g: 10, p: 12, r: 16, f: dark ? 'dark' : 'paper', s: K.l, w: f.width * (p.w || .5)}); b.layoutPositioning = 'ABSOLUTE'; parts(b, p.items, dark); b.x = p.at === 'left' ? 16 : p.at === 'middle' ? (f.width - b.width) / 2 : f.width - b.width - 16; b.y = f.paddingTop; if (b.y + b.height > f.height - f.paddingBottom + 2) over.push(f.name + ': the card is higher than the room between the strips'); }
  } }
const made = [], section = (n, x, y) => { const s = figma.createSection(); s.name = n; shelf.appendChild(s); s.x = x; s.y = y; return s; };
const pill = (p, s, f, c, o = {}) => { const b = A(p, 'H', Object.assign({n: s, px: 12, py: 4, r: 40, f, mid: 1, g: 8}, o)); if (o.icon) icon(b, o.icon, o.is || 28, c); T(b, s, o.role || 'pmark', {c, hug: 1}); return b; };
const tag = (p, t) => { if (t) pill(p, W[t], t === 'new' ? 'good' : 'edit', 'paper', {n: 'Tag ' + t, role: 'pnote', px: 10, py: 1}); };
const link = (b, id) => { for (const t of b.findAll(q => q.type === 'TEXT')) t.hyperlink = {type: 'NODE', value: id}; };
const source = {}; const known = () => { const s = shelf && shelf.children.find(n => n.type === 'SECTION' && n.name === D.name); if (s) for (const c of s.children) if (c.name.startsWith('Screen ')) source[c.name.slice(7).split(' · ')[0]] = c; };
async function screen(p, key, x, y, w) { const s = D.screens[key]; let n; if (s.node) { const q = await figma.getNodeByIdAsync(s.node); if (!q) throw new Error('No layer ' + s.node + ' for the screen "' + key + '"'); n = q.type === 'COMPONENT' ? q.createInstance() : q.clone(); } else n = source[key].createInstance(); put(n, p); n.rescale(w / n.width); n.x = x; n.y = y; n.name = 'Screen: ' + s.name; return n; }
function spot(b, s, name, where) { const q = s.findAll(z => z.name === name && z.visible); if (!q.length) { missing.push(where + ': no layer "' + name + '" in ' + s.name); return null; } const r = q[0].absoluteBoundingBox, o = b.absoluteBoundingBox; return {x: r.x - o.x, y: r.y - o.y, w: r.width, h: r.height}; }
const ring = (b, r, c, n) => { const q = figma.createRectangle(); q.resize(r.w + 12, r.h + 12); q.fills = []; q.strokes = [C(c)]; q.strokeWeight = 3; q.cornerRadius = 12; q.name = n; return put(q, b, r.x - 6, r.y - 6); };
// the states of an object, arrows numbered like the rows of the table
function chart(f, o, y) { const n = o.states.length, pitch = 1776 / n, w = Math.min(240, pitch - 70), h = 56, at = i => 72 + i * pitch, ends = o.states.map(() => []), flat = new Set(), low = [];
  o.moves.forEach(([a, z], i) => { if (z === a + 1 && !flat.has(a)) { flat.add(a); Arrow(f, [[at(a) + w + 4, y + h / 2], [at(z) - 6, y + h / 2]], 'ink', 'Move ' + (i + 1)); pill(f, String(i + 1), 'ink', 'paper', {role: 'pnote', px: 10, py: 2, x: (at(a) + w + at(z)) / 2 - 24, y: y + h / 2 - 36}); } else { low.push([i, a, z]); ends[a].push([i, 0, z]); ends[z].push([i, 1, a]); } });
  ends.forEach(e => e.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1])); const xOf = (s, i, k) => at(s) + w * (ends[s].findIndex(e => e[0] === i && e[1] === k) + 1) / (ends[s].length + 1);
  low.sort((p, q) => Math.abs(p[1] - p[2]) - Math.abs(q[1] - q[2])); low.forEach(([i, a, z], t) => { const x1 = xOf(a, i, 0), x2 = xOf(z, i, 1), d = y + h + 40 + t * 44; Arrow(f, [[x1, y + h + 4], [x1, d], [x2, d], [x2, y + h + 6]], 'ink', 'Move ' + (i + 1)); pill(f, String(i + 1), 'ink', 'paper', {role: 'pnote', px: 10, py: 2, x: (x1 + x2) / 2 - 16, y: Math.abs(x1 - x2) < 90 ? d + 6 : d - 15}); });
  o.states.forEach((s, i) => { const k = A(f, 'H', {n: s.n, x: at(i), y, w, h, r: 36, f: s.f ? 'ground' : 'tint', s: s.f ? 'soft' : 'action', sw: s.f ? 4 : 2, main: 'CENTER', mid: 1}); T(k, s.n, 'pstrong', {a: 'CENTER'}); }); return y + h + 40 + low.length * 44 + 8; }
// one page: 1920 wide for all of them, at least 1080 high. Over the title the use case, below a foot with the topic, the version and the page number
async function leaf(q) { const f = figma.createFrame(); f.name = String(q.no).padStart(2, '0') + ' ' + q.name; f.resize(1920, 1080); f.fills = [C('paper')]; f.clipsContent = true; put(f, page, (q.no - 1) * 2040, 0); f.exportSettings = [{format: 'PDF'}]; made.push([f.name, f.id]); if (q.list) return cover(f, q);
  const h = A(f, 'H', {n: 'Over the title', g: 10, mid: 1, x: 72, y: 40}); if (q.id) pill(h, q.id, 'ink', 'paper'); T(h, q.over, 'pnote', {c: 'soft', hug: 1}); if (q.status) pill(h, q.status, 'paper', 'ink', {s: 'line', role: 'pnote', py: 2}); tag(h, q.tag); T(f, q.title, 'ptitle', {x: 72, y: 74, w: 1776}); let y = 134;
  for (let i = 0; i < q.blocks.length; i++) { const b = q.blocks[i], z = q.blocks[i + 1], room = b.kind === 'path' && z && z.kind === 'branches' && (q.blocks[i + 2] || {}).kind !== 'branches' ? place(b) : 0, near = room && room.x > 800 && room.x + 40 + z.groups.reduce((n, e) => n + e.steps.length, 0) * (1792 / z.cols) - 16 <= 1848;
    if (b.title) { const t = T(f, b.title, 'phead', {x: 72, y, w: near ? 160 : 700}); if (b.key) { const k = A(f, 'H', {n: W.key, g: 28, mid: 1, x: 72, y}); for (const [c, t, dash, dot] of b.key) { const r = A(k, 'H', {n: t, g: 10, mid: 1}), z = figma.createFrame(); z.resize(80, 32); z.fills = []; z.name = 'Sample'; r.appendChild(z); Arrow(z, [[8, 16], [74, 16]], c, 'Arrow', {dash, dot}); T(r, t, 'pnote', {c: 'soft', hug: 1}); } k.x = near ? 256 : 1848 - k.width; } if (near) T(f, z.title, 'phead', {x: room.x + 40, y, w: 1808 - room.x}); y += t.height + 14; }
    const top = y; y = await KIND[b.kind](f, b, y); if (near) { y = Math.max(y, await KIND.branches(f, z, top, room.x + 40)); i++; } y += 40; }
  const e = Math.max(1010, y); f.resize(1920, e + 70); const l = figma.createRectangle(); l.name = 'Line'; l.resize(1776, 2); l.fills = [C('line')]; put(l, f, 72, e); T(f, D.topic, 'pmark', {c: 'soft', x: 72, y: e + 18, w: 460}); T(f, D.stamp, 'pnote', {c: 'soft', x: 542, y: e + 18, w: 1090, a: 'CENTER'}); T(f, W.page.replace('{}', q.no).replace('{}', D.total), 'pmark', {c: 'soft', x: 1642, y: e + 18, w: 206, a: 'RIGHT'}); }
function cover(f, q) { const l = A(f, 'V', {n: 'Title', x: 96, y: 120, w: 960, g: 24}); pill(l, W.kind, 'action', 'paper'); T(l, D.name, 'title'); T(l, D.goal, 'plead', {c: 'soft'}); if (D.remark) T(l, D.remark, 'pbody', {c: 'soft'});
  const t = A(f, 'V', {n: 'Facts', g: 0, x: 96, y: 0, w: 960}); for (const [a, b] of q.facts) { const r = A(t, 'H', {n: a, g: 32, py: 12, grow: 1}); rule(r); T(r, a, 'pbody', {c: 'soft', w: 220}); T(r, b, 'pstrong'); } t.y = 960 - t.height; if (l.y + l.height > t.y - 32) over.push('cover: the text on the left is too long');
  const r = A(f, 'V', {n: W.contents, x: 1152, y: 0, w: 768, h: 1080, px: 72, py: 120, g: 20, f: 'ground'}); T(r, W.contents, 'phead'); for (const [a, b, no, g] of q.list) { const c = A(r, 'H', {n: 'To page ' + no, g: 16, mid: 1, grow: 1}); T(c, a, 'pstrong', {w: 72}); T(c, b, 'pbody'); tag(c, g); T(c, String(no), 'pstrong', {w: 40, a: 'RIGHT'}); } if (q.list.length > 19) over.push('cover: the contents are too long'); }
// what stands on a page, one below the other: each draws from y on and says where it ends
const place = q => { const n = q.steps.length, tall = D.device.h >= D.device.w, cols = Math.max(n, tall ? 4 : 2), w = Math.min((1776 - (tall ? 104 : 130) * (cols - 1)) / cols, 650 * D.device.w / D.device.h), pitch = n > 1 ? Math.min(w + (tall ? 200 : 130), (1776 - w) / (n - 1)) : 500; return {w, pitch, x: 72 + (n - 1) * pitch + w}; };
const KIND = {
  overview(f, q, y) { const n = q.phases.length, g = 24, w = (1776 - g * (n - 1)) / n; let end = y; const card = (p, c, o) => { const k = A(p, 'V', Object.assign({n: 'To page ' + c.no, g: 6, p: 18, r: 14, f: 'paper', s: 'line'}, o)); const h = A(k, 'H', {n: 'Head', g: 10, mid: 1, grow: 1}); pill(h, c.id, c.shared ? 'soft' : 'action', 'paper'); T(h, c.status, 'pnote', {c: 'soft', hug: 1}); tag(h, c.tag); T(k, c.name, 'phead'); T(k, c.count, 'pnote', {c: 'soft'}); if (c.next) T(k, c.next, 'pnote'); };
    q.phases.forEach((p, i) => { const v = A(f, 'V', {n: p, g: 14, p: 18, r: 18, f: 'ground', x: 72 + i * (w + g), y, w}); T(v, p, 'pstrong'); q.cases.filter(c => !c.shared && c.phase === p).forEach(c => card(v, c, {grow: 1})); end = Math.max(end, v.y + v.height); });
    const shared = q.cases.filter(c => c.shared); if (shared.length) { const r = A(f, 'V', {n: W.shared, g: 14, p: 18, r: 18, s: 'line', d: 1, x: 72, y: end + 20, w: 1776}); T(r, W.shared, 'pstrong'); const l = A(r, 'H', {n: 'Row', g: 24, grow: 1}); shared.forEach(c => card(l, c, {w: 420})); end = r.y + r.height; } return end; },
  about(f, q, y) { const l = A(f, 'V', {n: W.facts, x: 72, y, w: q.notes.length ? 1040 : 1776, g: 0}); T(l, q.goal, 'plead', {c: 'soft'}); A(l, 'V', {n: 'Room', h: 16}); for (const [a, b] of q.facts) { const r = A(l, 'H', {n: a, g: 24, py: 9, grow: 1}); rule(r); T(r, a, 'pbody', {c: 'soft', w: 200}); T(r, b, 'pbody'); }
    if (!q.notes.length) return l.y + l.height; const g = A(f, 'V', {n: W.notes, g: 8, p: 22, r: 16, f: 'note', x: 1176, y, w: 672}); T(g, W.notes, 'pstrong'); q.notes.forEach((x, i) => { const k = A(g, 'H', {n: 'Note ' + (i + 1), g: 8, grow: 1}); T(k, (i + 1) + '.', 'pbody', {w: 22}); T(k, x, 'pbody'); }); return Math.max(l.y + l.height, g.y + g.height); },
  // the main path: screens in a row; under a screen the branches that leave it
  async path(f, q, y) { const n = q.steps.length, {w, pitch} = place(q), at = i => 72 + i * pitch; let end = y;
    if (q.steps.some(m => m.rules)) { q.steps.forEach((m, i) => { if (m.rules) pill(f, m.rules.join(', '), 'paper', 'ink', {n: W.rule, s: 'soft', role: 'pnote', py: 2, x: at(i), y}); }); y += 34; } y += 40;
    for (let i = 0; i < n; i++) { const m = q.steps[i]; caption(f, m, at(i), y, 'action', pitch); m.node = await screen(f, m.screen, at(i), y, w); const b = m.node.y + m.node.height; end = Math.max(end, b);
      for (const e of m.go || []) if (e.tap) { const r = spot(f, m.node, e.tap, q.name + ' ' + e.id); if (r) { ring(f, r, tone(e), 'Used: ' + e.tap); const g = pill(f, e.id, tone(e), 'paper', {x: 0, y: 0, role: 'pnote', px: 8, py: 1}); g.x = r.x + r.w - 6; g.y = r.y + r.h / 2 - g.height / 2; } }
      if (m.go) { const g = A(f, 'H', {n: W.else, g: 8, x: at(i), y: b + 12}); for (const e of m.go) pill(g, e.id, tone(e), 'paper'); end = Math.max(end, g.y + g.height); } }
    for (let i = 0; i < n - 1; i++) step(f, q, q.steps[i], at(i), at(i + 1), w, 'action'); return end; },
  // the branches, each in a field of its own: where it leaves, what happened, its screens, where it goes on
  async branches(f, q, y, left = 72) { const wide = 1792 / q.cols, w = Math.min(wide - 128, 580 * D.device.w / D.device.h), box = []; let c = 0, top = 0, end = 0;
    for (const e of q.groups) { const n = e.steps.length, x = left + c * wide, b = A(f, 'V', {n: e.id, x, y, w: n * wide - 16, h: 100, r: 16, f: 'ground'}), h = A(f, 'V', {n: 'When', x: x + 20, y: y + 14, w: n * wide - 56, g: 2}), r = A(h, 'H', {n: 'From', g: 10, mid: 1, grow: 1}); T(r, e.where, 'pnote', {c: 'soft', hug: 1}); if (e.rules) pill(r, e.rules.join(', '), 'paper', 'ink', {n: W.rule, s: 'soft', role: 'pnote', py: 1, px: 10}); tag(r, e.tag); T(h, e.when, 'pstrong', {c: tone(e)}); box.push([e, b, x + 20]); top = Math.max(top, h.y + h.height + 52); c += n; }
    for (const [e, b, x] of box) { const n = e.steps.length, col = tone(e), x0 = i => x + i * wide; for (let i = 0; i < n; i++) { const m = e.steps[i]; caption(f, m, x0(i), top, col, wide - 12); m.node = await screen(f, m.screen, x0(i), top, w); } for (let i = 0; i < n - 1; i++) step(f, q, e.steps[i], x0(i), x0(i + 1), w, col, e.kind === 'error');
      const last = e.steps[n - 1].node, t = A(f, 'H', {n: e.no ? 'To page ' + e.no : 'Then: ' + e.then, g: 8, mid: 1, x: last.x, y: last.y + last.height + 12, w: wide - 56}); icon(t, e.to === 'end' ? 'yes' : e.back ? 'left' : 'next', 20, col); T(t, e.then, 'pstrong', {c: col}); end = Math.max(end, t.y + t.height + 16); }
    for (const [, b] of box) { b.resize(b.width, end - y); } return end; },
  // several displays: rows are displays, columns are moments
  async lanes(f, q, y) { const n = q.moments.length, gap = 72, cols = Math.max(n, q.cols || 3), w = (1776 - gap * (cols - 1)) / cols, at = i => 72 + i * (w + gap), top = q.moments.map((m, i) => { const h = A(f, 'V', {n: 'Moment ' + m.no, g: 4, x: at(i), y, w}), r = A(h, 'H', {n: 'Number', g: 10, mid: 1, grow: 1}); pill(r, String(m.no), 'action', 'paper'); T(r, m.name, 'pstrong', {hug: 1}); if (m.rules) pill(r, m.rules.join(', '), 'paper', 'ink', {n: W.rule, s: 'soft', role: 'pnote', py: 1, px: 10}); T(h, m.event, 'pnote', {c: 'soft'}); return h; }); y = Math.max(...top.map(h => h.y + h.height)) + 16;
    for (const l of q.lanes) { T(f, l.name, 'pmark', {x: 72, y, w: 900, c: 'soft'}); const h = l.words ? 0 : Math.min(l.h * w / l.w, 400), lw = l.words ? w : l.w * h / l.h; let end = h; for (let i = 0; i < n; i++) { const m = q.moments[i], v = (m.shows || {})[l.name]; if (l.words || !v) { const b = A(f, 'V', {n: l.name + ' ' + m.no, p: 12, r: 12, main: 'CENTER', s: 'line', d: !l.words, f: l.words ? 'ground' : null, x: at(i), y: y + 26, w: lw}); T(b, v || (l.words ? '–' : W.nothing), l.words ? 'pbody' : 'pnote', {c: v ? 'ink' : 'soft'}); if (h) { b.resize(lw, h); b.layoutSizingVertical = 'FIXED'; } end = Math.max(end, b.height); }
        else { m.got = m.got || {}; const got = m.got[l.name] = await screen(f, v, at(i), y + 26, lw), s = D.screens[v]; if (Math.abs(got.height - h) > h * .03) over.push(q.name + ' ' + m.no + ': "' + s.name + '" has other proportions than ' + l.name + '. Show the whole screen, not a part of it'); const t = T(f, s.id + (s.tag ? ' · ' + W[s.tag] : ''), 'pnote', {c: 'soft', x: 0, y}); t.x = Math.max(at(i) + lw - t.width, i ? at(i) : 72 + 240); } } y += 44 + end; }
    for (let i = 0; i < n - 1; i++) { const m = q.moments[i], s = m.got && m.got[m.lane]; if (m.tap && s) { const r = spot(f, s, m.tap, q.name + ' ' + m.no); if (r) { ring(f, r, 'action', 'Used: ' + m.tap); const ex = at(i + 1) - 6, ry = r.y + r.h / 2, right = s.x + s.width; if (r.x + r.w > right - 90) Arrow(f, [[r.x + r.w + 6, ry], [ex, ry]], 'action', 'Arrow ' + m.no, {dot: 1}); else { const yl = s.y + s.height + 9, xm = right + (ex - right) / 2; Arrow(f, [[r.x + r.w / 2, r.y + r.h + 6], [r.x + r.w / 2, yl], [xm, yl], [xm, ry], [ex, ry]], 'action', 'Arrow ' + m.no, {dot: 1}); } } } else { const h = top[i]; Arrow(f, [[at(i + 1) - 62, h.y + 16], [at(i + 1) - 8, h.y + 16]], 'ink', 'Arrow ' + m.no, {}); } }
    const z = q.moments[n - 1], s = z.on && z.tap && z.got && z.got[z.lane], r = s && spot(f, s, z.tap, q.name + ' ' + z.no); if (r) { ring(f, r, 'action', 'Used: ' + z.tap); const g = pill(f, '→ ' + z.on, 'action', 'paper', {x: 0, y: 0, role: 'pnote', px: 8, py: 1}); g.x = r.x + r.w / 2 - g.width / 2; g.y = r.y + r.h - 4; } return y - 18; },
  tables(f, q, y) { if (q.chart) y = chart(f, q.chart, y + 6); for (const t of q.tables) { if (t.title) { const h = T(f, t.title, 'phead', {x: 72, y, w: 1776}); y = h.y + h.height + 2; } const g = A(f, 'V', {n: t.title || 'Table', g: 0, x: 72, y, w: 1776});
      [t.head].concat(t.rows).forEach((r, j) => { const l = A(g, 'H', {n: j ? r[0] : 'Head', g: 32, py: j ? 9 : 6, grow: 1}); if (j) rule(l); r.forEach((c, z) => { const mark = j && !z && t.tags && t.tags[j - 1], p = mark ? A(l, 'V', {n: 'Cell', g: 4, w: t.ws[0]}) : l; T(p, c, j ? (z ? 'pbody' : 'pstrong') : 'pmark', t.ws[z] && !mark ? {w: t.ws[z], c: j ? 'ink' : 'soft'} : {c: j ? 'ink' : 'soft'}); if (mark) tag(p, mark); }); }); y = g.y + g.height + 28; } return y - 28; }
};
const tone = e => e.kind === 'error' ? 'bad' : 'ink', rule = r => { r.strokes = [C('line')]; r.strokeTopWeight = 1.5; r.strokeBottomWeight = r.strokeLeftWeight = r.strokeRightWeight = 0; };
function caption(f, m, x, y, color, room) { const s = D.screens[m.screen], h = A(f, 'H', {n: 'Caption ' + m.no, g: 8, mid: 1, x, y: 0, w: room - 24}); pill(h, m.no + ' · ' + s.id, color, 'paper'); tag(h, s.tag); T(h, s.name, 'pstrong'); h.y = y - 8 - h.height; }
function step(f, q, m, x, next, w, color, dash) { const s = m.node, right = s.x + s.width; let sy = s.y + s.height / 2, sx = right + 6, from = null; if (m.tap) { const r = spot(f, s, m.tap, q.name + ' ' + m.no); if (r) { ring(f, r, color, 'Used: ' + m.tap); sy = r.y + r.h / 2; sx = r.x + r.w + 6; if (sx < right - 70) { sy = r.y + r.h + 18; from = [r.x + r.w / 2, r.y + r.h + 6]; } } }
  const sys = !m.tap; Arrow(f, from ? [from, [from[0], sy], [next - 6, sy]] : [[sx, sy], [next - 6, sy]], sys ? 'ink' : color, 'Arrow ' + m.no, {dash: sys || dash, dot: !sys}); const t = T(f, m.does, 'act', {x: right + 14, y: 0, w: next - right - 26, c: sys ? 'ink' : color}); t.y = sy - 12 - t.height; if (t.y < s.y) t.y = sy + 12; }
// the screens, once each, as components
if (JOB.screens) { let s = shelf.children.find(n => n.type === 'SECTION' && n.name === D.name); const i0 = JOB.screens[0]; if (!s) s = section(D.name, Math.max(0, ...shelf.children.map(n => n.x + n.width + 400)), 0); const names = Object.keys(D.screens).filter(k => !D.screens[k].node); let x = 120, y = 120, tall = 0;
  names.forEach((k, i) => { const q = D.screens[k], w = q.w || D.device.w, h = q.h || D.device.h; if (x + w > 4120 && x > 120) { x = 120; y += tall + 120; tall = 0; }
    if (i >= i0 && i < JOB.screens[1]) { const z = q.zoom || 1, c = figma.createComponent(); c.name = 'Screen ' + k + ' · ' + q.name; c.layoutMode = 'VERTICAL'; c.resize(w / z, h / z); c.primaryAxisSizingMode = c.counterAxisSizingMode = 'FIXED'; c.itemSpacing = q.gap ?? 16; c.paddingLeft = c.paddingRight = w > h ? 48 : 24; c.paddingTop = w > h ? 36 : 56; c.paddingBottom = w > h ? 36 : 32; c.cornerRadius = w > h ? 20 : 36; c.clipsContent = true; c.fills = [C(q.dark ? 'dark' : 'paper')]; c.strokes = [C(q.dark ? 'darkline' : 'line')]; c.strokeWeight = 2; if (q.mid) c.primaryAxisAlignItems = 'CENTER'; put(c, s, x, y); parts(c, q.ui, q.dark);
      const low = Math.max(0, ...c.children.filter(v => v.layoutPositioning !== 'ABSOLUTE').map(v => v.y + v.height)) * z; if (low > h - 8) over.push('screen ' + k + ': its content is ' + Math.round(low - h + 8) + ' px too high'); for (const t of c.findAll(v => v.type === 'TEXT')) { const m = t.absoluteBoundingBox, o = t.parent.absoluteBoundingBox; if (m.x + m.width > o.x + o.width + 2) over.push('screen ' + k + ': "' + t.characters.slice(0, 40) + '" is cut at the right'); } if (z !== 1) c.rescale(z); made.push([c.name, c.id]); }
    x += w + 80; tall = Math.max(tall, h); });
  s.resizeWithoutConstraints(4240, y + tall + 120); }
known();
for (const q of JOB.pages ? D.pages : []) await leaf(q);
if (D.watermark !== false && JOB.pages) for (const [, id] of made) { const f = await figma.getNodeByIdAsync(id); if (f.type !== 'FRAME') continue; const m = figma.createText(); m.fontName = {family: FAM, style: R}; m.fontSize = 11; m.characters = 'XNM'; m.name = 'Mark'; m.fills = [C('soft')]; m.opacity = .28; put(m, f, 1848 - m.width, f.height - 20); }     // small mark of the library; "watermark": false leaves it out
// links between the pages, once all of them stand: a layer called "To page 7" leads there
if (JOB.last) { const at = {}; for (const f of page.children) at[parseInt(f.name)] = f.id; for (const n of page.findAll(z => z.name.startsWith('To page '))) if (at[n.name.slice(8)]) link(n, at[n.name.slice(8)]); }
for (const [t, id] of late) await t.setTextStyleIdAsync(id);
return {page: page.id, made, over, missing};

---

## File: `scripts/figma_pages.js`

// Builds a document in a Figma design file as pages: 1920 wide and at least 1080 high (report), 1920 x 1080 (slides) or 1240 x 1754 (A4). Real layers, colour variables, text styles, one component for the foot. The look is the one of every deck: references/document-pages.md.
// Made ready by pages.py, which puts the content in place of DECK and FROM. Needs a tool that runs code in the file and may write. Writes only into a page of its own.
const D = /*DECK*/null, FROM = /*FROM*/0;
const [W, H] = D.format === 'a4' ? [1240, 1754] : [1920, 1080], M = 72, CW = W - 2 * M;
const HEX = Object.assign({ink: '#1F2632', paper: '#FFFFFF', soft: '#5B6573', line: '#DDE1E7', primary: '#0A6E78', second: '#85CED1', tint: '#F4F5F7', muted: '#A9B2BE', head: '#2B3442', mark: '#DB2777', good: '#0B6B3A', bad: '#C62828', badground: '#FDECEC'}, D.colors || {});
const all = await figma.listAvailableFontsAsync(), known = f => all.some(x => x.fontName.family === f), FAM = D.font || (known('Be Vietnam Pro') ? 'Be Vietnam Pro' : 'Inter'), have = all.filter(f => f.fontName.family === FAM).map(f => f.fontName.style);
const pick = (...s) => s.find(x => have.includes(x)); const R = pick('Regular', 'Book', 'Roman'), B = pick('Medium', 'Semi Bold', 'SemiBold', 'Bold');
if (!R || !B) throw new Error('The font ' + FAM + ' is not here in regular and medium or bold. Name another in "font".');
await figma.loadFontAsync({family: FAM, style: R}); await figma.loadFontAsync({family: FAM, style: B});
const TF = D.title_font || (!D.font && known('Source Serif 4') ? 'Source Serif 4' : FAM), th = all.filter(f => f.fontName.family === TF).map(f => f.fontName.style), TX = ['Semi Bold', 'SemiBold', 'Bold', 'Medium', 'Regular'].find(x => th.includes(x)), TM = ['Medium', 'Regular'].find(x => th.includes(x)) || TX;
if (!TX) throw new Error('The font ' + TF + ' is not here. Name another in "title_font".');
for (const style of new Set([TX, TM])) await figma.loadFontAsync({family: TF, style});
const ROLE = {cover: [96, 1], big: [76, 1], title: [52, 1], number: [88, 1], head: [36, 1], body: [32, 0], strong: [32, 1], cell: [24, 0], cellhead: [24, 1], note: [20, 0]};
if (D.format === 'report') Object.assign(ROLE, {cover: [124, 1], big: [54, 1], title: [50, 1], number: [72, 1], head: [26, 1], body: [20, 0], strong: [20, 1], cell: [18, 0], cellhead: [18, 1], note: [17, 0]});
const HB = Math.round(ROLE.body[0] * .6);      // half a line of main text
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
for (const k in ROLE) { const n = 'Document ' + D.name + '/' + k; let s = styles.find(x => x.name === n); if (!s) { s = figma.createTextStyle(); s.name = n; s.fontName = k === 'title' || k === 'number' || k === 'big' || k === 'head' ? {family: TF, style: TX} : k === 'cover' ? {family: TF, style: TM} : {family: FAM, style: ROLE[k][1] ? B : R}; s.fontSize = ROLE[k][0]; s.lineHeight = {unit: 'PERCENT', value: k === 'title' ? 124 : ROLE[k][0] > 40 ? 112 : 130}; } ST[k] = s; }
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
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>', heart: '<path d="M12 21C2 14 2 9 4 6s6-2 8 1c2-3 6-4 8-1s2 8-8 15z"/>', stop: '<circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/>', yes: '<path d="M4 13l5 5L20 6"/>', no: '<path d="M6 6l12 12M18 6L6 18"/>', idea: '<path d="M9 18h6M10 22h4M8 14a6 6 0 1 1 8 0l-1 2H9z"/>', box: '<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>', car: '<path d="M3 17v-5l2-5h14l2 5v5zM3 12h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>'};
const Path = (p, pts, c, w, h, sw, n, d) => Svg(p, '<path d="M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L') + '"' + (d ? ' stroke-dasharray="10 9"' : '') + '/>', w, h, c, {vw: w, vh: h, sw, n, x: 0, y: 0});
const even = t => { const w = t.width, h = t.height; if (h < t.fontSize * 1.8) return t; let q = w; while (q > w * .5) { t.resize(q - 40, t.height); if (t.height > h + 2) { t.resize(q, h); break; } q -= 40; } return t; };
const Icon = (p, k, s, c, o) => Svg(p, ICON[k] || ICON.idea, s, s, c, Object.assign({n: 'Icon ' + k}, o));
const fmt = v => typeof v === 'number' ? String(Math.round(v * 100) / 100) : v;
// a screen: a copy of a frame of this file where its ID is given, otherwise a marked empty place. The original is not touched.
const SRC = {}, blank = [];
for (const s of D.pages) for (const q of [s, s.before, s.after]) if (q && q.node && !SRC[q.node]) SRC[q.node] = await figma.getNodeByIdAsync(q.node);
function Shot(p, w, h, q) { const n = q.node && SRC[q.node], f = figma.createFrame(); f.cornerRadius = 12; f.clipsContent = true;
  if (n && 'clone' in n && n.width) { const c = n.type === 'COMPONENT' ? n.createInstance() : n.clone(), k = Math.min(w / c.width, h / c.height); f.name = 'Screen: ' + q.caption; f.fills = []; f.appendChild(c); c.rescale(k); f.resize(Math.max(1, c.width), Math.max(1, c.height)); c.x = 0; c.y = 0; f.strokes = [C('line')]; f.strokeWeight = 2; }
  else { f.name = 'Put the picture here: ' + q.caption; f.resize(w, h); f.fills = [C('tint')]; f.strokes = [C('line')]; f.strokeWeight = 3; f.dashPattern = [12, 10]; blank.push(q.caption); T(f, q.caption, 'body', {x: 40, y: h / 2 - HB, w: w - 80, a: 'CENTER', c: 'soft'}); }
  for (const m of q.marks || []) Box(f, m.x * f.width, m.y * f.height, m.w * f.width, m.h * f.height, null, {s: 'mark', sw: 5, r: 8, n: 'Mark'}); return place(f, p); }
// the foot, once as a component
let foot = page.findOne(n => n.type === 'COMPONENT' && n.name === 'Page foot');
if (!foot) { foot = figma.createComponent(); foot.name = 'Page foot'; foot.layoutMode = 'HORIZONTAL'; foot.resize(CW, 30); foot.primaryAxisSizingMode = 'FIXED'; foot.counterAxisSizingMode = 'AUTO'; foot.itemSpacing = 40; foot.fills = []; foot.paddingTop = 14; foot.strokes = [C('line')]; foot.strokeWeight = 0; foot.strokeTopWeight = 1; page.appendChild(foot); foot.x = -CW - 200; foot.y = 0;
  T(foot, D.author || '<Name>', 'note', {c: 'primary', n: 'author', hug: 1}).fontName = {family: FAM, style: B}; T(foot, D.department || '<Department>', 'note', {c: 'ink', n: 'department', hug: 1}).fontName = {family: FAM, style: B};
  T(foot, D.classification || '<Company> Confidential', 'note', {c: 'soft', n: 'classification', hug: 1});
  const s = T(foot, 'Source', 'note', {c: 'soft', n: 'source'}); const n = T(foot, '1', 'note', {c: 'soft', n: 'page', hug: 1}); s.componentPropertyReferences = {characters: foot.addComponentProperty('source', 'TEXT', 'Source')}; n.componentPropertyReferences = {characters: foot.addComponentProperty('page', 'TEXT', '1')}; }
const prop = Object.keys(foot.componentPropertyDefinitions);
// one function for each kind of page: b = body (automatic layout), h = its height, s = content
const cells = (n, gap, w = CW) => (w - gap * (n - 1)) / n, tall = H > W;
const KIND = {
  statement(b, h, s) { even(T(b, s.text, 'big', {c: 'primary', w: CW})); if (s.numbers) { const r = A(b, tall ? 'V' : 'H', {n: 'Numbers', g: 32, grow: 1}); const m = s.numbers.map(x => { const c = A(r, 'V', {n: x.label, g: 8, p: 36, f: 'tint', r: 20, grow: 1}); T(c, x.value, 'number', {c: 'primary'}); T(c, x.label, 'body'); return c; }); if (!tall) m.forEach(c => { c.layoutSizingVertical = 'FILL'; }); } },
  bars(b, h, s) { const n = s.items.length, step = Math.max(56, Math.min((h - 10) / n, 170)), lw = CW * (tall ? .34 : .28), max = Math.max(...s.items.map(x => x.value)), p = Plot(b, CW, step * n, 'Bar chart'); s.items.forEach((x, i) => { const y = i * step, bh = Math.min(step * .6, 92), w = (CW - lw - 200) * x.value / max; T(p, x.label, 'body', {x: 0, y: y + step / 2 - HB, w: lw - 28}); Box(p, lw, y + (step - bh) / 2, w, bh, x.mark || !s.items.some(q => q.mark) ? 'primary' : 'muted', {r: 6, n: 'Bar ' + x.label}); T(p, fmt(x.value) + (s.unit || ''), 'strong', {x: lw + w + 18, y: y + step / 2 - HB, c: x.mark ? 'primary' : 'ink'}); }); },
  line(b, h, s) { const L = 90, r = 260, ph = Math.min(h, tall ? 800 : h), w = CW - L - r, hh = ph - 70, p = Plot(b, CW, ph, 'Line chart'), v = s.series.flatMap(x => x.values), top = s.max || Math.max(...v) * 1.1, X = i => L + w * i / (s.x.length - 1), Y = q => 10 + (hh - 10) * (1 - q / top);
    for (let i = 0; i <= 4; i++) { const q = top * i / 4; Line(p, L, Y(q), L + w, Y(q), 'line'); T(p, fmt(Math.round(q * 10) / 10) + (s.unit || ''), 'note', {x: 0, y: Y(q) - 13, c: 'soft', w: L - 14, a: 'RIGHT'}); } s.x.forEach((t, i) => T(p, t, 'note', {x: X(i) - 80, y: hh + 24, w: 160, a: 'CENTER', c: 'soft'}));
    for (const x of s.series) { const c = x.mark || !s.series.some(q => q.mark) ? 'primary' : 'muted'; Path(p, x.values.map((q, i) => [X(i), Y(q)]), c, CW, ph, x.mark ? 8 : 5, x.name); x.values.forEach((q, i) => Dot(p, X(i), Y(q), 18, c)); T(p, fmt(x.values.at(-1)) + (s.unit || ''), 'head', {x: L + w + 24, y: Y(x.values.at(-1)) - 40, w: r - 24, c}); T(p, x.name, 'cellhead', {x: L + w + 24, y: Y(x.values.at(-1)) + 8, w: r - 24, c}); } },
  map(b, h, s) { const w = Math.min(CW, tall ? CW : h * 1.75), hh = tall ? Math.min(h, w) : h, p = Plot(b, CW, hh, 'Map'), x0 = (CW - w) / 2; Box(p, x0, 34, w, hh - 74, 'tint', {r: 16, n: 'Field'}); const cx = x0 + w / 2, t = 34, d = hh - 74; Line(p, cx, t, cx, t + d, 'line', {w: 3}); Line(p, x0, t + d / 2, x0 + w, t + d / 2, 'line', {w: 3});
    T(p, s.y[1], 'cellhead', {x: cx - 300, y: 0, w: 600, a: 'CENTER', c: 'soft'}); T(p, s.y[0], 'cellhead', {x: cx - 300, y: hh - 32, w: 600, a: 'CENTER', c: 'soft'}); T(p, s.x[0], 'cellhead', {x: x0 + 20, y: t + d / 2 + 10, w: 240, c: 'soft'}); T(p, s.x[1], 'cellhead', {x: x0 + w - 260, y: t + d / 2 + 10, w: 240, a: 'RIGHT', c: 'soft'});
    for (const q of s.points) { const px = x0 + 60 + (w - 120) * q.x, py = t + 40 + (d - 80) * (1 - q.y); if (q.from) { const fx = x0 + 60 + (w - 120) * q.from[0], fy = t + 40 + (d - 80) * (1 - q.from[1]); Line(p, fx, fy, px, py, 'primary', {w: 5, d: 1}); Dot(p, fx, fy, 30, 'paper', {s: 'primary'}); } Dot(p, px, py, q.us ? 56 : 34, q.us ? 'primary' : 'muted', {n: q.name}); const left = q.x > .72; T(p, q.name, q.us ? 'strong' : 'body', {x: left ? px - 340 : px + (q.us ? 40 : 28), y: py - HB, w: 300, a: left ? 'RIGHT' : 'LEFT', c: q.us ? 'primary' : 'ink'}); } },
  canvas(b, h, s) { const L = 90, r = tall ? 40 : 40, w = CW - L - r, ph = Math.min(h, 900), hh = ph - 110, p = Plot(b, CW, ph, 'Strategy canvas'), n = s.factors.length, X = i => L + w * (i + .5) / n, Y = q => 66 + (hh - 80) * (1 - q / 5); T(p, D.words?.high || 'high', 'note', {x: 0, y: Y(5) - 13, c: 'soft', w: 76}); T(p, D.words?.low || 'low', 'note', {x: 0, y: Y(0) - 13, c: 'soft', w: 76});
    s.factors.forEach((f, i) => { Line(p, X(i), Y(5), X(i), Y(0), 'line'); T(p, f, 'cellhead', {x: X(i) - w / n / 2 + 6, y: hh + 8, w: w / n - 12, a: 'CENTER'}); }); let lx = L; const them = s.series.filter(x => !x.us && !x.next); for (const x of s.series) { const c = x.us ? 'primary' : x.next ? 'mark' : them.indexOf(x) % 2 ? 'muted' : 'soft'; Path(p, x.values.map((q, i) => [X(i), Y(q)]), c, CW, ph, x.us || x.next ? 7 : 4, x.name, !x.us && !x.next); x.values.forEach((q, i) => Dot(p, X(i), Y(q), x.us || x.next ? 24 : 16, c)); Box(p, lx, 12, 40, 8, c, {r: 4, n: 'Key'}); const t = T(p, x.name, 'cellhead', {x: lx + 52, y: 0, c, hug: 1}); lx += 52 + t.width + 48; } },
  targets(b, h, s) { const n = s.items.length, step = Math.max(180, Math.min(h / n, 270)), p = Plot(b, CW, step * n, 'From today to the target'); s.items.forEach((x, i) => { const y = i * step, m = x.max || 100, w = CW - 40, X = v => 20 + w * v / m, u = x.unit || ''; T(p, x.label, 'strong', {x: 0, y, w: CW}); const ly = y + step * .62; Box(p, 20, ly - 6, w, 12, 'tint', {r: 6, n: 'Scale'}); Box(p, Math.min(X(x.from), X(x.to)), ly - 6, Math.abs(X(x.to) - X(x.from)), 12, 'primary', {r: 6, n: 'Way'}); Dot(p, X(x.from), ly, 34, 'paper', {s: 'soft', sw: 6, n: 'Today'}); Dot(p, X(x.to), ly, 40, 'primary', {n: 'Target'});
    T(p, (D.words?.today || 'today') + ' ' + fmt(x.from) + u, 'cellhead', {x: Math.max(0, Math.min(CW - 260, X(x.from) - 130)), y: ly + 26, w: 260, a: 'CENTER', c: 'soft'}); T(p, fmt(x.to) + u, 'head', {x: Math.max(0, Math.min(CW - 200, X(x.to) - 100)), y: ly - 66, w: 200, a: 'CENTER', c: 'primary'}); }); },
  tradeoffs(b, h, s) { const n = s.items.length, step = Math.max(160, Math.min(h / n, 270)), p = Plot(b, CW, step * n, 'Principles as choices'), w = CW; s.items.forEach((x, i) => { const y = i * step, X = 24 + (w - 48) * x.at; T(p, x.left, 'head', {x: 0, y, w: w / 2 - 20, c: x.at < .5 ? 'primary' : 'soft'}); T(p, x.right, 'head', {x: w / 2 + 20, y, w: w / 2 - 20, a: 'RIGHT', c: x.at > .5 ? 'primary' : 'soft'}); Box(p, 0, y + 60, w, 12, 'tint', {r: 6, n: 'Scale'}); Line(p, w / 2, y + 52, w / 2, y + 80, 'line', {w: 4}); Dot(p, X, y + 66, 44, 'primary', {n: 'Our choice'}); if (x.why) T(p, x.why, 'body', {x: 0, y: y + 98, w, c: 'soft', a: x.at > .5 ? 'RIGHT' : 'LEFT'}); }); },
  cards(b, h, s) { const r = A(b, tall ? 'V' : 'H', {n: 'Cards', g: 32, grow: 1}); if (!tall) r.counterAxisAlignItems = 'MIN'; const made = s.items.map(x => { const c = A(r, 'V', {n: x.title, g: 18, p: 36, f: s.role === 'idea' || s.role === 'limit' ? 'paper' : 'tint', r: 20, grow: 1}); if (x.number !== undefined) T(c, x.number, 'number', {c: 'primary'}); else Icon(c, x.icon || 'idea', 96, 'primary'); T(c, x.title, 'head', {c: 'primary'}); if (x.text) T(c, x.text, 'body'); return c; }); if (!tall) made.forEach(c => { c.layoutSizingVertical = 'FILL'; }); },
  choice(b, h, s) { const r = A(b, 'H', {n: 'What we do and leave', g: 40, grow: 1}); for (const [k, i, c, f] of [['yes', 'yes', 'good', s.yes], ['no', 'stop', 'bad', s.no]]) { const q = A(r, 'V', {n: k, g: 26, p: 40, f: 'tint', r: 20, grow: 1}); T(q, s[k + 'Title'] || D.words?.[k] || (k === 'yes' ? 'We do' : 'We do not'), 'head', {c}); for (const t of f) { const l = A(q, 'H', {n: t, g: 22, grow: 1}); Icon(l, i, 40, c); T(l, t, 'body'); } } },
  roadmap(b, h, s) { const n = s.lanes.length, r = A(b, tall ? 'V' : 'H', {n: 'Steps', g: 20, grow: 1}); s.lanes.forEach((x, i) => { const c = A(r, 'V', {n: x.name, g: 20, grow: 1}); const top = A(c, 'H', {n: 'When', g: 16, p: 24, f: i ? 'head' : 'primary', r: 12, grow: 1, mid: 1}); T(top, x.name, 'head', {c: 'paper'}); if (i < n - 1) Svg(top, '<path d="M4 12h15M13 6l6 6-6 6"/>', 36, 36, 'paper', {n: 'Arrow'}); for (const t of x.items) { const k = A(c, 'V', {n: t, p: 26, s: 'line', r: 12, grow: 1, f: 'paper'}); T(k, t, 'body'); } }); },
  tree(b, h, s) { const n = s.branches.length, gap = 28, w = cells(n, gap), p = Plot(b, CW, 100, 'Tree'), rw = Math.min(CW * .62, 980); const root = A(p, 'V', {n: 'Goal', p: 28, f: 'primary', r: 16, x: (CW - rw) / 2, y: 0, w: rw}); T(root, s.root, 'head', {c: 'paper', a: 'CENTER'}); let low = 0; const y0 = root.height, y1 = y0 + 64, mid = y0 + 32; Line(p, CW / 2, y0, CW / 2, mid, 'soft', {w: 4}); if (n > 1) Line(p, w / 2, mid, CW - w / 2, mid, 'soft', {w: 4});
    s.branches.forEach((x, i) => { const X = i * (w + gap); Line(p, X + w / 2, mid, X + w / 2, y1, 'soft', {w: 4}); const c = A(p, 'V', {n: x.label, p: 24, f: 'tint', r: 14, x: X, y: y1, w}); T(c, x.label, 'strong', {c: 'primary', a: 'CENTER'}); let y = y1 + c.height + 20; for (const t of x.leaves || []) { const q = A(p, 'V', {n: t, p: 20, s: 'line', f: 'paper', r: 12, x: X, y, w}); T(q, t, w > 420 ? 'body' : 'cell', {a: 'CENTER'}); y += q.height + 18; } low = Math.max(low, y); }); p.resize(CW, low); },
  quote(b, h, s) { const d = tall ? 200 : 340, r = A(b, 'H', {n: 'Quote', g: tall ? 40 : 72, grow: 1, mid: 1}), f = Plot(r, d, d, 'Person'); Dot(f, d / 2, d / 2, d, 'tint'); Icon(f, 'person', d * .6, 'primary', {x: d * .2, y: d * .19}); const t = A(r, 'V', {n: 'Words', g: 24, grow: 1}); T(t, '“' + s.text + '”', tall ? 'head' : 'big', {c: 'primary'}); T(t, s.who, 'body', {c: 'soft'}); },
  picture(b, h, s) { const r = A(b, tall ? 'V' : 'H', {n: 'Picture and points', g: 48, grow: 1}), w = tall ? CW : CW * (D.format === 'report' ? .74 : .62); Shot(r, w, tall ? h * .55 : h - 10, s); const q = A(r, 'V', {n: 'Points', g: 28, grow: 1}); s.points.forEach((t, i) => { const l = A(q, 'H', {n: t, g: 22, grow: 1}); const m = Plot(l, 52, 52, 'Mark'); Dot(m, 26, 26, 52, 'mark'); T(m, i + 1, 'cellhead', {x: 0, y: 11, w: 52, a: 'CENTER', c: 'paper'}); T(l, t, 'body'); }); },
  compare(b, h, s) { const g = 40, w = tall ? CW : cells(2, g), line = ROLE.body[0] * 1.3, text = (s.points || []).length ? line * 2 * s.points.length + 24 : 0, ph = Math.max(160, tall ? (h - text) / 2 - line * 4 : h - text - line * 4), r = A(b, tall ? 'V' : 'H', {n: 'Before and after', g, grow: 1}); if (!tall) r.counterAxisAlignItems = 'MIN';
    for (const [k, c] of [['before', 'bad'], ['after', 'good']]) { const q = A(r, 'V', {n: k, g: 12, grow: 1}); const l = A(q, 'H', {n: 'Sign and word', g: 12, mid: 1, grow: 1}); Icon(l, k === 'before' ? 'no' : 'yes', 30, c); T(l, D.words?.[k] || (k === 'before' ? 'Before' : 'After'), 'head', {c}); Shot(q, w, ph, s[k]); T(q, s[k].caption, 'body'); }
    if (text) { const q = A(b, 'V', {n: 'What it means', g: 10, grow: 1}); s.points.forEach(t => T(q, t, 'body')); } },
  table(b, h, s) { const t = A(b, 'V', {n: 'Table', g: 0, grow: 1}); t.strokes = [C('line')]; t.strokeWeight = 1; [s.head, ...s.rows].forEach((row, i) => { const r = A(t, 'H', {n: i ? 'Row ' + i : 'Head', g: 24, px: 20, py: 18, f: i ? ((s.bad || []).includes(i - 1) ? 'badground' : i % 2 || (s.bad || []).length ? 'paper' : 'tint') : 'head', grow: 1}); r.itemSpacing = 0; r.paddingLeft = r.paddingRight = r.paddingTop = r.paddingBottom = 0; row.forEach((x, k) => { const c = A(r, 'V', {n: 'Cell', g: 0, px: 20, py: 16, grow: 1, tall: 1}); c.strokes = [C('line')]; c.strokeTopWeight = c.strokeLeftWeight = 0; c.strokeBottomWeight = 1; c.strokeRightWeight = k < row.length - 1 ? 1 : 0; T(c, x, i && k ? 'cell' : 'cellhead', {c: i ? 'ink' : 'paper'}); }); }); },
  journey(b, h, s) { const L = 168, g = 14, n = s.phases.length, w = (CW - L - g * n) / n, p = Plot(b, CW, h, 'Journey map'), X = i => L + g + i * (w + g), wd = Object.assign({does: 'Does', feels: 'Feels', touch: 'Touches', pain: 'Goes wrong', chance: 'Chance', assumed: 'assumed'}, D.words); let y = 0;
    const lab = (t, yy) => T(p, t, 'cellhead', {x: 0, y: yy, w: L - 10, c: 'soft'}); let top = 0; const heads = s.phases.map((x, i) => { const c = A(p, 'V', {n: 'Phase ' + x.name, p: 16, f: 'head', r: 12, x: X(i), y: 0, w}); T(c, x.name, 'strong', {c: 'paper'}); top = Math.max(top, c.height); return c; }); heads.forEach(c => { c.layoutSizingVertical = 'FIXED'; c.resize(w, top); }); y = top + 14;
    const row = (k, name, role, o = {}) => { if (!s.phases.some(x => x[k])) return; lab(name, y + (o.f ? 14 : 0)); let m = 0; const made = []; s.phases.forEach((x, i) => { if (!x[k]) return; const c = A(p, 'V', {n: name + ': ' + x.name, p: o.f ? 14 : 0, f: o.f, r: 10, x: X(i), y, w, g: 4}); T(c, x[k], role, {c: o.c}); if (o.basis && x.basis === 'assumed') T(c, '(' + wd.assumed + ')', 'note', {c: 'soft'}); made.push(c); m = Math.max(m, c.height); }); if (o.f) made.forEach(c => { c.layoutSizingVertical = 'FIXED'; c.resize(w, m); }); y += m + 16; };
    row('does', wd.does, 'cell'); const ch = Math.max(150, Math.min(tall ? 480 : 420, h - y - 340)); lab(wd.feels, y + ch / 2 - 14); Box(p, L + g, y, CW - L - g, ch, 'tint', {r: 12, n: 'Feeling: field'}); Line(p, L + g, y + ch / 2, CW, y + ch / 2, 'line', {w: 3, d: 1}); const Y = v => y + ch / 2 - v / 2 * (ch / 2 - 30), pt = s.phases.map((x, i) => [X(i) + w / 2, Y(x.feels)]);
    Path(p, pt, 'primary', CW, h, 6, 'Feeling'); pt.forEach((q, i) => { const v = s.phases[i].feels, c = v < 0 ? 'bad' : v > 0 ? 'good' : 'soft'; Dot(p, q[0], q[1], 46, c, {n: 'Feeling ' + s.phases[i].name}); Svg(p, '<path d="M8.5 9v1M15.5 9v1"/><path d="' + (v < 0 ? 'M8 17q4-4 8 0' : v > 0 ? 'M8 14q4 5 8 0' : 'M8 15.5h8') + '"/>', 46, 46, 'paper', {x: q[0] - 23, y: q[1] - 23, n: 'Face'}); }); y += ch + 16;
    if (s.phases.some(x => x.touch)) { lab(wd.touch, y + 8); s.phases.forEach((x, i) => { const c = A(p, 'H', {n: 'Touches ' + x.name, g: 14, x: X(i), y}); (x.touch || []).slice(0, 4).forEach(k => Icon(c, k, 44, 'primary')); }); y += 62; } row('pain', wd.pain, 'cell', {c: 'bad', basis: 1}); row('chance', wd.chance, 'cellhead', {f: 'tint', c: 'primary'}); p.resize(CW, Math.max(y, 1)); },
  blueprint(b, h, s) { const L = 210, g = 14, n = s.steps.length, w = (CW - L - g * n) / n, p = Plot(b, CW, h, 'Service blueprint'), X = i => L + g + i * (w + g), wd = Object.assign({customer: 'Customer', front: 'Seen by the customer', back: 'Not seen', support: 'Support', l1: 'line of interaction', l2: 'line of visibility', l3: 'line of internal interaction', fail: 'can fail', wait: 'wait'}, D.words); let y = 0, top = 0;
    s.steps.forEach((x, i) => { const t = T(p, x.name, 'strong', {x: X(i), y: 0, w, c: 'primary'}); top = Math.max(top, t.height); }); y = top + 16; const least = Math.max(0, Math.min(tall ? 210 : 158, (h - y - 144) / 4)), rows = [['customer', 'paper', 'ink'], ['front', 'head', 'paper'], ['back', 'tint', 'ink'], ['support', 'line', 'ink']];
    rows.forEach(([k, f, c], r) => { T(p, wd[k], 'cellhead', {x: 0, y: y + 14, w: L - 10, c: 'soft'}); let m = least; const made = []; s.steps.forEach((x, i) => { if (!x[k]) return; const q = A(p, 'V', {n: wd[k] + ': ' + x.name, p: 16, g: 8, f, r: 10, s: r ? 0 : 'primary', sw: 4, x: X(i), y, w}); T(q, x[k], 'cell', {c}); const mark = x.fail === k ? wd.fail : x.wait === k ? wd.wait : ''; if (mark) { const z = A(q, 'H', {n: mark, g: 8, px: 10, py: 4, f: x.fail === k ? 'bad' : 'ink', r: 20, mid: 1}); Icon(z, x.fail === k ? 'stop' : 'clock', 22, 'paper'); T(z, mark, 'note', {c: 'paper', hug: 1}); } made.push([q, i]); m = Math.max(m, q.height); });
      made.forEach(([q, i]) => { q.layoutSizingVertical = 'FIXED'; q.resize(w, m); if (r && s.steps[i][rows[r - 1][0]]) { const l = Line(p, X(i) + w / 2, y - 48, X(i) + w / 2, y, 'soft', {w: 4, n: 'Passes on'}); p.insertChild(0, l); } }); y += m; if (r < 3) { Line(p, 0, y + 24, CW, y + 24, r === 1 ? 'ink' : 'soft', {w: r === 1 ? 4 : 2, d: 1, n: wd['l' + (r + 1)]}); const z = A(p, 'H', {n: wd['l' + (r + 1)], px: 8, py: 0, f: 'paper', x: 0, y: y + 11}); T(z, wd['l' + (r + 1)], 'note', {c: 'soft', hug: 1}); y += 48; } }); p.resize(CW, y); }
};
const LOOK = {finding: 'primary', question: 'primary', idea: 'primary', limit: 'soft'};
let logo = page.findOne(n => n.type === 'COMPONENT' && n.name === 'Logo place'); if (!logo) { logo = figma.createComponent(); logo.name = 'Logo place'; logo.description = 'Put the logo in here once; every page shows it. Delete it when there is none.'; logo.resize(230, 60); logo.fills = []; page.appendChild(logo); logo.x = -320; logo.y = 120; Box(logo, 1, 1, 228, 58, null, {r: 8, s: 'primary', d: 1, n: 'Frame'}); const t = T(logo, 'LOGO', 'note', {x: 0, y: 18, w: 230, a: 'CENTER', c: 'primary'}); t.name = 'Logo'; }
const own = {}; for (const [k, w, h] of [['color', 250, 58], ['white', 340, 79]]) { const hash = (D.logo || {})[k], n = k === 'color' ? 'Logo' : 'Logo on the cover'; own[k] = page.findOne(q => q.type === 'COMPONENT' && q.name === n); if (own[k] || !hash) continue; const m = own[k] = figma.createComponent(); m.name = n; m.resize(w, h); m.fills = []; page.appendChild(m); m.x = -420; m.y = k === 'color' ? 240 : 340; const q = Box(m, 0, 0, w, h, 'paper', {n: 'Logo'}); q.fills = [{type: 'IMAGE', imageHash: hash, scaleMode: 'FIT'}]; }      // the team's logo, uploaded before
const putLogo = (f, x, y, white) => { const g = (own[white ? 'white' : 'color'] || logo).createInstance(); if (!white) x = W - M - g.width; f.appendChild(g); g.layoutPositioning = 'ABSOLUTE'; g.x = x; g.y = y; return g; };
const made = [], report = [], cols4 = D.format === 'a4' ? 5 : 4;
for (let i = FROM; i < D.pages.length; i++) { if (D.upto !== undefined && i >= D.upto) break; const s = D.pages[i], f = figma.createAutoLayout('VERTICAL'); f.name = String(i + 1).padStart(2, '0') + ' ' + s.title; page.appendChild(f); f.resize(W, H); f.layoutSizingHorizontal = f.layoutSizingVertical = 'FIXED'; f.x = (i % cols4) * (W + 120); f.y = Math.floor(i / cols4) * (H + 160); f.paddingLeft = f.paddingRight = M; f.paddingTop = 64; f.paddingBottom = 40; f.itemSpacing = 36; f.clipsContent = true; f.exportSettings = [{format: 'PDF'}]; made.push(f.id);
  if (s.kind === 'cover') { f.fills = [C('primary')]; f.primaryAxisAlignItems = 'SPACE_BETWEEN'; f.paddingTop = f.paddingBottom = 110; const cx = W - (tall ? 260 : 440), cy = H * (tall ? .3 : .5); [180, 360, 540, 720, 900, 1100].forEach((d, k) => { const e = figma.createEllipse(); e.resize(d, d); e.fills = []; e.strokes = [C('second')]; e.strokeWeight = 1; e.opacity = .8 - k * .08; e.name = 'Ring'; f.appendChild(e); e.layoutPositioning = 'ABSOLUTE'; e.x = cx - d / 2; e.y = cy - d / 2; });
    if (s.number) { const q = A(f, 'V', {n: 'Number', g: 0, f: 'paper', r: 105, w: 210, h: 210, main: 'CENTER', mid: 1}); q.layoutPositioning = 'ABSOLUTE'; q.x = cx - 105; q.y = cy - 105; T(q, s.number.value, 'number', {c: 'primary', hug: 1}); T(q, s.number.label, 'cellhead', {c: 'primary', hug: 1}); }
    const lg = putLogo(f, M, 52, 1); if (!own.white) for (const q of lg.findAll(n => 'strokes' in n)) { if (q.type === 'TEXT') q.fills = [C('paper')]; else q.strokes = [C('paper')]; } T(f, ' ', 'note', {c: 'paper', n: 'Room for the logo'}); const c = A(f, 'V', {n: 'Title', g: 28, grow: 1}); if (s.version) T(c, s.version, 'body', {c: 'paper'}); even(T(c, s.title, 'cover', {c: 'paper', w: CW * (tall ? 1 : .64)})); if (s.sub) T(c, s.sub, 'head', {c: 'paper', w: CW * (tall ? 1 : .58)});
    const low = A(f, 'V', {n: 'People, date, mark', g: 36, grow: 1}), who = A(low, 'H', {n: 'People', g: 20, mid: 1}), wd = Object.assign({author: 'Author', approver: 'Approver'}, D.words); for (const [h, q] of [[wd.author, s.author || {name: D.author, department: D.department}], [wd.approver, s.approver || {}]]) { const k = A(who, 'V', {n: h, g: 4, px: 28, py: 20, f: 'paper', r: 14, w: 360}); T(k, h, 'note', {c: 'primary'}); T(k, q.name || '<Name>', 'head', {c: 'primary'}); T(k, q.role || '<Role>', 'note', {c: 'soft'}); T(k, q.department || '<Department>', 'note', {c: 'soft'}); } if (s.date) T(who, s.date, 'note', {c: 'paper', hug: 1}); T(low, D.classification || '<Company> Confidential', 'note', {c: 'paper'}); report.push({page: i + 1, over: 0}); continue; }
  f.fills = [C(s.role === 'idea' || s.role === 'limit' ? 'tint' : 'paper')]; { const look = LOOK[s.role] || 'primary', top = A(f, 'V', {n: 'Title and label', g: 6, grow: 1}), bar = Box(f, undefined, undefined, W, 8, look, {n: 'Top bar'}); bar.layoutPositioning = 'ABSOLUTE'; bar.x = bar.y = 0; if (s.label) { const l = T(top, String(s.label).toUpperCase(), 'strong', {c: look, n: 'Label'}); l.letterSpacing = {unit: 'PERCENT', value: 10}; late.pop(); } T(top, s.title, 'title', {c: 'ink', n: 'Title', w: CW - (tall ? 0 : 240)}); if (!tall) putLogo(f, 0, 40); if (s.role === 'limit') { const d = Box(f, undefined, undefined, W - 56, H - 56, null, {r: 20, s: 'soft', sw: 3, d: 1, n: 'Frame of a limit'}); d.layoutPositioning = 'ABSOLUTE'; d.x = d.y = 28; d.constraints = {horizontal: 'STRETCH', vertical: 'STRETCH'}; } } const b = A(f, 'V', {n: 'Body', g: 40, grow: 1, tall: 1}); const ft = foot.createInstance(); f.appendChild(ft); ft.layoutSizingHorizontal = 'FILL'; ft.setProperties({[prop.find(x => x.startsWith('source'))]: s.source || ' ', [prop.find(x => x.startsWith('page'))]: String(i + 1).padStart(2, '0')}); const more = s.also || [], room = b.height - (s.note ? 60 : 0); KIND[s.kind](b, more.length ? room / (more.length + 1) : room, s); more.forEach((x, n) => { T(b, x.title, 'head', {c: 'ink'}); const left = room - b.children.reduce((q, c) => q + c.height + b.itemSpacing, 0); KIND[x.kind](b, Math.max(120, left / (more.length - n)), x); }); if (s.note) T(b, s.note, 'body', {c: 'soft', n: 'Note'});
  if (!tall && (D.format !== 'report' || ['statement', 'quote'].includes(s.kind)) && !['line', 'map', 'canvas'].includes(s.kind)) b.primaryAxisAlignItems = 'CENTER'; 
  const used = b.children.reduce((q, c) => q + c.height, 0) + b.itemSpacing * (b.children.length - 1); report.push({page: i + 1, over: Math.max(0, Math.round(used - b.height)), full: Math.round(used / b.height * 100)});
  if (D.format === 'report' && used > b.height + 2) { report[report.length - 1].over = 0; b.primaryAxisAlignItems = 'MIN'; b.layoutSizingVertical = 'HUG'; f.layoutSizingVertical = 'HUG'; } }     // a page of a report grows, it never gets lower than 1080
{ const all = page.children.filter(n => n.type === 'FRAME' && /^\d\d+ /.test(n.name)).sort((a, b) => parseInt(a.name) - parseInt(b.name)); let y = 0; for (let i = 0; i < all.length; i += cols4) { const row = all.slice(i, i + cols4); row.forEach((n, k) => { n.x = k * (W + 120); n.y = y; }); y += Math.max(...row.map(n => n.height)) + 160; } }     // pages of a report differ in height
if (D.watermark !== false) for (const [k, id] of made.entries()) { const f = await figma.getNodeByIdAsync(id), m = figma.createText(); m.fontName = {family: FAM, style: R}; m.fontSize = 11; m.characters = 'XNM'; m.name = 'Mark'; f.appendChild(m); m.layoutPositioning = 'ABSOLUTE'; m.fills = [C(D.pages[FROM + k].kind === 'cover' ? 'paper' : 'soft')]; m.opacity = .28; m.x = W - M - m.width; m.y = f.height - 20; m.constraints = {horizontal: 'MAX', vertical: 'MAX'}; }     // small mark of the library; "watermark": false leaves it out
for (const [t, id] of late) if (!t.removed) await t.setTextStyleIdAsync(id);
return {page: page.id, frames: made, over: report.filter(x => x.over > 2), empty: report.filter(x => x.full < 67), no_picture: blank, note: 'over = pixels that do not fit: shorten or divide that page, never make the letters smaller. empty = less than two thirds used: a larger picture, or two pages in one. no_picture = still needs its screen'};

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

## File: `scripts/flow_specs.py`

```python
#!/usr/bin/env python3
"""Use the flows of a feature as a specification: test cases in Excel, one chain of IDs, a check before the hand-over, the difference between two versions. Standard library only, no network.

  python flow_specs.py tests flows.json --out tests.xlsx [--since old.json]   test cases with steps and expected result, trace, screens, open points
  python flow_specs.py trace flows.json BR-01                                 what a rule, screen, branch or use case touches: the parts to look at when it changes
  python flow_specs.py trace flows.json --out trace.json                      the same links for trace_check.py of xnm-spec-traceability
  python flow_specs.py handover flows.json                                    dead ends, buttons that lead nowhere, rules without a test, questions nobody has answered
  python flow_specs.py compare old.json flows.json                            new, changed, removed, and the tests to run again

The file is the one of flows.py; its form stands in references/flow-specs.md. A test is as good as the criterion it is made from; whether the flow is right is for people to judge.
Exit code: 0 good, 1 there are findings (or changes, for compare), 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, re, sys, zipfile
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import flows  # noqa: E402

GROUPS = [("FLW-01", "FLW-02", "FLW-03", "FLW-04"), ("FLW-05", "FLW-06"), ("FLW-11",), ("FLW-08",), ("FLW-07", "FLW-09", "FLW-10"), ("FLW-12",), ("FLW-13",), ("FLW-14",)]


def steps_of(c):
    return c.get("moments") or c["main"]


def screen_id(d, key):
    return d["screens"][key].get("id", key)


def screens_at(c, place):
    """Keys of the screens at a step ("2"), a branch ("E1") or on the whole main path ("main")."""
    def of(m):
        words = {x["name"] for x in c.get("lanes", []) if x.get("words")}
        return [v for n, v in m.get("shows", {}).items() if n not in words and v] if c.get("lanes") else [m["screen"]]
    main = steps_of(c)
    if place == "main":
        return [k for m in main for k in of(m)]
    if place.isdigit():
        return of(main[int(place) - 1])
    e = next((e for e in c["branches"] if e["id"] == place), None)
    return [m["screen"] for m in e["screens"]] if e and "screens" in e and not c.get("lanes") else []


def tests(d):
    """One test for each criterion, and one with a wrong value for each field."""
    w, out = d["words"], []
    for c in d["cases"]:
        rules, does = {r["id"]: r for r in c["rules"]}, [] if c.get("lanes") else [(m["screen"], m["does"]) for m in c["main"][:-1]]
        line = lambda s: "%s (%s): %s" % (d["screens"][s[0]]["name"], screen_id(d, s[0]), s[1])
        for a in c["accept"]:
            branch, upto = next((e for e in c["branches"] if e["id"] in a["proves"]), None), 0
            if branch:
                upto = branch.get("from", 1) - 1
            elif "main" in a["proves"]:
                upto = max(len(does) - 1, 0)
            else:
                upto = min([int(x) - 1 for r in a["proves"] for x in rules[r]["at"] if x.isdigit()] or [0])
            way = a.get("steps") or [line(s) for s in does[:upto]] + [a["when"]]
            seen = [k for p in a["proves"] for q in ([p] if p not in rules else rules[p]["at"]) for k in screens_at(c, q)]
            kind = w["k_main"] if "main" in a["proves"] else w["k_rule"] if not branch else w["k_err"] if branch["kind"] == "error" else w["k_other"]
            out.append({"id": "TC-%s-%s" % (c["id"], a["id"].split("-")[-1]), "case": c["id"], "criterion": a["id"], "kind": kind, "given": a["given"], "steps": way, "then": a["then"], "screens": list(dict.fromkeys(seen)), "proves": a["proves"], "rules": [p for p in a["proves"] if p in rules]})
        for i, r in enumerate(c["data"], 1):
            out.append({"id": "TC-%s-D%d" % (c["id"], i), "case": c["id"], "criterion": "", "kind": w["k_data"], "given": "–", "steps": [w["wrong"].format(r[0], r[2])], "then": r[3], "screens": [], "proves": [r[0]], "rules": []})
    return out


def controls(ui):
    """(buttons, anything that leads on) of a sketch."""
    buttons, ways = [], False
    for p in ui or []:
        if p["k"] == "button" and p.get("kind", "main") not in ("busy", "off"):
            buttons.append((p["t"], p.get("kind", "main")))
        ways = ways or p["k"] in ("button", "rows", "chips", "field") or p["k"] == "bar" and bool(p.get("back"))
        for part in ([p["items"]] if p["k"] in ("sheet", "card") else p["items"] if p["k"] == "side" else []):
            b, more = controls(part)
            buttons, ways = buttons + b, ways or more
    return buttons, ways


def handover(d):
    """Everything that stands in the way of the hand-over, and what this look could not see."""
    w, out, unseen, say = d["words"], flows.check(dict(d, spec=True)), [], lambda where, code, text: out.append({"where": where, "code": code, "finding": text})
    taps, ends, last = {}, {}, set()
    for c in d["cases"]:
        if c.get("lanes"):
            for m in c["moments"]:
                if m.get("tap"):
                    taps.setdefault(m["shows"].get(m["lane"]), set()).add(m["tap"])
                for e in c["branches"]:
                    if e.get("tap"):
                        for k in m["shows"].values():
                            taps.setdefault(k, set()).add(e["tap"])
            continue
        for part in [c["main"]] + [e["screens"] for e in c["branches"]]:
            for m in part:
                if m.get("tap"):
                    taps.setdefault(m["screen"], set()).add(m["tap"])
        for e in c["branches"]:
            if e.get("tap"):
                taps.setdefault(c["main"][e["from"] - 1]["screen"], set()).add(e["tap"])
            ends[e["screens"][-1]["screen"]] = e["to"]
            last.add(e["screens"][-1]["screen"])
        last.add(c["main"][-1]["screen"])
    for k, s in d["screens"].items():
        name, exits = "%s %s" % (screen_id(d, k), s["name"]), s.get("exits", {})
        if s.get("node") and "buttons" not in s:
            unseen.append(name)
            continue
        buttons, ways = ([(b, "main") for b in s["buttons"]], bool(s["buttons"])) if s.get("node") else controls(s["ui"])
        for t, kind in buttons:
            if t not in taps.get(k, ()) and t not in exits and not (k in ends and kind in ("main", "bad")):
                say(name, "FLW-11", w["f_lead"].format(t))
        if k in last and not ways and not exits:
            say(name, "FLW-11", w["f_dead"])
    for r in d["rules"]:
        if r.get("proposed"):
            say(r["id"], "FLW-12", w["f_prop"])
    for q in d["open"]:
        if not q.get("answer"):
            say(", ".join(q.get("cases", [])) or "–", "FLW-12", "%s (%s)" % (q["question"], q["who"]))
    sketches = [screen_id(d, k) for k, s in d["screens"].items() if s.get("ui")]
    if sketches:
        say(w["screens"], "FLW-13", w["f_sketch"].format(len(sketches)))
    if d.get("version") not in [r["version"] for r in d.get("history", [])]:
        say(w["history"], "FLW-14", w["no_row"])
    return out, unseen


def board(d):
    """The result as rows for a page: what was looked at, how it stands, where."""
    w, (found, unseen) = d["words"], handover(d)
    rows = []
    for name, group in zip(w["checks"], GROUPS):
        hits = [x for x in found if x["code"] in group]
        where = list(dict.fromkeys(x["where"] for x in hits))
        rows.append([name, w["good"] if not hits else w["points"].format(len(hits)), "; ".join(where[:4]) + (" …" if len(where) > 4 else "") or "–"])
    if unseen:
        rows[2][1] += " · " + w["unseen"].format(len(unseen))
    return rows


def show(v):
    if isinstance(v, dict):
        return "; ".join("%s: %s" % (k, show(x)) for k, x in v.items() if x not in (None, "", [], {}))
    return ", ".join(show(x) for x in v) if isinstance(v, (list, tuple)) else str(v)


def words_of(ui):
    out = []
    for p in ui or []:
        out += [str(p[x]) for x in ("t", "v", "u", "err", "right") if p.get(x)]
        for x in p.get("items", []):
            out += words_of(x) if isinstance(x, list) and x and isinstance(x[0], dict) else words_of([x]) if isinstance(x, dict) else [str(y) for y in x] if isinstance(x, list) else [str(x)]
    return out


def things(d):
    """Everything a version holds that can be new, changed or gone: (kind, ID) -> its fields."""
    out = {}
    for k, s in d["screens"].items():
        out["screen", screen_id(d, k)] = {"name": s["name"], "words": words_of(s.get("ui")), "look": json.dumps({x: y for x, y in s.items() if x not in ("name", "exits")}, sort_keys=True), "exits": s.get("exits", {})}
    for r in d["rules"]:
        out["rule", r["id"]] = {"rule": r["rule"], "source": r.get("source", ""), "at": ["%s %s" % (c["id"], x) for c in d["cases"] for q in c["rules"] if q["id"] == r["id"] for x in q["at"]]}
    for c in d["cases"]:
        i = c["id"]
        out["case", i] = dict({k: c.get(k, "") for k in ("name", "goal", "actor", "trigger", "before", "result", "fail")}, notes=c.get("notes", []), path=[m.get("name") or "%s %s" % (screen_id(d, m["screen"]), m.get("does", "")) for m in steps_of(c)], rights=c.get("rights", {}))
        for e in c["branches"]:
            out["branch", "%s %s" % (i, e["id"])] = {"when": e["when"], "to": e["to"], "screens": e.get("shows") or [screen_id(d, m["screen"]) for m in e["screens"]]}
        for a in c["accept"]:
            out["accept", "%s %s" % (i, a["id"])] = {k: a[k] for k in ("given", "when", "then")}
        for r in c["data"]:
            out["data", "%s %s" % (i, r[0])] = {"needed": r[1], "accepted": r[2], "message": r[3]}
        for r in c.get("states", []):
            out["state", "%s %s: %s" % (i, r[0], r[1])] = {"shows": r[2], "follows": r[3]}
    for m in (d.get("object") or {}).get("moves", []):
        out["move", "%s: %s" % (m["from"], m["event"])] = {"guard": m.get("guard", ""), "to": m["to"]}
    return out


def touched(d, i):
    """Tests, screens, use cases and places that hang on one ID."""
    all_tests, keys = tests(d), [k for k in d["screens"] if screen_id(d, k) == i]
    case, _, part = i.partition(" ")
    hit, places = [], []
    for c in d["cases"]:
        at = [(c, x) for x in [str(n + 1) for n in range(len(steps_of(c)))] + [e["id"] for e in c["branches"]] if set(keys) & set(screens_at(c, x))] + [(c, x) for r in c["rules"] if r["id"] == i for x in r["at"] or [""]]
        if c["id"] == case:
            at += [(c, part or "main")]
        places += at
    for t in all_tests:
        if i in t["proves"] or set(keys) & set(t["screens"]) or t["case"] == case and (not part or part in t["proves"] or part == t["criterion"]):
            hit.append(t["id"])
    shown = list(dict.fromkeys(screen_id(d, k) for c, x in places if x for k in screens_at(c, x)))
    return {"tests": hit, "screens": shown, "cases": list(dict.fromkeys(c["id"] for c, _ in places)), "places": ["%s %s" % (c["id"], x) for c, x in places if x]}


def changes(old, new):
    a, b, why, out = things(old), things(new), new.get("why", {}), []
    for key in list(b) + [k for k in a if k not in b]:
        x, y, kind = a.get(key), b.get(key), key[0]
        if x == y:
            continue
        brief = lambda z: "; ".join(str(z[k]) for k in ("name", "rule", "when", "then", "accepted", "message", "shows", "guard", "to") if z.get(k) and (k != "to" or kind == "move") and (k != "name" or kind in ("screen", "case")))
        if x is None:
            tag, was, now = "new", "–", brief(y)
        elif y is None:
            tag, was, now = "removed", brief(x), "–"
        else:
            diff = [k for k in y if x.get(k) != y[k]]
            if diff == ["look"]:
                was, now = "–", new["words"]["looks"]
            else:
                diff = [k for k in diff if k != "look"]
                part = lambda p, q: [z for z in p if z not in q] if isinstance(p, list) and isinstance(q, list) else p
                was, now = ("; ".join(show(part(p[k], q[k])) for k in diff) or "–" for p, q in ((x, y), (y, x)))
            tag = "changed"
        d = old if y is None else new
        out.append({"kind": kind, "id": key[1], "tag": tag, "was": was, "now": now, "why": why.get(key[1], ""), "tests": [] if y is None and kind == "accept" else touched(d, key[1])["tests"] if kind != "data" or y else []})
        if y is None:                                                                 # of what is gone, only tests that are still there can be run again
            here = {t["id"] for t in tests(new)}
            out[-1]["tests"] = [t for t in out[-1]["tests"] if t in here]
    return out


def summary(d, diff):
    """The changes, one in a line: what was decided, not every criterion that follows from it."""
    w, first = d["words"], [x for x in diff if x["kind"] not in ("accept", "move", "state")] or diff
    out = []
    for tag in ("changed", "new", "removed"):
        hits = [x for x in first if x["tag"] == tag]
        out += ["%s %s: %s" % (w[tag], x["id"], short(x["was"] if tag == "removed" else x["now"])) for x in hits[:3]]
        if len(hits) > 3:
            out.append("%s %s" % (w[tag], w["more"].format(len(hits) - 3)))
    return "\n".join(out) or w["no_change"]


def short(text, size=60):
    text = text.rstrip(".")
    return text if len(text) <= size else text[:size].rsplit(" ", 1)[0] + " …"


def record(path, since=None):
    """Write the row of this version into the history and keep a copy of the file for the next comparison. Returns the version before, or None, and a note.

    A row that a person wrote (no "auto") is left as it is. The copies lie in <file>-versions/, one for each version."""
    raw, d = json.loads(path.read_text(encoding="utf-8-sig")), flows.load(path)
    w, now, rows, folder = d["words"], d.get("version"), raw.setdefault("history", []), path.with_name(path.stem + "-versions")
    if not now:
        raise flows.Wrong('"version" is missing: every build belongs to one')
    copy_of = lambda v: folder / (re.sub(r"[^\w.-]+", "-", str(v)).strip("-.") + ".json")
    past = [r for r in rows if r["version"] != now]
    old = flows.load(since) if since else flows.load(copy_of(past[-1]["version"])) if past and copy_of(past[-1]["version"]).exists() else None
    if old and old.get("version") == now:
        raise flows.Wrong('both files say "%s": give the new one a version of its own' % now)
    if old and not past:
        rows.insert(0, {"version": old.get("version", "–"), "date": old.get("date", ""), "by": old.get("author", ""), "what": w["first"], "auto": True})
    diff = changes(old, d) if old else []
    row = {"version": now, "date": d.get("date", ""), "by": d.get("author", ""), "what": summary(d, diff) if old else w["no_compare"] if past else w["first"], "tests": sorted({t for x in diff for t in x["tests"]}), "auto": True}
    at = next((i for i, r in enumerate(rows) if r["version"] == now), None)
    if at is None:
        rows.append(row)
    elif rows[at].get("auto"):
        rows[at] = row
    kept, note = copy_of(now), "History: %s: %s" % (now, rows[at if at is not None else -1]["what"])
    if kept.exists() and changes(flows.load(kept), d):
        note += "\n%s was built before with other content. If somebody already has it, give this one a new version." % now
    text = json.dumps(raw, ensure_ascii=False, indent=1) + "\n"
    folder.mkdir(exist_ok=True)
    for f in (kept, path):
        if not f.exists() or f.read_text(encoding="utf-8-sig") != text:
            spare = f.with_name(f.name + ".new")
            spare.write_text(text, encoding="utf-8")
            spare.replace(f)
    return old, note


def column(n):
    return chr(64 + n) if n < 27 else column((n - 1) // 26) + chr(65 + (n - 1) % 26)


def book(path, sheets):
    """An Excel file. sheets: (name, widths, head, rows, {column number: [allowed values]}). Every cell is text, so nothing is read as a formula."""
    clean = lambda v: escape(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(v)))
    cell = lambda r, c, v, s: '<c r="%s%d" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (column(c), r, s, clean(v))
    ns, rel = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"', "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    head, pack = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', "http://schemas.openxmlformats.org/package/2006/"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        put = lambda name, text: z.writestr(zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0)), head + text, zipfile.ZIP_DEFLATED)
        n = range(1, len(sheets) + 1)
        put("[Content_Types].xml", '<Types xmlns="%scontent-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>%s</Types>' % (pack, "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in n)))
        put("_rels/.rels", '<Relationships xmlns="%srelationships"><Relationship Id="rId1" Type="%s/officeDocument" Target="xl/workbook.xml"/></Relationships>' % (pack, rel))
        put("xl/workbook.xml", '<workbook %s xmlns:r="%s"><sheets>%s</sheets></workbook>' % (ns, rel, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (clean(re.sub(r"[\\/*?:\[\]]", " ", s[0])[:31]).replace('"', "&quot;"), i, i) for i, s in enumerate(sheets, 1))))
        put("xl/_rels/workbook.xml.rels", '<Relationships xmlns="%srelationships">%s<Relationship Id="rId%d" Type="%s/styles" Target="styles.xml"/></Relationships>' % (pack, "".join('<Relationship Id="rId%d" Type="%s/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, rel, i) for i in n), len(sheets) + 1, rel))
        put("xl/styles.xml", '<styleSheet %s><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF16202B"/></patternFill></fill></fills><borders count="2"><border/><border><left/><right/><top/><bottom style="thin"><color rgb="FFCBD3DB"/></bottom></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="0" borderId="1" applyBorder="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>' % ns)
        for i, (_, widths, top, rows, choice) in enumerate(sheets, 1):
            lines = ['<row r="1" ht="24" customHeight="1">%s</row>' % "".join(cell(1, c, v, 2) for c, v in enumerate(top, 1))] + ['<row r="%d">%s</row>' % (r, "".join(cell(r, c, v, 1) for c, v in enumerate(row, 1))) for r, row in enumerate(rows, 2)]
            end = max(len(rows) + 1, 2)
            valid = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s2:%s%d"><formula1>"%s"</formula1></dataValidation>' % (column(c), column(c), end, clean(",".join(v))) for c, v in choice.items())
            put("xl/worksheets/sheet%d.xml" % i, '<worksheet %s><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><sheetViews><sheetView workbookViewId="0"%s><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData><autoFilter ref="A1:%s%d"/>%s<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>' % (ns, ' tabSelected="1"' if i == 1 else "", "".join('<col min="%d" max="%d" width="%d" customWidth="1"/>' % (c, c, v) for c, v in enumerate(widths, 1)), "".join(lines), column(len(top)), end, '<dataValidations count="%d">%s</dataValidations>' % (len(choice), valid) if choice else ""))


def write_tests(d, old, path):
    w, made = d["words"], tests(d)
    ids, diff = lambda keys: ", ".join(screen_id(d, k) for k in keys), changes(old, d) if old else []
    tag = {}
    for x in diff:
        for t in x["tests"]:
            tag[t] = w["again"]
    if old:
        before = {t["id"] for t in tests(old)}
        tag.update({t["id"]: w["new"] for t in made if t["id"] not in before})
    rows = [[t["id"], t["case"], t["kind"], t["given"], "\n".join("%d. %s" % (i, s) for i, s in enumerate(t["steps"], 1)), t["then"], ids(t["screens"]), ", ".join(t["rules"]), t["criterion"], tag.get(t["id"], ""), "", "", "", ""] for t in made]
    names = {c["id"]: c["name"] for c in d["cases"]}
    links = lambda i: (lambda x: [", ".join(x["cases"]), ", ".join(x["places"]), ", ".join(x["screens"]), ", ".join(x["tests"])])(touched(d, i))
    trace = [[r["id"], r["rule"], r.get("source", "")] + links(r["id"]) for r in d["rules"]] + [["%s %s" % (c["id"], e["id"]), e["when"], names[c["id"]]] + links("%s %s" % (c["id"], e["id"])) for c in d["cases"] for e in c["branches"]]
    shots = [[screen_id(d, k), s["name"]] + (lambda x: [", ".join(x["places"]), ", ".join(x["tests"])])(touched(d, screen_id(d, k))) + ["\n".join("%s: %s" % p for p in s.get("exits", {}).items())] for k, s in d["screens"].items()]
    found, unseen = handover(d)
    sheets = [(w["x_tests"], [16, 10, 14, 34, 46, 46, 18, 16, 12, 12, 12, 16, 14, 30], w["x_test_head"], rows, {11: w["x_results"]}),
              (w["x_trace"], [14, 54, 30, 16, 20, 24, 40], w["x_trace_head"], trace, {}), (w["x_screens"], [14, 28, 34, 44, 40], w["x_screen_head"], shots, {}),
              (w["x_hand"], [12, 26, 90], w["x_hand_head"], [[x["code"], x["where"], x["finding"]] for x in found] + [["–", s, w["unseen"].format(1)] for s in unseen], {})]
    sheets.append((w["history"], [18, 14, 24, 80, 40], w["history_head"], [[r["version"], r.get("date", ""), r.get("by", ""), r["what"], ", ".join(r.get("tests", []))] for r in reversed(d.get("history", []))], {}))
    if old:
        sheets.insert(1, (w["changes"], [12, 24, 44, 44, 36, 40], w["change_head"], change_rows(d, diff), {}))
    book(path, sheets)
    return made


def change_rows(d, diff):
    w = d["words"]
    return [[w[x["tag"]], x["id"], x["was"], x["now"], x["why"] or w["no_reason"], ", ".join(x["tests"]) or "–"] for x in diff]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("tests", "trace", "handover", "compare"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("second", nargs="?")
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--since", type=pathlib.Path)
    a = ap.parse_args()
    try:
        d = flows.load(a.file)
        if a.job == "tests":
            path = a.out or a.file.with_suffix(".xlsx")
            made = write_tests(d, flows.load(a.since) if a.since else None, path)
            print("Wrote %s: %d test cases for %d use cases" % (path, len(made), len(d["cases"])))
            bare = [c["id"] for c in d["cases"] if not c["accept"]]
            if bare:
                print("No criterion, so no test: %s" % ", ".join(bare))
            return 1 if bare else 0
        if a.job == "trace" and a.second:
            known = {i for _, i in things(d)}
            if a.second not in known:
                raise flows.Wrong("there is no %s" % a.second)
            for k, v in touched(d, a.second).items():
                print("%-8s %s" % (k, ", ".join(v) or "–"))
            return 0
        if a.job == "trace":
            if not a.out:
                raise flows.Wrong("name an ID, or a file with --out")
            reach = {r["id"]: touched(d, r["id"]) for r in d["rules"]}
            screens = {screen_id(d, k): s["name"] for k, s in d["screens"].items()}
            a.out.write_text(json.dumps({"requirements": [dict({"id": r["id"], "title": r["rule"]}, **({} if reach[r["id"]]["screens"] else {"targets": [{"kind": "rule", "id": r["id"]}]})) for r in d["rules"]] + [{"id": c["id"], "title": c["name"]} for c in d["cases"]],
                                         "screens": [{"id": i, "name": n, "requirements": [r for r in reach if i in reach[r]["screens"]] + touched(d, i)["cases"]} for i, n in screens.items()],
                                         "tests": [{"id": t["id"], "requirements": t["rules"] + [t["case"]], "screens": [screen_id(d, k) for k in t["screens"]]} for t in tests(d)]}, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Wrote %s" % a.out)
            return 0
        if a.job == "handover":
            found, unseen = handover(d)
            for x in found:
                print("%s  %s  %s" % (x["code"], x["where"], x["finding"]))
            if unseen:
                print("Not looked at, because their buttons are not listed (\"buttons\"): %s" % ", ".join(unseen))
            print("Nothing found; a person decides" if not found else "%d points before the hand-over; a person decides" % len(found))
            return 1 if found else 0
        if not a.second:
            raise flows.Wrong("compare needs the old and the new file")
        new = flows.load(a.second)
        diff = changes(d, new)
        for r in change_rows(new, diff):
            print(" | ".join(r))
        print("%d differences" % len(diff))
        return 1 if diff else 0
    except (flows.Wrong, OSError) as x:
        print("Stopped: %s" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/flows.py`

```python
#!/usr/bin/env python3
"""Turn the use cases of a feature into a flow document in a Figma design file: checks the content, lays it out on numbered pages of one width, one for each use case, writes the history of versions, and makes the code that builds the pages. Standard library only, no network.

  python flows.py example flows.json                an invented feature with three use cases and one shared part, to begin from
  python flows.py check flows.json                  what is too long, has no way out, or belongs into a use case of its own
  python flows.py build flows.json --out parts/     1.js, 2.js ...: run them in order with the tool that runs code in a Figma file

The rules and the form of the file stand in references/flow-pages.md. It builds nothing itself and does not know whether a flow is right.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, copy, json, pathlib, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 46000                          # a tool takes about 50 000 letters of code in one call
WORDS = {"overview": "Overview", "screens": "Screens", "flow": "Flow", "states": "States", "about": "About this use case", "facts": "Facts", "actor": "Who", "trigger": "Starts when", "before": "Needed before", "result": "Done when", "notes": "Notes for building", "key": "Key",
         "k_action": "What the person does", "k_system": "What the system does", "k_alt": "Another way (A)", "k_error": "Goes wrong (E)", "back": "Back to {}", "go": "Goes on in {}", "end": "Ends here", "count": "{} screens, {} branches", "moments": "{} moments, {} branches", "next": "Leads to {}",
         "shared": "Shared parts", "nothing": "Nothing shown", "else": "What else can happen", "sketch": "Screens are sketches", "head": ["Screen", "When", "What it shows", "What follows"],
         "fail": "If it fails", "rules": "Rules and data", "rule": "Business rules", "data": "Data that is entered", "accept": "Acceptance criteria", "criteria": "{} criteria", "rights": "Who may do what", "case": "Use case", "yes": "Yes", "no": "No", "open": "Open questions", "object": "States of {}", "proves": "Main path",
         "rule_head": ["ID", "Rule", "Source", "Applies at", "If it is not met"], "data_head": ["Field", "Needed", "What is accepted", "Message if not"], "accept_head": ["ID", "Given", "When", "Then", "Proves"], "open_head": ["Question", "Who decides", "Concerns"], "move_head": ["No.", "From", "What happens", "Condition", "To", "Use case"],
         "new": "New", "changed": "Changed", "removed": "Removed", "changes": "Changes", "since": "compared with {}", "no_reason": "Reason not recorded", "looks": "Only the look has changed", "again": "Run again",
         "change_head": ["Kind", "ID", "Before", "Now", "Reason", "Tests to run"], "cover": "Cover", "kind": "UX/UI flow", "contents": "Contents", "history": "Version history", "first": "First version", "no_compare": "Not compared: the file of the version before is missing", "no_change": "No change in the content", "more": "and {} more", "no_row": "This version has no row in the history yet: build it once",
         "cover_facts": ["Version", "Status", "Date", "Made by", "Approved by", "Holds"], "not_yet": "Not yet", "holds": "{} use cases, {} screens, {} tests", "history_head": ["Version", "Date", "By", "What changed", "Tests to run"],
         "page": "Page {} of {}", "from": "From step {}", "whole": "The whole feature", "else_head": ["ID", "When", "What every display does", "Then"],
         "hand": "Before the hand-over", "hand_head": ["Looked at", "Result", "Where"], "good": "Good", "points": "{} points", "unseen": "{} not looked at",
         "checks": ["Each use case has a short flow of its own", "Branches and errors have a way on", "Every button leads somewhere", "Rules are applied and have a source", "Every branch and rule has a criterion", "Questions are answered, rules are agreed", "Screens are the design, not a sketch", "Cover and history are complete"],
         "f_lead": '"{}" leads nowhere: name its target in "exits"', "f_dead": "A dead end: nothing leads on from here", "f_prop": "A proposal, nobody has agreed to it yet", "f_sketch": "{} screens are sketches, not the design",
         "k_main": "Main path", "k_other": "Other way", "k_err": "Error", "k_rule": "Rule", "k_data": "Wrong value", "wrong": "{}: enter a value that is not allowed (allowed: {})",
         "x_tests": "Test cases", "x_test_head": ["Test", "Use case", "Kind", "Given", "Steps", "Expected", "Screens", "Rules", "Criterion", "Change", "Result", "Tester", "Date", "Note"], "x_results": ["Passed", "Failed", "Blocked"],
         "x_trace": "Trace", "x_trace_head": ["ID", "Rule or branch", "Source or use case", "Use cases", "Applies at", "Screens", "Tests"], "x_screens": "Screens", "x_screen_head": ["Screen", "Name", "Used at", "Tests", "Other ways out"], "x_hand": "Before hand-over", "x_hand_head": ["Code", "Where", "Finding"]}
PER = {"tall": (5, 4, 6), "wide": (2, 2, 4)}                                           # screens side by side on the main path and in the branches, and at most on a main path: phones, wide screens
CASES, PHASES, STACK, NOTES, LABEL, MOMENTS = 12, 5, 4, 5, 6, 4
KINDS = ("overview", "about", "path", "branches", "lanes", "tables")
WIDTH, ROLES, STATES, MOVES = 1776, 6, 5, 8                                        # what a page holds between its margins; columns of the rights; size of the picture of states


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
        if s.get("ui") and all(p.get("k") == "card" for p in s["ui"]):
            raise Wrong('screen %s: a card alone is a part of a screen. Draw what it stands on before it ("map", "strip" or other parts)' % k)
    marks = [s.get("id", k) for k, s in d["screens"].items()]
    if len(set(marks)) != len(marks):
        raise Wrong("every screen needs an id of its own")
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
    business(d, ids)
    return d


def business(d, ids):
    """The parts that make the flows a specification: rules, rights, states of the object, data, criteria, open questions. All of them may be absent."""
    known = []
    for r in d.setdefault("rules", []):
        need(r, "rules", "id", "rule")
        known.append(r["id"])
    if len(set(known)) != len(known):
        raise Wrong("every rule needs an id of its own")
    for c in d["cases"]:
        w, places = "use case %s" % c["id"], {str(i + 1) for i in range(len(c.get("moments") or c["main"]))} | {e["id"] for e in c["branches"]}
        for r in c.setdefault("rules", []):
            need(r, w + ", rules", "id")
            if r["id"] not in known:
                raise Wrong("%s: there is no rule %s" % (w, r["id"]))
            r["at"] = [str(x) for x in r.get("at", [])]
            if set(r["at"]) - places:
                raise Wrong("%s: %s applies at a step or branch that is not there" % (w, r["id"]))
        for r in c.setdefault("data", []):
            if len(r) != 4:
                raise Wrong("%s: a row of data has four cells" % w)
        may = {"main"} | {e["id"] for e in c["branches"]} | {r["id"] for r in c["rules"]}
        for a in c.setdefault("accept", []):
            need(a, w + ", accept", "id", "given", "when", "then", "proves")
            if set(a["proves"]) - may:
                raise Wrong('%s %s: "proves" names a branch or a rule that this use case does not have' % (w, a["id"]))
        if len({a["id"] for a in c["accept"]}) != len(c["accept"]):
            raise Wrong("%s: every criterion needs an id of its own" % w)
        if set(c.get("rights", {})) - set(d.get("roles", [])):
            raise Wrong("%s: rights name a role that is not in \"roles\"" % w)
    for q in d.setdefault("open", []):
        need(q, "open", "question", "who")
    o = d.get("object")
    if o:
        need(o, "object", "name", "states", "moves")
        for s in o["states"]:
            need(s, "object, states", "name")
        names = [s["name"] for s in o["states"]]
        for m in o["moves"]:
            need(m, "object, moves", "from", "event", "to")
            if m["from"] not in names or m["to"] not in names or m.get("case") and m["case"] not in ids:
                raise Wrong("object: the move '%s' names a state or use case that is not there" % m["event"])


def grid(d):
    return PER["tall" if d["device"]["w"] <= d["device"]["h"] else "wide"]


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
    lost = [k for k in ("version", "date", "author") if not d.get(k)]
    if lost:
        say("cover", "FLW-14", "the cover and the history need: %s" % ", ".join(lost))
    for c in d["cases"]:
        i, main = c["id"], c.get("moments") or c["main"]
        most = MOMENTS if c.get("lanes") else g[2]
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
    specify(d, say)
    used = {x for c in d["cases"] for x in screens_of(c)}
    for k in d["screens"]:
        if k not in used:
            say("screens", "FLW-01", '"%s" stands in no flow' % k)
    return out


def specify(d, say):
    """What a specification needs. With "spec": true every use case has to have it; without, only what is there is looked at."""
    spec, applied = d.get("spec"), {r["id"] for c in d["cases"] for r in c["rules"]}
    for r in d["rules"]:
        if r["id"] not in applied:
            say("rules", "FLW-08", "%s is applied in no use case" % r["id"])
        if not r.get("source"):
            say("rules", "FLW-08", "%s has no source: name it, or say that it is proposed and who decides" % r["id"])
    for c in d["cases"]:
        i, proved = c["id"], {x for a in c["accept"] for x in a["proves"]}
        if spec and not c["accept"]:
            say(i, "FLW-09", "a specification without acceptance criteria")
        if c["accept"]:
            rest = [x for x in ["main"] + [e["id"] for e in c["branches"]] + [r["id"] for r in c["rules"]] if x not in proved]
            if rest:
                say(i, "FLW-09", "no criterion proves %s" % ", ".join("the main path" if x == "main" else x for x in rest))
        if spec and not c.get("states"):
            say(i, "FLW-07", "a specification without its states")
        if spec and not c.get("shared") and d.get("roles") and not c.get("rights"):
            say(i, "FLW-08", "it is not said which role may do it")
    if spec and not d.get("roles"):
        say("overview", "FLW-08", 'no "roles": who may do what is not said')
    if len(d.get("roles", [])) > ROLES:
        say("overview", "FLW-08", "%d roles, %d at most in one table" % (len(d["roles"]), ROLES))
    if "[TO CONFIRM" in json.dumps({k: v for k, v in d.items() if k != "open"}, ensure_ascii=False) and not d["open"]:
        say("overview", "FLW-10", 'something is marked [TO CONFIRM], but "open" does not say who decides')
    o = d.get("object")
    if o:
        for k, s in enumerate(o["states"]):
            if k and not any(m["to"] == s["name"] != m["from"] for m in o["moves"]):
                say("object", "FLW-10", '"%s" is never reached' % s["name"])
            if not s.get("final") and not any(m["from"] == s["name"] != m["to"] for m in o["moves"]):
                say("object", "FLW-10", '"%s" has no way out; mark it "final" if it is an end' % s["name"])
        if len(o["states"]) > STATES or len(o["moves"]) > MOVES:
            say("object", "FLW-10", "%d states and %d moves; %d and %d fit on the page" % (len(o["states"]), len(o["moves"]), STATES, MOVES))


def runs(n, per):
    """First and last of what stands in one row; the last screen of a row is the first of the next, so no arrow is lost."""
    out, a = [], 0
    while True:
        b = min(a + per, n)
        out.append((a, b))
        if b == n:
            return out
        a = b - 1


def sheets(d, c):
    """What developers and testers need of one use case, as tables: other ways (of moments), rules, data, states, criteria."""
    w, rule = d["words"], {r["id"]: r for r in d["rules"]}
    tag = lambda i: d["tags"].get("%s %s" % (c["id"], i))
    out = [{"title": w["rule"], "head": w["rule_head"], "ws": [90, 760, 300, 140, 0], "rows": [[r["id"], rule[r["id"]]["rule"], rule[r["id"]].get("source", "–"), ", ".join(r["at"]) or "–", r.get("broken", "–")] for r in c["rules"]], "tags": [d["tags"].get(r["id"]) for r in c["rules"]]},
           {"title": w["data"], "head": w["data_head"], "ws": [260, 110, 760, 0], "rows": c["data"], "tags": [tag(r[0]) for r in c["data"]]},
           {"title": w["states"], "head": w["head"], "ws": [300, 420, 620, 0], "rows": c.get("states", []), "tags": [tag("%s: %s" % (r[0], r[1])) for r in c.get("states", [])]},
           {"title": w["accept"], "head": w["accept_head"], "ws": [90, 440, 380, 560, 0], "rows": [[a["id"], a["given"], a["when"], a["then"], ", ".join(w["proves"] if x == "main" else x for x in a["proves"])] for a in c["accept"]], "tags": [tag(a["id"]) for a in c["accept"]]}]
    if c.get("lanes"):
        out.insert(0, {"title": w["else"], "head": w["else_head"], "ws": [90, 420, 820, 0], "rows": [[e["id"], e["when"], e["shows"], e["then"]] for e in c["branches"]], "tags": [tag(e["id"]) for e in c["branches"]]})
    return [t for t in out if t["rows"]]


def feature(d, old):
    """The pages before the use cases: cover, history with changes, overview with rights, states of the object, open questions and the look before the hand-over."""
    import flow_specs
    w, o, roles = d["words"], d.get("object"), d.get("roles")
    table = lambda title, head, ws, rows, **more: dict({"kind": "tables", "title": title, "tables": [{"head": head, "ws": ws, "rows": rows}]}, **more)
    state = d.get("status") or ", ".join(dict.fromkeys(c["status"] for c in d["cases"]))
    holds = w["holds"].format(len(d["cases"]), len(d["screens"]), len(flow_specs.tests(d)))
    cover = {"name": w["cover"], "facts": [[a, str(b or "–")] for a, b in zip(w["cover_facts"], (d.get("version"), state, d.get("date"), d.get("author"), d.get("approved") or w["not_yet"], holds))]}
    past = [table("", w["history_head"], [150, 130, 230, 1000, 0], [[r["version"], r.get("date") or "–", r.get("by") or "–", r["what"], "\n".join(r.get("tests", [])) or "–"] for r in reversed(d.get("history", []))])]
    if old:
        past.append(table("%s %s" % (w["changes"], w["since"].format(old.get("version", "–"))), w["change_head"], [70, 230, 400, 420, 330, 0], [r[:-1] + [r[-1].replace(", ", "\n")] for r in d["changes"]]))
    view = [{"kind": "overview", "title": "", "phases": d["phases"]}]
    if roles:
        cell = lambda v: w["yes"] if v is True else w["no"] if v in (None, False) else v
        view.append(table(w["rights"], [w["case"]] + roles, [520] + [(1256 - 32 * len(roles)) // len(roles)] * (len(roles) - 1) + [0], [["%s %s" % (c["id"], c["name"])] + [cell(c.get("rights", {}).get(r)) for r in roles] for c in d["cases"] if not c.get("shared")]))
    if o:
        names = [s["name"] for s in o["states"]]
        view.append(table(w["object"].format(o["name"]), w["move_head"], [50, 240, 460, 440, 240, 0], [[str(i + 1), m["from"], m["event"], m.get("guard", "–"), m["to"], m.get("case", "–")] for i, m in enumerate(o["moves"])],
                          chart={"states": [{"n": s["name"], "f": bool(s.get("final"))} for s in o["states"]], "moves": [[names.index(m["from"]), names.index(m["to"])] for m in o["moves"]]}))
    if d["open"]:
        view.append(table(w["open"], w["open_head"], [1000, 400, 0], [[q["question"] + (" " + q["answer"] if q.get("answer") else ""), q["who"], ", ".join(q.get("cases", [])) or "–"] for q in d["open"]]))
    if d.get("spec"):
        view.append(table(w["hand"], w["hand_head"], [820, 320, 0], flow_specs.board(d)))
    return [cover, {"name": w["history"], "title": w["history"], "over": w["whole"], "blocks": past}, {"name": w["overview"], "title": d.get("title") or w["overview"], "over": w["whole"], "blocks": view}]


def page_of(d, c):
    """The one page of a use case, from top to bottom: what it is about, the path, the branches, the tables."""
    w, (per, few, _), at = d["words"], grid(d), {}
    for r in c["rules"]:
        for x in r["at"]:
            at.setdefault(x, []).append(r["id"])
    lanes, steps = c.get("lanes"), [] if c.get("lanes") else [m for p in [c["main"]] + [e["screens"] for e in c["branches"]] for m in p[:-1]]
    key = [["action", w["k_action"], 0, 1]] + ([["ink", w["k_system"], 0 if lanes else 1, 0]] if any(not m.get("tap") for m in (c["moments"][:-1] if lanes else steps)) else [])
    if not lanes:
        key += ([["ink", w["k_alt"], 0, 1]] if any(e["kind"] == "alt" for e in c["branches"]) else []) + ([["bad", w["k_error"], 1, 1]] if any(e["kind"] == "error" for e in c["branches"]) else [])
    out = [{"kind": "about", "goal": c["goal"], "notes": c.get("notes", []), "facts": [[w[k], c[k]] for k in ("actor", "trigger", "before", "result", "fail") if c.get(k)]}]
    whole = c["moments"] if lanes else c["main"]
    broad = lanes and any(x.get("w", 0) > 2 * x.get("h", 1) for x in lanes)              # very wide displays: two moments in a row, or nothing on them can be read
    for i, (a, b) in enumerate([(n, min(n + 2, len(whole))) for n in range(0, len(whole), 2)] if broad else runs(len(whole), 3 if lanes else per)):
        some = [dict(m, no=str(a + k + 1), rules=at.get(str(a + k + 1))) for k, m in enumerate(whole[a:b])]
        if broad and b < len(whole):
            some[-1]["on"] = str(b + 1)
        for k, m in enumerate([] if lanes else some):
            go = [{"id": e["id"], "kind": e["kind"], "tap": e.get("tap")} for e in c["branches"] if e["from"] == a + k + 1] if k or not i else []       # a screen shown twice names its branches once
            if go:
                m["go"] = go
        out.append(dict({"kind": "lanes" if lanes else "path", "name": c["id"], "lanes" if lanes else "steps": lanes or some}, **({"moments": some, "cols": 2 if broad else 3} if lanes else {}), **({} if i else {"title": w["proves"], "key": key})))
    if not lanes and c["branches"]:
        groups, room = [[]], few
        for e in c["branches"]:
            n = len(e["screens"])
            if n > room and groups[-1]:
                groups.append([])
                room = few
            room -= n
            groups[-1].append({"id": e["id"], "kind": e["kind"], "where": w["from"].format(e["from"]), "when": e["when"], "to": e["to"], "back": e["to"].isdigit() and int(e["to"]) <= e["from"], "then": e["then"], "tag": d["tags"].get("%s %s" % (c["id"], e["id"])), "rules": at.get(e["id"]), "steps": [dict(m, no=e["id"] + (".%d" % (k + 1) if n > 1 else "")) for k, m in enumerate(e["screens"])]})
        out += [dict({"kind": "branches", "name": c["id"], "groups": g, "cols": max(few, sum(len(e["steps"]) for e in g))}, **({} if i else {"title": w["else"]})) for i, g in enumerate(groups)]
    found = sheets(d, c)
    if found:
        out.append({"kind": "tables", "tables": found})
    return {"id": c["id"], "name": "%s %s" % (c["id"], c["name"]), "title": c["name"], "over": c.get("phase") or w["shared"], "status": c["status"], "tag": d["tags"].get(c["id"]), "blocks": out}


def ready(d, old=None):
    """The content as figma_flows.js reads it: every page with its number, its place and its texts."""
    d = copy.deepcopy(d)
    w, d["tags"] = d["words"], {}
    if old:
        import flow_specs
        diff = flow_specs.changes(old, d)
        d["changes"] = flow_specs.change_rows(d, diff) or [["–", "–", "–", w["no_change"], "–", "–"]]
        d["tags"] = {x["id"]: x["tag"] for x in diff if x["tag"] != "removed"}
        for x in diff:
            i = x["id"].split(" ")[0]
            if any(c["id"] == i for c in d["cases"]):
                d["tags"].setdefault(i, "changed")
    for k, s in d["screens"].items():
        s["id"], s["tag"] = s.get("id", k), d["tags"].get(s.get("id", k))
    d["phases"] = d.get("phases") or list(dict.fromkeys(c["phase"] for c in d["cases"] if not c.get("shared")))
    sketch = any(s.get("ui") for s in d["screens"].values())
    d["topic"] = "%s · %s" % (d["name"], w["kind"])
    d["stamp"] = " · ".join(str(x) for x in (d.get("version"), d.get("date"), d.get("remark"), w["sketch"] if sketch else None) if x)
    for c in d["cases"]:
        for e in c["branches"]:
            e["then"] = e.get("then") or (w["end"] if e["to"] == "end" else (w["back"] if e["to"].isdigit() else w["go"]).format(e["to"]))
    d["pages"] = [dict(p, no=i) for i, p in enumerate(feature(d, old) + [page_of(d, c) for c in d["cases"]], 1)]
    d["total"], first, small = len(d["pages"]), {p["id"]: p["no"] for p in d["pages"] if p.get("id")}, []
    for c in d["cases"]:
        to = list(dict.fromkeys(c.get("leads", []) + [e["to"] for e in c["branches"] if e["to"] != "end" and not e["to"].isdigit()]))
        count = (w["moments"] if c.get("lanes") else w["count"]).format(len(c["moments"]) if c.get("lanes") else len(set(screens_of(c))), len(c["branches"])) + (" · " + w["criteria"].format(len(c["accept"])) if c["accept"] else "")
        small.append({"id": c["id"], "name": c["name"], "phase": c.get("phase"), "shared": c.get("shared"), "status": c["status"], "tag": d["tags"].get(c["id"]), "count": count, "next": w["next"].format(", ".join(to)) if to else "", "no": first[c["id"]]})
    for p in d["pages"]:
        for b in p.get("blocks", []):
            if b["kind"] == "overview":
                b["cases"] = small
            for e in b.get("groups", []):
                e["no"] = first.get(e["to"])
    d["pages"][0]["list"] = [["", p["name"], p["no"], None] for p in d["pages"][1:3]] + [[x["id"], x["name"], x["no"], x["tag"]] for x in small]
    return d


def parts(d, old=None):
    """The code for Figma, in as few parts as the size of one call allows: the screens, then the pages; the last part links them."""
    d = ready(d, old)
    code = "\n".join(l for l in (HERE / "figma_flows.js").read_text(encoding="utf-8").split("\n") if not l.startswith("//"))
    drawn = [k for k, s in d["screens"].items() if not s.get("node")]
    said = ("page", "kind", "contents", "shared", "facts", "notes", "key", "rule", "else", "nothing", "screens", "new", "changed")
    def make(job):
        keep = set(drawn[slice(*job["screens"])]) if job.get("screens") else set()
        some = dict({k: d[k] for k in ("name", "topic", "goal", "remark", "stamp", "device", "total", "colors", "font") if d.get(k)}, words={k: d["words"][k] for k in said}, **({"watermark": False} if d.get("watermark") is False else {}), pages=d["pages"][slice(*job["pages"])] if job.get("pages") else [],
                    screens={k: {x: y for x, y in s.items() if y is not None and x not in ("exits", "buttons") and (x != "ui" or k in keep)} for k, s in d["screens"].items()})
        return code.replace("/*DECK*/null", json.dumps(some, ensure_ascii=False, separators=(",", ":")), 1).replace("/*JOB*/null", json.dumps(job), 1)
    todo, out, job, last = [("screens", i) for i in range(len(drawn))] + [("pages", i) for i in range(d["total"])], [], {"first": True}, None
    for n, (kind, i) in enumerate(todo, 1):
        end = {"last": True} if n == len(todo) else {}
        new = dict(job, **{kind: [job.get(kind, [i])[0], i + 1]}, **end)
        text = make(new)
        if len(text) > SIZE and last:
            out.append(last)
            new = dict({kind: [i, i + 1]}, **end)
            text = make(new)
        if len(text) > SIZE:
            raise Wrong("%s alone is too large for one call: shorten its texts" % ("a screen" if kind == "screens" else "page %d, %s," % (i + 1, d["pages"][i]["name"])))
        job, last = new, text
    return out + [last]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=("example", "check", "build"))
    ap.add_argument("file", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--since", type=pathlib.Path, help="the file of the version before; without it the copy is taken that the last build kept")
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
            import flow_specs
            old, note = flow_specs.record(a.file, a.since)
            print(note)
            for i, text in enumerate(parts(load(a.file), old), 1):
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
         "choice": ("yes", "no"), "roadmap": ("lanes",), "tree": ("root", "branches"), "quote": ("text", "who"), "picture": ("caption", "points"), "compare": ("before", "after"), "table": ("head", "rows"), "journey": ("phases",), "blueprint": ("steps",)}
MOST = {"bars": ("items", 8, 12), "targets": ("items", 4, 6), "tradeoffs": ("items", 4, 6), "cards": ("items", 4, 4), "roadmap": ("lanes", 4, 3), "tree": ("branches", 5, 3), "table": ("rows", 6, 10), "journey": ("phases", 5, 3), "blueprint": ("steps", 5, 3)}   # list, most on a slide, most on an A4 page
ROOMY = {"table": 60, "bars": 12, "cards": 5}                                      # a report page grows with its content: a table stays whole
ROLES = ("finding", "question", "idea", "limit")                                  # the kinds of page that are told apart at a glance
FIELDS = {"bars": ("items", ("label", "value")), "targets": ("items", ("label", "from", "to")), "tradeoffs": ("items", ("left", "right", "at")), "cards": ("items", ("title",)), "roadmap": ("lanes", ("name", "items")), "tree": ("branches", ("label",)),
          "journey": ("phases", ("name", "feels")), "blueprint": ("steps", ("name",)), "map": ("points", ("name", "x", "y")), "line": ("series", ("name", "values")), "canvas": ("series", ("name", "values"))}
CELL = {"journey": 14, "blueprint": 11, "table": 12, "tree": 9, "roadmap": 14, "cards": 24}                             # most words in one cell
WORDS_IN = {"text", "title", "label", "does", "pain", "chance", "customer", "front", "back", "support", "why", "note", "caption", "name", "left", "right", "who", "root"}
BELOW = ("statement", "bars", "line", "map", "canvas", "targets", "tradeoffs", "cards", "choice", "roadmap", "tree", "quote", "table")         # may stand below another part on an A4 page
PICTURED = set(NEEDS) - {"cover", "statement", "quote", "table", "choice"}
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|errors?|defects?|lỗi|mục|befunde?|fehler)\s*#?\d+(?:\s*(?:,|–|-|and|và|und)\s*\d+)*[^()\[\]]*[)\]]|\b[A-Z]{2,5}-\d{1,3}\b", re.I)   # "(findings 6, 10)", "PAG-04": the reader has to look it up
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
    if d.setdefault("format", "report") not in ("report", "slide", "a4"):
        raise Wrong('format is "report" (1920 wide, at least 1080 high), "slide" (1920 x 1080, projected) or "a4" (1240 x 1754)')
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
        if p.get("role") not in (None,) + ROLES:
            raise Wrong('page %d: role is one of %s' % (i, ", ".join(ROLES)))
        if kind in FIELDS:
            name, need = FIELDS[kind]
            for x in p[name]:
                for k in need:
                    if not isinstance(x, dict) or x.get(k) is None:
                        raise Wrong('page %d (%s): every entry of "%s" needs "%s"' % (i, kind, name, k))
        if kind == "compare" and any(not isinstance(p[k], dict) or not p[k].get("caption") for k in ("before", "after")):
            raise Wrong('page %d (compare): "before" and "after" each need a "caption"' % i)
        if kind in ("picture", "compare"):
            for x in ([p] if kind == "picture" else [p["before"], p["after"]]):
                for m in x.get("marks", []):
                    if not isinstance(m, dict) or any(not isinstance(m.get(k), (int, float)) or not 0 <= m[k] <= 1 for k in "xywh"):
                        raise Wrong('page %d (%s): a mark needs "x", "y", "w" and "h" from 0 to 1' % (i, kind))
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
        most, rows = a4 if d["format"] == "a4" else ROOMY.get(p["kind"], slide) if d["format"] == "report" else slide, p[name]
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
            if k not in ("kind", "also", "source", "icon", "touch", "fail", "wait", "basis", "unit", "node", "role"):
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
        limit, total = {"journey": 170, "blueprint": 170, "table": 130, "tree": 110, "roadmap": 110}.get(kind, 85) * {"a4": 1.3, "report": 2.2}.get(d["format"], 1), sum(count(t) for k, t in all_text if t != p["title"])
        if total > limit and not (kind == "table" and d["format"] == "report"):
            say(i, "PAG-03", "%d words beside the title; about %d fit and are read" % (total, limit))
        cell = CELL.get(kind, 0) * (2 if d["format"] == "report" else 1)
        if cell:
            for k, t in all_text:
                if count(t) > cell and t not in (p["title"], p.get("note")):
                    say(i, "PAG-03", "'%s...' has %d words; %d at most in one field here" % (" ".join(t.split()[:4]), count(t), cell))
        if whole.get("also") and kind in MOST and len(p[MOST[kind][0]]) > MOST[kind][2]:
            say(i, "PAG-03", "%d entries in a part that shares its page; give it a page of its own" % len(p[MOST[kind][0]]))
        if kind == "table" and len(p["head"]) > (4 if d["format"] == "a4" else 6):
            say(i, "PAG-04", "%d columns: divide, or show what matters as a picture" % len(p["head"]))
        if kind == "map" and len(p["points"]) > 9:
            say(i, "PAG-03", "%d points; nine at most can be told apart" % len(p["points"]))
        if kind == "canvas" and (len(p["factors"]) > 8 or len(p["series"]) > 4):
            say(i, "PAG-03", "eight factors and four lines at most")
        if kind != "cover" and not (p.get("source") or whole.get("source")) and (kind in ("bars", "line", "targets", "map", "canvas", "quote") or any(FIGURE.search(t) for _, t in all_text)):
            say(i, "PAG-05", "a number, a comparison or a quote without source")
        if kind == "compare" and len(p.get("points", [])) > 3:
            say(i, "PAG-08", "%d points; three at most: what it does to people, what changed" % len(p["points"]))
        if kind != "table":
            for k, t in all_text:
                hit = LOOK_UP.search(t)
                if hit:
                    say(i, "PAG-10", "'%s' has to be looked up; say the thing itself, numbers and codes belong in the list at the end" % hit.group(0))
        if kind == "journey" and any(x.get("basis") not in ("researched", "assumed") for x in p["phases"]):
            say(i, "PAG-05", "a phase does not say whether it is researched or assumed")
    inner = [p for _, p, _ in flat if p["kind"] != "cover"]
    for i in range(2, len(pages)):
        if pages[i]["kind"] == pages[i - 1]["kind"] == pages[i - 2]["kind"]:
            say(i + 1, "PAG-12", "the third page in a row of the kind %s; show this one in another way" % pages[i]["kind"])
    if d.get("about") == "review":
        for i, p, _ in flat:
            if p["kind"] != "cover" and not (p.get("role") or p.get("label")):
                say(i, "PAG-11", "neither role nor label: nobody sees at once whether it is a finding, a question, an idea or a limit")
    tables, pictured = sum(p["kind"] == "table" for p in inner), sum(p["kind"] in PICTURED for p in inner)
    if tables > 1 and tables * 5 > len(inner):
        say(0, "PAG-04", "%d of %d pages are tables; one in five at most" % (tables, len(inner)))
    if len(inner) > 3 and pictured * 2 < len(inner):
        say(0, "PAG-04", "only %d of %d pages carry a chart, a map or a picture" % (pictured, len(inner)))
    if d.get("about") == "review":
        shown = [i for i, p, _ in flat if p["kind"] in ("compare", "picture")]
        if not any(p["kind"] == "compare" for p in inner):
            say(0, "PAG-08", "a review without a screen before and after")
        early = [i for i, p, _ in flat if p["kind"] == "table" and shown and i < max(shown)]
        if early:
            say(early[0], "PAG-04", "a table before the pictures; in a review the full list stands at the end")
    if d["format"] != "a4" and len(pages) > 20:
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
        print("%d pages, %s: %s" % (len(d["pages"]), {"slide": "1920 x 1080, projected", "report": "1920 wide, report", "a4": "1240 x 1754"}[d["format"]], "%d findings" % len(found) if found else "no finding"))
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

## File: `scripts/review_deck.js`

// Builds a review as a deck in a Figma design file: real layers, two faces, one main colour in variables. Made by review_deck.py, which puts the content in the place of DECK and the page to begin with in FROM.
const D = /*DECK*/null, FROM = 0;
const all = await figma.listAvailableFontsAsync(), has = (f, s) => all.some(x => x.fontName.family === f && x.fontName.style === s), face = (f, ...s) => { const q = s.find(x => has(f, x)); if (!q) throw new Error('The font ' + f + ' is not here. Name another in "fonts".'); return {family: f, style: q}; };
const FT = (D.fonts || {}).title || 'Source Serif 4', FX = (D.fonts || {}).text || 'Be Vietnam Pro', E = face(FT, 'SemiBold', 'Semi Bold', 'Bold'), EB = face(FT, 'Bold', 'SemiBold'), EM = face(FT, 'Medium', 'Regular'), B = face(FX, 'Medium', 'SemiBold', 'Semi Bold', 'Bold'), R = face(FX, 'Regular'); for (const f of [E, EB, EM, B, R]) await figma.loadFontAsync(f);
const HEX = Object.assign({main: '#0A6E78', second: '#85CED1', ground: '#F7F8FA', ground2: '#EEF0F3', line: '#DDE1E7', head: '#2B3442', ink: '#1F2632', soft: '#5B6573', paper: '#FFFFFF', muted: '#A9B2BE', device: '#05080C', rim: '#8A94A3', mark: '#DB2777', bad: '#C62828', badground: '#FDECEC', mid: '#E9A23B', good: '#0B6B3A', goodground: '#E3F4EA'}, D.colors || {});
const WD = Object.assign({part: 'Part', inpart: 'In this part', page: 'Page', author: 'Author', approver: 'Approver', topic: 'Subject', question: 'Question', department: 'Department', waits: 'What waits for it', why: 'Why', open: 'Not concluded', today: 'Today', next: 'Proposal', first: 'Correct first', small: 'Small change, large effect', target: 'Target', logo: 'LOGO', screen: 'Put the screen here'}, D.words || {});
const L = 72, W = 1776, END = 1848, TOP = 200;
let page = figma.root.children.find(p => p.name === D.name); if (page && FROM === 0 && page.children.length) throw new Error('A page "' + D.name + '" with content is there already. Take another name, nothing was changed.'); if (!page) { page = figma.createPage(); page.name = D.name; } await figma.setCurrentPageAsync(page);
const cs = await figma.variables.getLocalVariableCollectionsAsync(); let col = cs.find(c => c.name === 'Deck: ' + D.name); const V = {}; if (!col) { col = figma.variables.createVariableCollection('Deck: ' + D.name); for (const k in HEX) { const v = figma.variables.createVariable(k, col, 'COLOR'); v.scopes = ['ALL_FILLS', 'STROKE_COLOR']; v.setValueForMode(col.modes[0].modeId, figma.util.rgb(HEX[k])); V[k] = v; } } else for (const id of col.variableIds) { const v = await figma.variables.getVariableByIdAsync(id); V[v.name] = v; }
const S = (c, o = 1) => [figma.variables.setBoundVariableForPaint({type: 'SOLID', color: figma.util.rgb(HEX[c]), opacity: o}, 'color', V[c])];
let f;
const put = (n, x, y, name) => { f.appendChild(n); n.x = x; n.y = y; if (name) n.name = name; return n; };
const t = (s, x, y, w, z, c = 'ink', font = R, al) => { const n = figma.createText(); n.fontName = font; n.fontSize = z; n.characters = String(s); n.fills = S(c); n.lineHeight = {unit: 'PERCENT', value: z > 90 ? 100 : z > 40 ? 122 : 140}; f.appendChild(n); n.textAutoResize = 'HEIGHT'; n.resize(w, n.height); if (al) n.textAlignHorizontal = al; n.x = x; n.y = y; return n; };
const link = (q, x, y, w, z = 18, lead = '') => { const list = [].concat(q).filter(Boolean); let s = lead; const at = []; list.forEach((l, i) => { if (i) s += '     '; at.push([s.length, s.length + l.text.length, l.url]); s += l.text; }); const n = t(s, x, y, w, z, 'soft'); for (const [a, b, url] of at) if (url) { n.setRangeHyperlink(a, b, {type: 'URL', value: url}); n.setRangeFills(a, b, S('main')); n.setRangeTextDecoration(a, b, 'UNDERLINE'); } n.name = 'Open the place'; return n; };
const caps = (s, x, y, w, c = 'main', z = 18, al) => { const n = t(String(s).toUpperCase(), x, y, w, z, c, B, al); n.letterSpacing = {unit: 'PERCENT', value: 10}; return n; };
const box = (x, y, w, h, c, r = 0, st, name = 'Block') => { const n = figma.createRectangle(); n.resize(Math.max(w, 1), Math.max(h, 1)); n.fills = c ? S(c) : []; n.cornerRadius = r; if (st) { n.strokes = S(st.c); n.strokeWeight = st.w || 2; if (st.d) n.dashPattern = st.d > 1 ? [14, 10] : [7, 5]; } return put(n, x, y, name); };
const rule = (x, y, w) => box(x, y, w, 1, 'line', 0, null, 'Line');
const mid = (s, x, y, w, h, z, c = 'ink', font = B) => { const n = t(s, x + 10, y, w - 20, z, c, font, 'CENTER'); n.y = y + (h - n.height) / 2; return n; };
const TONE = {plain: ['ground', 'ink'], next: ['ground2', 'main'], bad: ['badground', 'bad'], good: ['goodground', 'good'], main: ['main', 'paper'], off: [null, 'soft'], white: ['paper', 'ink']};
const SIGN = {good: ['good', '<path d="M7 12.5l3.5 3.5L17 9"/>'], next: ['main', '<path d="M7 12.5l3.5 3.5L17 9"/>'], bad: ['bad', '<path d="M8.5 8.5l7 7M15.5 8.5l-7 7"/>'], ask: ['mid', '<path d="M9.2 9.4a2.9 2.9 0 1 1 4.3 2.6c-1 .6-1.5 1.1-1.5 2.1M12 17.4v.1"/>']};
// a sign beside the colour: good, bad and not decided are told apart without seeing red and green
const sign = (k, x, y, z = 24) => { const n = figma.createNodeFromSvg('<svg xmlns="http://www.w3.org/2000/svg" width="' + z + '" height="' + z + '" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="12" fill="#000" stroke="none"/>' + SIGN[k][1] + '</svg>'); n.fills = []; for (const v of n.findAll(q => q.type !== 'FRAME' && q.type !== 'GROUP')) { if (v.strokes.length) v.strokes = S(k === 'ask' ? 'ink' : 'paper'); if (v.fills.length) v.fills = S(SIGN[k][0]); } return put(n, x, y, 'Sign ' + k); };
// the three levels of a finding: a shape and a colour of its own each, the same on every page
const LEVEL = [['bad', 'paper', '<path d="M8 1.5h8l6.5 6.5v8L16 22.5H8L1.5 16V8z" fill="#000" stroke="none"/><path d="M12 6.5v6.5M12 17v.1"/>'], ['mid', 'ink', '<path d="M12 2L23 21.5H1z" fill="#000" stroke="none"/><path d="M12 9v5.5M12 18v.1"/>'], ['second', 'ink', '<circle cx="12" cy="12" r="10.5" fill="#000" stroke="none"/><path d="M8 12h8"/>']];
const level = (k, x, y, z = 24) => { const n = figma.createNodeFromSvg('<svg xmlns="http://www.w3.org/2000/svg" width="' + z + '" height="' + z + '" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">' + LEVEL[k - 1][2] + '</svg>'); n.fills = []; n.findAll(q => q.type !== 'FRAME' && q.type !== 'GROUP').forEach((v, i) => { if (i) v.strokes = S(LEVEL[k - 1][1]); else v.fills = S(LEVEL[k - 1][0]); }); return put(n, x, y, 'Level ' + k); };
const signOf = (q, tone) => { const k = q && q.sign !== undefined ? q.sign : tone === 'good' || tone === 'bad' ? tone : null; return SIGN[k] ? k : null; };
const wide = n => { const w = n.width, x = n.x; n.textAutoResize = 'WIDTH_AND_HEIGHT'; const r = Math.min(n.width, w); n.textAutoResize = 'HEIGHT'; n.resize(w, n.height); n.x = x; return r; };     // a centred text moves when it is measured
const chip = (q, x, y, w, h = 84, tone = 'plain') => { const s = q.text || q, k = TONE[q.tone || tone]; box(x, y, w, h, k[0], 12, k[0] ? null : {c: 'line', w: 2, d: q.tone === 'off'}); const g = signOf(q, q.tone || tone); if (!g) return mid(s, x, y, w, h, 20, k[1]); const n = mid(s, x + 34, y, w - 34, h, 20, k[1]); sign(g, n.x + (n.width - wide(n)) / 2 - 34, y + h / 2 - 12); };
const head = (x, y, down) => { const q = figma.createPolygon(); q.resize(16, 14); q.fills = S('main'); q.rotation = down ? 180 : -90; put(q, x, y, 'Arrow head'); };
const right = (x, y, l) => { box(x, y - 1.5, l - 10, 3, 'main', 0, null, 'Arrow'); head(x + l, y - 8); }, down = (x, y, l) => { box(x - 1.5, y, 3, l - 10, 'main', 0, null, 'Arrow'); head(x + 8, y + l, 1); };
const dot = (x, y, d, c, name = 'Dot') => { const e = figma.createEllipse(); e.resize(d, d); e.fills = S(c); return put(e, x, y, name); };
const pin = (s, x, y, d = 40) => { const e = dot(x, y, d, 'mark', 'Number ' + s); e.strokes = S('paper'); e.strokeWeight = 3; mid(s, x - 12, y, d + 24, d, 18, 'paper'); };
let logo = page.findOne(n => n.type === 'COMPONENT' && n.name === 'Logo place'); if (!logo) { logo = figma.createComponent(); logo.name = 'Logo place'; logo.resize(230, 60); logo.fills = []; page.appendChild(logo); logo.x = -400; logo.y = 0; const keep = f; f = logo; box(1, 1, 228, 58, null, 8, {c: 'main', w: 3, d: 1}, 'Frame'); mid(WD.logo, 0, 0, 230, 60, 22, 'main').letterSpacing = {unit: 'PERCENT', value: 12}; f = keep; }
const mark = async (name, hash, w, h) => { let m = page.findOne(n => n.type === 'COMPONENT' && n.name === name); if (m || !hash) return m; m = figma.createComponent(); m.name = name; m.resize(w, h); m.fills = []; page.appendChild(m); m.x = -500; m.y = h * 2; const q = figma.createRectangle(); q.resize(w, h); q.name = 'Logo'; q.fills = [{type: 'IMAGE', imageHash: hash, scaleMode: 'FIT'}]; m.appendChild(q); return m; };
const own = await mark('Logo', (D.logo || {}).color, 250, 58), cover = await mark('Logo on the cover', (D.logo || {}).white, 340, 79);      // the team's logo, uploaded before; without it the dashed place
const setLogo = (x, y, c) => { const o = c ? cover : own; if (o) { put(o.createInstance(), c ? x : END - 250, c ? y - 4 : 42); return; } const g = logo.createInstance(); put(g, x, y); if (c) for (const n of g.findAll(n => 'strokes' in n)) { if (n.type === 'TEXT') n.fills = S(c); else n.strokes = S(c); } };
// a screen: a frame of this file (node) or a picture already uploaded (hash); marks are 0 to 1
const blank = []; const bare = async (q, x, y, w, name) => { let r = q.ratio || 9 / 16, n = q.node && await figma.getNodeByIdAsync(q.node); if (n) { r = n.height / n.width; const box1 = figma.createFrame(); box1.resize(w, w * r); box1.clipsContent = true; box1.cornerRadius = 12; box1.fills = []; put(box1, x, y, name || 'Screen'); let c = n.clone(); if (c.type === 'COMPONENT') { const i = c.createInstance(); c.remove(); c = i; } box1.appendChild(c); c.rescale(w / c.width); c.x = c.y = 0; } else { const b = box(x, y, w, w * r, 'ground2', 12, null, name || 'Screen'); if (q.hash) b.fills = [{type: 'IMAGE', imageHash: q.hash, scaleMode: 'FILL'}]; else { b.strokes = S('line'); b.dashPattern = [10, 8]; mid(WD.screen, x, y, w, w * r, 20, 'soft'); blank.push(f.name); } } const h = w * r; for (const m of q.marks || []) box(x + m.x * w, y + m.y * h, m.w * w, m.h * h, null, 10, {c: 'mark', w: 4}, 'Place to look at'); for (const m of q.marks || []) if (m.no) pin(m.no, Math.min(x + (m.x + m.w) * w + 6, x + w - 40), y + m.y * h - 4, 36); return h; };
// the device around a screen: one dark rim, drawn plain, no maker's design. `seen` is where the screen itself lies
let seen = null; const shot = async (q, x, y, w, name) => { const n = q.node && await figma.getNodeByIdAsync(q.node), r = n ? n.height / n.width : q.ratio || 9 / 16, kind = name === 'Part of the screen' ? 'none' : q.device || D.device || (r > 1.4 ? 'phone' : 'display');
  if (kind === 'none') { const h = await bare(q, x, y, w, name); seen = {x, y, w, h}; return h; }
  const b = Math.max(6, Math.round(w * {phone: .034, tablet: .026, laptop: .016, monitor: .012, browser: .002}[kind] || w * .016)), top = kind === 'browser' ? Math.max(20, Math.round(w * .034)) : b, out = kind === 'browser' ? 1 : b, round = {phone: w * .13, tablet: w * .035, browser: 10}[kind] || b * 1.9;
  const back = box(x, y, w, 10, kind === 'browser' ? 'line' : 'device', round, {c: kind === 'browser' ? 'muted' : 'rim', w: kind === 'browser' ? 2 : 3}, 'Device: ' + kind), h = await bare(q, x + out, y + top, w - 2 * out, name); let H = h + top + out; back.resize(w, H); seen = {x: x + out, y: y + top, w: w - 2 * out, h};
  const glass = f.children.find(c => c.name === (name || 'Screen') && Math.abs(c.x - seen.x) < 1 && Math.abs(c.y - seen.y) < 1); if (glass) { glass.cornerRadius = kind === 'browser' ? 0 : Math.max(2, round - out); if (kind === 'browser') glass.bottomLeftRadius = glass.bottomRightRadius = 9; }
  if (kind === 'browser') for (const k of [0, 1, 2]) dot(x + top * (.5 + k * .55), y + top * .34, top * .32, 'muted', 'Button'); if (kind === 'phone') dot(x + w / 2 - w * .025, y + b + w * .03, w * .05, 'device', 'Camera');
  if (kind === 'laptop') { box(x - w * .03, y + H, w * 1.06, w * .022, 'muted', 6, null, 'Base'); H += w * .022; } if (kind === 'monitor') { box(x + w * .44, y + H, w * .12, w * .05, 'muted', 0, null, 'Stand'); box(x + w * .36, y + H + w * .05, w * .28, w * .012, 'muted', 4, null, 'Foot of the stand'); H += w * .062; } return H; };
const table = (x, y, w, tb) => { const s = tb.widths || tb.head.map(() => 1), sum = s.reduce((a, b) => a + b, 0), X = [x]; s.forEach(q => X.push(X[X.length - 1] + w * q / sum)); let Y = y; const z = tb.size || 20; [tb.head, ...tb.rows].forEach((row, i) => { const bad = i && (tb.bad || []).includes(i - 1), at = f.children.length, marks = [], cells = row.map((v, k) => { const q = v && (v.text !== undefined || v.links) ? v : {text: v}; if (q.links || q.url) return link(q.links || q, X[k] + 24, Y, X[k + 1] - X[k] - 48, z); const g = i && q.level ? q.level : i && (tb.signs !== false || q.sign) ? signOf(q, q.tone) : null, n = t(q.text, X[k] + (g ? 58 : 24), Y, X[k + 1] - X[k] - (g ? 82 : 48), z, !i ? 'paper' : q.tone ? TONE[q.tone][1] : 'ink', !i || q.strong ? B : R); if (q.strike) n.textDecoration = 'STRIKETHROUGH'; if (g) marks.push([n, g]); return n; }); const h = Math.max(tb.row || 58, ...cells.map(n => n.height + 24)); const g = box(x, Y, w, h, !i ? 'head' : bad ? 'badground' : i % 2 || (tb.bad || []).length ? 'paper' : 'ground', 0, null, i ? 'Row ' + i : 'Head'); f.insertChild(at, g); cells.forEach(n => { n.y = Y + (h - n.height) / 2; }); marks.forEach(([n, g]) => (typeof g === 'number' ? level : sign)(g, n.x - 34, Y + h / 2 - 12)); rule(x, Y + h - 1, w); Y += h; }); X.slice(1, -1).forEach(q => box(q, y, 1, Y - y, 'line', 0, null, 'Column line')); box(x, y, w, Y - y, null, 0, {c: 'line', w: 1}, 'Table border'); return Y - y; };
const columns = (y, list) => { const g = 30, w = (W - g * (list.length - 1)) / list.length; list.forEach((q, i) => { const x = L + i * (w + g); rule(x, y, w); const a = t(q.title, x, y + 18, w, 22, 'ink', B); t(q.text, x, a.y + a.height + 6, w, 20); }); };
// charts: what counts in the main colour, the rest grey; the number stands at the mark, so no scale has to be read
const SER = ['bad', 'mid', 'second', 'muted'], val = (v, q) => String(v) + (q.unit || ''), name1 = (s, x, y, w, h, c = 'ink', z = 18) => { const n = t(s, x, y, w, z, c, R); n.y = y + (h - n.height) / 2; return n; };
const key = (list, x, y, by) => { for (const [k, [s, c]] of list.entries()) { if (by && k < 3) level(k + 1, x - 4, y + 1, 22); else dot(x, y + 5, 14, c, 'Key'); const n = t(s, x + 22, y, 260, 17, 'soft'); x += 22 + wide(n) + 28; } };
const path = (pts, c, w, name) => { const v = figma.createVector(), x0 = Math.min(...pts.map(p => p[0])), y0 = Math.min(...pts.map(p => p[1])); v.vectorPaths = [{windingRule: 'NONE', data: pts.map((p, i) => (i ? 'L ' : 'M ') + (p[0] - x0) + ' ' + (p[1] - y0)).join(' ')}]; v.fills = []; v.strokes = S(c); v.strokeWeight = w; v.strokeJoin = 'ROUND'; v.strokeCap = 'ROUND'; return put(v, x0, y0, name); };
const CHART = {
  bars(q, x, y, w, h) { const n = q.items.length, st = Math.min(h / n, 84), lw = w * .34, top = Math.max(...q.items.map(i => i.value)) || 1, one = q.items.some(i => i.mark); q.items.forEach((i, k) => { const Y = y + k * st, bw = Math.max(4, (w - lw - 90) * i.value / top), c = !one || i.mark ? 'main' : 'muted'; name1(i.label, x, Y, lw - 16, st); box(x + lw, Y + st * .22, bw, st * .56, c, 6, null, 'Bar ' + i.label); mid1(val(i.value, q), x + lw + bw + 12, Y, 78, st, 20, B, i.mark ? 'main' : 'ink'); }); },
  stack(q, x, y, w, h) { const sum = i => i.values.reduce((a, b) => a + b, 0), n = q.items.length, st = Math.min((h - 46) / n, 140), lw = w * .28, top = Math.max(...q.items.map(sum)) || 1; key(q.series.map((s, k) => [s, SER[k]]), x, y, q.levels); q.items.forEach((i, k) => { const Y = y + 46 + k * st; let X = x + lw; name1(i.label, x, Y, lw - 16, st); i.values.forEach((v, j) => { if (!v) return; const bw = (w - lw - 70) * v / top; box(X, Y + st * .2, bw - 3, st * .6, SER[j], 5, null, q.series[j]); if (bw > 34) mid(v, X - 10, Y, bw + 17, st, 18, j ? 'ink' : 'paper'); X += bw; }); mid1(sum(i), X + 10, Y, 60, st, 20, B); }); },
  share(q, x, y, w, h) { const sum = q.items.reduce((a, i) => a + i.value, 0), d = Math.min(h, w * .46, 300), Y = y + (h - d) / 2; let a = -Math.PI / 2; q.items.forEach((i, k) => { const e = figma.createEllipse(), z = a + 2 * Math.PI * i.value / sum; e.resize(d, d); e.arcData = {startingAngle: a, endingAngle: z, innerRadius: .64}; e.fills = S(k ? ['second', 'muted', 'line'][(k - 1) % 3] : 'main'); e.strokes = S('ground'); e.strokeWeight = 3; put(e, x, Y, 'Part ' + i.label); a = z; }); t(Math.round(100 * q.items[0].value / sum) + '%', x, Y + d / 2 - d * .12, d, Math.round(d * .2), 'main', E, 'CENTER'); const lx = x + d + 32, st = Math.min(60, h / q.items.length), y0 = y + (h - st * q.items.length) / 2; q.items.forEach((i, k) => { dot(lx, y0 + k * st + st / 2 - 8, 16, k ? ['second', 'muted', 'line'][(k - 1) % 3] : 'main', 'Key'); name1(i.label, lx + 28, y0 + k * st, w - d - 120, st); mid1(val(i.value, q), x + w - 56, y0 + k * st, 56, st, 20, B); }); },
  line(q, x, y, w, h) { const all = q.series.flatMap(s => s.values), top = q.top || Math.max(...all) * 1.15 || 1, pw = w - 190, ph = h - 44, X = i => x + 10 + pw * i / (q.x.length - 1), Y = v => y + ph - ph * v / top; for (const k of [0, .5, 1]) box(x, y + ph * k, pw + 20, 1, 'line', 0, null, 'Line'); q.x.forEach((s, i) => t(s, X(i) - 60, y + ph + 14, 120, 17, 'soft', R, 'CENTER')); [...q.series].map((s, k) => [s, k]).reverse().forEach(([s, k]) => { const c = k ? 'muted' : 'main', p = s.values.map((v, i) => [X(i), Y(v)]); path(p, c, k ? 3 : 5, s.name); p.forEach(a => dot(a[0] - 6, a[1] - 6, 12, c, 'Point')); const e = p[p.length - 1]; mid1(val(s.values[s.values.length - 1], q) + ' ' + s.name, e[0] + 18, e[1] - 30, 172, 60, 18, k ? R : B, k ? 'soft' : 'main'); }); const a0 = q.series.map(s => s.values[0]), low = Math.min(...a0); q.series.forEach((s, k) => { const v = s.values[0]; if (k && Math.abs(Y(v) - Y(a0[0])) < 34) return; mid1(val(v, q), X(0) - 6, v === low && q.series.length > 1 ? Y(v) + 10 : Y(v) - 40, 90, 30, 18, k ? R : B, k ? 'soft' : 'main'); }); },
  heat(q, x, y, w, h) { const lw = w * .28, cw = (w - lw) / q.columns.length, rh = Math.min((h - 48) / q.rows.length, 90), top = Math.max(...q.rows.flatMap(r => r.values)) || 1; q.columns.forEach((c, i) => mid(c, x + lw + i * cw - 6, y, cw + 12, 40, 17, 'soft', R)); q.rows.forEach((r, k) => { name1(r.label, x, y + 48 + k * rh, lw - 16, rh); r.values.forEach((v, i) => { const b = box(x + lw + i * cw, y + 48 + k * rh, cw - 5, rh - 5, v ? 'main' : 'paper', 8, null, r.label + ', ' + q.columns[i]); if (v) b.fills = S('main', .1 + .9 * v / top); mid(v || '–', x + lw + i * cw, y + 48 + k * rh, cw - 5, rh - 5, 20, v / top > .5 ? 'paper' : v ? 'ink' : 'soft'); }); }); },
  change(q, x, y, w, h) { const lw = w * .32, top = q.top || 100, pw = w - lw - 70, st = Math.min((h - 40) / q.items.length, 110), X = v => x + lw + 20 + pw * v / top; key([[WD.today, 'muted'], [WD.target, 'main']], x, y); q.items.forEach((i, k) => { const Y = y + 40 + k * st, m = Y + st / 2; name1(i.label, x, Y, lw - 16, st); box(x + lw + 20, m - 3, pw, 6, 'line', 3, null, 'Scale'); box(Math.min(X(i.from), X(i.to)), m - 4, Math.abs(X(i.to) - X(i.from)), 8, 'main', 4, null, 'Way'); dot(X(i.from) - 10, m - 10, 20, 'muted', 'Today'); dot(X(i.to) - 13, m - 13, 26, 'main', 'Target'); mid(val(i.from, q), X(i.from) - 50, m + 12, 100, 28, 17, 'soft', R); mid(val(i.to, q), X(i.to) - 50, m + 14, 100, 28, 20, 'main'); }); }};
const SIDE = {
  gap(q, x, y, w) { chip(q.from, x, y, w); down(x + w / 2, y + 92, 48); const h = 200; box(x, y + 152, w, h, 'badground', 12, {c: 'bad', w: 2, d: 1}, 'Gap'); t('?', x, y + 164, w, 56, 'bad', B, 'CENTER'); t(q.question, x + 24, y + 250, w - 48, 22, 'bad', B, 'CENTER'); const n = q.to.length, g = 20, cw = (w - g * (n - 1)) / n; q.to.forEach((s, i) => { down(x + i * (cw + g) + cw / 2, y + 360, 48); chip(s, x + i * (cw + g), y + 420, cw); }); return 504; },
  steps(q, x, y, w) { const g0 = signOf(q, q.tone === 'next' ? 'good' : q.tone); if (g0) sign(q.tone === 'next' && q.sign === undefined ? 'next' : g0, x, y + 2); t(q.head, x + (g0 ? 34 : 0), y, w - 34, 20, q.tone === 'bad' ? 'bad' : q.tone === 'next' ? 'main' : 'ink', B); const n = q.items.length, g = 56, cw = (w - g * (n - 1)) / n; q.items.forEach((s, i) => { chip(s, x + i * (cw + g), y + 40, cw, 84, s.tone || (q.tone === 'next' ? 'next' : 'plain')); if (i < n - 1) right(x + i * (cw + g) + cw + 8, y + 82, g - 16); }); if (q.note) return 140 + t(q.note, x, y + 138, w, 20, 'soft').height; return 124; },
  list(q, x, y, w) { let Y = y; q.items.forEach((s, i) => { if (i) { rule(x, Y, w); Y += 26; } const k = q.plain ? 0 : 60; if (k) pin(s.no || i + 1, x, Y); const a = t(s.title, x + k, Y + 2, w - k, 24, 'ink', B), b = t(s.text || '', x + k, a.y + a.height + 6, w - k, 20, 'soft'); Y = b.y + b.height + 30; }); return Y - y - 30; },
  note(q, x, y, w) { const b = box(x, y, w, 50, 'ground', 12), n = t(q.text, x + 24, y + 20, w - 48, 18); b.resize(w, n.height + 40); return n.height + 40; },
  table(q, x, y, w) { return table(x, y, w, q); },
  async part(q, x, y, w) { t(q.head, x, y, w, 20, 'ink', B); const h = await shot(q, x, y + 42, q.width || 232, 'Part of the screen'); return 42 + h; }};
const side = async (list, x, y, w) => { let Y = y; for (const q of list || []) Y += await SIDE[q.kind](q, x, Y, w) + 36; return Y; };
const SKETCH = {
  async change(q, x, y, w, h) { const g = 74, cw = (w - g) / 2, hh = cw * (q.today.ratio || .5); t(WD.today, x, y, cw, 18, 'soft', B); t(WD.next, x + cw + g, y, cw, 18, 'main', B); for (const [s, X, k] of [[q.today, x, 'plain'], [q.next, x + cw + g, 'next']]) { if (s.node || s.hash) await shot(s, X, y + 36, cw); else chip(s.text, X, y + 36, cw, Math.min(hh, 110), k); } right(x + cw + 16, y + 36 + Math.min(hh, 110) / 2, 42); },
  flow(q, x, y, w) { const g = 56, a = (w - g) * .42, b = w - g - a, n = [].concat(q.from), cw = (a - 10 * (n.length - 1)) / n.length; n.forEach((s, i) => chip(s, x + i * (cw + 10), y, cw, 64, n.length > 1 ? 'plain' : 'off')); right(x + a + 8, y + 32, g - 16); chip(q.to, x + a + g, y, b, 64, 'main'); },
  bars(q, x, y, w) { q.rows.forEach((r, i) => { const Y = y + i * 104; t(r.head, x, Y, w, 18, i ? 'main' : 'soft', B); let X = x; r.parts.forEach(p => { const c = {light: ['ground2', 'ink'], dark: ['ink', 'paper'], main: ['main', 'paper'], warm: ['mid', 'ink']}[p.tone || 'light']; box(X, Y + 34, w * p.part - 4, 50, c[0], 8); mid(p.text, X, Y + 34, w * p.part, 50, 18, c[1]); X += w * p.part; }); }); }};
const KIND = {
  cover(s) { f.fills = S('main'); [150, 300, 450, 600, 750, 920].forEach((d, i) => { const e = figma.createEllipse(); e.resize(d * 1.2, d * 1.2); e.fills = []; e.strokes = S('second', .8 - i * .08); e.strokeWeight = 1; put(e, 1480 - d * .6, 540 - d * .6, 'Ring'); }); setLogo(L, 56, 'paper'); if (s.number) { dot(1375, 435, 210, 'paper', 'Number'); mid(s.number.value, 1375, 462, 210, 100, 84, 'main', E); caps(s.number.label, 1385, 566, 190, 'main', 17, 'CENTER'); } if (s.version) { const b = box(L, 250, 92, 40, 'paper', 20); b.opacity = .2; mid(s.version, L, 250, 92, 40, 19, 'paper'); } const a = t(s.title, L, 292, 1060, 134, 'paper', EM); const u = t(s.sub, L, a.y + a.height + 28, 860, 32, 'paper', B), y = Math.max(780, u.y + u.height + 60); [[WD.author, s.author], [WD.approver, s.approver]].forEach(([h, q], i) => { const x = L + i * 380; q = q || {}; box(x, y, 360, 156, 'paper', 14); caps(h, x + 28, y + 16, 300, 'main', 15); t(q.name || '<Name>', x + 28, y + 40, 310, 34, 'main', E); t(q.role || '<Role>', x + 28, y + 88, 310, 18, 'soft'); t(q.department || '<Department>', x + 28, y + 116, 310, 18, 'soft'); }); if (s.date) t(s.date, L + 770, y + 62, 300, 20, 'paper'); t(D.classification || '<Company> Confidential', L, 1016, 700, 18, 'paper'); },
  part(s) { box(960, 8, 960, 1072, 'ground', 0, null, 'Ground of the list'); setLogo(1618, 40); caps(WD.part + ' ' + s.no, L, 100, 600, 'main', 20); t(s.no, L, 90, 700, 520, 'main', EB); const a = t(s.title, L, 612, 850, 66, 'ink', E); a.textCase = 'UPPER'; t(s.text, L, a.y + a.height + 28, 800, 24, 'soft'); caps(WD.inpart, 1040, 196, 500, 'main', 20); caps(WD.page, 1648, 196, 200, 'main', 20, 'RIGHT'); const h = Math.min(150, 720 / s.items.length); s.items.forEach((q, i) => { const y = 250 + i * h; rule(1040, y, 808); const n = t(q.title, 1040, y, 660, 26, 'ink', E); n.y = y + (h - n.height) / 2; const z = t(q.page, 1700, y, 148, 26, 'main', E, 'RIGHT'); z.y = y + (h - z.height) / 2; }); rule(1040, 250 + s.items.length * h, 808); },
  conclusion(s) { box(L, 210, 718, 740, 'ground', 20); t(s.total.value, 124, 262, 500, 140, 'main', E); t(s.total.text, 126, 448, 600, 24, 'ink', B); const sum = s.levels.reduce((a, q) => a + q.value, 0), C = ['bad', 'mid', 'second', 'line']; let x = 126; s.levels.forEach((q, i) => { const w = 604 * q.value / sum; box(x, 536, w - 6, 20, C[i], 6); x += w; const X = 126 + i * 212; t(q.value, X, 592, 180, 56, 'ink', E); if (i < 3) level(i + 1, X, 687, 26); t(q.label, X + 36, 686, 160, 20, 'ink', B); if (q.means) t(q.means, X, 722, 200, 18, 'soft'); }); t(s.note, 126, 800, 604, 22); const h = 740 / s.points.length; s.points.forEach((q, i) => { const y = 210 + i * h; rule(876, y, 972); t(i + 1, 876, y + 34, 60, 42, 'main', E); const a = t(q.title, 960, y + 36, 660, 30, 'ink', E); t(q.text, 960, a.y + a.height + 8, 800, 22, 'soft'); if (q.pages) t(q.pages, 1628, y + 46, 220, 18, 'main', B, 'RIGHT'); }); },
  async overview(s) { const h = await shot(s.screen, L, TOP, 1268); s.pins.forEach((q, i) => { pin(i + 1, seen.x + q.x * seen.w - 20, seen.y + q.y * seen.h - 20); }); let y = TOP; const st = Math.min(150, h / s.pins.length); s.pins.forEach((q, i) => { pin(i + 1, 1392, y); const a = t(q.title, 1452, y + 2, 396, 24, 'ink', B); t(q.text, 1452, a.y + a.height + 4, 396, 20, 'soft'); y += st; }); if (s.screen.caption) t(s.screen.caption, L, TOP + h + 16, 1268, 18, 'soft'); },
  async screen(s) { const w = s.wide || 1014, h = await shot(s.screen, L, TOP, w); let y = TOP + h; if (s.screen.caption) { const n = t(s.screen.caption, L, y + 16, w, 20, 'soft'); y = n.y + n.height; } const e = await side(s.side, L + w + 84, TOP, W - w - 84); if (s.under) columns(Math.max(y, e - 36) + 36, s.under); },
  async screens(s) { const n = s.screens.length, g = 42, w = (W - g * (n - 1)) / n; let y = TOP; for (let i = 0; i < n; i++) { const h = await shot(s.screens[i], L + i * (w + g), TOP, w); t(s.screens[i].caption || '', L + i * (w + g), TOP + h + 14, w, 20, 'soft'); y = Math.max(y, TOP + h + 60); } if (s.table) y += table(L, y, W, s.table) + 24; if (s.note) t(s.note, L, y, W, 20, 'soft'); },
  async table(s) { let y = TOP; for (const q of s.strips || []) { t(q.caption, L, y, W, 20, 'soft'); y += 40 + await shot(q, L, y + 40, W) + 36; } let x = L; if (s.number) { t(s.number.value, L, y - 8, 340, 106, 'main', E); t(s.number.text, L, y + 126, 320, 22, 'ink', B); x = 474; } y += Math.max(table(x, y, END - x, s.table), s.number ? 200 : 0) + 28; if (s.note) t(s.note, L, y, W, 20, 'soft'); },
  contrast(s) { const h = Math.min(128, 560 / s.rows.length); s.rows.forEach((q, i) => { const y = TOP + i * (h + 28), n = t(q.name, L, y, 340, 22, 'ink', B); n.y = y + (h - n.height) / 2; for (const [v, x] of [[q.a, 442], [q.b, 1214]]) { if (!v.from) { chip(v, x, y, 634, h); continue; } box(x, y, 634, h, 'ground', 12, null, 'Statement'); t(v.text, x + 28, y + 16, 578, 20, 'ink', B); link(v.from, x + 28, y + h - 42, 578); } dot(1113, y + h / 2 - 32, 64, 'badground'); mid('≠', 1101, y + h / 2 - 32, 88, 64, 32, 'bad'); }); if (s.under) columns(TOP + s.rows.length * (h + 28) + 20, s.under); },
  // what to correct first: how much it hurts people against how much of the design has to change. Both are seen in the design; days and people are the team's to say
  priority(s) { const x0 = 262, y0 = 252, cw = 340, rh = 212, g = 10; s.columns.forEach((c, i) => mid(c, x0 + i * (cw + g), 204, cw, 40, 18, 'soft'));
    s.rows.forEach((r, j) => { const Y = y0 + j * (rh + g), a = t(r.name, L, Y, 160, 24, 'ink', B), b = t(r.text || '', L, Y + 34, 160, 18, 'soft'), h = b.y + b.height - Y + 42; level(j + 1, L, Y + (rh - h) / 2, 34); a.y = Y + (rh - h) / 2 + 42; b.y = a.y + a.height + 4; box(246, Y, 8, rh, LEVEL[j][0], 4, null, 'Level ' + r.name);
      s.columns.forEach((c, i) => { const X = x0 + i * (cw + g), n = i + j, q = box(X, Y, cw, rh, n < 2 ? 'main' : 'ground', 14, null, n ? 'Field' : 'Field: first'); if (n < 2) q.fills = S('main', n ? .07 : .17); let y = Y + 18; if (!n) { caps(WD.small, X + 20, y, cw - 40, 'main', 14); y += 32; }
        for (const k of s.items.filter(k => k.row === j + 1 && k.column === i + 1)) { const top = s.first.some(q => q.no === k.no); dot(X + 20, y, 30, LEVEL[j][0], 'Number ' + k.no); mid(k.no, X + 5, y, 60, 30, 16, LEVEL[j][1]); const z = t(k.text, X + 62, y + 2, cw - 78, 18, 'ink', top ? B : R); y = z.y + Math.max(30, z.height) + 12; } }); });
    caps(WD.first, 1352, 210, 496, 'main', 18); let y = 252; for (const q of s.first) { rule(1352, y, 496); t(q.no, 1352, y + 14, 60, 44, 'main', E); const a = t(q.title, 1422, y + 22, 426, 24, 'ink', B), b = t(q.text, 1422, a.y + a.height + 6, 426, 20, 'soft'); y = b.y + b.height; if (q.page) { const p = t(q.page, 1422, y + 8, 426, 18, 'main', B); y = p.y + p.height; } y += 24; }
    if (s.note) t(s.note, x0, y0 + 3 * rh + 2 * g + 20, 3 * cw + 2 * g, 18, 'soft'); },
  // the same screen twice, large: as it is and as proposed, the changed places numbered on both, below them what each change does
  async beforeafter(s) { const g = 48, w = (W - g) / 2; let y = 0; for (const [q, x, k, c, h] of [[s.before, L, 'bad', 'bad', WD.today], [s.after, L + w + g, 'next', 'main', WD.next]]) { sign(k, x, 186, 28); t(h, x + 40, 186, w - 40, 22, c, B); const b = 230 + await shot(q, x, 230, w); y = Math.max(y, b); if (q.caption) { const n = t(q.caption, x, b + 12, w, 20, 'soft'); y = Math.max(y, n.y + n.height); } }
    const n = s.changes.length, d = 36, cw = (W - d * (n - 1)) / n; s.changes.forEach((q, i) => { const x = L + i * (cw + d); rule(x, y + 24, cw); pin(i + 1, x, y + 42, 36); const a = t(q.title, x + 52, y + 44, cw - 52, 22, 'ink', B); t(q.text, x + 52, a.y + a.height + 4, cw - 52, 20, 'soft'); }); },
  // one to four charts, the one that carries the title is the largest
  charts(s) { const g = 28, H = 740, a = Math.round(W * .58), P = {1: [[0, 0, W, H]], 2: [[0, 0, a, H], [a + g, 0, W - a - g, H]], 3: [[0, 0, a, H], [a + g, 0, W - a - g, (H - g) / 2], [a + g, (H + g) / 2, W - a - g, (H - g) / 2]], 4: [0, 1, 2, 3].map(i => [i % 2 * (W + g) / 2, Math.floor(i / 2) * (H + g) / 2, (W - g) / 2, (H - g) / 2])}[s.items.length];
    s.items.forEach((q, i) => { const [x, y, w, h] = P[i], X = L + x + 32, Y = TOP + y; box(L + x, Y, w, h, 'ground', 18, null, 'Chart'); const a = t(q.title, X, Y + 24, w - 64, i || s.items.length > 3 ? 22 : 28, 'ink', E), e = q.source ? t(q.source, X, Y, w - 64, 16, 'soft') : null; if (e) e.y = Y + h - 18 - e.height; const top = a.y + a.height + 20; CHART[q.chart](q, X, top, w - 64, Y + h - (e ? 32 + e.height : 28) - top); }); if (s.note) t(s.note, L, TOP + H + 16, W, 18, 'soft'); },
  questions(s) { const X = [L, 354, 1192, 1530, END], y0 = 192; box(L, y0, W, 48, 'head', 0, null, 'Head'); [WD.topic, WD.question, WD.department, WD.waits].forEach((h, k) => mid1(h, X[k] + (k === 1 ? 72 : 24), y0, 300, 48, 18, B, 'paper')); let y = y0 + 48, no = 0; for (const g of s.groups) { const h = g.rows.length * 90; box(L, y, X[1] - L, h, 'ground2', 0, null, 'Subject'); mid1(g.name, L + 28, y, X[1] - L - 48, h, 26, E); g.rows.forEach((r, i) => { const Y = y + i * 90; no++; if (no % 2 === 0) box(X[1], Y, END - X[1], 90, 'ground', 0, null, 'Row'); dot(X[1] + 14, Y + 27, 36, 'ground2'); mid(no, X[1] + 2, Y + 27, 60, 36, 18); mid1(r[0], X[1] + 72, Y, X[2] - X[1] - 90, 90, 22, R); mid1(r[1], X[2] + 24, Y, X[3] - X[2] - 40, 90, 20, B); mid1(r[2] || '', X[3] + 24, Y, END - X[3] - 36, 90, 20, R, 'soft'); rule(i === g.rows.length - 1 ? L : X[1], Y + 89, i === g.rows.length - 1 ? W : END - X[1]); }); y += h; } X.slice(1, 4).forEach(x => box(x, y0, 1, y - y0, 'line', 0, null, 'Column line')); box(L, y0, W, y - y0, null, 0, {c: 'line', w: 1}, 'Table border'); },
  async ideas(s) { f.fills = S('ground2'); const n = s.items.length, big = n > 3 ? 2 : n === 3 ? 1 : n, rows = [s.items.slice(0, big), s.items.slice(big)].filter(r => r.length); let y = 190, no = 0; for (const [ri, r] of rows.entries()) { const g = 24, w = (W - g * (r.length - 1)) / r.length, b = ri === 0, h = b ? 476 : 296; for (const [i, q] of r.entries()) { const x = L + i * (w + g); no++; box(x, y, w, h, 'paper', 20, null, 'Idea ' + no); t(no, x + 30, y + 22, 100, b ? 112 : 84, 'main', EB); const a = t(q.title, x + (b ? 128 : 106), y + (b ? 30 : 26), w - (b ? 160 : 134), b ? 34 : 26, 'ink', E); t(q.text, a.x, a.y + a.height + 6, a.width, 20, 'soft'); if (q.sketch) await SKETCH[q.sketch.kind](q.sketch, x + 32, y + (b ? 206 : 196), w - 64, h); } y += h + 24; } },
  limits(s) { f.fills = S('ground2'); const n = Math.ceil(s.items.length / 3), h = Math.min(320, (700 - 24 * (n - 1)) / n); box(36, 172, 1848, 128 + n * (h + 24), null, 24, {c: 'soft', w: 3, d: 2}, 'Frame of the limits'); t(s.intro, L, 204, 1500, 24, 'ink', B); s.items.forEach((q, i) => { const x = L + i % 3 * 600, y = 274 + Math.floor(i / 3) * (h + 24); box(x, y, 576, h, 'paper', 16); box(x + 32, y + 32, 176, 38, 'line', 19); mid(WD.open, x + 32, y + 32, 176, 38, 17); const a = t(q.title, x + 32, y + 92, 512, 34, 'ink', E); rule(x + 32, a.y + a.height + 18, 512); const k = t(WD.why, x + 32, a.y + a.height + 34, 512, 18, 'soft', B); t(q.why, x + 32, k.y + k.height + 4, 512, 24, 'ink', B); }); },
  list(s) { table(L, TOP, W, Object.assign({size: 18, row: 50}, Object.assign({signs: false}, s.table))); }};
function mid1(s, x, y, w, h, z, font, c = 'ink') { const n = t(s, x, y, w, z, c, font); n.y = y + (h - n.height) / 2; return n; }
const made = []; for (const [k, s] of D.pages.entries()) { const no = FROM + k + 1, two = String(no).padStart(2, '0'); f = figma.createFrame(); f.name = two + ' ' + (s.title || s.kind).replace(/\n/g, ' '); f.resize(1920, 1080); f.clipsContent = true; f.fills = S('paper'); page.appendChild(f); if (s.kind !== 'cover') { const lim = s.kind === 'limits'; box(0, 0, 1920, 8, lim ? 'soft' : 'main', 0, null, 'Top bar'); if (s.kind !== 'part') { const c = caps(s.label, L + (s.level ? 34 : 0), 54, 1366, lim ? 'soft' : s.level === 1 ? 'bad' : s.level ? 'ink' : 'main'); if (s.level) level(s.level, L, 54); if (s.links) { c.textAutoResize = 'WIDTH_AND_HEIGHT'; link(s.links, c.x + c.width + 40, 54, Math.max(400, 1400 - c.width)); } t(s.title, L, 82, 1500, 50, 'ink', E); setLogo(1618, 40); } } await KIND[s.kind](s);
  for (const n of f.children.filter(n => n.type === 'TEXT' && !n.characters.trim())) n.remove();
  if (s.kind !== 'cover') { const bottom = Math.max(...f.children.filter(n => !/^(Top bar|Ground of the list)$/.test(n.name)).map(n => n.y + n.height)), H = Math.max(1080, Math.ceil(bottom + 92)); if (H > 1080) f.resizeWithoutConstraints(1920, H); const y = H - 62; rule(L, y, W); const a = D.author || {}, n = t(a.name || '<Name>', L, y + 14, 400, 18, 'main', B); n.textAutoResize = 'WIDTH_AND_HEIGHT'; box(n.x + n.width + 16, y + 18, 1, 18, 'line'); const d = t(a.department || '<Department>', n.x + n.width + 33, y + 14, 420, 18, 'ink', B); d.name = 'Department'; t(D.classification || '<Company> Confidential', 660, y + 14, 600, 18, 'soft', R, 'CENTER').name = 'Classification'; t(two, 1748, y + 14, 100, 18, 'soft', R, 'RIGHT').name = 'Page number'; } if (D.watermark !== false) { const m = t('XNM', 1808, f.height - 20, 40, 11, s.kind === 'cover' ? 'paper' : 'soft', R, 'RIGHT'); m.opacity = .28; m.name = 'Mark'; } made.push([f.id, f.name, f.height]); }
{ const F = page.children.filter(n => n.type === 'FRAME' && /^\d\d+ /.test(n.name)).sort((a, b) => parseInt(a.name) - parseInt(b.name)); let y = 0; for (let i = 0; i < F.length; i += 4) { const r = F.slice(i, i + 4); r.forEach((n, k) => { n.x = k * 2020; n.y = y; }); y += Math.max(...r.map(n => n.height)) + 160; } }
return {page: page.id, made, no_picture: blank};

---

## File: `scripts/review_deck.py`

```python
#!/usr/bin/env python3
"""Turn the results of a review into a deck for a Figma design file: checks the content and writes the code that builds the pages. Standard library only, no network.

  python review_deck.py example deck.json               an invented review in 17 pages, to begin from
  python review_deck.py check deck.json                 what is missing, too long or hard to understand
  python review_deck.py build deck.json --out parts/    1.js, 2.js ...: run them one after the other with the tool that runs code in a Figma file

Kinds of pages, form of the file and how the words are written: references/review-deck.md. It does not know whether a statement is true.
Exit code: 0 good, 1 there are findings (build still writes the parts), 2 wrong call or unreadable file.
"""
import argparse, json, pathlib, re, sys

HERE, SIZE = pathlib.Path(__file__).resolve().parent, 48000                          # a tool takes about 50 000 letters of code in one call
NEEDS = {"cover": ("title", "sub"), "conclusion": ("label", "title", "total", "levels", "note", "points"), "overview": ("label", "title", "screen", "pins"), "part": ("no", "title", "text", "items"),
         "screen": ("label", "title", "screen", "side"), "screens": ("label", "title", "screens"), "table": ("label", "title", "table"), "contrast": ("label", "title", "rows"),
         "questions": ("label", "title", "groups"), "ideas": ("label", "title", "items"), "limits": ("label", "title", "intro", "items"), "list": ("label", "title", "table"), "priority": ("label", "title", "columns", "rows", "items", "first"), "beforeafter": ("label", "title", "before", "after", "changes"), "charts": ("label", "title", "items")}
MOST = {("priority", "first"): 4, ("beforeafter", "changes"): 3, ("charts", "items"): 4, ("conclusion", "points"): 4, ("conclusion", "levels"): 3, ("overview", "pins"): 6, ("part", "items"): 6, ("screens", "screens"): 3, ("contrast", "rows"): 5, ("ideas", "items"): 5, ("limits", "items"): 6}
SIDES, SKETCHES = ("gap", "steps", "list", "note", "table", "part"), ("change", "flow", "bars")
CHARTS = {"bars": ("items",), "stack": ("series", "items"), "share": ("items",), "line": ("x", "series"), "heat": ("columns", "rows"), "change": ("items",)}
DEVICES = ("display", "phone", "tablet", "laptop", "monitor", "browser", "none")
LOOK_UP = re.compile(r"[(\[](?:[^()\[\]]*\W)?(?:nos?\.?|nr\.?|#|findings?|issues?|lỗi|mục)\s*#?\d+[^()\[\]]*[)\]]|\b[A-Z]{2,5}-\d{1,3}\b|\b\d{1,6}:\d{1,7}\b(?!\s*(?:am|pm|h|giờ|uhr)\b)", re.I)
CLOCK = re.compile(r"\b[0-2]?\d:[0-5]\d\b")
PLAN = re.compile(r"\b(?:sprint|week|tuần|Woche)\s*\d+|\b\d+\s*(?:person[- ]days?|man[- ]days?|ngày công|giờ công)\b", re.I)


class Wrong(Exception):
    pass


def valid(d):
    if not isinstance(d, dict) or not d.get("name") or not isinstance(d.get("pages"), list) or not d["pages"]:
        raise Wrong('the file needs "name" and a list "pages"')
    if d.get("device", "display") not in DEVICES:
        raise Wrong("device is one of %s" % ", ".join(DEVICES))
    for i, p in enumerate(d["pages"], 1):
        if not isinstance(p, dict) or p.get("kind") not in NEEDS:
            raise Wrong("page %d: kind is one of %s" % (i, ", ".join(NEEDS)))
        gone = [k for k in NEEDS[p["kind"]] if p.get(k) in (None, "", [])]
        if gone:
            raise Wrong("page %d (%s) needs %s" % (i, p["kind"], ", ".join(gone)))
        for s in p.get("side") or []:
            if s.get("kind") not in SIDES:
                raise Wrong("page %d: a part of side is one of %s" % (i, ", ".join(SIDES)))
        for s in p["items"] if p["kind"] == "ideas" else []:
            if s.get("sketch") and s["sketch"].get("kind") not in SKETCHES:
                raise Wrong("page %d: a sketch is one of %s" % (i, ", ".join(SKETCHES)))
        for c in p["items"] if p["kind"] == "charts" else []:
            if c.get("chart") not in CHARTS:
                raise Wrong("page %d: a chart is one of %s" % (i, ", ".join(CHARTS)))
            if not c.get("title") or any(not c.get(k) for k in CHARTS[c["chart"]]):
                raise Wrong("page %d: the chart %s needs title, %s" % (i, c["chart"], ", ".join(CHARTS[c["chart"]])))
            wide = len(c["series"]) if c["chart"] == "stack" else len(c["x"]) if c["chart"] == "line" else len(c["columns"]) if c["chart"] == "heat" else 0
            if wide and any(len(r["values"]) != wide for r in (c["series"] if c["chart"] == "line" else c["rows"] if c["chart"] == "heat" else c["items"])):
                raise Wrong("page %d: every row of the chart %s has as many values as it has names" % (i, c["chart"]))
        for t in [p.get("table")] + [s for s in p.get("side") or [] if s["kind"] == "table"]:
            if t and any(len(r) != len(t["head"]) for r in t["rows"]):
                raise Wrong("page %d: every row of the table has as many cells as its head" % i)
    return d


def load(path):
    try:
        return valid(json.loads(pathlib.Path(path).read_text(encoding="utf-8")))
    except (OSError, UnicodeDecodeError) as x:
        raise Wrong("cannot read %s: %s" % (path, x))
    except json.JSONDecodeError as x:
        raise Wrong("%s is no valid JSON: %s" % (path, x))


def texts(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from texts(y)
    elif isinstance(x, dict):
        for k, y in x.items():
            if k not in ("kind", "node", "hash", "tone", "url"):
                yield from texts(y)


def check(d):
    out, pages, kinds = [], d["pages"], [p["kind"] for p in d["pages"]]
    say = lambda i, code, what: out.append({"page": i, "code": code, "what": what})
    if kinds[0] != "cover":
        say(1, "DECK-01", "the deck begins with a cover")
    for need, why in (("conclusion", "the conclusion stands on a page of its own, directly behind the cover"), ("limits", "nothing says what was not judged"), ("list", "the full list of findings is missing at the end")):
        if need not in kinds:
            say(0, "DECK-02", why)
    for i, p in enumerate(pages, 1):
        k = p["kind"]
        if k != "cover" and len(p["title"]) > 72:
            say(i, "DECK-03", "title of %d letters: one short sentence, 72 at most" % len(p["title"]))
        for (kind, key), most in MOST.items():
            if kind == k and len(p[key]) > most:
                say(i, "DECK-04", "%d %s, %d at most: divide or leave out" % (len(p[key]), key, most))
        if any(LOOK_UP.search(CLOCK.sub("", t)) for t in texts(p)):
            say(i, "DECK-05", "a code nobody can look up: say the thing itself, and give the place as a link with its name")
        if k in ("screen", "screens", "table") and not p.get("links"):
            say(i, "DECK-11", "no link to the place in the source: links with the name of page and frame")
        if k == "contrast" and any(not isinstance(r.get(s), dict) or not r[s].get("from") for r in p["rows"] for s in ("a", "b")):
            say(i, "DECK-11", "two statements said to differ, and not where each stands: text in the words of the source, from with name and url")
        if k == "list" and any(not any(isinstance(c, dict) and (c.get("url") or c.get("links")) for c in r) for r in p["table"]["rows"]):
            say(i, "DECK-11", "a finding in the list without a link that opens its place")
        if k != "list":
            long = [t for t in texts(p) if len(t.split()) > 45]
            if long:
                say(i, "DECK-06", "a text of more than 45 words: %s ..." % long[0][:40])
        if any(PLAN.search(t) for t in texts(p)):
            say(i, "DECK-07", "a week, a sprint or effort: only what the team gave, a review makes no project plan")
        if k in ("screen", "screens", "table", "contrast") and p.get("level") not in (0, 1, 2, 3):
            say(i, "DECK-12", "no level: 1 people cannot go on or are misled, 2 they lose time or make mistakes, 3 they notice it; 0 when the page is no finding")
        if k == "priority":
            if any(not (1 <= x.get("row", 0) <= len(p["rows"]) and 1 <= x.get("column", 0) <= len(p["columns"])) for x in p["items"]) or len(p["rows"]) != 3 or len(p["columns"]) != 3:
                say(i, "DECK-13", "three rows, three columns, and each finding in one of the nine fields: row and column from 1")
            if any(sum(1 for y in p["items"] if (y.get("row"), y.get("column")) == (x.get("row"), x.get("column"))) > 3 for x in p["items"]):
                say(i, "DECK-13", "more than three findings in one field: join them, the full list stands at the end")
        if k == "charts" and any(not c.get("source") for c in p["items"]):
            say(i, "DECK-14", "a chart without its source: where the numbers come from, and how many people or screens")
        if k == "beforeafter" and not p.get("links"):
            say(i, "DECK-11", "no link to the place in the source: links with the name of page and frame")
        if k == "beforeafter" and any(not (p[s].get("node") or p[s].get("hash")) for s in ("before", "after")):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture; for the proposal a copy of the frame, changed")
        if k == "questions":
            rows = [r for g in p["groups"] for r in g["rows"]]
            if any(len(r) < 2 or not r[1] for r in rows):
                say(i, "DECK-08", "a question without the department that can answer it")
            if any(not r[0].rstrip().endswith("?") for r in rows):
                say(i, "DECK-08", "a question that is no question: write it in full, with a question mark")
        if k in ("screen", "overview") and not (p["screen"].get("node") or p["screen"].get("hash")):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture")
        if k == "screens" and any(not (s.get("node") or s.get("hash")) for s in p["screens"]):
            say(i, "DECK-09", "no screen yet: node of a frame in the file, or hash of an uploaded picture")
    shape = [(p["kind"], tuple(s["kind"] for s in p.get("side") or [])) for p in pages]
    for i in range(1, len(shape)):
        if shape[i] == shape[i - 1]:
            say(i + 1, "DECK-10", "the same layout as the page before: say it in another form")
    return out


def parts(d):
    code = (HERE / "review_deck.js").read_text(encoding="utf-8")
    frame = {k: v for k, v in d.items() if k != "pages"}
    code = re.sub(r"(?m)^ *//.*\n", "", code)
    plain = re.sub(r"(?s)const CHART = \{.*?\}\};\n(?=const SIDE)", "const CHART = {};\n", code)            # a part without charts does not carry them
    write = lambda pages, first: (code if any(p["kind"] == "charts" for p in pages) else plain).replace("/*DECK*/null", json.dumps(dict(frame, pages=pages), ensure_ascii=False, separators=(",", ":"))).replace("FROM = 0;", "FROM = %d;" % first, 1)
    made, now, first = [], [], 0
    for i, p in enumerate(d["pages"]):
        if now and len(write(now + [p], first)) > SIZE:
            made.append(write(now, first))
            now, first = [], i
        now.append(p)
    made.append(write(now, first))
    if any(len(m) > SIZE for m in made):
        raise Wrong("one page alone is too long for one call: divide it")
    return made


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("example", "check", "build"))
    ap.add_argument("file")
    ap.add_argument("--out", default="parts")
    a = ap.parse_args()
    try:
        if a.do == "example":
            f = pathlib.Path(a.file)
            if f.exists():
                raise Wrong("%s is there already, nothing was changed" % f)
            f.write_text((HERE / "example-review-deck.json").read_text(encoding="utf-8"), encoding="utf-8")
            print("wrote", f)
            return 0
        d = load(a.file)
        found = check(d)
        for x in found:
            print("%-8s %s %s" % ("page %d" % x["page"] if x["page"] else "deck", x["code"], x["what"]))
        if a.do == "build":
            out = pathlib.Path(a.out)
            out.mkdir(parents=True, exist_ok=True)
            made = parts(d)
            for i, m in enumerate(made, 1):
                (out / ("%d.js" % i)).write_text(m, encoding="utf-8")
            print("%d pages in %d parts: %s" % (len(d["pages"]), len(made), out))
        print("%d findings" % len(found))
        return 1 if found else 0
    except (Wrong, KeyError, TypeError, AttributeError) as x:
        print("WRONG:", x if isinstance(x, Wrong) else "the file is not in the right form: %r" % x, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
