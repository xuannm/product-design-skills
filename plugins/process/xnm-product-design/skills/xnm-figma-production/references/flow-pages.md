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
