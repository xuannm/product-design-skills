# A document in Figma stands on pages

For everything that is read or shown and not built: a strategy, findings, a roadmap, a journey map, a service blueprint, a spec, release notes. Screens of a product are not meant.

A long frame that is scrolled for minutes, with letters of 12, is the usual result when a document is written into Figma without a rule. Nobody can print it, show it or point at "page 4".

## Rules
| Code | Rule |
|---|---|
| PAG-01 | One format through the whole document: **slide** 1920 × 1080 for a meeting, **A4** 1240 × 1754 for reading and printing. Too much for a page: a further page, never a longer frame |
| PAG-02 | Letters at these sizes or larger: title 52, main text 32, dense cells of a table or a map 24, source and page number 20. If it does not fit, words go or the page is divided. Letters are never made smaller |
| PAG-03 | One statement a page, and the title says it as a sentence ("Customers leave because of cooking, not because of price"). About 85 words on a slide, 110 on A4; a map or a blueprint may carry more |
| PAG-04 | A picture before words: chart, map, journey, tree, screen. A table only where single values are looked up; one page in five at most |
| PAG-05 | Every number, comparison and quote has its source at the foot. What is assumed says so on the page |
| PAG-06 | The order leads to a decision: what is asked, why, the choice, what follows. What is not needed for it goes into an appendix |
| PAG-07 | "It exports as PDF" is said after one export was opened, or it is said that this was not tried |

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
| A voice, a screen, three or four things side by side | `quote`, `picture`, `cards` |
| Values that are looked up | `table` |

Nothing measured: no `bars` and no `line`. A `map` or `canvas` from the team's own judgement says so in its source.

## With the script
Needs a connection that runs code in the file, and a yes for this file.
```
python scripts/pages.py example strategy.json      an invented strategy in 14 pages: change it or read its form
python scripts/pages.py check strategy.json        too long, too full, no picture, no source
python scripts/pages.py build strategy.json --out parts/
```
Run the parts in order in the same file; each is one call. They make a page of their own, named like the document, with real layers, colour variables, text styles, one component for the foot and PDF as export of every frame. A page of that name with something on it is not touched.

What comes back as `over` does not fit: shorten or divide and build again. Then **look at every page**: whether a line cuts a word and whether the statement is right is seen, not computed.

**The file:** `name`, `format` (`slide` or `a4`), `font`, `colors` (`primary`, `tint`, `accent`, `ink`, `soft`, `line`, `good`, `bad`), `words` (the fixed words in the language of the document) and `pages`. Each page has `kind`, `title`, `source` and the fields that the example shows. Lists that are too long are divided evenly. On A4 one or two smaller parts may stand below the first: `"also": [{"kind": "bars", ...}]`.

**Without a connection that writes:** give the pages as text, title and picture of each, or a deck in the form that was asked for. Do not say that something is in Figma.

## A document that is already there
`scripts/figma_document.js` reads the frames of a page in the file and names what is too long, too small, too full or cut off. It changes nothing. Then propose the pages; the old frame stays until somebody says that it may go.

## As PDF
In Figma: menu File, "Export frames to PDF", for all frames of the page. The names begin with 01, 02 …; look at the order of the finished file before it is sent.

**Sources:** letters for a projected deck: NYC Mayor's Office for People with Disabilities, "Accessible Slide Decks" (24 points, one idea a slide, little text). The sizes, the number of words and "one table in five" are our own rules.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
