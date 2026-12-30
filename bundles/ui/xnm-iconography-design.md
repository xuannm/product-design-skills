# xnm-iconography-design

> Define and extend a product's icon set: when to use an icon, grid and stroke rules, sizes, naming, labels, states, and how to test that icons are understood. Use when creating or cleaning up icons, or when people misread them. Not for brand illustration, and not for regulated symbols.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Iconography Design

Use when icons must read as one family and be understood. An icon is a claim that a picture is faster than a word; that is true for few concepts, and only when the family is consistent.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-iconography-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- The concepts that need icons, and where each appears (navigation, button, status, list).
- The existing set, or the library the product uses.
- Platforms and their icon conventions; the smallest size on screen.
- Markets and cultures served.

## Process
1. **Decide whether each concept needs an icon.**
   | Use | Do |
   |---|---|
   | A concept with a widely known icon (search, close, home, settings, share) | Icon; label where there is room |
   | A concept without one (most business functions) | Text label; an icon only as support beside the label |
   | Status | Icon plus colour plus text |
   | Decoration | Avoid in task areas |
   An icon without a visible label is acceptable only for universal icons, or in toolbars of expert tools with tooltips.
2. **Audit the existing set:** duplicates for one meaning, one icon used for two meanings, mixed styles.
3. **Set the drawing rules:**
   | Rule | Typical value |
   |---|---|
   | Grid | 24 × 24 with 2 px padding; key shapes (square, circle, wide, tall) of equal visual weight |
   | Stroke | One width, 1.5 or 2 px at 24; round or square ends, one choice |
   | Corners | One radius for outer corners |
   | Style | Outline or filled: one as the default; the other only as the selected state |
   | Detail | Nothing thinner than the stroke; gaps of at least 2 px |
   | Perspective | Flat, front-on |
   | Pixel fit | Straight edges on whole pixels |
4. **Define sizes:** a small set such as 16, 20, 24 and 32. Below 20, redraw with less detail rather than scaling. The icon's box is fixed; the touch target around it is larger.
5. **Choose the metaphors.** Prefer the convention users already know over an original idea. One meaning per icon and one icon per meaning across the product. Avoid text inside icons, and hands, gestures, animals and religious or national symbols, which vary in meaning between cultures. Icons that imply direction (back, forward, send, undo) are mirrored for right-to-left languages; those that do not (clock, media play, check) are not.
6. **Name the icons** by what they show, not by where they are used (`trash`, not `delete-invoice`), with a suffix for variants (`-filled`, `-16`).
7. **Give every icon a text alternative** in use: the visible label, or an accessible name for an icon-only control; decorative icons are hidden from assistive technology.
8. **Colour and states:** icons take the colour of the text beside them; at least 3:1 contrast when they carry meaning; selected, disabled and hover follow the component.
9. **Test comprehension** for any new or doubtful icon before release: show it without a label and in context to people from the target users, ask what it means or what would happen on pressing it, and count correct answers. Keep an icon without a label only when the great majority answer correctly; otherwise add the label or change the icon.
10. **Record each icon:** name, meaning, where used, sizes, mirroring.

## Rules
| Code | Rule |
|---|---|
| ICO-01 | One icon has one meaning in the product, and one meaning has one icon |
| ICO-02 | Icons without a visible label are limited to universally known ones, and still have an accessible name |
| ICO-03 | All icons follow one grid, stroke width, corner radius and style |
| ICO-04 | Filled and outline versions of an icon mean selected and unselected, never two different things |
| ICO-05 | Icons carrying meaning have at least 3:1 contrast and are not the only signal of a status |
| ICO-06 | Small sizes are redrawn, not scaled down with lost detail |
| ICO-07 | Directional icons mirror in right-to-left layouts; non-directional ones do not |
| ICO-08 | No text inside icons; no culturally specific gestures or symbols |
| ICO-09 | A new icon without a label is tested for comprehension before release |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Need | An invented glyph alone for "Reconcile accounts" | The label "Reconcile", with or without a supporting icon |
| Consistency | 1 px and 2 px strokes, outline and filled, three libraries mixed | One 24 grid, 1.5 px stroke, outline default, filled for selected |
| Meaning | A star for "favourite" here and "rate" there | Star = favourite everywhere; rating uses its own control |
| Label | A row of five unlabelled icons in a bottom bar | Icons with labels beneath |
| Small size | A 24 px icon scaled to 12 px, lines blurred | A 16 px drawing with fewer details |
| Access | Icon button with no name | Accessible name "Delete invoice" |
| Evidence | "It is obvious" | 18 of 20 participants named the action correctly without a label |

## Output
```
# Iconography – <product> – <date>
## Where icons are used and where text is used instead
## Audit: duplicates, conflicts, style mixes
## Drawing rules: grid, stroke, corners, style, sizes
## Icon register: name · meaning · where used · sizes · mirrored? · label or accessible name
## New icons proposed, with the convention each follows
## Comprehension test plan or results
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
