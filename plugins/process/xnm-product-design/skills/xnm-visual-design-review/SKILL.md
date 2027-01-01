---
name: xnm-visual-design-review
description: "Judge how a screen looks and reads: hierarchy, contrast, balance, scale, grouping, whether it could be anybody's; with marks on the picture, and two versions compared if wanted. Use to improve a design that is correct but hard to scan, flat or crowded. Not for token checks (xnm-design-system-lint), measured pixel defects (xnm-ui-pixel-qa), accessibility (xnm-accessibility-review), general usability (xnm-heuristic-evaluation), composing a new screen (xnm-visual-hierarchy-design) or a new look (xnm-art-direction)."
user-invocable: false
---

# Visual Design Review

Use when a design is correct and usable on paper but hard to scan, flat, crowded or unbalanced, and the team needs reasons rather than taste. Visual design principles describe how people read a composition; applying them makes a screen easier to use as well as better to look at.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-visual-design-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `review`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Figma links with `node-id` or screenshots; the platform and typical viewing size.
- The purpose of each screen and its single most important element or action.
- The brand guidelines and design system, which take precedence over general advice.

## The five principles
| Principle | What it means | What to look for |
|---|---|---|
| Scale | Relative size signals importance | Is the most important element the largest? Are there only a few distinct sizes (about three), used consistently? |
| Visual hierarchy | The eye is led through elements in order of importance | Squint test: what stands out first, second, third, and is that the intended order? Do size, weight, colour and position agree? |
| Balance | Visual weight is distributed around an axis, symmetrically or not | Does one side feel heavy or empty? Is the asymmetry deliberate? |
| Contrast | Difference makes things distinct and marks what matters | Do different things look different enough, and similar things the same? Is emphasis reserved for what deserves it? |
| Gestalt | People see grouped elements as related | Proximity (near things belong together), similarity, common region (a shared container), continuity and alignment, closure |

More laws of seeing, with their limits (common region, von Restorff, banner blindness, aesthetic-usability): `principles.md` in the references of `xnm-heuristic-evaluation`.

## Three depths
| Asked for | Do |
|---|---|
| "Quick look", one screen | First seconds, the checks that matter, at most five findings |
| Nothing said, "what is wrong here", "polish it", "which of the two" | The process below, with `references/critique.md`: what a finding holds, how far to go, when nothing is wrong |
| "Before release", "rate it", rounds of correction | Also `references/rubric.md`: gates, points with evidence, a separate reviewer where one can be started, comparison of versions |

The maker looks at own work: `references/visual-gate.md` alone.

Only the letters are in question, or a finding on them needs its cause: `optical-setting.md` in the references of `xnm-typography-system`.

"Good, average or like all the others?", "clean but dull", "to the next level": `references/levels.md`: correct, polished or distinctive, which one this screen needs, and the step that leads there. The word also stands in the conclusion of a longer review.

"Does it look generic", "is it made by a machine": `references/generic-patterns.md` alone.

"Mark it on the picture": `references/critique.md`, `scripts/annotate.py`. The project keeps its direction, patterns, gates and weights in a workbook: read it first; `assets/Visual-Review-Config.xlsx` is an empty one, never required.

A judgement on how something looks needs a picture that was opened. With code or a description only, call it a static review and list what was not seen. To correct in rounds until it holds: WF-11 of `xnm-design-workflows`.

## Process
1. For each screen, write its purpose and the one thing a user should notice first.
2. Look at a screenshot at reduced size and blurred (or describe it as if squinting): record the order in which elements draw attention. This order is the reviewer's expert judgement, not user data: label it so, and judge it against the purpose of the screen (a status screen should lead with the state, an action screen with the action).
3. Go through the checks; measure where possible (sizes used, spacing values, number of type sizes and colours, alignment edges).
4. For each finding: the principle, what is seen, why it hurts the purpose, the smallest change that helps, and what must stay as it is.
5. Name what works, with the principle that makes it work, so it is kept.
6. Ask of each finding whether it may be meant. If the reason is in the subject, the people or the brand, it goes. When little is left, the answer is short: it works, and why.
7. When the look is only where it shows (the screen serves two aims, the order is wrong, the component lacks a variant), say so instead of repairing the surface: `root-causes.md` in the references of `xnm-review-summary`.

## Checks
| Code | Check | Level |
|---|---|---|
| VD-01 | The primary element or action is the most prominent thing on the screen | M |
| VD-02 | No more than one primary action competes for attention per view | M |
| VD-03 | Type sizes and weights form a small, consistent set, each with a role | m |
| VD-04 | Elements align to a grid; a small number of alignment edges per screen | m |
| VD-05 | Spacing groups related items and separates unrelated ones: space inside a group is smaller than space between groups | M |
| VD-06 | Things that work the same look the same; things that differ look different | M |
| VD-07 | Colour is used with intent: a limited palette, one accent for emphasis, meaning kept consistent | m |
| VD-08 | Emphasis is scarce; when everything is bold, nothing is | m |
| VD-09 | The composition is balanced, or its imbalance serves the hierarchy | m |
| VD-10 | Density suits the task: neither crowded nor so sparse that related content is split | m |
| VD-11 | Images, illustrations and movement support the content and do not compete with it. Verdict for each: keep, adjust, replace or out, by part 4 of `imagery-and-motion.md` in the references of `xnm-art-direction` | m; M where people decide by it, or it misleads |
| VD-12 | The screen is consistent with the other screens of the product | M |
| VD-13 | It could not carry another product's name without anybody noticing (codes GEN-01 to GEN-23) | m; M where recognition is the aim |
| VD-16 | Pictures and labels, corners inside corners, line breaks, seams and stand-ins hold when enlarged | m |
| VD-14 | The small window has a composition of its own; the first thing is still first | M |
| VD-15 | Texts, names and numbers are such as really occur | m |

## Rules
- Every finding names a principle and an effect on the user's task. "It looks off" is not a finding.
- Taste is labelled as preference and kept out of the findings table.
- The brand and the design system win over a general principle; a conflict is reported, not overridden.
- Contrast for legibility and target sizes belong to `xnm-accessibility-review`; mention and pass on.
- Nothing is changed in the file without approval.
- A size, contrast or colour is a measurement only if it was read from the page or the file; by eye it is "about".

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Meant or not | "The yellow is too loud, the title too big." | "Both are the idea: a poster for one exhibition. They stay. Small: the date is easy to miss." |
| Taste | "It looks dated." | Not a finding. Name the principle and the effect, or leave it out |
| Hierarchy | "Too busy." | "Three filled buttons compete; the eye lands on Share before Buy (VD-01, VD-02)." |
| Spacing | "Spacing is off." | "The price sits 24 pt from its product name and 8 pt from the next card, so it reads as belonging to the wrong item (VD-05)." |
| Type | "Too many fonts." | "Seven sizes between 11 and 22 pt with no role each; three would carry title, body and caption (VD-03)." |
| Fix | "Clean it up." | "Make Buy the only filled button; set the others as text buttons." |

## Output
```
# Visual design review – <screens> – <date>
## Per screen: purpose · intended first focus · observed order of attention
## Findings
| # | Code | Principle | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## What works and why (keep)
## Measured facts: type sizes in use, spacing values, colours, alignment edges
## Preferences (not findings)
```

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
