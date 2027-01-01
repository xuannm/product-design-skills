# xnm-typography-system

> Choose and pair typefaces, set a product's type system (roles, scale, line height, tokens, other scripts) and set letters by eye: spacing, kerning, optical alignment, line breaks. Use when starting a UI, when text sizes have multiplied or when type looks off. Not for judging a whole screen (xnm-visual-design-review) or for wording (xnm-ux-writing).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Typography System

Use when text needs a system, a typeface or a finer setting. Most of an interface is text; a type system is a few named styles, each with a job, that keep every screen readable and in one voice. Numbers bring a style close; the eye, on the real words, finishes it.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-typography-system.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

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
**Numbers:** contrast, enlarging to 200 % and the text spacing are Standard (WCAG 2.2) and fixed; 16 px in fields is Platform; sizes, line height and line length are Judgement, a start to adjust. Every label and source: `references/numbers.md`, when a number is questioned, adjusted or cited. A finding that rests on a Judgement value says so.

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

## File: `references/choosing-type.md`

# Choosing and pairing

Only when the typeface is open or a second one is asked for. This page holds a way to choose and no list of fonts: a list makes every product look like the last one.

## Choose
1. **Jobs before looks.** What has to be set here: figures, long reading, tiny labels, one loud word, which languages? Write the hardest real string of each.
2. **Voice in features.** Not "modern", but what is seen: narrow or wide, round or angular, even strokes or thick and thin, open or closed forms, quiet or drawn by hand. Each comes from the subject, the people or the brand. In a tool the quiet answer is often right.
3. **Name the first idea.** It is usually the one every product of this kind has. Keep it with a reason, or refuse it; both are fine, taking it unseen is not.
4. **Two or three candidates,** in this order: fonts of the project, of the platform, of a library the project may use. Name no font, weight or licence you have not seen; say what stands in.
5. **Try them in the real place,** same strings, sizes and width, side by side. Then decide by what is seen:

| Look at | Because |
|---|---|
| Height of the small letters | it, not the number, decides how large text looks; two fonts at 16 can differ by a size |
| I l 1, O 0, 6 8, rn m, open c e a s | codes, names, amounts, small sizes |
| Marks of every language, at the largest and boldest | missing, flying or colliding marks; letters from another font |
| The longest label | one font needs a tenth more room than another |
| Weights that are really there | a false bold or slant is drawn by the machine (`font-synthesis: none` shows it) |
| A cut or axis for sizes (`opsz`, Text and Display) | small text gets open forms, large text fine ones, by itself |
| Licence for web, app and files; weight of the files | unknown is written as unknown |

## Pair
Stop at the first row that is enough.
1. One family, with size, weight and room.
2. One family with a second width, or its display cut.
3. Two families drawn to go together.
4. Two families. Each has a job in one sentence, one leads, the other keeps quiet.

**Two go together** when they share something under the surface (proportions, the way strokes end, the time or tool they come from) and differ clearly in one or two things. The worst pair is nearly the same: it looks like a font that failed to load.

- **Make them equal for the eye:** where they meet in one line or block, match the height of the small letters, not the number of pixels (`size-adjust`, or another size in the token), and compare the grey of a paragraph.
- **Say who sets what is between them:** numbers, buttons, small headings, quotations. Mostly the text family.
- **Test:** cover the second one, or set its words in the first. Nothing lost? One family. Then with a title of three lines, a table and every language: a display face without the marks is a title in a foreign font.

## Deliver
Only the weights in use. The replacement font is chosen, brought close in height and width (`size-adjust`, `ascent-override`) and looked at: same line breaks, no jump, nothing cut. Missing in the design file: say so, never exchange it silently.

**Say:** the choice, the jobs it does, what was refused and why, languages seen, licence, replacement.

---

## File: `references/numbers.md`

# Numbers of the type system

For a number that is questioned, adjusted or cited.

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

---

## File: `references/optical-setting.md`

# Setting letters by eye

Boxes are measured, letters are seen. Set by number, look at the rendered words, correct the few places where the eye disagrees. How much: a tool used all day needs kerning on, figures of equal width and even buttons, no more. The one title or number a page lives by deserves each step below.

**Order,** since each step changes the next: face, size, length of line, line height, letter spacing, single pairs, edges, breaks. Start again at size if the size changes.

## Line height
| More | Less |
|---|---|
| long lines, small text, tall small letters, heavy or wide face, stacked marks, light text on dark | short lines, large text, small letters low in their line |

One line only: the component decides. Two or more in a title: as tight as possible until marks below meet marks above, looked at with real words of the language. A value without unit goes along with the size.

## Letter spacing
- **Ask the font first.** With an `opsz` axis or a display cut the drawing has changed already: begin at zero. Tighter with size is a habit, no law: Apple's table for SF Pro gives -20 thousandths of an em at 16 pt, +14 at 28 and +1 at 76.
- **A text face used very large** mostly wants less: try -1 % and -2 %, stop before r and n read as m, or marks touch.
- **Capitals and very small text** mostly want more: try +2 % to +6 % for capitals, up to +5 % for small text. Running text in its own size: none.
- **What it breaks:** joined scripts (Arabic and others) get none; optional ligatures go off; the room after the last letter moves centred words to the left by half of it: give the same at the start. Text set by the user's own spacing must still fit.

## Kerning
The font holds the pairs. Leave them on (`font-kerning: normal`; in a design tool "kerning pairs"), and keep a word in one element, because pairs do not reach across a border. By hand only what never changes: a word mark, one fixed title, one large number. Then look at T V W Y A beside round letters, at 1 and 7, at quotation marks and stops, in Vietnamese at T or V before a marked vowel and at letters with a horn (U+01AF, U+01A0). Upside down or blurred the holes show better. Names, live values and translations are never corrected by hand; if a pair is wrong everywhere, the font is.

## Edges and middles
| Place | What the eye sees | Correction |
|---|---|---|
| Large title over small text | the title looks set in: each letter has room at its side, and that grows with the size (measured in one face: 8 px at 96, 1.5 at 18) | pull the title out by the difference; changing text: by an average, about 0.04 em, or not at all |
| Quotation mark, bullet, hyphen at the start | a dent in the edge | hang it outside |
| Word in a button | capitals and small letters have different middles; the box has uneven room above and below | `text-box: trim-both cap alphabetic` on the label itself, not on the flex box; then look at real words. Older browsers: keep a sound look without it |
| Large number with sign or unit | the sign is as loud as the value | smaller; on the baseline, or at the top of the figures, one way everywhere |
| Centred line ending in a stop or arrow | hangs to one side | centre the words |
| Light on dark | the same style looks heavier or thinner, by screen and face | compare both side by side, then change one: weight, spacing or line height |

Picture beside a label, padding, mixed sizes in a row: `finish.md` in the references of `xnm-visual-hierarchy-design`.

**Keep it alive:** in em, in the style or component, never on single screens; no correction may cut marks, move the focus frame or break text at 200 %. Controls of the platform stay as they are.

## It looks off: why
| Seen | Mostly because | Do first |
|---|---|---|
| Words fall into letters | capitals or a text face set large without correction; kerning lost | kerning on, then a little less spacing |
| Dark spots, letters stick | spacing too tight, too heavy for the size | zero spacing, then one weight less |
| Light stripes across a paragraph | line too high for a short measure | less line height |
| The eye loses the next line | line too long or too tight | shorter line, then more height |
| Title beside its text looks shifted | room at the side of the first letter | row 1 above |
| Label sits low or high | trimmed or untrimmed box, another font than planned | is the font there? Then the row on buttons |
| Two sizes, no order | same job, or one small step | `type-in-use.md`, hierarchy |
| Everything right, nobody's | the first idea was taken unseen | `choosing-type.md`, if the look is open |

**In a review** a finding needs the place, what is seen at real size and what it costs: reading, order, trust or recognition. A hair that shows only when enlarged is no finding, and an unusual setting that carries the idea stays. Values from a picture are "about". In a running page `xnm-browser-check` finds cut marks, missing fonts, tight lines, single words and loose columns of numbers; it holds letter spacing against rough limits (BRC-51, BRC-52) and does not see pairs, edges or whether the spacing suits the face.

**Look last:** at real size, on the kind of screen people have, then enlarged at three places: the largest text, a button, the tightest text with marks. No picture possible: the values are proposals, "not seen".

Sources: Apple Human Interface Guidelines, Typography, tracking values (read 31 December 2026); size and spacing: Typotheque, Size-Specific Spacing of Fonts, https://typotheque.com/articles/size-specific_spacing_of_fonts; ligatures: CSS Fonts 4; `text-box`: in all large browsers since August 2026, https://web.dev/blog/web-platform-08-2026. The other values are Judgement.

---

## File: `references/other-scripts.md`

# Other scripts

Take the languages from the project; there is no list here. For each script look at one real screen, with the language set in the code (`lang`), because it decides letters, breaks and hyphens.

| Script | Look at |
|---|---|
| Letters with marks above and below (Vietnamese, many Latin languages) | **Stacked capitals need far more than the usual title:** from the top of U+1EA8 to the foot of g it is 1.1 to 1.35 of the size in six faces measured. Lines closer than that touch when such letters meet; a box that cuts takes the upper mark, and U+1EA8 then reads as U+00C2, another letter. No cutting box around titles; room above the first line; less only after the real words were seen. Letters with a horn (U+01AF, U+01A0) touch their neighbour when set tight |
| Chinese, Japanese, Korean | about one pixel larger or line 1.6 to 1.8, at most about 40 letters in a line; no slanted letters; fewer weights; where a line may break; which country's forms |
| Arabic, Hebrew | the page is mirrored, numbers and Latin names are not; no letter spacing in Arabic; line about 1.6; Arabic often looks smaller beside Latin of the same size |
| Thai, Lao, Khmer, Indic scripts | tall marks: line 1.5 and more, also in buttons; words without spaces break by dictionary |
| Long words (German, Finnish) | the longest real word in the narrowest place |

**One hierarchy, several scripts.** Capitals, slant, wide spacing and thin weights do not exist everywhere: a role that stands out only by one of them is lost there. Let size, weight and room carry it. Where a script needs its own size or line height, the role stays and gets a value for this script.

**Mixed in one line:** match the scripts by eye, usually by the height of the small letters or the body of the signs; numbers from one font; the replacement named for each script.

**The font is there?** See that every sign comes from the wanted font: Vietnamese U+1EB5, U+1ED9, U+1EEE, U+0111, also U+00DF, U+0142, U+015F. Boxes, or single letters that look foreign, mean it is not.

A library for translation may hand over, for each language: script, direction, longest text for each place, fallback wanted. Take it if it comes; without it ask for the three longest texts. Nothing is translated here.

Sources: Vietnamese: D. Truong, Vietnamese Typography, https://www.vietnamesetypography.com/design-challenges/. Japanese: W3C, Requirements for Japanese Text Layout, 2.4.2: a gap between lines of half to one letter, near one for lines over 35 letters. The rest is Judgement.

---

## File: `references/type-in-use.md`

# Letters on a real screen

**Which job?** Set the text by its job, not by its rank in a list.

| Job | Set so |
|---|---|
| To be seen: one statement, one number | 2 to 4 times the running text, tight, few words per line; character is allowed here |
| To be read: articles, explanations | 16 to 19 pixels, line about 1.5, 45 to 75 characters, paragraphs parted by room or indent, not both |
| To be found: labels, rows, menus | one size, weight tells label from value; the value is stronger than its label |
| To be compared: tables, amounts | figures of equal width, right edge, short units in the head of the column |
| To be used: buttons, fields | medium weight, the size of running text, no capitals over two words |
| To be known: time, source, status | not below 12 pixels, contrast like running text; quiet by place and size, not by pale grey |

## Hierarchy
- **Two texts that differ in job differ in at least two** of size, weight, ground, case, family, room. One small step looks like a mistake. Four sizes and two weights carry most screens; before adding one, look for the job it has.
- **Place and room first,** then weight, then size, then colour. Lower the rest before raising the one.
- **Test:** small and in grey, then with the words made unreadable. Can title, text, label and value still be told apart, and is the first the right one? A tool passes with small steps, a page that wants to win somebody needs large ones.

## Sizes that follow the window
- **Only what is to be seen follows.** Titles and one large number grow with the window; text to be read, labels and tables keep their size, at most one small step. So the jump between title and text is smaller on the phone (each step about 1.2 times the last, when wide about 1.33; a start).
- **Two ends, then the way.** Set the title by eye at the narrowest and the widest real place, with the longest real words; between them it runs evenly (`clamp()`), or it steps where the arrangement changes. It runs in open pages; in tools fixed steps, so that rows and columns stand.
- **Measure the place,** not the window, if the title stands in a column (`cqi` instead of `vw`).
- **Zoom must still work:** the middle value holds a part in `rem`, never `vw` alone, and the largest size is at most 2.5 times the smallest. Then try 200 % and 500 % in the browser.
- **Line height and spacing go along:** tighter as it grows. Look half-way too: a title of two lines at both ends can have four in the middle.

**Numbers** that are compared or change have equal width (`tabular-nums`); one large number standing alone looks better with its own widths. Units are smaller, with a fixed space, in the form of the language. A minus is a minus, not a hyphen.

## Line breaks
- **Titles:** lines are chosen, not left over. `text-wrap: balance` for titles and short centred text; it works for few lines only (six in Chromium, ten in Firefox). Running text: `pretty` where it is long enough to matter.
- **By hand** only between phrases, for a title that is fixed, and looked at in every width; otherwise a break for the wide window stands in the middle of a line on the phone. Translated or changing text gets none.
- **Kept together:** number and unit, first and last name in a title, a short word and the one it belongs to, also in Vietnamese the parts of one word where it is easily misread.
- One word alone on the last line is an accident, or the point of the sentence. Say which.
- Hyphens only in running text, in narrow columns, with the language set; never in titles, names or buttons.

**Too long?** Wrap, then shorten the words, then give room, then cut with the whole text in reach. Letters are not shrunk below the smallest role.

Sources for sizes that follow the window: Barvian, Smashing Magazine 2023, https://smashingmagazine.com/2023/11/addressing-accessibility-concerns-fluid-type (2.5 times, worked out for WCAG 1.4.4, not part of it); Utopia, https://utopia.fyi/blog/designing-with-fluid-type-scales/ (1.2 and 1.333 as an example).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
