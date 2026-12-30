# xnm-color-system

> Build a product's colour system: palette, tonal scales, semantic roles, state colours, light and dark themes, with contrast checked. Use when starting a UI, adding dark mode, or when colours have multiplied. Not for judging one screen (use xnm-visual-design-review) or for token structure in general (use xnm-design-tokens).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Colour System

Use when colour needs rules. A colour system is a small palette plus a set of roles: components ask for a role ("danger text on surface") and never for a hex value.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-color-system.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- Brand colours, if any, and how strictly they must be kept.
- Themes needed: light, dark, high contrast, more than one brand.
- Meanings the product must express: status, categories, data series.
- Colours currently in use.

## Process
When colours are still to be chosen: `references/colour-with-character.md` on ground and ink, an accent with a job, surfaces and the dark theme. An agreed art direction or brand decides first.

1. **Audit** the colours in use and group them by hue and by what they are used for.
2. **Choose the base hues:** neutral (most of the interface), primary (brand and main actions), and the status hues danger, warning, success and info. Add an accent only with a job for it.
3. **Build a tonal scale** for each hue: 10 to 12 steps from near-white to near-black, even in perceived lightness. Build it in a perceptual colour space (OKLCH or similar), so that step 600 of every hue has about the same contrast against white.
4. **Define the roles** and map each to a step, per theme:
   | Role group | Roles |
   |---|---|
   | Surfaces | page background, surface, raised surface, overlay, inverse surface |
   | Text | primary, secondary, disabled, on-primary, link |
   | Borders | subtle, default, strong, focus |
   | Actions | primary, primary hover, primary pressed, primary disabled |
   | Status | danger, warning, success, info: each with background, border, text and icon |
5. **Check contrast** for every pair that will meet:
   | Pair | Minimum |
   |---|---|
   | Text and its background | 4.5:1 |
   | Large text (24 px, or 18.7 px bold) | 3:1 |
   | Icons, borders of inputs, focus ring, parts of charts needed to read them | 3:1 |
   | Disabled content | No minimum, but still discernible |
   Fix failures by moving a step on the scale, not by inventing a colour.
6. **Design the states** of interactive colours: hover and pressed as steps on the same scale; focus as a ring that reads on every surface; selected distinct from hover; disabled lower in contrast without becoming invisible.
7. **Build the dark theme** as its own mapping, not an inversion: dark grey surfaces rather than pure black, lighter surfaces for higher elevation, less saturated colours, primary and status at lighter steps, the same contrast minimums.
8. **Never rely on colour alone.** Each status has an icon and a word; each chart series has a label or a pattern; links in text are underlined or otherwise marked. Check the palette with simulated red-green and blue-yellow colour vision deficiency.
9. **Set the data colours** apart from the interface colours: a categorical set of up to about eight distinguishable hues, a sequential scale, and a diverging scale; see `xnm-data-visualization-design`.
10. **Write usage rules:** how much primary on a screen, what colour never means, and tokens named by role.

## Rules
| Code | Rule |
|---|---|
| CLR-01 | Components use role tokens; raw palette values appear only in the role mapping |
| CLR-02 | Every hue has a tonal scale with even perceptual steps |
| CLR-03 | Every text and background pair in use meets 4.5:1, or 3:1 for large text |
| CLR-04 | Icons, input borders, focus rings and chart parts needed for reading meet 3:1 |
| CLR-05 | No meaning is carried by colour alone |
| CLR-06 | Each status colour has one meaning across the product |
| CLR-07 | The dark theme is a separate role mapping that meets the same contrast minimums |
| CLR-08 | Hover, pressed, focus, selected and disabled are defined for every interactive role |
| CLR-09 | The palette remains distinguishable under common colour vision deficiencies |
| CLR-11 | Every hue has a job that can be said in one sentence; greys share one hue |
| CLR-12 | Levels are told apart by the smallest means that is seen, not by ground, line and shadow together |
| CLR-10 | Primary colour is reserved for the main action and key highlights |

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Text contrast at least 4.5:1; 3:1 for large text (24 px, or 18.7 px bold) | Standard | WCAG 2.2, 1.4.3 Contrast (Minimum), level AA, https://www.w3.org/TR/WCAG22/ |
| 3:1 for icons, input borders, focus rings and chart parts needed for reading | Standard | WCAG 2.2, 1.4.11 Non-text Contrast, level AA |
| No meaning by colour alone | Standard | WCAG 2.2, 1.4.1 Use of Color, level A |
| 10 to 12 steps per tonal scale; about eight categorical data colours | Judgement | Common practice in design systems; adjust to the product |
| Dark surfaces in dark grey, not pure black; lighter surface for higher elevation | Platform | Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value) |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Structure | 43 hex values named `blue2`, `blueNew`, `blueFinal` | Six hues × 11 steps, and 40 roles mapped to them |
| Use | Component uses `#2563EB` | Component uses `action-primary` |
| Contrast | Light grey placeholder text at 2.3:1 | Secondary text at 4.6:1 |
| Status | Red text alone marks an error | Red text, an error icon and the word "Error" |
| Dark theme | Colours inverted; pure black with neon brand colour | Grey 900 surfaces, lighter raised surfaces, primary at step 300 |
| Meaning | Green for "success", for "new" and for the brand | Green means success only |
| Emphasis | Five primary-coloured buttons on one screen | One primary action; the rest neutral |

## Output
```
# Colour system – <product> – <date>
## Audit: colours found and their uses
## Hues and tonal scales (step · value · contrast on white and on black)
## Role mapping per theme: role · light · dark · high contrast
## Contrast table for every pair in use
## State colours for interactive roles
## Non-colour signals per status
## Data colours: categorical, sequential, diverging
## Usage rules and tokens
## Migration: old colour → role
```

---

## File: `references/colour-with-character.md`

# Colour that belongs to the product

- Take it from the subject: a material, a season, an hour, a place. Then test it on the screen; a true colour that reads badly is moved, not defended.
- Large grounds decide the mood, not accents. A ground of its own for the main thing says more than a coloured button.
- Two or three colours with jobs. The one for action is not used for decoration beside it. Red and yellow alarm: keep them for what needs it, and give a small matter a quiet ground.
- Neutrals lean towards the main colour a little, so that all belong together.
- Look at it in grey: is the first thing still first? Look at it beside a photograph or the brand's things, if there are any.
- Dark is decided again: fewer light areas, softer colours, the same order.
- Contrast is measured (`xnm-browser-check`), also on pictures and at states.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
