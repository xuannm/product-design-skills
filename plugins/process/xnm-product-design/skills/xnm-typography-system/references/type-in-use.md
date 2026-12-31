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
