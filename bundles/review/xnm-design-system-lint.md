# xnm-design-system-lint

> Check a Figma file against its design system. Use to find where a file departs from the system. Not for whether layers are built so that others can edit them (xnm-figma-production), geometry defects such as misalignment and clipping (xnm-ui-pixel-qa), whether the design looks right by visual principles (xnm-visual-design-review), comparing a build with the design (xnm-design-build-parity) or designing the token set (xnm-design-tokens).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design System Lint

Use when the user wants to check whether a Figma file uses the design system correctly, find hard-coded values, missing component states, missing light/dark modes, or a file that does not follow the naming convention (a precondition for the other audit skills to run).

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-design-system-lint.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- A Figma link with `node-id` (the screens page) and the library file link if separate.
- The team's naming convention if any; otherwise the defaults below.
- Platform: mobile app / web / embedded display (affects touch target and text size thresholds).

## Process
1. `get_metadata` for the layer tree; `get_variable_defs` for tokens; the Figma library tools to see which libraries are in use.
2. To read detailed properties (whether a fill is bound to a variable, text style, instance or detached, variant properties): use the Figma write tool in **read-only** fashion (load its guidance first). Go page by page and limit the nodes per call: an answer over about 64 000 bytes is lost as a whole. `get_variable_defs` shows one mode only. With `xnm-figma-production` at hand, its `figma_read.js` and `figma_qa.py` give colours and texts outside the system, detached parts and what was changed by hand on an instance; `figma_variables.js` of `xnm-design-tokens` gives all variables with their modes.
3. Run the checks, group by rule and by component, report.
4. If the user wants fixes applied (for example re-binding hard-coded colours to the nearest variable): list the planned changes, wait for consent, fix in small batches, report back.

A running page measured against the palette, type scale and distances of the project: `xnm-browser-check`, as far as `checks.md` in its references lists checks against a project's own scales; what it finds is sorted by the same page. Not run is "not checked".

**No finding:** colours of a logo, a picture, a map or of content that is itself a colour; an exception that was agreed, with its reason and end (list it apart). **Certain or likely** stands at each finding: a value next to a token is likely a slip, not certainly. Pages that could not be read are "not checked". DS-16 to DS-18 by script, and what a repair touches: `system_map.py` with `analysis.md` in the references of `xnm-design-system-governance`. The system itself, across files, and whether a departure is a fault of the system, of its use, or allowed: `audit-and-health.md` in the references of `xnm-design-system-governance`.

## Checks
| Code | Check | Level |
|---|---|---|
| DS-01 | Hard-coded fill/stroke colour, not bound to a variable/style | m (M for a warning colour) |
| DS-02 | Text not using a text style / size variable | m |
| DS-03 | Spacing, radius, size outside the token scale | m |
| DS-04 | An instance detached or overridden so it no longer updates from the library | M |
| DS-05 | Variables have every required mode (Light/Dark, or the product's own modes); no empty values | M |
| DS-06 | Text/background token pairs meet the contrast threshold in every mode and contrast setting the product has (≥4.5:1 text, ≥3:1 for large text from 24 px, or 18.66 px bold, and for UI, WCAG 2.2 AA; disabled controls and logos are exempt; an industry pack may set a stricter one) | M |
| DS-07 | Each component has the states its kind and input method need, not every state in the list: a static indicator needs none beyond default; a button needs default, pressed, focused, disabled (and loading if it starts something slow; hover where a pointer is used); a selectable item adds selected; an input adds error | M |
| DS-08 | A clearly visible focus state for keyboard / D-pad / switch control | M |
| DS-09 | Component touch targets meet the platform's threshold: iOS 44 pt; Android 48 dp; web ≥24 CSS px (WCAG 2.2, 2.5.8; smaller ones pass there with enough space around, inside a sentence, or drawn by the browser: then no finding of the standard, at most one of the team's own rule) | M |
| DS-10 | Icons from the shared set, at grid sizes | m |
| DS-11 | Status and warning symbols use the standard component, not a free redraw | M |
| DS-12 | Frame names start with the ScreenID (`MED-020 Now Playing`) | m (blocks automatic tracing) |
| DS-13 | Text layers showing translatable strings are named after the StringID | m (blocks translation checks) |
| DS-14 | Default layer names (`Frame 123`, `Rectangle 4`) in screens handed to dev | m |
| DS-15 | Auto layout on components holding text, so they grow in translation | M |
| DS-16 | Duplicate components for one function (two different primary buttons) | m |
| DS-17 | A token used against its role, also when the colour is right today: a text role on a fill, a border role as a background, a status colour as decoration, a primitive although a role exists | m (M where it misleads or breaks a mode) |
| DS-18 | The same change by hand on several instances, or several detached copies of one part: a need the part does not meet | m |

## Proposed default conventions (if the team has none)
- Pages: `00 Cover`, `01 Flows`, `10 <Feature>`…, `90 Archive`.
- Screen frames: `<ScreenID> <Name> / <State> / <Mode>`, for example `MED-020 Now Playing / Error / Dark`.
- Variables: `color/<role>/<variant>` (for example `color/text/primary`, `color/status/critical`), modes `Light`, `Dark`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Finding | "Some colours are off." | "Frame 123 (node 9:14): fill #0B57D1 is not bound to a variable; nearest token `color/primary` is #0B57D0." |
| Scope | "The file is inconsistent." | "14 of 212 text layers use no text style; listed by node." |
| State | "Button states missing." | "Button/Primary has default and pressed; no focused, disabled or loading variant." |
| Naming | "Bad layer names." | "37 layers named 'Frame n' or 'Rectangle n' inside components; convention is role/name." |
| Fix | "Fix the tokens." | "Bind to `color/primary`; if #0B57D1 is intended, add it as a token first." |

## Output
```
# Design System Lint – <file> – <date>
Nodes scanned: <n> · Instances: <n> (detached <n>) · Hard-coded values: colour <n>, text <n>, spacing <n>
Ready for automatic audits: ScreenID <x%> · StringID <x%>
## Findings by rule (grouped, with 5 example nodes per group)
## Components missing states (component × state table)
## Token pairs failing contrast (per mode)
## Proposed bulk fixes (need approval)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
