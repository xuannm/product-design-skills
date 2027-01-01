# xnm-browser-check

> Open a prototype or web page in a real browser: pictures at several sizes, a click through its flows, and measured cut text, overlaps, contrast, names, keyboard, motion, type, colours, spacing, longer languages and dark mode. Use to see whether an HTML prototype or page works, or whether earlier faults are gone. Not for taste (xnm-visual-design-review), a full accessibility review (xnm-accessibility-review), Figma geometry (xnm-ui-pixel-qa), a rehearsal for a user test (xnm-prototype-test-readiness), building it (xnm-figma-to-prototype) or a build against its design (xnm-design-build-parity).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Browser Check

Use when something can be opened in a browser and the question is whether it runs, does what it should, or has faults that can be measured. Two scripts do the looking; you choose what to look at, read the result and look at the pictures.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-browser-check.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order; slides and design files in the one look of `document-pages.md` of `xnm-figma-production`. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The page: an HTML file or folder, or the address of a server that already runs on this computer. An address elsewhere only when the user says it may be opened.
- What it has to do: a flow, a list of requirements or the sentence of the user.
- Optional: sizes, themes, languages, a list of agreed exceptions, an earlier report.

## Choose by what was asked
| The user wants | Do | Leave out |
|---|---|---|
| "Does it work", "click through it", "test the main flow" | `scripts/page_run.py` with a scenario | measuring the look |
| "Show it at mobile and desktop", "render at 1440x900" | `scripts/page_run.py` with `--view`, no scenario | findings nobody asked for |
| "Any visual faults", "is text cut", "check it before handover" | `scripts/page_check.py`; one question with `--only` | a scenario, unless a state has to be reached first |
| "Is the contrast fine", "does the keyboard work", "dark mode" | `scripts/page_check.py --only` with those checks, `--theme dark` | the other areas |
| "Does it look like a template" | `scripts/page_check.py --only BRC-40,BRC-44,BRC-45,BRC-46,BRC-47,BRC-65,BRC-66,BRC-67` to find the places, then `xnm-visual-design-review` to judge them | calling a pattern a fault |
| "Are the sizes, line lengths, colours and distances right" | `scripts/page_check.py --only` with BRC-48 to 56, 62 to 64, 68 to 71; for a dense tool or a campaign first the limits in `references/checks.md` | calling a limit that is a judgement a fault |
| "Does it keep to our tokens" | the lists of the project under `design` in the configuration, then BRC-59 to 61 | lists guessed from the page itself |
| "Are the faults from last time gone" | `scripts/page_check.py --retest <report.json>` in the same sizes | new improvements |
| "Before and after side by side" | `scripts/beside.py` with the pictures of two runs | a verdict: a changed picture is not a better one |
| "Fix what is broken" | check, change, check again, as under "Correcting" | a redesign |

## Process
1. **See what is possible here.** A file that can be opened, Python with `playwright`, and a browser: run the scripts. Only a preview of the platform: open it there, look, and say that nothing was measured. Neither: read the code or the picture, and say what stays unverified. Try it once instead of guessing.
2. **Write the scenario** before running it: from the requirements, not from the code, so that it can fail. After each action comes what a person would then see. Format: `references/scenarios.md`.
3. **Run it** with `--set comprehensive`, unless the user wants a quick or normal check, in the sizes that matter for the product. The sizes in `scripts/profiles.json` are examples. A display with a fixed size gets its own: `--view 1280x480`, and `"fixed_display": true` in the configuration.
4. **Read the result, then look at the pictures yourself.** A page can pass every measurement and look wrong, and a finding can be meant. The catalogue of checks and their limits: `references/checks.md`.
5. **Sort what you found.** A fault is measured and matters to a task. An observation, such as one button that differs, is a question to the designer. Taste is a suggestion and is called one.
6. **Report** the first thing to fix, then the rest by its effect on people, with size, state, place and picture. Name what was not looked at.

## Correcting
Only when the user asked for it; "review" and "check" change nothing.
- Keep a copy of the report, change the cause and nothing else, run the same check again with `--retest`, and run the scenarios again.
- At most three rounds. Stop earlier when what is left needs a decision, or when a correction brings a new fault.
- Approved colours, texts and rules are not changed to satisfy a number: name the conflict and ask their owner.
- A fault is gone when the same check in the same situation no longer finds it. A changed file proves nothing.

## How far the evidence goes
Say which of these was reached, and never let one stand for the next:
code written → page opened → page drawn → actions carried out → expected result seen → faults measured → looked at by you → approved by a person.

No scan shows that a page is accessible, that it is good, or that people can use it.

## Safety
The scripts open a page in a browser without the user's sign-ins, answer its requests only from its own folder, and refuse the network. Do not add an address, install the packages of a project or start its server without a yes. Never use a page that sends real orders, payments or messages for a scenario.

## Rules
| Code | Rule |
|---|---|
| BRR-01 | Nothing is called run, seen or tested that was not |
| BRR-02 | Each scenario expects something that can turn out wrong |
| BRR-03 | A fault names place, size, state and measurement; without a measurement it is an observation |
| BRR-04 | What could not be measured is named and never counted as fine |
| BRR-05 | A review changes no file |
| BRR-06 | A correction is checked in the situation in which the fault was found |
| BRR-07 | Numbers from a browser are CSS pixels and say nothing about millimetres, brightness or a real device |

## Output
For a short question: the answer, the picture, and one sentence on what was not covered. For a report:
```
# Browser check – <page> – <date>
<what works and what to fix first, in two sentences>
Opened in: <browser, sizes, themes, language> · Scenarios: <n passed of n>
## Faults
| # | Level | Where: size, state, element | Seen | Expected | Fix | Test again |
## To look at (observations)
## Not covered, and who can check it
## Pictures
```

---

## File: `references/checks.md`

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

## File: `references/scenarios.md`

# Scenarios and evidence

## A scenario
A JSON file. Each scenario starts in a fresh browser, so none depends on another.
```json
{
  "ready": ".list-item",
  "scenarios": [
    {"id": "save", "title": "A change can be saved", "views": ["desktop", "mobile"], "start": "#profile", "clock": true,
     "steps": [
       {"do": "type", "target": {"label": "Full name"}, "text": "Ines Moreau"},
       {"do": "click", "target": {"role": "button", "name": "Save"}},
       {"do": "advance", "ms": 1000},
       {"expect": "visible", "target": {"text": "Changes saved."}},
       {"shot": "saved"}
     ]}
  ]
}
```

| Field | Meaning |
|---|---|
| `ready` | The page counts as loaded when this element is visible. Optional |
| `start` | Added to the address: `#part` or `?state=error` |
| `views` | Only in these sizes. Without it: in all that were asked for |
| `clock` | `true` stops the time of the page; `advance` moves it. Waiting times of any length then pass at once and always in the same way |
| `within` | On a step: how many seconds it may take, 3 without it |
| `errors_expected` | `true` when an error in the console belongs to the case |

**Actions** (`do`): `click`, `tap`, `double-click`, `hover`, `focus`, `type` with `text`, `clear`, `select` with `value`, `check`, `uncheck`, `press` with `key`, `go` with `to`, `back`, `reload`, `advance` with `ms`, `emit` with `event` and `detail`.

**Expectations** (`expect`): `visible`, `hidden`, `text`, `contains`, `value`, `count`, `enabled`, `disabled`, `checked`, `unchecked`, `focused`, `attribute` with `name`, `address`, `title`, `state` with `key`. The value stands in `is`.

**Targets**, exactly one: `{"role": "button", "name": "Save"}`, `{"label": "Email"}`, `{"text": "Saved"}`, `{"testid": "total"}`, `{"css": ".total"}`. Names count exactly; `"exact": false` allows a part. `"in"` holds another target to search in, `"nth"` counts from 0. Take the first kind that works: a target that people can name also shows that the control has a name. There is no way to click at a coordinate.

**State.** When the page keeps `window.prototypeState = {...}`, `{"expect": "state", "key": "saved.name", "is": "Ines"}` reads it. Use it beside what can be seen, not in its place.

**Events from outside.** `emit` sends a `CustomEvent` to the window. It stands for anything that does not come from the user: an answer of a system, a message, a changed condition.

## Good scenarios
- One goal of the user each, with the way that goes wrong beside the way that works.
- After every action the result that a person would notice. A click that raised no error shows nothing.
- The names on the screen, not the structure of the code.

## The evidence
`run.json` holds: page, a sum over all files the page used, time, browser and version, settings, every step with what was expected and what was seen, errors, missing files, refused addresses, names of the pictures, `levels` and `not_verified`.

| Status | Meaning |
|---|---|
| `passed` | All that was asked for ran, and every expectation held |
| `failed` | At least one expectation did not hold, or the page reported an error |
| `partial` | Something could not be run; the rest passed |
| `blocked` | The page did not come up |
| `skipped` | A step after a failed one, or a scenario made for another size |
| `unverified` | No browser here. Nothing was opened |

The sum changes with the files. Evidence with another sum belongs to another version.

## When it does not run
| Message | Do |
|---|---|
| playwright is not installed | `pip install playwright`, then `playwright install chromium`, if the user agrees to install |
| no browser could be started | An installed Chrome or Edge is used too; otherwise as above |
| `refused: https://…` | The page loads something from the network. Put the file beside the page, or allow the origin on purpose with `--allow-origin` |
| 2 elements fit | Name the target more exactly, or say in which part it stands with `in` |
| something else lies on top of it | Often a real fault. Look at the picture of the step |

---

## File: `scripts/beside.py`

```python
#!/usr/bin/env python3
"""Lay the pictures of two versions side by side, and say how much of each picture changed.

  python beside.py before.png after.png [more pairs ...] [--out beside.png]
  python beside.py run-1 run-2 [--out beside.png]        two folders of page_run.py or page_check.py: pictures of the same name belong together

Needs playwright with Chromium, like page_run.py; without it nothing is made and the exit code is 3. Pictures without a partner are named and left out.
"changed" is the share of points whose colour differs clearly. It says where to look. It does not say that something got better, or that a change is a fault.
"""
import base64, html, json, pathlib, sys

KINDS = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg"}
PAGE = """<!doctype html><style>body{margin:0;padding:24px;background:#8a8a8a;font:16px/1.4 sans-serif;color:#000}section{display:flex;gap:24px;margin-bottom:32px;align-items:flex-start}
figure{margin:0;background:#fff}figcaption{padding:6px 10px}img{display:block;max-width:%dpx}</style>%s"""
DIFF = """async ([a, b]) => { const load = s => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = s; }); const [x, y] = await Promise.all([load(a), load(b)]);
const w = Math.max(x.width, y.width), h = Math.max(x.height, y.height), data = i => { const c = Object.assign(document.createElement('canvas'), { width: w, height: h }).getContext('2d'); c.fillStyle = '#f0f'; c.fillRect(0, 0, w, h); c.drawImage(i, 0, 0); return c.getImageData(0, 0, w, h).data; };
const p = data(x), q = data(y); let n = 0; for (let i = 0; i < p.length; i += 4) if (Math.abs(p[i] - q[i]) + Math.abs(p[i + 1] - q[i + 1]) + Math.abs(p[i + 2] - q[i + 2]) > 60) n++; return { share: n / (w * h), sizes: [x.width, x.height, y.width, y.height] }; }"""


def pairs(args):
    """([(name, before, after)], [names without a partner])"""
    a = [pathlib.Path(x) for x in args]
    if len(a) == 2 and all(x.is_dir() for x in a):
        one, two = ({f.relative_to(x).as_posix(): f for f in sorted(x.rglob("*")) if f.suffix.lower() in KINDS} for x in a)
        return [(n, one[n], two[n]) for n in one if n in two], sorted(set(one) ^ set(two))
    if len(a) % 2 or not a or not all(x.is_file() and x.suffix.lower() in KINDS for x in a):
        return None, []
    return [(a[i + 1].name, a[i], a[i + 1]) for i in range(0, len(a), 2)], []


def main(argv=None):
    argv, out = list(sys.argv[1:] if argv is None else argv), pathlib.Path("beside.png")
    if "--out" in argv and argv.index("--out") + 1 < len(argv):
        i = argv.index("--out")
        out = pathlib.Path(argv[i + 1])
        del argv[i:i + 2]
    found, alone = pairs(argv)
    if found is None or any(a.startswith("--") for a in argv):
        print(__doc__)
        return 2
    for n in alone:
        print("no partner: %s" % n)
    if not found:
        print("No two pictures belong together; nothing was made")
        return 2
    try:
        from playwright.sync_api import sync_playwright, Error
    except ImportError:
        print("unverified: playwright is not here, no picture was made")
        return 3
    data = lambda f: "data:image/%s;base64,%s" % (KINDS[f.suffix.lower()], base64.b64encode(f.read_bytes()).decode())
    rows, results, wide = [], [], 0
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Error as why:
            print("unverified: no browser could be started (%s)" % str(why).split("\n")[0])
            return 3
        page = browser.new_page()
        for name, a, b in found:
            r = page.evaluate(DIFF, [data(a), data(b)])
            results.append({"picture": name, "changed": round(r["share"], 4), "sizes": r["sizes"]})
            wide = max(wide, min(900, max(r["sizes"][0], r["sizes"][2])))
            rows.append("<section>%s</section>" % "".join("<figure><figcaption>%s: %s</figcaption><img src='%s'></figure>" % (w, html.escape(name), data(f)) for w, f in (("before", a), ("after", b))))
            print("%5.1f%% changed  %s%s" % (100 * r["share"], name, "" if r["sizes"][:2] == r["sizes"][2:] else "  (other size: %d x %d, now %d x %d)" % tuple(r["sizes"])))
        page.set_viewport_size({"width": 2 * wide + 72, "height": 800})
        page.set_content(PAGE % (wide, "".join(rows)))
        page.wait_for_function("[...document.images].every(i => i.complete)")
        out.parent.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(out), full_page=True)
        browser.close()
    out.with_suffix(".json").write_text(json.dumps({"pairs": results, "alone": alone}, indent=1) + "\n", encoding="utf-8")
    print("written: %s. Look at it: a changed picture is not a better one" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/checks.json`

```json
{
 "about": "The checks of page_check.py. kind: measured = the same page gives the same answer and a fault is a fault; observation = something to look at, never a fault by itself; engine = found by axe-core. level: the severity when nothing else is known; a project can change it. set: the smallest profile that holds the check. limits: the numbers the checks compare with, kept here and not in the code; a project sets its own under thresholds.",
 "limits": {
  "target": {"value": 24, "unit": "CSS pixels", "source": "WCAG 2.2, 2.5.8"},
  "text": {"value": 12, "unit": "CSS pixels", "source": "TYPO-03 in xnm-typography-system; no standard gives one"},
  "line": {"value": 80, "unit": "letters in the widest line", "source": "WCAG 2.2, 1.4.8 (AAA); studies on screens found no one best length (Dyson 2004)"},
  "line_wide": {"value": 40, "unit": "letters, Chinese, Japanese, Korean", "source": "WCAG 2.2, 1.4.8 (AAA)"},
  "step": {"value": 1.1, "unit": "larger size divided by smaller", "source": "Judgement of this library; 14 and 16 are 1.14, 15 and 16 are 1.07"},
  "capitals": {"value": 40, "unit": "letters", "source": "Judgement of this library; reading capitals is slower (Tinker 1963)"},
  "loose": {"value": 0.05, "unit": "of the size", "source": "Judgement of this library; text spacing set by the reader (WCAG 1.4.12) is another matter"},
  "tight": {"value": 0.02, "unit": "of the size, below none", "source": "Judgement of this library"},
  "tight_title": {"value": 0.05, "unit": "of the size, below none", "source": "Judgement of this library; optical-setting.md in xnm-typography-system"},
  "justified": {"value": 60, "unit": "letters in the widest line", "source": "Judgement of this library, after Bringhurst: narrow justified text tears open"},
  "title_low": {"value": 1.0, "unit": "line height by size", "source": "Judgement of this library"},
  "title_marks": {"value": 1.15, "unit": "line height by size", "source": "Judgement of this library, from marks measured in six faces: other-scripts.md in xnm-typography-system"},
  "title_high": {"value": 1.4, "unit": "line height by size", "source": "Judgement of this library"},
  "centred": {"value": 3, "unit": "lines", "source": "Judgement of this library"},
  "field_text": {"value": 16, "unit": "CSS pixels", "source": "behaviour of Safari on iPhone"},
  "link": {"value": 3, "unit": "contrast between the two texts", "source": "WCAG technique G183"},
  "hint": {"value": 4.5, "unit": "contrast", "source": "WCAG 2.2, 1.4.3"},
  "twins": {"value": 0.012, "unit": "distance in OKLab", "source": "Judgement of this library; about half of what is just seen side by side"},
  "hues": {"value": 4, "unit": "families of hue", "source": "Judgement of this library"},
  "cramped": {"value": 0.5, "unit": "of the size of the letters", "source": "Judgement of this library"},
  "edge_small": {"value": 12, "unit": "CSS pixels, windows up to 480", "source": "Judgement of this library"},
  "edge_large": {"value": 16, "unit": "CSS pixels", "source": "Judgement of this library"},
  "jump": {"value": 1, "unit": "CSS pixels", "source": "what can be seen"}
 },
 "checks": {
  "BRC-01": {"name": "The page scrolls sideways", "area": "layout", "kind": "measured", "level": "major", "set": "quick", "standard": "WCAG 2.2, 1.4.10 at a width of 320 CSS pixels", "fix": "Find the widest element named here and let it wrap, shrink or scroll inside its own frame.", "again": "Open the page at the same size and scroll sideways."},
  "BRC-02": {"name": "A control lies outside the reachable area", "area": "layout", "kind": "measured", "level": "critical", "set": "quick", "fix": "Let the area around it scroll, or keep room for it.", "again": "Try to reach and use the control at the same size."},
  "BRC-03": {"name": "Text is cut off", "area": "text", "kind": "measured", "level": "major", "set": "quick", "fix": "Let the box grow with its text, or allow a second line.", "again": "Read the whole text at the same size and language."},
  "BRC-04": {"name": "Marks above or below letters are cut", "area": "text", "kind": "measured", "level": "minor", "set": "standard", "fix": "Raise the line height, or stop the box from cutting what sticks out.", "again": "Look at a word such as \"Ẩm\" or \"Ệ\" at the same size."},
  "BRC-05": {"name": "Two controls lie on each other", "area": "layout", "kind": "measured", "level": "major", "set": "quick", "fix": "Give both room, or let the row wrap.", "again": "Press each of them near the shared edge."},
  "BRC-06": {"name": "A control is covered", "area": "layout", "kind": "measured", "level": "critical", "set": "quick", "fix": "Move what lies on top, or let presses pass through it if it is only decoration.", "again": "Press the control in its middle."},
  "BRC-07": {"name": "A control that cannot be seen can be focused", "area": "layout", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 2.4.7", "fix": "Show it, at least while it has the focus, or take it out of the tab order.", "again": "Press Tab until the focus reaches it."},
  "BRC-08": {"name": "Shortened text without a way to read all of it", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Offer the full text somewhere: on its own page, on focus, or on a second line.", "again": "Look for the full text."},
  "BRC-09": {"name": "A font did not load", "area": "text", "kind": "measured", "level": "minor", "set": "standard", "fix": "Correct the address of the font file or take the font out.", "again": "Open the page and look at the list of fonts."},
  "BRC-10": {"name": "Lines of a longer text stand close together", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Try a line height of about 1.4 to 1.6 for running text.", "again": "Read the paragraph."},
  "BRC-11": {"name": "Text does not stand out enough from its background", "area": "contrast", "kind": "measured", "level": "major", "set": "quick", "standard": "WCAG 2.2, 1.4.3", "fix": "Change one of the two colours. If they are approved brand colours, ask their owner first.", "again": "Measure the same text in the same state and theme."},
  "BRC-12": {"name": "The edge of a field or button is hard to see", "area": "contrast", "kind": "measured", "level": "minor", "set": "standard", "standard": "WCAG 2.2, 1.4.11", "fix": "Give the border or the fill a contrast of 3:1 to what is around it.", "again": "Measure border and fill again."},
  "BRC-13": {"name": "The focus cannot be seen", "area": "keyboard", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 2.4.7", "fix": "Give :focus-visible an outline that contrasts with the background.", "again": "Press Tab until the control has the focus and look at it."},
  "BRC-14": {"name": "A control cannot be reached with the keyboard", "area": "keyboard", "kind": "measured", "level": "critical", "set": "standard", "standard": "WCAG 2.2, 2.1.1", "fix": "Use a real button or link, or add tabindex and key handling.", "again": "Press Tab through the page."},
  "BRC-15": {"name": "The keyboard gets stuck", "area": "keyboard", "kind": "measured", "level": "critical", "set": "standard", "standard": "WCAG 2.2, 2.1.2", "fix": "Let Tab and Shift+Tab leave the element, or Escape close it.", "again": "Press Tab from the element that was named."},
  "BRC-16": {"name": "The focused control is hidden behind something", "area": "keyboard", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 2.4.11", "fix": "Add scroll-padding for fixed bars.", "again": "Press Tab until the control has the focus."},
  "BRC-17": {"name": "The focus is not kept or not given back by a dialog", "area": "keyboard", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 2.4.3; ARIA pattern for dialogs", "fix": "Move the focus into the dialog, keep it there, close on Escape, and return it to the control that opened it.", "again": "Open the dialog, press Tab several times, press Escape."},
  "BRC-18": {"name": "A control has no name", "area": "accessibility", "kind": "measured", "level": "critical", "set": "quick", "standard": "WCAG 2.2, 4.1.2", "fix": "Add visible text or an aria-label that says what it does.", "again": "Read its name in the accessibility tree."},
  "BRC-19": {"name": "A field has no label", "area": "accessibility", "kind": "measured", "level": "major", "set": "quick", "standard": "WCAG 2.2, 3.3.2 and 4.1.2", "fix": "Connect a <label> to the field. A placeholder is no label.", "again": "Press the label: the field has to get the focus."},
  "BRC-20": {"name": "A finding of axe-core", "area": "accessibility", "kind": "engine", "level": "major", "set": "standard", "standard": "named by the engine", "fix": "Follow the note of the rule.", "again": "Run the same rule again."},
  "BRC-21": {"name": "The language of the page is not given", "area": "accessibility", "kind": "measured", "level": "minor", "set": "quick", "standard": "WCAG 2.2, 3.1.1", "fix": "Add lang to the <html> element.", "again": "Read the attribute."},
  "BRC-22": {"name": "A target is small and close to another", "area": "targets", "kind": "measured", "level": "minor", "set": "standard", "standard": "WCAG 2.2, 2.5.8: 24 by 24 CSS pixels or enough room around it", "fix": "Make the pressable area larger, or leave more room between the two.", "again": "Measure the area and the distance.", "limits": ["target"]},
  "BRC-23": {"name": "A style variable has no value", "area": "theme", "kind": "measured", "level": "minor", "set": "standard", "fix": "Define the variable for this theme or give var() a second value.", "again": "Open the page in the same theme."},
  "BRC-24": {"name": "Motion goes on although less motion was asked for", "area": "motion", "kind": "measured", "level": "minor", "set": "comprehensive", "standard": "related to WCAG 2.2, 2.2.2 and 2.3.3", "fix": "Stop endless movement under prefers-reduced-motion.", "again": "Turn on reduced motion and open the page."},
  "BRC-25": {"name": "Content disappears when less motion is asked for", "area": "motion", "kind": "measured", "level": "major", "set": "comprehensive", "fix": "Do not let content depend on an animation to become visible.", "again": "Turn on reduced motion and look for the content."},
  "BRC-26": {"name": "One control differs from its equals", "area": "consistency", "kind": "observation", "level": "note", "set": "standard", "fix": "If the difference is not meant, use the same style.", "again": "Compare the controls."},
  "BRC-27": {"name": "The page reports an error or misses a file", "area": "running", "kind": "measured", "level": "major", "set": "quick", "fix": "Correct the script or the address of the file.", "again": "Open the page with page_run.py."},
  "BRC-28": {"name": "The page is empty", "area": "running", "kind": "measured", "level": "critical", "set": "quick", "fix": "Look at the errors of the page first.", "again": "Open the page."},
  "BRC-29": {"name": "A picture is not shown", "area": "running", "kind": "measured", "level": "major", "set": "quick", "fix": "Correct the address, or put something in its place that was made for it.", "again": "Open the page and look at the place."},
  "BRC-30": {"name": "The chosen font is not there", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Deliver the font with the page, or choose and look at the replacement.", "again": "Look at the text on a computer without the font."},
  "BRC-31": {"name": "Edges nearly meet", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "Put both on one edge, or make the distance clear.", "again": "Look along the edge."},
  "BRC-32": {"name": "Many values of one kind", "area": "consistency", "kind": "observation", "level": "note", "set": "standard", "fix": "Say what each is for, and let the others go.", "again": "Count again."},
  "BRC-33": {"name": "A control does not answer a pointer", "area": "consistency", "kind": "observation", "level": "note", "set": "comprehensive", "fix": "Add a change for :hover and :active; it is never the only sign.", "again": "Point at it and press it."},
  "BRC-34": {"name": "Short labels break in a bar or button", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "Take something out of the row, or give the small window a row of its own.", "again": "Look at the row in the small window."},
  "BRC-35": {"name": "A heading stands nearer to the text before it", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "More room above the heading than below it.", "again": "Squint: which block does the heading belong to?"},
  "BRC-36": {"name": "A small picture and its label do not share a middle", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "Align both in one line box; then correct by eye.", "again": "Enlarge the control."},
  "BRC-37": {"name": "An inner corner is too round for the outer one", "area": "consistency", "kind": "observation", "level": "note", "set": "standard", "fix": "Inner corner = outer corner less the distance between them.", "again": "Enlarge the corner."},
  "BRC-38": {"name": "One short word is left on the last line of a title", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "text-wrap: balance, or a break chosen by hand.", "again": "Read the title in both windows."},
  "BRC-39": {"name": "Numbers in a column are not set to be compared", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Align at the right or the decimal and use tabular figures.", "again": "Compare two numbers in the column."},
  "BRC-40": {"name": "Nothing leads in the first view", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "Decide what comes first and lower the rest before raising it.", "again": "Look from far away: what is seen first?"},
  "BRC-41": {"name": "Text does not stand out while a pointer rests on it", "area": "contrast", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 1.4.3, in the state under a pointer", "fix": "Change text and ground together in :hover, and measure the pair.", "again": "Rest the pointer on it and measure the same text."},
  "BRC-42": {"name": "A heading level is left out", "area": "accessibility", "kind": "measured", "level": "minor", "set": "standard", "standard": "related to WCAG 2.2, 1.3.1; technique G141. No criterion by itself", "fix": "Give the heading the next level and set its size in the style.", "again": "Read the list of headings in their order."},
  "BRC-43": {"name": "Text to be read is very small", "area": "text", "kind": "measured", "level": "major", "set": "standard", "standard": "none; the limit of 12 CSS pixels is set here (TYPO-03) and can be changed by the project", "fix": "Raise the size, and take text out if the room is not there.", "again": "Read it at the same size of window, without coming closer.", "limits": ["text"]},
  "BRC-44": {"name": "Letters filled with a gradient", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "One colour; let size and words carry the title. GEN-05 in xnm-visual-design-review.", "again": "Which sentence of the brief explains it?"},
  "BRC-45": {"name": "A box with a coloured stripe at one side", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "Leave the stripe out, or put a sign and a word where the state matters.", "again": "Cover the stripe: what is no longer known?"},
  "BRC-46": {"name": "Boxes in boxes in boxes", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "Keep one container; separate inside it by headings, room and lines. GEN-02 in xnm-visual-design-review.", "again": "Take a frame away: is anything unclear?"},
  "BRC-47": {"name": "Equal blocks, each a small picture above a heading", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "Give the weightiest one more room, or make a list. GEN-03 and GEN-13 in xnm-visual-design-review.", "again": "Exchange the pictures: does anybody notice?"},
  "BRC-48": {"name": "Lines of a text are very long", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Give the text a width of its own: 45 to 75 letters. TYPO-04 in xnm-typography-system.", "again": "Read from the end of one line to the start of the next.", "limits": ["line", "line_wide"]},
  "BRC-49": {"name": "Two sizes of letters are too near to tell apart", "area": "type and scale", "kind": "observation", "level": "note", "set": "standard", "fix": "Merge the two, or make the step clear; let weight or colour carry small differences.", "again": "Put both side by side: which is the larger?", "limits": ["step"]},
  "BRC-50": {"name": "The look of a heading does not fit its rank", "area": "type and scale", "kind": "observation", "level": "note", "set": "standard", "standard": "related to WCAG 2.2, 1.3.1", "fix": "Set the size by rank within one part of the page, or correct the level.", "again": "Read only the headings: is the order seen?"},
  "BRC-51": {"name": "A longer text stands in capitals", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Sentence case; capitals for a short label only.", "again": "Read it aloud at your usual speed.", "limits": ["capitals"]},
  "BRC-52": {"name": "The room between letters does not fit the size", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Running text: none. Titles: a little tighter, by eye. Joined scripts such as Arabic: never.", "again": "Look at r n and at c l: do they stay two letters?", "limits": ["loose", "tight", "tight_title"]},
  "BRC-53": {"name": "A narrow text is set to both edges", "area": "text", "kind": "observation", "level": "note", "set": "standard", "standard": "related to WCAG 2.2, 1.4.8 (AAA)", "fix": "Align at the start. Only in a long article: turn on hyphens and give it more width.", "again": "Squint: do white rivers run through it?", "limits": ["justified"]},
  "BRC-54": {"name": "The lines of a title stand too close or too far apart", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "About 1.1 to 1.25 for Latin titles; more where marks are stacked, as in Vietnamese capitals.", "again": "Do the lines read as one title without touching?", "limits": ["title_low", "title_marks", "title_high"]},
  "BRC-55": {"name": "A longer text is centred", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "Align it at the start; centre up to three lines.", "again": "Does the eye find the start of each line?", "limits": ["centred"]},
  "BRC-56": {"name": "The text in a field is small on a phone", "area": "text", "kind": "observation", "level": "note", "set": "standard", "fix": "16 pixels in fields on phones: some browsers enlarge the page when a smaller one gets the focus.", "again": "Tap the field on a phone.", "limits": ["field_text"]},
  "BRC-57": {"name": "Only colour tells a link from its sentence", "area": "contrast", "kind": "measured", "level": "minor", "set": "standard", "standard": "WCAG 2.2, 1.4.1; technique G183 names 3:1 between the two texts", "fix": "Underline links in running text.", "again": "Set the page in grey: where are the links?", "limits": ["link"]},
  "BRC-58": {"name": "The hint in a field is too pale", "area": "contrast", "kind": "measured", "level": "major", "set": "standard", "standard": "WCAG 2.2, 1.4.3", "fix": "Darken the hint; put what is needed into the label or beneath the field.", "again": "Measure the hint in the empty field.", "limits": ["hint"]},
  "BRC-59": {"name": "A colour that the project does not have", "area": "system", "kind": "measured", "level": "minor", "set": "standard", "standard": "the project's own list, design.colors", "fix": "Take the colour of the list that has this job, or add this one with a job.", "again": "Read the colour again."},
  "BRC-60": {"name": "A size or typeface that the project does not have", "area": "system", "kind": "measured", "level": "minor", "set": "standard", "standard": "the project's own list, design.sizes and design.fonts", "fix": "Take the step of the scale, or add this one with a job.", "again": "Read size and typeface again."},
  "BRC-61": {"name": "A distance or corner that the project does not have", "area": "system", "kind": "measured", "level": "minor", "set": "standard", "standard": "the project's own list, design.spacing and design.corners", "fix": "Take the nearest step that keeps groups apart. LAY-01 in xnm-layout-grid-design.", "again": "Read the value again."},
  "BRC-62": {"name": "Two colours with one job cannot be told apart", "area": "colour", "kind": "observation", "level": "note", "set": "standard", "fix": "Keep one of them.", "again": "Put both side by side.", "limits": ["twins"]},
  "BRC-63": {"name": "Many strong hues", "area": "colour", "kind": "observation", "level": "note", "set": "standard", "fix": "Say what each hue means; calm those that mean nothing.", "again": "Which colour calls first, and should it?", "limits": ["hues"]},
  "BRC-64": {"name": "Grey letters on a coloured ground", "area": "colour", "kind": "observation", "level": "note", "set": "standard", "fix": "Take the quiet text from the hue of the ground, then measure contrast. Part 4 of colour-by-eye.md in xnm-color-system.", "again": "Does the text look dusty?"},
  "BRC-65": {"name": "A gradient from violet to blue or pink as a ground", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "One ground whose colour comes from the subject. GEN-05 in xnm-visual-design-review.", "again": "Which sentence of the brief explains it?"},
  "BRC-66": {"name": "A coloured glow around a box", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "A neutral shadow if it lies above something, else none. GEN-07 in xnm-visual-design-review.", "again": "Take it away: what is no longer known?"},
  "BRC-67": {"name": "A small label in capitals above heading after heading", "area": "look alike", "kind": "observation", "level": "note", "set": "standard", "fix": "Keep it where it tells something the heading does not.", "again": "Cover the labels: what is missing?"},
  "BRC-68": {"name": "Text nearly touches the side of its box", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "More room at the sides than between the lines.", "again": "Look at the edge, not at the words.", "limits": ["cramped", "edge_large"]},
  "BRC-69": {"name": "Text runs to the edge of the window", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "A margin of 16 pixels on phones, more on larger windows.", "again": "Hold the phone: does the thumb cover letters?", "limits": ["edge_small", "edge_large"]},
  "BRC-70": {"name": "Headings have as much room below as above", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "Clearly more room above a heading than below it. GEN-17 in xnm-visual-design-review.", "again": "Squint: how many parts has the page?"},
  "BRC-71": {"name": "Several filled buttons of one look side by side", "area": "layout", "kind": "observation", "level": "note", "set": "standard", "fix": "One leads; the others get a line or plain text. If all are equal, none is filled.", "again": "Which one is pressed first?"},
  "BRC-72": {"name": "Things jump while a pointer rests on something", "area": "layout", "kind": "measured", "level": "minor", "set": "standard", "fix": "Keep the room for the state from the start: a transparent border, the width of the bold text.", "again": "Move the pointer across and watch the neighbours.", "limits": ["jump"]}
 },
 "by_hand": [
  "Does the order in which the focus moves make sense for the task?",
  "Is the page understandable with a screen reader, with speech input and with a magnifier?",
  "Do alternative texts say what the picture means here?",
  "Do error messages tell how to correct the entry?",
  "Is anything told by colour alone?",
  "Does anything flash more than three times a second?",
  "Are the texts right, also in every translation?",
  "Does the look fit the brand, the people and the situation?"
 ]
}
```

---

## File: `scripts/measure.js`

/* Measurements inside the page. Returns plain facts; page_check.py decides what they mean. Nothing in the page is changed for good. */
(() => {
  const CONTROL = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=checkbox],[role=switch],[role=radio],[role=tab],[role=menuitem],[role=option],[role=slider],[role=combobox],[tabindex]:not([tabindex="-1"]),[onclick]';
  const box = e => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const round = b => ({ x: Math.round(b.x + scrollX), y: Math.round(b.y + scrollY), w: Math.round(b.w), h: Math.round(b.h) });
  const style = e => getComputedStyle(e);
  const parents = function* (e) { for (let p = e.parentElement; p; p = p.parentElement) yield p; };
  function shown(e) {
    if (e.checkVisibility && !e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false;
    const b = box(e); return b.w > 0 && b.h > 0;
  }
  // drawn on the screen although it is only there for screen readers: 1 pixel boxes, clipped away
  const readerOnly = e => { for (let p = e; p; p = p.parentElement) { const s = style(p), b = box(p); if ((b.w <= 1.5 || b.h <= 1.5) && s.overflow !== 'visible' || /inset\(50%|rect\((0|1)px/.test(s.clipPath + s.clip)) return true; } return false; };
  // put outside the page on purpose, as a skip link is until it gets the focus
  const offPage = e => { const b = box(e), rtl = document.documentElement.dir === 'rtl'; return ![e, ...parents(e)].some(p => style(p).position === 'fixed') && (b.y + b.h + scrollY <= 0 || (rtl ? b.x >= document.documentElement.clientWidth : b.x + b.w + scrollX <= 0)); };
  const disabled = e => e.disabled || e.getAttribute('aria-disabled') === 'true' || !!e.closest('fieldset:disabled,[inert]') || !!(e.labels === undefined && e.closest('button:disabled'));
  const text = e => (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim();
  function name(e) {
    const by = (e.getAttribute('aria-labelledby') || '').split(/\s+/).map(i => document.getElementById(i)).filter(Boolean).map(x => x.textContent).join(' ').trim();
    const pics = [...e.querySelectorAll('img[alt],svg title,[aria-label]')].map(x => x.getAttribute('alt') || x.getAttribute('aria-label') || x.textContent).join(' ').trim();
    const label = e.labels && e.labels.length ? [...e.labels].map(text).join(' ') : '';
    return (by || e.getAttribute('aria-label') || label || (/^(INPUT)$/.test(e.tagName) && /^(submit|button|reset)$/.test(e.type) ? e.value || (e.type === 'button' ? '' : e.type) : '') || (/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName) ? '' : text(e)) || pics || e.getAttribute('title') || '').trim();
  }
  function where(e) {
    if (e.id && document.querySelectorAll('#' + CSS.escape(e.id)).length === 1) return '#' + CSS.escape(e.id);
    const out = [];
    const alone = () => { try { return document.querySelectorAll(out.join(' > ')).length < 2; } catch (_) { return true; } };
    for (let x = e; x && x !== document.documentElement && (out.length < 6 || !alone()); x = x.parentElement) {   // two deep places never share a name
      if (x !== e && x.id) { out.unshift('#' + CSS.escape(x.id)); break; }
      const same = x.parentElement ? [...x.parentElement.children].filter(s => s.tagName === x.tagName) : [x];
      out.unshift(x.tagName.toLowerCase() + (same.length > 1 ? ':nth-of-type(' + (same.indexOf(x) + 1) + ')' : ''));
    }
    return out.join(' > ');
  }
  // what makes two elements the same component: tag, role and classes, without numbers that only count
  const kin = e => e.tagName.toLowerCase() + (e.type && e.tagName === 'INPUT' ? '[' + e.type + ']' : '') + (e.getAttribute('role') ? '[' + e.getAttribute('role') + ']' : '') + [...e.classList].filter(c => !/\d{3,}|^(is|has|js)-/.test(c)).sort().map(c => '.' + c).join('');
  // for an element without a class: its way up to the next element with one, without positions, so that equal rows of a list are one component
  const shape = e => { const out = []; for (let x = e; x && x !== document.body && out.length < 5; x = x.parentElement) { out.unshift(kin(x)); if (x !== e && x.classList.length) break; } return out.join(' > '); };
  const pinned = e => [e, ...parents(e)].some(p => /fixed|sticky/.test(style(p).position));
  const fact = (e, more) => Object.assign({ where: where(e), kin: kin(e), shape: shape(e), label: (name(e) || text(e)).slice(0, 80), box: round(box(e)), pinned: pinned(e) }, more);
  const ignored = e => !!e.closest('[data-check-ignore]');
  const scrolls = (e, axis) => { const v = style(e)['overflow' + axis]; return (v === 'auto' || v === 'scroll') && (axis === 'X' ? e.scrollWidth > e.clientWidth + 1 : e.scrollHeight > e.clientHeight + 1); };
  const clips = (e, axis) => /hidden|clip/.test(style(e)['overflow' + axis]);
  const all = sel => [...document.querySelectorAll(sel)].filter(e => !ignored(e));
  const modal = () => { const open = [...document.querySelectorAll('dialog[open],[role=dialog][aria-modal=true],[role=alertdialog][aria-modal=true]')].filter(shown); return open[open.length - 1] || null; };
  const inPlay = e => { const m = modal(); return !m || m.contains(e); };

  // ---- colours
  function rgba(s) {
    const c = rgba.c || (rgba.c = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true }));
    c.clearRect(0, 0, 1, 1); c.fillStyle = '#000'; c.fillStyle = s; c.fillRect(0, 0, 1, 1);
    const d = c.getImageData(0, 0, 1, 1).data, m = /[\d.]+%?\)$/.exec(s), a = /^(rgba|hsla)|\//.test(s) && m ? (m[0].includes('%') ? parseFloat(m[0]) / 100 : parseFloat(m[0])) : s === 'transparent' ? 0 : 1;
    if (a === 0) return [0, 0, 0, 0];
    if (a < 1) { const n = (s.match(/[\d.]+/g) || []).map(Number); if (/^rgba?\(/.test(s)) return [n[0], n[1], n[2], a]; c.clearRect(0, 0, 1, 1); c.fillStyle = s; c.fillRect(0, 0, 1, 1); const x = c.getImageData(0, 0, 1, 1).data; return [x[0], x[1], x[2], a]; }
    return [d[0], d[1], d[2], 1];
  }
  const over = (top, below) => { const a = top[3] + below[3] * (1 - top[3]); return a === 0 ? [0, 0, 0, 0] : [0, 1, 2].map(i => (top[i] * top[3] + below[i] * below[3] * (1 - top[3])) / a).concat(a); };
  const lum = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const hex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const base = () => { const dark = matchMedia('(prefers-color-scheme:dark)').matches && /dark/.test(style(document.documentElement).colorScheme); return dark ? [18, 18, 18, 1] : [255, 255, 255, 1]; };
  /* The colour behind an element, or the reason why it cannot be said. Elements that are not ancestors but lie behind are found by position. */
  function behind(e, self = true) {
    const b = box(e), px = Math.min(Math.max(b.x + b.w / 2, 0), innerWidth - 1), py = Math.min(Math.max(b.y + b.h / 2, 0), innerHeight - 1);
    const stack = document.elementsFromPoint(px, py), at = stack.indexOf(e);
    const list = at >= 0 ? stack.slice(at) : [e, ...parents(e)];
    if (!self) list.shift();
    let c = [0, 0, 0, 0];
    for (const x of list) {
      const s = style(x);
      if (s.backgroundImage !== 'none') return { why: /gradient/.test(s.backgroundImage) ? 'a gradient lies behind it' : 'a picture lies behind it' };
      if (/^(IMG|VIDEO|CANVAS|PICTURE|IFRAME)$/.test(x.tagName) && x !== e) return { why: 'a picture lies behind it' };
      if (s.backdropFilter && s.backdropFilter !== 'none') return { why: 'a blurred layer lies behind it' };
      if (s.mixBlendMode !== 'normal' || s.filter !== 'none') return { why: 'a filter or blend mode changes the colours' };
      const bg = rgba(s.backgroundColor);
      if (bg[3] > 0) c = over(c, bg);
      if (c[3] >= 0.999) return { colour: c };
    }
    return { colour: over(c, base()) };
  }
  const opacity = e => { let o = +style(e).opacity; for (const p of parents(e)) o *= +style(p).opacity; return o; };

  function textParts() {
    const out = new Map(), walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) { const e = walk.currentNode.parentElement;
      if (walk.currentNode.data.trim() && e && !out.has(e) && !/^(SCRIPT|STYLE|NOSCRIPT|OPTION|TEMPLATE|TITLE)$/.test(e.tagName) && !ignored(e) && shown(e) && !readerOnly(e)) out.set(e, walk.currentNode); }
    return [...out.keys()];
  }

  const M = {};
  M.runtime = () => ({ lang: document.documentElement.getAttribute('lang') || '', dir: document.documentElement.dir || 'ltr', title: document.title, fonts: document.fonts ? [...document.fonts].filter(f => f.status === 'error').map(f => f.family.replace(/["']/g, '')) : [] });

  M.sideways = () => {
    const w = document.documentElement.clientWidth, root = document.scrollingElement;
    if (root.scrollWidth <= w + 1 || clips(document.documentElement, 'X') || clips(document.body, 'X')) return { extra: 0, items: [] };
    const wide = all('body *').filter(e => shown(e) && box(e).x + box(e).w + scrollX > w + 1 && ![...parents(e)].some(p => scrolls(p, 'X') || clips(p, 'X')) && style(e).position !== 'fixed');
    return { extra: root.scrollWidth - w, items: wide.filter(e => ![...e.children].some(c => wide.includes(c))).slice(0, 5).map(e => fact(e, { over: Math.round(box(e).x + box(e).w + scrollX - w) })) };
  };

  M.cut = () => {
    const out = [];
    for (const e of textParts()) {
      const s = style(e), range = document.createRange(); range.selectNodeContents(e);
      const t = range.getBoundingClientRect(); if (!t.width) continue;
      for (const p of [e, ...parents(e)]) {
        if (p === document.body || p === document.documentElement) break;
        if (scrolls(p, 'X') || scrolls(p, 'Y')) break;                       // what scrolls can be read
        const b = p.getBoundingClientRect(), ps = style(p);
        const gone = t.right <= b.left + 1 || t.left >= b.right - 1 || t.bottom <= b.top + 1 || t.top >= b.bottom - 1;
        if (gone && (clips(p, 'X') || clips(p, 'Y'))) break;                  // a closed panel or another slide; a lost control is asked for below
        const x = clips(p, 'X') ? Math.max(t.right - b.right, b.left - t.left) : 0, y = clips(p, 'Y') ? Math.max(t.bottom - b.bottom, b.top - t.top) : 0;
        const dots = ps.textOverflow === 'ellipsis' || s.webkitLineClamp !== 'none' && s.webkitLineClamp || ps.webkitLineClamp !== 'none' && ps.webkitLineClamp;
        const line = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2;
        const empty = Math.max(0, (line - parseFloat(s.fontSize)) / 2);       // air above and below the letters may go
        if (x > 2 || y > Math.max(empty + 2, line * 0.4)) { if (b.width <= 2 || b.height <= 2) break;
          out.push(fact(e, { by: where(p), x: Math.max(0, Math.round(x)), y: Math.max(0, Math.round(y)), dots: !!dots, full: !!(e.title || e.getAttribute('aria-label') || p.title), text: text(e).slice(0, 80) })); break; }
      }
    }
    return out;
  };

  /* Marks of letters (Ẩ, Ệ, ự) that stick out of a box which cuts. The ink of the text is measured with the font in use. */
  M.marks = () => {
    const c = document.createElement('canvas').getContext('2d'), out = [];
    for (const e of textParts()) {
      const s = style(e), t = text(e); if (!t || e.children.length) continue;
      c.font = [s.fontStyle, s.fontWeight, s.fontSize, s.fontFamily].join(' ');
      const m = c.measureText(t), size = parseFloat(s.fontSize), line = parseFloat(s.lineHeight) || m.fontBoundingBoxAscent + m.fontBoundingBoxDescent;
      const half = (line - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2, up = m.actualBoundingBoxAscent - m.fontBoundingBoxAscent - half, low = m.actualBoundingBoxDescent - m.fontBoundingBoxDescent - half;
      if (Math.max(up, low) <= 0.75) continue;
      const cut = [e, ...parents(e)].find(p => p !== document.body && clips(p, 'Y')); if (!cut) continue;
      const cb = cut.getBoundingClientRect(), r = document.createRange(); r.selectNodeContents(e); const rects = [...r.getClientRects()]; if (!rects.length) continue;
      const inkTop = Math.min(...rects.map(q => (q.top + q.bottom) / 2)) - line / 2 - Math.max(up, 0), inkLow = Math.max(...rects.map(q => (q.top + q.bottom) / 2)) + line / 2 + Math.max(low, 0);
      const lost = Math.max(up > 0.75 ? cb.top - inkTop : 0, low > 0.75 ? inkLow - cb.bottom : 0);
      if (lost > 0.75) out.push(fact(e, { by: where(cut), lost: Math.round(lost * 10) / 10, size, line: Math.round(line * 10) / 10, text: t.slice(0, 60) }));
    }
    return out;
  };

  M.controls = () => {
    const list = all(CONTROL).filter(e => inPlay(e)), out = [];
    for (const e of list) {
      const s = style(e), b = box(e), label = e.labels && e.labels[0];
      const off = shown(e) && offPage(e), drawn = shown(e) && !readerOnly(e) && !off;
      // a hidden checkbox whose label is drawn is pressed through its label
      const stand = !drawn && label && shown(label) ? label : null;
      const f = fact(e, { drawn, off, stand: !!stand, disabled: disabled(e), name: name(e), tag: e.tagName, type: e.type || '', role: e.getAttribute('role') || '', tab: e.tabIndex, placeholder: e.getAttribute('placeholder') || '',
        look: { height: Math.round(b.h), radius: s.borderTopLeftRadius, size: s.fontSize, weight: s.fontWeight, fill: s.backgroundColor, ink: s.color, side: s.paddingLeft } });
      const t = stand || e, tb = box(t); f.box = round(tb);
      if ((drawn || stand) && !f.disabled) {
        const L = tb.x, T = tb.y, fixed = [t, ...parents(t)].some(p => style(p).position === 'fixed');
        const frame = [...parents(t)].find(p => scrolls(p, 'Y') || scrolls(p, 'X') || clips(p, 'Y') || clips(p, 'X'));
        const seenBy = frame && frame !== document.body && frame !== document.documentElement ? box(frame) : null;
        const canScroll = frame && (scrolls(frame, 'Y') || scrolls(frame, 'X'));
        const outOf = (r) => L + tb.w <= r.x + 1 || L >= r.x + r.w - 1 || T + tb.h <= r.y + 1 || T >= r.y + r.h - 1;
        f.lost = !!(seenBy && !canScroll && outOf(seenBy)) || !!(fixed && outOf({ x: 0, y: 0, w: innerWidth, h: innerHeight }));
        f.partly = !f.lost && !!(seenBy && !canScroll && (T + tb.h - (seenBy.y + seenBy.h) > tb.h / 2));
        if (!f.lost) {
          const was = [scrollX, scrollY], holds = [...parents(t)].map(p => [p, p.scrollLeft, p.scrollTop]);
          t.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' });
          for (const [p, l, u] of holds) if (p !== document.scrollingElement && p !== document.body && !scrolls(p, 'X') && !scrolls(p, 'Y')) { p.scrollLeft = l; p.scrollTop = u; }   // a person cannot scroll these
          const n = box(t), pts = [[.5, .5], [.2, .5], [.8, .5], [.5, .25], [.5, .75]].map(([i, j]) => [n.x + n.w * i, n.y + n.h * j]).filter(([x, y]) => x >= 0 && y >= 0 && x < innerWidth && y < innerHeight);
          const top = pts.map(([x, y]) => document.elementFromPoint(x, y));
          const mine = h => h && (h === t || t.contains(h) || label && (label === h || label.contains(h)) || h.closest('label') && h.closest('label').control === e || h.shadowRoot);
          const hits = top.map(h => mine(h)), cover = top.find((h, i) => !hits[i]);
          f.reached = pts.length ? hits.filter(Boolean).length / pts.length : 1; f.middle = pts.length ? !!hits[0] : true;
          if (cover) f.cover = { where: where(cover), control: !!cover.closest(CONTROL) && inPlay(cover) };
          for (const [p, l, u] of holds) if (p !== document.scrollingElement) { p.scrollLeft = l; p.scrollTop = u; } scrollTo(was[0], was[1]);
        }
        // the pressable area: the control together with its label
        const parts = [tb]; if (label && shown(label) && !stand && /^(checkbox|radio)$/.test(e.type)) parts.push(box(label));
        const u = parts.reduce((a, r) => ({ x: Math.min(a.x, r.x), y: Math.min(a.y, r.y), r: Math.max(a.r, r.x + r.w), b: Math.max(a.b, r.y + r.h) }), { x: 1e9, y: 1e9, r: -1e9, b: -1e9 });
        f.area = { x: u.x, y: u.y, w: u.r - u.x, h: u.b - u.y };
        f.inline = s.display === 'inline' && e.tagName === 'A' && !!e.parentElement && text(e.parentElement).length > text(e).length + 10;
        f.composite = (e.closest('[role=tablist],[role=listbox],[role=menu],[role=menubar],[role=radiogroup],[role=grid],[role=tree],[role=toolbar]') || null) && true;
      }
      out.push(f);
    }
    return out;
  };

  M.contrast = root => {
    const out = [];
    for (const e of textParts()) {
      if (!inPlay(e) || root && !root.contains(e)) continue;
      const s = style(e), size = parseFloat(s.fontSize), weight = +s.fontWeight || 400, big = size >= 24 || size >= 18.66 && weight >= 700;
      const off = !!e.closest('[aria-hidden=true]') || [e, ...parents(e)].some(p => disabled(p) && p.matches(CONTROL)) || !!(e.closest('label') && e.closest('label').control && disabled(e.closest('label').control));
      const f = fact(e, { size, weight, need: big ? 3 : 4.5, exempt: off, text: text(e).slice(0, 60) });
      const o = opacity(e), back = behind(e);
      if (back.why || s.backgroundClip === 'text' || s.webkitTextFillColor !== s.color && s.webkitTextFillColor) { f.why = back.why || 'the letters are filled in a special way'; out.push(f); continue; }
      if (o < 0.999) { const outer = [e, ...parents(e)].filter(p => +style(p).opacity < 0.999); if (outer.length > 1) { f.why = 'several transparent layers lie on each other'; out.push(f); continue; }
        const under = behind(outer[0], false); if (under.why) { f.why = under.why; out.push(f); continue; }
        const ink = over(rgba(s.color), back.colour), k = +style(outer[0]).opacity; f.ink = hex(over([...ink.slice(0, 3), k], under.colour)); f.back = hex(over([...back.colour.slice(0, 3), k], under.colour)); }
      else { f.ink = hex(over(rgba(s.color), back.colour)); f.back = hex(back.colour); }
      const n = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
      f.ratio = Math.floor(ratio(n(f.ink), n(f.back)) * 100) / 100; f.state = e.closest(CONTROL) ? 'control' : 'text'; out.push(f);
    }
    return out;
  };

  M.edges = () => all('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]),select,textarea').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e)).map(e => {
    const s = style(e), out = behind(e, false), fill = behind(e), f = fact(e);
    if (out.why || fill.why) return Object.assign(f, { why: out.why || fill.why });
    const line = ['Top', 'Right', 'Bottom', 'Left'].filter(k => parseFloat(s['border' + k + 'Width']) >= 1 && s['border' + k + 'Style'] !== 'none').map(k => over(rgba(s['border' + k + 'Color']), out.colour));
    const own = Math.max(ratio(fill.colour, out.colour), ...line.map(c => ratio(c, out.colour)), s.boxShadow !== 'none' ? 99 : 0);
    // the visible box may be drawn by an element that closely surrounds this one field, for example with a currency beside it
    const around = [...parents(e)].slice(0, 2).filter(p => p !== document.body && p.querySelectorAll('input:not([type=hidden]),select,textarea').length === 1 && box(p).h - box(e).h <= 24 && box(p).w - box(e).w <= 160).map(p => {
      const q = style(p), o = behind(p, false), g = behind(p);
      if (o.why || g.why) return 0;
      const drawn = ['Top', 'Bottom'].filter(k => parseFloat(q['border' + k + 'Width']) >= 1 && q['border' + k + 'Style'] !== 'none').map(k => ratio(over(rgba(q['border' + k + 'Color']), o.colour), o.colour));
      return Math.max(ratio(g.colour, o.colour), q.boxShadow !== 'none' ? 99 : 0, ...drawn);
    });
    const best = Math.max(own, ...around);
    return Object.assign(f, { ratio: Math.floor(best * 100) / 100, back: hex(out.colour), edge: line[0] ? hex(line[0]) : 'none' });
  });

  M.lines = () => textParts().filter(e => { const s = style(e), h = box(e).h, l = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2; return h > l * 2.5 && text(e).length > 120; })
    .map(e => { const s = style(e); return fact(e, { rel: Math.round((parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2) / parseFloat(s.fontSize) * 100) / 100 }); });

  /* var(--x) without a value and without a second choice, where the rule applies to something on the page */
  M.variables = () => {
    const out = new Map();
    const visit = rules => { for (const r of rules) {
      if (r.cssRules && r.media && !matchMedia(r.media.mediaText).matches) continue;
      if (r.selectorText && r.style) { let first; try { first = document.querySelector(r.selectorText.replace(/::?(before|after|placeholder|marker|selection|backdrop|-[\w-]+)(\([^)]*\))?/g, '').replace(/:(hover|focus|focus-visible|active|focus-within|disabled|checked|enabled|visited)\b/g, '') || '*'); } catch (x) { continue; }
        for (const part of first ? r.style.cssText.split(';') : []) { const [p, ...v] = part.split(':'), m = /var\(\s*(--[\w-]+)\s*\)/g; let k; while (k = m.exec(v.join(':'))) if (!style(first).getPropertyValue(k[1]).trim() && !p.trim().startsWith('--')) out.set(k[1], fact(first, { variable: k[1], rule: r.selectorText.slice(0, 80), property: p.trim() })); } }
      if (r.cssRules) visit(r.cssRules); } };
    for (const sheet of document.styleSheets) { try { visit(sheet.cssRules); } catch (x) { /* a style sheet of another origin cannot be read */ } }
    return [...out.values()];
  };

  const MOVES = /transform|translate|rotate|scale|left|right|top|bottom|margin|offset|width|height|background-position/i;
  M.motion = () => document.getAnimations().filter(a => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity).map(a => ({ a, e: a.effect.target, keys: a.effect.getKeyframes().flatMap(k => Object.keys(k)) }))
    .filter(x => x.e && shown(x.e) && !ignored(x.e) && x.keys.some(k => MOVES.test(k))).map(x => fact(x.e, { animation: x.a.animationName || 'script', busy: !!x.e.closest('[role=progressbar],[aria-busy=true]') }));
  M.visibleText = () => textParts().map(e => ({ where: where(e), text: text(e).slice(0, 60) }));

  M.focused = () => { let e = document.activeElement; while (e && e.shadowRoot && e.shadowRoot.activeElement) e = e.shadowRoot.activeElement; if (!e || e === document.body || e === document.documentElement) return null;
    const b = box(e), drawn = shown(e) && !readerOnly(e) && !offPage(e), pts = [[.5, .5], [.1, .5], [.9, .5], [.5, .1], [.5, .9]].map(([i, j]) => [b.x + b.w * i, b.y + b.h * j]);
    const inside = pts.filter(([x, y]) => x >= 0 && y >= 0 && x < innerWidth && y < innerHeight), label = e.labels && e.labels[0];
    const seen = inside.filter(([x, y]) => { const h = document.elementFromPoint(x, y); return h && (h === e || e.contains(h) || h.contains(e) || label && label.contains(h)); });
    const m = modal(); return fact(e, { drawn, view: { x: b.x, y: b.y, w: b.w, h: b.h }, hidden: drawn && b.w > 0 && !seen.length, dialog: !!(m && m.contains(e)), disabled: disabled(e) }); };
  M.dialog = () => { const m = modal(); return m ? fact(m, {}) : null; };

  // ---- how the page is put together: facts for the eye, not verdicts
  M.pictures = () => all('img').filter(e => e.getAttribute('src') && !e.closest('[hidden]') && style(e).display !== 'none' && style(e).visibility !== 'hidden' && e.complete && !e.naturalWidth)
    .map(e => fact(e, { src: (e.getAttribute('src') || '').slice(0, 80), alt: e.alt || '' }));

  /* The first family that a text asks for, when this computer does not have it: with it and without it the letters are equally wide. Names that only exist on some systems are left out. */
  const SYSTEM = /^(-apple-system|blinkmacsystemfont|system-ui|ui-[\w-]+|segoe ui.*|sf .*|san francisco|helvetica.*|arial.*|roboto|times.*|georgia|courier.*|menlo|monaco|consolas|cantarell|oxygen|ubuntu|apple .*|noto .*|serif|sans-serif|monospace|cursive|fantasy|math|emoji|inherit)$/i;
  M.families = () => { const c = document.createElement('canvas').getContext('2d'), probe = 'mmmWWWiiilll 0123456789 &@', out = new Map(), wide = f => { c.font = '40px ' + f; return c.measureText(probe).width; };
    const plain = { serif: wide('serif'), 'sans-serif': wide('sans-serif'), monospace: wide('monospace') };
    for (const e of textParts()) { const first = style(e).fontFamily.split(',')[0].trim().replace(/^["']|["']$/g, ''); if (!first || SYSTEM.test(first) || out.has(first)) continue;
      out.set(first, Object.keys(plain).every(g => Math.abs(wide('"' + first.replace(/"/g, '') + '",' + g) - plain[g]) < 0.01) ? fact(e, { family: first }) : null); }
    return [...out.values()].filter(Boolean); };

  /* Blocks above each other in one parent whose left edges are 1 to 3 pixels apart: too little to be meant. */
  M.nearly = () => { const out = [];
    for (const p of new Set(textParts().flatMap(e => [e.parentElement, e.parentElement && e.parentElement.parentElement]))) { if (!p || /^(TABLE|THEAD|TBODY|TR|SVG)$/i.test(p.tagName) || p.closest('svg')) continue;
      const kids = [...p.children].filter(e => shown(e) && !readerOnly(e) && !ignored(e) && text(e) && !/absolute|fixed/.test(style(e).position) && !/^inline/.test(style(e).display) && style(e).transform === 'none' && !/center|right|end/.test(style(e).textAlign));
      for (let i = 1; i < kids.length; i++) { const a = box(kids[i - 1]), b = box(kids[i]), d = Math.abs(a.x - b.x);
        const own = e => { const s = style(e); return parseFloat(s.borderLeftWidth) || (s.backgroundColor !== 'rgba(0, 0, 0, 0)' ? 1 : 0); };
        if (b.y >= a.y + a.h - 1 && d >= 0.9 && d <= 3.1 && !own(kids[i]) && !own(kids[i - 1]) && !/^(H1|H2)$/.test(kids[i].tagName + '') && !/^(H1|H2)$/.test(kids[i - 1].tagName)) out.push(fact(kids[i], { off: Math.round(d * 10) / 10, to: where(kids[i - 1]) })); } }
    return out.slice(0, 20); };

  M.values = () => { const count = (list) => { const m = new Map(); for (const v of list) m.set(v, (m.get(v) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1]); }, parts = textParts(), boxes = all('body *').filter(e => shown(e) && !e.closest('svg'));
    return { sizes: count(parts.map(e => Math.round(parseFloat(style(e).fontSize) * 10) / 10)), families: count(parts.map(e => style(e).fontFamily.split(',')[0].replace(/["']/g, ''))), weights: count(parts.map(e => style(e).fontWeight)),
      corners: count(boxes.map(e => { const s = style(e), b = box(e), r = parseFloat(s.borderTopLeftRadius); return !r ? 0 : /%/.test(s.borderTopLeftRadius) ? r >= 50 ? 'round' : r + '%' : r >= Math.min(b.w, b.h) / 2 - 0.5 ? 'round' : Math.round(r * 10) / 10; }).filter(Boolean)),
      shadows: count(boxes.map(e => style(e).boxShadow).filter(s => s !== 'none')), boxed: boxes.filter(e => { const s = style(e), b = box(e); return b.w > 60 && b.h > 40 && (parseFloat(s.borderTopWidth) > 0 && parseFloat(s.borderLeftWidth) > 0 || s.boxShadow !== 'none' || parseFloat(s.borderTopLeftRadius) > 0 && s.backgroundColor !== 'rgba(0, 0, 0, 0)') && !e.matches(CONTROL); }).map(e => [...parents(e)].length && fact(e)).length }; };

  // ---- composition and finish: places to look at, never a verdict
  const lines = e => { const r = document.createRange(), out = [], found = [], walk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) if (walk.currentNode.data.trim() && !walk.currentNode.parentElement.closest('svg')) { r.selectNodeContents(walk.currentNode); found.push(...r.getClientRects()); }
    for (const c of found) { if (c.width < 1 || c.height < 1) continue; const same = out.find(o => Math.abs((o.y + o.h / 2) - (c.top + c.height / 2)) < Math.max(o.h, c.height) * 0.6); if (same) { const x2 = Math.max(same.x + same.w, c.right); same.x = Math.min(same.x, c.left); same.w = x2 - same.x; } else out.push({ x: c.left, y: c.top, w: c.width, h: c.height }); }
    return out.sort((a, b) => a.y - b.y); };
  const seen = e => shown(e) && !readerOnly(e) && !offPage(e);
  const own_text = e => [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim());

  /* Short labels of a bar or a button that break: the row is too narrow for what stands in it. */
  M.squeezed = () => all('header a[href],nav a[href],[role=tablist] [role=tab],button,[role=button],header span,header p').filter(e => seen(e) && !e.closest('table') && (own_text(e) || e.matches('a,button,[role]'))).map(e => {
    const t = text(e); if (!t || t.length > 28 || t.split(' ').length > 4 || [...e.children].some(c => /block|flex|grid/.test(style(c).display) && text(c))) return null;
    const n = lines(e).length; return n > 1 ? fact(e, { text: t, n }) : null; }).filter(Boolean);

  /* A heading that stands nearer to what came before than to what it is the heading of. */
  M.adrift = () => all('h1,h2,h3,h4').filter(seen).map(h => { const near = (e, way) => { for (let x = e; x && x !== document.body; x = x.parentElement) { let s = x[way]; while (s && (!seen(s) || /absolute|fixed/.test(style(s).position))) s = s[way]; if (s) return s; const p = x.parentElement; if (!p) return null; const ps = style(p); if (parseFloat(ps.borderTopWidth) > 0 || ps.backgroundColor !== 'rgba(0, 0, 0, 0)' || ps.backgroundImage !== 'none') return null; } return null; };
    const prev = near(h, 'previousElementSibling'), next = near(h, 'nextElementSibling'); if (!prev || !next) return null;
    const b = box(h), p = box(prev), n = box(next), side = (a, c) => a.x < c.x + c.w - 1 && c.x < a.x + a.w - 1; if (!side(b, p) || !side(b, n)) return null;
    const ink = parseFloat(style(h).lineHeight) ? (parseFloat(style(h).lineHeight) - parseFloat(style(h).fontSize)) / 2 : 0; const above = b.y - (p.y + p.h) + ink, below = n.y - (b.y + b.h) + ink;
    return p.y + p.h <= b.y + 1 && n.y >= b.y + b.h - 1 && (text(prev).length > 24 || prev.children.length > 1) && above + 3 < below ? fact(h, { above: Math.round(above), below: Math.round(below) }) : null; }).filter(Boolean);

  /* A small picture beside one line of text whose middles do not meet. */
  M.middles = () => all('svg,img,[class*=icon]').filter(e => { const b = box(e); return seen(e) && !e.parentElement.closest('svg,[class*=icon]') && b.w >= 8 && b.w <= 40 && b.h >= 8 && b.h <= 40; }).map(e => {
    const p = e.closest('button,a,[role],li,label,p,div,span:not([class*=icon])'), i = box(e); if (!p || !/flex|inline/.test(style(p).display) && !p.matches('button,a') || style(p).flexDirection === 'column') return null;
    const l = lines(p).filter(r => r.h < 60 && (r.x >= i.x + i.w - 1 || r.x + r.w <= i.x + 1)); if (!text(p) || l.length !== 1) return null;
    const off = (i.y + i.h / 2) - (l[0].y + l[0].h / 2); return Math.abs(off) > 2.5 && Math.abs(off) < 20 && /center|normal/.test(style(p).alignItems) ? fact(e, { off: Math.round(off * 10) / 10, label: text(p).slice(0, 60) }) : null; }).filter(Boolean);

  /* A box close inside a rounded box whose corner is as round or rounder: the two curves drift apart. */
  M.nested = () => all('body *').filter(seen).map(e => { const p = e.parentElement; if (!p || p === document.body) return null; const s = style(e), q = style(p), b = box(e), o = box(p), r = parseFloat(s.borderTopLeftRadius) || 0, R = parseFloat(q.borderTopLeftRadius) || 0;
    const paints = x => x.backgroundColor !== 'rgba(0, 0, 0, 0)' || x.backgroundImage !== 'none' || parseFloat(x.borderTopWidth) > 0; if (!paints(s) && e.tagName !== 'IMG' || !paints(q) || R < 6 || r < 4 || r * 2 >= b.h - 1 || R * 2 >= o.h - 1 || /%/.test(s.borderTopLeftRadius)) return null;
    const x = b.x - o.x, y = b.y - o.y, d = Math.max(x, y); return x > 1 && y > 1 && d <= 14 && Math.abs(x - y) <= 6 && r > R - d + 2 ? fact(e, { inner: r, outer: R, gap: Math.round(d), fit: Math.max(0, Math.round(R - d)) }) : null; }).filter(Boolean);

  /* The last line of a title holds one short word. */
  M.lone = () => all('h1,h2').filter(seen).map(h => { const l = lines(h), words = text(h).split(' '); if (l.length < 2 || words.length < 4) return null; const most = Math.max(...l.map(x => x.w)), last = l[l.length - 1]; return last.w < most * 0.25 ? fact(h, { word: words[words.length - 1], n: l.length }) : null; }).filter(Boolean);

  /* Columns of numbers that are not set to be compared. */
  M.columns = () => { const out = []; for (const t of all('table').filter(seen)) { const rows = [...t.querySelectorAll('tbody tr')].filter(seen); if (rows.length < 3) continue;
      for (let c = 0; c < rows[0].cells.length; c++) { const cells = rows.map(r => r.cells[c]).filter(x => x && text(x)); const num = cells.filter(x => /^[^\p{L}\d]{0,3}[\d][\d\s.,'’%:]*\s?[^\d\s]{0,4}$/u.test(text(x)) && !/^\d{1,2}:\d{2}$/.test(text(x))); if (num.length < 3 || num.length < cells.length * 0.8 || new Set(num.map(x => text(x).length)).size < 2) continue;
        const s = style(num[0]), rtl = s.direction === 'rtl', right = /right|end/.test(s.textAlign) || rtl && /start|left/.test(s.textAlign); const cx = document.createElement('canvas').getContext('2d'); cx.font = s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily; const even = Math.abs(cx.measureText('1111').width - cx.measureText('8888').width) < 0.5 || /tabular/.test(s.fontVariantNumeric) || /tnum/.test(s.fontFeatureSettings);
        if (!right || !even) out.push(fact(num[0], { head: t.tHead && t.tHead.rows[0] && t.tHead.rows[0].cells[c] ? text(t.tHead.rows[0].cells[c]) : String(c + 1), right, even })); } } return out; };

  /* What the first view leads with: the largest texts and how far they stand above the rest. */
  M.leads = () => { const parts = all('body *').filter(e => own_text(e) && seen(e) && !e.closest('svg')).map(e => ({ e, b: box(e), size: parseFloat(style(e).fontSize), bold: +style(e).fontWeight >= 600 })).filter(x => x.b.y + x.b.h / 2 < innerHeight && x.b.y >= 0 && x.b.x < innerWidth && x.b.x + x.b.w > 0);
    if (parts.length < 8) return null; const top = Math.max(...parts.map(x => x.size)), big = parts.filter(x => x.size > top * 0.95), rest = parts.filter(x => x.size <= top * 0.95).map(x => x.size).sort((a, b) => b - a), next = rest[0] || 0;
    const counted = {}; for (const x of parts) counted[x.size] = (counted[x.size] || 0) + text(x.e).length; const body = +Object.entries(counted).sort((a, b) => b[1] - a[1])[0][0];
    return { top, same: big.length, next, body, first: big.slice(0, 4).map(x => text(x.e).slice(0, 40)), item: fact(big[0].e) }; };

  /* Controls for which no rule says what changes under a pointer. A script may still do it. */
  M.answers = () => { const rules = []; const visit = list => { for (const r of list) { if (r.selectorText && /:(hover|active)/.test(r.selectorText)) rules.push(r.selectorText.replace(/:(hover|active|focus-visible|focus|focus-within)(?![\w-])/g, '').replace(/::?(before|after)/g, '')); if (r.cssRules) visit(r.cssRules); } };
    let blind = false; for (const s of document.styleSheets) { try { visit(s.cssRules); } catch (x) { blind = true; } }
    const hit = e => rules.some(q => { try { return e.matches(q.trim() || '*') || !!e.querySelector(q); } catch (x) { return true; } });
    const some = all('button,[role=button],a[href]').filter(e => shown(e) && !readerOnly(e) && !offPage(e) && !disabled(e) && inPlay(e));
    return { blind, asked: some.length, items: some.filter(e => !hit(e)).map(e => fact(e)) }; };

  // ---- under a pointer. page_check.py moves a real one; this says where to and measures what is then there.
  /* What a rule with :hover asks to be pointed at, and all controls, since a script may answer too. Equal ones are asked once. */
  M.hoverable = () => { const found = new Set(), all_rules = (list, up) => { for (const r of list) {
      if (r.media && !matchMedia(r.media.mediaText).matches) continue;
      const own = r.selectorText ? up ? r.selectorText.replace(/&/g, ':is(' + up + ')') : r.selectorText : up;
      if (r.selectorText && own.includes(':hover')) for (const m of own.matchAll(/:hover/g)) { let q = own.slice(0, m.index), deep = 0, from = 0;      // the part before :hover, back to its comma
        for (let i = q.length - 1; i >= 0; i--) { if (q[i] === ')') deep++; if (q[i] === '(') { if (!deep) { from = i + 1; break; } deep--; } if (q[i] === ',' && !deep) { from = i + 1; break; } }
        q = q.slice(from).trim().replace(/:(focus-visible|focus-within|focus|active)(?![\w-])/g, ''); if (!q || /[>+~\s]$/.test(q)) q += '*';
        try { if (q !== '*') document.querySelectorAll(q).forEach(e => found.add(e)); } catch (x) { /* half of a selector that cannot stand alone */ } }
      if (r.cssRules) all_rules(r.cssRules, own); } };
    for (const s of document.styleSheets) { try { all_rules(s.cssRules, ''); } catch (x) { /* a style sheet of another origin cannot be read */ } }
    all(CONTROL).forEach(e => found.add(e));
    const kinds = new Map();
    for (const e of found) { if (e === document.body || e === document.documentElement || ignored(e) || !shown(e) || readerOnly(e) || offPage(e) || disabled(e) || !inPlay(e) || !text(e)) continue;
      const s = style(e), key = [e.classList.length ? kin(e) : shape(e), s.color, s.backgroundColor, s.fontSize].join('|'); if (!kinds.has(key)) kinds.set(key, e); }
    window.__hover = [...kinds.values()]; return window.__hover.length; };
  M.hoverAt = n => { const e = window.__hover[n]; if (!e.isConnected) return null; e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); const rects = [...e.getClientRects()].filter(r => r.width && r.height);
    for (const r of rects) for (const [i, j] of [[.5, .5], [.1, .5], [.9, .5], [.5, .15], [.5, .85]]) { const x = r.left + r.width * i, y = r.top + r.height * j, h = x >= 0 && y >= 0 && x < innerWidth && y < innerHeight && document.elementFromPoint(x, y); if (h && (h === e || e.contains(h))) return { x, y }; }
    return null; };
  M.hoverSeen = n => { const e = window.__hover[n]; for (const a of document.getAnimations()) try { if (a.effect && a.effect.getComputedTiming().endTime !== Infinity) a.finish(); } catch (x) { /* cannot be finished */ } return { on: e.matches(':hover'), parts: M.contrast(e) }; };

  // ---- structure and size of text
  /* Headings in the order of the page whose level goes down by more than one step. */
  M.levels = () => { const out = []; let last = 0, before = '';
    for (const e of all('h1,h2,h3,h4,h5,h6,[role=heading]')) { if (!shown(e) || e.closest('[aria-hidden=true]') || !inPlay(e) || !name(e)) continue; const role = e.getAttribute('role'); if (role && role !== 'heading') continue;
      const n = +e.getAttribute('aria-level') || (/^H[1-6]$/.test(e.tagName) ? +e.tagName[1] : 2); if (last && n > last + 1) out.push(fact(e, { level: n, last, before })); last = n; before = text(e).slice(0, 50); }
    return { asked: last > 0, items: out }; };

  /* Letters as they are drawn, small ones only. `runs`: a sentence and not a mark or a unit. */
  M.small = below => textParts().filter(e => inPlay(e) && !e.closest('svg,sup,sub,[aria-hidden=true],math') && !disabled(e)).map(e => { const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join(' ').replace(/\s+/g, ' ').trim(), whole = /^(P|LI|TD|DD|FIGCAPTION|LABEL)$/.test(e.tagName) ? text(e) : own;
    return { e, own, size: parseFloat(style(e).fontSize), runs: /\p{L}/u.test(own) && (whole.split(' ').length >= 6 || whole.length >= 40 || /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/.test(own) && whole.length >= 16) }; })
    .filter(x => x.size < below && x.own).map(x => fact(x.e, { size: Math.round(x.size * 10) / 10, runs: x.runs, text: x.own.slice(0, 60) }));

  // ---- patterns that make products look alike: what is there, never that it is wrong
  const clear = c => rgba(c)[3] < 0.05;
  const colourful = c => { const [r, g, b, a] = rgba(c), most = Math.max(r, g, b), least = Math.min(r, g, b); return a > 0.3 && most - least > 40 && (most - least) / most > 0.25; };
  const sides = ['Top', 'Right', 'Bottom', 'Left'], line = (s, k) => s['border' + k + 'Style'] === 'none' || clear(s['border' + k + 'Color']) ? 0 : parseFloat(s['border' + k + 'Width']);
  const outer_shadow = s => s.boxShadow !== 'none' && s.boxShadow.split(/,(?![^(]*\))/).some(x => !/inset/.test(x) && !clear((/(rgba?|color|oklch|oklab|lab|lch|hsla?)\([^)]*\)/.exec(x) || ['#000'])[0]));
  /* A box that is drawn: four lines, a shadow, or a ground of its own with round corners. Controls, tables, pictures and small marks are none. */
  const drawnBox = e => { const b = box(e); if (b.w < 100 || b.h < 40 || e === document.body || e.closest('svg') || e.matches(CONTROL + ',td,th,tr,table,thead,tbody,img,video,canvas,iframe,label,pre,code')) return false;
    const s = style(e), four = sides.every(k => line(s, k) > 0), round = parseFloat(s.borderTopLeftRadius) > 0; if (four || outer_shadow(s)) return true;
    if (!round || clear(s.backgroundColor)) return false; const below = behind(e, false), own = behind(e); return !below.why && !own.why && hex(below.colour) !== hex(own.colour); };

  M.gradientText = () => textParts().filter(e => { const s = style(e); const p = [e, ...parents(e)].find(x => /text/.test(style(x).webkitBackgroundClip || style(x).backgroundClip)); return p && /gradient/.test(style(p).backgroundImage) && (clear(s.color) || clear(s.webkitTextFillColor)); })
    .map(e => fact(e, { size: parseFloat(style(e).fontSize), text: text(e).slice(0, 60) }));

  /* A box with one thick coloured edge. A quotation, a message and the chosen one of a list are left alone. */
  M.stripes = () => all('body *').filter(e => { const b = box(e); return b.w >= 120 && b.h >= 40 && seen(e) && !e.closest('blockquote,q,nav,svg,table,[role=alert],[role=status],[role=note],[role=tablist],[role=navigation],[role=alertdialog]') && !e.matches('[aria-current]:not([aria-current=false]),[aria-selected=true],[aria-checked=true],hr,input,select,textarea,pre'); }).map(e => {
    const s = style(e), b = box(e), round = parseFloat(s.borderTopLeftRadius) > 0 || parseFloat(s.borderTopRightRadius) > 0, others = k => sides.filter(x => x !== k).map(x => line(s, x));
    const framed = k => round || outer_shadow(s) || others(k).every(w => w > 0) || !clear(s.backgroundColor) && hex(behind(e).colour || [0, 0, 0]) !== hex(behind(e, false).colour || [0, 0, 0]);
    let hit = null;
    for (const k of ['Left', 'Right']) { const w = line(s, k); if (w >= 3 && w <= 16 && colourful(s['border' + k + 'Color']) && Math.max(...others(k)) <= w / 2 && framed(k)) hit = { side: k.toLowerCase(), wide: w, ink: s['border' + k + 'Color'] }; }
    const inset = !hit && s.boxShadow.split(/,(?![^(]*\))/).find(x => /inset/.test(x)), px = inset && inset.replace(/\w+\([^)]*\)/g, '').match(/-?[\d.]+px/g), ink = inset && (/\w+\([^)]*\)/.exec(inset) || [''])[0];
    if (px && Math.abs(parseFloat(px[0])) >= 3 && Math.abs(parseFloat(px[0])) <= 16 && !parseFloat(px[1]) && !parseFloat(px[2]) && ink && colourful(ink)) hit = { side: parseFloat(px[0]) > 0 ? 'left' : 'right', wide: Math.abs(parseFloat(px[0])), ink };
    for (const pseudo of hit ? [] : ['::before', '::after']) { const q = getComputedStyle(e, pseudo), w = parseFloat(q.width), h = parseFloat(q.height); if (q.content !== 'none' && q.position === 'absolute' && w >= 3 && w <= 16 && h >= b.h * 0.75 && colourful(q.backgroundColor) && framed('Left')) hit = { side: parseFloat(q.left) <= 1 ? 'left' : 'right', wide: w, ink: q.backgroundColor }; }
    const bar = !hit && [...e.children].find(c => { const d = box(c); return d.w >= 3 && d.w <= 16 && d.h >= b.h * 0.9 && !text(c) && colourful(style(c).backgroundColor) && (Math.abs(d.x - b.x) <= 2 || Math.abs(d.x + d.w - b.x - b.w) <= 2); });
    if (bar && framed('Left')) hit = { side: box(bar).x - b.x <= 2 ? 'left' : 'right', wide: box(bar).w, ink: style(bar).backgroundColor };
    return hit && text(e) ? fact(e, { side: hit.side, wide: hit.wide, ink: hex(rgba(hit.ink)) }) : null; }).filter(Boolean);

  /* Boxes in boxes, three deep. The frame around the whole page and a dialog are not counted. */
  M.boxes = () => { const whole = text(document.body).length, frame = e => e.matches('main,dialog,[role=dialog],[role=alertdialog],[role=application]') || !!e.querySelector('main,[role=main]') || text(e).length >= whole * 0.9;
    const drawn = new Set(all('body *').filter(e => seen(e) && drawnBox(e) && text(e) && !frame(e))), depth = e => (drawn.has(e) ? 1 : 0) + [...parents(e)].filter(p => drawn.has(p)).length;
    const deep = [...drawn].filter(e => depth(e) === 3); const out = new Map();
    for (const e of deep) { const top = [...parents(e)].filter(p => drawn.has(p)).pop(); if (!out.has(top)) out.set(top, fact(top, { inner: where(e), n: 0 })); out.get(top).n++; }
    return [...out.values()]; };

  /* Three or more equal blocks beside or below each other, each with a small picture, then a heading, then text. */
  M.triplets = () => { const pic = e => { const b = box(e); if (b.w < 14 || b.w > 96 || b.h < 14 || b.h > 96 || Math.max(b.w, b.h) > Math.min(b.w, b.h) * 1.6) return false; const s = style(e), t = text(e);
        const photo = x => x.tagName === 'IMG' && !/\.svg|image\/svg/.test(x.src) || /url\((?!.*svg)/.test(style(x).backgroundImage); if (photo(e) || [...e.querySelectorAll('img')].some(photo)) return false;      // a person or a product, not a sign
        return /^(svg|IMG)$/i.test(e.tagName) || !!t && /^[^\p{L}\p{N}]{1,4}$/u.test(t) || !t && (!!e.querySelector('svg,img') || !clear(s.backgroundColor) || s.backgroundImage !== 'none') || /icon/i.test(e.getAttribute('class') || '') && t.length < 25 || /^\d{1,2}$/.test(t) && !clear(s.backgroundColor); };
    const build = c => { const b = box(c), own = [...c.querySelectorAll('*')].filter(e => seen(e) && !e.parentElement.closest('svg')); const p = own.find(pic); if (!p) return null; const pb = box(p);
      const words = own.filter(e => own_text(e) && !p.contains(e) && !e.contains(p) && text(e).length > 1), h = words[0]; if (!h || words.length < 2) return null; const hb = box(h), hs = style(h), rest = words.slice(1).filter(e => !h.contains(e)), n = rest[0]; if (!n) return null;
      const strong = /^H[1-6]$/.test(h.tagName) || +hs.fontWeight >= 600 || parseFloat(hs.fontSize) >= parseFloat(style(n).fontSize) * 1.15;
      return pb.y + pb.h <= hb.y + 2 && hb.y + hb.h <= box(n).y + 4 && strong && text(n).length >= 15 && pb.w < b.w * 0.6 ? { w: b.w, pic: pb.w } : null; };
    const out = [];
    for (const p of new Set(all('body *').filter(e => e.parentElement && e.parentElement.children.length >= 3).map(e => e.parentElement))) { if (p.closest('svg,table,nav,[role=listbox],[role=radiogroup],[role=tablist]')) continue;
      const kids = [...p.children].filter(e => seen(e) && !e.matches('button,label,[role=button],[role=radio],[role=option]')); let run = []; const take = () => { if (run.length >= 3) out.push(fact(p, { n: run.length, first: run.slice(0, 3).map(x => where(x.e)) })); run = []; };
      for (const e of kids) { const b = build(e), l = run[run.length - 1]; if (!b) { take(); continue; } if (l && (kin(l.e) !== kin(e) || Math.abs(l.w - b.w) > 4 || Math.abs(l.pic - b.pic) > 4)) take(); run.push({ e, ...b }); } take(); }
    return out; };

  // ---- type, colour and room: what a craftsman would measure. Limits come in as arguments; they stand in checks.json.
  const lab = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }, [r, g, b] = c.map(f);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s]; };      // OKLab, B. Ottosson 2020
  const lch = c => { const [L, a, b] = lab(c.slice(0, 3)); return { L, C: Math.hypot(a, b), h: (Math.atan2(b, a) * 180 / Math.PI + 360) % 360 }; };
  const apart = (a, b) => Math.hypot(...lab(a).map((v, i) => v - lab(b)[i]));
  const wideScript = t => (t.match(/[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/g) || []).length > t.length * 0.3;
  const capitals = t => t === t.toUpperCase() && t !== t.toLowerCase();
  const spaced = s => (parseFloat(s.letterSpacing) || 0) / parseFloat(s.fontSize);
  const leading = s => (parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2) / parseFloat(s.fontSize);
  const inkOf = e => behind(e).colour ? over(rgba(style(e).color), behind(e).colour) : rgba(style(e).color);
  /* Blocks that hold text themselves and no other block: a paragraph with its links and bold words is one. */
  const blocks = () => blocks.kept || (blocks.kept = all('body *').filter(e => own_text(e) && seen(e) && inPlay(e) && !/^inline|contents/.test(style(e).display) && !e.closest('svg,pre,code,kbd,samp,textarea,select,[aria-hidden=true]') && ![...e.children].some(c => !/^inline|none|contents/.test(style(c).display) && text(c))));
  const isTitle = e => e.matches('h1,h2,h3,h4,h5,h6,[role=heading]');
  /* How many letters stand in the widest line. */
  const measureOf = e => { const l = lines(e), t = text(e), sum = l.reduce((n, r) => n + r.w, 0); return { n: l.length, letters: sum ? Math.round(Math.max(...l.map(r => r.w)) / (sum / t.length)) : 0, t }; };

  /* What there is to look at, so that a check without a subject is not called passed. */
  M.subjects = () => ({ text: blocks().length > 0, heads: all('h1,h2,h3,h4,h5,h6').some(seen), fields: all('input[placeholder],textarea[placeholder]').some(shown), links: all('p a[href],li a[href],dd a[href],td a[href]').some(seen), buttons: all('button,a[href],[role=button],input[type=submit]').some(shown), boxes: all('body *').some(e => seen(e)) });

  M.longLines = ([latin, wide]) => blocks().filter(e => !isTitle(e) && !e.matches('td,th')).map(e => { const m = measureOf(e), most = wideScript(m.t) ? wide : latin; return m.n > 1 && m.letters > most ? fact(e, { letters: m.letters, n: m.n, most }) : null; }).filter(Boolean);

  /* Two sizes of one family so near that the step cannot be seen. */
  M.steps = least => { const by = new Map(); for (const e of blocks()) { const s = style(e), f = s.fontFamily.split(',')[0], n = Math.round(parseFloat(s.fontSize) * 10) / 10; if (!by.has(f)) by.set(f, new Map()); const m = by.get(f); if (!m.has(n)) m.set(n, []); m.get(n).push(e); }
    const out = []; for (const m of by.values()) { const v = [...m.keys()].sort((a, b) => a - b); for (let i = 1; i < v.length; i++) if (v[i] / v[i - 1] < least) out.push(fact(m.get(v[i])[0], { small: v[i - 1], large: v[i], a: m.get(v[i - 1]).length, b: m.get(v[i]).length })); } return out; };

  /* Headings that are smaller than one of a lower rank, or look like the text they stand over. */
  M.ranks = () => { const h = all('h1,h2,h3,h4,h5,h6').filter(e => seen(e) && inPlay(e) && text(e)).map(e => ({ e, n: +e.tagName[1], size: parseFloat(style(e).fontSize) })), out = [];
    const group = e => e.closest('article,aside,nav,footer,section,dialog') || document.body;
    for (const x of h) { const low = h.find(y => y.n > x.n && y.size > x.size + 0.5 && (group(x.e) === group(y.e) || group(x.e).contains(y.e))); if (low) out.push(fact(x.e, { kind: 'order', n: x.n, size: x.size, other: low.n, bigger: low.size }));
      else { const p = x.e.nextElementSibling; if (p && p.matches('p,ul,ol') && seen(p)) { const a = style(x.e), t = p.matches('p') ? p : p.querySelector('li') || p, b = style(t); if (parseFloat(a.fontSize) <= parseFloat(b.fontSize) && +a.fontWeight <= +b.fontWeight && a.color === b.color && a.fontFamily === b.fontFamily && a.textTransform === b.textTransform && a.fontStyle === b.fontStyle) out.push(fact(x.e, { kind: 'plain', n: x.n, size: x.size })); } } }
    return out; };

  M.shouting = most => blocks().filter(e => { const t = text(e); return t.length > most && t.split(' ').length > 5 && capitals(t); }).map(e => fact(e, { n: text(e).length, text: text(e).slice(0, 60) }));

  M.spacing = ([loose, tight, title]) => blocks().map(e => { const s = style(e), t = text(e), v = spaced(s), size = parseFloat(s.fontSize), f = why => fact(e, { em: Math.round(v * 1000) / 1000, why, text: t.slice(0, 60) }); if (!v) return null;
    if (/[\u0600-\u06ff\u0750-\u077f]/.test(t)) return f('joined'); if (capitals(t) && v > 0) return null; if (size >= 24) return v < -title - 0.0005 ? f('title') : null;
    return t.length < 40 ? null : v > loose + 0.0005 ? f('loose') : v < -tight - 0.0005 ? f('tight') : null; }).filter(Boolean);

  M.justified = few => blocks().filter(e => style(e).textAlign === 'justify' && style(e).hyphens !== 'auto' && !wideScript(text(e))).map(e => { const m = measureOf(e); return m.n > 2 && m.letters < few ? fact(e, { letters: m.letters }) : null; }).filter(Boolean);

  /* Titles of several lines. Stacked marks (Ẩ, Ễ) need more room than plain letters. */
  M.titles = ([low, marks, high]) => blocks().filter(e => parseFloat(style(e).fontSize) >= 28 && lines(e).length > 1).map(e => { const v = leading(style(e)), least = /[ẤẦẨẪẬẮẰẲẴẶẾỀỂỄỆỐỒỔỖỘ]/.test(text(e)) ? marks : low; return v < least - 0.005 || v > high + 0.005 ? fact(e, { rel: Math.round(v * 100) / 100, least, high }) : null; }).filter(Boolean);

  M.centred = most => blocks().filter(e => /center/.test(style(e).textAlign) && !isTitle(e) && !e.matches('td,th,button,a')).map(e => { const n = lines(e).length; return n > most ? fact(e, { n }) : null; }).filter(Boolean);

  M.fieldText = least => all('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color]):not([type=file]):not([type=submit]):not([type=button]):not([type=reset]):not([type=image]),select,textarea').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && parseFloat(style(e).fontSize) < least - 0.05).map(e => fact(e, { size: Math.round(parseFloat(style(e).fontSize) * 10) / 10 }));

  /* A link inside a sentence that only its colour tells apart. */
  M.quietLinks = least => all('p a[href],li a[href],dd a[href],td a[href]').filter(e => seen(e) && inPlay(e) && text(e)).map(e => { const p = e.closest('p,li,dd,td'), rest = [...p.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('').trim(); if (rest.length < 20 || style(e).display !== 'inline') return null;
    const s = style(e), q = style(e.parentElement), bare = x => x.textDecorationLine === 'none' || clear(x.textDecorationColor);
    if (![e, ...e.querySelectorAll('*')].every(x => bare(style(x))) || parseFloat(s.borderBottomWidth) > 0 || s.backgroundImage !== 'none' || !clear(s.backgroundColor) || s.fontWeight !== q.fontWeight || s.fontStyle !== q.fontStyle || e.querySelector('svg,img') || ['::before', '::after'].some(k => !/^(none|normal)$/.test(getComputedStyle(e, k).content))) return null;
    const back = behind(e); if (back.why) return null; const a = over(rgba(s.color), back.colour), b = over(rgba(q.color), back.colour), r = Math.floor(ratio(a, b) * 100) / 100; return r < least ? fact(e, { ratio: r, ink: hex(a), beside: hex(b) }) : null; }).filter(Boolean);

  M.hints = least => all('input[placeholder],textarea[placeholder]').filter(e => shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e) && !e.value && e.placeholder.trim()).map(e => { const s = getComputedStyle(e, '::placeholder'), back = behind(e), f = fact(e, { hint: e.placeholder.slice(0, 60) }); if (back.why) return Object.assign(f, { why: back.why });
    const c = rgba(s.color); if (c[3] * +s.opacity < 0.05) return null;      // kept invisible while a floating label stands there
    const ink = over([c[0], c[1], c[2], c[3] * +s.opacity], back.colour); f.ratio = Math.floor(ratio(ink, back.colour) * 100) / 100; f.ink = hex(ink); f.back = hex(back.colour); return f.ratio < least ? f : null; }).filter(Boolean);

  // ---- colours in use, by the job they do
  const used = () => { if (used.kept) return used.kept; const out = []; const put = (e, job, c) => { const v = rgba(c); if (v[3] > 0.02) out.push({ e, job, v, hex: hex(v) }); };
    for (const e of textParts()) put(e, 'text', style(e).color);
    for (const e of all('body,body *')) { if (e.closest('svg') || e !== document.body && !seen(e)) continue; const s = style(e); put(e, 'ground', s.backgroundColor); for (const k of sides) if (line(s, k) > 0) { put(e, 'line', s['border' + k + 'Color']); break; } }
    return used.kept = out; };
  const same = (a, b) => a.every((v, i) => i > 2 || Math.abs(v - b[i]) <= 2);

  M.offPalette = list => { const known = list.map(rgba), m = new Map(); for (const u of used()) if (!known.some(k => same(k, u.v))) { const key = u.job + u.hex; if (!m.has(key)) { const near = known.map((k, i) => [apart(k, u.v), list[i]]).sort((a, b) => a[0] - b[0])[0]; m.set(key, { first: u, near: near[1], n: 0 }); } if (m.has(u.job + u.hex)) m.get(u.job + u.hex).n++; }
    return [...m.values()].map(x => fact(x.first.e, { ink: x.first.hex, job: x.first.job, near: x.near, n: x.n })); };
  M.offType = ({ sizes, fonts }) => { const m = new Map(), put = (e, what, v) => m.has(what + v) || m.set(what + v, fact(e, { what, value: v })); const names = (fonts || []).map(f => f.toLowerCase());
    for (const e of textParts()) { const s = style(e), n = parseFloat(s.fontSize), f = s.fontFamily.split(',')[0].replace(/["']/g, '').trim(); if (sizes && !sizes.some(x => Math.abs(x - n) < 0.3)) put(e, 'size', Math.round(n * 10) / 10 + ' pixels'); if (fonts && !names.includes(f.toLowerCase())) put(e, 'font', f); } return [...m.values()]; };
  M.offScale = ({ spacing, corners }) => { const m = new Map(), put = (e, what, v) => { const k = what + v; if (!m.has(k)) m.set(k, fact(e, { what, value: v, n: 0 })); m.get(k).n++; };
    for (const e of all('body *')) { if (e.closest('svg') || !seen(e)) continue; const s = style(e), b = box(e);
      if (spacing) for (const [k, what] of [['paddingTop', 'inner space'], ['paddingRight', 'inner space'], ['paddingBottom', 'inner space'], ['paddingLeft', 'inner space'], ['marginTop', 'outer space'], ['marginBottom', 'outer space'], ['rowGap', 'gap'], ['columnGap', 'gap']]) { const v = Math.round(parseFloat(s[k]) * 10) / 10; if (v > 1 && !(/inline/.test(s.display) && /margin(T|B)|padding(T|B)/.test(k)) && !spacing.some(x => Math.abs(x - v) < 0.6)) put(e, what, v); }
      const r = parseFloat(s.borderTopLeftRadius); if (corners && r && !/%/.test(s.borderTopLeftRadius) && r < Math.min(b.w, b.h) / 2 - 0.5 && !corners.some(x => Math.abs(x - r) < 0.6)) put(e, 'corner', Math.round(r * 10) / 10); }
    return [...m.values()]; };

  /* Two colours with the same job that nobody can tell apart. */
  M.twins = most => { const out = []; for (const job of ['text', 'ground', 'line']) { const m = new Map(); for (const u of used()) if (u.job === job && u.v[3] > 0.99) { if (!m.has(u.hex)) m.set(u.hex, { u, n: 0 }); m.get(u.hex).n++; } const v = [...m.values()].sort((a, b) => b.n - a.n);
      for (let i = 0; i < v.length; i++) for (let j = i + 1; j < v.length; j++) { const d = apart(v[i].u.v, v[j].u.v); if (d < most) out.push(fact(v[j].u.e, { job, a: v[i].u.hex, na: v[i].n, b: v[j].u.hex, nb: v[j].n })); } } return out; };
  /* Families of strong hues. Messages and pictures are not counted. */
  M.hues = () => { const v = used().filter(u => u.v[3] > 0.5 && !u.e.closest('[role=alert],[role=status],[role=img],figure,[data-status]')).map(u => ({ u, c: lch(u.v) })).filter(x => x.c.C > 0.09).sort((a, b) => a.c.h - b.c.h); if (!v.length) return { n: 0 }; const f = [[v[0]]];
    for (const x of v.slice(1)) { const g = f[f.length - 1]; x.c.h - g[g.length - 1].c.h > 20 ? f.push([x]) : g.push(x); } if (f.length > 1 && v[0].c.h + 360 - v[v.length - 1].c.h <= 20) f[0].push(...f.pop());
    return { n: f.length, first: f.map(g => g[0].u.hex), item: fact(f[f.length - 1][0].u.e) }; };
  M.greyOnColour = () => textParts().filter(inPlay).map(e => { const back = behind(e); if (back.why || disabled(e)) return null; const i = lch(inkOf(e)), g = lch(back.colour); return i.C < 0.022 && i.L > 0.4 && i.L < 0.86 && g.C > 0.06 ? fact(e, { ink: hex(inkOf(e)), back: hex(back.colour) }) : null; }).filter(Boolean);

  // ---- more patterns that make products look alike
  const stops = s => (s.match(/(rgba?|color|oklch|oklab|lab|lch|hsla?)\([^()]*\)/g) || []).map(rgba).filter(c => c[3] > 0.3);
  M.violet = () => all('body,body *').filter(e => (e === document.body || seen(e)) && !e.closest('svg') && /gradient/.test(style(e).backgroundImage) && !/text/.test(style(e).webkitBackgroundClip || '') && box(e).w * box(e).h >= 1500).map(e => { const c = stops(style(e).backgroundImage), h = c.map(lch).filter(x => x.C > 0.1); if (h.length < 2 || !h.every(x => x.h > 250 && x.h < 345) || Math.max(...h.map(x => x.h)) < 280 || Math.max(...h.map(x => x.h)) - Math.min(...h.map(x => x.h)) < 12) return null; return fact(e, { from: hex(c[0]), to: hex(c[c.length - 1]) }); }).filter(Boolean);
  M.glow = () => all('body *').filter(e => seen(e) && style(e).boxShadow !== 'none').map(e => { for (const x of style(e).boxShadow.split(/,(?![^(]*\))/)) { const ink = (/\w+\([^)]*\)/.exec(x) || [''])[0], [dx, dy, blur] = (x.replace(/\w+\([^)]*\)/g, '').match(/-?[\d.]+px/g) || []).map(parseFloat); if (/inset/.test(x) || !ink || !(blur >= 12) || Math.max(Math.abs(dx), Math.abs(dy)) > blur / 4) continue; const c = rgba(ink); if (c[3] >= 0.2 && lch(c).C > 0.08) return fact(e, { ink: hex(c), blur }); } return null; }).filter(Boolean);
  /* A small label in capitals or wide letters above one heading after the other. */
  M.kickers = () => { const hit = all('h1,h2,h3').filter(seen).map(h => { const p = h.previousElementSibling; if (!p || !seen(p) || p.matches('nav,ol,ul,time,a,button') || p.querySelector('a,button,time')) return null; const s = style(p.children.length === 1 && !own_text(p) ? p.children[0] : p), t = text(p), a = box(p), b = box(h); return t && t.length <= 32 && lines(p).length === 1 && a.y + a.h <= b.y + 2 && b.y - a.y - a.h < 32 && parseFloat(s.fontSize) <= Math.min(15, parseFloat(style(h).fontSize) * 0.75) && (capitals(t) || spaced(s) >= 0.04) ? p : null; }).filter(Boolean);
    return hit.length > 2 ? [fact(hit[0], { n: hit.length, first: hit.slice(0, 3).map(text) })] : []; };

  // ---- room
  /* Text that nearly touches the side of the box it stands in. */
  M.cramped = ([least, enough]) => { const out = []; for (const e of blocks()) { if (e.closest('table,[role=grid],[role=table]')) continue; const l = lines(e); if (!l.length) continue; const size = parseFloat(style(e).fontSize); let at = null, side = [0, 0];
      for (const p of [e, ...parents(e)]) { if (p === document.body) break; const s = style(p); if (scrolls(p, 'X')) break; const own = k => line(s, k) > 0; let ground = false; if (!clear(s.backgroundColor)) { const o = behind(p, false), i = behind(p); ground = !o.why && !i.why && hex(o.colour) !== hex(i.colour); }
        if (ground || own('Left') && own('Right')) { at = p; side = ['Left', 'Right'].map(k => line(s, k)); break; } }
      if (!at || box(at).w < 48 || /inline$/.test(style(at).display)) continue; const b = box(at), x = Math.min(...l.map(r => r.x)) - b.x - side[0], y = b.x + b.w - side[1] - Math.max(...l.map(r => r.x + r.w)), rtl = style(e).direction === 'rtl', room = lines(e).length > 1 || /center/.test(style(e).textAlign) ? Math.min(x, y) : rtl ? y : x;
      if (room >= -1 && room < Math.min(size * least, enough) - 0.5) out.push(fact(e, { room: Math.round(Math.max(room, 0) * 10) / 10, size, by: where(at) })); } return out; };
  M.windowEdge = ([small, large]) => { const w = document.documentElement.clientWidth, least = w <= 480 ? small : large; return blocks().filter(e => text(e).length >= 20 && ![...parents(e)].some(p => scrolls(p, 'X') || p.matches('table'))).map(e => { const l = lines(e); if (l.length < 2 && !isTitle(e)) return null; const x = Math.min(Math.min(...l.map(r => r.x)), /center/.test(style(e).textAlign) || l.length > 1 ? w - Math.max(...l.map(r => r.x + r.w)) : 1e9); return x >= -1 && x < least - 0.5 ? fact(e, { room: Math.max(0, Math.round(x)), least }) : null; }).filter(Boolean); };
  /* Headings with as much room below as above, all over the page: nothing shows where a part begins. */
  M.evenRoom = () => { const got = all('h2,h3,h4').filter(seen).map(h => { const p = h.previousElementSibling, n = h.nextElementSibling; if (!p || !n || !seen(p) || !seen(n)) return null; const a = box(p), b = box(h), c = box(n), above = b.y - a.y - a.h, below = c.y - b.y - b.h; return above >= 0 && below >= 0 && b.y >= a.y + a.h - 1 && c.y >= b.y + b.h - 1 && !p.matches('h1,h2,h3,h4') && text(p).length > 24 ? { h, above, below } : null; }).filter(Boolean);
    const even = got.filter(x => Math.abs(x.above - x.below) <= Math.max(2, x.below * 0.15)); return got.length > 2 && even.length >= got.length * 0.8 ? [fact(even[0].h, { n: even.length, of: got.length, room: Math.round(even[0].above) })] : []; };
  /* Two or more filled buttons of one look side by side: which one is meant? */
  M.rivals = () => { const loud = e => { const o = behind(e, false), i = behind(e); return !clear(style(e).backgroundColor) && !o.why && !i.why && ratio(o.colour, i.colour) >= 3; }, out = []; const by = new Map();
    for (const e of all('button,a[href],[role=button],input[type=submit]')) if (shown(e) && !readerOnly(e) && !disabled(e) && inPlay(e) && !e.closest('[role=tablist],[role=toolbar],[role=group],[role=radiogroup],[role=menu],[role=listbox],nav,li,td') && !e.matches('[aria-pressed],[aria-selected],[role=tab],[aria-expanded]') && (text(e).length > 1 || e.tagName === 'INPUT') && loud(e)) { const p = e.parentElement; if (!by.has(p)) by.set(p, []); by.get(p).push(e); }
    for (const [p, list] of by) { const first = list.filter(e => style(e).backgroundColor === style(list[0]).backgroundColor); if (first.length > 1 && first.length < 5 && new Set(first.map(name)).size > 1) out.push(fact(p, { n: first.length, names: first.map(e => name(e).slice(0, 30)) })); } return out; };
  /* Where the neighbours of what is pointed at stand, on the page. */
  M.around = n => { const e = window.__hover[n], out = {}; let x = e; for (let i = 0; x && x !== document.body && i < 3; i++, x = x.parentElement) for (const s of x.parentElement ? x.parentElement.children : []) if (s !== x && shown(s) && !/absolute|fixed/.test(style(s).position) && ![s, ...parents(s)].some(p => p.getAnimations().length)) { const b = box(s); out[where(s)] = [b.x + scrollX, b.y + scrollY]; } return out; };
  M.hovered = n => fact(window.__hover[n]);

  // ---- longer texts, for the stress test. The page is reloaded afterwards.
  const WIDE = { a: 'ä', e: 'ë', i: 'ï', o: 'ö', u: 'ü', A: 'Ä', E: 'Ë', I: 'Ï', O: 'Ö', U: 'Ü' };
  M.stretch = how => { const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), nodes = [];
    while (walk.nextNode()) { const p = walk.currentNode.parentElement; if (walk.currentNode.data.trim() && p && !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(p.tagName)) nodes.push(walk.currentNode); }
    for (const n of nodes) { const t = n.data; if (!/\p{L}/u.test(t)) continue;
      if (how === 'long') { const words = t.trim().split(/\s+/), extra = Math.max(1, Math.round(words.length * 0.4)); n.data = t.replace(t.trim(), t.trim().replace(/[aeiouAEIOU]/g, c => WIDE[c]) + ' ' + words.slice(0, extra).join(' ')); }
      if (how === 'vietnamese') n.data = t.replace(t.trim(), t.trim().split(/\s+/).map((w, i) => /\p{L}/u.test(w) ? ['Đặt', 'lại', 'cỡ', 'chữ', 'ngữ', 'Ẩm', 'thực', 'Nghiệp', 'vụ', 'được', 'chuyển'][i % 11] : w).join(' ') + (t.trim().length > 6 ? ' nữa' : '')); }
    if (how === 'rtl') document.documentElement.dir = 'rtl';
    if (how === 'large-text') { const sizes = new Map(); for (const e of document.querySelectorAll('body, body *')) sizes.set(e, parseFloat(style(e).fontSize)); for (const [e, s] of sizes) e.style.setProperty('font-size', s * 2 + 'px', 'important'); }
    return nodes.length; };

  window.__pageCheck = (what, arg) => M[what](arg);
})();

---

## File: `scripts/page_check.py`

```python
#!/usr/bin/env python3
"""Measure a page or prototype in a real browser and report what is wrong with it: layout, cut text, contrast, names, keyboard, targets, motion.

    python page_check.py prototype/index.html                             everyday check, desktop and mobile
    python page_check.py index.html --set quick --view mobile
    python page_check.py index.html --set comprehensive --config check.json --out report
    python page_check.py index.html --only BRC-11,BRC-13 --theme dark      single questions
    python page_check.py index.html --retest report/report.json            are the earlier findings gone?

  --set quick|standard|comprehensive   how much is checked (default: standard); the catalogue is checks.json
  --config FILE    states, themes, exceptions, thresholds and levels of the project; the format stands in references/checks.md
  --axe FILE       axe.min.js of axe-core 4; also found in node_modules of this folder. Without it its rules are "unverified"
  --view, --theme, --locale, --ready, --timeout, --out, --authorized, --allow-origin, --profiles-file   as in page_run.py, which does the opening

It reads and measures. It changes no file of the page. Results of a check: pass, fail, warning (look at it), inconclusive (cannot be measured here),
not applicable, skipped (left out on purpose), blocked (the page or state did not come up), unverified (something needed is missing).
Only "pass" is a pass. Exit code 0: no "fail" and every state came up. 1: a "fail" or "blocked". 2: the call is wrong. 3: no browser, nothing was measured.

What it cannot say: that a page is accessible, that it looks good, that people can use it. The list "by hand" in the report names what is left.
"""
import argparse
import base64
import collections
import hashlib
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile

import importlib.util

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("page_run", HERE / "page_run.py")
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
Wrong = pr.Wrong

FORMAT = "page-check/1"
SETS = ("quick", "standard", "comprehensive")
LEVELS = ("critical", "major", "minor", "note")
KEYS = {"set", "checks", "views", "themes", "locale", "states", "ready", "primary", "exceptions", "thresholds", "levels", "fixed_display", "stretch", "dialogs", "design", "about"}
DESIGN = ("colors", "sizes", "fonts", "spacing", "corners")
STRETCH = {"long": "longer texts, simulated", "vietnamese": "Vietnamese letters, simulated", "large-text": "text at 200 %", "rtl": "written from right to left, simulated"}
# rules of the engine that ask what a check here asks already
SAME = {"color-contrast": "BRC-11", "button-name": "BRC-18", "link-name": "BRC-18", "label": "BRC-19", "select-name": "BRC-19", "html-has-lang": "BRC-21", "target-size": "BRC-22"}
FIELD = ("INPUT", "SELECT", "TEXTAREA")
NO_FIELD = ("submit", "button", "reset", "image")


def catalogue():
    return json.loads((HERE / "checks.json").read_text(encoding="utf-8"))


def read_config(path, known):
    if not path:
        return {}
    try:
        c = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Wrong("the configuration cannot be read: %s" % e)
    if not isinstance(c, dict) or set(c) - KEYS:
        raise Wrong("unknown in the configuration: %s" % (", ".join(sorted(set(c) - KEYS)) if isinstance(c, dict) else "it is no object"))
    for x in c.get("exceptions", []):
        if x.get("check") not in known or not x.get("where") or not x.get("reason") or not x.get("by"):
            raise Wrong("an exception needs check, where, reason and by (who agreed to it)")
    for k, v in c.get("levels", {}).items():
        if k not in known or v not in LEVELS:
            raise Wrong("levels: %s = %s is not known" % (k, v))
    if set(c.get("checks", [])) - set(known):
        raise Wrong("checks: not known: %s" % ", ".join(sorted(set(c["checks"]) - set(known))))
    if set(c.get("stretch", [])) - set(STRETCH):
        raise Wrong("stretch: there are %s" % ", ".join(STRETCH))
    limits, given = catalogue()["limits"], c.get("thresholds", {})
    if set(given) - set(limits) - {k + "_source" for k in limits}:
        raise Wrong("thresholds: there are %s, each with its source (such as target_source)" % ", ".join(limits))
    if any(k in limits and (isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0) for k, v in given.items()):
        raise Wrong("thresholds: each is a number")
    d = c.get("design", {})
    if not isinstance(d, dict) or set(d) - set(DESIGN) - {"source"} or any(not isinstance(d[k], list) or not d[k] for k in DESIGN if k in d):
        raise Wrong("design: lists named %s, and source" % ", ".join(DESIGN))
    if any(not re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", str(x)) for x in d.get("colors", [])):
        raise Wrong("design: colors are written as #rrggbb")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for k in ("sizes", "spacing", "corners") for x in d.get(k, [])) or any(not isinstance(x, str) for x in d.get("fonts", [])):
        raise Wrong("design: sizes, spacing and corners are numbers in CSS pixels, fonts are names")
    names = set()
    for s in c.get("states", []):
        if not s.get("name") or s["name"] in names or not isinstance(s.get("steps", []), list):
            raise Wrong("each state needs a name of its own and a list of steps")
        names.add(s["name"])
        for n, step in enumerate(s.get("steps", []), 1):
            pr.check_step(step, "state %s, step %d" % (s["name"], n))
    for d in c.get("dialogs", []):
        pr.check_step({"do": "click", "target": d.get("open")}, "dialogs")
    return c


def find_axe(given):
    for p in [given] + [pathlib.Path(x) / "node_modules" / "axe-core" / "axe.min.js" for x in (".", os.environ.get("AXE_HOME", "."))]:
        if p and pathlib.Path(p).is_file():
            return pathlib.Path(p).read_text(encoding="utf-8")
    if given:
        raise Wrong("there is no file %s" % given)
    return ""


def limit(config, name):
    """The number a check compares with: that of the project, else that of the catalogue."""
    return config.get("thresholds", {}).get(name, LIMITS[name]["value"])


def source_of(config, name):
    said = config.get("thresholds", {}).get(name + "_source")
    return " (%s)" % said if said else ""


LIMITS = catalogue()["limits"]


class Book:
    """Results and findings of a run."""

    def __init__(self, checks, wanted, config):
        self.checks, self.wanted, self.config = checks, wanted, config
        self.results = collections.defaultdict(dict)                 # check → {context: status}
        self.found, self.notes = [], []

    def on(self, *ids):
        return any(i in self.wanted for i in ids)

    def set(self, check, context, status):
        order = ("fail", "blocked", "unverified", "inconclusive", "warning", "pass", "not applicable")
        if check in self.wanted:
            old = self.results[check].get(context)
            self.results[check][context] = status if old is None else min(old, status, key=order.index)

    def judge(self, check, context, items, asked=True, status=None):
        """Items are faults; none means passed. `asked` False: there was nothing to look at."""
        if check not in self.wanted:
            return
        kind = "warning" if self.checks[check]["kind"] == "observation" else "fail"
        left = []
        for i in items:
            word, excuse = i.pop("status", None) or status or kind, self.excused(check, i)
            if excuse:
                i["excuse"] = excuse
            else:
                left.append(word)
            self.found.append(dict(i, check=check, context=context, status="accepted" if excuse else word))
        self.set(check, context, "not applicable" if not asked else "pass")
        for word in left:
            self.set(check, context, word)

    def excused(self, check, item):
        return next((x for x in self.config.get("exceptions", []) if x["check"] == check and x["where"] in (item.get("where"), item.get("kin"), item.get("label"))), None)


def item(f, seen, expected, key=None, **more):
    keep = {k: f[k] for k in ("where", "kin", "shape", "label", "box", "pinned") if k in f}
    return dict(keep, seen=seen, expected=expected, key=key or "", **more)


# ---------------------------------------------------------------- what the measurements mean

def static_checks(book, tab, ctx, config, width, stretched=False, touch=False):
    ask = lambda what, arg=None: tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", [what, arg])
    J = book.judge
    rt = ask("runtime")
    J("BRC-21", ctx, [] if rt["lang"] else [{"where": "html", "kin": "html", "label": "", "seen": "no lang attribute", "expected": "the language of the texts"}])
    J("BRC-09", ctx, [{"where": "html", "kin": "font", "label": n, "key": n, "seen": "the font \"%s\" did not load; another one is shown" % n, "expected": "the font, or no request for it"} for n in rt["fonts"]])
    if book.on("BRC-01"):
        s = ask("sideways")
        J("BRC-01", ctx, [item(f, "%d pixels wider than the window of %d" % (f["over"], width), "nothing wider than the window", f["where"]) for f in s["items"]]
          or ([{"where": "html", "kin": "html", "label": "", "seen": "the page is %d pixels wider than the window" % s["extra"], "expected": "nothing wider than the window"}] if s["extra"] > 1 else []))
    if book.on("BRC-03", "BRC-08"):
        cut = ask("cut")
        J("BRC-03", ctx, [item(f, "\"%s\" is cut by %s" % (f["text"], " and ".join(["%d pixels at the side" % f["x"]] * (f["x"] > 0) + ["%d pixels in height" % f["y"]] * (f["y"] > 0))), "all of the text can be read") for f in cut if not f["dots"]])
        J("BRC-08", ctx, [item(f, "\"%s\" ends with dots; no full text was found on the element" % f["text"], "a way to the full text") for f in cut if f["dots"] and not f["full"]])
    if book.on("BRC-04"):
        J("BRC-04", ctx, [item(f, "%s pixels of the marks in \"%s\" are cut (letters %s, line %s pixels)" % (f["lost"], f["text"], f["size"], f["line"]), "the whole letters") for f in ask("marks")])
    if book.on("BRC-10"):
        long = ask("lines")
        J("BRC-10", ctx, [item(f, "line height %s of the letter size" % f["rel"], "room between the lines of a longer text") for f in long if f["rel"] < 1.3], bool(long))
    if book.on("BRC-11"):
        parts, bad = ask("contrast"), []
        for f in parts:
            if f["exempt"]:
                continue
            if "why" in f:
                bad.append(item(f, "cannot be measured: %s" % f["why"], "at least %s:1; check by eye at the lightest and darkest place" % f["need"], f["why"], status="inconclusive"))
            elif f["ratio"] < f["need"]:
                bad.append(item(f, "%s on %s: %.2f:1 (\"%s\", %g pixels)" % (f["ink"], f["back"], f["ratio"], f["text"], f["size"]), "at least %s:1" % f["need"], f["ink"] + f["back"], measured={k: f[k] for k in ("ink", "back", "ratio", "need", "size", "weight")}))
        J("BRC-11", ctx, bad, any(not f["exempt"] for f in parts))
    if book.on("BRC-12"):
        fields = ask("edges")
        J("BRC-12", ctx, [item(f, "cannot be measured: %s" % f["why"], "at least 3:1", status="inconclusive") if "why" in f else item(f, "best contrast of border or fill %.2f:1 (%s on %s)" % (f["ratio"], f["edge"], f["back"]), "at least 3:1", f["edge"] + f["back"])
                           for f in fields if "why" in f or f["ratio"] < 3], bool(fields))
    if book.on("BRC-23"):
        J("BRC-23", ctx, [item(f, "%s has no value (rule %s, %s)" % (f["variable"], f["rule"], f["property"]), "a value in this theme", f["variable"]) for f in ask("variables")])
    if book.on("BRC-29"):
        J("BRC-29", ctx, [item(f, "the picture %s is not shown%s" % (f["src"], "; its text is \"%s\"" % f["alt"] if f["alt"] else ""), "the picture, or something made for its place", f["src"]) for f in ask("pictures")])
    if book.on("BRC-30"):
        J("BRC-30", ctx, [item(f, "the font \"%s\" is not on this computer; the next one of the list is shown" % f["family"], "the chosen font comes with the page, or the replacement was looked at", f["family"]) for f in ask("families")])
    if book.on("BRC-31"):
        J("BRC-31", ctx, [item(f, "its left edge is %g pixels away from that of %s" % (f["off"], f["to"]), "the same edge, or a distance that is meant", f["to"]) for f in ask("nearly")])
    if book.on("BRC-32") and not stretched:
        v, many = ask("values"), []
        for what, key, most in (("sizes of letters", "sizes", 9), ("kinds of corners", "corners", 4), ("kinds of shadows", "shadows", 3), ("families of letters", "families", 3)):
            if len(v[key]) > most:
                many.append({"where": "html", "kin": "html " + key, "label": what, "key": key, "seen": "%d %s: %s" % (len(v[key]), what, ", ".join("%s (%d)" % tuple(x) for x in v[key][:12])), "expected": "a few, each with a job; more than %d is worth a look" % most})
        J("BRC-32", ctx, many)
        rt["values"] = v
    if book.on("BRC-34"):
        J("BRC-34", ctx, [item(f, "\"%s\" breaks into %d lines" % (f["text"], f["n"]), "one line, or fewer things in the row", f["text"]) for f in ask("squeezed")])
    if book.on("BRC-35"):
        J("BRC-35", ctx, [item(f, "%d pixels to what stands before, %d to its own content" % (f["above"], f["below"]), "nearer to its own content") for f in ask("adrift")])
    if book.on("BRC-36") and not stretched:
        J("BRC-36", ctx, [item(f, "the middle of the small picture lies %g pixels %s that of the text" % (abs(f["off"]), "below" if f["off"] > 0 else "above"), "the same middle; for a drawing with its weight to one side by eye") for f in ask("middles")])
    if book.on("BRC-37") and not stretched:
        J("BRC-37", ctx, [item(f, "corner %g inside of corner %g, %d pixels apart" % (f["inner"], f["outer"], f["gap"]), "about %d, the outer corner less the distance" % f["fit"]) for f in ask("nested")])
    if book.on("BRC-38") and not stretched:
        J("BRC-38", ctx, [item(f, "the last of %d lines holds only \"%s\"" % (f["n"], f["word"]), "lines of like length: text-wrap: balance, or a break by hand") for f in ask("lone")])
    if book.on("BRC-39"):
        J("BRC-39", ctx, [item(f, "column \"%s\": %s" % (f["head"], " and ".join(["the numbers do not stand at the right edge"] * (not f["right"]) + ["the figures differ in width"] * (not f["even"]))), "aligned at the right or the decimal, figures of one width", f["head"]) for f in ask("columns")])
    if book.on("BRC-40") and not stretched:
        f = ask("leads")
        flat = f and (f["same"] > 2 or f["next"] and f["top"] < f["next"] * 1.15 or f["top"] < f["body"] * 1.25)
        J("BRC-40", ctx, [item(f["item"], "largest letters %g pixels, %d texts share them (%s); next %g, running text %g" % (f["top"], f["same"], "; ".join(f["first"]), f["next"], f["body"]), "one thing leads, by size, weight, ground or room; if it does so in another way, all is well")] if flat else [], bool(f))
    if book.on("BRC-33"):
        a = ask("answers")
        J("BRC-33", ctx, [item(f, "no rule for :hover or :active applies to it", "something changes when it is pointed at or pressed; a script may do that") for f in a["items"]] if not a["blind"] else [], bool(a["asked"]) and not a["blind"])
    if book.on("BRC-42"):
        h = ask("levels")
        J("BRC-42", ctx, [item(f, "level %d comes after level %d (\"%s\")" % (f["level"], f["last"], f["before"]), "level %d; the size is set in the style" % (f["last"] + 1)) for f in h["items"]], h["asked"])
    if book.on("BRC-43") and not stretched:
        bad, least, source = [], limit(config, "text"), source_of(config, "text")
        for f in ask("small", least):
            if f["runs"]:
                bad.append(item(f, "\"%s\" is set in %g pixels" % (f["text"], f["size"]), "text to read in at least %g CSS pixels%s; 14 to 16 is usual" % (least, source), "%g" % f["size"], measured={"size": f["size"], "need": least}))
            elif f["size"] < least - 1:
                bad.append(item(f, "the short text \"%s\" is set in %g pixels" % (f["text"], f["size"]), "larger, or not needed to be read", "short %g" % f["size"], status="warning"))
        J("BRC-43", ctx, bad)
    if book.on("BRC-44"):
        J("BRC-44", ctx, [item(f, "the letters of \"%s\" are filled with a gradient" % f["text"], "one colour, unless the gradient says something here") for f in ask("gradientText")])
    if book.on("BRC-45"):
        J("BRC-45", ctx, [item(f, "a stripe of %g pixels at its %s edge (%s)" % (f["wide"], f["side"], f["ink"]), "a sign that says what it means, or no stripe", f["ink"]) for f in ask("stripes")])
    if book.on("BRC-46"):
        J("BRC-46", ctx, [item(f, "boxes three deep, for example %s" % f["inner"], "one box; inside it headings, room and lines") for f in ask("boxes")])
    if book.on("BRC-47"):
        J("BRC-47", ctx, [item(f, "%d equal blocks, each with a small picture above a heading and a text" % f["n"], "size and place by weight, or a plain list; if they are equal and the pictures help, all is well") for f in ask("triplets")])
    if not stretched:
        craft_checks(book, ask, ctx, config, width, touch)
    if book.on("BRC-02", "BRC-05", "BRC-06", "BRC-18", "BRC-19", "BRC-22", "BRC-26"):
        cs = ask("controls")
        live = [c for c in cs if (c["drawn"] or c["stand"]) and not c["disabled"]]
        J("BRC-02", ctx, [item(c, "it lies outside the area that can be seen or scrolled to" if c.get("lost") else "more than half of it is cut off, and the area does not scroll", "it can be reached") for c in live if c.get("lost") or c.get("partly")]
          + [item(c, "it moved out of the page", "it can be reached") for c in cs if stretched and c["off"] and not c["disabled"]], bool(live))
        J("BRC-06", ctx, [item(c, "%s lies on top of its middle" % c["cover"]["where"], "a press in the middle reaches it", c["cover"]["where"]) for c in live if not c.get("lost") and not c.get("partly") and not c.get("middle", True) and "cover" in c], bool(live))
        J("BRC-05", ctx, overlaps(live), len(live) > 1)
        real = [c for c in live if c["tag"] not in FIELD or c["type"] in NO_FIELD]
        fields = [c for c in cs if (c["drawn"] or c["stand"]) and c["tag"] in FIELD and c["type"] not in NO_FIELD]
        J("BRC-18", ctx, [item(c, "no text, no aria-label, no title", "a name that says what it does", c["where"]) for c in real if not c["name"]], bool(real))
        J("BRC-19", ctx, [item(c, "no label" + (", only the placeholder \"%s\"" % c["placeholder"] if c["placeholder"] else ""), "a label connected to the field", c["where"]) for c in fields if not c["name"]], bool(fields))
        least = limit(config, "target")
        J("BRC-22", ctx, small_targets(live, least, config.get("thresholds", {}).get("target_source")), bool(live))
        J("BRC-26", ctx, odd_ones(live), len(live) > 3)
    return rt


def craft_checks(book, ask, ctx, config, width, touch):
    """Type, colour and room. The numbers come from the catalogue or the project, never from here."""
    J, n, said = book.judge, lambda *names: [limit(config, x) for x in names], lambda x: source_of(config, x)
    if not book.on(*("BRC-%d" % i for i in range(48, 72))):
        return
    has = ask("subjects")
    if book.on("BRC-48"):
        J("BRC-48", ctx, [item(f, "about %d letters in the widest of %d lines" % (f["letters"], f["n"]), "at most %g%s; 45 to 75 is usual, and a table or code may be wider" % (f["most"], said("line"))) for f in ask("longLines", n("line", "line_wide"))], has["text"])
    if book.on("BRC-49"):
        J("BRC-49", ctx, [item(f, "%g pixels (%d texts) beside %g (%d), %.2f times" % (f["large"], f["b"], f["small"], f["a"], f["large"] / f["small"]), "one size, or a step of at least %g times%s; a dense screen may want finer ones" % (limit(config, "step"), said("step")), "%g %g" % (f["small"], f["large"])) for f in ask("steps", limit(config, "step"))], has["text"])
    if book.on("BRC-50"):
        J("BRC-50", ctx, [item(f, "level %d in %g pixels, level %d in %g" % (f["n"], f["size"], f["other"], f["bigger"]) if f["kind"] == "order" else "level %d looks like the text below it, %g pixels" % (f["n"], f["size"]), "a higher rank looks at least as strong, and a heading differs from its text") for f in ask("ranks")], has["heads"])
    if book.on("BRC-51"):
        J("BRC-51", ctx, [item(f, "%d letters in capitals: \"%s\"" % (f["n"], f["text"]), "sentence case for more than %g letters%s" % (limit(config, "capitals"), said("capitals"))) for f in ask("shouting", limit(config, "capitals"))], has["text"])
    if book.on("BRC-52"):
        why = {"joined": "none: the letters of this script are joined", "loose": "at most %g in running text" % limit(config, "loose"), "tight": "no less than -%g in running text" % limit(config, "tight"), "title": "no less than -%g in a title" % limit(config, "tight_title")}
        J("BRC-52", ctx, [item(f, "%g of the size between the letters of \"%s\"" % (f["em"], f["text"]), why[f["why"]], "%s %g" % (f["why"], f["em"])) for f in ask("spacing", n("loose", "tight", "tight_title"))], has["text"])
    if book.on("BRC-53"):
        J("BRC-53", ctx, [item(f, "set to both edges, without hyphens, about %d letters in a line" % f["letters"], "aligned at the start; to both edges from about %g letters on" % limit(config, "justified")) for f in ask("justified", limit(config, "justified"))], has["text"])
    if book.on("BRC-54"):
        J("BRC-54", ctx, [item(f, "line height %g of the size" % f["rel"], "between %g and %g for this text" % (f["least"], f["high"]), "%g" % f["rel"]) for f in ask("titles", n("title_low", "title_marks", "title_high"))], has["heads"])
    if book.on("BRC-55"):
        J("BRC-55", ctx, [item(f, "%d centred lines" % f["n"], "at most %g%s, or aligned at the start" % (limit(config, "centred"), said("centred"))) for f in ask("centred", limit(config, "centred"))], has["text"])
    if book.on("BRC-56"):
        J("BRC-56", ctx, [item(f, "text of %g pixels in a field" % f["size"], "at least %g on a phone%s" % (limit(config, "field_text"), said("field_text"))) for f in ask("fieldText", limit(config, "field_text"))] if touch else [], touch)
    if book.on("BRC-57"):
        J("BRC-57", ctx, [item(f, "%s beside %s, %.2f:1, and no underline or other sign" % (f["ink"], f["beside"], f["ratio"]), "an underline, or at least %g:1 between the two and a sign under pointer and focus" % limit(config, "link"), f["ink"] + f["beside"]) for f in ask("quietLinks", limit(config, "link"))], has["links"])
    if book.on("BRC-58"):
        J("BRC-58", ctx, [item(f, "the hint \"%s\" cannot be measured: %s" % (f["hint"], f["why"]), "at least %g:1" % limit(config, "hint"), f["why"], status="inconclusive") if "why" in f else item(f, "the hint \"%s\", %s on %s: %.2f:1" % (f["hint"], f["ink"], f["back"], f["ratio"]), "at least %g:1" % limit(config, "hint"), f["ink"] + f["back"]) for f in ask("hints", limit(config, "hint"))], has["fields"])
    own = config.get("design", {})
    ref = " (%s)" % own["source"] if own.get("source") else ""
    if book.on("BRC-59"):
        J("BRC-59", ctx, [item(f, "%s as %s, %d places" % (f["ink"], f["job"], f["n"]), "a colour of the project%s; the nearest is %s" % (ref, f["near"]), f["job"] + f["ink"]) for f in ask("offPalette", own["colors"])] if "colors" in own else [], "colors" in own)
    if book.on("BRC-60"):
        have = {k: own[k] for k in ("sizes", "fonts") if k in own}
        J("BRC-60", ctx, [item(f, "%s %s" % (f["what"], f["value"]), "one of the project%s: %s" % (ref, ", ".join(map(str, own["sizes" if f["what"] == "size" else "fonts"]))), f["what"] + f["value"]) for f in ask("offType", have)] if have else [], bool(have))
    if book.on("BRC-61"):
        have = {k: own[k] for k in ("spacing", "corners") if k in own}
        J("BRC-61", ctx, [item(f, "%s of %g pixels, %d places" % (f["what"], f["value"], f["n"]), "a step of the project%s: %s" % (ref, ", ".join("%g" % x for x in own["corners" if f["what"] == "corner" else "spacing"])), "%s %g" % (f["what"], f["value"])) for f in ask("offScale", have)] if have else [], bool(have))
    if book.on("BRC-62"):
        J("BRC-62", ctx, [item(f, "%s (%d places) and %s (%d), both as %s" % (f["a"], f["na"], f["b"], f["nb"], f["job"]), "one colour, or a difference that is seen", f["job"] + f["a"] + f["b"]) for f in ask("twins", limit(config, "twins"))], has["text"])
    if book.on("BRC-63"):
        f = ask("hues")
        J("BRC-63", ctx, [item(f["item"], "%d families of strong hues: %s" % (f["n"], ", ".join(f["first"])), "at most %g%s, unless each stands for something, as in a chart or a map" % (limit(config, "hues"), said("hues")), "hues")] if f["n"] > limit(config, "hues") else [], f["n"] > 0)
    if book.on("BRC-64"):
        J("BRC-64", ctx, [item(f, "grey %s on %s" % (f["ink"], f["back"]), "quiet text in the hue of its ground", f["ink"] + f["back"]) for f in ask("greyOnColour")], has["text"])
    if book.on("BRC-65"):
        J("BRC-65", ctx, [item(f, "a gradient from %s to %s" % (f["from"], f["to"]), "a ground with a reason in the subject or the brand", f["from"] + f["to"]) for f in ask("violet")], has["boxes"])
    if book.on("BRC-66"):
        J("BRC-66", ctx, [item(f, "a shadow of %g pixels in %s on all sides" % (f["blur"], f["ink"]), "no glow, unless something here gives light", f["ink"]) for f in ask("glow")], has["boxes"])
    if book.on("BRC-67"):
        J("BRC-67", ctx, [item(f, "%d headings, each with a small label above it: %s" % (f["n"], ", ".join("\"%s\"" % x for x in f["first"])), "a label only where it says something the heading does not") for f in ask("kickers")], has["heads"])
    if book.on("BRC-68"):
        J("BRC-68", ctx, [item(f, "%g pixels between letters of %g and the side of %s" % (f["room"], f["size"], f["by"]), "at least %g of the size%s; %g pixels are enough for any size" % (limit(config, "cramped"), said("cramped"), limit(config, "edge_large"))) for f in ask("cramped", [limit(config, "cramped"), limit(config, "edge_large")])], has["text"])
    if book.on("BRC-69"):
        J("BRC-69", ctx, [item(f, "%d pixels to the edge of the window" % f["room"], "at least %g" % f["least"]) for f in ask("windowEdge", n("edge_small", "edge_large"))], has["text"])
    if book.on("BRC-70"):
        J("BRC-70", ctx, [item(f, "%d of %d headings have the same room above and below, for example %d pixels" % (f["n"], f["of"], f["room"]), "clearly more above than below") for f in ask("evenRoom")], has["heads"])
    if book.on("BRC-71"):
        J("BRC-71", ctx, [item(f, "%d filled buttons of one look: %s" % (f["n"], ", ".join("\"%s\"" % x for x in f["names"])), "one that leads, if one is meant to") for f in ask("rivals")], has["buttons"])


def overlaps(live):
    out = []
    for n, a in enumerate(live):
        for b in live[n + 1:]:
            x, y, p, q = a.get("area"), b.get("area"), a["box"], b["box"]
            if not x or not y or a["where"] in b["where"] or b["where"] in a["where"] or a["pinned"] != b["pinned"] or a.get("lost") or b.get("lost"):
                continue
            w, h = min(p["x"] + p["w"], q["x"] + q["w"]) - max(p["x"], q["x"]), min(p["y"] + p["h"], q["y"] + q["h"]) - max(p["y"], q["y"])
            small = min(p["w"] * p["h"], q["w"] * q["h"])
            if w > 2 and h > 2 and 0.1 * small < w * h < 0.98 * small:           # one wholly inside the other is a pattern, such as a button in a field
                out.append(item(a, "it shares %d by %d pixels with \"%s\"" % (w, h, b["label"] or b["where"]), "each has its own place", " ".join(sorted((a["where"], b["where"])))))
    return out


def small_targets(live, least, source=None):
    """WCAG 2.5.8: below the size only with room around it: a circle of that size on its middle meets no other target and no other such circle."""
    t = [c for c in live if c.get("area") and not c.get("lost")]
    mid = lambda a: (a["x"] + a["w"] / 2, a["y"] + a["h"] / 2)
    little = lambda c: c["area"]["w"] < least - 0.5 or c["area"]["h"] < least - 0.5
    out = []
    for c in t:
        if not little(c) or c["inline"]:
            continue
        x, y = mid(c["area"])
        for o in t:
            if o is c or o["where"] == c["where"]:
                continue
            a = o["area"]
            if little(o):
                close = ((mid(a)[0] - x) ** 2 + (mid(a)[1] - y) ** 2) ** 0.5 < least - 0.5
            else:
                dx, dy = max(a["x"] - x, 0, x - a["x"] - a["w"]), max(a["y"] - y, 0, y - a["y"] - a["h"])
                close = (dx * dx + dy * dy) ** 0.5 < least / 2 - 0.5
            if close:
                out.append(item(c, "%d by %d pixels, and \"%s\" is close" % (round(c["area"]["w"]), round(c["area"]["h"]), o["label"] or o["where"]), "%g by %g CSS pixels or that much room%s" % (least, least, " (%s)" % source if source else "")))
                break
    return out


def odd_ones(live):
    """One of at least four controls of the same make whose look differs, while all the others agree."""
    kin = collections.defaultdict(list)
    for c in live:
        if c["drawn"] and "." in c["kin"]:
            kin[c["kin"]].append(c)
    out = []
    for group in kin.values():
        for prop, word in (("radius", "corner radius"), ("size", "letter size"), ("side", "inner space at the side")):
            n = collections.Counter(c["look"][prop] for c in group)
            if len(group) >= 4 and len(n) == 2 and min(n.values()) == 1:
                odd, usual = n.most_common()[1][0], n.most_common()[0][0]
                out.append(item(next(c for c in group if c["look"][prop] == odd), "%s %s; the other %d have %s" % (word, odd, len(group) - 1, usual), "a possible slip; it may be meant", prop))
    return out


def keyboard_checks(book, tab, ctx):
    ask, page = (lambda what: tab.page.evaluate("w => window.__pageCheck(w)", what)), tab.page
    ids = ("BRC-07", "BRC-13", "BRC-14", "BRC-15", "BRC-16")
    if not book.on(*ids):
        return
    cs = [c for c in ask("controls") if (c["drawn"] or c["stand"]) and not c["disabled"] and not c.get("lost")]
    page.evaluate("() => { if (document.activeElement) document.activeElement.blur(); getSelection().removeAllRanges(); scrollTo(0, 0); }")
    in_dialog, seen, order, unseen, hidden, blind = ask("dialog"), {}, [], [], [], []
    trap, left = None, 0
    for n in range(min(len(cs) * 2 + 12, 200)):
        page.keyboard.press("Tab")
        f = ask("focused")
        if f is None:
            left += bool(order)                                           # the browser may begin in the middle of the page: go on once, up to the first one again
            if left > 1:
                break
            continue
        if f["where"] in seen:
            if f["where"] != order[0] or in_dialog:                      # not once around the page, but back to a part of it
                trap = order[order.index(f["where"]):]
            break
        seen[f["where"]] = f
        order.append(f["where"])
        if not f["drawn"] and not any(c["where"] == f["where"] and c["stand"] for c in cs):
            unseen.append(f)
        elif f["hidden"]:
            hidden.append(f)
        elif book.on("BRC-13") and len(order) <= 60 and f["drawn"]:
            v, size = f["view"], page.viewport_size
            x, y = max(0, v["x"] - 8), max(0, v["y"] - 8)
            clip = {"x": x, "y": y, "width": min(size["width"], v["x"] + v["w"] + 8) - x, "height": min(size["height"], v["y"] + v["h"] + 8) - y}
            if clip["width"] > 1 and clip["height"] > 1:
                take = lambda: page.screenshot(clip=clip, animations="disabled", caret="hide")
                with_focus = take()
                page.evaluate("() => { window.__was = document.activeElement; window.__was.blur(); }")
                without = take()
                page.evaluate("() => window.__was.isConnected && window.__was.focus({preventScroll: true})")
                if with_focus == without:
                    blind.append(f)
    if trap and in_dialog and all(seen[w]["dialog"] for w in trap):
        trap = None                                                       # a modal dialog is meant to keep the focus
    if trap and len(trap) < len([c for c in cs if c["tab"] >= 0]):
        for _ in range(len(trap) + 2):
            page.keyboard.press("Shift+Tab")
        f = ask("focused")
        if f is None or f["where"] not in trap:
            trap = None
    else:
        trap = None
    book.judge("BRC-15", ctx, [item(seen[trap[0]], "Tab and Shift+Tab stay between: %s" % ", ".join("\"%s\"" % (seen[w]["label"] or w) for w in trap[:5]), "Tab leaves it")] if trap else [], bool(order))
    book.judge("BRC-07", ctx, [item(f, "it gets the focus and cannot be seen", "visible while it has the focus", f["where"]) for f in unseen], bool(order))
    book.judge("BRC-16", ctx, [item(f, "nothing of it can be seen while it has the focus", "at least a part is visible", f["where"]) for f in hidden], bool(order))
    book.judge("BRC-13", ctx, [item(f, "no pixel in and around it changes when it gets the focus", "a visible change") for f in blind], bool(order))
    if trap:
        book.set("BRC-14", ctx, "inconclusive")
        return
    names = {c["where"] for c in cs}
    radios = lambda c: c["type"] == "radio" or c["role"] == "radio"
    missed = [c for c in cs if c["where"] not in seen and not c.get("composite") and not (radios(c) and any(radios(o) and o["where"] in seen for o in cs))]
    book.judge("BRC-14", ctx, [item(c, "Tab never reaches it%s" % (" (tabindex is %d)" % c["tab"] if c["tab"] < 0 else ""), "it can be reached and used without a mouse", c["where"]) for c in missed], bool(names))


def pointer_checks(book, ctx, view, config, make, most=60):
    """Contrast of texts while a pointer rests on them, in a fresh page. What is too pale without a pointer is BRC-11."""
    if not book.on("BRC-41", "BRC-72"):
        return
    if view["touch"]:
        book.set("BRC-41", ctx, "not applicable")                         # nothing hovers there
        book.set("BRC-72", ctx, "not applicable")
        return
    tab = make()
    try:
        ask, bad, jumps, looked = lambda what, arg=None: tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", [what, arg]), [], [], 0
        n = ask("hoverable")
        if n > most:
            book.notes.append("%s: %d kinds of things to point at; the first %d were looked at for contrast under a pointer." % (ctx, n, most))
        for i in range(min(n, most)):
            tab.page.mouse.move(0, 0)
            rest = {f["where"]: f for f in ask("hoverSeen", i)["parts"]}
            at = ask("hoverAt", i)
            if not at:
                continue                                                  # it is gone or covered: BRC-06
            stood = ask("around", i) if book.on("BRC-72") else {}
            tab.page.mouse.move(at["x"], at["y"])
            now = ask("hoverSeen", i)
            if not now["on"]:
                continue
            looked += 1
            if stood:
                moved = [(w, max(abs(b[0] - stood[w][0]), abs(b[1] - stood[w][1]))) for w, b in ask("around", i).items() if w in stood]
                moved = [m for m in moved if m[1] >= limit(config, "jump")]
                if moved:
                    jumps.append(item(ask("hovered", i), "%s moves by %g pixels when a pointer rests here%s" % (moved[0][0], round(moved[0][1], 1), "; %d more move" % (len(moved) - 1) if len(moved) > 1 else ""), "the neighbours stay where they are"))
            for f in now["parts"]:
                was = rest.get(f["where"], {})
                if f["exempt"] or was.get("ratio", 99) < was.get("need", 0):
                    continue
                if "why" in f:
                    if "why" not in was:
                        bad.append(item(f, "cannot be measured under a pointer: %s" % f["why"], "at least %s:1" % f["need"], f["why"], status="inconclusive"))
                elif f["ratio"] < f["need"] and (f["ink"], f["back"]) != (was.get("ink"), was.get("back")):
                    bad.append(item(f, "under a pointer %s on %s: %.2f:1 (\"%s\"%s)" % (f["ink"], f["back"], f["ratio"], f["text"], "; before %.2f:1" % was["ratio"] if "ratio" in was else ""), "at least %s:1 there too" % f["need"], f["ink"] + f["back"], measured={k: f[k] for k in ("ink", "back", "ratio", "need", "size", "weight")}))
        same = {(f["where"], f["key"]): f for f in bad}
        book.judge("BRC-41", ctx, list(same.values()), looked > 0)
        book.judge("BRC-72", ctx, jumps, looked > 0)
    finally:
        tab.close()


def dialog_checks(book, browser, source, setting, ctx, config, make):
    """Each dialog in a fresh page: open with the keyboard, walk, close with Escape."""
    if not book.on("BRC-17"):
        return
    tab = make()
    try:
        found = tab.page.evaluate("() => [...document.querySelectorAll('[aria-haspopup=dialog]')].filter(e => e.checkVisibility()).map(e => (e.getAttribute('aria-label') || e.innerText).trim())")
    finally:
        tab.close()
    openers = [d["open"] for d in config.get("dialogs", [])] or [{"role": "button", "name": n} for n in dict.fromkeys(found) if n]
    bad = []
    for target in openers:
        tab = make()
        try:
            one = tab.find(target)
            if one.count() != 1:
                book.notes.append("The control for a dialog, %s, was found %d times in %s." % (pr.named(target), one.count(), ctx))
                continue
            f = {"where": pr.named(target), "kin": "dialog", "label": pr.named(target)}
            one.focus()
            tab.page.keyboard.press("Enter")
            tab.page.wait_for_timeout(250)
            ask = lambda what: tab.page.evaluate("w => window.__pageCheck(w)", what)
            if not ask("dialog"):
                bad.append(item(f, "Enter opened no modal dialog", "the dialog opens", "open", status="inconclusive"))
                continue
            here = lambda: (ask("focused") or {"dialog": False})["dialog"]
            wrong = [] if here() else ["the focus stays behind the dialog"]
            for key in ["Tab"] * 12 + ["Shift+Tab"] * 3:
                tab.page.keyboard.press(key)
                now = ask("focused")
                if now is not None and not now["dialog"]:
                    wrong.append("%s leads out of it to \"%s\"" % (key, now["label"]))
                    break
            tab.page.keyboard.press("Escape")
            tab.page.wait_for_timeout(250)
            if ask("dialog"):
                wrong.append("Escape does not close it")
            elif not tab.find(target).evaluate("e => e === document.activeElement"):
                wrong.append("after closing, the focus is not back on the control that opened it")
            bad += [item(f, "; ".join(wrong), "focus inside, Escape closes, focus back", "keep")] if wrong else []
        finally:
            tab.close()
    book.judge("BRC-17", ctx, bad, bool(openers))


def engine_checks(book, tab, ctx, axe):
    if not book.on("BRC-20"):
        return
    if not axe:
        book.set("BRC-20", ctx, "unverified")
        return
    tab.page.evaluate(axe)
    r = tab.page.evaluate("() => axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}, resultTypes: ['violations','incomplete']}).then(r => ({version: r.testEngine.version, "
                          "violations: r.violations.map(v => ({id: v.id, help: v.help, tags: v.tags, impact: v.impact, nodes: v.nodes.map(n => ({target: n.target.flat().join(' '), why: n.failureSummary}))})), "
                          "incomplete: r.incomplete.map(v => ({id: v.id, help: v.help, nodes: v.nodes.map(n => ({target: n.target.flat().join(' ')}))}))}))")
    book.engine = r["version"]
    bad = []
    for v in r["violations"]:
        crit = [t for t in v["tags"] if t.startswith("wcag") and t[4:].isdigit()]
        for n in v["nodes"]:
            if SAME.get(v["id"]) not in book.wanted:
                bad.append({"where": n["target"], "kin": v["id"], "label": "", "key": v["id"], "seen": "%s (rule %s%s)" % (v["help"], v["id"], ", " + ", ".join(crit) if crit else ""), "expected": (n["why"] or "").split("\n")[-1].strip()[:200], "impact": v["impact"]})
    for v in r["incomplete"]:
        if SAME.get(v["id"]) not in book.wanted:
            bad.append({"where": v["nodes"][0]["target"] if v["nodes"] else "", "kin": v["id"], "label": "", "key": v["id"], "seen": "%s: the engine could not decide for %d elements" % (v["help"], len(v["nodes"])), "expected": "look at it by hand", "status": "inconclusive"})
    book.judge("BRC-20", ctx, bad)


# ---------------------------------------------------------------- one run

def run(browser, source, views, themes, states, book, config, axe, folder, locale, timeout, ready, stretch):
    pictures, contexts = {}, []
    script = (HERE / "measure.js").read_text(encoding="utf-8")

    def make(v, theme, state, reduced=False, where=None):
        tab = pr.Tab(browser, source, v, theme=theme, locale=locale, reduced=reduced, timeout=timeout, clock=bool(state.get("clock")))
        why = tab.open(state.get("start", "")) or tab.wait_for(state.get("ready", ready if not state.get("start") else None))
        if not why and state.get("steps"):
            steps, status = pr.carry_out(tab, [s for s in state["steps"] if "shot" not in s])
            bad = [s for s in steps if s["result"] == "failed"]
            why = "step %d of the state did not work: %s" % (bad[0]["step"], bad[0]["seen"]) if status != "passed" else ""
        if why:
            tab.close()
            raise pr.Unavailable(why)
        # an entrance that ends is taken to its end, so that nothing is measured halfway
        tab.page.evaluate("() => { for (const a of document.getAnimations()) try { if (a.effect && a.effect.getComputedTiming().endTime !== Infinity) a.finish(); } catch (e) { /* cannot be finished */ } }")
        tab.page.evaluate(script)
        return tab

    for v in views:
        for theme in themes:
            for state in states:
                ctx = ", ".join([v["name"], theme] + ([state["name"]] if state["name"] else []))
                contexts.append(ctx)
                try:
                    tab = make(v, theme, state)
                except pr.Unavailable as why:
                    for c in book.wanted:
                        book.set(c, ctx, "blocked")
                    book.notes.append("%s: %s" % (ctx, why))
                    continue
                try:
                    p = pr.problems_of(tab, "")
                    blank = tab.page.evaluate(pr.BLANK)
                    top = {"where": "html", "kin": "html", "label": ""}
                    book.judge("BRC-28", ctx, [item(top, "nothing can be seen", "content")] if blank else [])
                    book.judge("BRC-27", ctx, [item(top, x, "no error", x) for x in p["page_errors"] + p["console_errors"]] + [item(top, "missing: %s (%s)" % (x["address"], x["reason"]), "the file", x["address"]) for x in p["failed_files"]]
                               + [item(top, "refused: %s (%s)" % (x["address"], x["reason"]), "a page that works by itself, or the origin allowed on purpose", x["address"], status="inconclusive") for x in p["refused"]])
                    if blank:
                        for c in book.wanted - {"BRC-27", "BRC-28"}:
                            book.set(c, ctx, "blocked")                   # nothing there to look at is no pass
                        continue
                    name = ctx.replace(", ", "-").replace(" ", "-")
                    static_checks(book, tab, ctx, config, v["width"], touch=v["touch"])
                    if any(f["context"] == ctx for f in book.found):
                        tab.shot(folder / (name + ".png"), True)
                        pictures[ctx] = name + ".png"
                    keyboard_checks(book, tab, ctx)
                    if ctx not in pictures and any(f["context"] == ctx for f in book.found):
                        tab.page.evaluate("() => scrollTo(0, 0)")
                        tab.shot(folder / (name + ".png"), True)
                        pictures[ctx] = name + ".png"
                    engine_checks(book, tab, ctx, axe)
                finally:
                    tab.close()
                pointer_checks(book, ctx, v, config, lambda: make(v, theme, state))
                if not state["name"]:
                    dialog_checks(book, browser, source, None, ctx, config, lambda: make(v, theme, state))
                if state["name"] or theme != themes[0]:
                    continue
                if book.on("BRC-24", "BRC-25"):
                    tab = make(v, theme, state, reduced=True)
                    try:
                        tab.page.wait_for_timeout(1200)
                        moving, there = [tab.page.evaluate("w => window.__pageCheck(w)", w) for w in ("motion", "visibleText")]
                    finally:
                        tab.close()
                    tab = make(v, theme, state)
                    try:
                        tab.page.wait_for_timeout(1200)
                        before = tab.page.evaluate("w => window.__pageCheck(w)", "visibleText")
                    finally:
                        tab.close()
                    book.judge("BRC-24", ctx, [item(f, "\"%s\" goes on without end" % f["animation"], "it stops, or it tells something that is needed", f["animation"], **({"status": "warning"} if f["busy"] else {})) for f in moving])
                    have = {t["text"] for t in there}
                    book.judge("BRC-25", ctx, [{"where": t["where"], "kin": "text", "label": t["text"], "key": t["where"], "seen": "\"%s\" is only there with motion" % t["text"], "expected": "the same content"} for t in before if t["text"] not in have])
                usual = {(f["check"], f.get("where")) for f in book.found if f["context"] == ctx}
                for how in stretch:
                    tab, sub = make(v, theme, state), Book(book.checks, {c for c in ("BRC-01", "BRC-02", "BRC-03", "BRC-04", "BRC-06") if c in book.wanted}, config)
                    at = "%s, %s" % (ctx, STRETCH[how])
                    try:
                        tab.page.evaluate("([w, a]) => window.__pageCheck(w, a)", ["stretch", how])
                        tab.settle()
                        static_checks(sub, tab, at, config, v["width"], True)
                        sub.found = [f for f in sub.found if (f["check"], f.get("where")) not in usual]
                        if sub.found:
                            name = (ctx + "-" + how).replace(", ", "-").replace(" ", "-")
                            tab.shot(folder / (name + ".png"), True)
                            pictures[at] = name + ".png"
                    finally:
                        tab.close()
                    contexts.append(at)
                    for f in sub.found:
                        book.found.append(dict(f, simulated=STRETCH[how]))
                    for c, r in sub.results.items():
                        book.set(c, at, r[at] if r[at] != "fail" or any(f["check"] == c and f["status"] == "fail" for f in sub.found) else "pass")
    return contexts, pictures


# a habit of the whole page: one finding for each value, whatever carries it
ONE_CAUSE = ("BRC-48", "BRC-51", "BRC-52", "BRC-53", "BRC-54", "BRC-55", "BRC-56", "BRC-57", "BRC-58", "BRC-64", "BRC-66", "BRC-68", "BRC-69")


def consolidate(book, primary=()):
    """One finding for one cause: the same check on the same component with the same values. The places stay listed."""
    groups = collections.OrderedDict()
    for f in book.found:
        generic = "." not in f.get("kin", "") or book.checks[f["check"]]["area"] in ("layout",) and f["check"] != "BRC-05"
        who = f.get("kin") if not generic or f["check"] in ("BRC-11", "BRC-20", "BRC-23", "BRC-09", "BRC-41", *ONE_CAUSE) else f.get("shape") if f["check"] in ("BRC-03", "BRC-13") and f.get("shape") else f.get("where")
        key = (f["check"], f["status"], f.get("key") or "", who)
        groups.setdefault(key, []).append(f)
    out = []
    for (check, status, key, who), items in groups.items():
        c, first = book.checks[check], items[0]
        level = book.config.get("levels", {}).get(check) or ("note" if status in ("warning", "inconclusive") else c["level"])
        main = [i for i in items if i.get("where") in primary or i.get("label") in primary]
        if main and status == "fail" and level in ("major", "minor") and check not in book.config.get("levels", {}):
            level = LEVELS[LEVELS.index(level) - 1]
        places = list(collections.OrderedDict.fromkeys(i.get("where", "") for i in items))
        out.append({"id": "F-" + hashlib.sha256("|".join((check, key if isinstance(key, str) else "", str(who))).encode()).hexdigest()[:6], "check": check, "name": c["name"], "area": c["area"], "kind": c["kind"], "status": status, "level": level,
                    "label": first.get("label", ""), "seen": first["seen"], "expected": first["expected"], "places": places, "contexts": list(collections.OrderedDict.fromkeys(i["context"] for i in items)), "occurrences": len(items),
                    "component": first.get("kin", ""), "standard": c.get("standard", ""), "fix": c["fix"], "again": c["again"], **({"measured": first["measured"]} if "measured" in first else {}),
                    **({"simulated": first["simulated"]} if "simulated" in first else {}), **({"primary": True} if main else {}), **({"accepted": {k: first["excuse"][k] for k in ("reason", "by")}} if "excuse" in first else {}),
                    "boxes": [{"context": i["context"], **i["box"]} for i in items if i.get("box") and not i.get("pinned")][:40]})
    rank = {"fail": 0, "warning": 1, "inconclusive": 2, "accepted": 3}
    # the same id twice, for example measured in one theme and not measurable in the other: keep both apart
    seen = collections.Counter()
    for f in sorted(out, key=lambda f: (rank[f["status"]], f["id"])):
        seen[f["id"]] += 1
        f["id"] += "-%d" % seen[f["id"]] if seen[f["id"]] > 1 else ""
    return sorted(out, key=lambda f: (rank[f["status"]], LEVELS.index(f["level"]), f["check"], f["id"]))


def annotate(browser, folder, findings, pictures):
    """Copies of the pictures with a frame and the number of each finding. The pictures themselves stay as they are."""
    done = {}
    for ctx, name in pictures.items():
        marks = [(f["id"], f["level"], b) for f in findings if f["status"] in ("fail", "warning") for b in f["boxes"] if b["context"] == ctx][:60]
        if not marks:
            continue
        data = base64.b64encode((folder / name).read_bytes()).decode()
        page = browser.browser.new_page(viewport={"width": 1200, "height": 800})
        try:
            page.set_content("<body style='margin:0;position:relative;width:max-content'><img id=i src='data:image/png;base64,%s'></body>" % data)
            scale = next((v["scale"] for v in [{"scale": 1}]), 1)
            page.evaluate("""([marks]) => { const i = document.getElementById('i'), used = [];
              for (const [id, level, b, s] of marks) { const c = {critical:'#b00020', major:'#c2410c', minor:'#6d28d9', note:'#0369a1'}[level], d = document.createElement('div');
                d.style.cssText = `position:absolute;box-sizing:border-box;left:${(b.x - 3) * s}px;top:${(b.y - 3) * s}px;width:${(b.w + 6) * s}px;height:${(b.h + 6) * s}px;border:${2 * s}px solid ${c}`;
                const t = document.createElement('span'); t.textContent = id; let y = Math.max(0, (b.y - 3) * s - 16 * s); const x = Math.max(0, (b.x - 3) * s);
                while (used.some(u => Math.abs(u[0] - x) < 70 * s && Math.abs(u[1] - y) < 15 * s)) y += 16 * s; used.push([x, y]);
                t.style.cssText = `position:absolute;left:${x}px;top:${y}px;font:600 ${12 * s}px/${16 * s}px sans-serif;background:${c};color:#fff;padding:0 ${4 * s}px;white-space:nowrap`;
                document.body.append(d, t); } }""", [[[i, l, b, SCALE.get(ctx, scale)] for i, l, b in marks]])
            out = "marked-" + name
            page.locator("body").screenshot(path=str(folder / out))
            done[ctx] = out
        finally:
            page.close()
    return done


SCALE = {}


def readiness(findings, results):
    """A suggestion in words. Never a score, never an approval."""
    fails = [f for f in findings if f["status"] == "fail"]
    all_results = [s for r in results.values() for s in r.values()]
    if not all_results or sum(s in ("blocked", "unverified") for s in all_results) > len(all_results) / 2:
        return "not enough was seen to say anything"
    if any(f["level"] == "critical" for f in fails):
        return "critical faults: not ready to be shown or handed over"
    if any(f["level"] == "major" for f in fails):
        return "changes recommended before the next step"
    if any(s == "blocked" for s in all_results):
        return "a state or a page did not come up, so nothing is said about it; the rest is ready for a review by people"
    if fails:
        return "%d minor fault%s left, otherwise ready for a review by people" % (len(fails), "s" if len(fails) > 1 else "")
    if any(s in ("unverified", "inconclusive") for s in all_results):
        return "ready for a review by people, with the limits named here"
    return "these checks found nothing; ready for a review by people"


def retest(old, findings, results, contexts):
    """What became of earlier findings. Gone counts only where the same check looked at the same situation again."""
    now, out = {f["id"]: f for f in findings if f["status"] in ("fail", "warning")}, []
    for f in old.get("findings", []):
        if f["status"] not in ("fail", "warning"):
            continue
        again = [c for c in f["contexts"] if results.get(f["check"], {}).get(c) in ("pass", "fail", "warning", "not applicable")]
        same = now.get(f["id"]) or next((n for n in now.values() if n["check"] == f["check"] and set(n["places"]) & set(f["places"])), None)
        if same:
            fewer = set(f["contexts"]) - set(same["contexts"])
            word, why = ("partly resolved", "gone in: %s" % "; ".join(sorted(fewer))) if fewer and set(again) >= set(f["contexts"]) else ("still there", same["seen"])
        elif len(again) == len(f["contexts"]):
            word, why = "resolved and checked", "the same check found nothing in: %s" % "; ".join(again)
        else:
            word, why = "cannot be judged", "not looked at again in: %s" % "; ".join(c for c in f["contexts"] if c not in again)
        out.append({"id": f["id"], "check": f["check"], "name": f["name"], "now": word, "why": why})
    known = {f["id"] for f in old.get("findings", [])} | {n["id"] for n in now.values() for f in old.get("findings", []) if n["check"] == f["check"] and set(n["places"]) & set(f["places"])}
    return out, [f["id"] for f in now.values() if f["id"] not in known]


def markdown(r):
    n = lambda **k: [f for f in r["findings"] if all(f[a] == b for a, b in k.items())]
    cell = lambda x: str(x).replace("|", "\\|").replace("\n", " ")
    fails, out = n(status="fail"), ["# Check of %s" % r["page"], ""]
    out += ["**%s.** %d faults: %s. %d to look at, %d could not be measured." % (r["readiness"][0].upper() + r["readiness"][1:], len(fails), ", ".join("%d %s" % (sum(f["level"] == l for f in fails), l) for l in LEVELS[:3]), len(n(status="warning")), len(n(status="inconclusive")))]
    out += ["", "Looked at: %s. Set: %s, %d of %d checks. Page %s, %s %s, %s." % ("; ".join(r["contexts"]), r["set"], len(r["checks"]), r["catalogue"], (r["digest"] or "at an address")[:12], r["runtime"]["browser"], r["runtime"]["browser_version"], r["time"][:10])]
    if r.get("retest"):
        out += ["", "## Earlier findings", "", "| Finding | What | Now | Why |", "| --- | --- | --- | --- |"] + ["| %s | %s | %s | %s |" % tuple(map(cell, (x["id"], x["name"], x["now"], x["why"]))) for x in r["retest"]]
        out += ["", "New since then: %s." % (", ".join(r["new"]) or "nothing")]
    for title, status in (("Faults", "fail"), ("To look at", "warning"), ("Could not be measured", "inconclusive"), ("Agreed exceptions", "accepted")):
        rows = n(status=status)
        if not rows:
            continue
        out += ["", "## " + title, "", "| # | Level | What | Where | Seen | Expected | How to fix |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for f in rows:
            place = (("\"%s\", " % f["label"]) if f["label"] else "") + "`%s`" % f["places"][0] + (" and %d more" % (len(f["places"]) - 1) if len(f["places"]) > 1 else "") + "; " + ("; ".join(f["contexts"]) if len(f["contexts"]) < 4 else "%d situations" % len(f["contexts"]))
            out.append("| %s | %s | %s, %s%s | %s | %s | %s | %s |" % tuple(map(cell, (f["id"], f["level"], f["name"], f["check"], " (simulated)" if "simulated" in f else "", place, f["seen"], f["expected"], "agreed: %(reason)s (%(by)s)" % f["accepted"] if "accepted" in f else f["fix"]))))
    if r["pictures"]:
        out += ["", "## Pictures", ""] + ["- %s: %s%s" % (c, p["plain"], ", with marks: " + p["marked"] if "marked" in p else "") for c, p in r["pictures"].items()]
    words = collections.Counter(s for x in r["results"].values() for s in x.values())
    out += ["", "## What was checked", "", "%s. Counted for each check in each situation." % ", ".join("%d %s" % (words[w], w) for w in ("pass", "fail", "warning", "inconclusive", "not applicable", "blocked", "unverified") if words[w])]
    lack = [c for c, x in r["results"].items() if set(x.values()) & {"blocked", "unverified"}]
    out += ["Not verified: %s." % "; ".join("%s (%s)" % (r["names"][c], c) for c in lack)] if lack else []
    out += ["- " + x for x in r["notes"]]
    out += ["", "## Left for people", ""] + ["- " + x for x in r["by_hand"]] + ["", "No scan shows that a page is accessible or good. This one shows what it measured, in one browser."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--set", choices=SETS)
    ap.add_argument("--only")
    ap.add_argument("--config")
    ap.add_argument("--axe")
    ap.add_argument("--retest")
    ap.add_argument("--view", action="append", default=[])
    ap.add_argument("--theme", action="append", default=[], choices=("light", "dark"))
    ap.add_argument("--locale")
    ap.add_argument("--ready")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--out", default="page-check")
    ap.add_argument("--profiles-file")
    ap.add_argument("--authorized", action="append", default=[])
    ap.add_argument("--allow-origin", action="append", default=[])
    a = ap.parse_args(argv)
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="page-check-"))
    try:
        book_data = catalogue()
        checks = book_data["checks"]
        config = read_config(a.config, checks)
        size = a.set or config.get("set", "standard")
        wanted = {c for c, d in checks.items() if SETS.index(d["set"]) <= SETS.index(size)}
        if a.only or config.get("checks"):
            wanted = set(x.strip().upper() for x in a.only.split(",")) if a.only else set(config["checks"])
            if wanted - set(checks):
                raise Wrong("no such check: %s" % ", ".join(sorted(wanted - set(checks))))
        needs = {"BRC-59": ("colors",), "BRC-60": ("sizes", "fonts"), "BRC-61": ("spacing", "corners")}
        if a.only or config.get("checks"):
            for c in sorted(wanted & set(needs)):
                if not set(needs[c]) & set(config.get("design", {})):
                    raise Wrong("%s compares with the project: give design.%s in --config" % (c, " or design.".join(needs[c])))
        old = None
        if a.retest:
            try:
                old = json.loads(pathlib.Path(a.retest).read_text(encoding="utf-8"))
                assert old["format"] == FORMAT
            except (OSError, ValueError, KeyError, TypeError, AssertionError):
                raise Wrong("%s is no report of this script" % a.retest)
        known = pr.read_profiles(a.profiles_file)
        fixed = config.get("fixed_display", False)
        names = [n for part in a.view for n in part.split(",") if n.strip()] or config.get("views") or (["mobile"] if size == "quick" else ["desktop", "mobile"] if size == "standard" else ["desktop", "tablet", "mobile"])
        if size == "comprehensive" and not fixed and not a.only and not a.view and "views" not in config:
            names.append("small-mobile")                                      # 320 pixels: the width that WCAG 1.4.10 speaks about
        views = [pr.view(n, known) for n in names]
        themes = a.theme or config.get("themes") or ["light"]
        if set(themes) - {"light", "dark"}:
            raise Wrong("themes: light and dark are what a browser can ask for; reach others through a state")
        states = [{"name": "", "steps": []}] + ([] if size == "quick" and not a.config else config.get("states", []))
        stretch = config.get("stretch", ["long", "vietnamese"] + ([] if fixed else ["large-text"])) if size == "comprehensive" or "stretch" in config else []
        source, axe = pr.Source(a.page, a.authorized, a.allow_origin), find_axe(a.axe)
        folder = pr.prepare(a.out)
        book = Book(checks, wanted, config)
        try:
            with pr.Browser() as b:
                for v in views:
                    for t in themes:
                        for s in states:
                            base = ", ".join([v["name"], t] + ([s["name"]] if s["name"] else []))
                            SCALE[base] = v["scale"]
                            SCALE.update({"%s, %s" % (base, x): v["scale"] for x in STRETCH.values()})
                contexts, pictures = run(b, source, views, themes, states, book, config, axe, scratch, a.locale or config.get("locale", "en-US"), a.timeout, a.ready or config.get("ready"), stretch)
                findings = consolidate(book, config.get("primary", []))
                marked = annotate(b, scratch, findings, pictures)
                about = b.about
        except pr.Unavailable as why:
            print("%s: UNVERIFIED. %s. Nothing was measured.\nTo change that: pip install playwright, then playwright install chromium." % (source.name, why))
            (folder / "report.json").write_text(json.dumps({"format": FORMAT, "page": source.name, "status": "unverified", "reason": str(why), "findings": [], "results": {c: {"all": "unverified"} for c in sorted(wanted)}}, indent=1) + "\n", encoding="utf-8")
            return 3
        e = pr.evidence(source, about, [], [], {"theme": themes})
        r = {"format": FORMAT, "page": source.name, "digest": e["digest"], "time": e["time"], "runtime": dict(e["runtime"], axe=getattr(book, "engine", None)), "set": size if not a.only else "single checks", "status": "failed" if any(f["status"] == "fail" for f in findings) else "passed",
             "settings": {"views": names, "themes": themes, "locale": a.locale or config.get("locale", "en-US"), "config": pathlib.Path(a.config).name if a.config else None}, "contexts": contexts, "readiness": readiness(findings, book.results),
             "findings": findings, "results": {c: book.results[c] for c in sorted(book.results)}, "checks": sorted(wanted), "skipped": sorted(set(checks) - wanted), "catalogue": len(checks), "names": {c: checks[c]["name"] for c in checks},
             "pictures": {c: dict({"plain": p}, **({"marked": marked[c]} if c in marked else {})) for c, p in pictures.items()}, "notes": book.notes, "by_hand": book_data["by_hand"]}
        if old:
            r["retest"], r["new"] = retest(old, findings, book.results, contexts)
        for f in scratch.iterdir():
            shutil.move(str(f), str(folder / f.name))
        (folder / "report.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        (folder / "report.md").write_text(markdown(r), encoding="utf-8")
        fails = [f for f in findings if f["status"] == "fail"]
        print("%s: %s" % (source.name, r["readiness"]))
        for f in findings:
            print("  %-12s %-8s %s %s: %s [%s%s]" % (f["status"], f["level"], f["id"], f["name"], f["seen"], f["places"][0], ", %d times" % f["occurrences"] if f["occurrences"] > 1 else ""))
        for x in r.get("retest", []):
            print("  earlier %s, %s: %s (%s)" % (x["id"], x["name"], x["now"], x["why"]))
        for x in book.notes:
            print("  note: " + x)
        lack = sorted(c for c, x in book.results.items() if "unverified" in x.values() or "blocked" in x.values())
        print("  not verified: %s" % ", ".join(lack) if lack else "  every chosen check could look")
        print("  written: %s" % (folder / "report.md"))
        return 1 if fails or any("blocked" in x.values() for x in book.results.values()) else 0
    except Wrong as why:
        print("cannot check: %s" % why, file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/page_run.py`

```python
#!/usr/bin/env python3
"""Open a prototype or page in a real browser, take pictures, carry out scenarios, and write down what was seen.

    python page_run.py prototype/index.html
    python page_run.py index.html --view desktop,mobile --view 1024x600 --scenarios scenarios.json --out run
    python page_run.py http://localhost:5173/ --out run          a server that is already running on this computer

  --view NAME|WxH      a profile of profiles.json or a size; repeat it or separate with commas (default: desktop)
  --scenarios FILE     what to do and what has to be seen afterwards; the format stands in references/scenarios.md
  --ready CSS          the page counts as loaded when this element is visible (also "ready" in the file of scenarios)
  --only ID            only this scenario; repeat it for more
  --theme light|dark   what the browser says the user prefers       --reduced-motion   the same for less motion
  --locale vi-VN       language of the browser (default en-US)       --scale 2          device pixels for each CSS pixel
  --timeout 10         seconds for loading, and at most for each step
  --out FOLDER         run.json and pictures (default: page-run); --format jpeg for smaller pictures
  --profiles-file F    more window sizes, for example those of your project
  --authorized URL     open this address although it is not on this computer; only with the consent of whoever runs it
  --allow-origin URL   let the page load from this origin too, for example a font server

Needs Python 3.9 and the package playwright with a Chromium or Chrome. Without them nothing is run: the result is "unverified", exit code 3.
Exit code 0: everything that was asked for was run and seen. 1: something failed, or a part could not be run. 2: the call or a file is wrong.

A local file is not served by a server. The browser asks for http://prototype.invalid/, and this script answers from the folder of the file and from
nowhere else. Every other address is refused and listed. Each scenario gets a new browser context without cookies, storage or sign-ins, and the
browser gets none of the environment variables of this computer. Nothing is installed and no script of a project is run.

What it does not say: whether the page looks good, whether people can use it, whether anybody approved it. A click that did not fail is no result;
only an "expect" that held is.
"""
import argparse
import datetime
import hashlib
import json
import mimetypes
import os
import pathlib
import platform
import re
import shutil
import sys
import tempfile
import time
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ORIGIN = "http://prototype.invalid"
FORMAT = "page-run/1"
ACTIONS = {"click": (), "tap": (), "double-click": (), "hover": (), "focus": (), "type": ("text",), "clear": (), "select": ("value",), "check": (), "uncheck": (),
           "press": ("key",), "go": ("to",), "back": (), "emit": ("event",), "advance": ("ms",), "reload": ()}
NO_TARGET = {"press", "go", "back", "emit", "advance", "reload"}
EXPECT = {"visible": (), "hidden": (), "text": ("is",), "contains": ("is",), "value": ("is",), "enabled": (), "disabled": (), "checked": (), "unchecked": (), "focused": (),
          "count": ("is",), "attribute": ("name", "is"), "address": ("is",), "state": ("key", "is"), "title": ("is",)}
WITHOUT = {"address", "state", "title"}
TARGETS = ("role", "label", "text", "testid", "css")
LOCAL = re.compile(r"^https?://(localhost|127\.0\.0\.1|\[::1\]|[\w-]+\.localhost)(:\d+)?(/|$)", re.I)


class Wrong(Exception):
    """The call, a file or a scenario is not right. Exit code 2."""


class Unavailable(Exception):
    """No browser can be started here. Exit code 3: nothing was seen."""


# ---------------------------------------------------------------- what was asked for

def read_profiles(extra=None):
    out = {}
    for path in [HERE / "profiles.json"] + ([pathlib.Path(extra)] if extra else []):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))["profiles"]
            assert isinstance(data, dict)
        except (OSError, ValueError, KeyError, TypeError, AssertionError) as e:
            raise Wrong("%s holds no profiles: %s" % (path, e))
        out.update(data)
    return out


def view(name, known):
    """{name, width, height, scale, touch} of a profile name or a size such as 1440x900."""
    m = re.fullmatch(r"(\d+)[x×](\d+)", name.strip())
    p = {"width": int(m.group(1)), "height": int(m.group(2))} if m else known.get(name.strip())
    if p is None:
        raise Wrong("'%s' is neither a size such as 1440x900 nor one of: %s" % (name, ", ".join(sorted(known))))
    size = [p.get(k) for k in ("width", "height")]
    if any(not isinstance(x, int) or isinstance(x, bool) or not 100 <= x <= 10000 for x in size):
        raise Wrong("the size %s is not between 100 and 10000 pixels" % "x".join(map(str, size)))
    return {"scale": 1, "touch": False, **p, "name": name.strip().replace("×", "x")}


def check_step(step, where):
    if not isinstance(step, dict) or sum(k in step for k in ("do", "expect", "shot")) != 1:
        raise Wrong("%s: a step has exactly one of do, expect, shot" % where)
    if "shot" in step:
        if not re.fullmatch(r"[\w-]{1,60}", str(step["shot"])):
            raise Wrong("%s: the name of a picture has letters, digits and hyphens only" % where)
        return
    kind, known, free = ("do", ACTIONS, NO_TARGET) if "do" in step else ("expect", EXPECT, WITHOUT)
    word = step[kind]
    if word not in known:
        raise Wrong("%s: '%s' is not one of: %s" % (where, word, ", ".join(known)))
    lack = [k for k in known[word] if k not in step]
    if lack:
        raise Wrong("%s: '%s' needs %s" % (where, word, " and ".join(lack)))
    target = step.get("target")
    if word in free and target is None:
        return
    if not isinstance(target, dict) or sum(k in target for k in TARGETS) != 1:
        raise Wrong("%s: '%s' needs a target with exactly one of: %s" % (where, word, ", ".join(TARGETS)))
    if set(target) - set(TARGETS) - {"name", "exact", "nth", "in"}:
        raise Wrong("%s: the target has unknown fields: %s" % (where, ", ".join(sorted(set(target) - set(TARGETS)))))


def read_scenarios(path):
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise Wrong("the scenarios cannot be read: %s" % e)
    found = data.get("scenarios") if isinstance(data, dict) else None
    if not isinstance(found, list) or not found:
        raise Wrong("%s holds no list `scenarios`" % path)
    seen = set()
    for s in found:
        who = s.get("id") if isinstance(s, dict) else None
        if not isinstance(who, str) or not re.fullmatch(r"[\w-]{1,60}", who):
            raise Wrong("a scenario has no id of letters, digits and hyphens")
        if who in seen:
            raise Wrong("the scenario %s stands twice" % who)
        seen.add(who)
        steps = s.get("steps")
        if not isinstance(steps, list) or not steps:
            raise Wrong("%s: it has no steps" % who)
        for n, step in enumerate(steps, 1):
            check_step(step, "%s, step %d" % (who, n))
        if not any("expect" in x for x in steps):
            raise Wrong("%s: nothing is expected, so it could not fail; add a step with `expect`" % who)
    return found


# ---------------------------------------------------------------- the browser

def start_browser(play):
    """(browser, description). The environment of this computer is not handed on."""
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "LANG", "LC_ALL", "DISPLAY", "FONTCONFIG_PATH", "FONTCONFIG_FILE", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "LD_LIBRARY_PATH")}
    errors = []
    root = hasattr(os, "geteuid") and os.geteuid() == 0           # Chromium refuses its sandbox to the root user
    for how in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        for sandbox in ((False,) if root else (True, False)):
            try:
                b = play.chromium.launch(env=env, chromium_sandbox=sandbox, args=["--disable-background-networking"], **how)
                return b, {"name": how.get("channel", "chromium"), "version": b.version, "sandbox": sandbox}
            except Exception as e:                                 # each way fails with another class
                errors.append(str(e).strip().split("\n")[0][:200])
    raise Unavailable("no browser could be started: %s" % errors[0])


class Browser:
    """Playwright with one browser, closed whatever happens. `with Browser() as b:`"""

    def __enter__(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise Unavailable("the Python package playwright is not installed")
        self.play = sync_playwright().start()
        try:
            self.browser, self.about = start_browser(self.play)
        except BaseException:
            self.play.stop()
            raise
        return self

    def __exit__(self, *_):
        try:
            self.browser.close()
        finally:
            self.play.stop()


class Source:
    """Where the page comes from: a folder that this script answers from, or an address."""

    def __init__(self, given, authorized=(), origins=()):
        self.used, self.failed, self.blocked = {}, [], []
        self.origins = {o.rstrip("/") for o in origins}
        if re.match(r"https?://", given, re.I):
            if not LOCAL.match(given) and given not in authorized:
                raise Wrong("%s is not on this computer. If you may open it, add --authorized with the same address" % given)
            if "@" in urllib.parse.urlsplit(given).netloc:
                raise Wrong("an address with a user name or password is not opened")
            self.root, self.address, self.name = None, given, given
            u = urllib.parse.urlsplit(given)
            self.origins.add("%s://%s" % (u.scheme, u.netloc))
            return
        path = pathlib.Path(given)
        path = path / "index.html" if path.is_dir() else path
        if not path.is_file():
            raise Wrong("there is no file %s" % path)
        if path.suffix.lower() not in (".html", ".htm", ".xhtml", ".svg"):
            raise Wrong("%s is no page that a browser can open" % path.name)
        self.root, self.name = path.resolve().parent, path.name
        self.address = "%s/%s" % (ORIGIN, urllib.parse.quote(path.name))

    def answer(self, route):
        """Every request of the page passes here."""
        url = route.request.url
        if url.startswith(("data:", "blob:", "about:")):
            return route.continue_()
        base = url.split("#")[0].split("?")[0]
        if self.root is not None and base.startswith(ORIGIN + "/"):
            wanted = urllib.parse.unquote(base[len(ORIGIN) + 1:]) or self.name
            path = (self.root / wanted).resolve()
            if self.root not in path.parents:
                self.blocked.append({"address": wanted, "reason": "outside the folder of the prototype"})
                return route.abort("accessdenied")
            if any(p.startswith(".") for p in path.relative_to(self.root).parts):
                self.blocked.append({"address": wanted, "reason": "a hidden file"})
                return route.abort("accessdenied")
            if not path.is_file():
                if wanted != "favicon.ico":
                    self.failed.append({"address": wanted, "reason": "no such file"})
                return route.fulfill(status=404, body="")
            data = path.read_bytes()
            self.used[path.relative_to(self.root).as_posix()] = hashlib.sha256(data).hexdigest()
            kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            kind = {"text/javascript": "text/javascript", "application/javascript": "text/javascript"}.get(kind, kind)
            return route.fulfill(status=200, body=data, content_type=kind + ("; charset=utf-8" if kind.startswith("text/") else ""))
        if any(url == o or url.startswith(o + "/") for o in self.origins):
            return route.continue_()
        self.blocked.append({"address": urllib.parse.urlunsplit(urllib.parse.urlsplit(url)[:3] + ("", "")), "reason": "not allowed: only the prototype itself is loaded"})
        return route.abort("blockedbyclient")

    def digest(self):
        """One sum over all files that the page used, or an empty string for an address."""
        if self.root is None or not self.used:
            return ""
        return hashlib.sha256("".join("%s %s\n" % x for x in sorted(self.used.items())).encode()).hexdigest()


# what a person would call an empty page: nothing visible that carries content
BLANK = """() => {
  const seen = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05; };
  const walk = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) { const t = walk.currentNode, p = t.parentElement;
    if (t.data.trim() && p && !/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE)$/.test(p.tagName) && seen(p)) return false; }
  return ![...document.querySelectorAll('img,svg,canvas,video,input,button,select,textarea,iframe')].some(seen);
}"""
SIZE = "() => ({width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight, seen_width: document.documentElement.clientWidth, seen_height: innerHeight})"
READY = "() => (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(true)))))"


class Tab:
    """One page in a context of its own, with what went wrong in it."""

    def __init__(self, browser, source, v, theme="light", locale="en-US", scale=None, reduced=False, timeout=10.0, clock=False):
        self.source, self.view, self.timeout = source, v, timeout
        self.console, self.errors, self.crashed = [], [], False
        source.failed, source.blocked = [], []
        self.context = browser.browser.new_context(
            viewport={"width": v["width"], "height": v["height"]}, device_scale_factor=scale or v["scale"], has_touch=bool(v["touch"]), color_scheme=theme, locale=locale,
            reduced_motion="reduce" if reduced else "no-preference", accept_downloads=False, service_workers="block", permissions=[], timezone_id="UTC")
        self.context.set_default_timeout(timeout * 1000)
        self.context.route("**/*", source.answer)
        self.page = self.context.new_page()
        self.clock = clock
        if clock:
            self.page.clock.install(time=datetime.datetime(2026, 1, 15, 9, 0))
        self.page.on("console", lambda m: self.console.append(m.text[:500]) if m.type == "error" and not m.text.startswith("Failed to load resource") else None)
        self.page.on("pageerror", lambda e: self.errors.append(str(e)[:500]))
        self.page.on("crash", lambda *_: setattr(self, "crashed", True))
        self.page.on("dialog", lambda d: d.dismiss())                 # an alert would stop everything
        if source.root is None:
            self.page.on("requestfailed", lambda r: source.failed.append({"address": r.url.split("?")[0], "reason": (r.failure or "failed")}) if r.url not in [b["address"] for b in source.blocked] else None)
            self.page.on("response", lambda r: source.failed.append({"address": r.url.split("?")[0], "reason": "status %d" % r.status}) if r.status >= 400 else None)

    def open(self, start=""):
        """Load the page. An error text when it did not come up, otherwise an empty string."""
        try:
            self.page.goto(self.source.address + start, wait_until="load", timeout=self.timeout * 1000)
            self.settle()
        except Exception as e:
            return "the page did not finish loading in %g seconds: %s" % (self.timeout, str(e).split("\n")[0][:200])
        return ""

    def wait_for(self, css):
        """An error text when the element does not become visible in time."""
        try:
            if css:
                self.page.locator(css).first.wait_for(state="visible", timeout=self.timeout * 1000)
        except Exception:
            return "nothing visible fits %s after %g seconds" % (css, self.timeout)
        return ""

    def settle(self):
        """Fonts loaded and two frames drawn. With a stopped clock frames come only when it is moved."""
        if self.clock:
            self.page.clock.run_for(50)
            return
        self.page.evaluate(READY)

    def shot(self, path, full=False, kind="png"):
        self.page.screenshot(path=str(path), full_page=full, animations="disabled", caret="hide", type=kind, **({"quality": 80} if kind == "jpeg" else {}))

    def find(self, target):
        scope = self.find(target["in"]) if "in" in target else self.page
        exact = target.get("exact", True)
        if "role" in target:
            found = scope.get_by_role(target["role"], **({"name": target["name"], "exact": exact} if "name" in target else {}))
        elif "label" in target:
            found = scope.get_by_label(target["label"], exact=exact)
        elif "text" in target:
            found = scope.get_by_text(target["text"], exact=exact)
        elif "testid" in target:
            found = scope.get_by_test_id(target["testid"])
        else:
            found = scope.locator(target["css"])
        return found.nth(target["nth"]) if "nth" in target else found

    def close(self):
        self.context.close()


def named(target):
    if not target:
        return "the page"
    key = next(k for k in TARGETS if k in target)
    return ("%s \"%s\"" % (target["role"], target["name"]) if key == "role" and "name" in target else "%s \"%s\"" % (key, target[key])) + (" number %d" % (target["nth"] + 1) if "nth" in target else "")


def act(tab, step, limit):
    word, page, ms = step["do"], tab.page, limit * 1000
    if word == "press" and "target" not in step:
        page.keyboard.press(step["key"])
    elif word == "go":
        page.goto(urllib.parse.urljoin(page.url, step["to"]), timeout=ms)
    elif word == "back":
        page.go_back(timeout=ms)
    elif word == "reload":
        page.reload(timeout=ms)
    elif word == "emit":                                            # an event from outside the page: a message, a changed state
        page.evaluate("([n, d]) => window.dispatchEvent(new CustomEvent(n, {detail: d}))", [step["event"], step.get("detail")])
    elif word == "advance":
        if not tab.clock:
            raise Wrong("'advance' needs \"clock\": true in the scenario")
        page.clock.run_for(step["ms"])
    else:
        one = tab.find(step["target"])
        call = {"click": lambda: one.click(timeout=ms), "tap": lambda: one.tap(timeout=ms) if tab.view["touch"] else one.click(timeout=ms), "double-click": lambda: one.dblclick(timeout=ms),
                "hover": lambda: one.hover(timeout=ms), "focus": lambda: one.focus(timeout=ms), "type": lambda: one.fill(step["text"], timeout=ms), "clear": lambda: one.fill("", timeout=ms),
                "select": lambda: one.select_option(step["value"], timeout=ms), "check": lambda: one.check(timeout=ms), "uncheck": lambda: one.uncheck(timeout=ms), "press": lambda: one.press(step["key"], timeout=ms)}
        call[word]()


def look(tab, step):
    """(held, what was seen) for an expectation, at this moment."""
    word, page = step["expect"], tab.page
    if word == "address":
        seen = page.url.replace(ORIGIN, "")
        return step["is"] in seen, seen
    if word == "title":
        return page.title() == step["is"], page.title()
    if word == "state":
        seen = page.evaluate("k => { let v = window.prototypeState; for (const p of k.split('.')) v = v == null ? undefined : v[p]; return v === undefined ? null : v; }", step["key"])
        return seen == step["is"], seen
    found = tab.find(step["target"])
    n = found.count()
    if word == "count":
        shown = sum(found.nth(i).is_visible() for i in range(n))
        return shown == step["is"], shown
    if word == "hidden":
        shown = sum(found.nth(i).is_visible() for i in range(n))
        return shown == 0, "%d visible" % shown
    if n != 1:
        return False, "%d elements fit" % n
    if word == "visible":
        ok = found.is_visible()
        return ok, "visible" if ok else "there, but not visible"
    if word in ("enabled", "disabled"):
        on = found.is_enabled()
        return on == (word == "enabled"), "enabled" if on else "disabled"
    if word in ("checked", "unchecked"):
        on = found.is_checked()
        return on == (word == "checked"), "checked" if on else "not checked"
    if word == "focused":
        ok = found.evaluate("e => e === document.activeElement")
        return ok, "focused" if ok else "the focus is on %s" % page.evaluate("() => { const e = document.activeElement; return e ? (e.getAttribute('aria-label') || e.innerText || e.tagName).trim().slice(0, 60) : 'nothing'; }")
    if word == "attribute":
        seen = found.get_attribute(step["name"])
        return seen == step["is"], seen
    seen = found.input_value() if word == "value" else re.sub(r"\s+", " ", found.inner_text()).strip()
    return (step["is"] in seen if word == "contains" else seen == step["is"]), seen[:200]


def carry_out(tab, steps, folder=None, prefix="", kind="png"):
    """(records, status) of the steps. After a step that failed the rest is not run."""
    out, status = [], "passed"
    for n, step in enumerate(steps, 1):
        word = "do" if "do" in step else "expect" if "expect" in step else "shot"
        rec = {"step": n, word: step[word], **({"target": named(step["target"])} if "target" in step else {}), **{k: step[k] for k in ("is", "text", "value", "key", "to", "event", "ms", "name") if k in step}}
        out.append(rec)
        if status != "passed":
            rec["result"] = "skipped"
            continue
        limit = min(float(step.get("within", 3)), tab.timeout)
        try:
            if word == "shot":
                if folder is not None:
                    name = "%s-%s.%s" % (prefix, step["shot"], "jpg" if kind == "jpeg" else "png")
                    tab.shot(folder / name, step.get("full", False), kind)
                    rec["picture"] = name
                rec["result"] = "done"
            elif word == "do":
                act(tab, step, limit)
                rec["result"] = "done"
            else:
                end = time.monotonic() + (0.3 if tab.clock else limit)
                while True:
                    held, seen = look(tab, step)
                    if held or time.monotonic() > end:
                        break
                    tab.page.wait_for_timeout(50) if not tab.clock else time.sleep(0.05)
                rec.update(result="passed" if held else "failed", seen=seen)
        except Wrong:
            raise
        except Exception as e:
            text = str(e)
            if word == "expect":
                rec.update(result="failed", seen=text.split("\n")[0][:200])
            else:
                try:
                    n_found = tab.find(step["target"]).count() if "target" in step else 1
                except Exception:
                    n_found = 0
                why = "no element fits" if n_found == 0 else "%d elements fit, so it is not clear which one is meant" % n_found if n_found > 1 else \
                      "something else lies on top of it" if "intercepts pointer events" in text else "it is disabled" if "not enabled" in text else "it is not visible" if "not visible" in text else text.split("\n")[0][:200]
                rec.update(result="failed", seen=why)
        if rec["result"] == "failed":
            status = "failed"
            if folder is not None:
                name = "%s-failed-at-%d.%s" % (prefix, n, "jpg" if kind == "jpeg" else "png")
                try:
                    tab.shot(folder / name, kind=kind)
                    rec["picture"] = name
                except Exception:
                    pass
    return out, status


# ---------------------------------------------------------------- a whole run

def problems_of(tab, opened):
    """What went wrong without anybody clicking."""
    out = {"console_errors": tab.console[:], "page_errors": tab.errors[:], "failed_files": tab.source.failed[:], "refused": tab.source.blocked[:]}
    out["fault"] = opened or ("the page crashed" if tab.crashed else "")
    return out


def bad(p):
    return bool(p["fault"] or p["console_errors"] or p["page_errors"] or p["failed_files"] or p["refused"])


def run(browser, source, views, scenarios, folder, theme="light", locale="en-US", scale=None, reduced=False, timeout=10.0, kind="png", ready=None):
    """The pages and scenarios as records."""
    pages, done = [], []
    settings = dict(theme=theme, locale=locale, scale=scale, reduced=reduced, timeout=timeout)
    for v in views:
        tab = Tab(browser, source, v, **settings)
        try:
            opened = tab.open() or tab.wait_for(ready)
            rec = {"view": v["name"], "width": v["width"], "height": v["height"], "loaded": not opened, "rendered": False}
            if not opened:
                rec.update(blank=tab.page.evaluate(BLANK), document=tab.page.evaluate(SIZE))
                rec["rendered"] = not rec["blank"]
                name = "%s.%s" % (v["name"], "jpg" if kind == "jpeg" else "png")
                tab.shot(folder / name, kind=kind)
                rec["picture"] = name
                if rec["document"]["height"] > v["height"] + 1:
                    tab.shot(folder / ("full-" + name), True, kind)
                    rec["whole_page"] = "full-" + name
            rec.update(problems_of(tab, opened))
            rec["status"] = "failed" if bad(rec) or rec.get("blank") else "passed"
        except Exception as e:
            rec = {"view": v["name"], "width": v["width"], "height": v["height"], "loaded": False, "rendered": False, "status": "blocked", "fault": str(e).split("\n")[0][:300]}
        finally:
            tab.close()
        pages.append(rec)
    for s in scenarios:
        wanted = s.get("views")
        for v in views:
            rec = {"scenario": s["id"], "title": s.get("title", ""), "view": v["name"]}
            done.append(rec)
            if wanted and v["name"] not in wanted:
                rec.update(status="skipped", reason="made for: %s" % ", ".join(wanted), steps=[])
                continue
            tab = Tab(browser, source, v, clock=bool(s.get("clock")), **settings)
            try:
                opened = tab.open(s.get("start", ""))
                if opened:
                    rec.update(status="blocked", reason=opened, steps=[])
                    continue
                steps, status = carry_out(tab, s["steps"], folder, "%s-%s" % (s["id"], v["name"]), kind)
                p = problems_of(tab, "")
                rec.update(steps=steps, status="failed" if bad(p) and not s.get("errors_expected") else status, **{k: x for k, x in p.items() if x})
            except Wrong:
                raise
            except Exception as e:
                rec.update(status="blocked", reason=str(e).split("\n")[0][:300], steps=rec.get("steps", []))
            finally:
                tab.close()
    return pages, done


def levels(pages, done):
    """How far the evidence goes. Every line stands for itself; none follows from another."""
    steps = [x for s in done for x in s.get("steps", [])]
    checks = [x for x in steps if "expect" in x]
    acts = [x for x in steps if "do" in x]
    part = lambda ok, of: "none asked for" if not of else "no" if not ok else "yes" if ok == of else "%d of %d" % (ok, of)
    return {"code executed": part(sum(p["loaded"] for p in pages), len(pages)), "page rendered": part(sum(p["rendered"] for p in pages), len(pages)),
            "actions carried out": part(sum(x["result"] == "done" for x in acts), len(acts)), "expected results seen": part(sum(x["result"] == "passed" for x in checks), len(checks)),
            "look reviewed": "no: this script does not judge it", "approved by a person": "no: this script cannot say so"}


def overall(pages, done):
    words = [x["status"] for x in pages + done]
    if "failed" in words:
        return "failed"
    if not words or all(w == "blocked" for w in words):
        return "blocked"
    never = {d["scenario"] for d in done} - {d["scenario"] for d in done if d["status"] != "skipped"}       # made for views that were not asked for
    return "partial" if "blocked" in words or never else "passed"


def limits(done, theme):
    out = ["One browser engine, Chromium. Other browsers, real devices and assistive technology were not used.", "Sizes are CSS pixels of a window, not the size of a device."]
    if not done:
        out.append("No scenario was run: that the page comes up says nothing about what its controls do.")
    for s in done:
        steps, last = s.get("steps", []), None
        for x in steps:
            last = x if "do" in x and x["do"] not in ("advance",) else None if "expect" in x else last
        if last:
            out.append("%s, %s: after the last action (%s) nothing was expected, so its effect is not verified." % (s["scenario"], s["view"], last["do"]))
    return out


def evidence(source, about, pages, done, asked):
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    status = overall(pages, done)
    digest = source.digest()
    return {"format": FORMAT, "run": "%s-%s" % (now.strftime("%Y%m%dT%H%M%SZ"), (digest or hashlib.sha256(source.address.encode()).hexdigest())[:8]),
            "page": source.name, "digest": digest, "files": dict(sorted(source.used.items())), "time": now.isoformat().replace("+00:00", "Z"),
            "runtime": {"browser": about["name"], "browser_version": about["version"], "browser_sandbox": about["sandbox"], "python": platform.python_version(), "system": platform.system()},
            "settings": asked, "status": status, "levels": levels(pages, done), "pages": pages, "scenarios": done, "not_verified": limits(done, asked["theme"])}


def text_of(e):
    out = ["%s: %s" % (e["page"], e["status"].upper())]
    for p in e["pages"]:
        size = p.get("document") or {}
        out.append("  %-9s %s %dx%d%s" % (p["status"], p["view"], p["width"], p["height"], ", page is %dx%d" % (size["width"], size["height"]) if size else ""))
        out += ["            " + x for x in ([p["fault"]] if p.get("fault") else []) + (["the page is empty"] if p.get("blank") else []) + ["error: " + x for x in p.get("page_errors", []) + p.get("console_errors", [])]
                + ["missing: %(address)s (%(reason)s)" % x for x in p.get("failed_files", [])] + ["refused: %(address)s (%(reason)s)" % x for x in p.get("refused", [])]]
    for s in e["scenarios"]:
        out.append("  %-9s %s, %s%s" % (s["status"], s["scenario"], s["view"], ": " + s["reason"] if s.get("reason") else ""))
        out += ["            step %d, %s %s%s: seen: %s" % (x["step"], x.get("do") or x.get("expect"), x.get("target", ""), " = %r" % x["is"] if "is" in x else "", x.get("seen")) for x in s.get("steps", []) if x.get("result") == "failed"]
        out += ["            error: " + x for x in s.get("page_errors", []) + s.get("console_errors", [])] + ["            missing: %(address)s (%(reason)s)" % x for x in s.get("failed_files", [])]
        out += ["            refused: %(address)s (%(reason)s)" % x for x in s.get("refused", [])]
    out += ["  %s: %s" % x for x in e["levels"].items()]
    return "\n".join(out)


def prepare(folder):
    """An empty folder for the results. A folder with other things in it is left alone."""
    folder = pathlib.Path(folder)
    if folder.exists() and any(folder.iterdir()) and not (folder / "run.json").exists() and not (folder / "report.json").exists():
        raise Wrong("%s holds other files; name a new folder for the results" % folder)
    if folder.exists():
        for f in folder.iterdir():
            if f.is_file() and (f.suffix in (".png", ".jpg") or f.name in ("run.json", "report.json", "report.md")):
                f.unlink()
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--view", action="append", default=[])
    ap.add_argument("--scenarios")
    ap.add_argument("--ready")
    ap.add_argument("--only", action="append", default=[])
    ap.add_argument("--theme", choices=("light", "dark"), default="light")
    ap.add_argument("--locale", default="en-US")
    ap.add_argument("--scale", type=float)
    ap.add_argument("--reduced-motion", action="store_true")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--out", default="page-run")
    ap.add_argument("--format", choices=("png", "jpeg"), default="png")
    ap.add_argument("--profiles-file")
    ap.add_argument("--authorized", action="append", default=[])
    ap.add_argument("--allow-origin", action="append", default=[])
    a = ap.parse_args(argv)
    scratch = tempfile.mkdtemp(prefix="page-run-")
    try:
        if not 0.5 <= a.timeout <= 120:
            raise Wrong("the time limit has to be between 0.5 and 120 seconds")
        if a.scale is not None and not 0.5 <= a.scale <= 4:
            raise Wrong("the scale has to be between 0.5 and 4")
        known = read_profiles(a.profiles_file)
        views = [view(n, known) for part in a.view or ["desktop"] for n in part.split(",") if n.strip()]
        source = Source(a.page, a.authorized, a.allow_origin)
        scenarios = read_scenarios(a.scenarios) if a.scenarios else []
        ready = a.ready or (json.loads(pathlib.Path(a.scenarios).read_text(encoding="utf-8")).get("ready") if a.scenarios else None)
        if a.only:
            if set(a.only) - {s["id"] for s in scenarios}:
                raise Wrong("no such scenario: %s" % ", ".join(sorted(set(a.only) - {s["id"] for s in scenarios})))
            scenarios = [s for s in scenarios if s["id"] in a.only]
        folder = prepare(a.out)
        asked = {"views": [v["name"] for v in views], "theme": a.theme, "locale": a.locale, "scale": a.scale, "reduced_motion": a.reduced_motion, "timeout": a.timeout,
                 "scenarios": pathlib.Path(a.scenarios).name if a.scenarios else None}
        try:
            with Browser() as b:
                pages, done = run(b, source, views, scenarios, pathlib.Path(scratch), a.theme, a.locale, a.scale, a.reduced_motion, a.timeout, a.format, ready)
                e = evidence(source, b.about, pages, done, asked)
        except Unavailable as why:
            e = {"format": FORMAT, "page": source.name, "status": "unverified", "reason": str(why), "settings": asked, "pages": [], "scenarios": [],
                 "levels": {k: "no" for k in ("code executed", "page rendered", "actions carried out", "expected results seen", "look reviewed", "approved by a person")},
                 "not_verified": ["Nothing was opened, run or seen."]}
            (folder / "run.json").write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print("%s: UNVERIFIED. %s. Nothing was opened, run or seen.\nTo change that: pip install playwright, then playwright install chromium." % (source.name, str(why)[0].upper() + str(why)[1:]))
            return 3
        for f in pathlib.Path(scratch).iterdir():
            shutil.move(str(f), str(folder / f.name))
        (folder / "run.json").write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(text_of(e) + "\n  written: %s" % (folder / "run.json"))
        return 0 if e["status"] == "passed" else 1
    except Wrong as why:
        print("cannot run: %s" % why, file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
```

---

## File: `scripts/profiles.json`

```json
{
 "about": "Window sizes to look at a page. They are examples to test with, not a standard and not the size of any device. Sizes are CSS pixels and say nothing about millimetres. Another file with the same form can be given with --profiles-file.",
 "profiles": {
  "wide": {"width": 1920, "height": 1080},
  "desktop": {"width": 1440, "height": 900},
  "laptop": {"width": 1280, "height": 800},
  "tablet-landscape": {"width": 1024, "height": 768, "touch": true},
  "tablet": {"width": 768, "height": 1024, "touch": true},
  "mobile": {"width": 390, "height": 844, "scale": 2, "touch": true},
  "small-mobile": {"width": 320, "height": 640, "scale": 2, "touch": true}
 }
}
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
