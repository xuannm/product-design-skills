---
name: xnm-figma-production
description: "Build, change or check a design in Figma as real layers: automatic layout, named layers, editable text, components with properties, variables, styles, prototype links, with proof of what was written, or a hand-over when Figma cannot be written. Use for put this into Figma, what can the Figma connection here do, change this in our file, is this file editable or ready for developers, what was detached, clean this file up; also documents in Figma (strategy, findings, journey map, blueprint) as slides or A4 pages for PDF, and the UX flows of a feature as numbered pages with real screens (wireflow). Not for the look (xnm-art-direction), organising a library (xnm-design-library-structure), checking against a design system (xnm-design-system-lint), an HTML prototype (xnm-figma-to-prototype) or only the texts in a frame (xnm-figma-english-editor)."
user-invocable: false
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
