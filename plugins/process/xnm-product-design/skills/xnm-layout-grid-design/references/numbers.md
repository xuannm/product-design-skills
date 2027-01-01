# Numbers of the layout system

For a number that is questioned, adjusted or cited.

## Where the numbers come from
Every number in this skill carries one of the four labels of `docs/conventions.md` of the library: **Standard** (a standard or law, with its clause), **Research** (a study, with author, year and link), **Platform** (a platform's guideline, with link), **Judgement** (design experience, said plainly). A Judgement value is a starting point to adjust; a Standard value is not.

| Number | Label | Source |
|---|---|---|
| Base unit 4 or 8 and the spacing scale 4, 8, 12, 16, 24, 32, 48, 64 | Judgement | Common practice; the 8 dp grid is also platform guidance (Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value)) |
| Window classes: compact under 600, medium 600 to 839, expanded 840 to 1199, large 1200 and over | Platform | Window size classes of Material Design 3; Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value) |
| Columns, margins and gutters per window class (4 / 8 / 12 columns; 16 to 32 margins) | Platform | Material Design 3 layout guidance, adjusted; Material Design 3, https://m3.material.io (not re-read for this table; confirm the current value) |
| Running text 45 to 75 characters per line (about 600 to 720 px); forms about 480 to 640 px | Judgement | Typographic convention; WCAG 2.2, 1.4.8 (level AAA) sets an upper limit of 80 characters |
| Component heights 32, 40, 48; icon boxes 16, 20, 24 | Judgement | Design experience on a 4 or 8 unit; touch heights follow the platform target sizes |
| Density never takes a target below the minimum | Standard | WCAG 2.2, 2.5.8 Target Size (Minimum), level AA: 24 by 24 CSS px, https://www.w3.org/TR/WCAG22/ |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
