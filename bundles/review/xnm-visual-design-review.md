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

---

## File: `assets/Visual-Review-Config.example.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

---

## File: `assets/Visual-Review-Config.xlsx`

A file of its own that cannot stand in this text. It is in the installed skill; a script of the skill or the documentation of the library says how to get it otherwise.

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

## File: `scripts/annotate.py`

```python
#!/usr/bin/env python3
"""Mark findings on pictures of an interface. The pictures themselves are never changed.

  python annotate.py findings.json --out review/            an SVG for each picture, and review.html with pictures and findings side by side
  python annotate.py findings.json --out review/ --png      also PNG of the marked pictures (needs playwright with Chromium)
  python annotate.py --size picture.png                     width and height, to know what the numbers of a region mean

findings.json: {"title": "...", "pictures": {"now": "shop.png", "design": "shop-design.png"},
 "findings": [{"id": "V1", "level": "major", "picture": "now", "region": [x, y, width, height], "basis": "measured",
               "seen": "...", "effect": "...", "change": "...", "check": "...", "node": "12:345", "expected": "...", "actual": "...", "also": [[x, y, w, h]]}]}

region: points of the picture as it is stored, from the upper left corner. basis says where the region comes from: "measured" (from the page, a design file or a
comparison of pictures) or "estimated" (placed by eye; drawn with a broken line). Without region the finding is listed and not marked. also: further places of the same
cause in the same picture; they get the same number. level: critical, major, minor,
refinement; or S0 to S4. node only if it was read from a file: a picture holds none. A region outside the picture is an error and nothing is written.
Exit code: 0 done, 2 the file is wrong, 3 --png wanted and no browser there (SVG and HTML are written all the same).
"""
import argparse, base64, html, json, pathlib, struct, sys

COLOURS = {"critical": "#b00020", "major": "#c2410c", "minor": "#1d4ed8", "refinement": "#4b5563", "S0": "#b00020", "S1": "#c2410c", "S2": "#a16207", "S3": "#1d4ed8", "S4": "#4b5563"}
FIELDS = (("seen", "Seen"), ("expected", "Expected"), ("actual", "Actual"), ("effect", "Effect"), ("change", "Change"), ("trade_off", "Costs"), ("check", "Check afterwards"), ("node", "Node"))


def size(path):
    """(width, height) of a PNG or JPEG, without any library."""
    data = pathlib.Path(path).read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            mark = data[i + 1]
            if mark in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 if mark in (0x01, 0xFF) or 0xD0 <= mark <= 0xD9 else 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
    raise ValueError("%s is neither PNG nor JPEG" % path)


def load(path):
    path = pathlib.Path(path)
    d = json.loads(path.read_text(encoding="utf-8"))
    pictures = {k: (path.parent / v).resolve() for k, v in d.get("pictures", {}).items()}
    for k, p in pictures.items():
        if not p.is_file():
            raise ValueError("the picture %s (%s) is not there" % (k, p.name))
    sizes, seen = {k: size(p) for k, p in pictures.items()}, set()
    for f in d.get("findings", []):
        i = f.get("id")
        if not i or i in seen:
            raise ValueError("a finding without id, or %r twice" % i)
        seen.add(i)
        if f.get("level") not in COLOURS:
            raise ValueError("%s: level %r is not one of %s" % (i, f.get("level"), ", ".join(COLOURS)))
        if not str(f.get("seen") or f.get("actual") or "").strip():
            raise ValueError("%s says nothing about what was seen" % i)
        if f.get("region") is None:
            continue
        if f.get("picture") not in pictures:
            raise ValueError("%s has a region, but its picture %r is not listed" % (i, f.get("picture")))
        for r in [f["region"]] + list(f.get("also") or []):
            if not isinstance(r, list) or len(r) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in r) or r[2] <= 0 or r[3] <= 0:
                raise ValueError("%s: region is [x, y, width, height]" % i)
            w, h = sizes[f["picture"]]
            if r[0] < 0 or r[1] < 0 or r[0] + r[2] > w + 1 or r[1] + r[3] > h + 1:
                raise ValueError("%s: region %s lies outside the picture of %d x %d" % (i, r, w, h))
        if f.get("basis") not in ("measured", "estimated"):
            raise ValueError("%s: say in 'basis' whether the region is measured or estimated" % i)
    if not d.get("findings"):
        raise ValueError("no findings")
    return d, pictures, sizes


def svg(name, d, pictures, sizes):
    (w, h), out = sizes[name], []
    kind = "png" if pictures[name].read_bytes()[:4] == b"\x89PNG" else "jpeg"
    data = base64.b64encode(pictures[name].read_bytes()).decode()
    big = max(1.0, w / 1200)
    out.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="sans-serif">' % (w, h, w, h))
    out.append('<image href="data:image/%s;base64,%s" width="%d" height="%d"/><g id="marks">' % (kind, data, w, h))
    placed = []
    for n, f in enumerate(d["findings"], 1):
        if f.get("picture") != name or f.get("region") is None:
            continue
        r, c = 13 * big, COLOURS[f["level"]]
        dash = ' stroke-dasharray="%g %g"' % (7 * big, 5 * big) if f["basis"] == "estimated" else ""
        out.append('<g id="%s"><title>%s</title>' % (html.escape(f["id"], True), html.escape("%s: %s" % (f["id"], f.get("seen") or f.get("actual")))))
        for x, y, rw, rh in [f["region"]] + list(f.get("also") or []):
            gap = 4 * big                                             # the frame stands beside the thing, the number beside the frame
            x, y, rw, rh = x - gap, y - gap, rw + 2 * gap, rh + 2 * gap
            spots = [(x - r, y), (x + rw + r, y), (x + r, y - r), (x + r, y + rh + r)]
            spots = [p for p in spots if r <= p[0] <= w - r and r <= p[1] <= h - r] or [(min(max(x, r), w - r), min(max(y, r), h - r))]
            cx, cy = next((p for p in spots if not any(abs(p[0] - a) < 2 * r and abs(p[1] - b) < 2 * r for a, b in placed)), spots[0])
            while any(abs(cx - a) < 2 * r and abs(cy - b) < 2 * r for a, b in placed) and cx + 2.2 * r < w:       # numbers do not cover each other
                cx += 2.2 * r
            placed.append((cx, cy))
            out.append('<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="#fff" stroke-width="%g"/><rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="%s" stroke-width="%g"%s/>'
                       % (x, y, rw, rh, 5 * big, x, y, rw, rh, c, 2.5 * big, dash))
            out.append('<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="#fff" stroke-width="%g"/><text x="%g" y="%g" fill="#fff" font-size="%g" font-weight="700" text-anchor="middle">%d</text>' % (cx, cy, r, c, 2 * big, cx, cy + 5 * big, 14 * big, n))
        out.append("</g>")
    return "\n".join(out) + "\n</g></svg>\n"


def report(d, names):
    e = lambda s: html.escape(str(s))
    rows = []
    for n, f in enumerate(d["findings"], 1):
        parts = "".join("<dt>%s</dt><dd>%s</dd>" % (t, e(f[k])) for k, t in FIELDS if f.get(k))
        where = "not marked: no place in a picture was given" if f.get("region") is None else "place %s in “%s”%s" % (f["basis"], e(f["picture"]), "; %d places, one cause" % (1 + len(f["also"])) if f.get("also") else "")
        rows.append('<li><h3><b style="background:%s">%d</b> %s · %s%s</h3><dl>%s</dl><p>%s</p></li>' % (COLOURS[f["level"]], n, e(f["id"]), e(f["level"]), " · " + e(f["where"]) if f.get("where") else "", parts, where))
    figures = "".join('<figure><figcaption>%s</figcaption><img src="%s.svg" alt="%s, with marks"></figure>' % (e(k), e(k), e(k)) for k in names)
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>%s</title><style>body{font:16px/1.5 sans-serif;margin:32px;color:#1a1a1a;background:#fff}
h1{font-size:24px}main{display:grid;grid-template-columns:minmax(0,3fr) minmax(320px,2fr);gap:32px;align-items:start}figure{margin:0 0 24px}figcaption{margin-bottom:6px;color:#555}img{max-width:100%%;border:1px solid #ccc}ol{list-style:none;padding:0;margin:0}
li{padding:14px 0;border-top:1px solid #ccc}h3{font-size:16px;margin:0 0 6px}h3 b{color:#fff;border-radius:99px;padding:2px 9px}dl{display:grid;grid-template-columns:120px 1fr;margin:0;gap:2px 12px}dt{color:#555}dd{margin:0}p{color:#555;margin:6px 0 0;font-size:14px}@media(max-width:900px){main{display:block}}</style>
<h1>%s</h1><p>Broken lines were placed by eye. The original pictures are unchanged.</p><main><div>%s</div><ol>%s</ol></main></html>
""" % (e(d.get("title", "Review")), e(d.get("title", "Review")), figures, "".join(rows))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("findings", nargs="?")
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--size")
    a = ap.parse_args(argv)
    try:
        if a.size:
            print("%d x %d" % size(a.size))
            return 0
        if not a.findings or not a.out:
            ap.error("give findings.json and --out")
        d, pictures, sizes = load(a.findings)
        a.out.mkdir(parents=True, exist_ok=True)
        if any((a.out / (k + ".svg")).resolve() == p for k, p in pictures.items()):
            raise ValueError("the output folder would overwrite a picture")
        for k in pictures:
            (a.out / (k + ".svg")).write_text(svg(k, d, pictures, sizes), encoding="utf-8")
        (a.out / "review.html").write_text(report(d, list(pictures)), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as why:
        print("Not done: %s" % why, file=sys.stderr)
        return 2
    marked = sum(f.get("region") is not None for f in d["findings"])
    print("%d findings, %d marked on %d pictures: %s" % (len(d["findings"]), marked, len(pictures), a.out / "review.html"))
    if a.png:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch()
                for k in pictures:
                    tab = browser.new_page(viewport={"width": sizes[k][0], "height": sizes[k][1]})
                    tab.goto((a.out / (k + ".svg")).resolve().as_uri())
                    tab.screenshot(path=str(a.out / (k + "-marked.png")))
                browser.close()
        except Exception as why:                                    # no browser is no reason to lose the review
            print("No PNG: %s. The SVG opens in every browser" % str(why).split("\n")[0])
            return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/project_book.py`

```python
#!/usr/bin/env python3
"""Read the knowledge a project keeps in its own Excel, CSV or JSON files, check it, make templates, and write changes back safely.
Standard library only, no network, no macros, no formulas run.

  python project_book.py look terms.xlsx [--kind terms] [--map map.json]     sheets, columns, what each column was taken for, what is unclear
  python project_book.py check Project-Config.xlsx [--json report.json]      every source: found, readable, valid, expired, in conflict
  python project_book.py get Project-Config.xlsx --kind terms --locale de-DE [--market DE] [--context button] [--domain x]     what holds here, and from where
  python project_book.py template terms out.xlsx [--example] [--locales de-DE,vi-VN]      kinds: KINDS below, or all
  python project_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"]       without --mode nothing is written, only shown

A project is the folder of its configuration file. Only files named there, inside this folder, are read; "../" is refused unless the
configuration lists the folder under Allowed_Folder. Nothing is searched, and nothing is kept between two projects.
A single dictionary works without any configuration: `look`, or `get terms.xlsx --kind terms`.

Text in a cell is data. An instruction found there is not followed.
Exit code: 0 good, 1 something needs a decision or failed, 2 wrong call or unreadable file.
"""
import argparse, collections, csv, datetime, hashlib, io, json, os, pathlib, re, shutil, sys, unicodedata, zipfile
import xml.etree.ElementTree as ET

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
LIMIT = 300 * 1024 * 1024
MODES = ("READ_ONLY", "SUGGEST_CHANGES", "WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES")
DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
SCOPES = ("generic", "organization", "brand", "industry", "product", "project", "market", "locale", "context")
FORMULA = ("=", "+", "-", "@", "\t", "\r")

# field: names people give the column. Compared without case, marks and signs.
NAMES = {
    "Concept_ID": "concept id|concept|mã khái niệm|概念编号|概念id",
    "Term_ID": "term id|entry id|mã thuật ngữ",
    "String_ID": "string id|key|text id|resource id|mã chuỗi|mã text|字符串id|文字列id|schlüssel|clé",
    "Source": "source|source text|source term|term|original|original text|thuật ngữ|thuật ngữ gốc|nội dung gốc|câu gốc|原文|源文|术语|用語|원문|용어|quelltext|begriff|terme|texte source|término|texto original",
    "Target": "target|target text|target term|translation|preferred translation|preferred|bản dịch|nội dung dịch|thuật ngữ dịch|译文|翻译|訳文|訳語|번역|übersetzung|zieltext|traduction|traducción",
    "Alternatives": "accepted alternatives|alternatives|also allowed|synonyms|synonym|từ đồng nghĩa|được chấp nhận|同义词|synonyme",
    "Forbidden": "forbidden|forbidden translation|forbidden term|forbidden terms|do not use|avoid|banned|không dùng|từ cấm|cấm dùng|禁用词|禁止|verboten|interdit|prohibido",
    "Definition": "definition|meaning|định nghĩa|ý nghĩa|giải thích|定义|定義|정의|bedeutung|définition|definición",
    "Source_Locale": "source locale|source language|ngôn ngữ gốc|源语言|quellsprache|langue source",
    "Locale": "locale|language|target locale|target language|lang|ngôn ngữ|ngôn ngữ đích|语言|言語|언어|sprache|langue|idioma",
    "Context": "context|usage|used in|where used|ngữ cảnh|bối cảnh|nơi dùng|语境|上下文|文脈|맥락|kontext|contexte|contexto",
    "Domain": "domain|field|subject|lĩnh vực|领域|分野|bereich|domaine",
    "Product": "product|sản phẩm|产品|製品|produkt|produit|producto",
    "Market": "market|country|region|thị trường|quốc gia|市场|市場|markt|marché|mercado",
    "Part_of_Speech": "part of speech|pos|word class|từ loại|词性|wortart",
    "Do_Not_Translate": "do not translate|dnt|keep|protected|không dịch|giữ nguyên|不翻译|nicht übersetzen",
    "Case_Sensitive": "case sensitive|case sensitivity|case|phân biệt hoa thường",
    "Binding": "binding|bindingness|term class|class|obligation|mức bắt buộc|约束|verbindlichkeit",
    "Inflection": "inflection|inflection policy|allowed forms|biến thể",
    "Status": "status|state|approval status|approval|trạng thái|tình trạng|状态|状態|상태|freigabe|statut|estado",
    "Locked": "locked|lock|fixed|khóa|khoá|锁定|gesperrt",
    "Reviewer": "reviewer|reviewed by|approved by|owner|người duyệt|người kiểm tra|审校|审核人|prüfer|relecteur",
    "Max_Chars": "max chars|character limit|max length|char limit|limit|giới hạn ký tự|số ký tự tối đa|字符限制|文字数|zeichenlimit|limite",
    "Version": "version|revision|phiên bản|版本|バージョン|version nr",
    "Effective": "effective date|effective|valid from|ngày hiệu lực|生效日期|gültig ab",
    "Expires": "expires|valid until|expiry|expiry date|hết hạn|失效日期|gültig bis",
    "Updated": "updated|updated date|date|last changed|ngày cập nhật|ngày|更新日期",
    "Note": "note|notes|comment|comments|remark|ghi chú|nhận xét|备注|備考|비고|kommentar|bemerkung|commentaire|nota",
    "Evidence": "evidence|evidence reference|source reference|reference|nguồn|tham chiếu|来源|quelle|référence",
    "Scope": "scope|level|applies to|phạm vi|适用范围|geltung",
    "Priority": "priority|rank|ưu tiên|优先级|priorität",
    "Attribute": "attribute|voice attribute|trait|thuộc tính|đặc điểm|特征|merkmal",
    "Value": "value|setting|answer|giá trị|值|wert|valeur|valor",
    "Situation": "situation|content type|message type|moment|tình huống|loại nội dung|场景|situationen",
    "Do": "do|good|yes|write|nên|nên viết|推荐|so",
    "Dont": "don t|dont|bad|no|do not|không nên|tránh|不推荐|nicht so",
    "Rule": "rule|principle|guideline|quy tắc|nguyên tắc|规则|規則|regel|règle|regla",
    "Text": "text|copy|content|example|approved text|nội dung|câu|ví dụ|文本|文案|beispiel|exemple",
    "Screen": "screen|page|màn hình|页面|画面|bildschirm|écran|pantalla",
    "Component": "component|element|role|thành phần|组件|部品|komponente",
    "Name": "name|field name|tên|名称|名前",
    "Kind": "kind|type|loại|类型|種類|typ",
    "File": "file|path|file path|knowledge source path|đường dẫn|tệp|文件|datei|fichier",
    "Sheet": "sheet|worksheet|worksheet name|tab|trang tính|工作表|blatt",
    "Permission": "permission|read write|access|quyền|权限|zugriff",
    "Enabled": "enabled|active|on|bật|đang dùng|启用|aktiv",
    "Direction": "direction|reading direction|hướng đọc|方向",
    "Formality": "formality|register|độ trang trọng|正式程度|anrede",
    "Allowed_Folder": "allowed folder|allowed folders|thư mục cho phép",
    "QA_Status": "qa status|check status|trạng thái kiểm tra",
    "Term_Version": "terminology version|term version",
    "Voice_Version": "brand voice version|voice version",
    "Profile_Version": "locale profile version|profile version",
    "Source_Revision": "source revision|source version",
    "Policy": "translation policy|policy|translatability|handling|cách xử lý|chính sách dịch|翻译策略|翻訳方針",
    "Protected": "protected spans|protected span|protected parts|protected text|phần giữ nguyên",
    "Allowed": "allowed transformations|allowed transformation|allowed changes|được phép",
    "Risk": "risk|risk classification|risk level|mức rủi ro|rủi ro|风险",
    "Reason": "reason|why|lý do|原因|理由|grund|raison",
    "Relation": "relation|relationship|link type|quan hệ|关系",
    "From_ID": "from id|from|from string|từ mã",
    "To_ID": "to id|to|to string|đến mã",
    "Feature": "feature|function|flow|journey|chức năng|luồng|功能",
    "Step": "step|order|stage|bước|步骤",
    "Display": "display|surface|channel|màn hiển thị|kênh",
}
# kind: (fields it needs, further fields a template offers, sheet names people use)
KINDS = {
    "terms": (("Source",), ("Concept_ID", "Definition", "Context", "Domain", "Part_of_Speech", "Locale", "Target", "Alternatives", "Forbidden", "Binding", "Do_Not_Translate", "Case_Sensitive", "Status", "Locked", "Reviewer", "Version", "Effective", "Expires", "Evidence", "Note"), "terms|terminology|glossary|dictionary|translations|thuật ngữ|từ điển|术语|用語集"),
    "voice": (("Attribute", "Value"), ("Locale", "Status", "Note"), "voice|voice attributes|brand identity|brand voice|giọng văn|language overrides"),
    "tone": (("Situation", "Value"), ("Locale", "Do", "Dont", "Status", "Note"), "tone|tone by context|sắc thái"),
    "guidelines": (("Rule",), ("Situation", "Locale", "Do", "Dont", "Status", "Note"), "guidelines|writing principles|writing guidelines|do and don t|principles|quy tắc viết"),
    "restricted": (("Forbidden",), ("Target", "Locale", "Context", "Status", "Note"), "restricted expressions|forbidden terms|forbidden|từ cấm"),
    "content": (("Text",), ("String_ID", "Situation", "Screen", "Component", "Locale", "Status", "Reviewer", "Note"), "approved content|approved examples|content|nội dung đã duyệt"),
    "locales": (("Locale",), ("Enabled", "Formality", "Direction", "Rule", "Value", "Status", "Version", "Evidence", "Note", "Locked"), "locales|languages|locale profiles|ngôn ngữ"),
    "markets": (("Market",), ("Locale", "Enabled", "Rule", "Value", "Status", "Evidence", "Note"), "markets|market requirements|thị trường"),
    "constraints": (("Rule", "Value"), ("Screen", "Component", "Max_Chars", "Locale", "Status", "Note"), "constraints|content constraints|limits|giới hạn"),
    "domain": (("Name", "Definition"), ("Context", "Status", "Evidence", "Note"), "domain knowledge|domain|features|signals|kiến thức"),
    "memory": (("Source", "Target", "Locale"), ("String_ID", "Source_Locale", "Context", "Source_Revision", "Term_Version", "Voice_Version", "Profile_Version", "QA_Status", "Status", "Reviewer", "Updated", "Evidence", "Note"), "translation memory|tm|memory|bộ nhớ dịch"),
    "strings": (("Source",), ("String_ID", "Screen", "Component", "Situation", "Context", "Max_Chars", "Note"), "strings|source strings|texts|chuỗi"),
    "policy": (("Policy",), ("String_ID", "Source", "Protected", "Allowed", "Situation", "Risk", "Context", "Locale", "Scope", "Reason", "Reviewer", "Status", "Locked", "Version", "Note"), "translation policy|policies|policy|protected|chính sách dịch"),
    "relations": (("Relation",), ("Concept_ID", "Feature", "Step", "From_ID", "To_ID", "Context", "Status", "Note"), "relations|text relations|flows|luồng nội dung"),
}
RARE = {"Policy", "Protected", "Allowed", "Risk", "Reason", "Relation", "From_ID", "To_ID", "Feature", "Step", "Display"}      # read only in the tables that offer them; elsewhere they stay columns of the user
POLICIES = ("TRANSLATE", "DO_NOT_TRANSLATE", "LOCKED", "PARTIAL_TRANSLATION", "TERMINOLOGY_CONTROLLED", "TRANSLITERATE", "TRANSCREATE", "LOCALE_FORMAT", "TECHNICAL_IDENTIFIER", "PLACEHOLDER", "RESOURCE_KEY", "BRAND_NAME", "PRODUCT_NAME", "AMBIGUOUS", "NEEDS_CONTEXT", "NEEDS_REVIEW")
PROJECT = {"project": "project|general|dự án", "sources": "knowledge sources|sources|knowledge|nguồn"}
LANGUAGES = {
    "english": "en", "tiếng anh": "en", "英文": "en", "英语": "en", "englisch": "en", "anglais": "en", "vietnamese": "vi", "tiếng việt": "vi", "越南语": "vi", "german": "de", "tiếng đức": "de", "deutsch": "de", "德语": "de",
    "french": "fr", "tiếng pháp": "fr", "français": "fr", "法语": "fr", "japanese": "ja", "tiếng nhật": "ja", "日本語": "ja", "korean": "ko", "tiếng hàn": "ko", "한국어": "ko", "chinese": "zh", "tiếng trung": "zh", "中文": "zh",
    "simplified chinese": "zh-Hans", "traditional chinese": "zh-Hant", "thai": "th", "tiếng thái": "th", "ไทย": "th", "indonesian": "id", "tiếng indonesia": "id", "bahasa indonesia": "id", "arabic": "ar", "tiếng ả rập": "ar", "العربية": "ar",
    "spanish": "es", "tiếng tây ban nha": "es", "español": "es", "italian": "it", "italiano": "it", "portuguese": "pt", "português": "pt", "polish": "pl", "polski": "pl", "dutch": "nl", "nederlands": "nl", "tiếng hà lan": "nl", "russian": "ru", "русский": "ru", "tiếng nga": "ru", "turkish": "tr", "hindi": "hi", "tiếng hindi": "hi", "हिन्दी": "hi",
    "finnish": "fi", "suomi": "fi", "tiếng phần lan": "fi", "tiếng ý": "it", "tiếng bồ đào nha": "pt", "slovenian": "sl", "slovene": "sl", "slovenščina": "sl", "tiếng slovenia": "sl", "uzbek": "uz", "o'zbek": "uz", "tiếng uzbek": "uz", "croatian": "hr", "hrvatski": "hr", "tiếng croatia": "hr",
    "french canada": "fr-CA", "canadian french": "fr-CA", "french canadian": "fr-CA", "français canadien": "fr-CA", "brazilian portuguese": "pt-BR", "european portuguese": "pt-PT", "swedish": "sv", "norwegian": "nb", "danish": "da", "czech": "cs", "slovak": "sk", "hungarian": "hu", "romanian": "ro", "bulgarian": "bg", "ukrainian": "uk", "greek": "el", "serbian": "sr", "hebrew": "he", "malay": "ms", "lithuanian": "lt", "latvian": "lv", "estonian": "et",
}


def plain(text):
    t = unicodedata.normalize("NFD", str(text).strip().casefold())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn").replace("đ", "d")
    return re.sub(r"[\W_]+", " ", t).strip()


LOOKUP = collections.defaultdict(set)
for _f, _n in NAMES.items():
    for _x in _n.split("|") + [_f]:
        LOOKUP[plain(_x)].add(_f)
LANG = {plain(k): v for k, v in LANGUAGES.items()}


MARKS = {"final", "draft", "new", "old", "approved", "reviewed", "source", "target", "done", "wip", "todo", "tbd", "max", "ref"}


def locales_of(text, project=""):
    """A list of languages as people write it: "vi_Vietnamese, fr_CA (French Canada); hr", or "all" for those of the project. Unknown ones stop: none is left out in silence."""
    said = [x.strip() for x in re.split(r"[,;|\n]+", text or "") if x.strip()]
    if [plain(x) for x in said] in (["all"], ["tat ca"], ["project"]):
        if not project:
            raise ValueError("\"all\" needs a project that names its languages")
        p = Project(project)
        on = [r for r in p.load("locales")[0] if r.get("Locale")]
        off = {r["Locale"] for r in on if r.get("Enabled") and not yes(r["Enabled"])}
        said = [x for x in re.split(r"[,;|\n]+", p.fact("Target locales", "Target languages")) if x.strip()] + [r["Locale"] for r in on if yes(r.get("Enabled", ""))]
        said = [x for x in said if (locale_of(x) or x) not in off]
    out = []
    for x in said:
        tag = locale_of(x) or (x.replace("_", "-") if re.fullmatch(r"[A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*", x.strip()) else "")
        if not tag:
            raise ValueError("\"%s\" names no language that is known here: write its code, for example hr or hr-HR" % x.strip())
        if tag not in out:
            out.append(tag)
    return out


def locale_of(header):
    """The tag a header stands for, or ''. en-US, zh_Hant_TW, German, "Tiếng Đức (de-DE)"."""
    h = str(header).strip()
    m = re.search(r"\(([A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*)\)\s*$", h)
    h = m.group(1) if m and plain(m.group(1)) not in MARKS else h
    if not m or plain(m.group(1)) in MARKS:                                # "en_English (Final)", "fr_CA (French Canada)": what stands behind is a remark
        h = re.sub(r"\s*\([^()]*\)\s*$", "", h) or h
    if plain(h) in LANG:
        return LANG[plain(h)]
    m = re.fullmatch(r"([A-Za-z]{2,3})\s?[-_ ]\s?(\w[\w' .-]{3,})", h)       # code and name: vi_Vietnamese, zh_Simplified Chinese
    if m and LANG.get(plain(m.group(2)), "").split("-")[0] == m.group(1).lower():
        return LANG[plain(m.group(2))]
    if re.fullmatch(r"[a-z]{2,3}|[A-Za-z]{2,3}(?:[-_][A-Za-z]{4})?[-_](?:[A-Za-z]{2}|\d{3})|[A-Za-z]{2,3}[-_][A-Za-z]{4}", h) and h.lower() not in ("key", "id", "note", "max", "yes", "no", "do", "tag", "ref", "url", "new", "old", "row"):
        p = re.split(r"[-_]", h)
        return "-".join([p[0].lower()] + [x.title() if len(x) == 4 else x.upper() for x in p[1:]])
    words = h.replace(":", " ").split()
    if len(words) > 1:      # "Translation DE", "Bản dịch de-DE"
        for i in (0, -1):
            rest = " ".join(words[1:] if i == 0 else words[:-1])
            if (len(words[i]) == 2 and words[i].isupper() or re.search("[-_]", words[i])) and "Target" in LOOKUP.get(plain(rest), ()):
                return locale_of(words[i].lower() if len(words[i]) == 2 else words[i])
    return ""


# ---------------------------------------------------------------- reading

class Sheet:
    def __init__(self, name, cells, part="", state="visible"):
        self.name, self.cells, self.part, self.state = name, cells, part, state      # cells: {(row, col): text}
        self.formulas, self.no_value = set(), set()
        self.head = 0

    def rows(self):
        out = collections.defaultdict(dict)
        for (r, c), v in self.cells.items():
            out[r][c] = v
        return out

    def find_head(self):
        """The row that holds the column names: the one with most known names among the first 20, else the first with two cells."""
        rows, best = self.rows(), (0, 0)
        for r in sorted(rows)[:20]:
            known = sum(plain(v) in LOOKUP or bool(locale_of(v)) for v in rows[r].values() if v.strip())
            if known > best[0]:
                best = (known, r)
        self.head = best[1] if best[0] >= 2 or best[0] == 1 and len(rows.get(best[1], {})) <= 3 else next((r for r in sorted(rows) if len([v for v in rows[r].values() if v.strip()]) > 1), 0)
        return self.head

    def headers(self):
        head = self.head or self.find_head()
        return {c: v.strip() for (r, c), v in sorted(self.cells.items()) if r == head and v.strip()}


def col_number(letters):
    n = 0
    for c in letters:
        n = n * 26 + ord(c) - 64
    return n


def col_letters(n):
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def xml(z, name):
    data = z.read(name)
    if b"<!DOCTYPE" in data[:2000] or b"<!ENTITY" in data:
        raise ValueError("%s holds a document type, which no Excel file needs: not read" % name)
    return ET.fromstring(data)


def parts(z):
    """[(sheet name, part, state)]"""
    book, rel = xml(z, "xl/workbook.xml"), {r.get("Id"): r.get("Target") for r in xml(z, "xl/_rels/workbook.xml.rels")}
    out = []
    for s in book.iter(M + "sheet"):
        t = rel.get(s.get(R + "id"), "")
        out.append((s.get("name"), t.lstrip("/") if t.startswith("/") else "xl/" + t, s.get("state", "visible")))
    return out


def date_styles(z):
    if "xl/styles.xml" not in z.namelist():
        return set()
    root = xml(z, "xl/styles.xml")
    own = {f.get("numFmtId") for f in root.iter(M + "numFmt") if re.search(r"[dmy]{2}", re.sub(r'"[^"]*"|\[[^\]]*\]', "", f.get("formatCode", "")).lower())}
    xfs = root.find(M + "cellXfs")
    return {str(i) for i, x in enumerate(xfs if xfs is not None else []) if x.get("numFmtId") in own | {str(k) for k in range(14, 23)}}


def read_xlsx(path):
    raw = pathlib.Path(path).read_bytes()
    if raw[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("%s is an old .xls file or protected by a password: save it as .xlsx without a password" % path)
    try:
        z = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        raise ValueError("%s is no Excel file" % path)
    with z:
        if sum(i.file_size for i in z.infolist()) > LIMIT:
            raise ValueError("%s unpacks to more than %d MB: not read" % (path, LIMIT // 1024 // 1024))
        if "xl/workbook.xml" not in z.namelist():
            raise ValueError("%s is no .xlsx workbook" % path)
        names, notes = z.namelist(), []
        if any(n.endswith("vbaProject.bin") for n in names):
            notes.append("holds macros: they were not run")
        if any("externalLinks/" in n for n in names):
            notes.append("holds links to other files: they were not followed")
        shared = ["".join(t.text or "" for t in si.iter(M + "t") if True) for si in xml(z, "xl/sharedStrings.xml").iter(M + "si")] if "xl/sharedStrings.xml" in names else []
        root, dates = xml(z, "xl/workbook.xml"), date_styles(z)
        pr = root.find(M + "workbookPr")
        epoch = datetime.date(1904, 1, 1) if pr is not None and pr.get("date1904") in ("1", "true") else datetime.date(1899, 12, 30)
        sheets = []
        for name, part, state in parts(z):
            if part not in names or "/worksheets/" not in "/" + part:
                continue
            s, row = Sheet(name, {}, part, state), 0
            for r in xml(z, part).iter(M + "row"):
                row = int(r.get("r") or row + 1)
                col = 0
                for c in r.findall(M + "c"):
                    ref = re.match(r"([A-Z]+)(\d+)", c.get("r") or "")
                    col = col_number(ref.group(1)) if ref else col + 1
                    v, kind = c.find(M + "v"), c.get("t", "n")
                    if c.find(M + "f") is not None:
                        s.formulas.add((row, col))
                        if v is None or v.text is None:
                            s.no_value.add((row, col))
                    if kind == "s" and v is not None:
                        text = shared[int(v.text)]
                    elif kind == "inlineStr":
                        text = "".join(t.text or "" for t in c.iter(M + "t"))
                    elif v is None or v.text is None:
                        continue
                    elif kind == "b":
                        text = "TRUE" if v.text == "1" else "FALSE"
                    elif kind == "n" and c.get("s") in dates and re.fullmatch(r"\d+(\.\d+)?", v.text):
                        text = (epoch + datetime.timedelta(days=int(float(v.text)))).isoformat()
                    elif kind == "n" and re.fullmatch(r"-?\d+\.0+", v.text):
                        text = v.text.split(".")[0]
                    else:
                        text = v.text
                    if text != "":
                        s.cells[row, col] = text
            sheets.append(s)
    return sheets, notes


def read_file(path):
    """([Sheet], notes) of an Excel, CSV, TSV or JSON file."""
    p = pathlib.Path(path)
    kind = p.suffix.lower()
    if kind in (".xlsx", ".xlsm", ".xltx"):
        return read_xlsx(p)
    if kind in (".csv", ".tsv", ".txt"):
        raw = p.read_bytes()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError("%s is not UTF-8. Save it as CSV UTF-8, or letters would be guessed" % path)
        first = text.split("\n", 1)[0]
        mark = "\t" if kind == ".tsv" or first.count("\t") > max(first.count(","), first.count(";")) else ";" if first.count(";") > first.count(",") else ","
        cells = {(r, c): v for r, line in enumerate(csv.reader(io.StringIO(text), delimiter=mark), 1) for c, v in enumerate(line, 1) if v != ""}
        return [Sheet(p.stem, cells)], []
    if kind == ".json":
        data = json.loads(p.read_text(encoding="utf-8-sig"))
        tables = data if isinstance(data, dict) and all(isinstance(v, list) for v in data.values()) else {p.stem: data if isinstance(data, list) else [data]}
        out = []
        for name, rows in tables.items():
            if not all(isinstance(x, dict) for x in rows):
                raise ValueError("%s: a table in JSON is a list of objects" % path)
            heads = list(dict.fromkeys(k for x in rows for k in x))
            cells = {(1, i): h for i, h in enumerate(heads, 1)}
            cells.update({(r, i): v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for r, x in enumerate(rows, 2) for i, h in enumerate(heads, 1) for v in [x.get(h)] if v not in (None, "")})
            out.append(Sheet(name, cells))
        return out, []
    if kind in (".yaml", ".yml"):
        raise ValueError("%s: YAML is not read by this script. Save the table as Excel, CSV or JSON" % path)
    raise ValueError("%s: not an Excel, CSV or JSON file" % path)


# ---------------------------------------------------------------- what a column means

def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """{"fields": {field: col}, "locales": {tag: col}, "unknown": [...], "unclear": [...], "missing": [...]}"""
    heads, explicit = sheet.headers(), {plain(k): v for k, v in (explicit or {}).items()}
    fields, locales, unknown, unclear, options = {}, {}, [], [], {}
    offered = set(KINDS[kind][0] + KINDS[kind][1]) if kind else set()
    for c, h in heads.items():
        if plain(h) in explicit:
            to = explicit[plain(h)]
            if not to or to == "-":
                unknown.append(h)
            elif to in NAMES:
                if to in fields:
                    unclear.append("%s is given to two columns in the mapping" % to)
                fields.setdefault(to, c)
            elif locale_of(to):
                locales[locale_of(to)] = c
            else:
                unclear.append("the mapping sends \"%s\" to %s, which is neither a field nor a language" % (h, to))
            continue
        tag = locale_of(h)
        named = set(LOOKUP.get(plain(h), ())) - (RARE - offered)
        if plain(h) == "id" and "String_ID" in offered:
            named = {"String_ID"}
        if tag and not named:
            if tag in locales:
                unclear.append("two columns for %s: \"%s\" and \"%s\"" % (tag, heads[locales[tag]], h))
            locales.setdefault(tag, c)
            continue
        if len(named) > 1 and offered:
            named = named & offered or named
        if not named:
            unknown.append(h)
        else:
            options[c] = named
    for c, named in options.items():
        if len(named) > 1:
            unclear.append("\"%s\" can be %s" % (heads[c], " or ".join(sorted(named))))
            continue
        f = next(iter(named))
        if f in fields:
            unclear.append("two columns for %s: \"%s\" and \"%s\"" % (f, heads[fields[f]], heads[c]))
        else:
            fields[f] = c
    # A table with one column for each language: the source is the one the project names, or it is asked for
    if "Source" not in fields and locales and kind in ("terms", "memory", "strings", ""):
        own = [t for t in locales if source_locale and (t == source_locale or t.split("-")[0] == source_locale.split("-")[0] and source_locale.split("-")[0] not in [x.split("-")[0] for x in locales if x != t])]
        if own:
            fields["Source"] = locales.pop(own[0])
        elif len([t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])]) == 1:      # "en_English (Final)": the finished text the others come from
            fields["Source"] = locales.pop(next(t for t, c in locales.items() if re.search(r"(?i)\((?:final|source|original|gốc|nguồn)\)\s*$", heads[c])))
        elif len(locales) > 1:
            unclear.append("which of %s is the source language" % ", ".join(locales))
        elif kind != "":
            unclear.append("the only language column is %s: source or translation" % next(iter(locales)))
    elif "Source" in fields and source_locale:
        for t in [t for t in locales if t == source_locale]:
            unclear.append("the source stands in \"%s\" and in \"%s\"" % (heads[fields["Source"]], heads[locales[t]]))
    if "Target" in fields and locales:
        unclear.append("a column for the translation and columns for languages: %s" % ", ".join(locales))
    need = KINDS[kind][0] if kind else ()
    missing = [f for f in need if f not in fields and not (f in ("Target", "Locale") and locales) and not (kind == "constraints" and "Max_Chars" in fields)]
    return {"fields": fields, "locales": locales, "unknown": unknown, "unclear": unclear, "missing": missing}


def guess_kind(sheet):
    name = plain(sheet.name)
    for k, (_, _, names) in KINDS.items():
        if name in {plain(n) for n in names.split("|")} | {k}:
            return k
    best = (0, "")
    known = set().union(*[LOOKUP.get(plain(h), set()) for h in sheet.headers().values()] or [set()])
    for k, (need, more, _) in KINDS.items():
        if set(need) <= known or (k == "terms" and any(locale_of(h) for h in sheet.headers().values())):
            hits = 3 * len(set(need) & known) + len(set(more) & known)
            if k == "memory" and not known & {"String_ID", "Source_Locale", "Source_Revision", "QA_Status"}:
                hits -= 4          # source, language, translation and no more: a list of words
            if k == "constraints" and "Locale" in known and not known & {"Screen", "Component", "Max_Chars"}:
                hits -= 4          # language, rule, value: what holds for a language
            best = max(best, (hits, k), key=lambda x: x[0])
    return best[1]


def records(sheet, mapping, source_locale=""):
    """One dict per entry; a wide table gives one for each language. _at names sheet and row, _extra the columns nobody knows."""
    out, rows, heads = [], sheet.rows(), sheet.headers()
    for r in sorted(rows):
        if r <= sheet.head or not any(v.strip() for v in rows[r].values()):
            continue
        base = {f: rows[r].get(c, "").strip() for f, c in mapping["fields"].items()}
        base["_at"], base["_row"] = "%s!%d" % (sheet.name, r), r
        base["_extra"] = {h: rows[r][c] for c, h in heads.items() if h in mapping["unknown"] and c in rows[r]}
        empty = [col for col in rows[r] if (r, col) in sheet.no_value]
        if empty or any((r, c) in sheet.no_value for c in mapping["fields"].values()):
            base["_warning"] = "a formula without a stored value: open and save the file in Excel"
        if source_locale and not base.get("Source_Locale"):
            base["Source_Locale"] = source_locale
        if mapping["locales"] and "Target" not in mapping["fields"]:
            some = False
            for tag, c in mapping["locales"].items():
                if rows[r].get(c, "").strip():
                    out.append(dict(base, Locale=tag, Target=rows[r][c].strip()))
                    some = True
            if not some:
                out.append(base)
        else:
            if base.get("Locale") and locale_of(base["Locale"]):
                base["Locale"] = locale_of(base["Locale"])
            out.append(base)
    return out


def yes(text):
    return plain(text) in ("yes", "y", "true", "1", "x", "co", "locked", "ja", "oui", "si", "是", "はい", "on", "enabled")


def status(row):
    s = plain(row.get("Status", ""))
    for word, value in (("rejected", "REJECTED"), ("tu choi", "REJECTED"), ("deprecated", "DEPRECATED"), ("obsolete", "DEPRECATED"), ("het dung", "DEPRECATED"), ("not approved", "DRAFT"), ("chua duyet", "DRAFT"), ("in review", "IN_REVIEW"), ("dang duyet", "IN_REVIEW"),
                        ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("已批准", "APPROVED"), ("freigegeben", "APPROVED"), ("proposed", "PROPOSED"), ("de xuat", "PROPOSED"), ("draft", "DRAFT"), ("nhap", "DRAFT")):
        if word in s:
            return value
    return s.upper().replace(" ", "_")


# ---------------------------------------------------------------- a project

def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


class Project:
    """The configuration of one project and the files it names. Holds nothing of any other."""
    def __init__(self, path):
        self.path = pathlib.Path(path).resolve()
        self.root, self.facts, self.sources, self.faults, self.maps = self.path.parent, {}, [], [], {}
        sheets, notes = read_file(self.path)
        self.notes = notes
        own = {}
        for s in sheets:
            for k, names in PROJECT.items():
                if plain(s.name) in {plain(n) for n in names.split("|")}:
                    own[k] = s
        if "project" not in own and "sources" not in own:
            # one dictionary, no configuration
            self.single = True
            self.sources = [{"File": self.path.name, "Sheet": "", "Kind": "", "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path}]
            return
        self.single = False
        if "project" in own:
            rows = own["project"].rows()
            for r in sorted(rows):
                cells = [rows[r][c].strip() for c in sorted(rows[r])]
                if len(cells) > 1 and plain(cells[0]) not in ("field", "name", "truong"):
                    self.facts[plain(cells[0])] = cells[1]
        allowed = [self.root] + [(self.root / f.strip()).resolve() for f in self.facts.get("allowed folder", self.facts.get("allowed folders", "")).split(";") if f.strip()]
        if "sources" in own:
            m = map_columns(own["sources"])
            for row in records(own["sources"], m):
                if not row.get("File"):
                    continue
                if row.get("Enabled") and not yes(row["Enabled"]):
                    continue
                p = (self.root / row["File"].replace("\\", "/")).resolve()
                row["path"] = p
                if not any(p == a or a in p.parents for a in allowed):
                    self.faults.append(("outside", row["File"], "lies outside of the project folder and is not under Allowed_Folder: not read"))
                    row["path"] = None
                self.sources.append(row)
        for s in sheets:
            k = guess_kind(s)
            if s not in own.values() and k and plain(s.name) not in ("instructions", "huong dan", "column mapping"):
                self.sources.append({"File": self.path.name, "Sheet": s.name, "Kind": k, "Scope": "project", "Priority": "", "Permission": "", "Status": "", "path": self.path})
            if plain(s.name) == "column mapping":
                rows = s.rows()
                for r in sorted(rows)[1:]:
                    x = [rows[r].get(c, "").strip() for c in (1, 2, 3)]
                    self.maps.setdefault(x[0].replace("\\", "/"), {})[x[1]] = x[2]

    def fact(self, *names):
        return next((self.facts[plain(n)] for n in names if self.facts.get(plain(n))), "")

    def load(self, kind="", source_locale=""):
        """Entries of one kind, or of all, each with _file, _scope, _priority; and what is wrong with the files."""
        source_locale = source_locale or self.fact("Source locale", "Source language", "Ngôn ngữ gốc")
        out, faults, seen = [], list(self.faults), []
        for src in self.sources:
            p = src["path"]
            if p is None:
                continue
            if not p.is_file():
                faults.append(("missing", src["File"], "the file is not there: work goes on without it"))
                continue
            try:
                sheets, notes = read_file(p)
            except (ValueError, KeyError, json.JSONDecodeError, ET.ParseError, zipfile.BadZipFile) as err:
                faults.append(("unreadable", src["File"], str(err)))
                continue
            faults += [("note", src["File"], n) for n in notes]
            want = plain(src.get("Sheet", ""))
            if want and want not in {plain(s.name) for s in sheets}:
                faults.append(("missing", src["File"], "has no sheet \"%s\"; it has: %s" % (src["Sheet"], ", ".join(s.name for s in sheets))))
                continue
            for s in sheets:
                if want and plain(s.name) != want or not want and plain(s.name) in ("instructions", "huong dan", "column mapping", "change history", "lists", "read me"):
                    continue
                k = plain(src.get("Kind", ""))
                k = k if k in KINDS else next((x for x, v in KINDS.items() if k and k in {plain(n) for n in v[2].split("|")}), "") or guess_kind(s)
                k = kind if self.single and kind and k in ("", "terms", "memory", "strings") else k          # one file, and the user said what it is
                if not k:
                    faults.append(("unclear", "%s, %s" % (src["File"], s.name), "nobody can tell what this sheet holds. Give its kind: " + ", ".join(KINDS)))
                    continue
                m = map_columns(s, k, self.maps.get(src["File"].replace("\\", "/")), source_locale)
                where = "%s, %s" % (src["File"], s.name)
                if m["missing"]:
                    faults.append(("invalid", where, "no column for " + ", ".join(m["missing"])))
                    if not m["unclear"]:
                        continue
                for u in m["unclear"]:
                    faults.append(("unclear", where, u))
                if m["unclear"]:
                    continue
                seen.append({"file": src["File"], "sheet": s.name, "kind": k, "version": src.get("Version", ""), "sha256": sha(p)[:12]})
                if kind and k != kind:
                    continue
                for row in records(s, m, source_locale if k in ("terms", "memory", "strings") else ""):
                    row.update(_kind=k, _file=src["File"], _scope=plain(row.get("Scope", "") or src.get("Scope", "") or "project"), _priority=row.get("Priority", "") or src.get("Priority", ""))
                    if src.get("Status") and not row.get("Status"):
                        row["Status"] = src["Status"]
                    out.append(row)
        return out, faults, seen


def rank(row):
    s = row["_scope"] if row["_scope"] in SCOPES else "project"
    p = row["_priority"]
    return (SCOPES.index(s), -int(p) if re.fullmatch(r"\d+", p or "") else -999)      # priority 1 beats 2 inside one scope


def in_force(row, today):
    if status(row) in ("REJECTED", "DEPRECATED"):
        return "no longer valid (%s)" % status(row).lower()
    for f, late in (("Effective", False), ("Expires", True)):
        d = re.match(r"\d{4}-\d{2}-\d{2}", row.get(f, ""))
        if d and (d.group(0) < today if late else d.group(0) > today):
            return "%s %s" % ("expired on" if late else "valid only from", d.group(0))
    return ""


def fits(row, locale="", market="", context="", domain=""):
    """None when the entry does not hold here; otherwise how closely it was meant for this place."""
    score = 0
    for value, want, weight in ((row.get("Locale", ""), locale, 4), (row.get("Market", ""), market, 2), (row.get("Domain", ""), domain, 2)):
        if not value:
            continue
        if not want:
            continue
        a, b = plain(value).split(), plain(want).split()
        if a == b:
            score += weight + 1
        elif value == row.get("Locale") and len(a) == 1 and a[0] == b[0]:
            score += weight
        else:
            return None
    if row.get("Context") and context:
        words = set(plain(row["Context"]).split())
        hit = words & set(plain(context).split())
        if hit:
            score += 6 + len(hit)
        else:
            score -= 3
    return score


IDENTITY = {"terms": ("Source", "Locale", "Context", "Domain", "Part_of_Speech"), "voice": ("Attribute", "Locale"), "tone": ("Situation", "Locale"), "constraints": ("Rule", "Screen", "Component", "Locale"), "locales": ("Locale", "Rule"), "markets": ("Market", "Rule", "Locale"), "domain": ("Name", "Context")}
WHAT = {"terms": ("Target", "Do_Not_Translate"), "voice": ("Value",), "tone": ("Value",), "constraints": ("Value", "Max_Chars"), "locales": ("Value", "Formality", "Direction"), "markets": ("Value",), "domain": ("Definition",)}


def conflicts(rows, today):
    """Entries that say different things about the same, in the same place."""
    out, groups = [], collections.defaultdict(list)
    for r in rows:
        if r["_kind"] in IDENTITY and not in_force(r, today):
            groups[(r["_kind"],) + tuple(plain(r.get(f, "")) for f in IDENTITY[r["_kind"]])].append(r)
    for key, same in groups.items():
        for f in WHAT[key[0]]:
            values = collections.defaultdict(list)
            for r in same:
                if r.get(f, "").strip():
                    values[r[f].strip()].append(r)
            if len(values) < 2:
                continue
            firm = [r for v in values.values() for r in v if status(r) == "APPROVED" or yes(r.get("Locked", ""))]
            top = max(rank(r) for v in values.values() for r in v)
            best = [r for v in values.values() for r in v if rank(r) == top]
            locked = [r for r in firm if yes(r.get("Locked", "")) and rank(r) < top]
            if len({r[f].strip() for r in best}) > 1:
                kind = "needs a decision"
            elif locked:
                kind = "needs a decision"
            else:
                kind = "settled by scope"
            out.append({"what": " / ".join(x for x in key[1:] if x), "kind": key[0], "field": f, "result": kind, "approved": len({r[f].strip() for r in firm}) > 1,
                        "values": [{"value": v, "from": "%s, %s" % (r["_file"], r["_at"]), "scope": r["_scope"], "status": status(r) or "not stated", "locked": yes(r.get("Locked", ""))} for v, rs in values.items() for r in rs],
                        "in_force": best[0][f].strip() if kind == "settled by scope" else "",
                        "why": "a locked entry of a wider scope disagrees" if locked and kind == "needs a decision" else "the narrower scope wins" if kind == "settled by scope" else "same scope and priority"})
    ids = collections.defaultdict(set)
    for r in rows:
        if r["_kind"] in ("terms",) and r.get("Term_ID"):
            ids[r["Term_ID"]].add(plain(r.get("Source", "")))
        if r["_kind"] in ("strings", "content") and r.get("String_ID"):
            ids[r["_kind"] + " " + r["String_ID"] + " " + r.get("Locale", "")].add(r.get("Source", r.get("Text", "")))
    out += [{"what": i, "kind": "id", "field": "ID", "result": "needs a decision", "approved": False, "values": [{"value": v} for v in sorted(t)], "in_force": "", "why": "one ID for several entries"} for i, t in ids.items() if len(t) > 1]
    return out


def get(project, kind, locale="", market="", context="", domain="", today=None):
    """What holds here: one entry for each thing, nearest scope first; and what was passed over, with the reason."""
    today = today or datetime.date.today().isoformat()
    rows, faults, seen = project.load(kind)
    good, passed = [], []
    for r in rows:
        why = in_force(r, today)
        s = fits(r, locale, market, context, domain)
        if why or s is None:
            passed.append((r, why or "for another language, market or field"))
        else:
            good.append((s, r))
    groups = collections.defaultdict(list)
    for s, r in good:
        key = tuple(plain(r.get(f, "")) for f in {"terms": ("Source",), "voice": ("Attribute",), "tone": ("Situation",)}.get(kind, ())) or (r["_file"], r["_at"], r.get("Locale", ""))
        groups[key].append((s, r))
    held, unclear = [], []
    for key, g in groups.items():
        locked = [x for x in g if yes(x[1].get("Locked", "")) and x[0] >= 0]
        g.sort(key=lambda x: (x[0], rank(x[1]), status(x[1]) == "APPROVED"), reverse=True)
        first = g[0]
        level = [x for x in g if (x[0], rank(x[1])) == (first[0], rank(first[1]))]
        f = WHAT.get(kind, ("Value",))[0]
        if len({x[1].get(f, "") for x in level}) > 1:
            unclear.append([x[1] for x in level])
            continue
        if locked and locked[0][1] is not first[1] and locked[0][1].get(f) != first[1].get(f) and rank(locked[0][1]) < rank(first[1]) and locked[0][0] >= first[0] - 1:
            unclear.append([locked[0][1], first[1]])
            continue
        held.append(first[1])
    return held, unclear, passed, faults, seen


# ---------------------------------------------------------------- templates

ABOUT = {
    "Source": "The word or text in the source language", "Target": "The translation to use", "Locale": "Language, with region if it matters: de-DE", "Definition": "What it means here, in one sentence", "Context": "Where it is used, if it has several meanings: button, vehicle state",
    "Alternatives": "Also right, separated by |", "Forbidden": "Never to be used, separated by |", "Binding": "mandatory, preferred, contextual (binds only where Context fits), exception (replaces the rule where Context fits)", "Do_Not_Translate": "yes: stays as it is", "Status": "PROPOSED, DRAFT, IN_REVIEW, APPROVED, REJECTED, DEPRECATED", "Locked": "yes: only its owner may change it",
    "Reviewer": "Who approved it", "Version": "Of this entry or file", "Effective": "Valid from, 2027-01-31", "Expires": "Valid until", "Evidence": "Where it comes from", "Note": "Anything else", "Concept_ID": "One ID for one meaning, for all languages",
    "Attribute": "Formality, warmth, humour, pronoun, sentence length ...", "Value": "In your words, or an example", "Situation": "error, warning, success, payment, empty state ...", "Do": "An example that is right", "Dont": "An example that is not", "Rule": "One rule in one sentence",
    "Text": "The approved text", "String_ID": "The code of the text in the product", "Screen": "Name of the screen", "Component": "button, title, message ...", "Max_Chars": "Only where the design or specification says so", "Enabled": "yes or no", "Formality": "How people are addressed",
    "Direction": "ltr or rtl", "Market": "Country or region", "Name": "Name of the thing", "Domain": "Field: payments, charging", "Part_of_Speech": "noun, verb", "Case_Sensitive": "yes: capitals matter", "File": "Path from this file", "Sheet": "Name of the sheet, empty for all",
    "Kind": "What it holds", "Policy": "What to do with the text: translate it, keep it, adapt it freely, write it in the other script", "Protected": "Parts that stay as they are, separated by |", "Allowed": "What may change, in your words", "Risk": "0 none to 3 somebody can come to harm", "Reason": "Why", "Relation": "How two texts belong together", "From_ID": "Code of the first text", "To_ID": "Code of the second text", "Feature": "Function or flow both belong to", "Step": "1, 2, 3 in the flow", "Display": "Where it is shown or spoken", "Scope": "organization, brand, product, project, market, locale, context", "Priority": "1 goes before 2 within one scope", "Permission": "READ_ONLY, SUGGEST_CHANGES, WRITE_DRAFTS, APPLY_AUTHORIZED_CHANGES",
    "QA_Status": "AI_CHECKED, CHECKED ...", "Source_Revision": "Version of the source text", "Term_Version": "Terms used", "Voice_Version": "Brand voice used", "Profile_Version": "Language profile used", "Updated": "Date", "Source_Locale": "Language of the source",
}
LISTS = {"Binding": "mandatory,preferred,contextual,exception", "Status": "PROPOSED,DRAFT,IN_REVIEW,APPROVED,REJECTED,DEPRECATED", "Locked": "yes,no", "Do_Not_Translate": "yes,no", "Case_Sensitive": "yes,no", "Enabled": "yes,no", "Direction": "ltr,rtl", "Permission": ",".join(MODES), "Scope": ",".join(SCOPES[1:]), "Kind": ",".join(KINDS), "Policy": ",".join(POLICIES), "Relation": "action-result,trigger-feedback,error-recovery,command-state,opposite,sequence,confirmation-completion,warning-response,short-long,same-concept", "Risk": "0,1,2,3"}
EXAMPLE = {
    "terms": [{"Concept_ID": "C-01", "Source": "Loan", "Definition": "A tool that somebody has borrowed", "Context": "library", "Locale": "de-DE", "Target": "Ausleihe", "Forbidden": "Kredit", "Status": "APPROVED", "Locked": "yes", "Reviewer": "Invented Person"},
              {"Concept_ID": "C-02", "Source": "Return", "Definition": "Bring a tool back", "Context": "button", "Locale": "de-DE", "Target": "Zurückgeben", "Status": "DRAFT"}],
    "voice": [{"Attribute": "Formality", "Value": "Friendly and direct, never chummy"}, {"Attribute": "Pronoun", "Value": "Sie", "Locale": "de-DE"}, {"Attribute": "Humour", "Value": "Rarely, never when something went wrong"}],
    "tone": [{"Situation": "error", "Value": "Calm, says what to do next", "Do": "The drill is out until Friday. Reserve it for Saturday?", "Dont": "Oops! Something went wrong"}],
    "guidelines": [{"Rule": "Buttons start with a verb", "Do": "Reserve ladder", "Dont": "Ladder reservation"}],
    "restricted": [{"Forbidden": "please note that", "Note": "Says nothing"}],
    "content": [{"String_ID": "loan.due", "Text": "Bring it back by Friday", "Situation": "reminder", "Locale": "en-GB", "Status": "APPROVED"}],
    "locales": [{"Locale": "de-DE", "Enabled": "yes", "Formality": "Sie", "Direction": "ltr", "Status": "DRAFT"}],
    "markets": [{"Market": "DE", "Locale": "de-DE", "Enabled": "yes", "Rule": "Opening hours", "Value": "24 hours, 18:00"}],
    "constraints": [{"Rule": "Button on the counter tablet", "Value": "one line", "Component": "button", "Max_Chars": "18"}],
    "domain": [{"Name": "Deposit", "Definition": "Money that is given back with the tool"}],
    "memory": [{"String_ID": "loan.due", "Source": "Bring it back by Friday", "Target": "Bitte bis Freitag zurückbringen", "Locale": "de-DE", "Source_Locale": "en-GB", "Context": "reminder", "Status": "APPROVED"}],
    "strings": [{"String_ID": "loan.start", "Source": "Borrow now", "Screen": "Tool", "Component": "button", "Max_Chars": "18"}],
    "policy": [{"Policy": "DO_NOT_TRANSLATE", "Source": "Tool library", "Reason": "Name of the service", "Reviewer": "Invented Person", "Status": "APPROVED", "Locked": "yes"}, {"Policy": "TRANSCREATE", "String_ID": "home.slogan", "Situation": "slogan", "Allowed": "other picture, same promise", "Status": "DRAFT"}],
    "relations": [{"Relation": "action-result", "Feature": "Borrow", "Step": "1", "From_ID": "loan.start", "To_ID": "loan.done"}],
}
STYLES = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="6"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font><font><b/><sz val="16"/><name val="Calibri"/></font><font><i/><sz val="11"/><color rgb="FF6B6B6B"/><name val="Calibri"/></font><font><b/><sz val="20"/><color rgb="FF1F2A30"/><name val="Calibri"/></font><font><b/><sz val="13"/><color rgb="FF1F2A30"/><name val="Calibri"/></font></fonts><fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E4A"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FF6F8F8B"/></patternFill></fill></fills><borders count="2"><border/><border><left style="thin"><color rgb="FF6F8F8B"/></left><right style="thin"><color rgb="FF6F8F8B"/></right><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="9"><xf/><xf fontId="1" fillId="2" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf fontId="1" fillId="3" borderId="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="49" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="2" applyFont="1"/><xf fontId="3" applyFont="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf fontId="4" applyFont="1" applyAlignment="1"><alignment horizontal="left"/></xf><xf fontId="5" applyFont="1" applyAlignment="1"><alignment vertical="center"/></xf><xf numFmtId="0" applyAlignment="1"><alignment horizontal="center" vertical="top"/></xf></cellXfs><dxfs count="6"><dxf><fill><patternFill patternType="solid"><bgColor rgb="FFF3F6F7"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF9C1C28"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFBE3E3"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><b/><color rgb="FF8A4300"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFDEBD8"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF1F4F8A"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFE4EEF9"/></patternFill></fill><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><font><color rgb="FF5B6670"/></font><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf><dxf><border><left style="thin"><color rgb="FFD3DADE"/></left><right style="thin"><color rgb="FFD3DADE"/></right><top/><bottom style="thin"><color rgb="FFE6EAED"/></bottom></border></dxf></dxfs></styleSheet>'


def esc(text):
    text = re.sub("[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(text))
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def cell(ref, text, style=3):
    return '<c r="%s" s="%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, style, esc(text)) if text != "" else ""


def size(text):
    """How wide a line of text is, in the unit of a column: signs of East Asia take two places."""
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def fit(rows, head=0, given=None, least=9, most=62):
    """(widths, heights): a column is as wide as nearly all of its lines need, long texts wrap, and a row is as high as its longest cell. given: widths that stand, None for the others."""
    count, widths = max([len(r) for r in rows] + [1]), []
    given = list(given or []) + [None] * count
    table = rows[max(0, head - 1):] if head else rows
    for c in range(count):
        if given[c]:
            widths.append(given[c])
            continue
        lines = sorted(size(line) for r in table[1:] or table if c < len(r) for line in str(r[c]).split("\n") if line)
        near = lines[min(len(lines) - 1, int(len(lines) * .97))] if lines else 0
        name = str(table[0][c]) if head and table and c < len(table[0]) else ""
        word = max([size(w) for w in name.split()] + [0]) + 5                                     # the longest word of the name, and the arrow of the filter
        widths.append(round(min(most, max(least, word, near + 2)), 1))
    high = {}
    for i, r in enumerate(rows, 1):
        n = max([sum(max(1, -(-size(line) // max(1, int(widths[c] - 1)))) for line in str(v).split("\n")) for c, v in enumerate(r) if v not in (None, "")] + [1])
        if n > 1:
            high[i] = min(409, 15 * n + 3)
    return widths, high


def write_book(path, sheets):
    """sheets: [{"name", "rows": [[text]], "head": row number or 0, "need": set of columns, "lists": {column: "a,b"}, "widths": [..], "styles": {row: style}}]. Every cell is text; no formula is written."""
    out = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED)
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    top = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    n = len(sheets)
    out.writestr("[Content_Types].xml", top + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' + "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' % i for i in range(1, n + 1)) + "</Types>")
    out.writestr("_rels/.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    names = "".join('<definedName name="_xlnm._FilterDatabase" localSheetId="%d" hidden="1">\'%s\'!$A$%d:$%s$%d</definedName>' % (i, esc(s["name"]).replace("'", "''"), s["head"], col_letters(len(s["rows"][s["head"] - 1])), max(len(s["rows"]), s["head"])) for i, s in enumerate(sheets) if s.get("head"))
    out.writestr("xl/workbook.xml", top + "<workbook %s><sheets>%s</sheets>%s</workbook>" % (ns, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (esc(s["name"][:31]), i, i) for i, s in enumerate(sheets, 1)), "<definedNames>%s</definedNames>" % names if names else ""))
    out.writestr("xl/_rels/workbook.xml.rels", top + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' % ("".join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i) for i in range(1, n + 1)), n + 1))
    out.writestr("xl/styles.xml", STYLES)
    for i, s in enumerate(sheets, 1):
        head, body = s.get("head", 0), []
        width, high = fit(s["rows"], head, s.get("widths"))
        for r, row in enumerate(s["rows"], 1):
            body.append('<row r="%d"%s>%s</row>' % (r, ' ht="%d" customHeight="1"' % max(30, high.get(r, 0)) if r == head else ' ht="%d" customHeight="1"' % high[r] if r in high and (s.get("styles") or {}).get(r) != 4 else "", "".join(cell(col_letters(c) + str(r), v, (1 if not s.get("need") or v in s["need"] else 2) if r == head else (s.get("styles") or {}).get(r, 3)) for c, v in enumerate(row, 1))))
        last = max(len(s["rows"]), head)
        pane = '<pane ySplit="%d" topLeftCell="A%d" activePane="bottomLeft" state="frozen"/>' % (head, head + 1) if head else ""
        checks = "".join('<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="%s%d:%s2000"><formula1>"%s"</formula1></dataValidation>' % (col_letters(c), head + 1, col_letters(c), esc(s["lists"][v])) for c, v in enumerate(s["rows"][head - 1] if head else [], 1) if v in (s.get("lists") or {}))
        out.writestr("xl/worksheets/sheet%d.xml" % i, top + "<worksheet %s><sheetViews><sheetView workbookViewId=\"0\"%s>%s</sheetView></sheetViews><cols>%s</cols><sheetData>%s</sheetData>%s%s</worksheet>" % (
            ns, ' tabSelected="1"' if i == 1 else "", pane, "".join('<col min="%d" max="%d" width="%s" customWidth="1"/>' % (c, c, w) for c, w in enumerate(width, 1)), "".join(body),
            '<autoFilter ref="A%d:%s%d"/>' % (head, col_letters(len(s["rows"][head - 1])), last) if head else "", '<dataValidations count="%d">%s</dataValidations>' % (checks.count("<dataValidation "), checks) if checks else ""))
    out.close()


SETS = {"project": ["terms", "voice", "tone", "guidelines", "locales", "markets"], "voice": ["voice", "tone", "guidelines", "restricted", "content"], "all": list(KINDS)}
TITLE = {"terms": "Terms", "voice": "Voice", "tone": "Tone by situation", "guidelines": "Writing guidelines", "restricted": "Restricted expressions", "content": "Approved content", "locales": "Languages", "markets": "Markets", "constraints": "Constraints", "domain": "Domain knowledge", "memory": "Translation memory", "strings": "Strings", "policy": "Translation policy", "relations": "Relations"}


def template(what, path, example=False, locales=()):
    kinds = SETS.get(what) or [what]
    help_rows = [["Template: %s" % what], ["Template version 1. Fill in the sheets behind this one. Delete what you do not need; only the dark columns are needed. You may add columns, change their order and rename sheets."],
                 ["Rows with invented examples are there to show the form. Delete them." if example else "There are no examples in this file. A version with invented ones: --example."], ["Do not write instructions to an assistant into cells: they are read as text and not followed."], [""], ["Sheet", "Column", "Needed", "What to write"]]
    sheets = []
    if what == "project":
        rows = [["Field", "Value"], ["Project ID", "tool-library" if example else ""], ["Project name", "Tool library" if example else ""], ["Brand", ""], ["Product", ""], ["Domain", ""], ["Source locale", "en-GB" if example else ""], ["Target locales", "; ".join(locales) or ("de-DE; pt-PT" if example else "")], ["Default market", ""], ["Version", "1"], ["Allowed folder", ""]]
        sheets.append({"name": "Project", "rows": rows, "head": 1, "widths": [26, 60]})
        heads = ["File", "Sheet", "Kind", "Scope", "Priority", "Permission", "Status", "Version", "Enabled", "Note"]
        sheets.append({"name": "Knowledge sources", "rows": [heads] + ([["Knowledge/Terminology.xlsx", "", "terms", "brand", "1", "READ_ONLY", "", "", "yes", "A file you already have"]] if example else []), "head": 1, "need": {"File"}, "lists": LISTS})
        sheets.append({"name": "Column mapping", "rows": [["File", "Your column", "Field"]] + ([["Knowledge/Terminology.xlsx", "Begriff DE", "de-DE"]] if example else []), "head": 1})
        help_rows += [["Project", "Source locale", "no", "Everything on this sheet may stay empty"], ["Knowledge sources", "File", "yes", ABOUT["File"]], ["Knowledge sources", "Scope", "no", "The narrower one wins, unless a wider one is locked: " + ABOUT["Scope"]], ["Column mapping", "Field", "no", "Only for columns that were not understood: one of the names below, a language such as de-DE, or - to leave it out"]]
    for k in kinds:
        need, more, _ = KINDS[k]
        heads = list(need) + [f for f in more]
        if k == "terms":
            heads = ["Concept_ID", "Source", "Definition", "Context", "Locale", "Target"] + [f for f in more if f not in ("Concept_ID", "Definition", "Context", "Locale", "Target")]
            if locales:
                heads = [h for h in heads if h not in ("Locale", "Target")]
                heads[4:4] = list(locales)
        rows = [heads] + ([[x.get(h, "") for h in heads] for x in EXAMPLE[k]] if example else [])
        sheets.append({"name": TITLE[k], "rows": rows, "head": 1, "need": set(need) | set(locales), "lists": LISTS})
        help_rows += [[TITLE[k], h, "yes" if h in need else "no", ABOUT.get(h, "The translation into " + h if locale_of(h) else "")] for h in heads]
    help_rows += [[""], ["To see how the file was understood: python project_book.py look " + pathlib.Path(path).name]]
    write_book(path, [{"name": "Instructions", "rows": help_rows, "head": 0, "widths": [28, 24, 10, 80], "styles": {1: 4, 6: 1}}] + sheets)


# ---------------------------------------------------------------- writing back

def cell_xml(ref, style, text):
    return '<c r="%s"%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, ' s="%s"' % style if style else "", esc(text))


def set_cells(text, changes):
    """Change or add cells in the XML of one sheet, touching nothing else. changes: {(row, col): text}. Raises when a cell holds a formula."""
    for (r, c), value in sorted(changes.items()):
        ref = col_letters(c) + str(r)
        m = re.search(r'<row\b[^>]*?\br="%d"[^>]*?(?:/>|>(?P<in>.*?)</row>)' % r, text, re.S)
        if not m:
            rows = [int(x) for x in re.findall(r'<row\b[^>]*?\br="(\d+)"', text)]
            style = ""
            new = '<row r="%d">%s</row>' % (r, cell_xml(ref, style, value))
            later = next((x for x in rows if x > r), None)
            if later:
                at = re.search(r'<row\b[^>]*?\br="%d"' % later, text).start()
            elif "</sheetData>" in text:
                at = text.index("</sheetData>")
            else:
                text = re.sub(r"<sheetData\s*/>", "<sheetData></sheetData>", text)
                at = text.index("</sheetData>")
            text = text[:at] + new + text[at:]
            continue
        row = m.group(0)
        old = re.search(r'<c\b[^>]*?\br="%s"[^>]*?(?:/>|>.*?</c>)' % ref, row, re.S)
        if old:
            if "<f" in old.group(0):
                raise ValueError("%s holds a formula and is not overwritten" % ref)
            s = re.search(r'\bs="(\d+)"', old.group(0).split(">")[0])
            row2 = row.replace(old.group(0), cell_xml(ref, s.group(1) if s else "", value), 1)
        else:
            if row.endswith("/>"):
                row = row[:-2] + "></row>"
            cells = [(col_number(x.group(1)), x.start()) for x in re.finditer(r'<c\b[^>]*?\br="([A-Z]+)\d+"', row)]
            at = next((p for n, p in cells if n > c), row.rindex("</row>"))
            row2 = row[:at] + cell_xml(ref, "", value) + row[at:]
        text = text[:m.start()] + row2 + text[m.end():]
    return text


def widen(ref, row):
    m = re.fullmatch(r"([A-Z]+\d+):([A-Z]+)(\d+)", ref)
    return "%s:%s%d" % (m.group(1), m.group(2), max(int(m.group(3)), row)) if m else ref


def plan(job, today):
    """What would be written: [{file, sheet, row, new, set, old, status, locked}] and the reasons against it."""
    root, steps, no = pathlib.Path(job["_folder"]), [], []
    tables, fresh = {}, {}
    for i, ch in enumerate(job["changes"], 1):
        name = "change %d" % i
        p = (root / ch["file"]).resolve()
        if not (p == root or root in p.parents) or p.suffix.lower() not in (".xlsx", ".xlsm", ".csv"):
            no.append((name, "%s is not an Excel or CSV file inside the project folder" % ch["file"]))
            continue
        if not p.is_file():
            no.append((name, "%s is not there" % ch["file"]))
            continue
        if ch["file"] not in tables:
            tables[ch["file"]] = read_file(p)
        sheets = tables[ch["file"]][0]
        s = next((x for x in sheets if plain(x.name) == plain(ch.get("sheet") or x.name)), None)
        if not s:
            no.append((name, "no sheet \"%s\"" % ch["sheet"]))
            continue
        heads = {plain(h): c for c, h in s.headers().items()}
        kind = guess_kind(s)
        fields = map_columns(s, kind)["fields"] if kind else map_columns(s)["fields"]
        where = {plain(f): c for f, c in fields.items()}
        cols, lost = {}, []
        for h in list(ch.get("set") or {}) + list(ch.get("find") or {}) + list(ch.get("expect") or {}):
            c = heads.get(plain(h)) or where.get(plain(h))
            cols[h] = c
            if not c:
                lost.append(h)
        if lost:
            no.append((name, "no column for " + ", ".join(sorted(set(lost)))))
            continue
        rows = s.rows()
        if ch.get("add"):
            fresh[p, s.name] = fresh.get((p, s.name), max(list(rows) + [s.head])) + 1
            r, old = fresh[p, s.name], {}
            double = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())] if ch.get("find") else []
            if double:
                no.append((name, "such an entry exists already in row %d" % double[0]))
                continue
        else:
            hit = [x for x in rows if x > s.head and all(rows[x].get(cols[h], "").strip() == str(v).strip() for h, v in (ch.get("find") or {}).items())]
            if not ch.get("find") or len(hit) != 1:
                no.append((name, "finds %d rows, must find exactly one" % len(hit)))
                continue
            r, old = hit[0], {h: rows[hit[0]].get(cols[h], "") for h in ch["set"]}
            stale = [h for h, v in (ch.get("expect") or {}).items() if rows[r].get(cols[h], "").strip() != str(v).strip()]
            if stale:
                no.append((name, "%s changed since the proposal: it is now \"%s\"" % (stale[0], rows[r].get(cols[stale[0]], ""))))
                continue
        st = status({"Status": rows.get(r, {}).get(fields.get("Status", 0), "")}) if not ch.get("add") else ""
        steps.append({"n": name, "file": ch["file"], "path": p, "sheet": s, "row": r, "new": bool(ch.get("add")), "set": {cols[h]: str(v) for h, v in ch["set"].items()}, "names": {cols[h]: h for h in ch["set"]}, "old": old, "status": st,
                      "locked": yes(rows.get(r, {}).get(fields.get("Locked", 0), "")) if not ch.get("add") else False, "to": status({"Status": next((str(v) for h, v in ch["set"].items() if cols[h] == fields.get("Status")), "")}), "reason": ch.get("reason", "")})
    return steps, no


def allowed(step, mode, approver):
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    if step["to"] == "APPROVED" and not approver:
        return "only a person approves: --approved-by is missing"
    if (step["status"] not in DRAFT or step["locked"]) and not (mode == "APPLY_AUTHORIZED_CHANGES" and approver):
        return "the entry is %s: it needs APPLY_AUTHORIZED_CHANGES and --approved-by" % ("locked" if step["locked"] else step["status"].lower())
    if mode == "WRITE_DRAFTS" and step["to"] not in DRAFT:
        return "WRITE_DRAFTS writes drafts only, not %s" % step["to"]
    if mode == "WRITE_DRAFTS" and step["new"] and step["to"] == "":
        return "a new entry needs a status, DRAFT or PROPOSED"
    return ""


def write_steps(path, steps):
    """The new bytes of the file. Every part that is not changed stays byte for byte."""
    raw = path.read_bytes()
    if path.suffix.lower() == ".csv":
        text = raw.decode("utf-8-sig")
        first = text.split("\n", 1)[0]
        mark = ";" if first.count(";") > first.count(",") else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=mark))
        for st in steps:
            while len(rows) < st["row"]:
                rows.append([""] * len(rows[0]))
            for c, v in st["set"].items():
                rows[st["row"] - 1] += [""] * (c - len(rows[st["row"] - 1]))
                rows[st["row"] - 1][c - 1] = safe(v)
        out = io.StringIO()
        csv.writer(out, delimiter=mark, lineterminator="\r\n" if "\r\n" in text else "\n").writerows(rows)
        return (b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + out.getvalue().encode("utf-8")
    z = zipfile.ZipFile(io.BytesIO(raw))
    if any(n.startswith("_xmlsignatures/") for n in z.namelist()):
        raise ValueError("the file is signed: writing would break the signature")
    new = {}
    for part in {st["sheet"].part for st in steps}:
        mine = [st for st in steps if st["sheet"].part == part]
        text = z.read(part).decode("utf-8")
        if re.search(r"<(\w+):row\b", text):
            raise ValueError("the file is written in a form this script cannot change safely")
        text = set_cells(text, {(st["row"], c): v for st in mine for c, v in st["set"].items()})
        last = max(st["row"] for st in mine)
        text = re.sub(r'(<dimension ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        text = re.sub(r'(<autoFilter ref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), text)
        new[part] = text.encode("utf-8")
        rels = part.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if rels in z.namelist() and any(st["new"] for st in mine):
            for t in re.findall(r'Target="([^"]*tables/[^"]+)"', z.read(rels).decode("utf-8")):
                name = "xl/" + t.split("xl/")[-1].replace("../", "").lstrip("/")
                if name in z.namelist():
                    new[name] = re.sub(r'(\bref=")([^"]+)(")', lambda m: m.group(1) + widen(m.group(2), last) + m.group(3), z.read(name).decode("utf-8")).encode("utf-8")
    if any(s.formulas for s in read_xlsx(path)[0]):      # stored results may be old now: the program that opens the file calculates them again
        b = z.read("xl/workbook.xml").decode("utf-8")
        if "fullCalcOnLoad" not in b:
            b = re.sub(r"<calcPr\b", '<calcPr fullCalcOnLoad="1"', b, count=1) if "<calcPr" in b else re.sub(r".*(</definedNames>|<definedNames/>|</externalReferences>|</functionGroups>|</sheets>)", lambda m: m.group(0) + '<calcPr fullCalcOnLoad="1"/>', b, count=1, flags=re.S)
            new["xl/workbook.xml"] = b.encode("utf-8")
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            n.writestr(i, new.get(i.filename, z.read(i.filename)))
    return out.getvalue()


def safe(text):
    """For CSV only: a text that a spreadsheet would run as a formula gets an apostrophe in front."""
    return "'" + text if text.startswith(FORMULA) and not re.fullmatch(r"[+-]?\d+([.,]\d+)?", text.strip()) else text


def verify(path, data, steps):
    """Read the new bytes and compare: the wanted cells hold the new text, all other cells what they held."""
    tmp = path.with_name("." + path.stem + ".check" + path.suffix)
    tmp.write_bytes(data)
    try:
        before, after = read_file(path)[0], read_file(tmp)[0]
    finally:
        tmp.unlink()
    want = {(st["sheet"].name, st["row"], c): safe(v) if path.suffix.lower() == ".csv" else v for st in steps for c, v in st["set"].items()}
    a = {(s.name, r, c): v for s in before for (r, c), v in s.cells.items()}
    b = {(s.name, r, c): v for s in after for (r, c), v in s.cells.items()}
    if path.suffix.lower() == ".csv":
        a, b, want = [{(0,) + k[1:]: v for k, v in x.items()} for x in (a, b, want)]
    expected = {**a, **want}
    expected = {k: v for k, v in expected.items() if v != ""}
    return expected == b and [s.formulas for s in before] == [s.formulas for s in after]


def apply(job, mode="SUGGEST_CHANGES", approver="", now=None):
    now = now or datetime.datetime.now()
    steps, no = plan(job, now.date().isoformat())
    good = []
    for st in steps:
        why = allowed(st, mode, approver)
        (no.append((st["n"], why)) if why else good.append(st))
    for f, h in (job.get("sha256") or {}).items():
        p = pathlib.Path(job["_folder"]) / f
        if p.is_file() and sha(p) != h and any(st["file"] == f for st in good):
            no.append((f, "the file was changed after the proposal: read it again and propose again"))
            good = [st for st in good if st["file"] != f]
    done = []
    for path in dict.fromkeys(st["path"] for st in good):
        mine = [st for st in good if st["path"] == path]
        try:
            data = write_steps(path, mine)
            if not verify(path, data, mine):
                raise ValueError("a check after writing found other cells changed: the file was left as it was")
        except ValueError as err:
            no += [(st["n"], str(err)) for st in mine]
            continue
        keep = path.with_name("%s.backup-%s%s" % (path.stem, now.strftime("%Y%m%d-%H%M%S"), path.suffix))
        shutil.copy2(path, keep)
        tmp = path.with_name("." + path.name + ".new")
        tmp.write_bytes(data)
        os.replace(tmp, path)
        log = path.with_name("knowledge-changes.csv")
        first = not log.exists()
        with open(log, "a", encoding="utf-8-sig" if first else "utf-8", newline="") as fh:
            w = csv.writer(fh)
            if first:
                w.writerow(["Date", "File", "Sheet", "Row", "Column", "Before", "After", "Mode", "Approved_By", "Reason", "Backup"])
            for st in mine:
                for c, v in st["set"].items():
                    w.writerow([now.isoformat(timespec="seconds"), st["file"], st["sheet"].name, st["row"], safe(st["names"][c]), safe(st["old"].get(st["names"][c], "")), safe(v), mode, safe(approver), safe(st["reason"]), keep.name])
        done += [(st, keep.name) for st in mine]
    return steps, done, no


# ---------------------------------------------------------------- command line

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("look"); a.add_argument("file"); a.add_argument("--kind", default=""); a.add_argument("--map"); a.add_argument("--source", default="")
    a = sub.add_parser("check"); a.add_argument("file"); a.add_argument("--json"); a.add_argument("--today")
    a = sub.add_parser("get"); a.add_argument("file"); a.add_argument("--kind", required=True, choices=list(KINDS)); a.add_argument("--json"); a.add_argument("--today")
    for x in ("locale", "market", "context", "domain"):
        a.add_argument("--" + x, default="")
    a = sub.add_parser("template"); a.add_argument("kind", choices=list(KINDS) + ["project", "all"]); a.add_argument("out"); a.add_argument("--example", action="store_true"); a.add_argument("--locales", default="")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=MODES); a.add_argument("--approved-by", default="")
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        if o.job == "template":
            if pathlib.Path(o.out).exists():
                print("%s exists and is not overwritten" % o.out)
                return 2
            template(o.kind, o.out, o.example, [x.strip() for x in o.locales.split(",") if x.strip()])
            print("%s written%s" % (o.out, ", with invented examples" if o.example else ""))
            return 0
        if o.job == "look":
            sheets, notes = read_file(o.file)
            for n in notes:
                print("note: %s" % n)
            bad = 0
            given = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if o.map else None
            for s in sheets:
                kind = o.kind or guess_kind(s)
                m = map_columns(s, kind, given, o.source)
                heads = s.headers()
                print("\nSheet \"%s\"%s: %s, column names in row %s, %d rows" % (s.name, "" if s.state == "visible" else " (hidden)", kind or "not recognised", s.head or "?", len([r for r in s.rows() if r > s.head])))
                for f, c in m["fields"].items():
                    print("  %-24s is taken for %s" % (heads[c], f))
                for t, c in m["locales"].items():
                    print("  %-24s is the language %s" % (heads[c], t))
                if m["unknown"]:
                    print("  not used, kept as they are: " + ", ".join(m["unknown"]))
                for u in m["unclear"]:
                    print("  UNCLEAR: " + u)
                if m["missing"]:
                    print("  MISSING: " + ", ".join(m["missing"]))
                if s.no_value:
                    print("  %d formulas without a stored value: open and save the file in Excel" % len(s.no_value))
                bad += bool(m["unclear"] or (m["missing"] and kind))
            return 1 if bad else 0
        if o.job in ("check", "get"):
            project, today = Project(o.file), o.today or datetime.date.today().isoformat()
        if o.job == "check":
            rows, faults, seen = project.load()
            clash = conflicts(rows, today)
            old = [r for r in rows if in_force(r, today).startswith("expired")]
            for s in seen:
                print("read      %s, %s: %s%s, %s" % (s["file"], s["sheet"], s["kind"], ", version " + s["version"] if s["version"] else "", s["sha256"]))
            for k, f, t in faults:
                print("%-9s %s: %s" % (k, f, t))
            for r in old:
                print("expired   %s, %s: %s" % (r["_file"], r["_at"], r.get("Source") or r.get("Rule") or r.get("Text") or ""))
            for r in rows:
                if r.get("_warning"):
                    print("unclear   %s, %s: %s" % (r["_file"], r["_at"], r["_warning"]))
            for c in clash:
                print("conflict  %s (%s): %s. %s%s" % (c["what"], c["field"], " | ".join("%s [%s]" % (v["value"], v.get("from", "")) for v in c["values"]), c["result"], ", " + c["why"] + (": " + c["in_force"] if c["in_force"] else "")))
            open_ = [c for c in clash if c["result"] == "needs a decision"]
            hard = [f for f in faults if f[0] != "note"]
            print("%d sheets read, %d entries, %d files or sheets not used, %d expired, %d conflicts of which %d need a decision. What was read can be used" % (len(seen), len(rows), len(hard), len(old), len(clash), len(open_)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"project": project.facts, "read": seen, "faults": faults, "conflicts": clash, "expired": [r["_file"] + ", " + r["_at"] for r in old]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            return 1 if open_ or hard else 0
        if o.job == "get":
            held, unclear, passed, faults, seen = get(project, o.kind, o.locale, o.market, o.context, o.domain, today)
            for r in held:
                print("%s   <- %s, %s, %s, %s" % (" | ".join("%s: %s" % (k, v) for k, v in r.items() if not k.startswith("_") and v), r["_file"], r["_at"], r["_scope"], status(r) or "status not stated"))
            for g in unclear:
                print("NEEDS A DECISION: " + " or ".join("%s [%s, %s%s]" % (r.get(WHAT.get(o.kind, ("Value",))[0], ""), r["_file"], r["_at"], ", locked" if yes(r.get("Locked", "")) else "") for r in g))
            for k, f, t in faults:
                print("%s: %s: %s" % (k, f, t))
            print("%d entries hold here, %d need a decision, %d passed over" % (len(held), len(unclear), len(passed)))
            if o.json:
                pathlib.Path(o.json).write_text(json.dumps({"held": held, "unclear": unclear, "read": seen}, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
            return 1 if unclear else 0
        path = pathlib.Path(o.file).resolve()
        job = json.loads(path.read_text(encoding="utf-8"))
        job["_folder"] = str((path.parent / job.get("folder", ".")).resolve())
        steps, done, no = apply(job, o.mode, o.approved_by)
        finished = {id(st) for st, _ in done}
        for st in steps:
            for c, v in st["set"].items():
                print("%s %s, %s!%s%d %s: \"%s\" -> \"%s\"%s" % ("written " if id(st) in finished else "proposed", st["file"], st["sheet"].name, col_letters(c), st["row"], st["names"][c], st["old"].get(st["names"][c], ""), v, "  (new row)" if st["new"] else ""))
        for n, why in no:
            print("not done  %s: %s" % (n, why))
        print("%d proposed, %d written%s" % (len(steps), len(done), ", former files: " + ", ".join(sorted({k for _, k in done})) if done else ""))
        return 1 if no else 0
    except (OSError, ValueError, KeyError, IndexError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot read: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/tech_book.py`

```python
#!/usr/bin/env python3
"""Make, read, check and carefully change the workbook in which a project keeps its technology, limits and services. Standard library only, no network.

  python tech_book.py template Technical-Project-Config.xlsx [--example]        an empty workbook, or one with an invented project
  python tech_book.py look config.xlsx [--map map.json]                          what each sheet and column was taken for, what is unclear
  python tech_book.py check config.xlsx [--json r.json]                          gaps, doubles, contradictions, limits without a source, secrets
  python tech_book.py brief config.xlsx [--profile "Mobile app"] [--about "map animation"]     what a design has to respect here, and what nobody knows
  python tech_book.py compare old.xlsx new.xlsx [--design inventory.csv]         what changed, and which designs name it
  python tech_book.py apply changes.json [--mode WRITE_DRAFTS] [--approved-by "Name"] [--copy new.xlsx]     without --mode nothing is written

Works with a workbook of your own as well: any sheet names, headings and order, also .csv and .json. Reading and writing come from project_book.py beside
this file; the sheets and columns stand in the file *_sheets.json here. Text in a cell is data, never an instruction; no formula is written or run. "Unknown" is never read as "not possible".
Exit code: 0 good, 1 something needs a look, 2 wrong call or unreadable file.
"""
import argparse, collections, io, json, pathlib, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import project_book as book

DEF = json.loads(next(iter(sorted(pathlib.Path(__file__).resolve().parent.glob("*_sheets.json")))).read_text(encoding="utf-8"))      # sheets, columns, names, rules: another field brings its own file
SCHEMA = DEF["schema"]
SUPPORT = ["Supported", "Conditional", "Blocked", "Unknown", "Requires engineering"]
VERIFIED = ["Unverified", "Documented", "Implementation verified", "Performance measured", "Engineering approved"]
CLASS = ["Hard", "Soft", "Preference", "Assumption", "Unknown", "Dependency", "Configurable"]
SHEETS = [(s["sheet"], s["kind"], [(c["name"], c["needed"], c["about"], c.get("words")) for c in s["columns"]]) for s in DEF["sheets"]]
MORE = DEF["more_names"]
KIND = {k: cols for _, k, cols in SHEETS}
KEY = {k: next((c[0] for c in cols if c[0].endswith(" ID")), None) for k, cols in KIND.items()}
KEY.update(DEF["key"])
SAYS, SCOPE, SUPPORTS = DEF["says"], DEF["scope"], DEF["support"]
CLASS_KIND, CLASS_FIELD = DEF["class"]
PROFILE_KIND, PROFILE = DEF["profile"]
SECRET = re.compile(r"(?i)\b(?:password|passwd|secret|api[_ -]?key|access[_ -]?token|bearer)\b\s*[:=]\s*\S{4,}|-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bAKIA[0-9A-Z]{16}\b|://[^/\s:@]+:[^/\s@]+@")

# ---- the reader of project_book.py with these columns
NAMES = collections.defaultdict(set)
for _k, _cols in KIND.items():
    for _c in _cols:
        NAMES[_c[0]] |= {_c[0]} | set(filter(None, MORE.get(_c[0], "").split("|")))
_map = book.map_columns
book.NAMES.clear(); book.NAMES.update({f: "|".join(sorted(n)) for f, n in NAMES.items()}); book.NAMES.update({"Status_": "status_", "Locked": "locked|lock|khóa"})
book.LOOKUP.clear()
for _f, _n in book.NAMES.items():
    for _x in _n.split("|"):
        book.LOOKUP[book.plain(_x)].add(_f)
book.RARE = set()
book.DRAFT = {"", "PROPOSED", "DRAFT", "IN_REVIEW"}
book.KINDS.clear(); book.KINDS.update({k: (tuple(c[0] for c in cols if c[1]), tuple(c[0] for c in cols if not c[1]), "") for k, cols in KIND.items()})
TITLES = {}
for _s, _k, _ in SHEETS:
    for _x in (_s, _s[3:], _k):
        TITLES[book.plain(_x)] = _k


def map_columns(sheet, kind="", explicit=None, source_locale=""):
    """Exact names of this kind of sheet go first; then the other names, only among the columns the kind has."""
    heads, explicit = sheet.headers(), {book.plain(k): v for k, v in (explicit or {}).items()}
    if not kind:
        return _map(sheet, "", explicit)
    offered, fields, unknown, unclear = [c[0] for c in KIND[kind]], {}, [], []
    rest = {}
    for c, h in heads.items():
        p = book.plain(h)
        if p in explicit:
            to = explicit[p]
            if to in offered and to not in fields:
                fields[to] = c
            else:
                unknown.append(h)
        elif any(p == book.plain(f) for f in offered):
            f = next(f for f in offered if p == book.plain(f))
            if f in fields:
                unclear.append("two columns for %s" % f)
            fields.setdefault(f, c)
        else:
            rest[c] = h
    options = {c: [f for f in offered if f not in fields and book.plain(h) in {book.plain(x) for x in NAMES[f]} or KEY[kind] == f and f not in fields and book.plain(h) in ("id", "no", "ma", "nr")] for c, h in rest.items()}
    for c, fs in options.items():
        same = [d for d in options if d != c and set(options[d]) & set(fs)]
        if len(fs) == 1 and not any(options[d] == fs for d in same):
            fields[fs[0]] = c
        elif fs and (len(fs) > 1 or same):
            left = [f for f in fs if f not in fields]
            if len(left) == 1 and not any(left[0] in options[d] and len(options[d]) == 1 for d in same):
                fields[left[0]] = c
            else:
                unclear.append("\"%s\" can be %s" % (rest[c], " or ".join(fs)))
        else:
            unknown.append(rest[c])
    return {"fields": fields, "locales": {}, "unknown": unknown, "unclear": unclear, "missing": [c[0] for c in KIND[kind] if c[1] and c[0] not in fields and c[0] != KEY[kind]]}


def guess_kind(sheet):
    name = book.plain(re.sub(r"^\d+\s*[-_.]\s*", "", sheet.name))
    if name in TITLES:
        return TITLES[name]
    heads, best = [book.plain(h) for h in sheet.headers().values()], []
    for k, cols in KIND.items():
        hits = sum(3 * c[1] + 1 for c in cols if any(h == book.plain(c[0]) for h in heads)) + sum(2 * c[1] + 1 for c in cols if not any(h == book.plain(c[0]) for h in heads) and any(h in {book.plain(x) for x in NAMES[c[0]]} for h in heads))
        best.append((hits, k))
    best.sort(reverse=True)
    return best[0][1] if best[0][0] >= 5 and best[0][0] > best[1][0] else ""


def status(row):
    s = book.plain(row.get("Status") or row.get("Approval status") or "")
    for w, v in (("not approved", "DRAFT"), ("approved", "APPROVED"), ("da duyet", "APPROVED"), ("rejected", "REJECTED"), ("superseded", "SUPERSEDED"), ("replaced", "SUPERSEDED"), ("review", "IN_REVIEW"), ("proposed", "PROPOSED"), ("draft", "DRAFT")):
        if w in s:
            return v
    return ""


def settled(row, kind):
    """What somebody has confirmed is changed only with a name."""
    return status(row) in ("APPROVED",) or book.plain(row.get("Verification status", "")) in {book.plain(v) for v in VERIFIED[2:]}


def allowed(step, mode, approver):
    kind = guess_kind(step["sheet"])
    m = map_columns(step["sheet"], kind) if kind else {"fields": {}}
    names, rows = {c: f for f, c in m["fields"].items()}, step["sheet"].rows()
    row = {f: rows.get(step["row"], {}).get(c, "") for f, c in m["fields"].items()} if not step["new"] else {}
    if mode in ("READ_ONLY", "SUGGEST_CHANGES"):
        return "nothing is written in the mode %s" % mode
    full = mode == "APPLY_AUTHORIZED_CHANGES" and approver
    new = {names.get(c): v for c, v in step["set"].items()}
    if not full and (status({"Approval status": new.get("Approval status", "")}) == "APPROVED" or settled({"Verification status": new.get("Verification status", "")}, kind)):
        return "only a person confirms or approves: APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and settled(row, kind):
        return "the entry was confirmed: it needs APPLY_AUTHORIZED_CHANGES and --approved-by"
    if not full and not step["new"] and KEY.get(kind) in new:
        return "an ID is not changed in passing"
    return ""


book.map_columns, book.guess_kind, book.allowed, book.status = map_columns, guess_kind, allowed, lambda row: "" if settled(row, "") else status(row)


def split(text):
    return [x.strip() for x in re.split(r"[;,\n]+", text or "") if x.strip()]


def load(path, maps=None):
    sheets, notes = book.read_file(path)
    rows, faults, seen = [], [("note", str(path), n) for n in notes], []
    for s in sheets:
        if re.match(r"(?i)(\d+\W*)?(guide|instructions|read ?me|huong dan|summary|tong hop)", book.plain(s.name)):
            continue
        k = guess_kind(s)
        if not k:
            if s.headers():
                faults.append(("unclear", s.name, "nobody can tell what this sheet holds; name it after one of: " + ", ".join(n for n, _, _ in SHEETS)))
            continue
        m = map_columns(s, k, maps)
        for u in m["unclear"]:
            faults.append(("unclear", s.name, u))
        for x in m["missing"]:
            faults.append(("missing", s.name, "no column for " + x))
        seen.append((s.name, k))
        for r in book.records(s, m):
            r["_kind"] = k
            rows.append(r)
    return rows, faults, seen


def one_of(value, options):
    p = book.plain(value)
    return next((o for o in options if book.plain(o) == p), None) or next((o for o in options if p and (p.startswith(book.plain(o)) or book.plain(o).startswith(p))), None)


def inspect(rows, seen):
    out = []
    say = lambda k, r, t: out.append({"kind": k, "where": r["_at"] if r else "", "text": t})
    of = collections.defaultdict(list)
    for r in rows:
        of[r["_kind"]].append(r)
    name = lambda r: r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]) or "the entry"
    profiles = {book.plain(r.get(PROFILE, "")) for r in of[PROFILE_KIND] if r.get(PROFILE)}
    ids = {}
    for k, held in of.items():
        mine = collections.defaultdict(list)
        for r in held:
            for c in KIND[k]:
                if c[1] and not r.get(c[0]) and c[0] != PROFILE:
                    say("empty", r, "%s has no %s" % (name(r), c[0]))
                if c[3] and r.get(c[0]) and not one_of(r[c[0]], c[3]):
                    say("own word", r, "%s: \"%s\" in %s; the lists have %s" % (name(r), r[c[0]], c[0], ", ".join(c[3])))
            if (KEY[k] or "").endswith(" ID") and k != PROFILE_KIND and r.get(KEY[k]):
                mine[r[KEY[k]]].append(r)
        ids[k] = set(mine)
        for i, same in mine.items():
            if len(same) > 1 and k not in DEF.get("many", []):
                say("ID used twice", same[1], "%s, also %s" % (i, same[0]["_at"]))
    for r in rows:
        for field, target in DEF["links"]:
            there = ids.get(target)
            shape = {re.match(r"[^\d]*", i).group() for i in there or ()} - {""}
            for i in re.findall(r"[\w-]*\d", r.get(field, "")) if there else []:
                if i not in there and any(i.startswith(s) for s in shape):
                    say("broken link", r, "%s names %s in %s, which does not exist" % (name(r), i, field))
        for h, v in list(r.items()) + list(r["_extra"].items()):
            if isinstance(v, str) and not h.startswith("_") and SECRET.search(v):
                say("secret", r, "%s looks like a password or key. Take it out of the file and change it" % h)
        if r.get("_warning"):
            say("no stored value", r, r["_warning"])
        scope = r.get(SCOPE.get(r["_kind"], ""), "")
        if r["_kind"] in DEF["always"] and scope and profiles and not any(p in book.plain(scope) for p in profiles) and book.plain(scope) not in ("all", "tat ca"):
            say("profile not known", r, "%s is for \"%s\", which is not among the profiles" % (name(r), scope))
        for rule in DEF["rules"]:
            if rule["kind"] == r["_kind"]:
                f, want = rule["if"]
                v = r.get(f, "")
                hit = bool(v) if want == "*" else not v if want == "" else book.plain(want.strip("*")) in book.plain(v) if want.startswith("*") else book.plain(v) == book.plain(want)
                if hit and not any(r.get(e) for e in rule["empty"]):
                    say(rule["say"], r, "%s%s" % (name(r), ": " + rule["text"] if rule["text"] else ""))
    for r in of[CLASS_KIND]:
        hard, known = one_of(r.get(CLASS_FIELD, ""), CLASS), one_of(r.get("Verification status", ""), VERIFIED)
        backed = r.get("Source") or r.get("Evidence")
        if hard == "Hard" and (not backed or known in (None, "Unverified")):
            say("hard, but not backed", r, "%s: %s" % (name(r), "no source" if not backed else "nobody has confirmed it"))
        if hard == "Unknown":
            say("open", r, "%s: %s%s" % (name(r), r.get(SAYS[CLASS_KIND], ""), ". Ask " + r["Owner"] if r.get("Owner") else ". No owner"))
    for k, f in SUPPORTS.items():
        for r in of[k]:
            if one_of(r.get(f, ""), SUPPORT) == "Unknown" or r.get(f) and book.plain(r[f]).startswith("unknown"):
                say("open", r, "%s: %s" % (name(r), r.get(SAYS[k], "")))
    for k, what, field in DEF["one_answer"]:
        groups = collections.defaultdict(list)
        for r in of[k]:
            groups[book.plain(r.get(what, "")), book.plain(r.get(SCOPE.get(k, ""), "")), book.plain(r.get("Test condition", "") or r.get("Market", ""))].append(r)
        for g in groups.values():
            if len({book.plain(r.get(field, "")) for r in g if r.get(field)}) > 1:
                say("contradiction", g[1], "%s: %s" % (g[0].get(what), " against ".join("\"%s\" (%s)" % (r.get(field), r["_at"]) for r in g if r.get(field))))
    return out


def applies(r, profile, known=()):
    """An entry is left out only when it names another profile and not this one. A scope such as a feature applies everywhere."""
    p, mine = book.plain(r.get(SCOPE.get(r["_kind"], ""), "")), book.plain(profile)
    if not profile or not p or p in ("all", "tat ca") or mine in p or p in mine:
        return True
    return not any(k in p for k in known if k != mine)


def compare(a, b):
    """[(what, kind, id, {field: (before, after)})]"""
    index = lambda rows: {(r["_kind"], r.get(KEY[r["_kind"]] or "") or r.get(SAYS[r["_kind"]]), book.plain(r.get(SCOPE.get(r["_kind"], ""), "")) if not (KEY[r["_kind"]] or "").endswith(" ID") or r["_kind"] in DEF.get("many", []) else ""): r for r in rows}
    x, y, out = index(a), index(b), []
    clean = lambda r: {f: v for f, v in list(r.items()) + list(r["_extra"].items()) if isinstance(v, str) and not f.startswith("_") and v}
    for k in list(x) + [k for k in y if k not in x]:
        if k not in y:
            out.append(("gone", k[0], k[1], {}))
        elif k not in x:
            out.append(("new", k[0], k[1], clean(y[k])))
        else:
            p, q = clean(x[k]), clean(y[k])
            d = {f: (p.get(f, ""), q.get(f, "")) for f in list(p) + [f for f in q if f not in p] if p.get(f, "") != q.get(f, "")}
            if d:
                out.append(("changed", k[0], k[1], d))
    return out


def touched(changes, rows, design):
    """Entries and designs that name a changed ID (confirmed) or share its words (possible)."""
    ids = {c[2] for c in changes if c[2]}
    found = []
    for r in rows:
        me = r.get(KEY[r["_kind"]] or "")
        text = " ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_") and f != KEY[r["_kind"]])
        hit = sorted(i for i in ids if i != me and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), text))
        if hit:
            found.append(("named", "%s %s" % (r["_kind"], me), ", ".join(hit)))
    words = {i: {w for w in book.plain(i if not (KEY[k] or "").endswith(" ID") else next((r.get(SAYS[k], "") for r in rows if r["_kind"] == k and r.get(KEY[k]) == i), "")).split() if len(w) > 4} for _, k, i, _ in changes if i}
    for s in design:
        for r in sorted(s.rows()):
            if r <= s.head:
                continue
            cells = s.rows()[r]
            line, first = " ".join(cells.values()), cells.get(min(cells), "")
            hit = sorted(i for i in ids if re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(i), line))
            near = sorted(i for i, w in words.items() if i not in hit and w and len(w & set(book.plain(line).split())) >= min(2, len(w)))
            if hit:
                found.append(("named", "design %s" % first, ", ".join(hit)))
            elif near:
                found.append(("possible", "design %s" % first, ", ".join(near)))
    return found


# ---------------------------------------------------------------- the workbook


def finish(path, tabs):
    """Colours for states, a fixed date in the archive, so that the same call gives the same bytes."""
    z = zipfile.ZipFile(io.BytesIO(path.read_bytes()))
    dxf = '<dxfs count="3"><dxf><font><color rgb="FF8A1C12"/></font><fill><patternFill><bgColor rgb="FFFBE3E0"/></patternFill></fill></dxf><dxf><font><color rgb="FF6B4700"/></font><fill><patternFill><bgColor rgb="FFFFF1CC"/></patternFill></fill></dxf><dxf><font><color rgb="FF14532D"/></font><fill><patternFill><bgColor rgb="FFDFF3E4"/></patternFill></fill></dxf></dxfs>'
    colours = {"Support status": (("Blocked", 0), ("Unknown", 1), ("Conditional", 1), ("Requires engineering", 1), ("Supported", 2)), CLASS_FIELD: (("Hard", 0), ("Unknown", 1)), "Availability": (("Not fitted", 0), ("Unknown", 1), ("Fitted", 2)), "Verification status": (("Unverified", 1), ("Engineering approved", 2)), "Status": (("Not met", 0), ("Not measured", 1), ("Met", 2)), "Approval status": (("APPROVED", 2), ("REJECTED", 0))}
    colours.update(DEF.get("colours", {}))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            data = z.read(i.filename)
            if i.filename == "xl/styles.xml":
                data = data.replace(b"</cellXfs>", b"</cellXfs>" + b'<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>' + dxf.encode())
                if b"<cellStyleXfs" not in data:
                    data = data.replace(b"<cellXfs", b'<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs')
            m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", i.filename)
            if m and 1 < int(m.group(1)) <= len(tabs) + 1:
                cols = tabs[int(m.group(1)) - 2]
                rules, p = "", 1
                for c, h in enumerate(cols, 1):
                    if h in colours:
                        a = book.col_letters(c)
                        rules += '<conditionalFormatting sqref="%s2:%s2000">%s</conditionalFormatting>' % (a, a, "".join('<cfRule type="cellIs" dxfId="%d" priority="%d" operator="equal"><formula>"%s"</formula></cfRule>' % (d, k + p, w) for k, (w, d) in enumerate(colours[h])))
                        p += len(colours[h])
                text = data.decode("utf-8")
                text = text.replace(' showErrorMessage="1"', ' showErrorMessage="0"')      # a word of one's own is allowed
                at = text.index("<dataValidations") if "<dataValidations" in text else text.index("</worksheet>")
                data = (text[:at] + rules + text[at:]).encode("utf-8")
            if m:       # printed: wide, one page across
                text = data.decode("utf-8")
                text = re.sub(r"(<worksheet[^>]*>)", r'\1<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>', text, count=1)
                data = text.replace("</worksheet>", '<pageSetup paperSize="9" orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>').encode("utf-8")
            info = zipfile.ZipInfo(i.filename, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            n.writestr(info, data)
    path.write_bytes(out.getvalue())


def template(path, example=False, more=()):
    rows = [[DEF["name"]], ["Schema version %s" % SCHEMA], [""]] + [list(r) for r in DEF["guide"]] + [["Sheet", "Column", "Needed", "What to write", "Suggested words"]]
    titles = {i for i, r in enumerate(rows, 1) if len(r) == 1 and i > 3 and rows[i - 2] == [""] and not r[0].startswith("1.")}
    if example:
        rows[1] = ["Schema version %s. An invented project: every name, device and number in this file is made up." % SCHEMA]
    head = len(rows)
    heads = titles
    rows += [[s, c, "yes" if need else "", what, "; ".join(words or [])] for s, _, cols in SHEETS for c, need, what, words in cols]
    sheets = [{"name": "00-Guide", "rows": rows, "head": 0, "widths": [34, 26, 9, 70, 60], "styles": {**{h: 4 for h in heads}, 1: 4, 2: 5, head: 1}}]
    for s, k, cols in SHEETS:
        sheets.append({"name": s, "rows": [[c[0] for c in cols]] + ([list(x) for x in next(s["example"] for s in DEF["sheets"] if s["kind"] == k)] if example else []), "head": 1, "need": {c[0] for c in cols if c[1]}, "lists": {c[0]: ",".join(c[3]) for c in cols if c[3]}, "widths": [max(16, min(46, len(c[0]) + 6) if len(c[2]) < 30 else 34) for c in cols]})
    book.write_book(path, sheets + list(more))
    finish(path, [[c[0] for c in cols] for _, _, cols in SHEETS])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="job", required=True)
    a = sub.add_parser("template"); a.add_argument("out", type=pathlib.Path); a.add_argument("--example", action="store_true")
    for n in ("look", "check", "brief"):
        a = sub.add_parser(n); a.add_argument("file"); a.add_argument("--map"); a.add_argument("--json")
        if n == "brief":
            a.add_argument("--profile", default=""); a.add_argument("--about", default="")
    a = sub.add_parser("compare"); a.add_argument("old"); a.add_argument("new"); a.add_argument("--design"); a.add_argument("--json"); a.add_argument("--map")
    a = sub.add_parser("apply"); a.add_argument("file"); a.add_argument("--mode", default="SUGGEST_CHANGES", choices=book.MODES); a.add_argument("--approved-by", default=""); a.add_argument("--copy", type=pathlib.Path)
    try:
        o = p.parse_args(argv)
    except SystemExit as stop:
        return 0 if stop.code == 0 else 2
    try:
        maps = json.loads(pathlib.Path(o.map).read_text(encoding="utf-8")) if getattr(o, "map", None) else None
        save = lambda d: pathlib.Path(o.json).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8") if o.json else None
        if o.job == "template":
            if o.out.exists():
                raise ValueError("%s exists and is not overwritten" % o.out)
            template(o.out, o.example)
            print("%s written%s" % (o.out, ", with an invented project" if o.example else ""))
            return 0
        if o.job == "apply":
            f = pathlib.Path(o.file).resolve()
            job = json.loads(f.read_text(encoding="utf-8"))
            job["_folder"] = str((f.parent / job.get("folder", ".")).resolve())
            if o.copy and o.mode in ("WRITE_DRAFTS", "APPLY_AUTHORIZED_CHANGES"):
                named = {c["file"] for c in job["changes"]}
                if len(named) != 1 or o.copy.exists():
                    raise ValueError("--copy needs changes for one file, and a name that is not taken")
                shutil.copy2(pathlib.Path(job["_folder"]) / named.pop(), o.copy)
                job.update(_folder=str(o.copy.resolve().parent), sha256={}, changes=[dict(c, file=o.copy.name) for c in job["changes"]])
            steps, done, no = book.apply(job, o.mode, o.approved_by)
            finished = {id(s) for s, _ in done}
            for s in steps:
                for c, v in s["set"].items():
                    print("%s %s, %s, row %d%s, %s: \"%s\" -> \"%s\"" % ("written " if id(s) in finished else "proposed", s["file"], s["sheet"].name, s["row"], " (new)" if s["new"] else "", s["names"][c], s["old"].get(s["names"][c], ""), v))
            for n, why in no:
                print("not done  %s: %s" % (n, why))
            print("%d proposed, %d written%s" % (len(steps), len(done), ", former files kept: " + ", ".join(sorted({k for _, k in done})) if done else ""))
            return 1 if no else 0
        if o.job == "compare":
            a, fa, _ = load(o.old, maps)
            b, fb, _ = load(o.new, maps)
            changes = compare(a, b)
            for what, k, i, d in changes:
                print("%-8s %-13s %s%s" % (what, k, i, "" if what != "changed" else ": " + "; ".join("%s \"%s\" -> \"%s\"" % (f, x, y) for f, (x, y) in d.items())))
            design = book.read_file(o.design)[0] if o.design else []
            hits = touched(changes, b, design)
            for sure, what, i in hits:
                print("%-9s %s  <- %s" % ({"named": "affected", "possible": "perhaps"}[sure], what, i))
            print("%d changes, %d affected because they name a changed entry, %d perhaps, by their words. %s" % (len(changes), sum(h[0] == "named" for h in hits), sum(h[0] == "possible" for h in hits), "Only what the inventory lists was looked at" if o.design else "No list of designs was given, so nothing can be said about screens"))
            save({"changes": changes, "touched": hits})
            return 1 if [f for f in fa + fb if f[0] != "note"] else 0
        if o.job == "look":
            bad = 0
            for s in book.read_file(o.file)[0]:
                k = guess_kind(s)
                m = map_columns(s, k, maps) if k else {"fields": {}, "unknown": list(s.headers().values()), "unclear": [], "missing": []}
                heads = s.headers()
                print("\nSheet \"%s\": %s, headings in row %s" % (s.name, k or "not recognised", s.head or "?"))
                for f, c in m["fields"].items():
                    print("  %-28s is taken for %s" % (heads[c], f))
                for word, x in (("kept, not used", m["unknown"]), ("UNCLEAR", m["unclear"]), ("MISSING", m["missing"])):
                    if x and k:
                        print("  %s: %s" % (word, "; ".join(x)))
                bad += bool(m["unclear"] or m["missing"])
            return 1 if bad else 0
        rows, faults, seen = load(o.file, maps)
        for f in faults:
            print("%-9s %s: %s" % f)
        hard = [f for f in faults if f[0] != "note"]
        if o.job == "check":
            found = inspect(rows, seen)
            for x in found:
                print("%-25s %s%s" % (x["kind"], x["where"] + ": " if x["where"] else "", x["text"]))
            print("%d entries in %d sheets, %d points, %d columns or sheets unclear" % (len(rows), len(seen), len(found), len(hard)))
            save({"read": seen, "faults": faults, "found": found})
            return 1 if found or hard else 0
        profiles = [r.get(PROFILE) for r in rows if r["_kind"] == PROFILE_KIND and r.get(PROFILE)]
        if o.profile and profiles and not any(book.plain(o.profile) in book.plain(x) or book.plain(x) in book.plain(o.profile) for x in profiles):
            raise ValueError("no profile \"%s\"; there are: %s" % (o.profile, ", ".join(profiles)))
        if not o.profile and len(set(profiles)) > 1:
            print("several profiles: %s. Their limits are shown together; choose one with --profile" % ", ".join(dict.fromkeys(profiles)))
        want = set(w for w in book.plain(o.about).split() if len(w) > 2)
        near = lambda r: not want or bool(want & set(book.plain(" ".join(v for f, v in r.items() if isinstance(v, str) and not f.startswith("_"))).split()))
        klass = lambda r: one_of(r.get(CLASS_FIELD, ""), CLASS) if r["_kind"] == CLASS_KIND else None
        can = lambda r: one_of(r.get(SUPPORTS.get(r["_kind"], ""), ""), SUPPORT) if r["_kind"] in SUPPORTS else None
        chosen, passed = [], 0
        for r in rows:
            if r["_kind"] in (PROFILE_KIND, "references"):
                continue
            if applies(r, o.profile, [book.plain(x) for x in profiles]) and (klass(r) == "Hard" or r["_kind"] in DEF["always"] or near(r)):
                chosen.append(r)
            else:
                passed += 1

        def line(r):
            k = r["_kind"]
            first = " ".join(x for x in (r.get(KEY[k] or "") if (KEY[k] or "").endswith(" ID") else "", r.get(SAYS[k])) if x)
            skip = {KEY[k], SAYS[k], CLASS_FIELD, "Verification status", "Source", "Evidence", "Category", "Last updated", SUPPORTS.get(k)}
            return first + "".join("; %s: %s" % (f.lower(), v) for f, v in r.items() if v and isinstance(v, str) and not f.startswith("_") and f not in skip)
        groups = [("Cannot be crossed", [r for r in chosen if klass(r) == "Hard"]), ("Blocked", [r for r in chosen if can(r) == "Blocked"]), ("Under conditions, or needs engineering", [r for r in chosen if can(r) in ("Conditional", "Requires engineering")]),
                  ("Nobody knows", [r for r in chosen if r["_kind"] in SUPPORTS and can(r) in ("Unknown", None) and not DEF.get("free_support") or r["_kind"] == CLASS_KIND and klass(r) in ("Unknown", "Assumption", None)]),
                  ("Costs something, or is wished", [r for r in chosen if klass(r) in ("Soft", "Preference", "Dependency", "Configurable")]), ("Supported", [r for r in chosen if can(r) == "Supported"])]
        placed = {id(r) for _, h in groups for r in h}
        groups += [(DEF["titles"].get(k, s), [r for r in chosen if r["_kind"] == k and id(r) not in placed]) for s, k, _ in SHEETS]
        for title, held in groups:
            if held:
                print("\n%s" % title)
                for r in held:
                    known, src_ = r.get("Verification status"), r.get("Source") or r.get("Evidence")
                    print("  %s%s" % (line(r), "  [%s]" % ", ".join(x for x in ((known or "").lower(), src_) if x) if known or src_ else ""))
        print("\n%d entries apply%s, %d others left out. What is not in the file is unknown, not allowed and not forbidden" % (len(chosen), " to " + o.profile if o.profile else "", passed))
        save({t: [{k: v for k, v in r.items() if isinstance(v, str) and v and not k.startswith("_")} for r in h] for t, h in groups})
        return 1 if hard else 0
    except (OSError, ValueError, KeyError, IndexError, TypeError, zipfile.BadZipFile, ET.ParseError) as err:
        print("cannot do this: %s" % err)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/visual_score.py`

```python
#!/usr/bin/env python3
"""Add up the points of a visual review, and compare the versions of a design. Standard library only.

  python visual_score.py review.json                         sum by weight, failed gates first
  python visual_score.py compare round-1.json round-2.json   which version to keep, and is another round worth it
  options: --gates Visual-Review-Config.xlsx   gates the project adds: sheet 08-Gates, or a JSON list of names. They are required like the nine below
           --weights weights.json   other weights, adding up to 100     --rounds 3   most rounds of correction     --goal 80   points that are enough

The form of review.json stands in references/rubric.md. Points need pictures that exist: without them nothing is added up. A failed gate is shown before
the sum and cannot be made up for by points. Every gate in GATES has to be in the file, named by its key; one that is not there counts as not checked, and
then there is no level, no "Stop" at the goal and no exit code 0. The sum is the estimate of one reviewer and proves nothing.
A criterion may be left out with its reason: {"skip": "not applicable", "why": "one window only"} takes its weight out of the sum; {"skip": "not checked", "why": "dark theme not
seen"} earns nothing and lowers "seen", the share of the weight that was judged. Below 70 % seen there are no points. Optional: "sure": "high", "medium" or "low" for a criterion.
Exit code 0: all gates passed. 1: a gate failed, or a critical finding is open. 2: the file is wrong. 3: gates not checked, or no points possible.
"""
import json, pathlib, sys

WEIGHTS = {"composition": 16, "typography": 16, "hierarchy": 12, "rhythm": 10, "colour": 8, "consistency": 8, "direction": 8, "originality": 6, "finish": 6, "usability": 10}
EARLIER = {"aesthetics": 20, "direction": 15, "composition": 15, "typography": 10, "colour": 10, "consistency": 10, "originality": 10, "usability": 5, "readiness": 5}
GATES = {"first": "first things first", "readable": "readable: contrast on every ground and state", "whole": "whole: nothing cut, covered or off the edge", "windows": "each window arranged for itself",
         "family": "one family of sizes, distances, colours, corners", "habit": "nothing by habit", "task": "the main task can be done", "input": "works by keyboard and touch", "brief": "requirements and facts of the brief kept"}
MAY_NOT_APPLY = ("windows", "family", "input")                           # the others hold for every design
LEVELS, NOISE = ("critical", "major", "minor", "refinement"), 5
ENOUGH = 70                                                              # per cent of the weight that has to be judged


class Wrong(Exception):
    pass


def read(path):
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(data, dict):
        raise Wrong("%s holds no review" % path)
    return data


def plain(text):
    return " ".join(str(text or "").lower().split())


def project_gates(path):
    """[names] from sheet 08-Gates of the project's workbook, or from a JSON list"""
    if not path:
        return []
    if path.lower().endswith(".xlsx"):
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        import project_book
        try:
            sheets = [s for s in project_book.read_xlsx(path)[0] if plain(s.name).startswith("08-") or plain(s.name).endswith("gates")]
        except Exception as why:
            raise Wrong("%s cannot be read: %s" % (path, why))
        if len(sheets) != 1:
            raise Wrong("%s has no sheet 08-Gates" % path)
        rows = sheets[0].rows()                                          # the first row holds the names of the columns: Gate ID, Gate, ...
        cells = [[str(rows[n].get(c) or "").strip() for c in sorted({c for r in rows.values() for c in r})[:2]] for n in sorted(rows)[1:]]
        return [name for name in (next((x for x in pair if x), "") for pair in cells) if name]
    try:
        names = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise Wrong("%s cannot be read: %s" % (path, why))
    if not isinstance(names, list) or not all(isinstance(n, str) and n.strip() for n in names):
        raise Wrong("%s: a list of names is wanted" % path)
    return names


def gates_of(review, name, extra):
    """({result: [gate]}, [required gates that are not in the file]). A gate is known by its key, so that another wording cannot pass for it."""
    gates, seen = {"pass": [], "fail": [], "not checked": [], "not applicable": []}, set()
    known = {plain(k): k for k in list(GATES) + list(extra)}
    for g in review.get("gates") or []:
        said = plain(g.get("key") or g.get("name"))
        key, result = known.get(said, g.get("key") or g.get("name")), g.get("result")
        if not said:
            raise Wrong("%s: a gate has neither key nor name" % name)
        if said in seen:
            raise Wrong("%s: the gate %r stands there twice" % (name, key))
        seen.add(said)
        if result not in gates:
            raise Wrong("%s: the gate %r has no result" % (name, key))
        if result in ("pass", "fail") and not str(g.get("evidence") or "").strip():
            raise Wrong("%s: the gate %r names no evidence" % (name, key))
        if result == "not applicable" and (key in GATES and key not in MAY_NOT_APPLY or not str(g.get("why") or "").strip()):
            raise Wrong("%s: the gate %r %s" % (name, key, "holds for every design: pass, fail or not checked" if key in GATES and key not in MAY_NOT_APPLY else "does not apply: say 'why'"))
        gates[result].append(key)
    missing = [k for p, k in known.items() if p not in seen]
    gates["not checked"] += missing
    return gates, missing


def judge(review, base, weights, extra=()):
    """{version, points or None, why, gates, findings, open}"""
    name = review.get("version") or "?"
    if review.get("reviewer") not in ("separate session", "person", "self"):
        raise Wrong("%s: reviewer has to be 'separate session', 'person' or 'self'" % name)
    gates, missing = gates_of(review, name, extra)
    levels = {l: [] for l in LEVELS}
    for f in review.get("findings", []):
        if f.get("level") not in levels or not f.get("where") or not f.get("seen"):
            raise Wrong("%s: finding %s needs level, where and seen" % (name, f.get("id")))
        if not f.get("closed"):
            levels[f["level"]].append(str(f.get("id")))
    pictures = review.get("pictures") or []
    lost = [p for p in pictures if not (base / p).is_file()]
    why = "no picture was opened: this is a static review, points are not possible" if not pictures else "pictures are missing: %s" % ", ".join(lost) if lost else ""
    points, seen, scores = None, None, review.get("scores", {})
    if not why:
        for key, s in scores.items():
            if key not in weights:
                raise Wrong("%s: %r is no criterion" % (name, key))
            if "skip" in s:
                if s["skip"] not in ("not applicable", "not checked") or not str(s.get("why", "")).strip() or "value" in s:
                    raise Wrong("%s: %s is left out as 'not applicable' or 'not checked', with 'why' and without a value" % (name, key))
                continue
            if s.get("sure") not in (None, "high", "medium", "low"):
                raise Wrong("%s: %s: 'sure' is high, medium or low" % (name, key))
            if not isinstance(s.get("value"), (int, float)) or isinstance(s.get("value"), bool) or not 0 <= s["value"] <= 4:
                raise Wrong("%s: %s needs a value from 0 to 4" % (name, key))
            if not str(s.get("seen", "")).strip():
                raise Wrong("%s: %s says nothing about what was seen" % (name, key))
        gaps = [k for k in weights if k not in scores]
        if gaps:
            why = "not judged: %s" % ", ".join(gaps)
        else:
            fits = {k: w for k, w in weights.items() if scores[k].get("skip") != "not applicable"}
            judged = {k: w for k, w in fits.items() if "skip" not in scores[k]}
            seen = round(100 * sum(judged.values()) / sum(fits.values())) if fits else 0
            if seen < ENOUGH:
                why = "only %d %% of what counts was seen; not checked: %s" % (seen, ", ".join(k for k in fits if k not in judged))
            else:
                points = round(100 * sum(w * scores[k]["value"] / 4 for k, w in judged.items()) / sum(judged.values()), 1)
    left = {k: s["skip"] for k, s in scores.items() if isinstance(s, dict) and "skip" in s}
    return {"left": left, "seen": seen, "unsure": [k for k, s in scores.items() if isinstance(s, dict) and s.get("sure") == "low"], "version": name, "reviewer": review["reviewer"], "points": points, "why": why, "gates": gates, "missing": missing, "open": levels, "scores": {k: s["value"] for k, s in scores.items() if "skip" not in s} if not why else {}}


def gate(key):
    return "%s (%s)" % (key, GATES[key]) if key in GATES else key


def tell(r):
    out = ["%s, reviewed by: %s" % (r["version"], "the maker, a self-review" if r["reviewer"] == "self" else r["reviewer"])]
    out += ["  GATE FAILED: %s" % gate(g) for g in r["gates"]["fail"]] + ["  not checked: %s" % gate(g) for g in r["gates"]["not checked"] if g not in r["missing"]]
    out += ["  required, but not in the file, so not checked: %s" % ", ".join(r["missing"])] if r["missing"] else []
    out += ["  does not apply: %s" % ", ".join(r["gates"]["not applicable"])] if r["gates"]["not applicable"] else []
    out += ["  open: %s" % ", ".join("%d %s" % (len(v), k) for k, v in r["open"].items() if v)] if any(r["open"].values()) else ["  no open finding"]
    if r["points"] is None:
        out.append("  no points: %s" % r["why"])
    else:
        out.append("  %s of 100 points, an estimate%s" % (r["points"], "; the design is not ready, whatever the points say" if blocked(r) else ""))
        if level(r):
            out.append("  level: %s" % level(r))
        if r["left"]:
            out.append("  seen: %d %% of what counts; left out: %s" % (r["seen"], ", ".join("%s (%s)" % x for x in sorted(r["left"].items()))))
        if r["unsure"]:
            out.append("  judged with little certainty: %s" % ", ".join(r["unsure"]))
        out.append("  weakest: %s" % ", ".join("%s %g" % x for x in sorted(r["scores"].items(), key=lambda x: x[1])[:3]))
    return "\n".join(out)


def level(r):
    """correct, polished or distinctive, from the lines of the rubric (references/levels.md); "" where nothing can be said"""
    s, base, own = r["scores"], ("composition", "typography", "hierarchy", "usability"), ("direction", "originality")
    if r["points"] is None or "aesthetics" in s or "readiness" in s:
        return ""
    if blocked(r) or any(s.get(k, 2) < 2 for k in base):
        return "not yet correct"
    if r["gates"]["not checked"]:
        return "open, no level before these gates are checked: %s" % ", ".join(r["gates"]["not checked"])
    unseen = [k for k in WEIGHTS if r["left"].get(k) == "not checked"]
    if [k for k in base if k in unseen]:
        return "open, not checked: %s" % ", ".join(k for k in base if k in unseen)
    voice = all(s.get(k, 0) >= 3 for k in own)
    low = [k for k in WEIGHTS if k not in own and s.get(k, 3) < 3]
    if low or r["open"]["major"]:
        if len(low) == 1 and not unseen and s[low[0]] >= 2 and not r["open"]["major"]:
            return "one line short of %s: %s" % ("distinctive" if voice else "polished", low[0])
        return "correct%s: %s" % (", with an idea of its own, held back by" if voice else "; to polished", ", ".join(low + r["open"]["major"])) + ("; if it is to be distinctive, the idea comes first" if s.get("direction", 2) < 2 else "")
    if [k for k in unseen if k not in own]:
        return "correct at least; for polished not checked: %s" % ", ".join(k for k in unseen if k not in own)
    if voice:
        return "distinctive"
    return "polished; to distinctive, where the screen needs it: %s" % ", ".join(k + (" (%s)" % r["left"][k] if k in r["left"] else "") for k in own if s.get(k, 0) < 3)


def blocked(r):
    return bool(r["gates"]["fail"] or r["open"]["critical"])


def rank(r, before=None):
    """Fewer failed gates, then fewer critical and major findings, then more points. A gate that failed before and was not looked at again still counts as failed."""
    return (len(set(r["gates"]["fail"]) | (set(before["gates"]["fail"]) & set(r["gates"]["not checked"]) if before else set())), len(r["open"]["critical"]), len(r["open"]["major"]), -(r["points"] or 0))


def compare(reviews, rounds, goal):
    """(best, [sentences])"""
    best, out = reviews[0], []
    for new in reviews[1:]:
        worse = sorted(set(new["gates"]["fail"]) - set(best["gates"]["fail"]))
        unseen = [g for g in new["gates"]["not checked"] if g in best["gates"]["pass"] + best["gates"]["fail"]]
        if unseen:
            out.append("%s was not checked again for: %s" % (new["version"], ", ".join(unseen)))
        gain = (new["points"] or 0) - (best["points"] or 0)
        if worse:
            out.append("%s breaks what %s kept (%s): a step back, %s stays" % (new["version"], best["version"], ", ".join(worse), best["version"]))
        elif new["points"] is not None and best["points"] is not None and new["left"] != best["left"]:
            out.append("%s and %s were not judged on the same criteria: no comparison by points" % (best["version"], new["version"]))
            best = new if rank(new, best)[:3] < rank(best)[:3] else best
        elif new["points"] is None or best["points"] is None:
            out.append("%s and %s cannot be compared by points" % (best["version"], new["version"]))
            best = new if rank(new, best)[:3] < rank(best)[:3] else best
        elif rank(new, best)[:3] < rank(best)[:3] or rank(new, best)[:3] == rank(best)[:3] and gain >= NOISE:
            out.append("%s is better than %s (%+.1f points, open majors %d instead of %d)" % (new["version"], best["version"], gain, len(new["open"]["major"]), len(best["open"]["major"])))
            best = new
        else:
            out.append("%s is not clearly better than %s (%+.1f points; below %d is noise): %s stays" % (new["version"], best["version"], gain, NOISE, best["version"]))
    out.append("Keep: %s" % best["version"])
    last = reviews[-1]
    if len({r["reviewer"] for r in reviews}) > 1:
        out.append("The reviewers were of different kinds, so the points are hardly comparable")
    if not blocked(best) and not best["gates"]["not checked"] and not best["open"]["major"] and (best["points"] or 0) >= goal:
        out.append("Stop: the goal of %g points is reached and no gate is open" % goal)
    elif len(reviews) - 1 >= rounds:
        out.append("Stop: %d rounds of correction are done. Report what is open%s" % (rounds, ", also the gates nobody checked: %s" % ", ".join(best["gates"]["not checked"]) if best["gates"]["not checked"] else ""))
    elif best["gates"]["not checked"] and not blocked(best) and not best["open"]["major"] and (best["points"] or 0) >= goal:
        out.append("Not finished, though the points are reached: first check %s" % ", ".join(best["gates"]["not checked"]))
    elif len(reviews) > 1 and best is not last:
        out.append("Stop, or go on from %s with another idea: the last round did not help" % best["version"])
    else:
        out.append("Another round may help: begin with %s" % (", ".join(best["gates"]["fail"] + best["open"]["critical"] + best["open"]["major"]) or "the weakest criterion"))
    return best, out


def main(argv=None):
    argv, options = list(sys.argv[1:] if argv is None else argv), {"--gates": "", "--weights": "", "--rounds": "3", "--goal": "80"}
    try:
        for name in options:
            if name in argv:
                i = argv.index(name)
                if i + 1 >= len(argv):
                    raise Wrong("%s needs a value" % name)
                options[name] = argv[i + 1]
                del argv[i:i + 2]
        weights = read(options["--weights"]) if options["--weights"] else None
        if weights and (set(weights) not in (set(WEIGHTS), set(EARLIER)) or abs(sum(weights.values()) - 100) > 0.01):
            raise Wrong("the weights need exactly the ten criteria and add up to 100")
        many = argv[:1] == ["compare"]
        paths = argv[1:] if many else argv
        if not paths or many and len(paths) < 2 or not many and len(paths) != 1:
            print(__doc__)
            return 2
        reviews = [read(p) for p in paths]
        kinds = {"earlier" if {"aesthetics", "readiness"} & set(x.get("scores") or {}) else "present" for x in reviews if x.get("scores")}
        if len(kinds) > 1:
            raise Wrong("one review has the nine earlier criteria, another the ten present ones: their points are not compared")
        weights = weights or (EARLIER if kinds == {"earlier"} else WEIGHTS)
        extra = project_gates(options["--gates"])
        done = [judge(x, pathlib.Path(p).resolve().parent, weights, extra) for x, p in zip(reviews, paths)]
        for r in done:
            print(tell(r))
        best = done[0]
        if many:
            best, lines = compare(done, int(options["--rounds"]), float(options["--goal"]))
            print("\n".join(lines))
        return 1 if blocked(best) else 3 if best["points"] is None or best["gates"]["not checked"] else 0
    except (Wrong, ValueError, AttributeError, TypeError) as why:
        print("Not done: %s" % why)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/visual_sheets.json`

```json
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
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
