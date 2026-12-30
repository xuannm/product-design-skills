# xnm-layout-grid-design

> Define the layout system of a product: spacing scale, grid, columns, margins, breakpoints, density and page templates. Use when starting a product's UI or when screens look inconsistent in spacing and alignment. Not for checking a finished file for misalignment (use xnm-ui-pixel-qa) or for behaviour across window sizes (use xnm-responsive-adaptive-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Layout and Grid Design

Use when screens need a shared skeleton. A layout system is a small set of numbers and rules that makes every screen align with every other without anyone measuring.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-layout-grid-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Inputs
- Platforms, screen sizes and window sizes to support; orientation; whether windows resize.
- The kinds of page: reading, forms, dashboards, lists and tables, canvases, media.
- Density needed: occasional use by anyone, or hours of expert use; and how many things have to be seen at the same time, counted with real content (`choosing-direction.md` in the references of `xnm-art-direction`).
- Existing screens, to find the values already in use.

## Process
1. **Audit what exists.** Collect the spacing values, column widths and breakpoints in use; group near-duplicates. This shows what the scale must cover.
2. **Set the base unit and the spacing scale.** Base 4 or 8. A short scale, each step clearly different from the next:
   | Token | Value (base 4) | Typical use |
   |---|---|---|
   | `space-1` | 4 | Icon to its label |
   | `space-2` | 8 | Between related controls |
   | `space-3` | 12 | Inside compact components |
   | `space-4` | 16 | Inside components; between fields |
   | `space-6` | 24 | Between groups |
   | `space-8` | 32 | Between sections |
   | `space-12` | 48 | Between major regions |
   | `space-16` | 64 | Page-level separation |
3. **State the proximity rule.** Space inside a group is smaller than space between groups, at every level: label to field < field to field < group to group < section to section.
4. **Define the grid per breakpoint:**
   | Window class | Width | Columns | Margin | Gutter |
   |---|---|---|---|---|
   | Compact | under 600 | 4 | 16 | 16 |
   | Medium | 600 to 839 | 8 | 24 | 24 |
   | Expanded | 840 to 1199 | 12 | 24 | 24 |
   | Large | 1200 and over | 12 | 32 or fluid | 24 |
   Adjust the numbers to the product; keep the structure. Content aligns to column edges, not to gutters.
5. **Set maximum widths.** Running text 45 to 75 characters per line (about 600 to 720 px). Forms about 480 to 640 px. Pages get a maximum content width so that large screens do not stretch lines.
6. **Define regions and templates** for each kind of page: where navigation, header, primary content, secondary content and actions sit, what scrolls and what stays, and how regions collapse on smaller windows.
7. **Define density modes** if the product needs them: comfortable and compact, as a change of spacing and row-height tokens, not of the grid.
8. **Set sizing rules for components:** heights on the base unit (32, 40, 48), text on a 4 px baseline rhythm, icons in fixed boxes (16, 20, 24).
9. **Document the exceptions allowed** (optical alignment of icons, full-bleed media) so that everything else can be held to the system.

## Rules
| Code | Rule |
|---|---|
| LAY-01 | All spacing comes from the scale; no values between its steps |
| LAY-02 | Space within a group is smaller than space between groups, at every level |
| LAY-03 | Each window class has a defined grid: columns, margins, gutters |
| LAY-04 | Elements align to column edges and to each other; each screen has few alignment lines |
| LAY-05 | Lines of running text stay within 45 to 75 characters |
| LAY-06 | Content has a maximum width on large windows |
| LAY-07 | Each page template states what scrolls, what stays fixed, and how regions collapse |
| LAY-08 | Component heights and icon boxes sit on the base unit |
| LAY-09 | Density changes spacing tokens, never the type size below the minimum or the target size below the minimum |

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

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Spacing | 5, 7, 10, 13, 15, 18, 22 px in one file | 4, 8, 12, 16, 24, 32, 48 |
| Grouping | Equal 16 px everywhere, so nothing groups | 4 label to field, 16 field to field, 32 group to group |
| Grid | "12 columns" with no margins or breakpoints stated | A table per window class with columns, margin and gutter |
| Wide screens | Paragraphs 180 characters wide | Text column capped at 680 px, centred or aligned to the grid |
| Templates | Every page arranged from scratch | List, detail, form and dashboard templates with named regions |
| Density | Compact mode shrinks text to 10 px | Compact mode reduces row height and padding; text and targets keep their minimum |

## Output
```
# Layout system – <product> – <date>
## Audit: values found and what they map to
## Base unit and spacing scale (tokens)
## Proximity rule, with one annotated example
## Grid per window class: width · columns · margin · gutter
## Maximum widths: text, forms, page
## Page templates: regions, scrolling, collapse behaviour
## Density modes
## Component sizing rules
## Allowed exceptions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
