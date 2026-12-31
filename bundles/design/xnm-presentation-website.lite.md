# xnm-presentation-website

> Present a UX strategy as a website for a meeting (use cases with IDs, prototypes that move with the steps, video), or a design review, benchmark or findings as a report website: logo, left menu, two languages, fixed top bar and footer with author, version and date. Use for a demo to management or a client, or for a report people open in a browser. Not for slides or what the findings should say (xnm-findings-presentation), the strategy itself (xnm-ux-strategy), use cases as a specification (xnm-use-case-writer) or only a prototype (xnm-figma-to-prototype).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Presentation Website

Use when a UX strategy has to be shown and believed: people see why, see each use case, and see it work in the same place. The page is a presentation, not a product website and not the specification.

**A report, not a demo?** A design review, a benchmark, findings: `references/report.md` and `scripts/report_site.py`; the process below is for the strategy with use cases. Both keep to `references/html-page.md`, which holds for every HTML page of this library.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-presentation-website.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The strategy: problem, direction, principles, measures, what is left out. Missing: `xnm-ux-strategy` first, or a short version marked as assumed.
- The use cases and what is known about each: research, data, complaints. IDs the project already has are kept.
- Something to see: a prototype as an HTML file, a recording, or a picture. None: `xnm-figma-to-prototype`, in the team's present design system.
- The brand of whoever presents: logo for a light and for a dark ground, colours, copyright line. Asked for once and kept in the project's `brand.json`. Without it the page goes out neutral, with a mark from the author's initials in a report, and says what is missing; never invent a company's logo or take one from the web.
- Who watches, on which screen, with or without network, and the two languages. The original comes first.

## Process
1. **Say what the audience should decide** at the end. It chooses which use cases are shown first and how deep.
2. **List the use cases,** usually three to eight, each with an ID that stays the same everywhere: `UC-<AREA>-01`. A use case is a goal of a person, not a screen and not a function.
3. **Analyse each one** as in `references/files.md`: who, what starts it, what must be true before, when it is done; what is known and what it rests on; the flow as steps of person and system; what happens when it goes another way, attached to the step where it does; the decisions, each with its reason and the alternative it beat; how success is measured; what is open.
4. **Give every use case something to see.** Choose the cheapest that shows the point:
   | What has to be understood | Show |
   |---|---|
   | What people do and get | A prototype to tap |
   | Timing, motion, sound, a change of state | A prototype with animation; each step of the flow has its place in it |
   | A place, a machine, several displays at once | A simulated scene in the prototype (drawn, or 3D), with what lights up where |
   | Something that cannot be run on the day | A video, with captions and a sentence on what it shows |
   | A single screen | A picture |
5. **Connect steps and prototype** with the short bridge in `references/files.md`, so that a click on step 3 shows step 3, and a tap in the prototype marks the step.
6. **Write the content file** in both languages. Translate the meaning, keep terms the same as in the product, and let `xnm-ux-writing` settle the wording. Short: a title says the point, a text has one to three sentences.
7. **Build and check:**
   ```
   python scripts/presentation_site.py example my-site                       a complete invented example to begin from
   python scripts/presentation_site.py check my-site/site.json
   python scripts/presentation_site.py build my-site/site.json --out out     a folder for a web server or a disk
   python scripts/presentation_site.py build my-site/site.json --one-file demo.html    one file to send
   ```
   The brand comes from `brand.json` beside the content, or `--brand FILE`. Another team changes that file and nothing else.
8. **Open it and look** at a large and a small window, in both languages, and go through it once with the arrow keys as it will be shown (`xnm-browser-check`). Correct, look again.
9. **Hand over** the page, the content and brand files, a line for each use case on what is simulated, and a video as a reserve if the demo must not fail.

Without a place to run Python: write the page by hand after the same structure (`references/files.md`, "What stands where"), with colours and logo as variables at the top.

## Rules
The script reports these codes; PWS-11 to PWS-14 need eyes.

| Code | Rule |
|---|---|
| PWS-01 | There are use cases, and every ID is there once |
| PWS-02 | Each says who, what starts it, when it is done, and its steps; the strategy has a direction, and measures have a target and a way to measure |
| PWS-03 | Each says what happens when it goes another way |
| PWS-04 | Each names its design decisions, with the reason and the alternative it beat |
| PWS-05 | What a use case rests on is named, assumed included; every text exists in every language |
| PWS-06 | Each has something to see, and the prototype knows every step that points to it |
| PWS-07 | A video has words that say what it shows |
| PWS-08 | Prototypes load nothing from the network, so the demo runs without it |
| PWS-09 | Name, logo, copyright, author and date are there, and come from the project's files |
| PWS-10 | The brand's colours can be read on each other |
| PWS-11 | What is simulated, invented or not decided is said on the page |
| PWS-12 | The prototype uses the team's present design system; a new look is a decision of its own |
| PWS-13 | The page can be shown with the keyboard alone, and nothing plays sound by itself |
| PWS-14 | Nothing confidential leaves with the page: names, real customer data, dates of unreleased products |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Opening | "UX Strategy 2027" and a picture from a library | The promise in one line, and the prototype already running beside it |
| Use case | "Alerts screen" | "UC-BOX-02 Skip a week: do not pay for a box while away" |
| Analysis | A list of functions | Three offers, because people gave up on a list of 24; instead of a search over everything in stock |
| Other ways | "Error handling: to do" | "2a Tuesday, 8 pm has passed: the box is shown as packed, with the day the next one opens" |
| Demo | The presenter leaves the page, looks for a tab, signs in | The arrow key moves the step and the prototype together |
| Brand | A logo drawn into the template | One brand file; the next team changes it in a minute |
| Honesty | Target numbers that look measured | "Illustrative", "assumed, to be checked", beside the number |

## Output
```
<name>/  site.json · brand.json · logo files · prototypes · videos     the source, kept with the project
out/     index.html and what it needs                                  or one file
Message: link or file · what to decide · what is simulated · what is open
```

## Where this comes from
Goals, triggers and extensions numbered by step: Alistair Cockburn, *Writing Effective Use Cases* (2000). The answer before its reasons: Barbara Minto, *The Pyramid Principle*. Decisions with the alternatives they beat: design rationale, MacLean and others, *Questions, Options and Criteria* (1991). Captions, contrast, keyboard, reduced motion: WCAG 2.2.

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/files.md`

# The content file, the brand file and the bridge

`scripts/presentation_site.py example FOLDER` writes a complete example (invented). Change it, instead of beginning with an empty file.

Every text is a string, or one string for each language: `{"en": "...", "fr": "..."}`. Text is shown as it is written; HTML in it does nothing.

## What stands where
| View | Holds |
|---|---|
| Overview | Title as a promise, status, author, date, version, the prototype or picture; then the direction and the audience |
| Strategy | Problem and direction side by side, principles, measures as bars (today and target), what is not done |
| Use cases | The list: ID, name, goal, who, priority |
| One page for each use case | Goal, who, start, condition, end; the flow with its branches beside the prototype; then what is known, decisions, measures, open questions |
| Prototype | Every prototype at full size, with a start for each use case |
| What comes next | Steps with their result, sources |

One view is open at a time and has its own address (`#uc-box-01`), so a link leads straight to a use case. **Present** hides the menus: the right arrow goes through the steps, then to the next view; Escape leaves. In print every view is a section of its own.

## site.json
| Key | Meaning |
|---|---|
| `title`, `promise`, `status` | Headline, one sentence, and what kind of paper this is (draft, invented, confidential) |
| `languages` | Codes, the original first: `["fr", "en"]`. One entry: no switch |
| `labels` | Words of the page for each language: `{"fr": {"strategy": "Cap", ...}}`. English is built in; `check` lists what is missing |
| `author`, `date`, `version` | Shown on the overview and in the footer. The date is text, written as the language writes it |
| `hero` | `{"demo": {"prototype": ID, "go": PLACE}}`, or `video`, or `picture` |
| `strategy` | `problem`, `direction`, `audience`, `principles` (`title`, `text`), `measures` (`name`, `today`, `target`, `scale`, `unit`, `how`), `not` |
| `use_cases` | See below |
| `prototypes` | `id`, `name`, `note`, `file`, `kind` (`phone`, `tablet`, `desktop`, `wide`), `size` ([width, height], if another). `file` may be one for each language |
| `next` | `when`, `what`, `result` |
| `sources` | List of texts |

### A use case
| Key | Meaning |
|---|---|
| `id`, `name`, `goal` | `UC-BOX-01`; what the person does; what it is good for |
| `actor`, `priority`, `trigger`, `before`, `success` | Who, how important, what starts it, what must be true, when it is done |
| `insight`, `basis` | What is known, and `research`, `data`, `complaint` or `assumed` |
| `flow` | Steps: `by` (`person` or `system`), `text`, and `go`: the place in the prototype that shows this step |
| `otherwise` | `when`, `then`, and `at`: the number of the step it leaves from. Without `at` it can happen at any time |
| `decisions` | `choice`, `why`, `instead` |
| `measures`, `open` | Lists of texts |
| `demo`, `video`, `picture` | `{"prototype": ID, "go": PLACE}` · `{"name", "file", "poster", "captions", "transcript"}` · `{"file", "alt"}` |

## brand.json
| Key | Meaning |
|---|---|
| `name` | Name of the company or team, used where no logo is |
| `logo`, `logo_on_band` | Files beside brand.json: for the light header, and for the dark band and the footer. SVG or PNG |
| `copyright`, `notice` | `© 2026 Name`; a line such as "Confidential" |
| `colours` | `accent`, `ink`, `paper`, `band`, `on_band` as `#rrggbb`. Take them from the design system of the team |
| `font`, `font_files` | A font family, and files with `family`, `file`, `weight` that the team may pass on. None: the fonts of the device |
| `radius` | Corner radius in pixels |

The layout is the same for everybody; only this file changes the look. Keep one for each brand and choose with `--brand`.

## The bridge
The page and a prototype talk by message. A prototype without the bridge still works; it only does not follow the steps. Put this into the prototype and give it a function `go(place)` that shows a place, and `say(lang)` if it has its texts in several languages:

```js
let at = 'start';
function shown(place) { at = place; parent.postMessage({at: place}, '*'); }        // call it at the end of go()
addEventListener('message', e => {
  const m = e.data || {};
  if (m.lang) say(m.lang);
  if (m.go && m.go !== at) go(m.go);
});
addEventListener('keydown', e => {
  if (/^(Arrow(Left|Right)|Page(Up|Down)|Escape)$/.test(e.key)) parent.postMessage({key: e.key}, '*');
});
if (location.hash === '#embed' || document.documentElement.hasAttribute('data-embed')) { /* hide your own title and menus */ }
```

- Unknown places are ignored, never an error.
- A place can carry a variant after a colon, `warning:small`; the prototype reads it.
- Everything is in the prototype's one file: styles, scripts, pictures, 3D library. A frame opened from a disk cannot fetch.
- A frame exists only while its view is open, so ten use cases do not run ten animations.
- Animation respects `prefers-reduced-motion`. Sound starts only after a press.

## Before the meeting
Open the page on the computer of the meeting, without network. Go through it once with the arrow keys. Check both languages, the date and the version. Keep the one-file version and a recording as a reserve.

---

## File: `references/html-page.md`

# Every HTML page that is handed over

For each page made with these skills: prototype, report, board, tool. Read before the first line is written, and once more before it goes out. A design system or an agreed look decides colours and type; the rest holds all the same.

## Purpose first
Write one sentence before building: **who opens this, to do what, and what do they know or have afterwards?** The top of the page answers three questions without scrolling: what is this, why does it exist, what can I do here. A page that begins with controls and no reason has missed this.

## Rules
| Code | Rule |
|---|---|
| HTM-01 | The first screen says what the page is for, and shows its main thing or its one main action |
| HTM-02 | **Type in clear steps,** told apart by size, weight and tone together, not by one of them: title of the page 24 to 32 bold, title of a part 22 bold, small title 16 semibold, text 15, tables and controls 14, notes 13. Quieter text is still easy to read: at least 78 % of the ink, a menu 90 %, 7 to 1 on the ground; the first number 28 to 30. No size between these. A second typeface may carry the titles (`font_head` in the brand file) if it goes with the first; two are the most |
| HTM-03 | The room is used. In a wide window what belongs together stands side by side and stays open. Something is hidden behind a button only when there is no room; no panel covers what one is working on |
| HTM-04 | **Works on every device.** Looked at from 320 to 2560 wide, touch and pointer, and with a phone on its side (844 by 390): 320, 390, 768, 1024, 1440, 1920, 2560. Nothing runs out sideways, nothing lies on something else, no title is cut; targets for a finger are 44 high; when the menu at the left folds away, its button stands at the top left before the logo, on the side from which the menu comes; bars get lower when the window is low; on very wide windows the content stays in the middle and lines stay short |
| HTM-05 | Every control says what it does and shows its present state. A switch shows all its values. Something with an effect elsewhere says what will be seen there |
| HTM-06 | One main action in a view, the rest quieter. Order comes from space and alignment, then from lines, last from boxes |
| HTM-07 | Quiet ground, one accent, thin lines. No emoji as icons, no gradients or shadows without a job, no card around everything. No large areas of a strong brand colour: bars, menu and opening stay light, the accent stands in buttons, the chosen item and charts |
| HTM-08 | Real words. No placeholder, no text that explains the page's own making |
| HTM-09 | **Top bar and footer stay in place** and carry one light tone that is clearly not the content (about 14 % of the accent on white, with a line; text on it is a deep shade of the same accent, never grey, which looks dull on a tint); **the content between them is plain** white, or plain dark, and never fades out of the tone of the bar. Text on the bars keeps 4.5 to 1. Top left a logo as on any website: the team's own, or a plain mark from the initials of the company or the author, never a drawn stand-in for a logo; beside it the name of the page, larger and bolder than the menu, without a line between, on the same left edge as the content below. A menu in the bar stands in its middle. Footer, one short line: company and department, author, version with the day it was released, and how it may be passed on (Confidential unless said otherwise). Ask once for a name that is missing; never invent it. What is simulated or assumed is said |
| HTM-14 | **Languages and light or dark** at the top right, quiet: a globe with the full name of the language and a list to choose from, and beside it one round button, moon or sun; on small windows both are icons. No row of boxes. The choice is kept. Both themes are looked at: text, charts, logo, chosen buttons. A prototype keeps the theme of its design; only the frame around it changes |
| HTM-15 | **Tables can be read and used:** the head stays, every second row has a light tone, thin lines between the columns, a press on the head sorts, from nine rows on there is a search. **No scrolling sideways:** text wraps, columns without any value are left out on the page, and on a phone each row becomes a card with the names of its columns. A row changes its colour under the pointer only if it can be pressed |
| HTM-10 | Several languages: the language of the reader first, then English, and every text in both. **The typeface has the letters of every language used:** the typeface of the device by default, with one named for Japanese, Korean, Chinese, Thai, Arabic, Hebrew and Hindi; an own typeface only after its letters were checked. More line height for scripts with marks above and below, no letter spacing, and right-to-left languages turn the whole page |
| HTM-16 | A button that does something with data or leads on has an icon before its words: download, copy, delete, start, again, next. The icon never stands alone unless everybody knows it, and then it has a name for screen readers |
| HTM-17 | **Key figures catch the eye:** the main number stands on a solid ground, the others each on a light tone of their own meaning, number 32 to 38; a zero is quiet. Not a row of small grey numbers in a thin box |
| HTM-18 | **Every chart explains itself:** what it shows (title as a sentence), how to read it, what the groups or cards mean. Colour carries the order: what matters most is the strongest |
| HTM-19 | **A screen stands in its device** (phone, tablet, laptop, browser, built-in display), so that people see at once what it is for; the frame fits the picture with no empty box around it. Before and after stand as a pair: two grounds, sign and word, what changed marked, an arrow between |
| HTM-20 | One way through the page. Where the menu is always seen there is no "Back" and "Next"; they appear where the menu is folded away. Corners of controls are 6 to 8, no pills around a list to choose from |
| HTM-11 | Pointer, touch and keyboard work; focus can be seen; text has a contrast of 4.5 to 1 |
| HTM-12 | One theme through a flow, chosen from the scene it tells. The other theme is shown as pairs in a part of its own |
| HTM-13 | It looks like the website of a careful company: white ground, a wide first picture, one solid button, corners of 4 to 6, much room around few things. The manner may be learned from good sites; no name, logo, colour code, text or picture of another company goes in |

## Before it goes out
Open it in the three windows, take a picture of each and look (`critique.md` of `xnm-visual-design-review`): what is seen first, is it the purpose, what is too large, what is covered, what is empty. Correct, look again. Then press every control once.

| Weak | Strong |
|---|---|
| A white page with large buttons and "Start test" | Why the study exists and what it decides, then the way to the session |
| A panel over the design, opened and closed for each step | Tasks, design and controls side by side |
| "Scenario 3" | A switch "Connection: On, Off", Off marked, "The next request is not sent. Back to On: it is sent again" |
| Everything 20 to 28 px | 14 to 16 for reading, one number at 30 |

The sizes are our own rule for pages read at a desk; the contrast is WCAG 2.2, 1.4.3.

---

## File: `references/report.md`

# A report as a website

For whatever people read by themselves and decide on: a review, an audit, results of a study, a comparison, an analysis, a plan, the state of a project. It looks like a website: logo at the top left, title, **language switch at the top right** (the language of the reader, then English) and light or dark beside it, as icons, **menu on the left**, one section at a time, top bar and footer that stay in place and carry a light tone of their own. The footer names author, version, created and changed. One file, nothing from the network.

```
python scripts/report_site.py kinds                                         the kinds and their order
python scripts/report_site.py start my-report --kind audit --lang vi,en     the empty order; what is to be written says TODO
python scripts/report_site.py check my-report/report.json
python scripts/report_site.py build my-report/report.json --one-file report.html
```
No place to run Python: the same order and frame in one HTML file by hand. No file can be handed over at all: the same order in the reply.

## The order, always
A reader who stops after any section has understood as much as the time allowed. **Never a row of findings first.**

| | Section | Holds |
|---|---|---|
| 1 | **Overview** | The answer as one sentence, three to five key figures, one large picture |
| 2 | **Figures** | Two to five charts, each with a sentence as its title: where, how serious, what about, against what |
| 3 | **Problems in short** | Three to seven problems that lie behind the findings, the heaviest first: whom it hits, how many findings, the way to the detail. Then what to do first |
| 4 | **Detail** | One section for each larger problem: before and after, or the place marked, evidence, change |
| 5 | **What next** | What has to be decided, our advice, who, by when |
| 6 | **Appendix** | All findings with level, place and search; how it was done; what could not be judged |

`kinds` prints how a study, a comparison and a plan differ. A small job has fewer sections, in the same order: one problem needs no list of problems.

## Charts
**Say in the title what the chart shows** ("Half of the problems stand on the pause page"), not its subject ("Problems by page").

| To show | Kind |
|---|---|
| Amounts beside each other, with an aim or an interval | `bars`, `goal`, `low` and `high` |
| Parts of several wholes, such as level by screen | `stack` |
| Parts of one whole | `share` |
| A course over time, up to six lines | `line` |
| Many against many: product by criterion | `heat`; a gap is a word such as "not seen", never 0 |
| Then and now | `change` |
| Who managed what, few people | `outcomes`: a mark for each person, no percentages |
| Effect against effort | `priority` |

- Figures about findings are **counted by the script** (`"from": "findings"`, `by` = `area`, `theme` or `level`); type none of them, also not in a sentence before you have looked at the built page.
- **Every chart explains itself.** Under its title stands how to read it (the script writes this) and, in `read`, what is counted here and what the groups or cards mean, in one or two sentences for somebody who has never seen the study. An estimate is called one.
- One axis from zero. No second axis, no pie with many slices, no three dimensions. A colour keeps its meaning through the report. Every chart has a source, and a table behind it.
- Nothing to count (four talks, one idea): no invented figures; `"no_figures": "why"`, and the problems follow the overview.

## report.json
| Key | Meaning |
|---|---|
| `about` | The kind. `review`: the check asks for a screen before and after |
| `title`, `purpose`, `status` | Name of the paper; who reads it and what they decide afterwards; draft, invented, confidential |
| `languages`, `labels` | Codes, the reader's language first: `["vi", "en"]`; words of the frame for each: `{"vi": {"author": "..."}}`. `check` lists what is missing |
| `company`, `department`, `author`, `version`, `released`, `classification` | Stand in the footer, in one short line: company and department, author, version with the day it was released, and how it may be passed on (`Confidential` unless said otherwise). Ask once for what is missing; never invent a name |
| `device` | What the screens run on: `phone`, `tablet`, `laptop`, `browser`, `display` (built in, a vehicle or a kiosk). Draws the device around every picture; a single picture can say another one, or `""`. Leave it out when the picture already shows a device or is no screen |
| `findings` | The one list of everything found: `id`, `level` (`critical`, `major`, `minor`, `best`), `title`, `area`, `theme`, `where`, `problem`, `evidence`, `effect`, `fix`, `confidence`, `code`, and `file` with `marks` |
| `sections` | `id` (address), `title` (a sentence that says the point), `menu` (short), `lead`, `group` (heading in the menu), `appendix`, `blocks` |

A text is a string, or one for each language. Other kinds of `blocks`:

| Kind | Holds |
|---|---|
| `stats` | `items`: `value`, `label`, `unit`, `note`; or `"from": "findings"` |
| `charts` | `items`: charts side by side; `"wide": true` takes the whole width |
| `issues` | `items`: `title`, `text`, `findings` (ids behind it), `section` (its detail) |
| `findings` | The full list; `only`: some ids |
| `picture`, `compare`, `flow` | `file`, `caption`, `marks`, `points`; `before` and `after`; `items` in order |
| `facts` | `items`: `title`, `text`, `points`; for a plan or a method |
| `cards`, `quote`, `decisions` | `title`, `text`, `file`; `text`, `who`, `source`; `what`, `advice`, `who`, `by` |
| `table`, `text`, `note` | `head`, `rows`, for the appendix, with stripes, sorting and a search from nine rows on; paragraphs |

Rows: `bars` `{"label", "value"}`, with `mark` for the one that matters; `stack` and `heat` `{"label", "values"}` with `series`; `line` `{"label", "value"}` or `values`; `change` `{"label", "before", "after"}`; `outcomes` `{"label", "results": ["done", "helped", "failed"]}`; `priority` `{"label", "effect", "effort"}` with low, middle, high. `marks` are places on a picture as shares: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`.

`brand.json` beside it: `name`, `logo` and `logo_on_band` (for dark ground), `colours` (`accent`, `ink`, `paper`), `font`, `font_head` (titles), `copyright`. No logo: a **mark from the initials of the company** beside its name, or of the author. It stands for the paper; no company logo is ever invented or taken from the web.

## What the check says
| Code | |
|---|---|
| RPT-01, 02, 03 | Purpose; company, department, author, version with its day, logo, colours that can be read; one address for each section |
| RPT-04, 05, 06 | Something to see in the overview and most sections; tables in the appendix; pictures are there and have words |
| RPT-07, 08, 09 | Short titles, every text in every language; figures and quotes with a source; no "(findings 6, 10)" to look up |
| RPT-10 | Nothing says TODO any more |
| RPT-11 | Overview, figures, problems in short, then the detail |
| RPT-12 | Every finding has place, evidence and change; every critical or major one stands behind a problem in short |

It does not know whether a statement is true, or a chart title fits its bars. Look at each section in a wide and a small window, and read the titles alone, one after the other: they must tell the story.

## What stays another file
Texts checked string by string, trackers, forms to fill in, data: a workbook. Designs: the design file. Requirements and test specifications: the document the project uses. Slides, Word, PDF or Figma when somebody asks for them: the same order.

---

## File: `scripts/example/brand.json`

{
 "name": "Greenbox",
 "logo": "logo.svg",
 "logo_on_band": "logo-on-band.svg",
 "copyright": "© 2026 Greenbox (invented company)",
 "notice": {"en": "For internal discussion. Not a promise of features.", "fr": "Pour discussion interne. Aucune fonction n’est promise."},
 "radius": 16,
 "colours": {"accent": "#1d6b3a", "ink": "#17231b", "paper": "#ffffff", "band": "#12402a", "on_band": "#ffffff"}
}

---

## File: `scripts/example/logo-on-band.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 36" width="190" height="36"><path d="M4 12h28l-3 20H7z" fill="#8fd3a5"/><path d="M18 14C10 10 10 3 18 1c8 2 8 9 0 13z" fill="#e4572e"/><text x="42" y="26" font-family="system-ui,Segoe UI,Arial,sans-serif" font-size="23" font-weight="750" fill="#ffffff">Greenbox</text></svg>

---

## File: `scripts/example/logo.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 36" width="190" height="36"><path d="M4 12h28l-3 20H7z" fill="#1d6b3a"/><path d="M18 14C10 10 10 3 18 1c8 2 8 9 0 13z" fill="#e4572e"/><text x="42" y="26" font-family="system-ui,Segoe UI,Arial,sans-serif" font-size="23" font-weight="750" fill="#17231b">Greenbox</text></svg>

---

## File: `scripts/example/prototype.html`

<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Greenbox prototype</title>
<style>
*{box-sizing:border-box}html,body{height:100%;margin:0}body{font:16px/1.4 system-ui,"Segoe UI",Roboto,Arial,sans-serif;color:#17231b;background:#f5f1e6;overflow:hidden;-webkit-user-select:none;user-select:none}
section{position:absolute;inset:0;padding:22px 20px 20px;display:flex;flex-direction:column;opacity:0;transform:translateX(26px);pointer-events:none;visibility:hidden;transition:opacity .28s,transform .32s cubic-bezier(.2,.7,.2,1),visibility 0s .3s}section.on{opacity:1;transform:none;pointer-events:auto;visibility:visible;transition-delay:0s}
h1{font-size:28px;line-height:1.15;margin:4px 0 4px}p{margin:0 0 12px;color:#4d5a51}button{font:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer;text-align:left}button:focus-visible{outline:3px solid #1d6b3a;outline-offset:2px}
.big{background:#1d6b3a;color:#fff;font-weight:700;text-align:center;border-radius:14px;min-height:54px;width:100%}.big.quiet{background:none;color:#1d6b3a;box-shadow:inset 0 0 0 2px #1d6b3a}.bottom{margin-top:auto;display:grid;gap:10px}.back{min-height:44px;font-weight:600;color:#1d6b3a;align-self:flex-start}
.crate{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;background:#b98a56;border-radius:16px;padding:14px;margin:8px 0 14px;box-shadow:inset 0 0 0 5px #a27543}.it{background:#fffaf0;border-radius:12px;height:112px;display:grid;justify-items:center;align-content:center;gap:4px;font-weight:600;font-size:14px;transition:transform .2s}.it:active{transform:scale(.95)}.it svg{width:54px;height:54px}
.it.gone{animation:go .5s forwards}.it.new{animation:come .6s .1s backwards cubic-bezier(.3,1.5,.5,1);box-shadow:0 0 0 3px #e4572e}@keyframes go{to{transform:translateY(-90px) rotate(20deg);opacity:0}}@keyframes come{from{transform:translateY(-120px) scale(.6);opacity:0}}
.row{display:flex;align-items:center;gap:14px;width:100%;background:#fff;border-radius:14px;padding:10px 14px;margin-bottom:10px;font-weight:650}.row svg{width:48px;height:48px;flex:none}.row small{display:block;font-weight:400;color:#4d5a51;font-size:14px}.weeks{display:grid;gap:10px}.week{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:14px;padding:16px;font-weight:650}.week.off{background:none;box-shadow:inset 0 0 0 2px #b9b29c;color:#5d665f}.week span{font-weight:500;font-size:15px}
.note{background:#fff;border-left:5px solid #e4572e;border-radius:0 12px 12px 0;padding:14px;color:#17231b}.pic{flex:1;max-height:270px;border-radius:16px;background:#26352c;display:grid;place-items:center;margin-bottom:14px;position:relative;overflow:hidden}.pic svg{width:150px;height:150px}.pic::after{content:"";position:absolute;inset:26px;border:3px solid #fff;border-radius:14px;opacity:.75}.shot .pic{animation:flash .5s}@keyframes flash{30%{filter:brightness(3)}}
#toast{position:absolute;left:20px;right:20px;bottom:84px;background:#17231b;color:#fff;border-radius:12px;padding:12px 16px;opacity:0;transition:opacity .2s;pointer-events:none;text-align:center}#toast.on{opacity:1}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<section data-screen="box"><h1 data-w="box"></h1><p data-w="boxsub"></p><div class="crate" id="crate"></div><div class="bottom"><button class="big" data-go="skip" data-w="skipweek"></button><button class="big quiet" data-go="report" data-w="damaged"></button></div></section>
<section data-screen="swap"><button class="back" data-go="box" data-w="back"></button><h1 data-w="swap"></h1><p data-w="swapsub"></p><div id="choice"></div><div class="bottom"><button class="big quiet" data-go="box" data-w="keep"></button></div></section>
<section data-screen="swapped"><h1 data-w="done"></h1><p data-w="donesub"></p><div class="crate" id="crate2"></div><div class="bottom"><button class="big quiet" id="undo" data-w="undo"></button><button class="big" data-go="box" data-w="ok"></button></div></section>
<section data-screen="skip"><button class="back" data-go="box" data-w="back"></button><h1 data-w="skip"></h1><p data-w="skipsub"></p><div class="weeks" id="weeks"></div></section>
<section data-screen="skipped"><h1 data-w="skipped"></h1><p class="note" data-w="skippedsub"></p><div class="bottom"><button class="big quiet" data-go="skip" data-w="undoskip"></button><button class="big" data-go="box" data-w="ok"></button></div></section>
<section data-screen="report"><button class="back" data-go="box" data-w="back"></button><h1 data-w="report"></h1><p data-w="reportsub"></p><div class="pic" id="pic"></div><div class="bottom"><button class="big" data-go="reported" data-w="send"></button></div></section>
<section data-screen="reported"><h1 data-w="sent"></h1><p class="note" data-w="sentsub"></p><div class="bottom"><button class="big" data-go="box" data-w="ok"></button></div></section>
<div id="toast" role="status"></div>
<script>
{
const W={en:{box:'Your box for Thursday',boxsub:'Tap what you do not want. You can change it until Tuesday, 8 pm.',skipweek:'Skip a week',damaged:'Something arrived damaged',back:'‹ Back',swap:'Swap the beetroot',swapsub:'Same price, picked this week.',keep:'Keep the beetroot',done:'Peas instead of beetroot',donesub:'Your box is changed. Nothing else to do.',undo:'Undo',ok:'Back to my box',skip:'Which week are you away?',skipsub:'A skipped week costs nothing.',skipped:'No box on 20 August',skippedsub:'You pay nothing for that week. The next box comes on 27 August.',undoskip:'Change',report:'Show us what happened',reportsub:'One picture is enough. No form.',send:'Take the picture',sent:'We have your picture',sentsub:'You hear from us by tomorrow evening. Nothing has been refunded yet.',out:'Not part of this prototype',names:{carrot:'Carrots',beet:'Beetroot',leek:'Leeks',tomato:'Tomatoes',lettuce:'Lettuce',corn:'Corn',peas:'Peas',cour:'Courgette'},how:{peas:'500 g, good raw',cour:'2 pieces',corn:'3 cobs'},weeks:['13 August','20 August','27 August'],comes:'comes',tap:'tap to skip'},
fr:{box:'Votre panier de jeudi',boxsub:'Touchez ce dont vous ne voulez pas. Modifiable jusqu’à mardi 20 h.',skipweek:'Sauter une semaine',damaged:'Un produit est arrivé abîmé',back:'‹ Retour',swap:'Remplacer la betterave',swapsub:'Même prix, cueilli cette semaine.',keep:'Garder la betterave',done:'Des petits pois à la place',donesub:'Votre panier est modifié. Rien d’autre à faire.',undo:'Annuler',ok:'Retour à mon panier',skip:'Quelle semaine êtes-vous absent ?',skipsub:'Une semaine sautée ne coûte rien.',skipped:'Pas de panier le 20 août',skippedsub:'Vous ne payez rien pour cette semaine. Prochain panier le 27 août.',undoskip:'Modifier',report:'Montrez-nous le problème',reportsub:'Une photo suffit. Pas de formulaire.',send:'Prendre la photo',sent:'Nous avons votre photo',sentsub:'Réponse d’ici demain soir. Rien n’est encore remboursé.',out:'Hors de ce prototype',names:{carrot:'Carottes',beet:'Betterave',leek:'Poireaux',tomato:'Tomates',lettuce:'Laitue',corn:'Maïs',peas:'Petits pois',cour:'Courgette'},how:{peas:'500 g, bons crus',cour:'2 pièces',corn:'3 épis'},weeks:['13 août','20 août','27 août'],comes:'livré',tap:'toucher pour sauter'}};
const P={carrot:'<path d="M20 26l24 32c4-10 8-22 6-32z" fill="#f0862e"/><path d="M34 26C28 10 24 12 20 8M36 26V6M38 26c4-12 10-10 14-16" stroke="#3c8a4b" stroke-width="5" fill="none"/>',beet:'<circle cx="34" cy="40" r="18" fill="#8b2252"/><path d="M34 56v10" stroke="#8b2252" stroke-width="4"/><path d="M32 24C24 12 18 14 16 6M36 24c2-12 10-12 12-20" stroke="#3c8a4b" stroke-width="6" fill="none"/>',leek:'<path d="M28 62V30h12v32z" fill="#f3f7e4"/><path d="M28 34L12 6l18 14 4-16 4 16L56 6 40 34z" fill="#3c8a4b"/>',tomato:'<circle cx="34" cy="38" r="21" fill="#e4572e"/><path d="M34 22l-10-5M34 22l10-5M34 22V10" stroke="#3c8a4b" stroke-width="5"/>',lettuce:'<path d="M34 62C10 60 6 36 14 24 18 8 50 8 54 24c8 12 4 36-20 38z" fill="#79b851"/><path d="M34 58V26M34 44L22 32M34 44l12-12" stroke="#dff0c8" stroke-width="4" fill="none"/>',corn:'<rect x="24" y="8" width="20" height="48" rx="10" fill="#f6c945"/><path d="M34 64C14 58 14 36 18 28c8 6 14 18 16 36zM34 64c20-6 20-28 16-36-8 6-14 18-16 36z" fill="#3c8a4b"/>',peas:'<path d="M6 44C16 14 50 10 62 22 56 50 22 62 6 44z" fill="#3c8a4b"/><circle cx="22" cy="42" r="7" fill="#a7d86d"/><circle cx="35" cy="36" r="8" fill="#a7d86d"/><circle cx="48" cy="29" r="7" fill="#a7d86d"/>',cour:'<rect x="4" y="26" width="58" height="19" rx="9" fill="#3f7d3a" transform="rotate(-20 34 36)"/><path d="M14 46l38-14" stroke="#8fbf73" stroke-width="4"/>'};
const pic=k=>`<svg viewBox="0 0 68 68" aria-hidden="true">${P[k]}</svg>`,$=(s,r=document)=>[...r.querySelectorAll(s)],id=x=>document.getElementById(x);let lang='en',at='box',full=['carrot','beet','leek','tomato','lettuce','corn'],t;
const tile=(k,c='')=>`<button class="it ${c}" data-item="${k}">${pic(k)}${W[lang].names[k]}</button>`;
function fill(){document.documentElement.lang=lang;$('[data-w]').forEach(e=>e.textContent=W[lang][e.dataset.w]);id('crate').innerHTML=full.map(k=>tile(k)).join('');id('crate2').innerHTML=full.map(k=>tile(k==='beet'?'peas':k,k==='beet'?'new':'')).join('');id('choice').innerHTML=['peas','cour','corn'].map(k=>`<button class="row" data-take="${k}">${pic(k)}<span>${W[lang].names[k]}<small>${W[lang].how[k]}</small></span></button>`).join('');id('weeks').innerHTML=W[lang].weeks.map((w,i)=>`<button class="week" data-week="${i}">${w}<span>${W[lang].tap}</span></button>`).join('');id('pic').innerHTML=pic('tomato')}
function toast(x){const e=id('toast');e.textContent=x;e.classList.add('on');clearTimeout(t);t=setTimeout(()=>e.classList.remove('on'),1800)}
function go(x){if(!$(`[data-screen=${x}]`).length)return;at=x;fill();$('section').forEach(s=>{const on=s.dataset.screen===x;s.classList.toggle('on',on);s.inert=!on});parent.postMessage({at:x},'*')}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.item){if(at==='box'&&d.item==='beet'){b.classList.add('gone');setTimeout(()=>go('swap'),330)}else toast(W[lang].out)}else if(d.take)d.take==='peas'?go('swapped'):toast(W[lang].out);else if(d.week)d.week==='1'?(b.classList.add('off'),setTimeout(()=>go('skipped'),300)):toast(W[lang].out);else if(b.id==='undo')go('box');else if(d.go==='reported'){id('pic').parentNode.classList.add('shot');setTimeout(()=>{id('pic').parentNode.classList.remove('shot');go('reported')},480)}else if(d.go)go(d.go)});
// the bridge to the presentation page
addEventListener('message',e=>{const m=e.data||{};if(m.lang&&W[m.lang]){lang=m.lang;fill()}if(m.go&&m.go!==at)go(m.go)});addEventListener('keydown',e=>{if(/^(Arrow(Left|Right)|Page(Up|Down)|Escape)$/.test(e.key))parent.postMessage({key:e.key},'*')});
go('box');
}
</script></body></html>

---

## File: `scripts/example/site.json`

{
 "title": {
  "en": "Get the box you want",
  "fr": "Le panier que vous voulez"
 },
 "languages": [
  "en",
  "fr"
 ],
 "promise": {
  "en": "Members change their weekly vegetable box in two taps, so they stay instead of cancelling.",
  "fr": "Les membres modifient leur panier hebdomadaire en deux gestes et restent au lieu de résilier."
 },
 "status": {
  "en": "Invented example. Company, numbers and people are made up.",
  "fr": "Exemple inventé. Entreprise, chiffres et personnes sont fictifs."
 },
 "author": {
  "en": "Greenbox product design",
  "fr": "Design produit Greenbox"
 },
 "date": {
  "en": "3 August 2026",
  "fr": "3 août 2026"
 },
 "version": "0.3",
 "hero": {
  "demo": {
   "prototype": "app",
   "go": "box"
  }
 },
 "strategy": {
  "problem": {
   "en": "Members who get the same thing they threw away last week cancel. Changing a box takes a call before noon on Monday.",
   "fr": "Les membres qui reçoivent encore ce qu’ils ont jeté la semaine passée résilient. Modifier un panier demande un appel avant lundi midi."
  },
  "direction": {
   "en": "Let people correct a box instead of choosing one from nothing.",
   "fr": "Laisser corriger un panier plutôt que le composer de zéro."
  },
  "audience": {
   "en": "For members in their first three months, when most cancellations happen.",
   "fr": "Pour les membres des trois premiers mois, quand la plupart des résiliations ont lieu."
  },
  "principles": [
   {
    "title": {
     "en": "The box comes ready",
     "fr": "Le panier est prêt"
    },
    "text": {
     "en": "Doing nothing gives a good box.",
     "fr": "Ne rien faire donne un bon panier."
    }
   },
   {
    "title": {
     "en": "One tap to say no",
     "fr": "Un geste pour dire non"
    },
    "text": {
     "en": "Changing starts on the vegetable itself.",
     "fr": "La modification part du légume lui-même."
    }
   },
   {
    "title": {
     "en": "Say what is certain",
     "fr": "Dire ce qui est sûr"
    },
    "text": {
     "en": "Sent is not refunded; the text says which.",
     "fr": "Envoyé ne veut pas dire remboursé ; le texte le précise."
    }
   }
  ],
  "measures": [
   {
    "name": {
     "en": "Members who cancel in three months",
     "fr": "Membres qui résilient en trois mois"
    },
    "today": 31,
    "target": 22,
    "scale": 40,
    "unit": " %",
    "how": {
     "en": "subscription data, by month of joining",
     "fr": "données d’abonnement, par mois d’inscription"
    }
   },
   {
    "name": {
     "en": "Calls about changes, each week",
     "fr": "Appels pour modification, par semaine"
    },
    "today": 240,
    "target": 60,
    "scale": 300,
    "how": {
     "en": "reasons for calls noted by the service team",
     "fr": "motifs d’appel notés par le service client"
    }
   }
  ],
  "not": [
   {
    "en": "No free choice from the whole shop: that is another product.",
    "fr": "Pas de choix libre dans toute la boutique : c’est un autre produit."
   },
   {
    "en": "No points or badges.",
    "fr": "Ni points ni badges."
   }
  ]
 },
 "use_cases": [
  {
   "id": "UC-BOX-01",
   "name": {
    "en": "Swap one vegetable for another",
    "fr": "Remplacer un légume par un autre"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Must",
    "fr": "Indispensable"
   },
   "goal": {
    "en": "Get a box without the one thing nobody at home eats.",
    "fr": "Recevoir un panier sans ce que personne ne mange à la maison."
   },
   "trigger": {
    "en": "The message that next week’s box is packed on Tuesday",
    "fr": "Le message annonçant la préparation du panier mardi"
   },
   "before": {
    "en": "The box can still be changed (until Tuesday, 8 pm)",
    "fr": "Le panier est encore modifiable (jusqu’à mardi 20 h)"
   },
   "success": {
    "en": "The box shows the new vegetable, at the same price",
    "fr": "Le panier montre le nouveau légume, au même prix"
   },
   "insight": {
    "en": "Seven of nine people who cancelled named one vegetable they kept throwing away.",
    "fr": "Sept personnes sur neuf ayant résilié ont cité un légume qu’elles jetaient toujours."
   },
   "basis": "research",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Looks at the box for Thursday",
      "fr": "Regarde le panier de jeudi"
     },
     "go": "box"
    },
    {
     "by": "person",
     "text": {
      "en": "Taps the beetroot",
      "fr": "Touche la betterave"
     },
     "go": "swap"
    },
    {
     "by": "system",
     "text": {
      "en": "Offers three vegetables of the same price",
      "fr": "Propose trois légumes au même prix"
     }
    },
    {
     "by": "person",
     "text": {
      "en": "Takes the peas",
      "fr": "Prend les petits pois"
     },
     "go": "swapped"
    },
    {
     "by": "system",
     "text": {
      "en": "Changes the box and offers to undo",
      "fr": "Modifie le panier et propose d’annuler"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "Tuesday, 8 pm has passed.",
      "fr": "Mardi 20 h est passé."
     },
     "then": {
      "en": "The box is shown as packed, with the day the next one opens.",
      "fr": "Le panier est indiqué comme prêt, avec la date du prochain."
     }
    },
    {
     "at": 3,
     "when": {
      "en": "Fewer than three are left.",
      "fr": "Il en reste moins de trois."
     },
     "then": {
      "en": "Shows what there is, and \"a little more of the rest\".",
      "fr": "Montre ce qu’il y a, et « un peu plus du reste »."
     }
    },
    {
     "when": {
      "en": "No connection",
      "fr": "Pas de connexion"
     },
     "then": {
      "en": "The box stays readable. The swap is kept and marked \"not sent yet\".",
      "fr": "Le panier reste lisible. L’échange est gardé et marqué « pas encore envoyé »."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Three offers, not the whole list",
      "fr": "Trois propositions, pas toute la liste"
     },
     "why": {
      "en": "People in the test compared and gave up on a list of 24.",
      "fr": "Pendant le test, une liste de 24 a fait abandonner."
     },
     "instead": {
      "en": "a search field over everything in stock",
      "fr": "un champ de recherche sur tout le stock"
     }
    },
    {
     "choice": {
      "en": "Changed at once, with undo",
      "fr": "Modifié tout de suite, annulable"
     },
     "why": {
      "en": "Nothing is lost by a wrong tap before Tuesday.",
      "fr": "Un faux geste avant mardi ne coûte rien."
     },
     "instead": {
      "en": "a question \"are you sure?\"",
      "fr": "une question « êtes-vous sûr ? »"
     }
    }
   ],
   "open": [
    {
     "en": "May two items be swapped, or more? The packing line has to say.",
     "fr": "Peut-on échanger deux produits ou plus ? L’atelier doit le dire."
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "box"
   }
  },
  {
   "id": "UC-BOX-02",
   "name": {
    "en": "Skip a week",
    "fr": "Sauter une semaine"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Must",
    "fr": "Indispensable"
   },
   "goal": {
    "en": "Not pay for a box while away.",
    "fr": "Ne pas payer un panier pendant une absence."
   },
   "trigger": {
    "en": "A holiday, or a full fridge",
    "fr": "Des vacances, ou un frigo plein"
   },
   "success": {
    "en": "The week is marked as skipped, and the next delivery is named",
    "fr": "La semaine est marquée comme sautée et la prochaine livraison est nommée"
   },
   "insight": {
    "en": "\"Holiday\" is the second most common reason given for cancelling.",
    "fr": "« Vacances » est le deuxième motif de résiliation."
   },
   "basis": "data",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Opens the coming weeks",
      "fr": "Ouvre les prochaines semaines"
     },
     "go": "skip"
    },
    {
     "by": "person",
     "text": {
      "en": "Taps 20 August",
      "fr": "Touche le 20 août"
     },
     "go": "skipped"
    },
    {
     "by": "system",
     "text": {
      "en": "Says what is not charged and when the next box comes",
      "fr": "Dit ce qui n’est pas facturé et quand vient le prochain panier"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "It would be the fourth skipped week.",
      "fr": "Ce serait la quatrième semaine sautée."
     },
     "then": {
      "en": "Offers a smaller box or a box every two weeks.",
      "fr": "Propose un panier plus petit ou un panier toutes les deux semaines."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Say the date of the next box",
      "fr": "Nommer la date du prochain panier"
     },
     "why": {
      "en": "People feared the subscription had ended.",
      "fr": "Les gens craignaient que l’abonnement soit terminé."
     },
     "instead": {
      "en": "only \"week skipped\"",
      "fr": "seulement « semaine sautée »"
     }
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "skip"
   }
  },
  {
   "id": "UC-BOX-03",
   "name": {
    "en": "Report something damaged",
    "fr": "Signaler un produit abîmé"
   },
   "actor": {
    "en": "Member",
    "fr": "Membre"
   },
   "priority": {
    "en": "Should",
    "fr": "Important"
   },
   "goal": {
    "en": "Be believed, and know when an answer comes.",
    "fr": "Être cru, et savoir quand viendra la réponse."
   },
   "trigger": {
    "en": "Unpacking a squashed tomato",
    "fr": "Une tomate écrasée au déballage"
   },
   "success": {
    "en": "The picture is with the service team, and the time of the answer is known",
    "fr": "Le service client a la photo et le délai de réponse est connu"
   },
   "insight": {
    "en": "Members wait for a refund they think has been made.",
    "fr": "Des membres attendent un remboursement qu’ils croient déjà fait."
   },
   "basis": "complaint",
   "flow": [
    {
     "by": "person",
     "text": {
      "en": "Opens the report",
      "fr": "Ouvre le signalement"
     },
     "go": "report"
    },
    {
     "by": "person",
     "text": {
      "en": "Takes one picture",
      "fr": "Prend une photo"
     },
     "go": "reported"
    },
    {
     "by": "system",
     "text": {
      "en": "Confirms the picture, names the time of the answer, says that nothing is refunded yet",
      "fr": "Confirme la photo, annonce le délai et précise que rien n’est encore remboursé"
     }
    }
   ],
   "otherwise": [
    {
     "at": 2,
     "when": {
      "en": "The camera is not allowed.",
      "fr": "L’appareil photo n’est pas autorisé."
     },
     "then": {
      "en": "Offers a picture from the phone, or a line of text.",
      "fr": "Propose une photo du téléphone ou une ligne de texte."
     }
    }
   ],
   "decisions": [
    {
     "choice": {
      "en": "Picture first, no form",
      "fr": "La photo d’abord, pas de formulaire"
     },
     "why": {
      "en": "The service team decided from the picture in most cases it looked back on.",
      "fr": "Le service client a presque toujours décidé d’après la photo."
     },
     "instead": {
      "en": "a form with six fields",
      "fr": "un formulaire de six champs"
     }
    }
   ],
   "open": [
    {
     "en": "Who answers at the weekend?",
     "fr": "Qui répond le week-end ?"
    }
   ],
   "demo": {
    "prototype": "app",
    "go": "report"
   }
  }
 ],
 "prototypes": [
  {
   "id": "app",
   "name": {
    "en": "Member app",
    "fr": "Application des membres"
   },
   "kind": "phone",
   "file": "prototype.html",
   "note": {
    "en": "Tap the beetroot, skip a week, or report a tomato. What is not built says so.",
    "fr": "Touchez la betterave, sautez une semaine ou signalez une tomate. Ce qui n’existe pas le dit."
   }
  }
 ],
 "next": [
  {
   "when": {
    "en": "August",
    "fr": "Août"
   },
   "what": {
    "en": "Test with eight members",
    "fr": "Test avec huit membres"
   },
   "result": {
    "en": "We know whether three offers are enough.",
    "fr": "Nous savons si trois propositions suffisent."
   }
  },
  {
   "when": {
    "en": "September",
    "fr": "Septembre"
   },
   "what": {
    "en": "Swap for one town",
    "fr": "Échange dans une ville"
   },
   "result": {
    "en": "First numbers from real boxes.",
    "fr": "Premiers chiffres sur de vrais paniers."
   }
  },
  {
   "when": {
    "en": "October",
    "fr": "Octobre"
   },
   "what": {
    "en": "Decide on skipping",
    "fr": "Décision sur les semaines sautées"
   },
   "result": {
    "en": "Built if cancellations go down.",
    "fr": "Réalisé si les résiliations baissent."
   }
  }
 ],
 "sources": [
  {
   "en": "Nine interviews with people who cancelled (invented).",
   "fr": "Neuf entretiens avec des personnes ayant résilié (inventés)."
  }
 ],
 "labels": {
  "fr": {
   "home": "Aperçu",
   "strategy": "Stratégie",
   "use_cases": "Cas d’utilisation",
   "prototype": "Prototype",
   "next": "La suite",
   "present": "Présenter",
   "leave": "Quitter",
   "language": "Langue",
   "author": "Auteur",
   "date": "Date",
   "version": "Version",
   "problem": "Le problème",
   "direction": "Notre direction",
   "audience": "Pour qui",
   "not": "Ce que nous ne faisons pas",
   "principles": "Principes",
   "measures": "Comment nous le saurons",
   "today": "Actuel",
   "target": "Objectif",
   "measured": "Mesuré par",
   "actor": "Qui",
   "goal": "But",
   "priority": "Priorité",
   "trigger": "Commence quand",
   "before": "Condition préalable",
   "success": "Terminé quand",
   "insight": "Ce que nous savons",
   "flow": "Déroulement",
   "person": "Personne",
   "system": "Système",
   "otherwise": "Quand cela se passe autrement",
   "decisions": "Décisions",
   "instead": "Au lieu de",
   "open": "Encore ouvert",
   "from_start": "Depuis le début",
   "previous": "Précédent",
   "following": "Suivant",
   "step": "Étape",
   "video": "Vidéo",
   "transcript": "Ce que montre la vidéo",
   "basis_research": "issu de la recherche",
   "basis_data": "issu des données",
   "basis_complaint": "issu des réclamations",
   "basis_assumed": "supposé, à vérifier",
   "sources": "Sources",
   "try": "Essayer",
   "all": "Tous les cas d’utilisation",
   "menu": "Menu",
   "keys": "Les flèches font avancer, Échap quitte"
  }
 }
}

---

## File: `scripts/example-report/box-after.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Your box</text><rect x="24" y="90" width="342" height="150" rx="10" fill="#eaf1fd" stroke="#eaf1fd"/><text x="44" y="124" font-size="14" fill="#4a586e" font-weight="400" text-anchor="start">Next box</text><text x="44" y="156" font-size="22" fill="#131c2b" font-weight="650" text-anchor="start">Thursday, 12 March</text><text x="44" y="184" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">Change it until Tuesday, 8 pm</text><rect x="44" y="196" width="140" height="32" rx="6" fill="#fff" stroke="#1857c9"/><text x="114" y="217" font-size="14" fill="#1857c9" font-weight="600" text-anchor="middle">Skip this week</text><rect x="24" y="262" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="299" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Contents</text><rect x="24" y="336" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="373" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Payment</text><rect x="24" y="410" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="447" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Address</text><rect x="24" y="484" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="521" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Settings</text></svg>

---

## File: `scripts/example-report/box-before.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Your box</text><rect x="24" y="90" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="127" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Contents</text><rect x="24" y="164" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="201" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Payment</text><rect x="24" y="238" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="275" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Address</text><rect x="24" y="312" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="349" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Recipes</text><rect x="24" y="386" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="423" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Invite friends</text><rect x="24" y="460" width="342" height="62" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="497" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Settings</text><text x="24" y="570" font-size="13" fill="#8a94a5" font-weight="400" text-anchor="start">Pause, change or stop: see Settings</text></svg>

---

## File: `scripts/example-report/brand.json`

{
 "name": "Weekbox",
 "radius": 16,
 "colours": {
  "accent": "#1857c9",
  "ink": "#131c2b",
  "paper": "#ffffff",
  "band": "#0f2f6b",
  "on_band": "#ffffff"
 }
}

---

## File: `scripts/example-report/done.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">12 March is skipped</text><text x="24" y="104" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Your next box: Thursday, 19 March.</text><text x="24" y="130" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">You can take it back until Tuesday, 8 pm.</text><rect x="24" y="160" width="342" height="52" rx="10" fill="#fff" stroke="#1857c9"/><text x="195" y="192" font-size="16" fill="#1857c9" font-weight="600" text-anchor="middle">Take it back</text></svg>

---

## File: `scripts/example-report/report.json`

{
 "about": "review",
 "languages": [
  "en",
  "fr"
 ],
 "title": {
  "en": "Skipping a box, design review",
  "fr": "Sauter un panier, revue de design"
 },
 "status": {
  "en": "Invented example",
  "fr": "Exemple inventé"
 },
 "purpose": {
  "en": "For the product team: what keeps people from skipping a week, and the change to agree on.",
  "fr": "Pour l’équipe produit : ce qui empêche de sauter une semaine, et le changement à décider."
 },
 "device": "phone",
 "author": "Mai Keller",
 "version": "1.0",
 "released": "2026-03-04",
 "company": "Weekbox",
 "department": {
  "en": "Product Design",
  "fr": "Design produit"
 },
 "labels": {
  "fr": {
   "author": "Auteur",
   "version": "Version",
   "before": "Avant",
   "after": "Après",
   "menu": "Sommaire",
   "appendix": "Annexe",
   "previous": "Retour",
   "following": "Suite",
   "source": "Source",
   "who": "Qui",
   "by": "Avant le",
   "advice": "Notre avis",
   "larger": "Agrandir",
   "close": "Fermer",
   "language": "Langue",
   "critical": "Critique",
   "major": "Majeur",
   "minor": "Mineur",
   "best": "Bonne pratique",
   "problem": "Problème",
   "evidence": "Preuve",
   "effect": "Effet",
   "fix": "Changement proposé",
   "where": "Où",
   "confidence": "Certitude",
   "code": "Règle",
   "level": "Niveau",
   "all": "Tous",
   "search": "Chercher",
   "table": "En tableau",
   "detail": "Voir le détail",
   "findings": "Constats",
   "none": "Rien ne correspond à ce choix.",
   "download": "Télécharger la liste (CSV)",
   "counted": "compté dans la liste des constats",
   "other": "Non précisé",
   "done": "Seul",
   "helped": "Avec aide",
   "failed": "Pas réussi",
   "of": "sur",
   "effort": "Effort",
   "gain": "Effet pour les gens",
   "low": "faible",
   "middle": "moyen",
   "high": "élevé",
   "first": "À faire d’abord",
   "expand": "Tout ouvrir",
   "light": "Clair",
   "dark": "Sombre",
   "theme": "Apparence",
   "rows": "lignes",
   "confidential": "Confidentiel",
   "reading": "Comment lire",
   "later": "Plus tard",
   "plan": "À planifier",
   "read_bars": "Chaque barre est un groupe. Plus la barre est longue, plus le nombre à côté est grand.",
   "read_stack": "Chaque barre est un groupe ; sa longueur est le total. Les couleurs divisent ce total ; leur sens est à côté des points.",
   "read_share": "La barre entière est tout ce qui a été compté. Chaque partie montre ce qui revient à un groupe.",
   "read_line": "De gauche à droite : le temps. Plus la ligne est haute, plus la valeur est grande.",
   "read_heat": "Une case pour chaque couple ligne et colonne. Plus la case est foncée, plus le nombre est grand.",
   "read_change": "Point gris : avant. Point coloré : maintenant. La ligne entre eux est le changement.",
   "read_priority": "Chaque carte est un changement. Plus elle est haute, plus elle aide ; plus elle est à droite, plus il y a de travail. En haut à gauche d’abord."
  }
 },
 "sections": [
  {
   "id": "overview",
   "menu": {
    "en": "Overview",
    "fr": "En bref"
   },
   "title": {
    "en": "People stop the whole subscription because they do not find how to skip one week",
    "fr": "Les gens arrêtent tout l’abonnement parce qu’ils ne trouvent pas comment sauter une semaine"
   },
   "lead": {
    "en": "Put the skip beside the date of the next box, and say what it costs before people press. The box itself and its prices stay as they are.",
    "fr": "Mettre le saut à côté de la date du prochain panier et dire ce qu’il coûte avant d’appuyer. Le panier et ses prix ne changent pas."
   },
   "blocks": [
    {
     "kind": "stats",
     "from": "findings"
    },
    {
     "kind": "picture",
     "file": "box-after.svg",
     "caption": {
      "en": "The new start: date, last moment and the skip in one place",
      "fr": "Le nouveau départ : date, dernier moment et saut au même endroit"
     },
     "points": [
      {
       "en": "Stays: the calm list, the blue of the brand, one box a week.",
       "fr": "Reste : la liste calme, le bleu de la marque, un panier par semaine."
      },
      {
       "en": "New: the next box comes first, with its one frequent action.",
       "fr": "Nouveau : le prochain panier d’abord, avec son action la plus fréquente."
      }
     ]
    }
   ]
  },
  {
   "id": "figures",
   "menu": {
    "en": "Figures",
    "fr": "Chiffres"
   },
   "title": {
    "en": "Half of the problems stand on the page where people pause",
    "fr": "La moitié des problèmes se trouve sur la page Pause"
   },
   "lead": {
    "en": "Four of the eight are major. Nothing blocks people completely, but wording and missing certainty lead them to the wrong button.",
    "fr": "Quatre sur huit sont majeurs. Rien ne bloque complètement, mais les mots et le manque de certitude mènent au mauvais bouton."
   },
   "blocks": [
    {
     "kind": "charts",
     "items": [
      {
       "kind": "stack",
       "wide": true,
       "title": {
        "en": "Pause has the most problems, Your box the same number of major ones",
        "fr": "Pause a le plus de problèmes, Votre panier autant de majeurs"
       },
       "from": "findings",
       "by": "area",
       "name": {
        "en": "Place",
        "fr": "Lieu"
       },
       "read": {
        "en": "A group is a page of the product; one finding is counted at the page where people met it.",
        "fr": "Un groupe est une page du produit ; un constat est compté à la page où on l’a rencontré."
       }
      },
      {
       "kind": "share",
       "title": {
        "en": "Four of eight are major",
        "fr": "Quatre sur huit sont majeurs"
       },
       "from": "findings",
       "read": {
        "en": "Counted are all eight findings. Major: the text or the way misleads people.",
        "fr": "Les huit constats sont comptés. Majeur : le texte ou le chemin induit en erreur."
       }
      },
      {
       "kind": "bars",
       "title": {
        "en": "Finding and being sure weigh more than wording",
        "fr": "Trouver et être sûr pèsent plus que les mots"
       },
       "from": "findings",
       "by": "theme",
       "name": {
        "en": "Theme",
        "fr": "Thème"
       },
       "measure": {
        "en": "Findings",
        "fr": "Constats"
       },
       "read": {
        "en": "Being sure: people do not know whether it worked. Finding the way: they look in the wrong place. Wording: a word is taken for something else.",
        "fr": "Être sûr : on ne sait pas si cela a marché. Trouver : on cherche au mauvais endroit. Mots : un mot est compris autrement."
       }
      }
     ]
    }
   ]
  },
  {
   "id": "problems",
   "menu": {
    "en": "Problems in short",
    "fr": "Problèmes en bref"
   },
   "title": {
    "en": "Three things lie behind the eight findings",
    "fr": "Trois choses expliquent les huit constats"
   },
   "blocks": [
    {
     "kind": "issues",
     "items": [
      {
       "title": {
        "en": "The way to skip is hidden",
        "fr": "Le chemin pour sauter est caché"
       },
       "text": {
        "en": "It stands at the end of the page and asks for dates people have to work out.",
        "fr": "Il est en bas de page et demande des dates à calculer."
       },
       "findings": [
        "R-01",
        "R-06",
        "R-08"
       ],
       "section": "find"
      },
      {
       "title": {
        "en": "The words frighten",
        "fr": "Les mots font peur"
       },
       "text": {
        "en": "No price, and a sentence that sounds like the end of the subscription.",
        "fr": "Pas de prix, et une phrase qui sonne comme la fin de l’abonnement."
       },
       "findings": [
        "R-02",
        "R-03"
       ],
       "section": "fear"
      },
      {
       "title": {
        "en": "Nobody can be sure it worked",
        "fr": "Personne n’est sûr que cela a marché"
       },
       "text": {
        "en": "The last moment, the result and the way back are not shown.",
        "fr": "Le dernier moment, le résultat et le retour ne sont pas montrés."
       },
       "findings": [
        "R-04",
        "R-05",
        "R-07"
       ],
       "section": "way"
      }
     ]
    },
    {
     "kind": "priority",
     "title": {
      "en": "Two small changes settle most of it",
      "fr": "Deux petits changements règlent l’essentiel"
     },
     "items": [
      {
       "label": {
        "en": "Skip beside the next date",
        "fr": "Saut à côté de la date"
       },
       "effect": "high",
       "effort": "low"
      },
      {
       "label": {
        "en": "Say cost and next box",
        "fr": "Dire le coût et le prochain panier"
       },
       "effect": "high",
       "effort": "low"
      },
      {
       "label": {
        "en": "Way back until Tuesday",
        "fr": "Retour jusqu’à mardi"
       },
       "effect": "middle",
       "effort": "middle"
      },
      {
       "label": {
        "en": "Groups in Settings",
        "fr": "Groupes dans les réglages"
       },
       "effect": "low",
       "effort": "low"
      }
     ],
     "read": {
      "en": "The four cards are the changes proposed in this report; effort is our estimate and not yet confirmed by the developers.",
      "fr": "Les quatre cartes sont les changements proposés ici ; l’effort est notre estimation, pas encore confirmée par les développeurs."
     }
    }
   ]
  },
  {
   "id": "find",
   "group": {
    "en": "Detail",
    "fr": "Détail"
   },
   "menu": {
    "en": "The skip is hidden",
    "fr": "Le saut est caché"
   },
   "title": {
    "en": "The way to skip stands in small grey letters under six other things",
    "fr": "Le chemin pour sauter est écrit en petit et gris sous six autres choses"
   },
   "blocks": [
    {
     "kind": "compare",
     "before": {
      "file": "box-before.svg",
      "caption": {
       "en": "The only hint is the last line, and it leads to Settings.",
       "fr": "Le seul indice est la dernière ligne, et elle mène aux réglages."
      },
      "marks": [
       {
        "x": 0.04,
        "y": 0.86,
        "w": 0.62,
        "h": 0.05
       }
      ]
     },
     "after": {
      "file": "box-after.svg",
      "caption": {
       "en": "The date of the next box is seen first, the skip stands beside it.",
       "fr": "La date du prochain panier se voit d’abord, le saut est à côté."
      },
      "marks": [
       {
        "x": 0.1,
        "y": 0.3,
        "w": 0.38,
        "h": 0.06
       }
      ]
     },
     "points": [
      {
       "en": "People who were away for a week looked in Payment and Address first.",
       "fr": "Les personnes absentes une semaine ont d’abord cherché dans Paiement et Adresse."
      },
      {
       "en": "Now the action is on the first page and needs no search.",
       "fr": "L’action est maintenant sur la première page, sans recherche."
      }
     ]
    }
   ]
  },
  {
   "id": "fear",
   "menu": {
    "en": "The words frighten",
    "fr": "Les mots font peur"
   },
   "title": {
    "en": "\"Status will be changed\" makes people think they lose the subscription",
    "fr": "« Le statut sera modifié » fait croire que l’on perd l’abonnement"
   },
   "blocks": [
    {
     "kind": "compare",
     "before": {
      "file": "skip-before.svg",
      "caption": {
       "en": "Two dates to work out, and no word about money.",
       "fr": "Deux dates à calculer, et pas un mot sur l’argent."
      }
     },
     "after": {
      "file": "skip-after.svg",
      "caption": {
       "en": "What happens, what it costs and when the next box comes.",
       "fr": "Ce qui se passe, ce que cela coûte et quand vient le prochain panier."
      }
     },
     "points": [
      {
       "en": "One question instead of a form with two dates.",
       "fr": "Une question au lieu d’un formulaire avec deux dates."
      }
     ]
    }
   ]
  },
  {
   "id": "way",
   "menu": {
    "en": "The new way",
    "fr": "Le nouveau chemin"
   },
   "title": {
    "en": "Two presses, and a way back until Tuesday evening",
    "fr": "Deux touches, et un retour possible jusqu’au mardi soir"
   },
   "blocks": [
    {
     "kind": "flow",
     "items": [
      {
       "file": "box-after.svg",
       "title": {
        "en": "See the next box",
        "fr": "Voir le prochain panier"
       },
       "text": {
        "en": "The date and the last moment are there without a search.",
        "fr": "La date et le dernier moment sont là sans chercher."
       }
      },
      {
       "file": "skip-after.svg",
       "title": {
        "en": "Decide",
        "fr": "Décider"
       },
       "text": {
        "en": "The cost is said before the press.",
        "fr": "Le coût est dit avant d’appuyer."
       }
      },
      {
       "file": "done.svg",
       "title": {
        "en": "Be sure",
        "fr": "Être sûr"
       },
       "text": {
        "en": "The new date is confirmed, and it can be taken back.",
        "fr": "La nouvelle date est confirmée, et on peut revenir en arrière."
       }
      }
     ]
    }
   ]
  },
  {
   "id": "decide",
   "menu": {
    "en": "To decide",
    "fr": "À décider"
   },
   "title": {
    "en": "Two decisions before it is built",
    "fr": "Deux décisions avant de construire"
   },
   "blocks": [
    {
     "kind": "decisions",
     "items": [
      {
       "what": {
        "en": "How late can a box still be skipped?",
        "fr": "Jusqu’à quand peut-on sauter un panier ?"
       },
       "advice": {
        "en": "Tuesday, 8 pm, as long as the kitchen can still change its order.",
        "fr": "Mardi 20 h, tant que la cuisine peut changer sa commande."
       },
       "who": {
        "en": "Head of the kitchen",
        "fr": "Responsable de la cuisine"
       },
       "by": "2026-03-13"
      },
      {
       "what": {
        "en": "May people skip several weeks at once?",
        "fr": "Peut-on sauter plusieurs semaines d’un coup ?"
       },
       "advice": {
        "en": "Not in the first version; one week covers what people asked for.",
        "fr": "Pas dans la première version ; une semaine couvre la demande."
       },
       "who": {
        "en": "Product lead",
        "fr": "Responsable produit"
       },
       "by": "2026-03-13"
      }
     ]
    }
   ],
   "group": {
    "en": "Decide",
    "fr": "Décider"
   }
  },
  {
   "id": "list",
   "appendix": true,
   "menu": {
    "en": "All findings",
    "fr": "Tous les constats"
   },
   "title": {
    "en": "All findings, for those who repair",
    "fr": "Tous les constats, pour ceux qui corrigent"
   },
   "blocks": [
    {
     "kind": "findings"
    },
    {
     "kind": "note",
     "text": {
      "en": "Not judged: use with a screen reader, and very long names of recipes. Nothing here was measured with people; the example is invented.",
      "fr": "Non évalué : lecteur d’écran et noms de recettes très longs. Rien n’a été mesuré avec des personnes ; l’exemple est inventé."
     }
    }
   ]
  }
 ],
 "findings": [
  {
   "id": "R-01",
   "level": "major",
   "title": {
    "en": "The skip is only a grey line at the end of the page",
    "fr": "Le saut n’est qu’une ligne grise en bas de page"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "Last line",
    "fr": "Dernière ligne"
   },
   "evidence": {
    "en": "13 px, contrast 2.6 to 1, below six other entries",
    "fr": "13 px, contraste de 2,6 pour 1, sous six autres entrées"
   },
   "effect": {
    "en": "People who are away do not find it and stop the subscription",
    "fr": "Les personnes absentes ne le trouvent pas et arrêtent l’abonnement"
   },
   "fix": {
    "en": "The action beside the date of the next box",
    "fr": "L’action à côté de la date du prochain panier"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   },
   "file": "box-before.svg",
   "marks": [
    {
     "x": 0.04,
     "y": 0.86,
     "w": 0.62,
     "h": 0.05
    }
   ]
  },
  {
   "id": "R-02",
   "level": "major",
   "title": {
    "en": "The page does not say what a skipped week costs",
    "fr": "La page ne dit pas ce que coûte une semaine sautée"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Wording",
    "fr": "Les mots"
   },
   "where": {
    "en": "Below the dates",
    "fr": "Sous les dates"
   },
   "evidence": {
    "en": "No word about money on the whole page",
    "fr": "Pas un mot sur l’argent sur toute la page"
   },
   "effect": {
    "en": "People fear they pay twice, or lose their price",
    "fr": "On craint de payer deux fois ou de perdre son prix"
   },
   "fix": {
    "en": "\"You pay nothing for this week\" above the button",
    "fr": "« Vous ne payez rien cette semaine » au-dessus du bouton"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   },
   "file": "skip-before.svg"
  },
  {
   "id": "R-03",
   "level": "major",
   "title": {
    "en": "\"Status will be changed\" sounds like the end of the subscription",
    "fr": "« Le statut sera modifié » sonne comme la fin de l’abonnement"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Wording",
    "fr": "Les mots"
   },
   "where": {
    "en": "Text above Confirm",
    "fr": "Texte au-dessus de Confirmer"
   },
   "evidence": {
    "en": "A word of the system, no word about the next box",
    "fr": "Un mot du système, rien sur le prochain panier"
   },
   "effect": {
    "en": "People leave the page and write to the service",
    "fr": "On quitte la page et on écrit au service client"
   },
   "fix": {
    "en": "Say which box is left out and when the next one comes",
    "fr": "Dire quel panier est omis et quand vient le suivant"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   }
  },
  {
   "id": "R-04",
   "level": "major",
   "title": {
    "en": "The last moment to skip is not shown",
    "fr": "Le dernier moment pour sauter n’est pas indiqué"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "Next to the date",
    "fr": "À côté de la date"
   },
   "evidence": {
    "en": "The rule \"Tuesday, 8 pm\" stands only in the terms",
    "fr": "La règle « mardi 20 h » n’est que dans les conditions"
   },
   "effect": {
    "en": "People try on Wednesday and get a box they do not want",
    "fr": "On essaie le mercredi et on reçoit un panier non voulu"
   },
   "fix": {
    "en": "\"Change it until Tuesday, 8 pm\" under the date",
    "fr": "« Modifiable jusqu’au mardi 20 h » sous la date"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-05",
   "level": "minor",
   "title": {
    "en": "There is no way back after Confirm",
    "fr": "Pas de retour possible après Confirmer"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "After Confirm",
    "fr": "Après Confirmer"
   },
   "evidence": {
    "en": "The page closes and shows nothing",
    "fr": "La page se ferme et n’affiche rien"
   },
   "effect": {
    "en": "People open it again to see whether it worked",
    "fr": "On la rouvre pour voir si cela a marché"
   },
   "fix": {
    "en": "Say what was done, with a way to take it back",
    "fr": "Dire ce qui a été fait, avec un moyen d’annuler"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-06",
   "level": "minor",
   "title": {
    "en": "Two dates have to be worked out for one week",
    "fr": "Il faut calculer deux dates pour une semaine"
   },
   "area": {
    "en": "Pause page",
    "fr": "Page Pause"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "From and until",
    "fr": "Du et au"
   },
   "evidence": {
    "en": "Two date fields for a case that is always seven days",
    "fr": "Deux champs de date pour un cas qui fait toujours sept jours"
   },
   "effect": {
    "en": "More work, and wrong weeks",
    "fr": "Plus de travail, et de mauvaises semaines"
   },
   "fix": {
    "en": "Name the week, no date fields",
    "fr": "Nommer la semaine, sans champ de date"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-07",
   "level": "minor",
   "title": {
    "en": "The mail does not name the next box",
    "fr": "L’e-mail ne nomme pas le prochain panier"
   },
   "area": {
    "en": "Confirmation mail",
    "fr": "E-mail de confirmation"
   },
   "theme": {
    "en": "Being sure",
    "fr": "Être sûr"
   },
   "where": {
    "en": "Subject line",
    "fr": "Objet"
   },
   "evidence": {
    "en": "The subject says \"Your account\"",
    "fr": "L’objet dit « Votre compte »"
   },
   "effect": {
    "en": "People cannot tell later which week was skipped",
    "fr": "On ne sait plus quelle semaine a été sautée"
   },
   "fix": {
    "en": "Date of the next box in the subject",
    "fr": "La date du prochain panier dans l’objet"
   },
   "confidence": {
    "en": "Measured in the design",
    "fr": "Mesuré dans la maquette"
   }
  },
  {
   "id": "R-08",
   "level": "best",
   "title": {
    "en": "Settings holds seven entries without groups",
    "fr": "Les réglages ont sept entrées sans groupes"
   },
   "area": {
    "en": "Your box",
    "fr": "Votre panier"
   },
   "theme": {
    "en": "Finding the way",
    "fr": "Trouver le chemin"
   },
   "where": {
    "en": "Settings",
    "fr": "Réglages"
   },
   "evidence": {
    "en": "Seven entries of the same weight",
    "fr": "Sept entrées de même poids"
   },
   "effect": {
    "en": "Slower to read",
    "fr": "Plus lent à lire"
   },
   "fix": {
    "en": "Two groups: box, account",
    "fr": "Deux groupes : panier, compte"
   },
   "confidence": {
    "en": "Judged",
    "fr": "Estimé"
   }
  }
 ]
}

---

## File: `scripts/example-report/skip-after.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Skip a week?</text><text x="24" y="104" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">No box on Thursday, 12 March.</text><text x="24" y="130" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">You pay nothing for that week.</text><text x="24" y="156" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">The next one comes on 19 March.</text><rect x="24" y="190" width="342" height="52" rx="10" fill="#1857c9" stroke="#1857c9"/><text x="195" y="222" font-size="16" fill="#fff" font-weight="600" text-anchor="middle">Skip this week</text><text x="195" y="276" font-size="16" fill="#1857c9" font-weight="600" text-anchor="middle">Keep the box</text></svg>

---

## File: `scripts/example-report/skip-before.svg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 390 640" font-family="Inter,system-ui,sans-serif"><rect width="390" height="640" fill="#fff"/><text x="24" y="60" font-size="24" fill="#131c2b" font-weight="650" text-anchor="start">Pause</text><text x="24" y="104" font-size="15" fill="#4a586e" font-weight="400" text-anchor="start">Subscription status will be changed.</text><rect x="24" y="130" width="342" height="52" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="162" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">Start date</text><rect x="24" y="196" width="342" height="52" rx="10" fill="#fff" stroke="#d5dce8"/><text x="40" y="228" font-size="16" fill="#131c2b" font-weight="400" text-anchor="start">End date</text><rect x="24" y="272" width="342" height="52" rx="10" fill="#1857c9" stroke="#1857c9"/><text x="195" y="304" font-size="16" fill="#fff" font-weight="600" text-anchor="middle">Confirm</text></svg>

---

## File: `scripts/site.css`

/* Neutral ground for a presentation website. Colours, font, corner radius and logo come from the brand file as variables; nothing of a brand stands here. */
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 var(--font);--soft:color-mix(in srgb,var(--ink) 68%,var(--paper));--line:color-mix(in srgb,var(--ink) 16%,var(--paper));--tint:color-mix(in srgb,var(--accent) 8%,var(--paper));--wash:color-mix(in srgb,var(--ink) 4%,var(--paper));overflow-x:clip;min-height:100vh;display:flex;flex-direction:column}main{flex:1}
.in{max-width:1280px;width:100%;margin:0 auto;padding-left:32px;padding-right:32px}h1,h2,h3,h4,p,ol,ul,dl,dd,figure{margin:0;padding:0}ol{list-style:none}h1{font-size:clamp(34px,4.6vw,64px);line-height:1.05;letter-spacing:-.02em;text-wrap:balance}h2{font-size:clamp(30px,3.4vw,46px);line-height:1.1;letter-spacing:-.015em;text-wrap:balance}h3{font-size:21px;line-height:1.3;margin-bottom:12px}h4{font-size:17px;margin-bottom:8px}
.soft{color:var(--soft)}code{font:600 .82em/1.4 ui-monospace,"SF Mono",Consolas,monospace;color:var(--accent);white-space:nowrap}a{color:inherit}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--accent) 8%,var(--paper));border-bottom:1px solid var(--line)}.top .in{display:flex;align-items:center;gap:20px;min-height:68px}.home-link{display:flex;align-items:center;text-decoration:none;margin-right:auto}.logo{height:30px;width:auto;max-width:190px;object-fit:contain;display:block;font-size:20px}b.logo{height:auto}
nav{display:flex;gap:4px}nav a{text-decoration:none;padding:10px 12px;border-radius:8px;font-weight:600;font-size:16px;white-space:nowrap}nav a:hover{background:var(--wash)}nav a[aria-current]{color:var(--accent);box-shadow:inset 0 -3px 0 var(--accent);border-radius:8px 8px 0 0}
.langs{display:flex;border:1px solid var(--line);border-radius:999px;padding:3px}.langs button{border:0;background:none;border-radius:999px;min-width:44px;min-height:38px;font-weight:700;font-size:14px}.langs button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.present,.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border-radius:999px;border:0;background:var(--accent);color:var(--paper);font-weight:700;text-decoration:none}.band .btn:not(.line){background:var(--on-band);color:var(--band)}.btn.line{background:none;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
.view{display:none}.view.now{display:block;animation:in .45s cubic-bezier(.2,.7,.2,1)}@keyframes in{from{opacity:0;transform:translateY(14px)}}.nojs .view{display:block}.view:not(.home)>.in{padding-top:56px;padding-bottom:88px}
.band{background:var(--band);color:var(--on-band)}.band .in{padding-top:clamp(40px,6vw,88px);padding-bottom:clamp(40px,6vw,88px)}.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center}.two:has(.wide,.desktop,.film){grid-template-columns:minmax(0,5fr) minmax(0,7fr)}
.promise{font-size:clamp(18px,1.7vw,23px);line-height:1.45;margin-top:18px;max-width:38em}.status{margin-top:16px;font-size:15px;opacity:.8;max-width:44em}.go{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}.facts{display:flex;flex-wrap:wrap;gap:10px 32px;margin-top:34px;font-size:15px}.facts dt{opacity:.72}.facts dd{font-weight:600}
.say{padding-top:64px;padding-bottom:88px}.big{font-size:clamp(24px,2.9vw,38px);line-height:1.25;font-weight:650;max-width:26em;text-wrap:balance}.say .soft{margin-top:18px;font-size:19px;max-width:40em}
.turn{display:grid;grid-template-columns:5fr 7fr;margin:34px 0 56px;border-radius:var(--radius);overflow:hidden}.turn>div{padding:32px;background:var(--wash)}.turn .to{background:var(--accent);color:var(--paper)}.turn p{font-size:20px;line-height:1.45}.turn .to p{font-size:25px;line-height:1.35;font-weight:650}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 32px;margin-bottom:52px}.rules>div{border-top:3px solid var(--accent);padding:16px 0 22px}.rules b{font-size:19px;line-height:1.3;display:block;margin-bottom:6px}
.measures{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:34px 48px;margin-bottom:52px}.bar{display:flex;align-items:center;gap:10px;margin:7px 0}.bar span{flex:0 0 76px;font-size:15px;color:var(--soft)}.bar i{height:30px;border-radius:0 6px 6px 0;background:color-mix(in srgb,var(--ink) 26%,var(--paper))}.bar.aim i{background:var(--accent)}.bar b{font-size:19px;font-variant-numeric:tabular-nums}.measure .soft{font-size:15px;margin-top:8px}
.nots{background:var(--wash);border-radius:var(--radius);padding:26px 32px}ul{padding-left:1.15em}li+li{margin-top:6px}
.cases{margin-top:30px;border-top:1px solid var(--line)}.cases li{margin:0;border-bottom:1px solid var(--line)}.cases a{display:grid;grid-template-columns:150px minmax(0,1fr) 170px 110px;gap:8px 24px;align-items:center;text-decoration:none;padding:20px 12px}.cases a:hover{background:var(--tint)}.cases b{font-size:21px;line-height:1.3}.cases p{color:var(--soft)}.who{font-weight:600;font-size:16px}
.prio{justify-self:end;font-size:14px;font-weight:700;border-radius:999px;padding:4px 12px;background:var(--tint);color:var(--accent);white-space:nowrap}.prio:empty{display:none}
.case header p code{font-size:18px;margin-right:14px}.back{display:inline-block;margin-bottom:22px;font-weight:600;color:var(--soft)}.case h2{margin-top:10px}
.pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,400px);gap:clamp(28px,5vw,72px);margin-top:36px;align-items:start}.pair.wide,.pair.desktop,.pair.film-side{grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:36px}.pair.tablet{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.alone{margin-top:36px;max-width:820px}.see{position:sticky;top:92px}.pair.phone,.pair.tablet{margin-top:0}.how>header{margin-bottom:34px}
.brief{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px 28px;margin-bottom:34px}.brief dt{font-size:15px;color:var(--soft)}.brief dd{font-weight:600;line-height:1.4}.pair.wide .brief,.pair.desktop .brief,.pair.film-side .brief{grid-template-columns:1fr;gap:12px}
.flow li{position:relative;margin:0;padding-bottom:8px}.flow li:not(:last-child)::before{content:"";position:absolute;left:25px;top:20px;bottom:-20px;width:2px;background:var(--line)}.flow button,.st{position:relative;display:grid;grid-template-columns:32px minmax(0,1fr);gap:0 14px;width:100%;text-align:left;background:none;border:0;border-radius:10px;padding:10px}.flow button:hover{background:var(--tint)}.flow i{grid-row:span 2;font-style:normal;font-weight:700;font-size:15px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--paper);border:2px solid var(--ink)}.flow .system i{border-radius:8px;background:var(--ink);color:var(--paper)}.by{font-size:14px;color:var(--soft);line-height:1.2}.do{font-size:18px;line-height:1.4;font-weight:550}
.flow li.on button{background:var(--tint)}.flow li.on i{background:var(--accent);border-color:var(--accent);color:var(--paper)}.turnoff{margin:2px 0 8px 56px;padding:8px 14px;border-left:3px solid var(--line);font-size:16px;line-height:1.45}.turnoff em{font-style:normal;font-weight:600}.turnoff b{color:var(--accent)}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px 56px;margin-top:56px;padding-top:44px;border-top:1px solid var(--line)}.why .wide{grid-column:1/-1}.decide{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}.decide>div{background:var(--wash);border-radius:var(--radius);padding:22px 24px}.decide b{font-size:19px;line-height:1.3;display:block;margin-bottom:8px}.decide .soft{margin-top:10px;font-size:16px}.know p{font-size:20px;line-height:1.45}.tag{display:inline-block;margin-top:12px;font-size:14px;font-weight:700;padding:4px 12px;border-radius:999px;background:var(--tint);color:var(--accent)}.tag.assumed{background:none;color:var(--soft);box-shadow:inset 0 0 0 1.5px var(--soft)}
.near{display:flex;justify-content:space-between;gap:12px;margin-top:56px;flex-wrap:wrap}.films{margin-top:48px}
.stage{position:relative;width:100%;margin:0 auto;overflow:hidden;background:#0b0e13;color:#fff}.stage iframe{position:absolute;left:0;top:0;border:0;transform-origin:0 0;background:#fff}.stage.phone,.stage.tablet{border:10px solid #0b0e13;border-radius:44px;max-width:410px;box-shadow:0 0 0 1px #3a4250,0 26px 60px -20px rgba(10,16,28,.45)}.stage.tablet{border-radius:28px;max-width:620px}.stage.desktop,.stage.wide{border-radius:var(--radius);box-shadow:0 0 0 1px var(--line),0 26px 60px -26px rgba(10,16,28,.5);width:100%}.band .stage.phone{max-width:330px}
.film video,.film img{width:100%;border-radius:var(--radius);display:block;background:#0b0e13}.film figcaption{padding-top:12px}summary{cursor:pointer;padding:8px 0;font-weight:600}
.proto{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,430px);gap:48px;margin-top:36px;align-items:start}.proto.wide,.proto.desktop{grid-template-columns:1fr;gap:20px}.starts{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.starts button{min-height:44px;padding:8px 16px;border-radius:10px;border:1px solid var(--line);background:none;text-align:left}.starts button[aria-pressed=true]{background:var(--tint);border-color:var(--accent)}
.lane{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:28px;margin:44px 0 52px}.lane li{margin:0;border-top:3px solid var(--accent);padding-top:18px;position:relative}.lane li::before{content:"";position:absolute;top:-10px;left:0;width:17px;height:17px;border-radius:50%;background:var(--accent)}.lane b{display:block;font-size:20px;line-height:1.3;margin:4px 0 6px}.when{color:var(--soft);font-weight:600}
footer{background:var(--band);color:var(--on-band)}footer .in{display:grid;grid-template-columns:1fr 1fr auto;gap:28px 48px;padding-top:44px;padding-bottom:44px;font-size:15px}footer .facts{margin:0}footer .logo{margin-bottom:14px}.chip{display:inline-block;background:var(--paper);border-radius:8px;padding:10px 14px;margin-bottom:12px}.chip .logo{margin:0}
.bar-present{display:none}.presenting .top,.presenting footer,.presenting .back,.presenting .near,.presenting .go{display:none}.presenting .bar-present{display:flex;position:fixed;z-index:30;left:50%;bottom:16px;transform:translateX(-50%);align-items:center;gap:8px;background:var(--ink);color:var(--paper);border-radius:999px;padding:6px 8px;box-shadow:0 10px 30px rgba(0,0,0,.3);max-width:calc(100vw - 20px);opacity:.35;transition:opacity .2s}.presenting .bar-present:hover,.presenting .bar-present:focus-within,.bar-present.awake{opacity:1!important}.bar-present>button{border:0;background:none;min-width:44px;min-height:44px;border-radius:999px;font-weight:700;font-size:16px}.bar-present .where{font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:46vw}.bar-present .langs{border-color:color-mix(in srgb,var(--paper) 40%,var(--ink))}.bar-present .langs button[aria-pressed=true]{background:var(--paper);color:var(--ink)}
.presenting .in{max-width:1560px}.presenting{font-size:19px}.presenting .view:not(.home)>.in{padding-top:36px}.presenting .home{min-height:100vh;background:var(--band)}.presenting .home .say{display:none}.presenting .home .band{min-height:100vh;display:grid;align-items:center}.presenting .see{top:20px}
@media(max-width:980px){.two,.two:has(.wide,.desktop,.film),.pair,.pair.wide,.pair.desktop,.pair.tablet,.pair.film-side,.proto,.turn{grid-template-columns:minmax(0,1fr)}.see{position:static;order:-1}.pair>.how{display:contents}.how>header{order:-2;margin-bottom:0}.top .in{flex-wrap:wrap;gap:8px 12px;padding-top:10px;padding-bottom:0}nav{order:9;width:100%;overflow-x:auto;scrollbar-width:none}nav a{flex:none}footer .in{grid-template-columns:1fr}}
@media(max-width:640px){body{font-size:16px}.in{padding-left:18px;padding-right:18px}.present{display:none}.cases a{grid-template-columns:minmax(0,1fr) auto;padding:16px 4px}.cases a>div{grid-column:1/-1;grid-row:2}.who{grid-row:3}.turn>div{padding:22px}.turn .to p{font-size:21px}.view:not(.home)>.in{padding-top:32px;padding-bottom:56px}html{scroll-padding-top:124px}.turnoff{margin-left:26px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
@media print{.stage:empty{display:none}@page{size:A3 landscape;margin:12mm}.top,.bar-present,.near,.back,.go{display:none!important}.view{display:block!important;break-before:page;animation:none}.view.home{break-before:auto}.see{position:static}.decide>div,.measure,.flow li,.cases li{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}

---

## File: `scripts/site.js`

// One view at a time, two languages, prototypes that follow the steps, and a way to present with the arrow keys.
// Prototype and page talk by message: the page sends {go, lang}, the prototype answers {at}. The snippet for the prototype stands in references/files.md.
{
  const D = JSON.parse(document.getElementById('data').textContent), all = (s, r = document) => [...r.querySelectorAll(s)], one = (s, r = document) => r.querySelector(s), body = document.body, store = {get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private window */ } }};
  let lang = 0, now = 0, step = -1; const frames = new Map();
  // frames are made when their view opens and taken away when it closes, so that only one prototype runs
  function size(stage) { const f = one('iframe', stage), w = +stage.dataset.w, h = +stage.dataset.h; let W = stage.clientWidth; const room = innerHeight - (body.classList.contains('presenting') ? 60 : 130), side = stage.offsetWidth - W; stage.style.width = ''; W = stage.clientWidth;
    if (innerWidth > 980 && W * h / w > room) { W = Math.max(240, room * w / h); stage.style.width = W + side + 'px'; }
    stage.style.height = W * h / w + stage.offsetHeight - stage.clientHeight + 'px'; if (f) { const free = stage.matches('.wide') && W < w, real = free ? Math.max(W, 390) : w; f.style.width = real + 'px'; f.style.height = real * h / w + 'px'; f.style.transform = `scale(${W / real})`; } }
  const watch = new ResizeObserver(x => x.forEach(e => size(e.target)));
  function put(stage) { const p = D.frames[stage.dataset.p]; if (!p) return; const f = document.createElement('iframe'); f.title = stage.dataset.title; f.allow = 'autoplay; fullscreen'; if (p.file) f.src = p.file[lang] + '#embed'; else f.srcdoc = p.text[p.which[lang]].replace(/<html/i, '<html data-embed'); stage.replaceChildren(f); size(stage); frames.set(stage, f); f.addEventListener('load', () => tell(stage, {lang: D.langs[lang], go: stage.dataset.go || undefined})); watch.observe(stage); }
  const take = stage => { watch.unobserve(stage); stage.replaceChildren(); frames.delete(stage); }, tell = (stage, m) => frames.get(stage)?.contentWindow?.postMessage(m, '*');
  const two = stage => { const p = D.frames[stage.dataset.p]; return p && new Set(p.file || p.which).size > 1; };
  function speak(n) { lang = n; store.set('lang', D.langs[n]); document.documentElement.lang = D.langs[n]; document.title = D.title[n]; const w = D.words[D.langs[n]]; all('[data-t]').forEach(e => { e.textContent = w[+e.dataset.t]; }); all('[data-lang]').forEach(b => b.setAttribute('aria-pressed', b.dataset.lang === D.langs[n])); frames.forEach((f, s) => two(s) ? put(s) : tell(s, {lang: D.langs[n]})); say(); }
  const view = () => document.getElementById(D.views[now][0]), steps = () => all('[data-step]', view());
  function say() { const s = steps(), all = [...view().querySelectorAll('.flow li')]; one('.where').textContent = D.views[now][1][lang] + (step >= 0 ? `  (${D.step[lang]} ${all.indexOf(s[step].closest('li')) + 1}/${all.length})` : `  ${now + 1}/${D.views.length}`); }
  function mark(i) { step = i; steps().forEach((b, k) => { b.closest('li').classList.toggle('on', k === i); b.toggleAttribute('aria-current', k === i); }); say(); }
  function open(i, last) { all('.stage', view()).forEach(take); all('video', view()).forEach(v => v.pause()); view().classList.remove('now'); mark(-1); now = i; const v = view(); v.classList.add('now'); all('.stage', v).forEach(put); const id = D.views[i][0]; all('nav a').forEach(a => { const h = a.hash.slice(1); if (h === id || h === 'use-cases' && v.matches('.case')) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }); step = -1; if (last && steps().length) run(steps().length - 1); say(); scrollTo({top: 0, behavior: 'instant'}); }
  const from = () => Math.max(0, D.views.findIndex(v => v[0] === location.hash.slice(1)));
  const go = (i, last) => { i = Math.max(0, Math.min(D.views.length - 1, i)); if (i === now) return; history.pushState(null, '', '#' + D.views[i][0]); open(i, last); };
  function run(i) { const b = steps()[i]; if (!b) return; mark(i); const s = one('.stage', view()); if (s) { s.dataset.go = b.dataset.step; tell(s, {go: b.dataset.step}); } if (innerWidth <= 980 && s) s.scrollIntoView({block: 'center', behavior: 'smooth'}); else if (body.classList.contains('presenting')) b.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }
  const on = d => { const n = steps().length; if (d > 0 ? step + 1 < n : step > 0) run(step + d); else go(now + d, d < 0); };
  addEventListener('hashchange', () => { const i = from(); if (i !== now) open(i); }); addEventListener('popstate', () => { const i = from(); if (i !== now) open(i); });
  addEventListener('message', e => { for (const [s, f] of frames) if (f.contentWindow === e.source && e.data && e.data.at) { const i = steps().findIndex((b, k) => b.dataset.step === e.data.at && k >= Math.max(0, step)), j = i < 0 ? steps().findIndex(b => b.dataset.step === e.data.at) : i; if (j >= 0) mark(j); all('[data-start]', s.closest('.proto') || document.createElement('i')).forEach(b => b.setAttribute('aria-pressed', b.dataset.start === e.data.at)); } if (e.data && e.data.key) press(e.data.key); });
  document.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.lang) speak(D.langs.indexOf(b.dataset.lang)); else if (b.dataset.step) run(steps().indexOf(b)); else if (b.dataset.start) { const s = one('.stage', b.closest('.proto')); tell(s, {go: b.dataset.start}); all('[data-start]', b.closest('.proto')).forEach(x => x.setAttribute('aria-pressed', x === b)); } else if (b.matches('.present')) present(true); else if (b.matches('.stop')) present(false); else if (b.matches('.prev')) on(-1); else if (b.matches('.fwd')) on(1); });
  function present(yes) { body.classList.toggle('presenting', yes); if (yes) document.documentElement.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen(); all('.stage', view()).forEach(size); say(); wake(); }
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && body.classList.contains('presenting')) present(false); });
  let rest; function wake() { const b = one('.bar-present'); b.classList.add('awake'); clearTimeout(rest); rest = setTimeout(() => b.classList.remove('awake'), 2500); } addEventListener('pointermove', wake);
  function press(k) { if (k === 'ArrowRight' || k === 'PageDown') on(1); else if (k === 'ArrowLeft' || k === 'PageUp') on(-1); else if (k === 'Escape') present(false); else return false; return true; }
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input,textarea,select,video')) return; if (body.classList.contains('presenting') ? press(e.key) : e.key === 'p' && (present(true), true)) e.preventDefault(); });
  const wish = D.langs.indexOf(store.get('lang')); now = from(); open(now); if (wish > 0) speak(wish); say();
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
