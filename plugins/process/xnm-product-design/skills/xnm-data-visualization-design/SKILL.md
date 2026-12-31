---
name: xnm-data-visualization-design
description: "Design charts, dashboards, data tables and grids. Charts: the form from the question, axes, scales, colour, labels, accessible alternative. Dashboards: kind, rank of key figures, arrangement, fair comparisons, filters. Tables people work in: columns, sorting, filters, pages or lazy loading, selection, bulk actions, editing, export, small screens. Use for numbers that people decide by, admin lists and large tables. Not for choosing which metrics to track (xnm-ux-metrics-heart) or for analysing the data (xnm-ux-statistics)."
user-invocable: false
---

# Data Visualization Design

Use when people must read numbers and act. A chart answers one question; a dashboard answers the few questions someone asks every time they open it.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-data-visualization-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Which kind
A table that people search, filter, select in or edit, an admin list, a grid: read `references/data-tables.md` and work with that. A page of several figures that people come back to, new or to be judged: read `references/dashboards.md` first; the steps below then serve its single charts. One chart needs neither. No chart where nobody asked for one.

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
9. **Several views on one page:** `references/dashboards.md`: kind, rank of the figures, arrangement, comparisons, filters.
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
## Dashboard: kind · questions and acts · role of each figure · arrangement and its reason · comparisons · reach of filters · the five days
## Tables: columns, alignment, sorting, density
## Accessible alternative per chart
## Open questions about the data (freshness, gaps, definitions)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
