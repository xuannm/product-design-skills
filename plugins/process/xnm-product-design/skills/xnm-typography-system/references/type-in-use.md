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
