---
name: xnm-data-visualization-design
description: "Design charts, dashboards, data tables and grids. Charts: the form from the question, axes, scales, colour, labels, accessible alternative. Tables people work in: columns, sorting, filters, pages or lazy loading, selection, bulk actions, editing, export, small screens. Use for numbers that people decide by, admin lists and large tables. Not for choosing which metrics to track (use xnm-ux-metrics-heart) or for analysing the data (use xnm-ux-statistics)."
user-invocable: false
---

# Data Visualization Design

Use when people must read numbers and act. A chart answers one question; a dashboard answers the few questions someone asks every time they open it.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-data-visualization-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
