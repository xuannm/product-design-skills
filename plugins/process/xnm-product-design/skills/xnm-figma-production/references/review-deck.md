# A review as a deck in Figma

For the results of a review, an audit or a comparison of two design files that go into a Figma design file. One look and one way of telling, built by a script, so that two reviews made on two days look and read like one series.

**Contents:** The way · After building, and when remarks come · Order of the pages · How it is written · The look · A team's own template · Form of the file

## The way
1. Finish the review first: findings proved, joined, weighed. The deck invents nothing and repeats no list.
2. `python scripts/review_deck.py example deck.json`, then replace every word of the example by the content, in the language of the document (English, unless the project is set up in another language or the user names one), `words` too. Leave out pages that have nothing to say; repeat `screen`, `table` and `part` as often as needed.
3. Screens: `node` is the ID of a frame in the same file, which is copied at the right size; `hash` is the picture of a screen from another file, uploaded before with the tool that uploads pictures. `marks` and `pins` are places from 0 to 1.
4. `check` until nothing is found that is not meant. `build`, then run each part in order with the tool that runs code in a Figma file, on a new page. Nothing that is there is changed.
5. **Look over the pages** as the next part says, and at each as a picture: marks beside their place, empty halves. Then hand over the link and two sentences.

Without a connection that writes, or without Python: build the same pages by hand from this page and the example.

## After building, and when remarks come
**Look over the pages** after building, after each change and after a translation: run `scripts/deck_look.js` in the file, its first line filled in (`page`; for a template `template: true`). It changes nothing and names texts that touch or cover each other, leave their box or their page, places nobody filled in and wrong page numbers. Mend what is meant by nobody, run it again, then look at each page as a picture: taste and sense it does not see.

**Comments in the file are read without being asked:** each time the talk comes back to a deck that was handed over, and before it is called finished.
1. Save the answer of the tool that reads comments. `python scripts/figma_comments.py new comments.json --log log.json --pins pins.json` says what came since the last time. No Python: compare with your own last list.
2. Put the pins into `deck_look.js`: it says which page, and which words stand at the pin. "This is too close" is measured there, not guessed.
3. Mend it, and the same fault on every other page. Then one line for each: `python scripts/figma_comments.py answer log.json ID done "what changed"`, or `other`, `against`, `question`.
4. `check` names comments without a line; none may be left. Show the lines. Resolving or answering in the file needs the user's yes.

A remark that holds for more than this deck is a rule: offer to keep it for the next one. The log and the comments stay with the project.

## Order of the pages
| Page | `kind` | Says |
|---|---|---|
| Cover | `cover` | what was reviewed, the one number that matters, author and approver with role and department |
| Conclusion | `conclusion` | the answer in the title, count by level, three things in order of weight with their pages |
| At a glance | `overview` | one whole screen, four to six numbered places, four words each |
| A part begins | `part` | number, title, one sentence, what is in it with page numbers; from about 12 pages on |
| A finding | `screen`, `screens`, `table`, `contrast` | one finding a page, the serious ones first |
| Before and after | `beforeafter` | the same screen twice, large: as it is and as proposed, each changed place numbered on both, below it what the change does |
| Evidence | `charts` | one to four charts, the one that carries the title is the largest |
| What comes first | `priority` | nine fields: how much it hurts against how much of the design has to change; beside them the two to four to correct first |
| Questions | `questions` | what only the team can decide, by subject, with the department and what waits for it |
| Ideas | `ideas` | the two strongest large, the others small, each with today and proposal as a sketch |
| Limits | `limits` | what was not judged, and why |
| Appendix | `list` | every finding with level, a link that opens its place, and repair |

Which form for a finding: a rule is missing → `screen` with `gap` · one step too few or too many → `steps`, today and proposal · several places on one screen → `list`, numbers on the picture · behaviour differs by state → `screens` with a table · something is missing for some groups → `table` with a large number · the source says two opposite things → `contrast`. Never the same form twice in a row.

**Level of a finding:** `level` 1, 2 or 3 on its page, `{"text", "level"}` in the list, `levels: true` in a `stack` chart. 1 critical: people cannot go on, or are misled. 2 major: they lose time or make mistakes. 3 minor: they notice it. The conclusion says under each number what it means (`means`).

**Before and after:** the proposal is a real screen, not words: copy the frame, change what the finding asks for, give its ID. Cannot be drawn: `steps` with today and proposal instead.

**What comes first** is placed by what anybody can see in the design: a word or a value, one screen, a rule or several screens. Days and people are not there; the team says them.

| Chart | Answers |
|---|---|
| `bars` | which is the largest; `mark` the one that counts |
| `stack` | where they gather, and how serious they are there |
| `share` | how much of the whole; two to four parts |
| `line` | how it went over versions or time; the first series counts |
| `heat` | where two things meet: page and state, group and task |
| `change` | from today to the target |

A chart has a title that says what it shows, and its `source`; numbers nobody counted are not drawn. Fewer than three numbers: a sentence.

## How it is written
- **The title is the finding,** one sentence a colleague would say: "One tap gives a reserved book away", not "Return flow issue".
- **Full sentences, short ones:** who does what, what happens, whom it troubles. No notes, no word-by-word translation, the same word for the same thing on every page. Read each line aloud once.
- **Nobody asks "where is that?"** Each finding names its place as people see it in the file ("Flow v1.2 › Loans › Extend") and this name is a link that opens it: `links` beside the label, `from` under each statement, the column "Open in Figma" in the list. An ID of a frame is no place; nobody can look it up.
- **A page put into another language is looked at again:** longer words make a label run into the link beside it and a line run out of its box. Look for texts that touch each other or the edge.
- **Quote, do not describe:** the words of the source in quotation marks, in its language, with what they mean for the reader. "The change log says the opposite" tells nobody anything; "Extend removed" does.
- **Say what the document does not say as such:** "The flow does not say what the app checks first." Missing is not wrong.
- Under a picture stands what one sees there; beside it what is wrong and what would be right; below it who has to add what.
- A question is a question, with a question mark, and can be answered by one department.
- An idea names what people gain. "Not tried" stands in the label until somebody tried it.
- No codes and no numbers of findings except in the appendix. No dates, effort or people that nobody gave.

## The look
| Thing | Rule |
|---|---|
| Page | 1920 wide, at least 1080 high, higher when needed, never lower; 72 free at each side |
| Faces | titles and large numbers in a serif (Source Serif 4), all else in a plain face (Be Vietnam Pro); both carry Vietnamese accents. Page title 50 semibold, cover 134 medium, text 20 regular, heads medium |
| Main colour | the cover, the bar on top, labels, large numbers, arrows, the proposal. **Nowhere else:** grounds, lines and tables are neutral grey |
| Marks | frames and numbers on a screen in one colour the screen does not use (pink), the same beside the text |
| Red, green, amber | only for what they mean, and **never colour alone: a sign stands beside it**, a tick for good, a cross for bad, "?" for not decided. The script sets tick and cross by `tone`; `"sign"` (`good`, `bad`, `ask`, or `false` for none) sets another |
| Levels | each has a shape and a colour of its own, the same on every page: red octagon, amber triangle, light round |
| Charts | the main colour for what counts, grey for the rest, the number at the mark |
| Table | dark head with white letters, lines between columns and around the whole, light stripes. **A row coloured for its meaning: no stripes** |
| Screens | in the frame of their device (`device` for the deck or one screen: `display` in a vehicle or a machine, `phone`, `tablet`, `laptop`, `monitor`, `browser`, `none`; without it a tall screen stands in a phone, a wide one in a display), plain, no maker's design. Whole, all about equally wide, the place marked; a part cut out stands beside its screen and not much larger than in it |
| Foot | name and department, "`<Company>` Confidential", page number. Title and version only on the cover |
| Logo | the team's own picture, or a dashed place. Never drawn |

A light colour of the year serves as `second`, its deep version as `main`: white letters cannot be read on the light one.

## A team's own template
Does the team have one, or a deck it likes: read its main colour, faces, logo and the mark in its foot, and set `colors`, `fonts`, `logo` and `classification`; the layout stays. Logo: upload both pictures (coloured, white) into the target file and give their hashes: `"logo": {"color": "...", "white": "..."}`. These values belong to the team's file and are written nowhere else.

## Form of the file
`name` (of the Figma page), `author` (`name`, `department`), `classification`, `device`, `watermark` (`false`: without the small `XNM` in the corner), `colors` (`main`, `second`, `ground`, `ground2`, `line`, `head`, `ink`, `soft`, `muted`, `mark`, `bad`, `good`, `mid`, `device`, `rim`), `fonts` (`title`, `text`), `logo`, `words` (the fixed words: `part`, `inpart`, `page`, `author`, `approver`, `topic`, `question`, `department`, `waits`, `why`, `open`, `today`, `next`, `first`, `small`, `target`, `logo`, `screen`) and `pages`; every kind with its fields is in the example. The colours become variables in the Figma file: one change recolours the deck.

Parts of `side`: `gap`, `steps` (`tone` `bad` or `next`), `list`, `note`, `table`, `part`. Sketches of an idea: `change` (words or a `node` each), `flow`, `bars`. `links` is a list of `{"text", "url"}`; in a design file the address of a frame is `https://www.figma.com/design/<key>/?node-id=<id with a hyphen>`. In `contrast`, `a` and `b` are `{"text", "from": {"text", "url"}}`. A cell is text, `{"links"}` or `{"text", "tone", "sign", "level", "strong", "strike"}`; `bad` in a table names the rows that are coloured, from 0.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
