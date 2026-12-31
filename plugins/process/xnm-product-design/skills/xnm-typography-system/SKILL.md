---
name: xnm-typography-system
description: "Choose and pair typefaces, set a product's type system (roles, scale, line height, tokens, other scripts) and set letters by eye: spacing, kerning, optical alignment, line breaks. Use when starting a UI, when text sizes have multiplied or when type looks off. Not for judging a whole screen (xnm-visual-design-review) or for wording (xnm-ux-writing)."
user-invocable: false
---

# Typography System

Use when text needs a system, a typeface or a finer setting. Most of an interface is text; a type system is a few named styles, each with a job, that keep every screen readable and in one voice. Numbers bring a style close; the eye, on the real words, finishes it.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-typography-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Inputs
- Platforms, and whether platform default typefaces are acceptable.
- Brand typefaces and their licences, weights and language coverage.
- Languages and scripts to support now and later.
- Kinds of content: short labels, long reading, dense tables, large numbers, code.
- Text styles currently in use.

## Which page
Open what the job needs, not all. A single question is answered from one page, without a system around it.

| The job | Open |
|---|---|
| Roles, hierarchy, numbers, line breaks, text that does not fit | `references/type-in-use.md` |
| A typeface is open, or a second one is wanted | `references/choosing-type.md` |
| "The type looks off"; large titles, buttons, one number that leads; the last look at letters | `references/optical-setting.md` |
| More than one language, or one that is not English | `references/other-scripts.md` |

An agreed look, brand or system keeps its families; they are set better, not exchanged. The voice comes from the art direction where there is one.

## Process
For a system. Making one screen in an agreed look: take its styles, go to step 6.

1. **Audit** the sizes, weights and line heights in use and the role each plays.
2. **List the jobs** the text has on the real screens, with the hardest real string of each: longest, tallest marks, largest number.
3. **Choose the typeface** if it is open. One family is enough for most interfaces; the fonts of the platform are a sound answer.
4. **Set the running text first,** in its real width and language: size, line length, then line height. Every other style is judged beside it.
5. **Set the others by contrast to it,** as few as the jobs need: often 4 or 5 on a screen, 8 to 12 in a product. Two products, two scales; an example, not a start:
   | Role | Tool used all day | Page to read or to win somebody |
   |---|---|---|
   | Display | none | 40 to 72, tight, follows the window |
   | Page title | 20 / 28, 600 | 32 / 38, 600 |
   | Section | 16 / 24, 600 | 22 / 30, 600 |
   | Body | 14 / 20, 400 | 17 / 28, 400 |
   | Label | 14 / 20, 500 | 15 / 20, 500 |
   | Caption | 12 / 16, 400 | 13 / 20, 400 |
6. **Look and correct** at real size, with the hardest strings: the largest text, the tightest, and the text read longest. How: `references/optical-setting.md`.
7. **Try the limits:** text at 200 %, longest translation, the replacement font, each script, light and dark.
8. **Name the tokens by role** (`text-body`, not `text-16`), each with family, size, line height, weight and letter spacing. Relative values (line height without unit, spacing in em) survive scaling.

## Rules
**Must** holds everywhere. **Start** is where to begin; a reason that can be seen is enough to leave it.

| Code | Rule | |
|---|---|---|
| TYPO-01 | Every text style has a named role; no style exists without one | Must |
| TYPO-02 | Styles that differ in job differ visibly; less than 2 px without another difference looks like a mistake | Start |
| TYPO-03 | Running text at least 16 px on mobile and 14 px in dense desktop tools; nothing below 12 px, or the minimum of the platform | Start |
| TYPO-04 | Line height and length fit the face, the width and the script: for Latin text 1.4 to 1.6 and 45 to 75 characters | Start |
| TYPO-05 | Each weight has a job; more than three need a reason | Start |
| TYPO-06 | Text contrast is at least 4.5:1, or 3:1 for large text (24 px, or 18.7 px bold) | Must |
| TYPO-07 | Text enlarges to 200 % with the user's setting without clipping or overlap | Must |
| TYPO-08 | The chosen fonts cover every target script, or a fallback is named per script and was looked at | Must |
| TYPO-09 | Numbers that are compared use tabular figures and align on the decimal | Must |
| TYPO-10 | Tokens are named by role and bundle all properties of the style | Must |
| TYPO-11 | No size without a job: a display size appears only where one text has to lead | Must |
| TYPO-12 | Vietnamese and other marked letters are looked at in the largest and the tightest style | Must |
| TYPO-13 | Kerning stays on; letter spacing is chosen for this face at this size, zero is a full answer, and joined scripts get none | Must |
| TYPO-14 | A correction by eye is made on the rendered text and seen at real size; otherwise it is left out | Must |
| TYPO-15 | A second family does a job the first cannot do | Must |

Also: sentence case for headings and buttons; capitals only for a short label, a little wider; no justified text in interfaces; underline for links; input text of 16 px on mobile browsers that zoom below it.

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). Numbers not listed are Judgement.

| Number | Label | Source |
|---|---|---|
| Text contrast 4.5:1, or 3:1 for large text | Standard | WCAG 2.2, 1.4.3 Contrast (Minimum), level AA, https://www.w3.org/TR/WCAG22/ |
| Text enlarges to 200 % without loss | Standard | WCAG 2.2, 1.4.4 Resize Text, level AA |
| Nothing is lost at line height 1.5, paragraph spacing 2, letter spacing 0.12 and word spacing 0.16 times the font size | Standard | WCAG 2.2, 1.4.12 Text Spacing, level AA |
| Line height 1.4 to 1.6 | Judgement | Convention; WCAG 2.2, 1.4.8 (level AAA) asks for at least 1.5 within paragraphs |
| 45 to 75 characters | Judgement | Convention (Bringhurst, The Elements of Typographic Style); 1.4.8 (level AAA) sets a limit of 80, or 40 for Chinese, Japanese and Korean. Studies on screens found no one best length (Dyson 2004, https://doi.org/10.1080/01449290410001715714) |
| Sizes of running and smallest text | Judgement | Platforms differ: iOS 17 pt by default and 11 pt at least, macOS 13 and 10 (Apple Human Interface Guidelines, Typography, read 31 December 2026, https://developer.apple.com/design/human-interface-guidelines/typography) |
| 16 px in fields | Platform | Behaviour of Safari on iOS; confirm on the target devices |
| Translated text 30 to 40 % longer | Judgement | Rule of thumb; measure with the real strings (`xnm-translation-check`, where `xnm-globalization` is installed) |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Choice | "Modern, clean, friendly." | "Narrow, because the route names are long; its 6 and 8 stay apart at 12 px; Vietnamese seen, all marks there" |
| Spacing | -2 % on every heading by habit | This face at 56 px: -1.5 %, at -2.5 % r and n close up; at 24 px none |
| Naming | `Text/16/Semibold/Gray` | `label`, `body`, `heading-2` |

## Output
```
# Type system – <product> – <date>
## Audit: styles found and the roles they play
## Typefaces: choice, reason, weights, scripts covered, licence, fallbacks
## Scale: role · token · size / line height · weight · letter spacing · use
## Rules: case, alignment, emphasis, links, numbers, minimums
## Corrections by eye: where, value, why, seen at which size
## Other scripts and text scaling
## Each style shown with real and longest content
## Migration: old style → new token
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
