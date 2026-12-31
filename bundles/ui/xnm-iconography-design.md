# xnm-iconography-design

> Define and extend a product's icon set: when to use an icon, grid and stroke rules, sizes, naming, labels, states, and how to test that icons are understood. Use when creating or cleaning up icons, or when people misread them. Not for brand illustration, and not for regulated symbols.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Iconography Design

Use when icons must read as one family and be understood. An icon is a claim that a picture is faster than a word; that is true for few concepts, and only when the family is consistent.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-iconography-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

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
3. **Set the drawing rules.** Uneven although all follow the rules, one missing in a set, a set to choose, a voice of its own: `references/drawing-and-balance.md`.
   | Rule | Typical value |
   |---|---|
   | Grid | 24 × 24 with 2 px padding; key shapes (square, circle, wide, tall) of equal visual weight |
   | Stroke | One width for each size, 1.5 or 2 px at 24, near the thickness of the text beside it; round or square ends, one choice |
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
| ICO-03 | All icons follow one grid, stroke width per size, corner radius and style, and look equally heavy in a row at real size |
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

## File: `references/drawing-and-balance.md`

# Drawing and balance

For icons that follow every rule and still look uneven, for new ones beside an existing set, and for choosing a set. The eye compares weight, not the size of the box.

## 1. Same weight for the eye
| Case | Do | Start from |
|---|---|---|
| Square, circle, wide, tall in one box | the square is drawn smaller; the circle and the long shapes reach further out | on 24: square 18, circle 20, wide 20 × 16, tall 16 × 20 |
| Pointed shapes: triangle, star, arrow head | tips go beyond the edge the others keep | until its body, not its tips, looks as large |
| Sparse beside dense: a plus beside a calendar | the sparse one a little larger, the dense one loses a detail; never a second stroke | |
| Filled beside outline | a filled one looks larger: a little smaller, or fewer inner parts; a hole in it is wider than the stroke | |
| Uneven shape in a round or square button | move it until its body sits in the middle. A play triangle goes towards its tip, by at most a sixth of its width | half of that, then look |
| A mark hanging on: badge, plus, slash | the main shape keeps its place and is cut free round the mark by about one stroke | |

The move belongs in the drawing (empty room on one side), not in each place that uses it.

## 2. Stroke
- **It belongs to the text beside it.** At the size in use the stroke is about as thick as the upright of the letters. Heavier text, heavier icon; where the set has weights, take that of the text. Emphasis on one of the two is a decision, not a leftover.
- **Scaling a drawing scales its stroke.** 1.75 on 24 becomes 1.2 at 16 and looks pale beside bold text; at 48 it becomes 3.5 and looks like a toy. So "one stroke" means one for each size: relatively thicker when small, finer when large.
- **Light on dark looks heavier:** a slightly finer grade there, if the set has one.
- **Small:** first take out inner detail, then widen gaps, then thicken. Two strokes that nearly touch become one.

## 3. Character
A set has its own voice through **one** decision held everywhere, taken from the shape and type of the product: ends round or cut, corners as in its buttons, a gap at the same place, one angle for every slant. Two such ideas make riddles. Common actions (search, close, share, back) keep their usual picture; the voice is in how they are drawn. A form of the brand put in as an icon is read by what it means elsewhere: four corner marks are "full screen", also when they are the signature of the product. In an app the platform's own picture for these goes first.

Large pictures for empty screens or features are illustrations: `imagery-and-motion.md` in the references of `xnm-art-direction`. An icon blown up does not replace one.

## 4. A foreign set, a missing icon
1. **One set.** Try it on the ten hardest concepts of the product before choosing, not on "home" and "search". Has it the sizes, weights, filled forms and the licence that are needed?
2. **One is missing:** first a word instead; then build it from parts of the set (its page, its arrow, its circle); only then draw it new.
3. **One from elsewhere** is redrawn on the grid, not only recoloured. Marks of other companies are not redrawn; they keep their rules.

## 5. Look
All icons in one row at the real size, on the real ground, between real words. Blur it: a dark spot is too heavy, a hole too light. Turn the row upside down so that meaning does not distract. Then the groups that really stand together: tab bar, toolbar, list, selected beside not selected. Correct the two or three that stand out, then stop. Not seen at real size is "not checked".

## Where the numbers come from
| Number | Label | Source |
|---|---|---|
| Key shapes 18, 20, 20 × 16, 16 × 20 on 24 | Platform | Material Design, system icons, https://m1.material.io/style/icons.html (an older edition; a start, not a duty) |
| Size adjusted to visual weight, icon weight as text weight, padding for optical centring | Platform | Apple, Icons, https://developer.apple.com/design/human-interface-guidelines/icons |
| Stroke changes with size; finer grade for light on dark | Platform | Google, Material Symbols guide, https://developers.google.com/fonts/docs/material_symbols |
| A sixth of the width | Judgement | Geometry: from the middle of a triangle's box to its centre of mass. Tried on one rendered button |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
