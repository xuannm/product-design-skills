# xnm-data-visualization-design

> Design charts, dashboards, data tables and grids. Charts: the form from the question, axes, scales, colour, labels, accessible alternative. Dashboards: kind, rank of key figures, arrangement, fair comparisons, filters. Tables people work in: columns, sorting, filters, pages, selection, bulk actions, editing, small screens. Use for numbers that people decide by, admin lists and large tables. Not for whether a screen should be a table at all (xnm-art-direction), choosing which metrics to track (xnm-ux-metrics-heart) or for analysing the data (xnm-ux-statistics).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Data Visualization Design

Use when people must read numbers and act. A chart answers one question; a dashboard answers the few questions someone asks every time they open it.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-data-visualization-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Which kind
A table that people search, filter, select in or edit, an admin list, a grid: read `references/data-tables.md` and work with that. A page of several figures that people come back to, new or to be judged: read `references/dashboards.md` first; the steps below then serve its single charts. One chart needs neither. If step 2 does not settle the form, the figures are rates, averages, samples, estimates or a forecast, somebody grouped or smoothed them, or a chart is to be judged: open `references/choosing-and-judging.md`. No chart where nobody asked for one.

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
   Exact values: position and length before angle, area and colour. A pattern among many: colour may win. Avoid 3D, dual axes and gauges.
3. **Set axes and scales honestly.** Bars start at zero. Lines may start elsewhere, but that enlarges a change too: fit the range to the change that matters and label it; a break sign does not repair it. Time runs at even intervals. Same measure, same scale across small charts that are compared.
4. **Reduce to the data.** Remove borders, heavy gridlines, backgrounds. Label series directly, not in a legend, where possible. Round to what the decision needs; units once.
5. **Use colour to mean something.**
   | Data | Palette |
   |---|---|
   | Categories | Distinct hues, about eight at most; group the rest as "Other" |
   | Ordered amounts | One hue, light to dark |
   | Above and below a midpoint | Two hues diverging from a neutral |
   | One thing to notice | Grey for all, one colour for the focus |
   Keep one colour per category across the whole product. Never rely on colour alone: add direct labels, shapes or patterns, and check with simulated colour vision deficiency.
6. **Write the text.** A title that states the finding or the question; axis labels with units; time range, source and last update; a note for anything missing or estimated.
7. **Design the states:** no data, loading, partial data, a single point, extreme outliers, very long labels, negative values.
8. **Design the interaction** only where it helps: hover or tap for exact values, filter and time range, drill-down to detail. Everything shown on hover is reachable by keyboard and touch.
9. **Several views on one page:** `references/dashboards.md`.
10. **Provide the accessible alternative:** a text summary of the main finding, a data table or download, sufficient contrast (3:1) for the marks needed to read the chart, and keyboard access to data points when the chart is interactive.
11. **Design the tables** that sit beside charts: text left, DVZ-11, headers aligned with their columns and fixed, sort shown on the column.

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

## File: `references/choosing-and-judging.md`

# Choosing and judging a chart

Rules for the cases the table in the skill does not settle: which form, does it mislead, is it good. An ordinary bar or line chart needs only rules 4 to 7.

**When two rules pull apart,** the earlier line wins: 1 true and readable by everybody · 2 answers the question · 3 as exact as the decision needs · 4 easy to read · 5 looks good or is remembered.

## Rules
| Code | When | Do | Unless | Check |
|---|---|---|---|---|
| DVZ-21 | the main value needs a form | carry it by the highest that is free: position on one scale, length, angle, area, strength of colour. Kinds: place, then hue, then shape | the reader needs the pattern among many values (matrix, map: colour may win) or the parts of one whole (stack, small pie, labelled) | say which: exact value or pattern |
| DVZ-22 | size stands for a value | put the value into the area; the radius follows its square root | – | twice the value, twice the area |
| DVZ-23 | a rate, an average or a small group is shown | name the base and the number of cases; few cases: show each as a dot | – | can a reader tell 4 of 5 from 400 of 500? |
| DVZ-24 | groups are joined, classes or a period chosen, values smoothed | make the choice another reasonable way: by group, other class width, one period earlier | – | the conclusion turns: show both, or say it at the chart |
| DVZ-25 | the axis does not start at zero | dots or a line, not bars; fit the range to the change that matters and state it | – | a sign for the break does not repair it: read the size of the change off the picture, compare with the figures |
| DVZ-26 | uncertainty could change the decision | a dot with an interval, a forecast with a band, and say what the band is | lay readers: counts, "3 of 10". No interval known: say so, draw none | averages with intervals are not bars |
| DVZ-27 | lines or kinds are too many to follow | one in question: colour it, the rest grey. Whole courses compared: small charts, same scale | few lines compared at the same moment stay together | each can be named without going back to a key |
| DVZ-28 | a rare, dense or interactive form is tempting | first two simple charts | they cannot answer it, and readers return often or get one line on how to read it | the finding and any warning are visible without hover or click |
| DVZ-29 | two things move together | say "together with" | a study shows the cause | no "because" in title, arrow or note |

Calculation behind these: `xnm-ux-statistics`. Periods, targets and totals: parts 6 and 7 of `dashboards.md`.

## More questions, more forms
| Question | Form | Not when |
|---|---|---|
| What changed between two moments? | two joined dots per item, or slopes | only the change counts: sorted bars of the difference |
| How far from the target? | bar with a mark; many units: difference from zero, sorted | target and value differ in period or selection |
| Who rose or fell in rank? | lines of rank, one or two in colour | distances matter: rank hides them |
| How did the mix change? | 100 % columns, the part in question on the baseline; many periods: a line per share | the total changed too: show it beside |
| What made up the change? | waterfall | the parts do not add up |

## Judge it
Go down the order of priority; a fault high up is not made good further down, and there is no total score. For line 2, somebody who does not know the chart says in one sentence what it shows, without the title: it should be the intended sentence. Nobody there: say that the reading is your own. A finding names the place, what a reader would wrongly believe, and the repair. Good as it is: say so.

## Sources
The findings behind the rules; the rest is judgement from practice.
- DVZ-21: Cleveland and McGill 1984, repeated by Heer and Bostock 2010, https://homes.cs.washington.edu/~jheer/files/2010-MTurk-CHI.pdf; kinds and amounts, Munzner, https://cs.ubc.ca/~tmm/talks/vad/VAD-marks.pdf; the exception, partly the authors' judgement, Bertini and others 2020, https://arxiv.org/abs/2008.11310
- DVZ-25: Correll and others 2020, lines enlarge a change as bars do, https://arxiv.org/abs/1907.02035
- DVZ-26: Correll and Gleicher 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC6214189; counts, Franconeri and others 2021, https://www.psychologicalscience.org/publications/visual-data-communication.html
- DVZ-27: Javed and others 2010, https://cs.au.dk/~elm/pdf/multilinevis.pdf
- Showing it to somebody else: makers overrate what others see, Xiong and others 2020, https://visualcognition.psych.northwestern.edu/publications/XiongCurse2020.pdf

---

## File: `references/dashboards.md`

# Dashboards

For a page of several figures that people come back to. A single chart: the skill itself. A list they work in: `data-tables.md`. Designing: go down the page. Judging one that exists: the same order, because a fault in an early part often causes the later ones.

**Contents:** 1 Is it one, and which kind · 2 Questions before figures · 3 Rank of the figures · 4 Arrangement · 5 Density · 6 What a figure is compared with · 7 Can it be trusted · 8 Filter, select, go deeper, renew · 9 Try it on five days · Rules · Sources

## 1. Is it one, and which kind
Not one: a single question (a figure or a sentence), something that must not be missed (a message, `xnm-notification-design`), one look at a finished matter (a report).

The kind follows from **what happens after the look**, not from the reader's title or the name in the brief.

| Kind | After the look | Leads | Time shown | Usually wrong |
|---|---|---|---|---|
| **Steering** (executive) | a decision in days or weeks, or a question to somebody | where we stand against what was agreed, and what departs from it | closed periods, the way to the goal | live figures, twenty tiles, no target |
| **Analysis** | the next question | the difference to be explained, with ways to split it | long, freely chosen | a fixed answer, no way to the records |
| **Operation** | work on a certain case, now or today | what waits, whose it is, how late | today, the shift | averages without the cases behind them |
| **Monitoring** | nothing, mostly; on an exception, at once | the exception; else one calm sign that all is well **and that the data is arriving** | now, with enough past to see a turn | every value equally loud; green while the feed is dead |
| **Telling others** (public, customers) | understanding, trust | the finding in words | what the finding needs | experts' terms, filters nobody asked for |

Watched beside other work, or decided on in minutes: what people must know, what may be loud, too many alarms: `demanding-work.md` in the references of `xnm-cognitive-walkthrough-goms`.

Two kinds in one brief are normal. One leads; the other becomes a page or level of its own on the same definitions. No average of both: "When pulls contradict" in `choosing-direction.md` of `xnm-art-direction`.

## 2. Questions before figures
One line for each question, in the reader's words, before any drawing:

`question → what is done with each answer → by whom, how often → figure and comparison → how deep`

- No different act for a different answer: the figure goes, or down a level.
- A question without data stays on the list as a gap. No nearby figure takes its place in silence.
- **Group by the way people ask,** and choose one order: from "is it all right" to "where", "why", "what now" · along the process · by place or unit · by who is responsible. Not by source system, department that delivers, or form of chart.
- **Levels:** the page answers; the next level explains; the last shows the records. Each says what it leaves to the next.

Four things pay for each other: room, summary, pages, interaction. Less of one costs more of another; say which one pays here.

## 3. Rank of the figures
Which measures are right, and their definitions: `xnm-ux-metrics-heart` and its `metric-record.md`. Here each one gets a **role**:

| Role | Says | Place |
|---|---|---|
| Result | did we get what this is for | leads |
| Driver | what moves the result | beside or under it, tied to it visibly |
| Guard | what must not get worse meanwhile | near the result, loud only when broken |
| Context | how many, how large, mix | small, at the figure it explains |

- Tie of driver and result: **reckoned** (parts add up or multiply to it) or **assumed** (we think it helps). Only the first may be drawn as a sum or a tree; the second is labelled.
- One result leads where there is one. Several duties of equal weight stay equal; in monitoring the exception leads. Do not crown a figure to have a large one.
- How many: as many as must be seen together to decide, counted; no number from memory.
- **One figure is complete with** a name people use, value and unit, period, one comparison, whether that is good. What all share (period, currency) stands once on the page. Second comparison, definition and history: one step away.
- "Good" needs a direction: up, down, within a range, or none. None: no colour of judgement.

## 4. Arrangement
Ask **what must be read together**, then give it one shape. General composition: `composition.md` of `xnm-visual-hierarchy-design`.

| Read together | Shape |
|---|---|
| one result and why it moved | the result over its parts, same scale, sorted by share in the change |
| many units on the same measures | one table: unit per row, measure per column, small trend in the cell |
| several measures at one moment | charts under each other on one time axis |
| one measure for many units | small charts with the same scale, in a meaningful order |
| steps of a process | steps in order, loss between them |
| exceptions among many | list by urgency; the healthy ones as a count |
| neighbourhood in space | map or plan; without a question about place, a sorted list |
| a few independent figures of equal rank | equal tiles. Here they are right |

**Not by habit.** A row of tiles, a large chart, a table below; or a giant figure over ever different charts: each is an answer to some question, neither is a starting point. Test: exchange the labels for those of another trade. If the page still fits, it was not made for this one. State in one sentence which question gave it its shape. Variety of forms is no aim; the same kind of question gets the same form.

People tend to begin with large figures, titles and the upper left, then go different ways. So place, size and meaning point to the same first thing, and nothing depends on one order of reading. On a page seen daily everything keeps its place; only a list sorted by urgency may move, by a rule that is shown.

## 5. Density
How much must be seen at once, for whom: parts 2 and 3 of `choosing-direction.md`. Practised people who compare gain from a full page; a rare visitor gets few figures and more words.

Too full, take away in this order: decimals · repeated units, periods, legends · frames and icons · the same value shown twice · figures without an act · then a level of its own. **Never first:** the comparison, the time of the data, a warning.
- **Wall:** read from the real distance, no hover, no scrolling, nothing that needs a hand.
- **Small screen:** the leading answer and the exceptions, then question by question. What is compared stays together.

## 6. What a figure is compared with
A figure alone says little; a wrong comparison says something false.

| Against | Fair only if |
|---|---|
| **period before** | same length, same weekdays, same part elapsed |
| **same period last year** | season matters; moved holidays and one-off events are named |
| **target** | it is the target for this date and this selection. Early in the period: the pace needed by now, not the final sum |
| **baseline** (before a change) | fixed before the change, with its dates; not moved later |
| **benchmark** | same definition, like population; source and year stand there |
| **other units** | a rate where sizes differ, with the count beside it |
| **usual range** | enough history; the way it was reckoned is stated |
| **forecast** | looks different from what was measured, with its range |

- **Period not finished:** compare the same part elapsed ("1 to 12 March against 1 to 12 February"), or draw it open and named "so far", or leave it out. Never a full period beside a part.
- **Data that arrives late:** finished days may still change. Say until when.
- **Change:** per cent of a small, zero or negative base misleads: give the plain difference. From 4 % to 5 % is one percentage point, and 25 %.
- **Noise:** two points are no trend. A light that flips at the limit is judged against the usual range or over several periods; whether a difference is real: `xnm-ux-statistics`.
- **Limits and colours:** who set the limit, for what, since when. No limit agreed: show the value without judgement and ask.
- **Something strange:** a real event, a fault in the data, or a changed definition? Mark it with what is known. An outlier is not removed in silence; a new definition breaks the line.

## 7. Can it be trusted
- **Reckon it again** from the data given: parts make the total, the steps of a waterfall end at the closing value, a step of a funnel is not larger than the one before (or the reason stands there), shares make 100 or "rounded".
- **Adding up:** averages and rates are reckoned anew from their sums, never averaged; different people counted per day do not add up to the month; currencies need a rate and its date.
- **One name, one number.** The same measure on two pages agrees, or has two names.
- **Incomplete parts reach the total:** "6 of 8 branches reported", not a smaller total. Zero, empty, unknown, hidden, late: "Values" in `data-and-recovery.md` of `xnm-states-and-feedback-design`.
- **One step away from each figure:** how it is counted, source, owner, time of the data, day limit and time zone.
- **Small groups** can give away a person: hold back or join them, also after filtering.
- **No data yet:** invented figures say so on the page, and still add up.

## 8. Filter, select, go deeper, renew
| Part | Decide |
|---|---|
| **Reach of a filter** | page, group or one view; it stands where it reaches. A view that does not follow says so |
| **What follows it** | the comparison and the total too. No target for this selection: none is shown, not that of the whole |
| **Beginning** | a stated default that answers the first question; what is on is visible; back to the default; kept in the address |
| **Selecting in a chart** | *highlight* when the share in the whole matters, *filter* when only the selected part does, *nothing* where the link means nothing. One meaning on the whole page; what is selected is seen and cleared the same way |
| **Going deeper** | takes period and filter along; the sum there equals the figure pressed; ends at records one can act on, or says who can; the way back keeps the place |
| **Own arrangement** | only where people work here for long; the shared standard stays reachable |

Look and use of filters: `data-tables.md`. Not every view needs all of this: monitoring wants little, analysis most.

**Renewing:** as often as the data changes and somebody can react, no faster. How it behaves while people read or work: `loading.md` of `xnm-states-and-feedback-design`. On a dashboard also:
- All views show one moment, or each its own time.
- One view fails: it says so, the others stay, a total that needs it is marked.
- The feed stops: the state is **unknown**, never the last green.
- Nobody looks all the time: what must not be missed is also sent.

## 9. Try it on five days
With real data, or with invented data that says so: **an ordinary day** (is it calm?) · **the bad day** (what is seen first, what does one do?) · **the first day of a period** (almost empty, comparisons absurd?) · **the day a source is missing** · **the narrowest filter** (one unit, no target, three records). For each: the answer to the first question, in one sentence, read off the picture. A sentence that is missing or false names what to repair.

## Rules
| Code | Rule |
|---|---|
| DVZ-14 | The kind is stated from what happens after the look; a second kind has a page or level of its own |
| DVZ-15 | Each figure belongs to a question with an act and has a role; assumed ties are not drawn as sums |
| DVZ-16 | The arrangement is derived from what is read together, and one sentence says so |
| DVZ-17 | Each comparison is like with like: same length, part elapsed, selection and definition |
| DVZ-18 | Totals, parts and shares were reckoned again and agree, or the difference is explained |
| DVZ-19 | The reach of each filter is visible; comparison, target and total follow it or say that they do not |
| DVZ-20 | Late, partial or stopped data is seen at the figure and in every total that needs it |

## Sources
What was found, not what must be; everything without a source here is judgement from practice.
- Purposes, benchmarks and the wish to know where data comes from: Sarikaya and others 2019, a study of dashboards in use, https://tableau.com/research/publications/what-do-we-talk-about-when-we-talk-about-dashboards
- Room, summary, pages and interaction pay for each other: Bach and others 2022, 144 dashboards, descriptive, https://arxiv.org/abs/2205.00757
- Operational and analytical, length and position before colour and angle: Nielsen Norman Group, https://www.nngroup.com/articles/dashboards-preattentive/
- Order of reading: Tableau Research 2026, 16 readers, no two alike, https://www.tableau.com/blog/research-how-do-people-read-dashboards
- Two points and red-green lights mislead: NHS England, Making Data Count, https://www.england.nhs.uk/wp-content/uploads/2019/12/making-data-count-strengthening-your-decisions.pdf
- Unfinished periods: https://www.storytellingwithdata.com/blog/how-to-represent-partial-data
- Renewing no faster than the data: Grafana, https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/best-practices/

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
