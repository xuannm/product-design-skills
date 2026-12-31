# The checks

**Contents:** Catalogue · Limits · Results · Configuration of a project · Where a measurement can be wrong · Adding to this

## Catalogue
`scripts/checks.json` is the source of this table; it also holds how to fix and how to test again.

| Check | Fault | Kind | From set | Level | Standard |
|---|---|---|---|---|---|
| BRC-01 | The page scrolls sideways | measured | quick | major | WCAG 2.2, 1.4.10 at a width of 320 CSS pixels |
| BRC-02 | A control lies outside the reachable area | measured | quick | critical |  |
| BRC-03 | Text is cut off | measured | quick | major |  |
| BRC-04 | Marks above or below letters are cut | measured | standard | minor |  |
| BRC-05 | Two controls lie on each other | measured | quick | major |  |
| BRC-06 | A control is covered | measured | quick | critical |  |
| BRC-07 | A control that cannot be seen can be focused | measured | standard | major | WCAG 2.2, 2.4.7 |
| BRC-08 | Shortened text without a way to read all of it | observation | standard | note |  |
| BRC-09 | A font did not load | measured | standard | minor |  |
| BRC-10 | Lines of a longer text stand close together | observation | standard | note |  |
| BRC-11 | Text does not stand out enough from its background | measured | quick | major | WCAG 2.2, 1.4.3 |
| BRC-12 | The edge of a field or button is hard to see | measured | standard | minor | WCAG 2.2, 1.4.11 |
| BRC-13 | The focus cannot be seen | measured | standard | major | WCAG 2.2, 2.4.7 |
| BRC-14 | A control cannot be reached with the keyboard | measured | standard | critical | WCAG 2.2, 2.1.1 |
| BRC-15 | The keyboard gets stuck | measured | standard | critical | WCAG 2.2, 2.1.2 |
| BRC-16 | The focused control is hidden behind something | measured | standard | major | WCAG 2.2, 2.4.11 |
| BRC-17 | The focus is not kept or not given back by a dialog | measured | standard | major | WCAG 2.2, 2.4.3; ARIA pattern for dialogs |
| BRC-18 | A control has no name | measured | quick | critical | WCAG 2.2, 4.1.2 |
| BRC-19 | A field has no label | measured | quick | major | WCAG 2.2, 3.3.2 and 4.1.2 |
| BRC-20 | A finding of axe-core | engine | standard | major | named by the engine |
| BRC-21 | The language of the page is not given | measured | quick | minor | WCAG 2.2, 3.1.1 |
| BRC-22 | A target is small and close to another | measured | standard | minor | WCAG 2.2, 2.5.8: 24 by 24 CSS pixels or enough room around it |
| BRC-23 | A style variable has no value | measured | standard | minor |  |
| BRC-24 | Motion goes on although less motion was asked for | measured | comprehensive | minor | related to WCAG 2.2, 2.2.2 and 2.3.3 |
| BRC-25 | Content disappears when less motion is asked for | measured | comprehensive | major |  |
| BRC-26 | One control differs from its equals | observation | standard | note |  |
| BRC-27 | The page reports an error or misses a file | measured | quick | major |  |
| BRC-28 | The page is empty | measured | quick | critical |  |
| BRC-29 | A picture is not shown | measured | quick | major |  |
| BRC-30 | The chosen font is not there | observation | standard | note |  |
| BRC-31 | Edges nearly meet | observation | standard | note |  |
| BRC-32 | Many values of one kind | observation | standard | note |  |
| BRC-33 | A control does not answer a pointer | observation | comprehensive | note |  |
| BRC-34 | Short labels break in a bar or button | observation | standard | note |  |
| BRC-35 | A heading stands nearer to the text before it | observation | standard | note |  |
| BRC-36 | A small picture and its label do not share a middle | observation | standard | note |  |
| BRC-37 | An inner corner is too round for the outer one | observation | standard | note |  |
| BRC-38 | One short word is left on the last line of a title | observation | standard | note |  |
| BRC-39 | Numbers in a column are not set to be compared | observation | standard | note |  |
| BRC-40 | Nothing leads in the first view | observation | standard | note |  |
| BRC-41 | Text does not stand out while a pointer rests on it | measured | standard | major | WCAG 2.2, 1.4.3, in the state under a pointer |
| BRC-42 | A heading level is left out | measured | standard | minor | related to WCAG 2.2, 1.3.1; technique G141. No criterion by itself |
| BRC-43 | Text to be read is very small | measured | standard | major | none; the limit of 12 CSS pixels is set here (TYPO-03) and can be changed by the project |
| BRC-44 | Letters filled with a gradient | observation | standard | note |  |
| BRC-45 | A box with a coloured stripe at one side | observation | standard | note |  |
| BRC-46 | Boxes in boxes in boxes | observation | standard | note |  |
| BRC-47 | Equal blocks, each a small picture above a heading | observation | standard | note |  |
| BRC-48 | Lines of a text are very long | observation | standard | note |  |
| BRC-49 | Two sizes of letters are too near to tell apart | observation | standard | note |  |
| BRC-50 | The look of a heading does not fit its rank | observation | standard | note | related to WCAG 2.2, 1.3.1 |
| BRC-51 | A longer text stands in capitals | observation | standard | note |  |
| BRC-52 | The room between letters does not fit the size | observation | standard | note |  |
| BRC-53 | A narrow text is set to both edges | observation | standard | note | related to WCAG 2.2, 1.4.8 (AAA) |
| BRC-54 | The lines of a title stand too close or too far apart | observation | standard | note |  |
| BRC-55 | A longer text is centred | observation | standard | note |  |
| BRC-56 | The text in a field is small on a phone | observation | standard | note |  |
| BRC-57 | Only colour tells a link from its sentence | measured | standard | minor | WCAG 2.2, 1.4.1; technique G183 names 3:1 between the two texts |
| BRC-58 | The hint in a field is too pale | measured | standard | major | WCAG 2.2, 1.4.3 |
| BRC-59 | A colour that the project does not have | measured | standard | minor | the project's own list, design.colors |
| BRC-60 | A size or typeface that the project does not have | measured | standard | minor | the project's own list, design.sizes and design.fonts |
| BRC-61 | A distance or corner that the project does not have | measured | standard | minor | the project's own list, design.spacing and design.corners |
| BRC-62 | Two colours with one job cannot be told apart | observation | standard | note |  |
| BRC-63 | Many strong hues | observation | standard | note |  |
| BRC-64 | Grey letters on a coloured ground | observation | standard | note |  |
| BRC-65 | A gradient from violet to blue or pink as a ground | observation | standard | note |  |
| BRC-66 | A coloured glow around a box | observation | standard | note |  |
| BRC-67 | A small label in capitals above heading after heading | observation | standard | note |  |
| BRC-68 | Text nearly touches the side of its box | observation | standard | note |  |
| BRC-69 | Text runs to the edge of the window | observation | standard | note |  |
| BRC-70 | Headings have as much room below as above | observation | standard | note |  |
| BRC-71 | Several filled buttons of one look side by side | observation | standard | note |  |
| BRC-72 | Things jump while a pointer rests on something | measured | standard | minor |  |

- **measured**: the same page gives the same answer. **observation**: something to look at, never a fault by itself. **engine**: found by axe-core 4, given with `--axe`; without it the check reads `unverified`.
- **comprehensive** at the depth Deep, **standard** for a normal check, **quick** for a first idea. Comprehensive adds more sizes, reduced motion, text at 200 %, longer texts and Vietnamese letters, both simulated.
- The level is a starting point. The project can change it, and a fault on a control named under `primary` weighs one step more. A standard is named where one applies; meeting it and mattering to the user are two questions.

## Limits
The numbers stand in `scripts/checks.json` under `limits`, not in the code. A project sets its own by the same name under `thresholds`, with `<name>_source`. A limit from a standard is a line; one that is a judgement only says where to look.

| Name | Check | Limit | Unit | From |
|---|---|---|---|---|
| `target` | BRC-22 | 24 | CSS pixels | WCAG 2.2, 2.5.8 |
| `text` | BRC-43 | 12 | CSS pixels | TYPO-03 in `xnm-typography-system`; no standard gives one |
| `line` | BRC-48 | 80 | letters in the widest line | WCAG 2.2, 1.4.8 (AAA); studies on screens found no one best length (Dyson 2004) |
| `line_wide` | BRC-48 | 40 | letters, Chinese, Japanese, Korean | WCAG 2.2, 1.4.8 (AAA) |
| `step` | BRC-49 | 1.1 | larger size divided by smaller | Judgement of this library; 14 and 16 are 1.14, 15 and 16 are 1.07 |
| `capitals` | BRC-51 | 40 | letters | Judgement of this library; reading capitals is slower (Tinker 1963) |
| `loose` | BRC-52 | 0.05 | of the size | Judgement of this library; text spacing set by the reader (WCAG 1.4.12) is another matter |
| `tight` | BRC-52 | 0.02 | of the size, below none | Judgement of this library |
| `tight_title` | BRC-52 | 0.05 | of the size, below none | Judgement of this library; optical-setting.md in xnm-typography-system |
| `justified` | BRC-53 | 60 | letters in the widest line | Judgement of this library, after Bringhurst: narrow justified text tears open |
| `title_low` | BRC-54 | 1.0 | line height by size | Judgement of this library |
| `title_marks` | BRC-54 | 1.15 | line height by size | Judgement of this library, from marks measured in six faces: other-scripts.md in xnm-typography-system |
| `title_high` | BRC-54 | 1.4 | line height by size | Judgement of this library |
| `centred` | BRC-55 | 3 | lines | Judgement of this library |
| `field_text` | BRC-56 | 16 | CSS pixels | behaviour of Safari on iPhone |
| `link` | BRC-57 | 3 | contrast between the two texts | WCAG technique G183 |
| `hint` | BRC-58 | 4.5 | contrast | WCAG 2.2, 1.4.3 |
| `twins` | BRC-62 | 0.012 | distance in OKLab | Judgement of this library; about half of what is just seen side by side |
| `hues` | BRC-63 | 4 | families of hue | Judgement of this library |
| `cramped` | BRC-68 | 0.5 | of the size of the letters | Judgement of this library |
| `edge_small` | BRC-69 | 12 | CSS pixels, windows up to 480 | Judgement of this library |
| `edge_large` | BRC-68, BRC-69 | 16 | CSS pixels | Judgement of this library |
| `jump` | BRC-72 | 1 | CSS pixels | what can be seen |

The same number is not right for every page:
| Page | Usually changed |
|---|---|
| Dense tool, table, dashboard | `step` 1.05, or an exception with a reason: 12, 13 and 14 may each have a job; many hues in a chart are meant |
| Article, help | `text` 13, the size of its captions, which are measured too; `line` 75 |
| Opening of a campaign | `title_low` 0.9 for short Latin titles without marks, after a look at each language |

## Results
`pass`, `fail`, `warning` (look at it), `inconclusive` (cannot be measured here), `not applicable`, `skipped`, `blocked` (the state did not come up), `unverified` (something needed is missing). Only `pass` is a pass.

One finding stands for one cause: the same check on the same component with the same values, with all places listed. Its number stays the same from run to run as long as cause and component do.

## Configuration of a project
```json
{
  "set": "standard",
  "views": ["desktop", "mobile"],
  "themes": ["light", "dark"],
  "locale": "vi-VN",
  "ready": ".list-item",
  "primary": ["Save changes"],
  "states": [{"name": "error", "start": "?state=error", "steps": []}],
  "dialogs": [{"open": {"role": "button", "name": "Delete"}}],
  "stretch": ["long", "vietnamese", "large-text", "rtl"],
  "thresholds": {"target": 44, "target_source": "touch guideline of the project", "text": 12, "text_source": "type scale of the project"},
  "design": {"source": "tokens, version 3", "colors": ["#222222", "#ffffff"], "sizes": [14, 16, 20, 32], "fonts": ["Inter"], "spacing": [4, 8, 12, 16, 24, 40], "corners": [4, 8]},
  "levels": {"BRC-08": "minor"},
  "exceptions": [{"check": "BRC-26", "where": "Terms", "reason": "old button until March", "by": "Ana, design lead"}],
  "fixed_display": false
}
```
- `states` use the steps of `scenarios.md`. A state that cannot be reached is `blocked`.
- `design` holds the lists of the project for BRC-59 to BRC-61. Give only those it has; without a list its check reads `not applicable`, never `pass`. Take the values from its tokens or variables, not from the page that is checked. Round pills and circles are no corner of the list.
- `exceptions` need a reason and a person. They stay in the report. Contrast, keyboard and names below the agreed level are no exception: they stay faults (`rights-and-exceptions.md` in the references of `xnm-design-system-governance`, part 5).
- `fixed_display` leaves out the tests for a small phone.
- `data-check-ignore` on an element takes it out of the measurements. Say so when you use it.

## Where a measurement can be wrong
| Check | Meant patterns that are left alone | What it does not see |
|---|---|---|
| Sideways, lost, cut | frames that scroll, carousels, closed panels, text only for screen readers, dots with the full text on the element | content drawn on a canvas |
| Overlap, covered | badges, a button inside a field, layers that let presses through, the page behind a dialog | shapes that are not rectangles |
| Contrast | disabled controls, hidden text | text on pictures, gradients, blur and filters: `inconclusive`, look at the lightest and darkest place |
| Edge of a field | a fill or shadow that sets it apart | icons and charts |
| Focus | any visible change counts | whether the change is strong enough |
| Keyboard | arrow keys inside lists, tabs and menus; radio groups | elements that get their click from a script and have no role: look for them by hand |
| Targets | links in a sentence, room around a small target | the finger |
| Under a pointer | disabled controls, touch screens, text that is too pale without a pointer (BRC-11 says that once) | what a pointer opens elsewhere on the page; more than 60 kinds of things |
| Heading levels | going back up by several levels, hidden headings, the level the page begins with | whether a heading says what follows |
| Small text | short marks are only something to look at; raised numbers, drawings | distance, eyesight and the real size on a device |
| Sizes close together (BRC-49) | two families, whose equal sizes look unequal | why the step is small |
| Heading and rank (BRC-50) | a heading told apart by weight, colour or capitals | parts of a page that stand for themselves without `section` or `article` |
| Letters, lines, titles (BRC-48, 51 to 55) | headings and tables for length; short labels for capitals; stacked Vietnamese capitals get a higher limit | how the face itself runs: by eye |
| Link and hint (BRC-57, 58) | an underline, weight, sign or ground of its own; a hint hidden under a floating label | links on pictures; whether a link without an underline also changes under pointer and focus (G183 asks for it): look |
| Project lists (BRC-59 to 61) | whole pixels rounded; side margins, which the browser fills in by itself; drawings | a right value used for the wrong job; percentages and fluid sizes that fall between two steps |
| Colours (BRC-62 to 64) | messages, figures, drawings; half transparent colours among twins | what a hue means; colours in pictures |
| Room (BRC-68 to 70) | tables, frames that scroll, marks in a line | room that is meant to be tight |
| Filled buttons (BRC-71) | lists, bars, groups, tabs, switches | equal choices that are meant: then all is well |
| Things that jump (BRC-72) | what lies above the page, a rise by transform | what a click moves |
| Look alike (BRC-44 to 47, 65 to 67) | quotations, messages and chosen rows with a stripe; two boxes deep; a dialog or the frame of the page; blocks to choose from, or with photographs | whether the brief gives a reason. Never a fault: judge each with `xnm-visual-design-review` |
| Equals that differ | fewer than four of a kind, more than one that differs | why |

A simulated language shows where text has no room. It says nothing about a translation.

## Adding to this
A project or another skill uses these scripts and does not copy them:
- its own sizes with `--profiles-file`, in the form of `scripts/profiles.json`; extra fields are kept and not read here;
- its own states, thresholds with their source, levels and exceptions in a configuration;
- events from outside with `emit`, and states with identifiers in `window.prototypeState`;
- several pages or views, joined by the same scenario names;
- its own judgement on top of `report.json` and `run.json`. The fields `format`, `check`, `status`, `contexts`, `measured` and `id` stay as they are; new fields may be added.

For values of a design system or a comparison of two versions the same two files are the input: computed styles are read in the page, pictures and sums tell which version was seen.

What a project requires beyond that belongs to the project.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
