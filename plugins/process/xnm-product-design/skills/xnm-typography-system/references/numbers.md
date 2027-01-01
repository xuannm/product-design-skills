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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
