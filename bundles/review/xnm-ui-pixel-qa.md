# xnm-ui-pixel-qa

> Geometry inspection of screens in Figma. Use for a precise defect list before handover. Not for token and naming rules (xnm-design-system-lint), judgement of hierarchy and balance (xnm-visual-design-review), or comparing a build with the design (xnm-design-build-parity).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# UI Pixel QA

Use when the user wants "pixel-peeping" UI defects found: fractional px, 1–2 px misalignment, off-grid spacing, raggedness between screens of the same kind, overlaps, clipped text, layout breaking in translation. Complements `xnm-design-system-lint` (tokens) and, where `xnm-globalization` is installed, `xnm-translation-check` (string length).

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-ui-pixel-qa.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- A Figma link with `node-id` (page, section or list of frames).
- The design system's grid: spacing step (default 4 or 8), column grid, safe area / screen margins; target display resolution (mobile @2x/@3x, web in CSS px, embedded displays usually 1:1 px).
- (Optional) the translation Excel for break testing.

## Process
1. **Read geometry**: `get_metadata` (x, y, width, height). Its x and y count from the layer that holds the element: add them up before comparing across parents. The box of a text is its line, not its letters. To also read auto layout (padding, itemSpacing), stroke, textAutoResize, textTruncation, rotation, clipsContent and absolute position: read-only access through the Figma write tool (load its guidance first), in batches.
2. **Run the geometry checks** by script (Python) on the data read.
3. **Compare screens of the same kind** (same template): header, Back button, tab bar and title positions must match to the pixel.
4. **Look at screenshots** (`get_screenshot`, maxDimension ≥ 1600 where needed) to confirm visible defects; a defect present only in the data with no visible effect drops to Minor.
5. **Translation break test** (optional; needs consent because it writes to the file): duplicate the screens to a page `QA – Pseudo L10N` (originals untouched), replace each text with the longest translation from the Excel (or pseudo-localisation with accents Âççéñţ, lengthened by the size of the source string, because short strings grow far more than long ones. A commonly cited guideline for text translated from English: up to 10 characters, 2 to 3 times the length; 11 to 20, about 2 times; 21 to 30, 1.6 to 1.8 times; 31 to 50, 1.4 to 1.6 times; 51 to 70, about 1.4 times; over 70, about 1.3 times. Use the upper value for buttons and labels, and say which factors were used), then read the bounds again + capture to find overflow, overlap, pushed elements. Report the list of nodes created so they can be deleted afterwards.

## Checks
| Code | Check | How detected | Level |
|---|---|---|---|
| PX-01 | Fractional coordinate / size (x, y, w, h not an integer, e.g. 12.5) | `abs(v - round(v)) > 0.01` on absolute coordinates | m where the element is drawn blurred or shifted at the target display scale (M for a 1 px rule or an icon); otherwise list it under "Data defects with no visible effect", outside the count of design defects. A fractional value that is a whole pixel at the target scale (0.5 at @2x) and a deliberate optical offset are not defects |
| PX-02 | 0.5 px stroke, or a stroke sitting between pixels (a blurred line on a 1x display) | strokeWeight, strokeAlign + coordinates | m |
| PX-03 | Spacing / padding off the grid step (e.g. 13, 17 on a grid of 4) | gap between adjacent siblings, padding, itemSpacing `% step != 0` | m |
| PX-04 | 1–3 px misalignment: elements nearly aligned but not sharing an edge/centre | cluster left/right/centre edges, difference 0 < d ≤ 3 px | M |
| PX-05 | Uneven gaps in a list / grid (items 16, 16, 18, 16) | standard deviation of gaps > 0 | M |
| PX-06 | Inconsistency between screens of one template (header, Back button, title differ in position/size) | compare bounds of same-named / same-component elements across frames | M |
| PX-07 | Unintended overlap (text over icon, buttons over each other) | intersecting bounds of sibling nodes that are not backgrounds/overlays | M (C if it covers a warning or a safety-critical element) |
| PX-08 | Clipped text: fixed height smaller than content, clipsContent cutting text, unintended ellipsis | textAutoResize = NONE + screenshot comparison; textTruncation | M |
| PX-09 | An element outside the frame / safe area / under a system bar | bounds outside the frame or the safe margins | M |
| PX-10 | An icon not at a standard size or not centred in its touch target | compare size with the icon set, icon centre vs target centre | m |
| PX-11 | An image scaled beyond its native resolution or with a distorted ratio | scaleMode, frame ratio vs image | m |
| PX-12 | Text baselines misaligned on one row; fractional line-height | y + estimated ascent; lineHeight | m |
| PX-13 | Hidden / empty / opacity 0 layers left in handover screens | visible=false, opacity=0, empty frame | m |
| PX-14 | Accidental 0.x° rotation | rotation non-zero but < 1° | m |
| PX-15 | Breaks in translation: overflow, wrapping that pushes other elements, squashed buttons, overlapping text, clipped text, centring thrown off, RTL not mirrored | step 5 | C if content/safety is lost, otherwise M |
| PX-16 | A component without auto layout, so it does not grow with long text | layoutMode = NONE on a container holding text | M |

Default thresholds can change with the design system; skip nodes inside a locked component library if the user only wants screens inspected.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Finding | "Things look misaligned." | "The second card starts at x = 40.25; the other three at x = 40 (PX-01, PX-04)." |
| Spacing | "Uneven spacing." | "Gaps between the five chips: 12, 12, 12, 14 (PX-05)." |
| Clipping | "Text might get cut." | "The title layer is 96 px wide, fixed, clipping on; the text needs 109 px (PX-08)." |
| Noise | Every 0.5 px difference inside icons | Differences that a user or a developer would meet; vector details inside an icon component are skipped |
| Translation | "Will break in German." (guess) | "With the longest translation from the file (German, 31 characters) the button text wraps to two lines." |

## Output
```
# UI Pixel QA – <scope> – <date>
Frames: <n> · Nodes scanned: <n> · Grid: <step> px
Summary: C · M · m | By type: PX-04 <n>, PX-08 <n>, …
## Visible defects (first)
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## Inconsistencies between screens of one template
## Translation break test results (by language, with before/after captures)
## Data defects with no visible effect (grouped, Minor)
```
Automatic fixes (rounding coordinates, snapping spacing to the grid) only with the user's consent, in small batches, listing the changes beforehand and reporting afterwards.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
