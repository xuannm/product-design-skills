# A document in Figma stands on pages

For everything that is read or shown and not built: a strategy, findings, a roadmap, a journey map, a service blueprint, a spec, release notes. Screens of a product are not meant.

A long frame that is scrolled for minutes, with letters of 12, is the usual result when a document is written into Figma without a rule. Nobody can print it, show it or point at "page 4".

## Which format
| Format | For | Main text |
|---|---|---|
| **report**, 1920 × 1080 | read by each person on a screen, in Figma or as PDF: a design review, findings, a strategy, a spec. **Nothing said: this one** | 16 |
| **slide**, 1920 × 1080 | shown to a room or in a call, somebody speaks to it | 32 |
| **A4**, 1240 × 1754 | printed, filed | 32, which is about 15 pt on paper |

The small letters of a report leave room for large pictures, not for more text. It is no slide: before it is projected, build it anew as `slide`.

## Rules
| Code | Rule |
|---|---|
| PAG-01 | One format through the whole document. Too much for a page: a further page, never a longer frame |
| PAG-02 | Letters by format. **Report:** title 32, heads 20, main text and tables 16, source and page number 14. **Slide and A4:** title 52, main text 32, dense cells of a table or a map 24, source and page number 20. If it does not fit, words go or the page is divided. Letters are never made smaller |
| PAG-03 | One statement a page, and the title says it as a sentence ("Customers leave because of cooking, not because of price"). About 85 words on a slide, 110 on A4, 190 in a report; a map or a blueprint may carry more |
| PAG-04 | A picture before words: chart, map, journey, tree, screen. A table only where single values are looked up; one page in five at most, and in a review only behind the pictures |
| PAG-05 | Every number, comparison and quote has its source at the foot. What is assumed says so on the page |
| PAG-06 | The order leads to a decision: what is asked, why, the choice, what follows. What is not needed for it goes into an appendix |
| PAG-07 | "It exports as PDF" is said after one export was opened, or it is said that this was not tried |
| PAG-08 | **A finding stands beside its picture.** Each larger finding of a review has a page with the screen before and after, side by side, the place marked on it, what it does to people and what was changed. A new screen without an old one: the screen, large, and one sentence why |
| PAG-09 | **The page is used.** Content reaches down to two thirds at least. Emptier: the picture grows, or two pages become one; no text is added to fill it |
| PAG-10 | **Nobody has to look anything up.** No codes and no numbers of findings in captions, titles or running text ("(findings 6, 10, 15)"). Say the thing itself in words and show it. Numbers and codes stand in the full list at the end |

**On a wall** letters are read from far away: New York City's guide to slide decks asks for 24 points when a deck is projected, which is 48 px on a page of 1920. Main text of 32 suits a screen, a call and a PDF. For a hall take the large kinds (statement, bars, line, quote, cards), and show a journey map or blueprint one part at a time.

**The look is the team's.** Colours and font come from its design system or its own slide template. Is there a template with pages: fill that one and keep to these rules. The logo goes once into the component `Page foot`, and onto the cover.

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

`compare` has `before` and `after`, each with `caption` and, best, `node`: the ID of a frame in the same file, which is copied into the page at the right size (the original is not touched). `marks` are places on it from 0 to 1: `{"x": 0.1, "y": 0.2, "w": 0.3, "h": 0.1}`. `points` (three at most) say what it does to people and what changed. `picture` takes `node` and `marks` too. Without `node` a marked empty place is drawn; what comes back as `no_picture` still needs one. `"about": "review"` in the file checks the pages against the order above.

**The file:** `name`, `format` (`report`, `slide` or `a4`; without it `report`), `font`, `colors` (`primary`, `tint`, `accent`, `ink`, `soft`, `line`, `good`, `bad`), `words` (the fixed words in the language of the document) and `pages`. Each page has `kind`, `title`, `source` and the fields that the example shows. Lists that are too long are divided evenly. On A4 one or two smaller parts may stand below the first: `"also": [{"kind": "bars", ...}]`.

**Without a connection that writes:** give the pages as text, title and picture of each, or a deck in the form that was asked for. Do not say that something is in Figma.

## A document that is already there
`scripts/figma_document.js` reads the frames of a page in the file and names what is too long, too small, too full, too empty, cut off, without a picture, or full of codes. Set `READ` to `slide` when it is projected. Letters inside copied screens are not counted. It changes nothing. Then propose the pages; the old frame stays until somebody says that it may go.

## As PDF
In Figma: menu File, "Export frames to PDF", for all frames of the page. The names begin with 01, 02 …; look at the order of the finished file before it is sent.

**Sources:** letters for a projected deck: NYC Mayor's Office for People with Disabilities, "Accessible Slide Decks" (24 points, one idea a slide, little text). The other sizes, the number of words, "one table in five" and the order of a review are our own rules.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
