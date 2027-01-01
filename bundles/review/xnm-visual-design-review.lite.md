# xnm-visual-design-review

> Judge how a screen looks and reads: hierarchy, contrast, balance, scale, grouping, whether it could be anybody's; with marks on the picture, and two versions compared if wanted. Use to improve a design that is correct but hard to scan, flat or crowded. Not for token checks (xnm-design-system-lint), measured pixel defects (xnm-ui-pixel-qa), accessibility (xnm-accessibility-review), general usability (xnm-heuristic-evaluation), composing a new screen (xnm-visual-hierarchy-design) or a new look (xnm-art-direction).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Visual Design Review

Use when a design is correct and usable on paper but hard to scan, flat, crowded or unbalanced, and the team needs reasons rather than taste. Visual design principles describe how people read a composition; applying them makes a screen easier to use as well as better to look at.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-visual-design-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Figma links with `node-id` or screenshots; the platform and typical viewing size.
- The purpose of each screen and its single most important element or action.
- The brand guidelines and design system, which take precedence over general advice.

## The five principles
| Principle | What it means | What to look for |
|---|---|---|
| Scale | Relative size signals importance | Is the most important element the largest? Are there only a few distinct sizes (about three), used consistently? |
| Visual hierarchy | The eye is led through elements in order of importance | Squint test: what stands out first, second, third, and is that the intended order? Do size, weight, colour and position agree? |
| Balance | Visual weight is distributed around an axis, symmetrically or not | Does one side feel heavy or empty? Is the asymmetry deliberate? |
| Contrast | Difference makes things distinct and marks what matters | Do different things look different enough, and similar things the same? Is emphasis reserved for what deserves it? |
| Gestalt | People see grouped elements as related | Proximity (near things belong together), similarity, common region (a shared container), continuity and alignment, closure |

More laws of seeing, with their limits (common region, von Restorff, banner blindness, aesthetic-usability): `principles.md` in the references of `xnm-heuristic-evaluation`.

## Three depths
| Asked for | Do |
|---|---|
| "Quick look", one screen | First seconds, the checks that matter, at most five findings |
| Nothing said, "what is wrong here", "polish it", "which of the two" | The process below, with `references/critique.md`: what a finding holds, how far to go, when nothing is wrong |
| "Before release", "rate it", rounds of correction | Also `references/rubric.md`: gates, points with evidence, a separate reviewer where one can be started, comparison of versions |

The maker looks at own work: `references/visual-gate.md` alone.

Only the letters are in question, or a finding on them needs its cause: `optical-setting.md` in the references of `xnm-typography-system`.

"Good, average or like all the others?", "clean but dull", "to the next level": `references/levels.md`: correct, polished or distinctive, which one this screen needs, and the step that leads there. The word also stands in the conclusion of a longer review.

"Does it look generic", "is it made by a machine": `references/generic-patterns.md` alone.

"Mark it on the picture": `references/critique.md`, `scripts/annotate.py`. The project keeps its direction, patterns, gates and weights in a workbook: read it first; `assets/Visual-Review-Config.xlsx` is an empty one, never required.

A judgement on how something looks needs a picture that was opened. With code or a description only, call it a static review and list what was not seen. To correct in rounds until it holds: WF-11 of `xnm-design-workflows`.

## Process
1. For each screen, write its purpose and the one thing a user should notice first.
2. Look at a screenshot at reduced size and blurred (or describe it as if squinting): record the order in which elements draw attention. This order is the reviewer's expert judgement, not user data: label it so, and judge it against the purpose of the screen (a status screen should lead with the state, an action screen with the action).
3. Go through the checks; measure where possible (sizes used, spacing values, number of type sizes and colours, alignment edges).
4. For each finding: the principle, what is seen, why it hurts the purpose, the smallest change that helps, and what must stay as it is.
5. Name what works, with the principle that makes it work, so it is kept.
6. Ask of each finding whether it may be meant. If the reason is in the subject, the people or the brand, it goes. When little is left, the answer is short: it works, and why.
7. When the look is only where it shows (the screen serves two aims, the order is wrong, the component lacks a variant), say so instead of repairing the surface: `root-causes.md` in the references of `xnm-review-summary`.

## Checks
| Code | Check | Level |
|---|---|---|
| VD-01 | The primary element or action is the most prominent thing on the screen | M |
| VD-02 | No more than one primary action competes for attention per view | M |
| VD-03 | Type sizes and weights form a small, consistent set, each with a role | m |
| VD-04 | Elements align to a grid; a small number of alignment edges per screen | m |
| VD-05 | Spacing groups related items and separates unrelated ones: space inside a group is smaller than space between groups | M |
| VD-06 | Things that work the same look the same; things that differ look different | M |
| VD-07 | Colour is used with intent: a limited palette, one accent for emphasis, meaning kept consistent | m |
| VD-08 | Emphasis is scarce; when everything is bold, nothing is | m |
| VD-09 | The composition is balanced, or its imbalance serves the hierarchy | m |
| VD-10 | Density suits the task: neither crowded nor so sparse that related content is split | m |
| VD-11 | Images, illustrations and movement support the content and do not compete with it. Verdict for each: keep, adjust, replace or out, by part 4 of `imagery-and-motion.md` in the references of `xnm-art-direction` | m; M where people decide by it, or it misleads |
| VD-12 | The screen is consistent with the other screens of the product | M |
| VD-13 | It could not carry another product's name without anybody noticing (codes GEN-01 to GEN-23) | m; M where recognition is the aim |
| VD-16 | Pictures and labels, corners inside corners, line breaks, seams and stand-ins hold when enlarged | m |
| VD-14 | The small window has a composition of its own; the first thing is still first | M |
| VD-15 | Texts, names and numbers are such as really occur | m |

## Rules
- Every finding names a principle and an effect on the user's task. "It looks off" is not a finding.
- Taste is labelled as preference and kept out of the findings table.
- The brand and the design system win over a general principle; a conflict is reported, not overridden.
- Contrast for legibility and target sizes belong to `xnm-accessibility-review`; mention and pass on.
- Nothing is changed in the file without approval.
- A size, contrast or colour is a measurement only if it was read from the page or the file; by eye it is "about".

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Meant or not | "The yellow is too loud, the title too big." | "Both are the idea: a poster for one exhibition. They stay. Small: the date is easy to miss." |
| Taste | "It looks dated." | Not a finding. Name the principle and the effect, or leave it out |
| Hierarchy | "Too busy." | "Three filled buttons compete; the eye lands on Share before Buy (VD-01, VD-02)." |
| Spacing | "Spacing is off." | "The price sits 24 pt from its product name and 8 pt from the next card, so it reads as belonging to the wrong item (VD-05)." |
| Type | "Too many fonts." | "Seven sizes between 11 and 22 pt with no role each; three would carry title, body and caption (VD-03)." |
| Fix | "Clean it up." | "Make Buy the only filled button; set the others as text buttons." |

## Output
```
# Visual design review – <screens> – <date>
## Per screen: purpose · intended first focus · observed order of attention
## Findings
| # | Code | Principle | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works and why (keep)
## Measured facts: type sizes in use, spacing values, colours, alignment edges
## Preferences (not findings)
```

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/critique.md`

# A critique somebody can work from

## Look in this order
1. **At the whole, small:** what comes first, second, third. Is that the order the task needs?
2. **At groups:** what belongs together by nearness, edge, ground. What stands beside the wrong thing?
3. **At the letters:** size for this distance and use, lines that are not too long or too tight, one role one setting, numbers under each other, longest word, other languages.
4. **At colour:** each one has a job; grey text can be read; red is kept for trouble; no colour in a list that means nothing.
5. **Close up:** edges that miss by a few pixels, unequal distances between equal rows, corners of several kinds, shadows without a reason, things that touch, cut text, overlap.
6. **At what is not there:** empty, long, wrong, loading, small window, dark. Not seen is "not seen", not a fault.

Then ask of each thing that caught the eye: **is it meant?** Dense, loud, empty, asymmetric, huge or plain can be right. Look for the reason in the subject, the people, the brand and the use; if there is one, it is no fault, and says so if somebody asked.

## Nothing wrong
Common, and worth saying in the first sentence: it works, because this comes first and that stays quiet. At most two small things, called small. No new layout to have something to say.

## A finding holds
| Part | Weak | Strong |
|---|---|---|
| Where | "the header" | "Order summary, right column, third line" |
| Seen | "poor hierarchy" | "Total and delivery have the same size, weight and colour" |
| Effect here | "bad for users" | "Whoever only wants to check the sum reads four lines" |
| Change | "make it stand out", "more space" | "Total in the existing heading style; the lines above in the text style" |
| Costs | – | "One line higher; on the phone the button moves down by about that" |
| Check | – | "Shrink the picture to a quarter: the total is still seen first" |

A value comes from the project's tokens, from the page or the file. From a picture it is an estimate and is written "about". Contrast in figures only with the two colour values, never from a photograph. In a short answer two or three of these parts are enough: place, what is seen, what to change.

**Order:** what stops or misleads somebody, then what hides the main thing, then craft. One cause with many places is one finding with a list of places.

## How far to go
| Asked | Change | Leave |
|---|---|---|
| "polish", "clean it up", "ship tomorrow" | edges, distances, sizes, states, texts | structure, look, brand |
| "improve", "make it work better" | order, grouping, letters, emphasis, parts | direction and habits of the users |
| "redesign", with leave to do so | arrangement and flow, with a reason for each larger change | facts, tasks, what people know it by |
| "show directions" | two or three that differ in what comes first, arrangement, letters and mood: `xnm-art-direction` | content |

Nothing said: the smallest that answers the question. "More premium", "less boring", "like X" is a wish for a feeling: say what it can mean for this product in one sentence, then decisions with values (`feeling.md` of `xnm-art-direction`). It is not a wish for black, gold, glass or a serif.

## What good means here
A table of habits, no recipes. The project's own words go first.

| Kind of product | Earns its keep by | Often taken for a fault, but right |
|---|---|---|
| Tools used all day | speed, density, the same place every day | small steps between sizes, many rows, few pictures |
| Overviews and data | the answer first, comparable numbers | plainness, much text |
| Money | one clear number and where it comes from, no hurry | little ornament |
| Health | calm, large enough, no alarm without cause | empty space, plain words |
| Shops | the thing itself, price and way to it | many products at once |
| Offers and campaigns | one promise, seen | very large letters, strong colour |
| Reading | line length, letters, quiet | no buttons, long page |
| Expensive goods | care in each detail, few things, own voice | much empty space, small text apart from what is needed |
| Things for making | the work of the user, tools at the edge | dark ground, many small signs |
| Public service | understood by everybody at the first reading | looks ordinary |

## Two versions
Look at both for the task before reading which is new. For each: what is seen first, what got lost, what broke. **Newer, louder and more modern are no arguments.** Say which one to keep and what to take over from the other. Each has its own fault: say so, neither is done. Pictures of different size, content or state are compared only as far as that allows.

## Marked pictures
If the places matter ("mark it", several findings, for somebody who was not there): `python scripts/annotate.py findings.json --out review/` draws numbers and frames on a copy and writes a page with the findings beside it; the form stands at the top of the script. One cause with many places: `also`. Regions from the page or a design file are `measured`, those placed by eye `estimated` and drawn with a broken line: look at the result once, a frame beside the thing is worse than none. No picture of one's own to write on: number the findings and name the places. In the design file or a tracker: `xnm-review-publisher`, after a yes. A picture has no node IDs.

## One's own work
Before it is built and before it goes out: `visual-gate.md`, alone. This page only when a finding there needs more.

---

## File: `references/generic-patterns.md`

# Patterns that make products look alike

None of these is forbidden. Each is right somewhere. A finding needs three things: it is **there** (place), it **costs** something here (what is harder to see, find, believe or recognise), and the material gives **no reason** for it. Without all three it is a note, or nothing.

| Code | Pattern | Right when | Costs | Instead |
|---|---|---|---|---|
| GEN-01 | Everything in cards | things are moved, opened or chosen as units | no order; edges louder than content | space, alignment, a line; a list or table |
| GEN-02 | Box in a box in a box | the inner one can be acted on alone | width lost, levels unclear | one container, headings inside |
| GEN-03 | Tiles of one size in a row | the things are equal | nothing leads | size and place by weight |
| GEN-04 | Round pills for all | one kind of thing, such as a filter | looks pressable, is not | plain text, a sign beside it |
| GEN-05 | Gradient as filling | it shows light, depth or a value | contrast changes under text; seen everywhere | a flat ground with a source |
| GEN-06 | Glass and blur | something lies above a living picture | text hard to read, slow | a ground that covers |
| GEN-07 | Shadow on everything | it lies above and goes away | no levels left | lines, grounds |
| GEN-08 | Centred opening: big line, small line, two buttons | one promise is enough to decide | could be any product; the thing is not seen | the thing itself, at work |
| GEN-09 | Very large heading that says little | the sentence is the message | the first view is used up | smaller, or a sentence that says something |
| GEN-10 | Dashboard with nothing first | everything is watched at once and rarely changes | the question is not answered | the answer as the largest thing, then its reasons |
| GEN-11 | Numbers nobody asked for | somebody decides by them | false importance; often invented | leave out |
| GEN-12 | Text that fits every product ("Everything in one place") | never | nothing is learned | say what happens, with the words of the users |
| GEN-13 | An icon on each heading and row | it is found faster by it | noise, riddles | words; icons for what repeats |
| GEN-14 | Badges and labels everywhere | the state differs and matters | the one that matters is lost | mark the exception only |
| GEN-15 | Lines, grounds and space for one separation | the separation is that strong | restless | the smallest of them |
| GEN-16 | Corners of several kinds | kinds of things are told apart | looks assembled | one family of corners with a rule |
| GEN-17 | The same distance everywhere | a list of equals | no groups | two or three distances with jumps |
| GEN-18 | Sections that only fill: rows of logos, three steps, closing call | they answer a doubt in this case | longer, not clearer | take out |
| GEN-19 | Pictures from anywhere: smiling people, blobs, 3D shapes | they show the thing or the user's situation | believed less | the real thing, a drawing with a job, or none |
| GEN-20 | The arrangement of another product, only renamed | the task is the same and people know it from there | not recognised; the task bends | begin with content and task |
| GEN-21 | Fashion of the moment as a whole: cream paper with a serif and one rust colour; black with one neon; newspaper lines | the subject leads there, and one can say how | another uniform | the world of the subject |
| GEN-22 | The maker's own habit: one recipe for every product, whatever it sells | it suits this content, whatever was made before | seen side by side, products of one maker look alike; the single user does not notice | change it only for something this content does better |
| GEN-23 | Unusual for its own sake: a title cut in two, a field nobody recognises, a metaphor with a caption, a list pulled apart | never | people read the design instead of the content | the familiar way, with character in type, picture and colour |

`xnm-browser-check` finds places for some of them in a page that opens: gradient in letters (BRC-44, GEN-05), boxes three deep (BRC-46, GEN-02), equal blocks with a small picture above a heading (BRC-47, GEN-03 and GEN-13), nothing first (BRC-40, GEN-10), a violet to blue ground (BRC-65, GEN-05), a coloured glow (BRC-66, GEN-07), a small label above each heading (BRC-67, GEN-14), the same room around headings (BRC-70, GEN-17); and a coloured stripe at the side of a box (BRC-45, near GEN-15). It says where; the three questions above stay with you.

## Tests
- **Exchange:** change name and logo to those of a competitor. Still fine? Then name what is interchangeable, with the place.
- **Grey and small:** what is left of the character?
- **Rhythm:** put a finger on each section: is it heading, text, three things, again and again?
- **Reason:** ask at each code found: which sentence of the brief explains it? The sentence is the justification; write it down.

## A finding
| Code | Place | Seen | Effect here | Reason found in the material | Change | Priority |
|---|---|---|---|---|---|---|

Priority by effect on task and recognition: **first** (the main thing is lost, or the product is taken for another), **next**, **later**. A page may show several patterns and be right. A page without any may be weak: most users never see two products of one kind side by side, but all of them have to find the button.

---

## File: `references/levels.md`

# Correct, polished, distinctive

One word for where a screen stands, and the step that leads on. For "is this good or only average", "it is clean but dull", "how do we get it to the next level". It is no second scale: the words sum up the lines of `rubric.md`, and can be said without points when a picture was opened.

## The three
| Level | One sees | Lines of `rubric.md` |
|---|---|---|
| **Not yet correct** | something cut, unreadable, or the wrong thing first | a gate failed, a critical finding, or `composition`, `typography`, `hierarchy` or `usability` below 2 |
| **Correct** | the right thing is first, all is readable, the task can be done. Mostly: even distances, sizes one step apart, each section built alike; or a strong idea with loose edges | every gate checked and passed, those four at least 2 |
| **Polished** | enlarged anywhere, it holds: few distances with clear jumps, edges that go through, numbers and lines set with care, the same thing always the same, also in the empty and the long case | all but `direction` and `originality` at least 3, no major finding open |
| **Distinctive** | somebody describes it afterwards in a sentence without "clean" or "modern", and the sentence names the subject. With a rival's name on it, it is wrong at a place one can point to. The idea works again after the first view | polished, and `direction` and `originality` at least 3 |

**Always name what holds it back,** or three very different pages are all "correct":
- One line at 2, the rest in order: "one line short of polished" or "one line short of distinctive", with the line: "only the way to book the other two walks is missing". Mend that, leave the look alone.
- An idea, and several weak lines: "correct, with an idea of its own, held back by finish and rhythm". Mend these and keep the idea; smoothing it down to the usual page is a loss.
- A gate not checked (contrast, phone, keyboard): no level yet. "Looks polished; open until contrast and keyboard are checked."

**False signs.** Shadows, gradients, glass and movement are no polish; they often cover distances nobody decided. Strange is not distinctive: if people read the design instead of the content, it is GEN-23 in `generic-patterns.md`. Much empty space is neither.

## Which level it needs
| Screen | Aim |
|---|---|
| wins somebody or shows something: start, offer, campaign, result, first empty state | distinctive |
| daily work: list, table, settings, long form | polished; what is its own sits in letters, density, edges and one colour |
| payment, consent, error, bad news, public service | polished and quiet; standing out there is a fault |
| a trial to answer one question, a tool for a few colleagues | correct |

A product can be distinctive while most of its screens are polished. The level reached is held against the aim: a polished payment page is finished, not "only polished".

## The step up
| From | Mostly missing | Do |
|---|---|---|
| Not yet correct | one first thing, room for real content | the failed gate, then `critique.md`. No look before that |
| Correct or polished, but it should be distinctive, and `direction` is 0 or 1 | an idea. **Finishing never gets there,** and the page polished now is thrown away later | first a find from the subject that decides the arrangement: `identity.md` of `xnm-art-direction`. Then the craft |
| Correct to polished | decisions about distance, size and edge | take away before adding. Three distances with jumps, two or three edges, few sizes with clear steps (`composition.md`, `finish.md` of `xnm-visual-hierarchy-design`); then the letters enlarged (`optical-setting.md` of `xnm-typography-system`) |
| The idea is there, but timid | courage at one place | one thing gets bolder, its neighbours quieter; the idea works once more after the first view |

**Safe and dull** is polished without a decision anybody could disagree with. Ask: what does this page refuse? Which sentence of the brief would have led to another page? No answer: that is the finding.

## The verdict
Level, the aim, the one or two places that show it, the one step that leads on. Not a row of adjectives. Between two levels: the lower one, and what is missing.

| Weak | Strong |
|---|---|
| "Beautiful, modern, a little generic. 7/10" | "Polished; it should be distinctive, since it is the page that wins members. Letters and distances hold when enlarged. But with the name of any other library it would still be right: the opening is a sentence and a photograph of shelves. Next: let the thing only this one has, books lent by neighbours, decide the opening." |

It is the judgement of one reviewer. Whether people remember a page is known only when they are asked some days later.

---

## File: `references/rubric.md`

# Reviewing a rendered design, with points

## What the review rests on
| Seen | The review is called | May say |
|---|---|---|
| Pictures of the running page or the Figma frame, opened by you | rendered review | all below |
| Only code, structure or a description | **static review** | what the code states. Nothing on impression, balance, rhythm, how it looks; no points. List what stays unseen |

For each picture: which version, window, theme, state, and in what it was opened.

## Who reviews
Best: a session of its own, or a person, that gets the brief, the limits, the agreed direction, the pictures and the criteria, and **not** the maker's reasons. First it writes down what it sees within the first seconds, then the rest, and only then may it read the reasons. Where such a session can be started, start it. Where not: **self-review**, called so. No second reviewer is ever invented, and two sessions of one model are not two opinions of two people.

## Order of the review
1. **First seconds:** what is seen first, second, third; what is this; whom is it for; one word for the impression.
2. **Gates**, each `pass`, `fail` or `not checked`: the six lines of `visual-gate.md` (`first`, `readable`, `whole`, `windows`, `family`, `habit`) · main task can be done (`task`) · works by keyboard and touch (`input`) · requirements and facts of the brief kept (`brief`) · the project's own. All are named by key; one left out counts as not checked, and then there is no level and no "done". `not applicable` with `why` only for `windows`, `family`, `input`. A failed gate is not made up for by points.
3. **Points** below, each with what was seen and where.
4. **Findings:** defect (measured, or breaks a requirement), weakness (a principle and its effect), taste (kept apart, no points lost).
5. **Doubt:** how sure, and what would change the judgement.

## Points
Give each line 0 to 4 for what is seen; the weight makes the points (weight × value ÷ 4). 3 is good professional work. 4 is rare and needs a reason.

| Key | Weight | 0 to 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| `composition` | 16 | nothing leads, or the wrong thing; halves fall apart | the right thing leads, the rest is a stack | weight, room and edges are meant; both windows composed | the arrangement itself says what matters |
| `typography` | 16 | hard to read, sizes by accident | readable, usual; roles differ by one step | each job has its setting, numbers and lines set with care, marks whole | the letters carry the voice |
| `hierarchy` | 12 | the main task is not found | found; two things compete | first, second, third are read off the picture, also in grey | also with long, missing and many contents |
| `rhythm` | 10 | distances by accident | even everywhere, nothing groups | few distances with clear jumps; dense or wide as the task needs | the change of pace leads through the page |
| `colour` | 8 | unreadable or loud without reason | fits, says nothing | few colours, each with a job, grounds told apart | the colours could belong to nobody else |
| `consistency` | 8 | each part its own way | small breaks | one family in shape, line, space, states | also where one would not look |
| `direction` | 8 | no idea, or against the brief | an idea in words, hardly in the picture | the idea is seen without being told, and suits people and price | it explains the product |
| `originality` | 6 | could be any product (exchange test) | one element of its own | recognised without its name | and suits only this product |
| `finish` | 6 | things touch, break or hang | clean from far, slips when enlarged | middles, corners, seams, line breaks and stand-ins are right | one enlarges it gladly |
| `usability` | 10 | the main task is hidden, or a state traps | found after a search | next step clear, states understandable, real content holds | mistakes are hard to make |

**Not every line can be judged.** `{"skip": "not applicable", "why": "one window only"}` takes its weight out of the sum. `{"skip": "not checked", "why": "no picture of the phone"}` earns nothing and lowers the share that was seen; below 70 % there are no points. How sure one is of a line: `"sure": "low"`. Versions are compared only on the same lines.

What was measured (contrast, cut text, near edges) goes to the gates and findings, what an eye judges to the points, what is only liked to "taste", what nobody saw to "not checked". Tokens, documents and rules are no points: only the picture is.

A project may set other weights; they add up to 100 and are named in the report (`--weights`, or sheet 04 of `assets/Visual-Review-Config.xlsx`; its exceptions hold too, and its gates are required: `--gates` with that file). Reviews made before with nine criteria (`aesthetics`, `readiness` among them) are still added up with their own weights; the two kinds are not compared. Restraint is not a fault: a form for a public office can earn 4 in `direction` by being plain.

**The level in one word** (correct, polished, distinctive) follows from these lines and is printed with the sum: `levels.md`. It is held against what the screen needs; not every screen has to be distinctive.

Points are an estimate by one reviewer. Differences below about 5 are noise. They are compared only between reviews with the same brief, windows and weights.

`python scripts/visual_score.py review.json` adds up, refuses points without pictures, and shows failed gates before the sum. `python scripts/visual_score.py compare round-1.json round-2.json` says which version to keep and whether another round is worth it.

```json
{"version": "round 1", "reviewer": "separate session", "pictures": ["r1/desktop.png", "r1/mobile.png"],
 "gates": [{"key": "readable", "result": "pass", "evidence": "page_check, BRC-11"}, {"key": "input", "result": "not checked"}],
 "scores": {"composition": {"value": 2, "seen": "the total and four tiles have one size", "where": "desktop, first view"}},
 "findings": [{"id": "F1", "level": "major", "kind": "weakness", "where": "mobile, top", "seen": "the filter comes before the answer"}]}
```
`reviewer`: `separate session`, `person` or `self`. `level`: `critical`, `major`, `minor`, `refinement`.

---

## File: `references/visual-gate.md`

# Making something people look at

For whoever builds a screen or page, in HTML, Figma or code. How much before and after; the how stands in the skills named.

## 1. How much
Take the first row that fits. The depth the user picked makes a row shorter, never empty.

| What is made | Before | After |
|---|---|---|
| One text, one state, a repair that moves nothing | nothing | look at the place once |
| A wireframe | the three lines | gate, lines 1 to 3 |
| A part or screen in a look that is there | the three lines, the look taken as it is; arranged anew: sketches, `xnm-visual-hierarchy-design` | gate, one round |
| A new screen, page or product without a look | `xnm-art-direction`, one direction; sketches; they fill the three lines | gate, up to two rounds; then raise it, once |
| The look itself is the job, or somebody else is to judge it | WF-11 of `xnm-design-workflows` | its own rounds, up to three |

**Quick:** the three lines without loading another skill or sketching, two pictures, one round. **Several screens:** direction once, the hardest screen first; the others follow it, and the gate looks at all of them side by side, name and logo covered: one family? If not, part 7 of `identity.md` of `xnm-art-direction`. **What an earlier step or skill has decided or checked is taken over,** not done again, unless the thing has changed.

## 2. Before: three lines
Written before building. One that reads like a mood is not decided.
1. **Look:** taken from this system or brand; or decided, with the reason in the subject, and the obvious one that was refused.
2. **First view:** what is seen first, how it is arranged, where the one main action stands. Arranged by what the person does (compares nine offers: a table); open: first table in `composition.md` of `xnm-visual-hierarchy-design`.
3. **Strength:** by what this screen is for, not by the kind of company. To win somebody or to show something: a voice of its own. To work or to read: precise and quiet, known patterns stay.

Brief, brand and system go before the maker's taste, also where they ask for something common.

**Sketches, where part 1 names them.** The first arrangement that comes to mind is the one everybody gets. Draw three first views on one page, for the window that matters most: real words and numbers, greys and one colour, no polish. They differ in what comes first or in the form that carries the content (a scale, a day, a sentence, a table), not in skin; the usual one may be among them. One picture of all three, then choose by looking:
1. Which shows at a glance what it is and what to do?
2. In which does one **see** the thing that matters (how much, how long, which is better) instead of reading it?
3. To win somebody: which could not be anybody else's? To work: which shows what is wrong **now**, before any answer of ours, and lets it be put right at that place?
4. Which survives the longest text, nothing yet, and the other window?

Build the one that wins the question this screen lives by; take over what another solved better. None does: start from another fact of the content, not from another style. Say in one sentence what was chosen over what, and why. The user wants to choose: `concepts.md` of `xnm-art-direction`.

## 3. After: the gate
First the evidence: pictures of the finished thing, whole, at the right size. Blank, cut or old ones are taken again. Code is no picture. Measure first what a tool can; then look, as if somebody else had made it.

| | Line | A page that runs | A design file |
|---|---|---|---|
| 1 | **First things first:** small and in grey, line 2 of part 2 is still what one sees | first view | the frame |
| 2 | **Readable:** contrast holds on every ground and in every state shown | `xnm-browser-check` | both colour values from the file; on photographs "about" |
| 3 | **Whole:** nothing cut, covered or off the edge, also with the longest real text | `xnm-browser-check` | a copy with longer text, narrower; then removed |
| 4 | **Each window it is for** is arranged for itself | about 390 and 1440 wide; once between, if the arrangement changes on the way | a frame for each |
| 5 | **One family:** sizes, distances, colours, corners come from the look; the three places the eye meets first, enlarged, sit right (if not: `finish.md` of `xnm-visual-hierarchy-design`; letters: `optical-setting.md` of `xnm-typography-system`) | page and variables | values against variables |
| 6 | **Nothing by habit:** no picture, movement, box or effect without a job; parts with different jobs differ in form | seen running | movement: not checked |

Each line: `pass`, `fail`, or `not checked` with the reason. A fail is corrected at its cause (the component, the variable, the arrangement), then it and whatever the correction touched is looked at again. The better version stays, not the later. Rounds used up: name what is left. The same fault twice: the decision in part 2 is wrong.

**Raise it, once.** No fault is not yet good. Beside the sketch: what was bold there and became timid, or got lost among added parts? Else the one thing that holds it back most: the main thing hardly larger than the rest, a part that could go, a detail nobody cared for. Change that one clearly, not five a little. Before and after in the same window: no gain seen small, take it back.

**Open only when it is the matter.** In `xnm-visual-hierarchy-design`: record, long form, workplace `dense-screens.md`; noise, cards, depth `surfaces.md`. Else: could be anybody's `generic-patterns.md` here; colours muddy or loud `colour-by-eye.md` of `xnm-color-system`; uneven icons `drawing-and-balance.md` of `xnm-iconography-design`; empty, waiting, failed `how-states-look.md` of `xnm-states-and-feedback-design`; an app, before line 1 of part 2 `platform-look.md` of `xnm-native-prototype`.

**In the hand-over, one line:** "Looked at 390 and 1440. Corrected: the total was smaller than the date. Not checked: movement." An open fail stands in the first sentence. No picture possible: "nobody has seen this yet". It is the maker's own look; passing says nothing about beauty.

---

## File: `scripts/visual_sheets.json`

{
 "name": "Direction and rules for judging how a product looks",
 "schema": "1",
 "says": {
  "project": "Product",
  "direction": "Trait",
  "principles": "Principle",
  "weights": "Criterion",
  "constraints": "Constraint",
  "patterns": "Pattern",
  "exceptions": "What",
  "gates": "Gate",
  "references": "Document"
 },
 "scope": {
  "constraints": "Where",
  "patterns": "Where",
  "exceptions": "Where"
 },
 "key": {},
 "profile": [
  "project",
  "Product"
 ],
 "class": [
  "constraints",
  "Constraint type"
 ],
 "support": {},
 "always": [
  "project",
  "direction",
  "principles",
  "weights",
  "gates"
 ],
 "links": [
  [
   "Source",
   "references"
  ],
  [
   "Shown by",
   "references"
  ]
 ],
 "one_answer": [],
 "rules": [],
 "titles": {
  "direction": "Direction",
  "principles": "Principles",
  "weights": "Weights of the points",
  "constraints": "Limits",
  "patterns": "Patterns",
  "exceptions": "Meant, although it looks like a fault",
  "gates": "Gates"
 },
 "colours": {
  "Verdict": [
   [
    "Forbidden",
    0
   ],
   [
    "Avoid",
    1
   ],
   [
    "Approved",
    2
   ]
  ],
  "Approval": [
   [
    "APPROVED",
    2
   ],
   [
    "REJECTED",
    0
   ]
  ],
  "Constraint type": [
   [
    "Hard",
    0
   ]
  ]
 },
 "guide": [
  [
   "What it is for"
  ],
  [
   "What the project has decided about its look, so that a review judges by it and not by general taste. Optional: a brief, a brand book or the design system are read as well."
  ],
  [
   ""
  ],
  [
   "Quick start"
  ],
  [
   "1. One row in 01-Project, two or three traits in 02-Direction with what they mean here."
  ],
  [
   "2. What is meant although it looks like a fault: 07-Exceptions. What must hold whatever the points say: 08-Gates."
  ],
  [
   "3. Give it to your assistant: \"Review this screen by our file.\""
  ],
  [
   ""
  ],
  [
   "Weights"
  ],
  [
   "The ten criteria of the review, together 100. Leave them as they are unless you can say why."
  ],
  [
   ""
  ],
  [
   "What does not belong here"
  ],
  [
   "Tokens and components: their files are named in 09-References. Pictures and documents of others. Passwords. Keep the file in your project."
  ],
  [
   ""
  ]
 ],
 "more_names": {
  "Trait": "Personality|Brand trait|Value|Tính cách",
  "Verdict": "Status|Allowed",
  "Weight": "Points|Trọng số",
  "Gate": "Must hold|Điều kiện",
  "Notes": "Note|Ghi chú|Comment"
 },
 "sheets": [
  {
   "sheet": "01-Project",
   "kind": "project",
   "columns": [
    {
     "name": "Product",
     "needed": true,
     "about": "Its name"
    },
    {
     "name": "What it is",
     "needed": false,
     "about": "One sentence"
    },
    {
     "name": "People and moment",
     "needed": false,
     "about": "Who, where, in which state of mind"
    },
    {
     "name": "Kind of product",
     "needed": false,
     "about": ""
    },
    {
     "name": "Business aim",
     "needed": false,
     "about": ""
    },
    {
     "name": "Platforms and windows",
     "needed": false,
     "about": ""
    },
    {
     "name": "Languages",
     "needed": false,
     "about": ""
    },
    {
     "name": "What stays",
     "needed": false,
     "about": "Cannot be changed"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Larkspur",
     "Booking of allotment gardens, invented",
     "Tenants over 50, twice a month, at home",
     "Public service",
     "Fewer calls to the office",
     "Web, 1280 and 390 px",
     "en; nl",
     "Green of the city, name",
     "Invented"
    ]
   ]
  },
  {
   "sheet": "02-Direction",
   "kind": "direction",
   "columns": [
    {
     "name": "Trait ID",
     "needed": true,
     "about": "DIR-01"
    },
    {
     "name": "Trait",
     "needed": true,
     "about": "One word or half a sentence"
    },
    {
     "name": "What it means here",
     "needed": false,
     "about": "A decision one can see"
    },
    {
     "name": "What it does not mean",
     "needed": false,
     "about": ""
    },
    {
     "name": "Shown by",
     "needed": false,
     "about": "Screen, picture, link"
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "",
     "words": [
      "PROPOSED",
      "IN_REVIEW",
      "APPROVED",
      "REJECTED",
      "SUPERSEDED"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "DIR-01",
     "Neighbourly",
     "People's names before numbers; sentences, not labels",
     "Jokes, mascots",
     "REF-01",
     "APPROVED",
     "Invented Lead",
     ""
    ],
    [
     "DIR-02",
     "Exact",
     "Plot, date and price stand under each other in one place",
     "Technical words",
     "",
     "PROPOSED",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "03-Principles",
   "kind": "principles",
   "columns": [
    {
     "name": "Principle ID",
     "needed": true,
     "about": "PRI-01"
    },
    {
     "name": "Principle",
     "needed": true,
     "about": "What holds in every screen"
    },
    {
     "name": "Reason",
     "needed": false,
     "about": ""
    },
    {
     "name": "Example",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": "ID from 09"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "PRI-01",
     "The next date is the largest thing on the first screen",
     "It is why people come",
     "Home",
     "REF-01",
     ""
    ],
    [
     "PRI-02",
     "One filled button in a view",
     "",
     "",
     "REF-02",
     ""
    ]
   ]
  },
  {
   "sheet": "04-Weights",
   "kind": "weights",
   "columns": [
    {
     "name": "Criterion",
     "needed": true,
     "about": "One of the ten of the review"
    },
    {
     "name": "Weight",
     "needed": true,
     "about": "All together 100"
    },
    {
     "name": "Reason",
     "needed": false,
     "about": "If changed"
    }
   ],
   "example": [
    [
     "composition",
     "16",
     ""
    ],
    [
     "typography",
     "16",
     ""
    ],
    [
     "hierarchy",
     "12",
     ""
    ],
    [
     "rhythm",
     "10",
     ""
    ],
    [
     "colour",
     "8",
     ""
    ],
    [
     "consistency",
     "8",
     ""
    ],
    [
     "direction",
     "8",
     ""
    ],
    [
     "originality",
     "6",
     ""
    ],
    [
     "finish",
     "6",
     ""
    ],
    [
     "usability",
     "10",
     ""
    ]
   ]
  },
  {
   "sheet": "05-Constraints",
   "kind": "constraints",
   "columns": [
    {
     "name": "Constraint ID",
     "needed": true,
     "about": "LIM-01"
    },
    {
     "name": "Constraint",
     "needed": true,
     "about": ""
    },
    {
     "name": "Constraint type",
     "needed": false,
     "about": "",
     "words": [
      "Hard",
      "Soft",
      "Preference",
      "Assumption",
      "Unknown",
      "Dependency",
      "Configurable"
     ]
    },
    {
     "name": "Where",
     "needed": false,
     "about": "Screens, platform"
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "LIM-01",
     "No web fonts from other servers",
     "Hard",
     "Web",
     "REF-03",
     "Invented IT",
     ""
    ],
    [
     "LIM-02",
     "Pictures of plots come from tenants, any quality",
     "Hard",
     "All",
     "",
     "",
     "Has to look right with a poor picture"
    ]
   ]
  },
  {
   "sheet": "06-Patterns",
   "kind": "patterns",
   "columns": [
    {
     "name": "Pattern ID",
     "needed": true,
     "about": "PAT-01"
    },
    {
     "name": "Pattern",
     "needed": true,
     "about": ""
    },
    {
     "name": "Verdict",
     "needed": true,
     "about": "",
     "words": [
      "Approved",
      "Avoid",
      "Forbidden",
      "Unknown"
     ]
    },
    {
     "name": "Where",
     "needed": false,
     "about": ""
    },
    {
     "name": "Reason",
     "needed": false,
     "about": ""
    },
    {
     "name": "Instead",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "PAT-01",
     "List with a line between rows",
     "Approved",
     "All lists",
     "Quick to read",
     "",
     "REF-02"
    ],
    [
     "PAT-02",
     "Cards in cards",
     "Avoid",
     "",
     "Phones lose the width",
     "One frame, headings inside",
     ""
    ],
    [
     "PAT-03",
     "Photographs of models",
     "Forbidden",
     "",
     "Tenants asked for it",
     "Pictures of the plots",
     "REF-01"
    ]
   ]
  },
  {
   "sheet": "07-Exceptions",
   "kind": "exceptions",
   "columns": [
    {
     "name": "Exception ID",
     "needed": true,
     "about": "EXC-01"
    },
    {
     "name": "What",
     "needed": true,
     "about": "What looks like a fault and is meant"
    },
    {
     "name": "Where",
     "needed": false,
     "about": ""
    },
    {
     "name": "Reason",
     "needed": false,
     "about": ""
    },
    {
     "name": "Until",
     "needed": false,
     "about": ""
    },
    {
     "name": "Approval",
     "needed": false,
     "about": "",
     "words": [
      "PROPOSED",
      "IN_REVIEW",
      "APPROVED",
      "REJECTED",
      "SUPERSEDED"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "EXC-01",
     "The map has seven greens",
     "Map",
     "Kinds of soil",
     "",
     "APPROVED",
     "Invented Lead"
    ]
   ]
  },
  {
   "sheet": "08-Gates",
   "kind": "gates",
   "columns": [
    {
     "name": "Gate ID",
     "needed": true,
     "about": "GAT-01"
    },
    {
     "name": "Gate",
     "needed": true,
     "about": "What has to hold whatever the points say"
    },
    {
     "name": "How it is checked",
     "needed": false,
     "about": ""
    },
    {
     "name": "Limit",
     "needed": false,
     "about": "With unit, if there is one"
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "GAT-01",
     "Text can be read",
     "Contrast from the page",
     "4.5 to 1 for text",
     "REF-03",
     "Invented Lead"
    ],
    [
     "GAT-02",
     "A plot can be booked with the keyboard",
     "Browser check",
     "",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "09-References",
   "kind": "references",
   "columns": [
    {
     "name": "Source ID",
     "needed": true,
     "about": "REF-01"
    },
    {
     "name": "Document",
     "needed": true,
     "about": ""
    },
    {
     "name": "Version",
     "needed": false,
     "about": ""
    },
    {
     "name": "Location",
     "needed": false,
     "about": ""
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "What it says",
     "needed": false,
     "about": ""
    },
    {
     "name": "May be shown to",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "REF-01",
     "Talks with tenants",
     "2",
     "Research/",
     "2026-02-03",
     "What people come for",
     "Team",
     "Invented Researcher"
    ],
    [
     "REF-02",
     "House style of the city",
     "2025",
     "Style/",
     "2025-09-01",
     "Colours, lists",
     "All",
     "City"
    ],
    [
     "REF-03",
     "Rules for web pages of the city",
     "4",
     "Rules/",
     "2025-11-10",
     "Contrast, servers",
     "All",
     "City"
    ]
   ]
  }
 ]
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
