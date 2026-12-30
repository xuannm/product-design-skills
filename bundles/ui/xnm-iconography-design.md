# xnm-iconography-design

> Define and extend a product's icon set: when to use an icon, grid and stroke rules, sizes, naming, labels, states, and how to test that icons are understood. Use when creating or cleaning up icons, or when people misread them. Not for brand illustration, and not for regulated symbols.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Iconography Design

Use when icons must read as one family and be understood. An icon is a claim that a picture is faster than a word; that is true for few concepts, and only when the family is consistent.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-iconography-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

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
