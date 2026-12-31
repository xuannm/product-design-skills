# Pictures, notes on pictures, and the board

Read with `xnm-design-benchmark-research` when pictures are collected, annotated or shown together. Collecting is in `screenshots.md`; this page says how a picture becomes evidence and a board.

The page is held to `html-page.md` in the references of `xnm-presentation-website`: purpose first, main text 14 to 16, author, version and date in the footer.

## What can be done here
Look which tools really exist before promising anything, and say in one line what is missing.

| There is | So |
|---|---|
| a browser that can be driven | capture public pages, the same task and window for each product |
| image or web search only | find pages and official pictures; a hit is a pointer, it proves nothing until the page was opened |
| neither | work with pictures the user gives; list what to capture: product, screen, state, window |
| a video and `ffmpeg` | `python scripts/visual_board.py frames video.mp4 --at 0:03,0:07.5 --out frames/`, or `--changes` |
| Python | the board as one HTML file, checks, a plan for Figma |

No sign-in (the one exception: `public-feedback.md`), no way round a wall, no order, message or booking. A page that refuses is written down as not reached.

## The register
Each picture: `id` (VE-01) · product · feature · **state shown** · platform · version · market · language · window or device · captured · published · address · `source_type` · time in the video · how taken · limits · what it may be used for. Empty means not known; never guess a version.

| `source_type` | Carries |
|---|---|
| direct | what was on the screen that day |
| user | the same, on the user's word |
| documentation | what the maker says it does |
| marketing | what the maker wants to show. May be drawn, retouched, not yet built |
| review | what others saw, their version |
| secondary, unverified | a pointer, no judgement on it alone |

Concept studies are named as such in `state` and are not compared with products in use. A picture made or redrawn by a model is never evidence. The same picture twice counts once.

## Notes on a picture
- The place is `region`: left, top, width, height as shares of the picture (0 to 1). Measure on the picture itself; after building, open it and look whether each box sits on its thing.
- `kind`: works ✓, problem !, risk ?, interaction →, opportunity +, unclear …. Colour, sign, number and word say the same.
- `basis`: seen, estimated, inferred, hypothesis. Anything but "seen" gets a dashed box.
- One picture shows no behaviour. "A menu opens" needs two pictures or a video. Sizes, contrast, fonts and times are given only with `measured_by`, otherwise in words ("small beside the title").
- Three to six notes for a picture. Each belongs to a finding or an opportunity (`for`). What hangs together but not on a spot stands in the text.

## A sequence
Start · what is done · what appears · end; for each step its picture and time. A step that was not seen is a gap in the row, with its reason. Steps are counted (`count`) only if everything was seen from start to end (`complete`). A film that was cut or sped up gives order, not duration.

## The same conditions
Same task, state, window, language, signed in or not, a comparable plan or price. What cannot be made equal is written over the pictures (`note`). Not found is written as not found: where one looked, and never "does not have it".

## board.json
`python scripts/visual_board.py example demo/` writes a complete invented one; copy its form.

```
{"title","objective","date","language","scope",
 "products":[{"id","name","own":true for ours}],
 "evidence":[{"id","product","file","feature","state","platform","version","market","captured","published","url","source_type","timestamp","method","limits","restrictions","alt","facts":{any further condition, such as "plan":"free"}}],
 "same":["names of facts that have to be equal inside a comparison"],
 "annotations":[{"id","evidence","region":[x,y,w,h],"to":[x,y] for an arrow,"kind","basis","observation","impact","recommendation","confidence","for","measured_by"}],
 "comparisons":[{"title","evidence":[],"note"}],
 "sequences":[{"title","product","steps":[{"evidence","action","response","basis","timestamp"}],"complete","count"}],
 "criteria":[{"id","name","weight","anchors":{"1":"","5":""}}], "scores":[{"product","criterion","score" or null,"evidence":[],"why","confidence"}],
 "findings":[{"id","kind":"summary|strength|weakness|pattern|principle|avoid","text","evidence":[],"gives","costs","works_when","fails_when","alternative","cause","cause_basis":"stated|hypothesis"}],
 "opportunities":[{"id","title","gap","problem","who","improvement","benefit","downside","alternative","validate","metric","evidence":[],"findings":[],"research","scores":{"impact","evidence","difference","strategy","frequency","feasibility"},"feasibility_from","priority","must"}],
 "factors":{} to replace the weights, "concepts":[{"title","idea","file","differs"}], "missing":[{"product","what","why"}], "words":{} for headings in another language}
```
`gap`: parity, quality, shared, differentiation, need, innovation, avoid, advantage. `check` names what must be put right (stop) and what is to be said (look); `build` stops at the first kind. It cannot see whether a picture shows what its caption says: look at each one.

The page holds every picture in it, works without a network, shows notes on and off, products on and off, each picture in full size, and its sources. Open it with `xnm-browser-check` before it is handed over, wide and narrow, and look at the pictures of the run. For print or PDF: print it from the browser.

## Where it goes
| Wanted | Do | If that cannot be done here |
|---|---|---|
| Figma | `plan board.json --out plan.json`, then `xnm-figma-production`: a section for each comparison, picture as a locked layer in its proportions, each note an instance of one component, texts as text, names that say what it is. Give the link after reading the file back | say so, hand over plan, pictures and register; do not switch silently |
| A deck in Figma | `report-deck.md`, as before; pictures and notes from the same register | as said there |
| FigJam | findings, pictures and opportunities as groups with lines between them, room for remarks | the same content as a table to paste |
| A design canvas or report tool of the assistant | the same content in it, with sources, if such a tool is there | the HTML page |
| PowerPoint | one message a slide, picture large, notes as shapes of their own, source at the foot | the HTML page, and the slides as text |
| Nothing said | the HTML page if Python and pictures are there; otherwise the table with links | |

"Created" is said of something that was opened again and looked at. Pictures of others stay in the project and in the deliverable, with their source; they never go into a library, an example or a public page without the right to do so.

Order on the page: result, chances, what each way gives and costs, side by side, screen by screen, steps, matrix, our proposals (apart), what could not be shown, sources. Leave out what is empty. Pictures large, few words.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
