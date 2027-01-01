---
name: xnm-accessibility-review
description: "Accessibility review of an app or web design, or of a live page, against WCAG 2.2 level A and AA; also accessibility notes for developers. Use for a dedicated pass or before an accessibility statement. Not for the short accessibility screen inside a full audit (xnm-mobile-app-audit or xnm-web-audit) or a quick measured scan (xnm-browser-check)."
user-invocable: false
---

# Accessibility Review

Use when accessibility is the question. A design review catches a large share of problems early and cheaply, and cannot catch all of them: some only show in code, with a screen reader, or with a person who relies on one. The report keeps the two apart.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-accessibility-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**More than a short answer is handed over as an HTML report, unasked,** kind `audit`, with nothing added for it, and its conclusion in three to five lines in the reply. Another place the user picked or named (a design file, Word, slides) holds instead, in the same order. **The order: overview (the answer, key figures, a picture), figures as charts, problems in short, only then the detail**, what next, the full list in an appendix. Never a row of findings first; a template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), look at it once. In the reply only: a question, one element, a quick look. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- Figma links with `node-id`, or a URL or build; the platform (web, iOS, Android).
- The conformance target (default: WCAG 2.2 level AA) and the markets, which decide the law that applies.
- The design system's tokens and components, if any.
- Whether annotations for developers exist (headings, labels, focus order).

## Process
1. Inventory screens and states (`get_metadata`, `get_screenshot`, `get_variable_defs`), including error, empty, loading and focus states.
2. Measure what can be measured by script: contrast of text and of interface components, target sizes, text sizes.
3. Go through the checks below per screen and per flow.
4. For a live page: keyboard walk-through, zoom to 200% and reflow at 320 CSS px, and automated checks where a tool is available; say which tool. Automated tools find only part of the problems.
5. Report every problem as a finding, then list what could not be judged because the material is missing.

## Checks
The 39 checks, AX-01 to AX-39 with level and WCAG criterion, stand in `references/checks.md`. **Read it before step 3 of every review and before a statement of what passed;** findings carry its codes, and packs name them. To repair a page that is there, start with "The page is there and somebody repairs it" below.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Contrast | "Low contrast on the form." | "Address form, hint text: #999999 on #FFFFFF = 2.8:1 at 14 px; needs 4.5:1 (AX-01)." |
| No criterion broken | "None found", and a remark below the table | A row: "Level: Best practice · Related criterion: none · Problem: … · Fix: …" |
| Verdict | "The page is WCAG compliant." | "32 of 39 checks passed on the design; 4 failed; 3 need the build and a screen reader." |
| Target size | "Buttons are small." | "Close icon: tappable frame 20 × 20 px, nothing else within 24 px? No: Share is 8 px away (AX-12)." |
| Colour alone | "Errors are red." | "An invalid field is marked only by a red border; no icon, no text (AX-03, AX-18)." |
| Unverifiable from design | "Focus order is wrong." | "No focus order is annotated; cannot be judged from the file. To test on the build." |
| Fix | "Make it accessible." | "Add a visible label above each field and move the hint below it." |

## The page is there and somebody repairs it
For a page, component or file with its code, and a developer with limited time. The answer is a list of repairs, not the report below; codes, counts and the table of findings stay out unless asked for.

1. **Use it before judging it,** in a browser (`xnm-browser-check`, or Playwright) or, without one, line by line through the script: Tab through the whole task; press, close, delete, fail, filter, let time pass, press twice. After each step: where is the focus, what does the status area say, what does the control now report? Most faults that block people only show here.
2. **Check what came with it.** Each line of a plan, a checker or a colleague: right, wrong, harmful or not urgent, in half a sentence. A repair that breaks something else is named.
3. **Order by who is stopped.** First what ends the task for somebody, then what misleads, then what slows down. Give minutes for each step, and the line after which the work can stop and the page be released.
4. **Each step stands alone:** the place, whole code to put there, and how to see in half a minute that it works. Whole functions or whole elements with their old first line named, not lines to hunt for; no step changes what an earlier step put in. It needs nothing from a later step, and its check was done with this step and those before it only. Something urgent that repeats stops as soon as the person has come to it, by whatever way. One way for each job: one status area, in the page from the start and outside what gets hidden; one announcement for one action, by the focus or by the status area, never both.
5. **The browser's own parts first:** `button`, `dialog` with `showModal()` (catch its `cancel` where Escape may lose work), real radio buttons and checkboxes, a `form` so that Enter sends, `fieldset`. A list one types into and roles such as `combobox` only when nothing native does it, then with all their keys.
6. **When the focused thing goes away** (deleted, filtered out, replaced by a refresh, closed), say where the focus lands: the way to undo, else the next one, else the heading. Also for the small ones: a chip, a tag, a row, the last one. Focus set by the script opens no list and covers no button. A refresh never takes the focus, the place or what was typed.
7. **Put the repairs in and do the whole task again** with the keys, at 320 px, and look at it: nothing moved together or lost its border. Say what was run and what was not; a screen reader stays to be tried.

No behaviour nobody asked for: each addition has to be tested in the same few hours.

On top, for whoever releases: can it go out as it is, who is shut out by what, and after which step it can.

## More, when it applies
- Asked for notes or annotations for developers, which pattern a complex part follows (combobox, menu, grid, tabs, dialog), where the focus goes, or how to try a screen reader; or AX-07, AX-25 or AX-26 fails: `references/notes-for-developers.md`.
- `xnm-web-audit` or `xnm-mobile-app-audit` runs on the same screens: `references/channel-audits.md`. A problem is reported once, under its `AX` code.

## What a design review cannot settle
List these for testing on the build: screen-reader output and announcements, real focus order, zoom and reflow in the browser, behaviour with voice control and switch access, captions' accuracy, and anything that depends on code. Recommend testing with people who use assistive technology; a review does not replace it. How to find them, hold the sessions and read the result: `including-people.md` in the references of `xnm-discovery-plan`.

## Every problem is a finding
- Every problem seen in the material is a row of the findings table, never a note, a remark or a list "worth improving".
- One fault, one row, also with several consequences: a field without a label has no name for a screen reader and no larger area to click. Two faults of one element are two rows.
- Leave out an observation when no user can be named for whom the fix changes anything.
- What breaks no requirement and no criterion of the standard has the level **Best practice**, is counted apart and never called a failure of the standard.
- Order: failures of the standard by level, Best practice last. An order the user prescribes comes first; the rows of one item then follow this one.
- "None found" stands for an item only when nothing about it appears anywhere else in the report.
- **To verify** is for material that is missing or cannot be read. The material is there and lacks the required element: report the gap with its level.
- A table the user prescribes takes every finding; a level or verification without a column goes into the text of the row.

## Rules
- Contrast and sizes are reported as measured values with the colours and nodes; estimates are labelled.
- "Conforms to WCAG" is never concluded from a design review. Report what was checked, what failed, and what remains to test.
- Legal exposure is raised as a risk for legal to confirm, with the market.

## Output
```
# Accessibility review – <scope> – <date>
Target: WCAG 2.2 AA · Platform · Source (Figma / URL) · Tools used
Summary: C · M · m · Best practice · Checked <n> of 39 · Could not judge <n>
## Top issues by impact on users
## Findings
| # | Code | WCAG | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## Annotations missing for developers
## To test on the build and with assistive technology
## Risks for legal to confirm
```

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
