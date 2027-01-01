# xnm-accessibility-review

> Accessibility review of an app or web design, or of a live page, against WCAG 2.2 level A and AA; also accessibility notes for developers. Use for a dedicated pass or before an accessibility statement. Not for the short accessibility screen inside a full audit (xnm-mobile-app-audit or xnm-web-audit) or a quick measured scan (xnm-browser-check).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Accessibility Review

Use when accessibility is the question. A design review catches a large share of problems early and cheaply, and cannot catch all of them: some only show in code, with a screen reader, or with a person who relies on one. The report keeps the two apart.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-accessibility-review.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step; in the user's language and form. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels are the same for every reader.
- **The user picks the depth,** in any words. None named and the job is a screen, a flow, a document or more: first one question to click (`AskUserQuestion`, else A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state, source. Say what each leaves out and advise one: deep where an error harms people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. Take your own advice without asking for one element (quick), at "you choose", or with nobody there; a depth handed over holds. Risks get a close look at every depth.
- **Short:** say each thing once, and add no content nobody asked for. The template is for a report (asked for, shared, or due as a page), without empty parts or the work done.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `audit`: the form of the same result, with nothing added for it; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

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
The 39 checks cover the level A and AA criteria that a design or a rendered page can show. Criteria that need the code or assistive technology to judge are listed under "What a design review cannot settle".
Level: C blocks a task for some users, M makes it hard, m is a lesser barrier. Best practice: a problem that breaks no level A or AA criterion; name the related criterion, or write "none". WCAG criterion in brackets.

### Perceivable
| Code | Check | Level |
|---|---|---|
| AX-01 | Text contrast at least 4.5:1, large text 3:1 (1.4.3) | M |
| AX-02 | Interface components, focus indicators and meaningful graphics at least 3:1 against adjacent colours (1.4.11) | M |
| AX-03 | Information is never carried by colour alone: errors, status, links in text, charts (1.4.1) | M |
| AX-04 | Every meaningful image, icon and chart has a text alternative specified; decorative ones are marked as such (1.1.1) | M |
| AX-05 | Video has captions, and audio description for what only the picture shows; audio has a transcript; nothing plays sound automatically without a control (1.2.1 to 1.2.5, 1.4.2) | M |
| AX-06 | Headings, lists, tables and regions are identified so that structure does not depend on appearance (1.3.1) | M |
| AX-07 | The reading and focus order is specified and matches the visual order (1.3.2, 2.4.3) | M |
| AX-08 | Text can grow to 200% and the layout reflows at 320 CSS px without loss or two-way scrolling (1.4.4, 1.4.10) | M |
| AX-09 | Content works in both orientations unless one is essential (1.3.4) | m |
| AX-28 | Fields that collect personal data are specified with their purpose (name, email, address, payment), so that browsers and assistive technology can fill them (1.3.5) | M |
| AX-29 | Text is real text, not a picture of text, except logos (1.4.5) | M |
| AX-30 | Nothing is lost or clipped when users raise line height to 1.5, paragraph spacing to 2 times the font size, letter spacing to 0.12 and word spacing to 0.16 times the font size (1.4.12) | M |
| AX-31 | Content that appears on hover or focus (tooltips, menus) can be dismissed, can be hovered itself, and stays until dismissed (1.4.13) | M |
| AX-37 | Instructions do not rest on shape, colour, size, place or sound alone ("press the round button on the right"): the name of the control is there too (1.3.3) | M |

### Operable
| Code | Check | Level |
|---|---|---|
| AX-10 | Everything can be done with a keyboard or equivalent; no trap (2.1.1, 2.1.2) | C |
| AX-11 | A visible focus indicator on every interactive element, not hidden by sticky headers or banners (2.4.7, 2.4.11) | M |
| AX-12 | Targets at least 24 × 24 CSS px, or the platform's larger minimum on touch (2.5.8) | M |
| AX-13 | Any action done by dragging or by a multi-point or path gesture has a single-pointer alternative (2.5.7, 2.5.1) | M |
| AX-14 | Time limits can be extended or turned off; moving content can be paused (2.2.1, 2.2.2) | M |
| AX-15 | Nothing flashes more than three times a second (2.3.1). Recommended beyond level AA: motion triggered by interaction can be reduced (2.3.3, level AAA) | C for flashing |
| AX-16 | Pages have titles, links say where they go, and there is a way to skip repeated blocks (2.4.1, 2.4.2, 2.4.4) | M |
| AX-32 | More than one way to reach a page: navigation plus search, a site map or links, except for steps of a process (2.4.5) | M |
| AX-33 | Headings and labels describe the topic or purpose of what follows (2.4.6) | M |
| AX-34 | The visible text of a control is contained in its accessible name, so that speech users can say what they see (2.5.3) | M |
| AX-35 | Anything triggered by moving or shaking the device also has an on-screen control, and the motion trigger can be turned off (2.5.4) | M |
| AX-38 | A shortcut of one letter, digit, punctuation mark or symbol can be turned off or changed to a combination with a key such as Ctrl, or works only while its component has the focus (2.1.4) | M |
| AX-39 | A press with one pointer acts on release, so that moving away cancels it, or the action can be undone; acting on the press itself only where that is essential (2.5.2) | M |

### Understandable
| Code | Check | Level |
|---|---|---|
| AX-17 | Every input has a visible, persistent label; placeholder text is not the label (3.3.2) | M |
| AX-18 | Errors are identified in text, next to the field, with how to fix them (3.3.1, 3.3.3) | M |
| AX-19 | Information already given is not asked for again in the same process (3.3.7) | m |
| AX-20 | Sign-in does not depend on a memory or puzzle test; paste and password managers work (3.3.8) | M |
| AX-21 | Navigation and help appear in the same place and order across screens (3.2.3, 3.2.6) | m |
| AX-22 | Nothing changes context unexpectedly on focus or input (3.2.1, 3.2.2) | M |
| AX-36 | Components with the same function are identified the same way everywhere: same label, same icon, same text alternative (3.2.4) | M |
| AX-23 | Legal, financial or data-changing submissions can be reviewed, corrected or reversed (3.3.4) | M |
| AX-24 | The language is plain; the language of the page and of passages in another language is specified (3.1.1, 3.1.2) | m |

### Robust and specified for build
| Code | Check | Level |
|---|---|---|
| AX-25 | Each custom component has its name, role, states and keyboard behaviour specified for developers (4.1.2) | M |
| AX-26 | Status messages (saved, error, results loaded) are specified to be announced without moving focus (4.1.3) | M |
| AX-27 | The design system's components carry these specifications once, so screens inherit them | m |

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
3. **Order by who is stopped.** First what ends the task for somebody, then what misleads, then what slows down. Give minutes for each step, and the line after which the work can stop and the page be released. Before that line: everything somebody complained of and everything that hides the focus or the text; a clear failure that one line of style repairs goes early too. After a big step say what to do if it is not finished in time.
4. **Each step stands alone:** the place, whole code to put there, and how to see in half a minute that it works. Whole functions or whole elements with their old first line named, not lines to hunt for; no step changes what an earlier step put in. It needs nothing from a later step, and its check was done with this step and those before it only. Something urgent that repeats stops as soon as the person has come to it, by whatever way. One way for each job: one status area, in the page from the start and outside what gets hidden; one announcement for one action, by the focus or by the status area, never both.
5. **The browser's own parts first:** `button`, `dialog` with `showModal()` (catch its `cancel` where Escape may lose work), real radio buttons and checkboxes, a `form` so that Enter sends, `fieldset`. A list one types into and roles such as `combobox` only when nothing native does it, then with all their keys.
6. **When the focused thing goes away** (deleted, filtered out, replaced by a refresh, closed), say where the focus lands: the way to undo, else the next one, else the heading. Also for the small ones: a chip, a tag, a row, the last one. What was removed by mistake comes back one by one, not only the last, at the place where it was; what ran for it in the background stops, and starts again if it returns. Focus set by the script opens no list and covers no button. A refresh never takes the focus, the place or what was typed.
7. **Put the repairs in and do the whole task again** with the keys, at 320 px, and look at it: nothing moved together or lost its border. Room for a bar or player that covers something is taken from its real height, also with larger text, not from a guess; a message that follows typing waits for a pause. Say what was run and what was not; a screen reader stays to be tried.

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

## File: `references/channel-audits.md`

# Overlap with the channel audits
`xnm-web-audit` (group `A11Y`) and `xnm-mobile-app-audit` (part of group `PLAT`) carry a short accessibility screen. When this skill runs on the same screens, those checks are not run a second time: report the problem once, under the `AX` code, and cite the audit's code only if a report from that audit already exists.

| This skill | `xnm-web-audit` | `xnm-mobile-app-audit` |
|---|---|---|
| AX-01, AX-02 | A11Y-01 | PLAT-02 |
| AX-03, AX-04 | A11Y-05 | – |
| AX-05 | A11Y-09 | – |
| AX-08 | A11Y-10 | PLAT-03 |
| AX-11 | A11Y-03 | – |
| AX-12 | A11Y-02 | PLAT-01 |
| AX-13 | A11Y-04 | PLAT-06 |
| AX-17 | A11Y-06, WFM-02 | FRM-01 |
| AX-18, AX-19 | A11Y-06 | – |
| AX-20 | A11Y-07 | PLAT-05 |
| AX-21 | A11Y-08 | – |

---

## File: `references/notes-for-developers.md`

# Accessibility notes for developers

What a team needs to build a screen without asking back. Below: **Which pattern**, **Where the focus goes**, **Trying it with a screen reader**; read only the part in question.

First what the design itself has to change, then per part, native elements before ARIA:
- **Each control:** element or role, name (with the row or person it acts on), states, keys, what is announced and in which words. An `aria-label` hides the visible text, also when that changes ("Saving…"). Composite parts (combobox, tabs, menu, grid): one named pattern each, chosen below.
- **Focus** whenever something opens, closes, loads or disappears. Never lost to the top of the page.
- **Announcements:** one status region, there from the start; a dialog needs its own, since the page behind is inert. One message for an action, none for every row that loads.
- **Unavailable:** the reason as text in place, not on hover.
- **Messages with an action** (Undo) stay until closed, or the action is also elsewhere.
- **Selection:** what "all" covers, the mixed state, how the keyboard gets from the rows to the actions.
- End with what to test: keyboard, 200 % and 320 px, a named screen reader with its browser.

## Which pattern
Choose by what the person does, not by how it looks. A native element that does it comes first. A role is a promise: whoever hears "menu" or "grid" expects its keys, and one without them is worse than plain buttons. Name the pattern in the note and link it; its keys stand there and are not copied: ARIA Authoring Practices, https://www.w3.org/WAI/ARIA/apg/patterns/ (*Judgement* of a working group, no requirement of WCAG).

| The person | Take | Not |
|---|---|---|
| goes to other pages, also from a bar whose groups open | links; the group is a button that shows and hides a list of links (disclosure) | menu: it promises the keys of a desktop program |
| starts one of several commands on a thing | menu button | for choosing a value: it has none to read out and cannot be required |
| chooses one of a few fixed values | radio buttons or the native select | a rebuilt select, unless the native one cannot do what is needed |
| finds one of many by typing | combobox. Say whether free text is allowed, when the list opens, what Escape keeps | a select with a search box inside that nobody announces |
| chooses several of many | search field, list of checkboxes, the chosen ones as a list with a remove button each | a list in which a key must be held down |
| chooses from entries that hold buttons or links | plain list with these controls, or grid | listbox: an entry is read as one text, its controls cannot be reached |
| reads data, sorts, uses a button in a row | table | grid: every cell then needs the arrow keys |
| works from cell to cell | grid; treegrid if rows also open into rows | a table with a field in every cell, when rows are many: Tab never ends |
| opens levels to read or go on | nested lists with disclosure buttons | tree: only for choosing and handling, as in a file manager |
| changes between views of one thing | tabs. They open on arrow keys only if the view is there at once, else on Enter | for steps, or for pages with an address: links |
| must settle something first | modal dialog, page behind inert | modal in name only: it hides from a screen reader what others still use |
| looks at or sets something small and goes on | disclosure, or a dialog that is not modal | tooltip: nothing in it can be pressed |
| enters a date | field to type in, with a button that opens the calendar | calendar only |
| reads on and on | "Load more" button | loading while scrolling, unless as a feed and with the footer in reach |

Two rows fit: take the one with fewer keys to learn. None fits: put it together from plain buttons, fields and headings before inventing keys. Table or grid in detail: `data-tables.md` of `xnm-data-visualization-design`; which control in a form: `controls.md` of `xnm-form-design`.

## Where the focus goes
Write a target for every event of the screen. In this order: the same control, if it is still there and still makes sense · what took its place · the neighbour · the heading of the group.

| Event | Focus |
|---|---|
| dialog opens | first field. Long text: its title. Cannot be undone: the harmless button |
| dialog closes | what opened it. That is gone, or the task goes on elsewhere (row created): there |
| entry deleted or moved away | the neighbour, on its name or link and not on its Delete button, where a second Enter deletes again. Order: `after-the-action.md` of `xnm-interaction-flow-design` |
| undo | the entry that came back |
| "Load more" pressed | first new entry |
| more loads by itself; filter, sort, search while typing | stays; the number is announced |
| button works or becomes unavailable after the press | stays on it: `aria-disabled` and no second effect, since `disabled` can throw the focus out |
| value edited in place, saved or cancelled | back to the value or its Edit button |
| entry moved up or down | stays on it; the new position is announced |
| next step or view without a new page | its heading; the title of the page changes too |
| sending with errors | `form-cases.md` of `xnm-form-design` |
| the part in use is taken away from outside | as for deleted, and say why |
| message appears | stays |

A heading that takes the focus only this way gets `tabindex="-1"`. The target is on screen and not under a fixed bar. Next or previous neighbour is argued about; the same one everywhere counts more. *Judgement* throughout, after the Authoring Practices, https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/ ; what fails WCAG 2.2 is an order that loses meaning or use (2.4.3), a trap (2.1.2) and a focus not seen or covered (2.4.7, 2.4.11).

## Trying it with a screen reader
For a designer, on a build or an HTML prototype; pictures that can be clicked through show nothing here. Not run: hand over the script and say so, never as passed.

**With what:** one on a computer, one on a phone, those of the users if known. Free: NVDA with Chrome or Firefox (Windows), VoiceOver with Safari (Mac, iPhone), TalkBack with Chrome (Android). JAWS is widely used and costs money. Note the versions.

| | Next | Press | Headings | Stop talking |
|---|---|---|---|---|
| NVDA | Down; Tab for controls | Enter, Space | H; list: NVDA+F7 | Ctrl |
| VoiceOver, Mac (VO = Ctrl+Option) | VO+Right; Tab for controls | VO+Space | VO+Cmd+H; list: VO+U | Ctrl |
| iPhone | swipe right | double tap | turn two fingers to "Headings", then swipe down | tap with two fingers |
| TalkBack | swipe right | double tap | swipe up then down to "Headings", then swipe down | tap with two fingers |

**Turning it off comes first,** before anybody is stuck: NVDA Insert+Q · Mac Cmd+F5 · iPhone three presses on the side button, set beforehand under Accessibility Shortcut · TalkBack both volume keys held for three seconds, the shortcut switched on beforehand.

1. **Write first what should be heard,** for each complex part: name, role, value, state, and the words after the action. Without it everything sounds plausible.
2. **List the headings.** Do they alone tell what the page is and where the task is?
3. **Read from the top** without pressing anything: order, pictures, nothing twice, nothing silent.
4. **Do the main task looking away from the screen,** mouse put aside.
5. **At each complex part:** come to it, open, move, choose, open again and leave with Escape or the way back. Each time: do I know what it is, what is chosen, where I am now?
6. **Make it go wrong:** send it empty, find nothing, delete an entry, load more. Is it said, once, and where is the focus?
7. **The same task on the phone,** by swiping.

Record: step · expected · heard, word for word · where the focus was · reader, browser, versions. Another wording than expected is no fault; a name, state, result or way on that is missing is one. Fault in one reader only: name it, it may be the reader's; try a second before the code is bent to it.

It finds gross faults. Somebody who sees and has learned ten keys is not a user of a screen reader: that a designer got through proves nothing, and slowness is no finding. Sessions with people: `including-people.md` in the references of `xnm-discovery-plan`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
