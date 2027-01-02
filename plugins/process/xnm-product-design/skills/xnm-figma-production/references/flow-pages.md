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
| `watermark` | `false` leaves out the small pale `xnm` in the corner of each page |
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
