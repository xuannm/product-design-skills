# A document in Figma stands on pages

For everything that is read or shown and not built: a strategy, findings, a roadmap, a journey map, a service blueprint, a spec, release notes. Screens of a product are not meant.

Two usual results are not wanted: one long frame that is scrolled for minutes with letters of 12, and a stack of pages that all look alike, title, table, text. Nobody can point into the first, nobody remembers the second.

**Contents:** Which format · One look for every deck · Rules · Cover, title, logo · Four kinds of page, four looks · Which picture · A design review on pages · With the script · A document that is already there · As PDF

## Which format
| Format | For | Main text |
|---|---|---|
| **report**, 1920 wide, at least 1080 high, higher when its content needs it | read by each person on a screen, in Figma or as PDF: a design review, findings, a strategy, a spec. **Nothing said: this one** | 20 |
| **slide**, 1920 × 1080 | shown to a room or in a call, somebody speaks to it | 32 |
| **A4**, 1240 × 1754 | printed, filed | 32, which is about 15 pt on paper |

The small letters of a report leave room for large pictures, not for more text. It is no slide: before it is projected, build it anew as `slide`.

## One look for every deck
Research, strategy, roadmap, benchmark, review, in Figma, PowerPoint or any other slides: **the same cover, faces, colours, tables and foot**, so that what a team shows looks like one series. A template of the team changes the values, not the layout.

| Thing | Value on a page of 1920 |
|---|---|
| Faces | cover, titles, heads, large numbers in a serif (Source Serif 4); all else plain (Be Vietnam Pro). Not there: another serif and plain face that carry the accents of the language |
| Main colour `#0A6E78`, light one `#85CED1` | cover, bar on top, label, large numbers, and **the one thing a chart points out; everything else in it is grey** `#A9B2BE` |
| Neutral | text `#1F2632`, second text `#5B6573`, grounds `#F4F5F7`, lines `#DDE1E7`, head of a table `#2B3442` with white letters |
| Marks on a screen | `#DB2777` |
| Levels (critical, major, minor) | a shape and a colour each, the same on every page: red octagon, amber triangle, light round; what a level means is said once |
| Good, bad, not decided | a tick, a cross, "?" in a filled circle beside the word, in green, red, amber: told apart without seeing colour, also in print |
| Cover | filled with the main colour, thin rings on the right with one large number if there is one, title 124, cards for author and approver with name, role, department, and the mark of confidence |
| Page | bar 8 high, label in spaced capitals 20, title 50 semibold, 72 free at each side, logo at the top right |
| Foot | a thin line, name and department, "`<Company>` Confidential", source, page number in two digits |
| Mark | `XNM`, 11 high, pale, in the corner at the bottom right, below everything else; `"watermark": false` leaves it out. By hand or in PowerPoint the same |

| What it is | Built with |
|---|---|
| Results of a review or an audit | `review-deck.md`, `scripts/review_deck.py` |
| Everything else in a Figma design file | `scripts/pages.py`, below |
| PowerPoint, Google Slides, a Figma Slides file | these values and the rules of this page with the tool that is there; on slides of 13.33 inches a pixel here is half a point |

## Rules
| Code | Rule |
|---|---|
| PAG-01 | One width through the whole document. **A report page is 1080 high and grows when its content needs more; it never shrinks below 1080.** One table stays whole on one page. Pages of one row that end at different heights below 1080 look like a mistake. Slides and A4 have a fixed height; what does not fit goes onto a further page. One subject a page in every format: a high page is no place for a second subject |
| PAG-02 | Letters by format. **Report:** title 50 under a small label of 20, heads 26, main text 20, tables 18, source and page number 17. **Slide and A4:** title 52, main text 32, dense cells of a table or a map 24, source and page number 20. If it does not fit, words go or the page is divided. Letters are never made smaller. **Weights:** the title of a page semibold, heads and what has to stand out medium, running text regular, the title of the cover medium because its size is enough. Only a very large number may be heavy. Rank comes from size, colour and room |
| PAG-03 | One statement a page, and the title says it as a sentence ("Customers leave because of cooking, not because of price"). About 85 words on a slide, 110 on A4, 190 in a report; a map or a blueprint may carry more |
| PAG-04 | A picture before words: chart, map, journey, tree, screen. A table only where single values are looked up; one page in five at most, and in a review only behind the pictures |
| PAG-05 | Every number, comparison and quote has its source at the foot. What is assumed says so on the page |
| PAG-06 | The order leads to a decision: what is asked, why, the choice, what follows. What is not needed for it goes into an appendix |
| PAG-07 | "It exports as PDF" is said after one export was opened, or it is said that this was not tried |
| PAG-08 | **A finding stands beside its picture.** Each larger finding of a review has a page with the screen before and after, side by side, the place marked on it, what it does to people and what was changed. A new screen without an old one: the screen, large, and one sentence why |
| PAG-09 | **The page is used.** On every page content reaches down to two thirds at least. Emptier: the picture grows, or two pages become one; no text is added to fill it |
| PAG-10 | **Nobody has to look anything up.** No codes and no numbers of findings in captions, titles or running text ("(findings 6, 10, 15)"). Say the thing itself in words and show it. Numbers and codes stand in the full list at the end |
| PAG-11 | **What kind of page it is shows before a word is read.** Finding, question, idea and limit each have a label above the title and a look of their own (below). A page whose purpose somebody has to ask about is built anew or goes |
| PAG-12 | **No two pages in a row with the same layout.** The layout comes from what is said: a gap is a flow with a hole in it, a contradiction two boxes with ≠ between them, a wrong word the word struck out beside the right one, a count a very large number. Picture left and three paragraphs right, page after page, is no design |
| PAG-13 | **Tables have lines between the columns** as well as between the rows, thin and light, a dark head with white letters that stands out, a line around the whole table, left and right too, and light grey stripes. **Where a row is coloured because it means something, no stripes:** two meanings of colour fight each other. Without them the eye slips into the next column |
| PAG-14 | **No dates that nobody gave.** No weeks, sprints, hours or people on a page unless they come from the team; what waits for what may stand there, because it is a fact |
| PAG-15 | **One family of colour.** The full main colour fills the cover and nothing else; inside it is for letters, lines and small marks. Used sparingly: grounds, lines and tables are white and neutral grey. No dark page, no large filled block and no second strong colour in between; red and amber only for what they mean |
| PAG-16 | **Pictures in one scale.** A part of a screen is shown in its screen, with the place marked, as wide as the other screens of the document (half the page or more). Cut out it stands beside that screen and not much larger than in it. A small part blown up next to small screens turns the importance round |
| PAG-17 | **Sentences people would say.** Written in the language of the document: English, unless the project is set up in another language or the user names one; not translated word by word and not shortened to notes: who does what, in full, with the same word for the same thing on every page. Read each title and each line aloud once; what one would not say to a colleague is written anew |

**On a wall** letters are read from far away: New York City's guide to slide decks asks for 24 points when a deck is projected, which is 48 px on a page of 1920. Main text of 32 suits a screen, a call and a PDF. For a hall take the large kinds (statement, bars, line, quote, cards), and show a journey map or blueprint one part at a time.

**The look is the team's.** Colours and font come from its design system or its own slide template. The main colour is one variable with its tints beside it, so that one change recolours the document; nobody named one: a deep, calm colour that the shown screens do not use themselves. A light colour of the year serves as the tone beside it, in its deep version as the main colour: white letters on the light one cannot be read. **Two faces at most:** for a scholarly or festive look a serif for cover, titles and large numbers, a plain face for everything small. Look at the accents of the language in that face before choosing. Is there a template with pages, or a deck it likes: take over its cover, title, foot, colours and type, never its content, names or logo.

## Cover, title, logo
- **Cover:** the whole page in the main colour, a very large title (at least twice the title of a page), one line on what it is about, version and date, two cards for author and approver, each with name, role and department, and one sign for the subject, such as the one number that matters in a circle. What nobody gave stays `<Name>`, `<Role>`, `<Department>`. **Foot of a page:** name and department of the author, standing out; "`<Company>` Confidential", or the mark the company uses, quiet; the page number; the source where there is one. The cover carries the mark too. A company nobody named stays `<Company>`. No title and no version there: both are on the cover.
- **Title of a page:** a thin bar of the main colour at the top edge, a label in capitals with wide spacing in the main colour, below it the title in semibold, 50 or larger. Always in the same place.
- **Logo:** no file from the team, no logo. A dashed box "LOGO" marks its place on the cover and at the top right. It is one component, so that it is filled in once. Never draw one or take one from the web.
- **Parts:** from about 12 pages on each part begins with a page of its own, and it does not look like the cover: **only the cover is filled with the main colour.** Light ground; on the left the number in the main colour, very large and heavy, the title in capitals or clearly larger than any other text there, and one sentence; on the right what the part holds, each with its page.

- **Room at the sides:** 72 on a page of 1920. More is given away; pictures and tables take the width.
- **Marks on a screen** (frames, numbers) have one colour in the whole document that the screen itself does not use, such as pink on a blue one, and the same number stands in the same colour beside its text.

## Four kinds of page, four looks
| Kind | Seen at once by | Holds |
|---|---|---|
| **Finding** | white ground, one large picture or diagram, the place marked | what is wrong, what it does to people, the wanted state beside it |
| **Question** | a list grouped by subject, the subjects in tinted fields on the left, numbers in circles | the question, the department that can answer it, what waits for it. More than four equal cards are hard to read |
| **Idea** | a light grey ground, white cards, each with a large number, a head and a sketch of today and proposal. The strongest one or two are large, the others small: five equal columns convince nobody | what gets better; "not tried with people" where that holds |
| **Limit** | grey ground, dashed frame, a title such as "This report does not say anything about ..." | what was not judged, large, and why, under it, as easy to read as anything else. A limit that belongs to one finding stands at that finding instead |

A full-size screen with numbered places early in the document, each number with four words beside it, shows more than a page of totals.

## Which picture
| To show | Kind |
|---|---|
| What is asked for, with two or three numbers | `statement` |
| What is largest, a ranking | `bars` |
| How it goes over time | `line` |
| Where we stand among others | `map` (two axes), `canvas` (what others offer, what we leave out) |
| From today to the target | `targets` |
| Principles, with what each costs | `tradeoffs` |
| What we do and what we leave | `choice` |
| From the goal to the work | `tree` |
| Now, next, later | `roadmap` |
| One person through time: does, feels, touches, goes wrong, chance | `journey` |
| Who does what behind it, where it fails | `blueprint` |
| What was wrong and what it is now | `compare` |
| A voice, a screen, three or four things side by side | `quote`, `picture`, `cards` |
| Values that are looked up | `table` |

Nothing measured: no `bars` and no `line`. A `map` or `canvas` from the team's own judgement says so in its source.

## A design review on pages
**In a Figma file there is a ready way: `review-deck.md`** with `scripts/review_deck.py`, one look and one order for every review. What follows holds for other documents and by hand.

It is read like a presentation of a design, not like a test record.

| Page | Holds |
|---|---|
| 1 | The conclusion in two sentences, what is good and stays, the new design as one large picture |
| 2 to 4, at most 6 | One larger finding each, as `compare`. Several findings with one cause share a page |
| next | The new way through: the screens in order, each with one line on what is better for the person |
| next | What has to be decided, by whom |
| Appendix | The full list with levels and codes, what was checked, what could not be judged |

The screens are real: copies of the frames in the file, or exports. The pages carry no more than the reader needs to agree or object; whoever repairs works from the appendix or the tracker.

| Weak | Strong |
|---|---|
| Nine pages, eight of them tables | Three pairs of screens, then one table at the end |
| Under a screen: "Filter improved. (findings 3, 8, 12)" | Under a screen: "The filter stays while the list moves; before, people scrolled back up to change it" |
| A plan with weeks that nobody asked for | The questions that are open, with what waits for each |
| Page after page of title, table, text | A cover, a screen with five marked places, a flow with a hole, a list at the end |
| A small part blown up to a third of the page, the whole screens as thumbnails | Every screen 850 to 1100 wide, the place marked in it |
| "No confirmation step noted" | "The document does not say whether people have to confirm" |
| A table above, the lower half empty | Two screens of 850 wide, two lines under each |

## With the script
Needs a connection that runs code in the file, and a yes for this file.
```
python scripts/pages.py example strategy.json      an invented strategy in 14 pages: change it or read its form
python scripts/pages.py check strategy.json        too long, too full, no picture, no source
python scripts/pages.py build strategy.json --out parts/
```
Run the parts in order in the same file; each is one call. They make a page of their own, named like the document, with real layers, colour variables, text styles, one component for the foot and PDF as export of every frame. A page of that name with something on it is not touched.

What comes back as `over` does not fit: shorten or divide and build again. `empty` names pages that are used by less than two thirds. Then **look at every page**: whether a line cuts a word and whether the statement is right is seen, not computed.

`compare` has `before` and `after`, each with `caption` and, best, `node`: the ID of a frame in the same file, which is copied into the page at the right size (the original is not touched). `marks` are places on it from 0 to 1: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`. `points` (three at most) say what it does to people and what changed. `picture` takes `node` and `marks` too. Without `node` a marked empty place is drawn; what comes back as `no_picture` still needs one. On any page `label` is the line above the title and `role` its kind: `finding`, `question`, `idea` or `limit`. `"about": "review"` in the file checks the pages against the order above.

On the cover `author` and `approver` take `name`, `role`, `department`; `number` takes `value` and `label`. **The file:** `name`, `format` (`report`, `slide` or `a4`; without it `report`), `author`, `department` and `classification` (for the foot; without it "`<Company>` Confidential"), `title_font` and `font` (without them the two faces above), `colors` (`primary`, `second`, `tint`, `muted`, `head`, `mark`, `ink`, `soft`, `line`, `good`, `bad`; without them the look above), `logo` (`color` and `white`: hashes of pictures uploaded before), `words` (the fixed words in the language of the document) and `pages`. Each page has `kind`, `title`, `source` and the fields that the example shows. Lists that are too long are divided evenly; a table in a report stays whole. On A4 one or two smaller parts may stand below the first: `"also": [{"kind": "bars", ...}]`.

**Without a connection that writes:** give the pages as text, title and picture of each, or a deck in the form that was asked for. Do not say that something is in Figma.

## A document that is already there
`scripts/deck_look.js` looks over the pages of any deck for texts that touch, leave their box or are covered, after building and after each change ("After building" in `review-deck.md`). `scripts/figma_document.js` reads the frames of a page in the file and names what is too long, too small, too full, too empty, cut off, without a picture, or full of codes. Set `READ` to `slide` when it is projected. Letters inside copied screens are not counted. It changes nothing. Then propose the pages; the old frame stays until somebody says that it may go.

## As PDF
In Figma: menu File, "Export frames to PDF", for all frames of the page. The names begin with 01, 02 …; look at the order of the finished file before it is sent.

**Sources:** letters for a projected deck: NYC Mayor's Office for People with Disabilities, "Accessible Slide Decks" (24 points, one idea a slide, little text). The other sizes, the number of words, "one table in five" and the order of a review are our own rules.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
