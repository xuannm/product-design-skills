# xnm-color-system

> Build a product's colour system: palette, tonal scales, semantic roles, state colours, light and dark themes, with contrast checked. Use when starting a UI, adding dark mode, or when colours have multiplied. Not for judging one screen (xnm-visual-design-review) or for token structure in general (xnm-design-tokens).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Colour System

Use when colour needs rules. A colour system is a small palette plus a set of roles: components ask for a role ("danger text on surface") and never for a hex value.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-color-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and nothing nobody asked for. The template is for a report asked for or shared, without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- Brand colours, if any, and how strictly they must be kept.
- Themes needed: light, dark, high contrast, more than one brand.
- Meanings the product must express: status, categories, data series.
- Colours currently in use.

## Process
Colours still to be chosen, or correct and muddy, dull or loud: `references/colour-with-character.md`. An agreed art direction or brand decides first.

1. **Audit** the colours in use and group them by hue and by what they are used for.
2. **Choose the base hues:** neutral (most of the interface), primary (brand and main actions), and the status hues danger, warning, success and info. Add an accent only with a job for it.
3. **Build a tonal scale** for each hue: 10 to 12 steps from near-white to near-black, even in perceived lightness. Build it in a perceptual colour space (OKLCH or similar), so that step 600 of every hue has nearly the same contrast against white; step 5 measures it.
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
7. **Build the dark theme** as its own mapping, not an inversion: dark grey surfaces rather than pure black, lighter surfaces for higher elevation, less saturated colours, primary and status at lighter steps, the same contrast minimums. On the web the theme also sets `color-scheme`, or fields and scrollbars stay light.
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
| Contrast | Light grey placeholder text at 2.3:1 | Secondary text at 4.6:1 |
| Status | Red text alone marks an error | Red text, an error icon and the word "Error" |
| Dark theme | Colours inverted; pure black with neon brand colour | Grey 900 surfaces, lighter raised surfaces, primary at step 300 |
| Meaning | Green for "success", for "new" and for the brand | Green means success only |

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
- Two or three colours with jobs, in unequal shares, one at full strength and the others clearly below. The one for action is not used for decoration beside it. Red and yellow alarm: keep them for what needs it, and give a small matter a quiet ground.
- Neutrals lean towards the main colour a little, all the same way: a cool line on a warm ground looks dirty.
- On a coloured ground quiet text and lines take the hue of that ground, not plain grey, which looks tinted there.
- A hue is not strong at every lightness: yellow only when light, blue and violet only when deep. A yellow dark enough for text is a brown.
- Look at it in grey: is the first thing still first? Look at it beside a photograph or the brand's things, if there are any.
- Dark is decided again: fewer light areas, softer colours, the same order.
- Contrast is measured (`xnm-browser-check`), also on pictures and at states.

| Looks | Do first |
|---|---|
| muddy | one lean for all greys; part ground and content by lightness |
| dull | lighter ground or deeper text; leave the hue |
| loud, cheap | keep one strong colour, halve the strength of the others |
| pale, unsure | one deep tone, in text or in one area |
| accent does not call | take it away elsewhere |

Greys on a coloured ground: Ekroll and others 2002, https://pmc.ncbi.nlm.nih.gov/articles/PMC130637 (few observers, colour patches). Strength by lightness is calculated in OKLCH for sRGB. The rest is our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
