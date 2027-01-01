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

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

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

## File: `scripts/checks.json`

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

## File: `scripts/profiles.json`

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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
