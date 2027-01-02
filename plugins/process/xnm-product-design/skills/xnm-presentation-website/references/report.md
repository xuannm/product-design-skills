# A report as a website

For whatever people read by themselves and decide on: a review, an audit, results of a study, a comparison, an analysis, a plan, the state of a project. It looks like a website: logo at the top left, title, **language switch at the top right** (the language of the document, English unless the project is set up in another; then a second one the readers use) and light or dark beside it, as icons, **menu on the left**, one section at a time, top bar and footer that stay in place and carry a light tone of their own. The footer names author, version, created and changed. One file, nothing from the network.

```
python scripts/report_site.py kinds                                         the kinds and their order
python scripts/report_site.py start my-report --kind audit --lang vi,en     the empty order; what is to be written says TODO
python scripts/report_site.py check my-report/report.json
python scripts/report_site.py build my-report/report.json --one-file report.html
```
**No place to run Python** (many assistants in a chat): copy `report-example.html` where it lies beside this page, a finished invented report with style and script in it. Keep the head, the bars, the style and the script; replace the sections inside `<main>`, the links in the menu, the names and the footer; count the figures by hand and say so. Not there: take the text of `CSS` and `JS` out of `scripts/report_site.py`. The result is the same page, whichever assistant made it. No file can be handed over at all: the same order in the reply.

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
| `languages`, `labels` | Codes, the language of the document first: `["en", "vi"]`; words of the frame for each: `{"vi": {"author": "..."}}`. `check` lists what is missing |
| `company`, `department`, `author`, `version`, `released`, `classification` | Stand in the footer, in one short line: company and department, author, version with the day it was released, and how it may be passed on (`Confidential` unless said otherwise). Ask once for what is missing; never invent a name |
| `device` | What the screens run on: `phone`, `tablet`, `laptop`, `monitor`, `browser`, `display` (built in, a vehicle or a kiosk). Draws the device around every picture, a bar with the time above a phone's picture in the colour of the picture (none where the picture is a whole screen already), and covers nothing of it; a single picture can say another one, or `""`. Leave it out when the picture already shows a device or is no screen |
| `watermark` | `false` leaves out the small pale `xnm` in the corner at the bottom. Say so to a user who sends the page to customers or has rules for its own look |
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
| `table`, `text`, `note` | `head`, `rows`, for the appendix, with stripes, sorting and a search from nine rows on; `filter`: numbers of the columns to choose by, from 0; `levels`: `{"S1": "major"}` colours a word; a `note` takes a `title`, and `"tone": "danger"` for what cannot wait; paragraphs |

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
