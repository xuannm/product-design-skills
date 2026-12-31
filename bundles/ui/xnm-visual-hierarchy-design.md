# xnm-visual-hierarchy-design

> Compose a screen so that the eye goes where it should: rank the content, then use size, weight, contrast, space, position and grouping to show that rank. Use when designing or restructuring a screen that feels flat or cluttered. Not for a review with findings (xnm-visual-design-review) or deciding what the product should look like at all (xnm-art-direction).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Visual Hierarchy Design

Use when a screen has the right content and the wrong emphasis. Hierarchy is deciding what matters most here, and then making the screen say so before anyone reads a word.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-visual-hierarchy-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## Inputs
- The screen, its purpose, and the user's main question or task on arriving.
- The content and actions it must hold.
- The layout, type and colour systems in force, if they exist.

## Process
One element or one complaint: name the cause, change that, say what stays; `references/composition.md` has the table "It feels wrong". For a whole screen or page, or one that looks like every other, read all of it first: what comes first, arrangement by task, rhythm through the page or a run of screens, the one accent, the small window. An agreed art direction is kept; without one and with a new product, `xnm-art-direction` comes before.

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
| VHI-10 | The small window has a composition of its own with the same first thing |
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
| Restless | many edges; grounds or colours without a job | bring blocks to two or three edges, take grounds away |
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

**The small window** is made for itself: the main thing and its action in the first view, no squeezed header, the ways to go on near the thumb. What stood beside may go below, behind a tap, or away; say which.

**Real content.** The longest name, a title of three lines, a large and a negative amount, no picture, nothing yet, an error, text a third longer. Say which were tried, and that invented content is invented.

**Look.** From far away and in grey: what is first, second, third? Then enlarged: `finish.md`. A simple shape drawn exactly beats a rich one that is nearly right.

---

## File: `references/finish.md`

# Finish

The last look, enlarged, after the arrangement is right. Take the three places the eye meets first; correct what you see, not every line below.

| Place | Right when |
|---|---|
| Small picture and label | one middle for the eye: a triangle or tail may sit half a pixel off; the stroke is as heavy as the letters beside it |
| Padding of a button | sides about twice the height above and below; with a picture on one side a little less there |
| Corner inside a corner | inner = outer less the distance; from about 16 pixels apart they are free |
| Mixed line | text of different size stands on one baseline, not on one middle; units smaller, with a fixed space |
| Large title, number or button text | edge, middle and spacing are right for the eye: `optical-setting.md` in the references of `xnm-typography-system` |
| Table | words left, numbers right or at the decimal, the heading over its column, one line height in all rows |
| Fields in a row | same height, labels on one line, buttons end with the fields |
| Picture | the thing itself is not cut; faces and horizons at like height in a row; one treatment for all. Which picture, and what moves: `imagery-and-motion.md` in the references of `xnm-art-direction` |
| No picture | a drawn stand-in or nothing. An empty box is unfinished |
| Line, ground, shadow | one of them parts two things, not two. Shadow only for what lies above |
| Shades of one ground | told apart from far away, or the same |
| Seams between parts | a line, colour or shape that crosses goes through or ends on purpose |
| Pictures of one family | one stroke, one corner, one fill, one angle |

**Meant or by accident?** Three like cases make a rule, one is a slip. Something odd that carries the idea stays.

**Effects** (see-through grounds, gradients, texture, glow) stay when they show depth, state or material that belongs to the subject. Take one away and look: if nothing is missed, it goes.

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
`xnm-browser-check` measures a part of the first table on a running page: near edges, breaking labels, headings adrift, middles, corners, single words, columns of numbers, a first view where nothing leads. These are places to look at. A page without any can still be dull.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
