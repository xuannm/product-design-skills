# xnm-rtl-ltr-bidi-review

> Check right-to-left and bidirectional behaviour in designs (Arabic, Hebrew, Persian, Urdu). Use before releasing a right-to-left locale. Not for whether translated text fits its container (xnm-visual-qa or xnm-translation-check).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# RTL / LTR / Bidi Review

Use when a product has right-to-left languages (Arabic, Hebrew, Persian/Farsi, Urdu) or the RTL version of a design needs checking.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-rtl-ltr-bidi-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Core principle
Mirror what expresses **reading order / time / navigation within the interface**. Do **not** mirror what expresses the **physical world** or a **standardised symbol**. Getting the second group wrong can mislead, and in some industries it is dangerous.

### Must mirror
- Overall layout: column order, horizontal lists, tabs, breadcrumbs, steppers, Back/Next buttons, the app navigation bar.
- Text alignment: text right-aligned; an icon that precedes text moves to the right.
- Icons with interface direction: back / forward arrows, chevrons opening a sub-list, the "send" icon, list icons with bullets.
- General progress bars (loading, installing), value sliders, toggles (on state on the left).
- Swipe to go back, the direction a drawer opens.

### Must not mirror
- Anything showing a real-world direction or position: maps, compass, route arrows, diagrams of a physical object seen from above or the side.
- Standardised symbols and regulated signs.
- Media controls play/pause/seek (international convention, kept LTR) and the media progress bar – confirm with the platform guideline (Material Bidirectionality, Apple HIG Right-to-left), because brands handle it differently.
- Analogue clocks, refresh icons turning clockwise, check marks, logos, photographs.
- Phone numbers, codes, identifiers, URLs, email addresses: always shown LTR within an RTL line.
- An industry pack lists the sector's own items for this group.

## Checks
| Code | Check | Level |
|---|---|---|
| BIDI-01 | An RTL design exists for the main screens (or the mirroring rules are written in the spec) | M |
| BIDI-02 | An element of the "must not mirror" group is mirrored | M (C where the direction carries a real-world or safety meaning) |
| BIDI-03 | An element of the "must mirror" group is not mirrored (Back pointing the wrong way, stepper in the wrong order) | M |
| BIDI-04 | Mixed RTL + LTR strings (an English song title in an Arabic UI, the unit "km", numbers): correct display order, punctuation not jumping to the wrong side | M |
| BIDI-05 | Numerals: Western Arabic or Eastern Arabic digits chosen by market/language; consistent across the product | M |
| BIDI-06 | The font supports Arabic glyphs and joining forms; line height is enough for marks above/below; no clipped characters | C |
| BIDI-07 | Truncation follows the direction of the paragraph: text is cut at the end of the line, which is the left side in a right-to-left paragraph and the right side in a left-to-right one; the ellipsis sits there. Check a pure RTL sentence and one that contains numbers or Latin codes separately, on the target platform | M |
| BIDI-08 | Keyboard / screen reader focus order follows the reading direction | M |
| BIDI-09 | Icons containing Latin letters ("A", "ABC", "Aa") have a suitable or neutral version | m |
| BIDI-10 | Animations and page transitions run the right way (entering from the left in RTL) | m |
| BIDI-11 | Voice / TTS reads mixed strings and units correctly | m |
| BIDI-12 | The design uses auto layout / constraints so dev can mirror by a direction property instead of redrawing each screen | m |

## Process
1. Identify the RTL languages, market, numeral style.
2. Inventory the LTR and RTL screens (if any) and pair them by ScreenID.
3. Classify each directional element: `Mirror / Do not mirror / Decision needed`; compare with the RTL version.
4. If there is no RTL version and the user agrees: create a preview on a page `QA – RTL` (duplicate, flip the layout of the mirror group, leave the no-mirror group as is, replace strings with the RTL translation from the Excel) – load the Figma writing guidance first, and never edit the originals.
5. Report.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Mirroring | "RTL looks wrong." | "The back arrow still points left in the Arabic variant; it should point right (BIDI-03)." |
| Not to mirror | Media controls flipped | Play, timelines of media, clocks and real-world directions keep their direction (BIDI-02) |
| Mixed text | "Numbers look odd." | "The phone number renders as '8765 4321 55 971+': the plus sign has moved to the end (BIDI-04)." |
| Scope | Arabic checked on one screen | Each screen and each state in RTL, including dialogs and empty states |
| Fix | "Flip the layout." | "Isolate the number as left-to-right; mirror the arrow asset." |

## Output
```
# RTL Review – <scope> – <date>
RTL languages · Numerals
## Directional element table (element × rule × current state × right/wrong)
## Findings (code, level, node-id, evidence, proposal)
## Decisions for the product owner (media controls, numeral style)
```
Recommend a re-check with a native speaker on a real device; an assessment from Figma does not replace real text rendering.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
