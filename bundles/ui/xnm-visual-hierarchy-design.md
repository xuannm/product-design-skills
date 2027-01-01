# xnm-visual-hierarchy-design

> Compose a screen so that the eye goes where it should: rank the content, then use size, weight, contrast, space, position and grouping to show that rank. Use when designing or restructuring a screen that feels flat or cluttered. Not for a review with findings (xnm-visual-design-review) or deciding what the product should look like at all (xnm-art-direction).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Visual Hierarchy Design

Use when a screen has the right content and the wrong emphasis. Hierarchy is deciding what matters most here, and then making the screen say so before anyone reads a word.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-visual-hierarchy-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Inputs
- The screen, its purpose, and the user's main question or task on arriving.
- The content and actions it must hold.
- The layout, type and colour systems in force, if they exist.

## Process
One element or one complaint: name the cause, change that, say what stays; `references/composition.md` has the table "It feels wrong". For a whole screen or page, or one that looks like every other, read all of it first. Heavy, dirty or noisy, cards and shadows everywhere, or the material still open: `references/surfaces.md`. A record, long form or workplace: `references/dense-screens.md`. Several windows, widths between them, or another amount or situation: `references/adapting.md`. An agreed art direction is kept; without one and with a new product, `xnm-art-direction` comes before.

1. **Write the screen's job** in one sentence, and the one thing a user should see first.
2. **Rank the content** in three levels, no more: primary (one thing, or one group), secondary (what supports it), tertiary (everything that must be present but need not be noticed). Rank the actions too: one primary action, a few secondary, the rest in menus.
3. **Group before styling.** Put related items together and unrelated items apart, using space first, then alignment, then a shared background or a line only if space is not enough.
4. **Set emphasis with the fewest signals that work,** in this order of strength:
   | Tool | Raises emphasis by | Note |
   |---|---|---|
   | Position | Top and start of the reading direction; alone in space | People scan in an F or Z shape |
   | Size | Larger | Strong; use sparingly |
   | Weight | Bolder | Good for labels and values |
   | Contrast and colour | Darker against light, saturated against neutral | Lowering the rest often beats raising the one |
   | Space | More room around it | Signals importance and separates groups |
   | Depth | Raised, in front | For what is temporary or on top |
   One or two tools per level. De-emphasise secondary and tertiary content rather than making everything louder.
5. **Choose density on purpose.** More space and fewer items for occasional tasks and reading; tighter rows and more per screen for expert monitoring and comparison. Density is not clutter when grouping and alignment are strong.
6. **Run the checks:**
   | Check | How | Pass when |
   |---|---|---|
   | Squint | Blur the screen or step back | The primary element and the groups are still visible |
   | Greyscale | Remove colour | The ranking survives |
   | Five seconds | Show it briefly to someone | They can say what the screen is for and what to do |
   | Count | Count distinct sizes, weights, colours | Few, and each maps to a level |
   | Real content | Longest name, empty field, 200 rows | The hierarchy holds |
7. **Finish it.** Built here: part 3 of `visual-gate.md` of `xnm-visual-design-review` first. Enlarge the three places the eye meets first: `references/finish.md`; for a running page also its part on what the browser draws (selection, scrollbar, underline, native controls).
8. **Annotate the result:** which element is at which level and which tool expresses it, so that the reasoning can be reviewed and reused.

## Rules
| Code | Rule |
|---|---|
| VHI-01 | The screen has one stated job and one primary element or group |
| VHI-02 | There is exactly one primary action per view; destructive actions are never the most prominent by default |
| VHI-03 | Content is ranked in at most three levels and each level looks distinct |
| VHI-04 | Grouping is shown by space first; lines and boxes are added only when space is not enough |
| VHI-05 | Each level uses at most two emphasis tools |
| VHI-06 | The ranking survives the squint and greyscale checks |
| VHI-07 | Labels are quieter than the values they describe |
| VHI-08 | The hierarchy holds with real, long, missing and numerous content |
| VHI-09 | The arrangement follows from content and task, and one sentence says why it is this one and not the usual one |
| VHI-10 | Each window has a composition of its own with the same first thing; none is only the stretched, squeezed or stacked rest of another, also between the drawn widths |
| VHI-12 | Balance is judged by eye: a heavy side has its counterweight, and an empty half has a reason |
| VHI-13 | Distances come in few steps with clear jumps; a heading is nearer to its own text than to the text before |
| VHI-14 | On a long page or a run of screens the form changes where the job changes; at most one accent breaks the rule, and it says what the page is about |
| VHI-11 | What the eye meets first, second and third is read off a rendered picture, or is called not checked |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Ranking | Everything bold, three coloured buttons | One headline number, supporting details in grey, one primary button |
| Labels | "TOTAL:" in bold capitals, the amount in small grey | Small grey "Total", the amount large and dark |
| Grouping | Every item in its own bordered box | Space separates groups; one divider between two regions |
| Emphasis | Larger, bolder, red and boxed together | Larger only |
| Actions | "Delete" in solid red next to "Save" | "Save" primary, "Delete" quiet and apart |
| Density | Sparse dashboard that needs four scrolls to compare two numbers | Compact rows, aligned numbers, clear groups |

## Output
```
# Visual hierarchy – <screen> – <date>
## The screen's job and what must be seen first
## Ranking: primary · secondary · tertiary (content and actions)
## Groups and how each is separated
## Emphasis map: element · level · tools used
## Density choice and reason
## Checks: squint · greyscale · five seconds · count · real content
## Before and after notes
```

---

## File: `references/adapting.md`

# One composition, many shapes

For a screen that has to be good, not only whole, in more than one window; for the widths between phone and desktop; and for a screen whose amount or situation changes. What fits, reflows and stays reachable: `xnm-responsive-adaptive-design`. Columns and steps of distance: `xnm-layout-grid-design`. How letters follow the window: "Sizes that follow the window" in `type-in-use.md` of `xnm-typography-system`. What a picture and its crop have to keep: `xnm-art-direction`, its page on directing pictures.

**Contents:** 1 what must survive · 2 focal point and weight · 3 when to change the arrangement · 4 distances and density · 5 the widths between · 6 known on each device · 7 amount and situation · 8 look and criticise. For one complaint read its part and part 8.

## 1. Name what must survive
Before any second size, three lines about the one that is right:
- **Idea:** the relation the composition lives on, in one sentence. "The free slot lies right under the clash." "One large line, much air, the rest at its foot."
- **Stays:** what is seen first, the order of the parts, names, the main action, the edge things hang on, the signature.
- **May change:** columns, sizes, how many are shown, the form of a group, what waits behind a tap.

What is first changes only when the question of the person has changed: on the way it may be "when does it leave", at the desk "which one do I take". Then say so; that is another job, not another size.

## 2. Keep the relation, change the means
A focal point is a contrast, and each window has its own means for it. Carrying the pixels over loses the contrast; carrying the contrast over changes the pixels.

| In the wide window it leads by | Narrow, that is gone because | Take instead |
|---|---|---|
| size: 72 beside 16 | at 390 the word breaks; 36 beside 16 is half the jump | the first place alone, a ground of its own, a shorter line; quieter neighbours |
| empty room around it | room at the sides does not exist | room above and below, nothing else in the first view but the action |
| a place off the middle against a weight | there is no other side | a strong start and a short second line; rank and edge instead of balance |
| overlap, a picture that leaves the grid | it covers text | full width with one edge left open, or a cut the picture was made for |
| standing beside what it is compared with | they fall one under the other | see part 3, "beside" |

From narrow to wide it is the other way round: a stack is no composition. The wide window gets a second relation (beside, across, against) or stays narrow with a margin that is meant.

**Weight.** Look again at every shape of the page; balance does not travel. Large, dark, dense, strongly coloured and far from the middle weighs more. Narrow: weight runs from top to bottom, so ask whether it is heavy at the start and light at the end, or two heavy blocks stand on each other. Wide: left against right, and whether a heavy column pulls the page to one side. Lying (844 by 390): the height is the scarce thing; what led by height now leads from the side.

## 3. When to change the arrangement, not stretch it
Change where the **relation** breaks, mostly before anything overflows. Signs, whichever comes first:

| Sign | Then |
|---|---|
| **Beside** becomes under and people compare or act across it | keep both in one view: smaller, only the values that differ, or the one fixed while the other moves. Not possible: name what is lost |
| Text leaves 45 to 75 characters (35 on a phone) | another column, or a limit |
| A thing is wider than what it holds: field, button, card of three words | limit it; put its parts side by side |
| The last of a row stands alone; three and one, two and one | another count, or let the first be larger on purpose |
| The first thing is no longer the largest contrast | part 2 |
| A picture shows less than its subject, or more ceiling than room | another crop |
| More than about a third of the window is empty, and nobody meant it | a second relation, or a narrower page |

Costs, to be weighed and said:
- **Fewer things or smaller things?** To compare: smaller, down to the readable limit. To choose or act: fewer. To feel: one.
- **Same place or better place?** Used daily on several devices: same order and same words, also where another order would look better. Seen once: the better one.
- **One more arrangement** costs drawing, building and testing for good. Two and a middle carry most pages; a third needs a sign from the table.

**May stay as it is:** long reading (only its margin grows), a tool in a window that never changes, a table whose columns are the work: there scrolling sideways with the first column held is honest.

## 4. Distances do not shrink alike
| Distance | From wide to narrow |
|---|---|
| inside a pair, label and value | stays |
| inside a group | nearly stays |
| between groups | about two thirds |
| between parts, outer margin | a half to a third; still clearly more than between groups |

So the order of distances holds while the picture gets tighter. All by one factor: the groups fall apart when wide or stick together when narrow. In a stack there are more borders than before: some that were made by columns now need room, a line or a heading. Rhythm is written anew for the stack: three even columns become three equal parts, so join them, make them rows, or let one lead.

**Density** follows distance to the eye, pointer and task, not width alone. A wide window at a desk may show more at once; the same width across a room shows less, larger. A tablet in the hand is no small desktop: targets of the phone, room for two regions.

## 5. The widths between
Nobody draws them, many people have them: tablet upright, half a desktop window, a phone on its side, a folding device open. Either the phone is stretched there (fields of 700, one thin column of cards, huge pictures) or the desktop squeezed (four columns of three words).

- **Give the middle its own sentence:** which of its neighbours is it, and what does it do with the difference? Most often: one leading region and a narrow second one, or the phone's order in two columns with the first thing across both.
- **Look just below and just above each change,** and half-way between two. The worst picture is mostly just before a change; if it is bad, the change comes too late or a limit is missing.
- **At the change the page may jump, the person must not:** the same thing is first on both sides, and what was open stays open.
- **Very wide:** more margin, or one more region that has a job. Not longer lines, not larger everything, and related things not further apart.

## 6. Known on each device
Two or three things are the same everywhere, and are chosen so that they survive at 390: the edge, how names and numbers are set, the job of one colour, the form of a corner, how a picture is cut. A signature that needs the wide window gets a small form drawn for it, not a reduced one. Handling belongs to the device. Test: the phone and the wide picture side by side, logo covered. One product? And would the phone version be good if there were no other?

## 7. Another amount, another situation
Stretching is not enough when the work itself changes:

| There is | People | Form |
|---|---|---|
| nothing | begin | the first step at the place of the content: `how-states-look.md` of `xnm-states-and-feedback-design` |
| one | read it | the thing itself, open; no list of one, no filter |
| a few, all in one view | weigh them | side by side, each with what decides |
| many | look for one, compare | rows alike, an order that says something, search and filter |
| more than anybody goes through | ask | search, groups or exceptions first, the list after them |

The border comes from real content. It follows what this person usually has, not today's count: seven today and nine tomorrow look the same. Filtering down to one leaves the list a list, and a list for daily work is one from its first entry.

- **Something is urgent:** it takes the first place, or one kept for it; the rest keeps its order and gets quieter. Nothing moves away under a finger. When it is done, the usual screen is back.
- **New or practised:** the same places for both. New people get words and a next step beside things, which go later; practised ones shorter ways. Never chosen by a guess (`adaptive.md` of `xnm-interaction-flow-design`).
- **It stands still** where people work daily and find things by place, in the middle of a task, and where several talk about the same screen.

## 8. Look
All widths in one row, scaled to the **same height**, small, then in grey: 390, just below and above each change, one in the middle, 1440, and the widest that is used. Ask in this order and stop at the first no:
1. Is the same thing first in each?
2. Does the idea of part 1 still hold, by whatever means?
3. Is one of them only the rest of another: stretched, squeezed, stacked? That one is composed anew.
4. Does weight rest, or does one side or end pull?
5. Are near and far still told apart?
6. Do letters and pictures sit: breaks of the title, edge of large letters (`optical-setting.md` of `xnm-typography-system`), the subject in the crop?
7. One family?

A finding names the width, or from where to where: "from 700 to 900 the button is as wide as the page". The weakest width is corrected first, not the prettiest polished. Seen only at two widths: say "between them not looked at".

**Weak:** "Three cards on desktop, two on tablet, one on mobile." **Strong:** "The offer that fits leads. 1440: it is twice as wide, two others beside it. From 1000 down: across the page, the two others under it side by side. From 560: it is open, the others are one line each with price and difference, because on the phone people want to know what they would miss."

## Where this comes from
| Used for | Source | How far it goes |
|---|---|---|
| Fewer things against the same message; what gets lost, also "seen together" | Kim, Moritz, Hullman 2021, https://arxiv.org/abs/2104.07724 | Research: 378 pairs of large and small charts from news, described; carried over to pages by us |
| Do not carry the stack to the desk | Nielsen Norman Group, https://www.nngroup.com/articles/content-dispersion/ | 13 sessions, two pages; spreading also helped where content was hard or new |
| Faults between two drawn sizes | A. Shadeed, https://ishadeed.com/article/in-between/ | Practice, with examples |
| The detail stays when a pair of panes narrows; the main part about two thirds | Android, canonical layouts, https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts | Platform |
| Weight around a middle is felt as balance | Hübner, Fillinger 2016, https://pmc.ncbi.nlm.nih.gov/articles/PMC4786554 | Research: some 60 students, seven black shapes on white. That it fits screens is our assumption |

Grouping by nearness, likeness and a common edge is Gestalt psychology; that weight grows with size, strength and distance from the middle follows Arnheim, "Art and Visual Perception"; the idea before the form, and a grid that serves it, is the practice of editorial design. The shares in part 4, the 35 characters and the third in part 3, and the order in part 8 are our own judgement. The page rests on reading, not on a trial of its own.

---

## File: `references/composition.md`

# Composition

For a whole screen that is made new, one that looks like every other, or one that feels wrong and nobody can say why.

**Three questions.** What is seen first, one thing. What does the person do, and is it beside that thing. What can go.

## Which arrangement
Start from what the person does with the content. Several kinds on one page may each have their own form; one of them leads. Two rows fit and pull apart, or nobody knows how much has to be seen at once: `choosing-direction.md` in the references of `xnm-art-direction`.

| The person | Arrangement | Goes wrong when |
|---|---|---|
| does one thing now | statement and action on one ground, off the middle, the rest quiet below | the answer stands on another ground than the question |
| compares many alike | list or table, few columns, numbers at one edge | each row is a card |
| watches a state | one shape or number for "all is well", detail only where it is not | every value has the same tile |
| works on one of many | list and detail side by side, the detail wider | both halves shout |
| goes through time or steps | an axis true to scale, "now" marked | equal boxes for unequal spans |
| reads | one column, 45 to 75 characters, pictures may leave it | text runs over the whole window |
| decides on one thing to buy or join | the thing, large; reason, price and action in the same view | text left, product right, then five even sections |
| looks around | few large, many small, sizes by importance | a wall of equal tiles |

Symmetry is for one calm statement. Otherwise a heavy side needs a counterweight: one small dark thing holds a large light one.

## It feels wrong: why, and the smallest correction
| Seen | Mostly because | Do first |
|---|---|---|
| Flat, nothing leads | three or more things share the largest size | lower all but one; do not raise the one |
| Restless | many edges; grounds or colours without a job | bring blocks to two or three edges, take grounds away; what to take first and where to stop: part 5 of `surfaces.md` |
| Scattered | distances inside groups like those between | halve inside, or double between |
| Empty half | the weight lies on one side, or a picture box holds nothing | give the main thing that room, or make the window narrower; no filler |
| Long and grey | every section has the same head, size and rhythm | "Rhythm" below: join what does one job, drop one, let the one that matters change scale or ground |
| The wrong thing is first | a filled button, the only colour, or a picture before the main thing | take ground or colour from it |
| Squeezed at the top | too many short things in one row | keep two, move the rest |
| Looks too low although centred | the eye puts the middle higher | raise it by 3 to 5 of 100 |

## Density
Three distances with clear jumps, about 1 : 2 : 4: inside a group, between groups, between parts. A heading stands nearer to its own text than to the text before. Work done all day is dense: small distances, strong edges, no boxes. A visit once a year is wide. More room is not better; room says what belongs together. Where dense meets wide, one edge goes through.

## Rhythm: a long page, a run of screens
Write the parts as one line first, each with its job and its strength: `claim, loud · proof, dense · terms, quiet · act, middle`.
- **The form changes when the job changes,** and only then. Parts with the same job look the same, like rows of a list; left and right by turns is no rhythm. The third "picture beside text" says that nobody asked what this part has to do: a course becomes an axis, a share is counted out, a limit is a mark on a scale, a time is one large line.
- **After a loud part a quiet one.** Two loud neighbours cancel each other; three quiet ones read as one long one: join them.
- **Change one or two things,** of ground, width, scale, density, picture; edges, letters and colours go through.
- **Length follows weight:** what matters more gets more room, not every part the same height.
- **A run of screens:** title, progress and action keep their place. The steps are alike; at most one is loud, the decision or the result. In daily work the rhythm is that nothing jumps.

Look: the whole page 200 pixels wide, or all screens in a row. Can one count the parts, and see where it is loud and where it rests?

## The accent
One place on a page may break the rule that all else keeps: leave the edge, grow far beyond the scale, change the ground, move. It says the one thing this page is about, so it is the main thing or touches it; if it could be moved to another page, it is decoration.
- Break one rule, clearly. Half broken looks like a mistake.
- **Its colour is not spent elsewhere:** not on an axis, a count or things already chosen; a row of filled blocks outshouts the button.
- **The rest holds still.** If the accent is not felt, take from its neighbours before it gets louder.
- On a long page a second, smaller one may stand at the end, with the action.
- On a screen for work the accent belongs to the data: what is late, wrong, or next. Nothing is: none.

## Build
- The first thing is twice the text around it, or alone, or the only one on a strong ground. 18 beside 16 is an accident.
- Space, then alignment, then a line, then a ground, then a box.
- Few edges, held through the page. What leaves them does so clearly.

**The small window** is made for itself: the main thing and its action in the first view, no squeezed header, the ways to go on near the thumb. What stood beside may go below or behind a tap; say which. More than two windows, a page that has to be beautiful in each, widths between, or an amount and a situation that change: `adapting.md`.

**Real content.** The longest name, a title of three lines, a large and a negative amount, no picture, nothing yet, an error, text a third longer. Say which were tried, and that invented content is invented.

**Look.** From far away and in grey: what is first, second, third? Then enlarged: `finish.md`. A simple shape drawn exactly beats a rich one that is nearly right.

---

## File: `references/dense-screens.md`

# Dense screens: a record, a long form, a workplace

For screens of work that hold much and look like a printed database: the detail page of an order, a case, a customer; a form with thirty fields; list, record and decision side by side. Tables themselves: `data-tables.md`, overviews: `dashboards.md`, both of `xnm-data-visualization-design`. Fields, checks and errors: `xnm-form-design`. What the work needs and how much at once: `choosing-direction.md` of `xnm-art-direction`.

Refined here means: **the eye finds the odd one without reading the rest.** Not more white, not fewer facts.

## The record
1. **Say the case, not the number.** The title is what it is about; the identifier stands small beside it, and can be copied.
2. **Sort facts by what they do,** not by the table they come from:
   | Kind | Form |
   |---|---|
   | decides now: what is asked, what speaks for and against, what is missing | first, largest or nearest to the action; two figures that differ show the difference and its reason |
   | proves it | next to what it proves |
   | identifies it: numbers, names, dates | one quiet line or block, always at the same place |
   | seldom needed: weight, source, history | last, closed if it is long; its head says what is inside |
3. **Not every section in the same dress.** A course is a line of times, a comparison a table, a proof a quotation or a picture, plain facts a list of pairs. Four ruled lists of pairs under four equal heads: nobody has asked what each is for.
4. **Pairs of label and value** stand near each other: labels one narrow column, values on one edge. In wide rooms two or three such blocks, never a label at the left and its value far at the right. A line under each pair only where one reads across.
5. **Normal is quiet, the exception has colour and a word.** Missing, late, over the limit: at the fact itself, and once at the top if it holds up the decision. Empty fields that do not matter are left out, or gathered in one line.
6. **The decision** has its own place that does not scroll away, with the one figure it rests on. What cannot be done yet says what is missing.

## The long form
- Parts of three to seven fields, each with a heading that says the matter. A list of the parts at the side when there are more than about four, with what is done, open and wrong.
- **One left edge** through labels, fields, help and buttons, also a button without a ground: its **word** stands on the edge, not its invisible box.
- Widths follow the answer in three or four steps, not one per field; full width only for long text.
- Help is near its own field, clearly nearer than the next label.
- What is already known stands as text, not as a grey field. What is seldom changed: text with "Change".
- Used all day by the same people: tighter, labels at the side are possible if they are short in every language; the order of Tab is the order of the eye.

## The workplace: list, record, act
One region leads, mostly the record. One means parts the regions (a step of ground **or** a line). First lines of the regions stand on one baseline. What is chosen in the list is clearly marked and is what the record shows. The list carries only what helps to choose the next one.

## Fine work that pays here
- One row height, one size of text, weight for the few values that count. Quiet text stays readable: work is read for hours.
- Numbers on one edge with one width; units once.
- Three distances: pair, block, part. Tight inside, a clear jump between; no boxes.
- Lines pale, only in one direction.
- Colour is kept for state and action, so that one of forty is seen.

## Look
In grey and small: is there one thing that leads, and are the parts seen? Ask for the exception: found in two seconds? Then the worst record: longest names, five things missing, forty lines, a second currency. Then at the narrow window: what decides and the action come first.

**Weak:** Shipment, Goods, Evidence, each a ruled list; "report missing" in the third one, seventh fact. **Strong:** "€328 above the contract limit. The driver's report is missing" beside the decision; carrier, weight and numbers in one quiet block below.

All of this is our own judgement, tried on one invented record; how people work with a real one has to be watched (`xnm-user-interviews`).

---

## File: `references/finish.md`

# Finish

After the arrangement is right: enlarge the three places the eye meets first; correct what you see, not every line below.

| Place | Right when |
|---|---|
| Small picture and label | one middle for the eye: an uneven shape sits off the middle of its box; more than one icon uneven: `drawing-and-balance.md` in the references of `xnm-iconography-design`; the stroke is as heavy as the letters beside it |
| Padding of a button | sides about twice the height above and below; with a picture on one side a little less there |
| Button without a ground | its word, not its invisible box, stands on the edge of what is above |
| Corner inside a corner | inner = outer less the distance; from about 16 pixels apart they are free |
| Mixed line | text of different size stands on one baseline, not on one middle; units smaller, with a fixed space |
| Large title, number or button text | edge, middle and spacing are right for the eye: `optical-setting.md` in the references of `xnm-typography-system` |
| Table | words left, numbers right or at the decimal, the heading over its column, one line height in all rows |
| Fields in a row | same height, labels on one line, buttons end with the fields |
| Picture | the thing itself is not cut; faces and horizons at like height in a row; one treatment for all. Which picture, and what moves: `imagery-and-motion.md` in the references of `xnm-art-direction` |
| No picture | a drawn stand-in or nothing. An empty box is unfinished |
| Line, ground, shadow | one of them parts two things, not two. Shadow only for what lies above. Choosing and drawing them: `surfaces.md` |
| Shades of one ground | told apart from far away, or the same |
| Seams between parts | a line, colour or shape that crosses goes through or ends on purpose |
| Pictures of one family | one stroke, one corner, one fill, one angle |

**Meant?** Three like cases make a rule, one is a slip. What carries the idea stays.

**Effects** (see-through grounds, gradients, texture, glow): take one away and look. Nothing missed: it goes. When they are right: part 4 of `surfaces.md`.

## What the browser draws
Only for something that runs in a browser. The aim is that these parts belong to the page, not that each is restyled: the system's own look is right until it clashes with the ground or the brand. A colour comes from the roles the project has. What is changed is ours to check, in light and in dark.

| Part | Right when |
|---|---|
| Light or dark | `color-scheme` names the theme the page shows, and changes with a switch. This comes first: it turns fields, lists, date pickers and scrollbars dark together. Without it they stay white on a dark page |
| Tick, radio, slider, progress | `accent-color` takes the main colour of the theme; seen on, off, half (a tick for some of many) and disabled. Rebuilt only when the design needs what this cannot do; then all states and the keyboard are ours too |
| Fields and lists | they take the typeface of the page; seen filled in by the browser, refused, disabled and with the list open. The open list and the calendar belong to the system |
| Selected text | left alone on screens for work and reading. Coloured for a brand: ground and text set together, text 4.5:1, and the marked place told from the page around it at 3:1, also on coloured parts |
| Writing mark | follows the text. `caret-color` only when it is lost on the ground |
| Scrollbar | on screens for work the system's, in the right theme. Coloured only where it disturbs: `scrollbar-color`, handle 3:1 on its track. Not thinner where people drag it, never hidden while more is there, not rebuilt in script |
| Underline of links | clear of the letters: `text-underline-offset` in `em`, about 0.15 to 0.3, tried with g, y and marks below (U+1EA1, U+1ED9). Nearer to its own line than to the next; as thick as a thin stroke |
| Focus | an `outline` with `outline-offset`, following the corner. A ring made only of shadow disappears where the system sets its own colours |

Numbers in columns: `type-in-use.md` of `xnm-typography-system`. **Look once** with one word selected, one field focused, one list scrolled, in each theme, and with forced colours on. Not seen is "not checked".

Sources: MDN on `color-scheme`, `scrollbar-color`, `::selection`; WCAG 2.2, 1.4.3 and 1.4.11; W3C Internationalization, Styling underlines. The offsets are our own rule.

## What can be measured
`xnm-browser-check` measures a part of the first table on a running page: near edges, breaking labels, headings adrift, middles, corners, single words, columns of numbers, a first view where nothing leads. Places to look at.

---

## File: `references/surfaces.md`

# Surfaces: ground, line, shadow, texture, and what to take away

For a product whose material is still open, or a screen that looks flat, dirty, heavy or noisy although its order is right. A system that has levels: use them, read parts 3 and 5 only.

## 1. Count what truly lies above
Write the levels before any shadow. Most screens need three, few need five.

| Level | What belongs there | Test |
|---|---|---|
| Sunk | a place to put something: field, track, well | something goes in; it lies in the ground, never in something raised |
| Ground | the page | |
| On it | a thing that is opened, moved or chosen as one | it can be picked up; a section cannot |
| Above it | menu, sheet, bar while content runs beneath | it covers, and goes away or stays while the rest moves |
| Before all | dialog | the rest waits |

A block that passes none of these tests has no level: space and a heading do.

## 2. Choose one means for the product
One means carries the levels on the page; another may be kept for what floats. Choose by content, not by fashion.

| Means | Suits | Fails when |
|---|---|---|
| Step of ground | large calm areas, dark themes, many blocks | steps are too near, or the content brings its own colours |
| Line | dense tables and tools, exact work, print-like products | everything is framed: it becomes a grid of boxes |
| Shadow | few things that really float; things one drags | it lies on every card; on dark ground it is hardly seen |
| See-through layer | content must be felt beneath: map, photograph, video | the ground is plain: then it is only grey |
| Full colour | one area that is the subject itself | a second one appears, or hardly anything stands on it: a large empty panel is a hole, not calm |

**Character goes in here,** not on top. Take the trait and ask how that thing is made: cut, folded, printed, cast, woven. It answers edge (sharp, soft, none), line (thin and dark, broad and pale, none), light (hard, diffuse, none) and corner. "Exact, machined": hairlines, small corners, no shadow. "Soft, wrapped": steps of a warm ground, large corners, no line. One such sentence decides more than ten effects, and holds on every screen.

## 3. Draw it
- **One light.** Every shadow falls the same way. Height is told by the distance of the shadow first; softer and paler goes with it. More blur or more black alone lifts nothing.
- **Two parts for a shadow that has to convince:** a small tight one where it touches, a wide faint one beneath, drawn in slightly. Its colour is the ground, darkened; black on a warm or coloured ground looks like dirt.
- **A line or a wide shadow,** not both. Exception: a floating thing over content of any colour may need a fine see-through line to keep its edge.
- **Lines between two colours** are see-through dark or light, not a fixed grey: a pale grey line round a dark block shines like a halo.
- **Dark theme:** what is higher is lighter. Steps that read well in light vanish: about 1.1 : 1 between two dark grounds is barely seen, about 1.25 : 1 is clear. The shadow stays only beneath what floats; a faint light edge does more.
- **Pressed** goes one level down, **dragged** one up, by the same means as at rest.
- **A thing is closed, a free place is open.** What can be moved or chosen has a whole edge or a ground of its own; corner marks and dashes alone dissolve on a coloured ground and say "put something here".
- **Neighbours agree:** a card, a field and a button that stand together share light, line and family of corners.

## 4. Texture, gradient, glow
Allowed when one can say what it is: paper because one writes on it, grain because the photographs have it, a gradient because it shows light, heat or depth. Then: on large quiet grounds, not beneath text and numbers; so faint that one feels it and misses it when it is gone; once in the product, not a second kind. In dark, at high contrast and in small windows the plain ground has to be enough. No such sentence: plain.

## 5. Take away
Less is a result, not a style. Go in this order and look after each step; the first ones cost nothing.

1. **Said twice:** a line where there is space, a box round what has a heading, a label that repeats the value, an icon that repeats the word, colour on what is already first.
2. **Same on every row:** a badge, a button, a unit that all have. Say it once above, or show it on the row in use, with a way for touch and keyboard.
3. **Near enough to be one:** two greys, two corners, sizes 14 and 15, three kinds of line. Join them.
4. **Edges:** bring starts of blocks to two or three lines.
5. **Room:** only now. Halve distances inside groups before widening those between.

**Stop** when the next thing taken away
- removes a sign that something can be pressed, chosen or is in a state;
- hides a value that is compared, a time, a condition, a price or a risk, also in the small window;
- takes the one thing by which the product is known. That one is protected from the start: name it before you begin;
- only moves the noise behind a menu that is then opened every time.

Quiet and nobody's: something was taken that carried character. Put back one thing, full strength, not three at half. **Tidy and unfinished,** a pale page with white blocks and loose text below: nothing says what belongs to now and what can wait. Give the region the screen is about a ground of its own, one clear step or a full colour, and let the rest lie on the page.

## 6. Look
From far away: can one point at what lies above, and at nothing else? In grey: do the levels hold? In dark: again. Beside the most colourful real content: does the edge hold? Cover each line and shadow with a finger: what is not missed goes.

## Where this comes from
| Used for | Source | How far it goes |
|---|---|---|
| Further away looks higher | "Scaling depth from shadow offset", 2021, https://pmc.ncbi.nlm.nih.gov/articles/PMC8631054 | Research, 25 people, textured squares: the distance of the shadow made the height, blur and direction added little. So a stronger blur alone does not lift |
| Raised is for what moves, not for grouping; a well only on the ground; lighter when higher in dark | Atlassian, Elevation, https://atlassian.design/foundations/elevation | Practice of one large system |
| Where to stop | Moran, Nielsen Norman Group 2017, https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/ | Research, 71 people: 22 % more time where signs of what can be clicked were weak; single pages, search tasks |
| Less is not always liked better | Reinecke and others, CHI 2013, https://kgajos.seas.harvard.edu/papers/reinecke13aesthetics.pdf | Research, 548 people, 450 websites for half a second: very complex ones were liked least, simple ones no more than middling ones. First impression, not use |

The order in part 5 and the figures for dark grounds (judged on one rendered sample) are our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
