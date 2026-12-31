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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
