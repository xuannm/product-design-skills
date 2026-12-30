# xnm-data-visualization-design

> Design charts, dashboards, data tables and grids. Charts: the form from the question, axes, scales, colour, labels, accessible alternative. Tables people work in: columns, sorting, filters, pages or lazy loading, selection, bulk actions, editing, export, small screens. Use for numbers that people decide by, admin lists and large tables. Not for choosing which metrics to track (use xnm-ux-metrics-heart) or for analysing the data (use xnm-ux-statistics).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Data Visualization Design

Use when people must read numbers and act. A chart answers one question; a dashboard answers the few questions someone asks every time they open it.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-data-visualization-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Which kind
A table that people search, filter, select in or edit, an admin list, a grid: read `references/data-tables.md` and work with that; the rest of this skill is for charts and dashboards. No chart where nobody asked for one.

## Inputs
- The audience, what they decide with this data, and how often they look.
- The questions to answer, in the audience's words.
- The data: fields, types (category, time, quantity), ranges, number of series and points, how fresh, how complete.
- The colour system and its data colours, if defined.

## Process
1. **Write the question** each view answers, and the answer in one sentence with the real data. If the sentence is enough, use a number or a sentence, not a chart.
2. **Choose the form from the question:**
   | Question | Form |
   |---|---|
   | What is the value now? | A large number with comparison and trend |
   | How do categories compare? | Bar chart, sorted; horizontal when labels are long |
   | How did it change over time? | Line chart; bars for few periods or totals |
   | What is the share of a whole? | Stacked bar or a single bar of 100 %; pie only for two or three parts |
   | How are two quantities related? | Scatter plot |
   | How is one quantity distributed? | Histogram or box plot |
   | Exact values, many attributes | Table |
   | Where? | Map, only when location is the point |
   Avoid 3D, dual axes with different scales, and gauges that spend space on one number.
3. **Set axes and scales honestly.** Bars start at zero. Lines may start elsewhere when the change matters more than the size, with the axis clearly labelled. Time runs left to right at even intervals. Same measure, same scale across small charts that are compared.
4. **Reduce to the data.** Remove borders, heavy gridlines, backgrounds, redundant legends. Label series directly at the line or bar where possible. Round numbers to what the decision needs; state units once.
5. **Use colour to mean something.**
   | Data | Palette |
   |---|---|
   | Categories | Distinct hues, about eight at most; group the rest as "Other" |
   | Ordered amounts | One hue, light to dark |
   | Above and below a midpoint | Two hues diverging from a neutral |
   | One thing to notice | Grey for all, one colour for the focus |
   Keep one colour per category across the whole product. Never rely on colour alone: add direct labels, shapes or patterns, and check with simulated colour vision deficiency.
6. **Write the text.** A title that states the finding or the question; axis labels with units; the time range, source and last update; a note for anything missing or estimated.
7. **Design the states:** no data, loading, partial data, a single point, extreme outliers, very long labels, negative values.
8. **Design the interaction** only where it helps: hover or tap for exact values, filter and time range, drill-down to detail. Everything shown on hover is also reachable by keyboard and touch.
9. **Compose the dashboard.** The most important number first; related charts grouped; consistent time range and filters across the page; no more than fits one question set, with the rest a level down.
10. **Provide the accessible alternative:** a text summary of the main finding, a data table or download, sufficient contrast (3:1) for the marks needed to read the chart, and keyboard access to data points when the chart is interactive.
11. **Design the tables** that sit beside charts: text left-aligned, numbers right-aligned with tabular figures and the same decimals, headers aligned with their columns, a fixed header, sort shown on the column, and row height by density.

## Rules
| Code | Rule |
|---|---|
| DVZ-01 | Each view has a stated question, and the chart form matches it |
| DVZ-02 | Bar charts start at zero; any truncated axis is labelled as such |
| DVZ-03 | Charts that are compared share scales |
| DVZ-04 | Every chart has a title, axis labels with units, time range and source or update time |
| DVZ-05 | No meaning is carried by colour alone; series are labelled directly where possible |
| DVZ-06 | A category keeps its colour everywhere in the product |
| DVZ-07 | Each chart has a text summary and access to the underlying values |
| DVZ-08 | Marks needed to read the chart meet 3:1 contrast |
| DVZ-09 | Missing, partial and estimated data are shown as such, never drawn as zero |
| DVZ-10 | Values shown on hover are reachable by keyboard and touch |
| DVZ-12 | Order, filter, search, totals and "select all" cover all records, or say that they cover only the loaded ones |
| DVZ-13 | Total, jump to a page, action on many and export are shown only if the service offers them; else they are questions |
| DVZ-11 | In tables, numbers are right-aligned with tabular figures and consistent decimals |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Purpose | "Sales chart" | "Are we on track for the quarter?" |
| Form | Pie with eleven slices | Sorted horizontal bars; the smallest five grouped as "Other" |
| Axis | Bars starting at 95 to make 2 % look like a leap | Bars from zero; or a line with the axis range stated |
| Clutter | Legend, gridlines, border, shadow, value on every point | Direct labels, light gridlines, values on demand |
| Colour | Rainbow for ordered amounts | One hue from light to dark |
| Title | "Chart 3" | "Refunds fell 18 % after the new returns page (Jan to Mar)" |
| Gaps | Missing days drawn as zero | A gap in the line and a note "No data 12 to 14 Feb" |
| Access | Image of a chart | Summary sentence, table view, keyboard access to points |

## Output
```
# Data visualization – <view or dashboard> – <date>
## Audience, decision, frequency of use
## Questions and the one-sentence answers
## Per view: question · form and reason · fields · axes and scales · colour · title and labels · interaction · states
## Dashboard layout and shared filters
## Tables: columns, alignment, sorting, density
## Accessible alternative per chart
## Open questions about the data (freshness, gaps, definitions)
```

---

## File: `references/data-tables.md`

# Tables that people work with

For lists, admin tables, editable grids, monitoring tables. Charts: the skill itself. A request for a table is not a request for a chart.

**Contents:** First · Ask the service before promising · Decide · Selecting and acting on many · Levels, height, comparing · Changing in the table · Values · Small screens · Without mouse and eyes · Taking it out · Hand over

## First
What do people do in it: **find, compare, watch, change, decide on many**? One or two carry the design; the rest gives way. Then: how many rows and columns really, how they grow, who sees what, which device, what the service can do.

| Kind | Fits |
|---|---|
| simple table | few rows, read |
| comparison | things in columns, properties in rows |
| work table | find, filter, open, act on several |
| grid with cells | many entries one after the other, by keyboard |
| tree | real levels, opened one at a time |
| monitoring | few columns, change is visible, order does not jump |
| list or cards | small screen, or each thing is read alone |

A grid that behaves like a spreadsheet costs much, for everybody. Only where people type in many cells.

## Ask the service before promising
| Wish | Needs |
|---|---|
| "1 to 50 of 12,480", last page | a total |
| jump to page 90 | access by position; a cursor cannot |
| sort by any column | sorting on the server; sorting only what is loaded gives wrong answers |
| search across all | search on the server |
| select all 12,480 | an action that takes the filter, not a list of IDs |
| export all | a job for it, with a limit and a file that expires |
| edit in the cell | saving one field, and a sign of the version |

**In the browser** only when all rows are there. If a part is there, everything (order, filter, search, sums, "select all") goes to the server, or says "in the loaded rows". Not known: a question, and a design that holds in both cases.

## Decide
| Part | Decide |
|---|---|
| **Columns** | the first says which thing it is, and stays when scrolling sideways; order by use; text left, numbers right with equal decimals, unit in the heading; what may be hidden, moved, made wider, and whether it is kept for the person; long headings wrap |
| **Sort** | order at the beginning, with a reason; one column, more only if needed; a second key so that equal rows do not jump; empty ones at the end in both directions; how to get back |
| **Filter** | the two or three used daily are visible, the rest behind one button; what is on is seen as removable words; clear all; how conditions combine; kept in the address or a saved view; result counted if a count exists |
| **Search** | which columns; while typing or on Enter; the last question counts; nothing found: what was searched and filtered |
| **Reach more** | `loading.md` of `xnm-states-and-feedback-design` |
| **Rows** | what a click does, and that it differs from selecting; actions: one or two visible, the rest in a menu |
| **Density** | one that fits; a choice only if people work for hours in it |
| **Sums** | of what: page, filter or all; not over several currencies |

## Selecting and acting on many
- Box in the heading: selects **this page**, says so, and offers "All 312 that match the filter" as a second step if the service can. Partly selected has a look of its own.
- Always seen: how many, also on other pages; a way to clear.
- Changing the filter: selected things that are no longer visible are either dropped or counted ("12, 4 of them not shown"). Never acted on unseen.
- Not every one may be touched: say it **before** ("9 of 12 can be approved"), with the reason.
- Heavy action: the number and the consequence in the question. Then: running, stoppable or not, what happens on leaving.
- Result: "9 approved, 3 not", the three stay selected with their reason, repeat only those for which it makes sense.

**Who gets it?** Say which set is meant, in words and with the number: the ones seen · this page · all that match the filter · all of them that may be touched. "All" without a noun is a trap.

| Meanwhile | Then |
|---|---|
| another page | selection stays, number shows it |
| new ones match | not added in silence; "all that match" means those at the moment of pressing, or say otherwise |
| one is gone or no longer allowed | falls out, said in the result with its reason; already done by somebody else counts as done |
| the service takes at most n | say it before; ask for an action by filter, never cut in silence |

**Where does an action belong?** At the row: this thing, often. Above the table: the list itself (new, export, columns). In the bar that comes with a selection: only what makes sense for several. The same action in two places has the same name and result.

## Levels, height, comparing
- **Belongs together:** few facts more: open in the row · work on one while the list stays: list and detail side by side · real levels of one kind: tree, with what a parent adds up and whether choosing it chooses the children · other things: link with number.
- **Height:** one line where columns are compared; wrapping where the text decides. Not both by chance.
- **Lines, stripes, space:** the quietest that keeps the eye in the row; stripes can be confused with "selected". Try with real data.
- **Held while scrolling:** the heading when it is longer than the window, the name of the thing when wider. Each held part takes room from the rest: on small windows one of them.
- **Comparing two or three:** choose them, put them side by side, show what differs.
- **Own views:** order, columns, filter under a name; for me or for all, who may change it, back to the standard.
- **New from the table, after editing, after deleting:** `after-the-action.md` in the references of `xnm-interaction-flow-design`.

## Changing in the table
| Decide | |
|---|---|
| cell, row or page beside it | short single values in the cell; what belongs together, together |
| when it is saved | at once with a sign at the place, or together with Save and Discard. Never both |
| keys | Enter keeps, Escape brings the old value back, Tab goes on |
| wrong value | stays, with its message, does not lock the table |
| somebody else changed it | show both, let them choose; nothing is overwritten in silence |
| row was deleted, right taken away meanwhile | say it, let the entry be copied |
| order while editing | the row does not jump away; "order has changed" to press |
| leaving with changes | ask, or keep them |

## Values
Zero, empty, not known, not allowed: `data-and-recovery.md` of `xnm-states-and-feedback-design`. Long text: cut only where the start tells them apart, and reachable without hover; numbers are never cut. Names of files are cut in the middle. Negative by sign, not by colour alone. Currency at the value when there are several. A related thing that is gone keeps its row.

## Small screens
In this order: fewer columns by importance · second line in the same row · details opened in place · list with the three facts that decide · sideways scrolling with the first column held, when columns are compared. Cards make comparing hard. Whatever is left out stays reachable, and filter, selection and actions exist there too, or it is said that they do not.

## Without mouse and eyes
- A **table** (headings bound to their cells) for reading and acting with ordinary buttons and links. The **grid** pattern with arrow keys only when cells are worked in; then Tab enters and leaves it once.
- Order is told in the heading (`aria-sort`) and announced when changed. So are results of filter and search, selection, "loading", "24 more".
- Boxes are named by their row. The focus goes to the next row when one disappears.
- Virtualised: total and position are told (`aria-rowcount`, `aria-rowindex`), the row with focus stays; offer pages or an export as another way.

## Taking it out
What goes into the file is written on the button: this page, 12 selected, 312 filtered, all that you may see. Columns and format. Large ones become a job: go on working, ready where, until when; failed, stopped, expired. Rights hold in the file too.

## Hand over
For a simple table a few lines. For a work table:

| Part | Behaviour | Loading | Nothing | Failed | In part | Not allowed | Keyboard, spoken | Needs from the service |
|---|---|---|---|---|---|---|---|---|

with rows for: table, sort, filter, search, reaching more, selection, action on many, editing, export, small screen. Cells that do not apply are crossed out; what nobody knows is a question with an owner.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
