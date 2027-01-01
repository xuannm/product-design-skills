# xnm-color-system

> Build a product's colour system: palette, tonal scales, semantic roles, state colours, light and dark themes, with contrast checked. Use when starting a UI, adding dark mode, or when colours have multiplied. Not for judging one screen (xnm-visual-design-review) or for token structure in general (xnm-design-tokens).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Colour System

Use when colour needs rules. A colour system is a small palette plus a set of roles: components ask for a role ("danger text on surface") and never for a hex value.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-color-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- Brand colours, if any, and how strictly they must be kept.
- Themes needed: light, dark, high contrast, more than one brand.
- Meanings the product must express: status, categories, data series.
- Colours currently in use.

## Process
Colours still to be chosen: `references/colour-with-character.md`. One complaint, such as muddy, dull or loud: the table there. Mixing a palette, or the table does not cure it: `references/colour-by-eye.md`. An agreed art direction or brand decides first.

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
| CLR-13 | Colours are judged at their place and size; on a coloured ground quiet text takes its hue, not plain grey |
| CLR-10 | Primary colour is reserved for the main action and key highlights |

## Where the numbers come from
**Numbers:** the contrast minimums and "no meaning by colour alone" are Standard (WCAG 2.2) and fixed; steps per scale and the number of data colours are Judgement, a start to adjust. Every label and source: `references/numbers.md`, when a number is questioned, adjusted or cited. A finding that rests on a Judgement value says so.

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

## File: `references/colour-by-eye.md`

# Colour by eye

For colours that pass every check and still look cheap, muddy, loud or thrown together, and for mixing a palette that has to be good, not only correct. Which feeling or subject the colours come from is decided before (`feeling.md` in the references of `xnm-art-direction`); roles, scales and contrast stand in `SKILL.md`. Nothing here outranks a brand colour that is fixed, or a contrast minimum.

One complaint about colours that exist: parts 6 and 7 are enough.

**Contents:** 1 Shares · 2 Three dials · 3 Greys · 4 Neighbours · 5 Same number, not the same to the eye · 6 What is wrong, and what to do first · 7 Look · Sources

## 1. Shares before colours
How much of each matters more than which. Write the shares down, then compare them with the picture:

| | To work or read | To win or show |
|---|---|---|
| Ground and its near steps | nearly all | one ground may itself be the strong colour |
| Second tone (a bar, a block, a picture's main colour) | little, always in the same job | a clear part, not half: two equal areas fight |
| Accent | what waits for the person, nothing else | one place in a view |

"60, 30, 10" is a rule of thumb for rooms, no finding about screens. What holds: **unequal shares,** and the strongest colour on the smallest area, or on the one area that is the subject. An accent that does not call is mostly used too often, not too pale: take it away elsewhere first.

## 2. Three dials, in this order
1. **Lightness makes order.** Set the picture in grey first. Few steps, clearly apart; a middle grey everywhere is the usual reason for "dull".
2. **Colourfulness (chroma) makes the temper.** One colour near its fullest, the others clearly below it. All full: a toy. All half: dust. Colours of equal rank share about the same strength.
3. **Hue comes last.** Neighbours on the circle, or one hue in several depths, are the safe way to calm. An opposite hue is for a small area. Two hues that are only a little apart look like a mistake: join them or part them.

**Each hue is at its fullest at another lightness.** In sRGB, by OKLCH lightness (calculated): blue 0.57 · violet 0.53 · red 0.63 · pink 0.66 · orange 0.74 · green 0.87 · yellow 0.91. So:
- a yellow dark enough for text on white is a brown; use yellow as a ground with dark text, or take another hue;
- a pale blue cannot be strong; a strong one is deep;
- one chroma for all hues at one step gives a tired yellow beside a loud blue. Take a similar **share of what is possible** at that lightness, then correct by eye.

**A scale of one hue bends a little.** Mixed with white and black it goes chalky and dirty. Keep more chroma in the middle, less at both ends, and let the hue drift some degrees: yellow and orange towards red as they darken, light blue a little towards cyan. Look at the dark steps: olive and mud show there first.

## 3. Greys decide more than the accent
Greys cover most of the screen.
- **Warm or cool on purpose.** Lean to the main colour for one closed family, or a little away from it so that it stands out. Reason first: photographs of people and food sit well on warm greys, instruments and dense figures on neutral or cool ones.
- **A little.** Chroma in OKLCH about 0.004 to 0.012 near white, up to 0.02 in the middle and dark. Seen as grey, felt as a colour: right. Named "beige" or "bluish": a colour, and then meant as one.
- **One lean through all:** ground, lines, quiet text, shadow. A cool line on a warm ground looks dirty.
- Pure white beside a warm ground looks blue. Use it only for what shall come forward.

Example, invented, light to dark: warm `#fdf7f3 #ece7e3 #847f7b #25211e`, cool `#f4f9fe #e4e8ed #7d8185 #1f2225`. Never mixed in one theme.

## 4. A colour is what its neighbours make of it
Judge it at its place, in its size, never as a swatch.

| What happens | So |
|---|---|
| A ground pushes what lies on it away from itself, in lightness and in hue. Plain grey text on green looks pinkish | On a coloured ground take quiet text and lines from **the hue of that ground,** lighter or darker, not from the grey scale. Contrast is measured again |
| The same accent looks darker on white and brighter on dark | Two values for one role, matched side by side until they look like one colour |
| Small, thin things lose colour: a dot, a hairline, an icon | More chroma or more depth for them; the same colour as a large area is taken down |
| Two full colours of like lightness flicker at their common edge (red on blue, red on green) | Part them by lightness, or put a neutral between |
| A strong area beside it makes a middle colour look grey | Calm the strong one, not raise the middle one |
| A photograph brings colours of its own | Take the ground from its quiet part, or stay neutral; the accent is one that the picture has not |

## 5. Same number, not the same to the eye
- **Same step, not same contrast.** At OKLCH lightness 0.6 the contrast against white runs from about 3.7 (green) to 4.3 (red, pink). A scale built by lightness is a start; each pair is still measured.
- **Full colours glow.** At the same measured luminance a strong colour looks brighter than grey, by hue unequally: blue and red most, yellow and green least. A row of labels, series or status grounds is therefore set equal **by eye,** and afterwards measured for contrast.
- **Status colours are a set.** Red shouts first. Bring red down or amber up until a row of all four has no leader, except the one that should lead.

## 6. What is wrong, and what to do first
One correction, then look again.

| Seen | Mostly because | Do first |
|---|---|---|
| Muddy, dirty | greys of two temperatures; or a middle tone on a middle tone | one lean for all greys; part ground and content by lightness |
| Dull, though coloured | everything in the middle | make the ground lighter or the text deeper; leave the hue alone |
| Cheap, loud | several full colours of like size | keep one, halve the chroma of the others |
| Pale, unsure | many pastels, no dark anchor | one deep tone, in text or in one area |
| Falls apart | hues without kinship | lean the greys to the main hue, take the odd one out |
| One hue only, flat | steps in depth, nothing against them | one small opposite: warm in cool, or a neutral area as rest |
| The accent does not call | it is also on links, icons, ticks, borders | take it away there |
| Dark theme looks burnt | light-theme colours on near black | less chroma, lighter; text a little below white |
| Seems another product beside the brand's things | the value was copied, not the impression | match beside the real thing, at the size it is used |

## 7. Look
- **As a stamp:** the whole screen 60 pixels wide. Do the shares hold? Is there one point of colour, at the right place?
- **In grey:** does the order hold?
- **Two versions side by side that differ in one dial.** Alone every version looks right after a minute; look away, then again.
- **All of one kind in a row:** greys, status, series, both themes.
- **At its worst place:** smallest size, coloured ground, beside the loudest real picture, dim and bright display. One screen is one screen: say which it was.
- Whoever has no picture gives values as a proposal and says "not seen".

**Weak:** "Added a teal accent for freshness." **Strong:** "Ground leans to the green of the subject at chroma 0.01; quiet text on the green bar is a pale green instead of grey; the only warm colour is the closed beach."

## Sources
| Used for | Source | How far it goes |
|---|---|---|
| Related hues go together; opposites were not liked more; preference needs lightness contrast | Schloss and Palmer, 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488 | Research, 48 people, two flat colours, one inside the other; averages of taste, no screens. Harmony and liking are not the same there |
| On a coloured ground the neutral point moves towards that ground | Ekroll and others, 2002, https://pmc.ncbi.nlm.nih.gov/articles/PMC130637 | Research, a few trained observers, patches at one luminance |
| Smaller and thinner marks need a larger difference | Szafir, 2018, https://cmci.colorado.edu/visualab/VisColors/ | Research, crowdsourced, points, bars and lines in charts. Telling apart, not beauty |
| Full colours look brighter than their luminance | Corney and others, 2009, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2659800/ | Research, laboratory; how much depends on hue, person and surround |
| Judging colour by comparing, at its place | Josef Albers, *Interaction of Color*, 1963 | Teaching practice, no measurement |
| Fullest lightness per hue, contrast at 0.6 | calculated with the published OKLab formulas for sRGB, chroma up to 0.15 for the contrast | On wide-gamut displays the peaks lie elsewhere |

Shares, chroma of greys, drift of hues and the table in part 6 are our own judgement.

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

## File: `references/numbers.md`

# Numbers of the colour system

For a number that is questioned, adjusted or cited.

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Text contrast at least 4.5:1; 3:1 for large text (24 px, or 18.7 px bold) | Standard | WCAG 2.2, 1.4.3 Contrast (Minimum), level AA, https://www.w3.org/TR/WCAG22/ |
| 3:1 for icons, input borders, focus rings and chart parts needed for reading | Standard | WCAG 2.2, 1.4.11 Non-text Contrast, level AA |
| No meaning by colour alone | Standard | WCAG 2.2, 1.4.1 Use of Color, level A |
| 10 to 12 steps per tonal scale; about eight categorical data colours | Judgement | Common practice in design systems; adjust to the product |
| Dark surfaces in dark grey, not pure black; lighter surface for higher elevation | Platform | Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value) |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
