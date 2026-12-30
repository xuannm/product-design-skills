# xnm-typography-system

> Define a product's type system: typeface choice, type scale, line height, weights, roles and tokens, and rules for long text, numbers and other scripts. Use when starting a UI or when text sizes have multiplied. Not for judging an existing screen (use xnm-visual-design-review) or for wording (use xnm-ux-writing).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Typography System

Use when text needs a system. Most of an interface is text; a type system is a few named styles, each with a job, that keep every screen readable and in one voice.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-typography-system.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- Platforms, and whether platform default typefaces are acceptable.
- Brand typefaces and their licences, weights and language coverage.
- Languages and scripts to support now and later.
- Kinds of content: short labels, long reading, dense tables, large numbers, code.
- Text styles currently in use.

## Process
Text set by its job, contrast between roles, other scripts; how to choose letters, set large text, numbers and Vietnamese, and what to do when text does not fit: `references/type-in-use.md`. The voice comes from an agreed art direction where there is one.

1. **Audit** the sizes, weights and line heights in use; note which roles they play. Most products need 8 to 12 styles.
2. **Choose typefaces.** One family is enough for most interfaces; a second only for a clear role (display or code). Check: legibility at 12 to 14 px, distinct letterforms (I, l, 1; O, 0), tabular figures, the weights needed, coverage of every target script, licence for every platform, file size and loading. Platform system fonts are a sound default.
3. **Build the scale** from the jobs the text has on the real screens. Start with a body size and a ratio, then round to whole pixels on a 4 px line grid:
   | Role | Size / line height (px) | Weight | Use |
   |---|---|---|---|
   | Display | 32 / 40 | 600 | One per page at most |
   | Heading 1 | 24 / 32 | 600 | Page title |
   | Heading 2 | 20 / 28 | 600 | Section |
   | Heading 3 | 16 / 24 | 600 | Group |
   | Body | 16 / 24 | 400 | Reading text |
   | Body small | 14 / 20 | 400 | Dense interfaces, secondary text |
   | Label | 14 / 20 | 500 | Buttons, fields, tabs |
   | Caption | 12 / 16 | 400 | Help, metadata |
   Adjust the numbers to the product; adjacent sizes should differ by at least 2 px, or by weight.
4. **Set line height and length.** Body text 1.4 to 1.6; headings 1.1 to 1.3; single-line labels fixed to the component height. Lines of 45 to 75 characters.
5. **Limit weights** to two or three (regular, medium or semibold, bold). Emphasis by weight, not by size and colour together.
6. **Set the detailed rules:** sentence case for headings and buttons; no all-capitals for more than a short label, and with added letter spacing when used; left-aligned text in left-to-right languages; no justified text; underline reserved for links; numbers in tables tabular and right-aligned; minimum size 12 px, and 16 px for input text on mobile browsers that zoom below it.
7. **Plan for other scripts and for scaling.** Line height with room for accents and tall scripts; fallbacks per script; no fixed heights around text; text scales to 200 % with the user's setting without loss; translated text may be 30 to 40 % longer.
8. **Name the tokens by role,** not by size (`text-body`, not `text-16`), each bundling family, size, line height, weight and letter spacing.
9. **Show each style in use** with real content, including the longest realistic string.

## Rules
| Code | Rule |
|---|---|
| TYPO-01 | Every text style has a named role; no style exists without one |
| TYPO-02 | The scale has no two styles that differ by less than 2 px in size without a difference in weight |
| TYPO-03 | Body text is at least 16 px on mobile and 14 px in dense desktop tools; nothing is below 12 px |
| TYPO-04 | Body line height is 1.4 to 1.6; lines run 45 to 75 characters |
| TYPO-05 | At most three weights are used |
| TYPO-06 | Text contrast is at least 4.5:1, or 3:1 for large text (24 px, or 18.7 px bold) |
| TYPO-07 | Text enlarges to 200 % with the user's setting without clipping or overlap |
| TYPO-08 | The chosen fonts cover every target script, or a fallback is named per script |
| TYPO-09 | Numbers that are compared use tabular figures and align on the decimal |
| TYPO-11 | No size without a job: a display size appears only where one text has to lead |
| TYPO-12 | Vietnamese and other marked letters are looked at in the largest and the tightest style |
| TYPO-10 | Tokens are named by role and bundle all properties of the style |

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Text contrast 4.5:1, or 3:1 for large text (24 px, or 18.7 px bold) | Standard | WCAG 2.2, 1.4.3 Contrast (Minimum), level AA, https://www.w3.org/TR/WCAG22/ |
| Text enlarges to 200 % without loss | Standard | WCAG 2.2, 1.4.4 Resize Text, level AA |
| Nothing is lost at line height 1.5, paragraph spacing 2, letter spacing 0.12 and word spacing 0.16 times the font size | Standard | WCAG 2.2, 1.4.12 Text Spacing, level AA |
| Body line height 1.4 to 1.6 | Judgement | Typographic convention; WCAG 2.2, 1.4.8 Visual Presentation (level AAA) asks for at least 1.5 within paragraphs |
| Lines of 45 to 75 characters | Judgement | Typographic convention (Bringhurst, The Elements of Typographic Style); WCAG 2.2, 1.4.8 (level AAA) sets an upper limit of 80 characters |
| Body at least 16 px on mobile, 14 px in dense desktop tools; nothing below 12 px | Judgement | Design experience; platform defaults are close (Apple Human Interface Guidelines, https://developer.apple.com/design/human-interface-guidelines (not re-read for this table; confirm the current value); Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value)) |
| Input text of 16 px on mobile browsers that zoom below it | Platform | Behaviour of Safari on iOS; confirm on the target devices |
| The example scale (12, 14, 16, 20, 24, 32) and at most three weights | Judgement | Design experience; adjust to the product |
| Translated text may be 30 to 40 % longer | Judgement | Rule of thumb in localisation; measure with the real strings (`xnm-translation-check`, where `xnm-globalization` is installed) |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Scale | 13, 14, 15, 16, 17, 18 px all in use | 12, 14, 16, 20, 24, 32 with named roles |
| Naming | `Text/16/Semibold/Gray` | `label`, `body`, `heading-2` |
| Emphasis | Bigger, bolder, coloured and underlined at once | One step in weight |
| Capitals | A paragraph in capitals | Sentence case; capitals only for a two-word overline with spacing |
| Numbers | Proportional figures jumping in a live counter | Tabular figures, right-aligned |
| Scripts | Latin-only brand font; other scripts fall back at random | A named fallback per script, with line height that fits |
| Scaling | Fixed 40 px rows that clip enlarged text | Rows grow with the text |

## Output
```
# Type system – <product> – <date>
## Audit: styles found and the roles they play
## Typefaces: choice, reason, weights, scripts covered, licence, fallbacks
## Scale: role · token · size / line height · weight · letter spacing · use
## Rules: case, alignment, emphasis, links, numbers, minimums
## Other scripts and text scaling
## Each style shown with real and longest content
## Migration: old style → new token
```

---

## File: `references/type-in-use.md`

# Letters on a real screen

**Which job?** Set the text by its job, not by its rank in a list.

| Job | Set so |
|---|---|
| To be seen: one statement, one number | 2 to 4 times the running text, tight, few words per line; character is allowed here |
| To be read: articles, explanations | 16 to 19 pixels, line 1.5, 45 to 75 characters, paragraphs parted by room or indent, not both |
| To be found: labels, rows, menus | one size, weight tells label from value; the value is stronger than its label |
| To be compared: tables, amounts | figures of equal width, right edge, short units in the head of the column |
| To be used: buttons, fields | medium weight, the size of running text, no capitals over two words |
| To be known: time, source, status | not below 12 pixels, contrast like running text; quiet by place and size, not by pale grey |

**Contrast between roles.** Two texts that differ in job differ in at least two of size, weight, ground, case, family. One step in one of them looks like a mistake. Four sizes and two weights carry most screens; before adding one, look for the job it has.

**Which letters?** Keep those of the project. Otherwise: what do they have to do here (figures, long reading, one loud word), do they hold all signs, are they there. One family with character, or wide and narrow of one family, before two families. Two only when each has a job, and they differ clearly. Name no font, weight or licence you have not seen; say what stands in.

- **The font is there.** Check that the wanted family is really shown and has all signs of the languages (Vietnamese U+1EB5, U+1ED9, U+1EEE, U+0111; also ß, ł, ş). Otherwise look at the replacement and name it.
- **Large text** is set a little tighter and with less line height, until just before letters touch. **Capitals** a little wider. Large letters start a hair inside their box: move them to the edge of the text below.
- **Numbers** that are compared or change have equal width (`tabular-nums`). Units are smaller, with a fixed space, in the form of the language. A minus is a minus, not a hyphen.
- **Line breaks** in titles are chosen, not left over: `text-wrap: balance`, or by hand for the main one. No single word on the last line; no break between number and unit.
- **Too long?** Wrap, then shorten the words, then give room, then cut with the whole text in reach. Letters are not shrunk below the smallest role.

## Other scripts
Take the languages from the project; there is no list here. For each script look at one real screen.
| Script | Look at |
|---|---|
| Letters with marks above and below (Vietnamese, many Latin languages) | line at least 1.15 for large text, no box that cuts; U+1EA8 under a letter with a tail |
| Chinese, Japanese, Korean | about one pixel larger or line 1.6 to 1.8; no slanted letters; fewer weights; where a line may break |
| Arabic, Hebrew | the page is mirrored, numbers and Latin names are not; no letter spacing; line 1.6 |
| Thai, Lao, Khmer, Indic scripts | tall marks: line 1.5 and more, also in buttons; words without spaces break by dictionary |
| Long words (German, Finnish) | the longest real word in the narrowest place |
| Mixed | sizes matched by eye, the fallback named for each script |

A library for translation may hand over, for each language: script, direction, longest text for each place, fallback wanted. Take it if it comes; without it ask for the three longest texts. Nothing is translated here.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
