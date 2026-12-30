# The checks

**Contents:** Catalogue · Results · Configuration of a project · Where a measurement can be wrong · Adding to this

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
| BRC-43 | Text to be read is very small | measured | standard | major | none; the limit of 11 CSS pixels is set here and can be changed by the project |
| BRC-44 | Letters filled with a gradient | observation | standard | note |  |
| BRC-45 | A box with a coloured stripe at one side | observation | standard | note |  |
| BRC-46 | Boxes in boxes in boxes | observation | standard | note |  |
| BRC-47 | Equal blocks, each a small picture above a heading | observation | standard | note |  |

- **measured**: the same page gives the same answer. **observation**: something to look at, never a fault by itself. **engine**: found by axe-core 4, given with `--axe`; without it the check reads `unverified`.
- **comprehensive** when nothing is said, **standard** for a normal check, **quick** for a first idea. Comprehensive adds more sizes, reduced motion, text at 200 %, longer texts and Vietnamese letters, both simulated.
- The level is a starting point. The project can change it, and a fault on a control named under `primary` weighs one step more. A standard is named where one applies; meeting it and mattering to the user are two questions.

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
  "levels": {"BRC-08": "minor"},
  "exceptions": [{"check": "BRC-11", "where": "Terms", "reason": "brand colour until March", "by": "Ana, design lead"}],
  "fixed_display": false
}
```
- `states` use the steps of `scenarios.md`. A state that cannot be reached is `blocked`.
- `exceptions` need a reason and a person. They stay in the report.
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
| Look alike (BRC-44 to 47) | quotations, messages and chosen rows with a stripe; two boxes deep; a dialog or the frame of the page; blocks to choose from, or with photographs | whether the brief gives a reason. Never a fault: judge each with `xnm-visual-design-review` |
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
