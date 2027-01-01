# xnm-mobile-app-audit

> Checklist audit of an iOS or Android app design. Use to review an app before handover or release. Not for websites (xnm-web-audit), a principle-based review (xnm-heuristic-evaluation) or a full accessibility review (xnm-accessibility-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Mobile App Audit

Use when reviewing the design of an **iOS/Android app**. For websites use `xnm-web-audit`.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-mobile-app-audit.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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

## Principles
1. Each finding has evidence (node-id, measured value, Excel row, REQ-ID). Missing data → `TO VERIFY`.
2. State `Measured` or `Inferred`.
3. The brand's guideline / design system takes precedence over the default thresholds.
4. Do not write to Figma before approval.
5. Legal matters are stated only as risks for legal to confirm, never as a finding of violation.

## Inputs
- Figma UX/UI links with `node-id`; platform (iOS, Android, both); market (EU, US, China…); industry.
- Translation Excel (`StringID | ScreenID | <languages> | MaxChars`), Word specs with REQ-IDs.
- The actions whose result is not instant (a server, a device or a third party must answer), and their real latency if known.

## Process
1. Inventory through Figma MCP: `get_metadata` → `get_screenshot` → `get_variable_defs`. Group screens by flow: first run and sign-in, home and navigation, core tasks, forms, transactions if any, settings and privacy, notifications.
2. Read the Excel/Word with pandas, python-docx.
3. Check against the rule set, then the industry pack's groups; measurements by script (contrast, touch targets, string length).
4. Merge, rate, report in the template; ask before writing annotations / creating tickets.

## Rule set
C = Critical, M = Major, m = Minor. Groups and codes not listed here are defined by industry packs.

### ONB – First run, sign-up and sign-in
| Code | Check | Level |
|---|---|---|
| ONB-01 | The first screens show what the app is for; the user can reach its value before or without a long tour | m |
| ONB-02 | Sign-up asks only for what the first task needs; anything else is asked later, at the moment of need | M |
| ONB-03 | An account is required only where the task needs one; browsing or trying first is possible where the product allows | M |
| ONB-04 | Sign-in offers the platform's own methods (passkey, biometrics, system sign-in) and a working way to recover access | M |
| ONB-05 | A returning user lands where they left off, or on their main task, not on the tour again | m |
| ONB-06 | Verification steps (email, phone) say what was sent, where, how long it lasts and how to get another | M |

### MNV – Navigation
| Code | Check | Level |
|---|---|---|
| MNV-01 | The main destinations are reachable from a persistent bar or an obvious menu; three to five in a tab bar | M |
| MNV-02 | Every screen shows where the user is: a title that matches the entry tapped, and the current tab marked | M |
| MNV-03 | Back goes where the flow says it should, and system back and the on-screen back agree. In a form in progress it returns one step and keeps what was entered; after entry from a deep link or a notification it leads to the parent screen, not out of the app; after a completed transaction it does not return to the submitted form | M |
| MNV-04 | No dead end: every screen, sheet and dialog has a way out | C |
| MNV-05 | A link from outside (notification, email, share) opens the right screen and leaves a sensible way back | m |
| MNV-06 | Search or filtering exists where a list is too long to scan | m |

### FRM – Forms and input
| Code | Check | Level |
|---|---|---|
| FRM-01 | Every field has a visible, persistent label; placeholder text is not the label | M |
| FRM-02 | The right keyboard and input type for each field; autofill and paste work | M |
| FRM-03 | Validation happens at the field, after the user has finished with it, with the cause and the fix next to the field | M |
| FRM-04 | What the user typed is kept after an error, on rotation, and when the app goes to the background | M |
| FRM-05 | The primary button stays reachable above the keyboard; the keyboard does not cover the field in focus | M |
| FRM-06 | Defaults and pickers replace typing where the answer is one of a known set; required and optional are told apart | m |
| FRM-07 | Long forms are split into steps with progress shown, and can be resumed | m |

### STS – Screen states
| Code | Check | Level |
|---|---|---|
| STS-01 | Each list and data screen has an empty state that says why it is empty and what to do next | M |
| STS-02 | Loading is shown where waiting exceeds about a second, in the shape of the content to come; the screen does not jump when content arrives | m |
| STS-03 | An error state exists for each screen that loads data, with Retry, and keeps whatever was already shown | M |
| STS-04 | The first-use state of a screen differs from the empty-after-use state where the next action differs | m |
| STS-05 | Partial data (some items failed, some permissions refused) has its own state, not a blank screen | M |
| STS-06 | Long content, long names and large numbers have been drawn, not only the ideal case | m |

### ACT – Actions and their states
| Code | Check | Level |
|---|---|---|
| ACT-01 | Each action with a delayed or remote result has all its states: sent → in progress → success / failure / timeout, with realistic timing (no pretending instant success) | C |
| ACT-02 | Data that can go stale has an update time ("Updated 3 minutes ago") and a refresh; old and fresh data are distinguishable | M |
| ACT-03 | Risky or irreversible actions (pay, delete, grant access, change a security setting) need clear confirmation or re-authentication (biometric/PIN); never triggered by one accidental tap | C |
| ACT-04 | Errors give the cause and the remedy | M |
| ACT-05 | Tapping again while an action runs starts nothing a second time; the button keeps its colour, width and words and shows that it works, instead of looking unavailable | M |
| ACT-06 | Offline / no network: show the last state and which features still work | M |

### ACCT – Account, devices and shared access
| Code | Check | Level |
|---|---|---|
| ACCT-01 | Access can be recovered when the phone is lost, replaced or has no power, by a route that does not need the old device | M |
| ACCT-02 | Where an account is shared with other people (family, team, delegate): what each can do, removal that takes effect at once, and a view of who has access | M |
| ACCT-03 | Adding or removing a signed-in device, a linked account or a payment method needs the account owner's confirmation, and the owner is told | M |

### PRIV – Data and privacy
| Code | Check | Level |
|---|---|---|
| PRIV-01 | The user can view and export their data | M |
| PRIV-02 | Sharing of location or activity history has a clear on/off and a stated purpose | M |
| PRIV-03 | OS permissions (location, Bluetooth, notifications) are requested at the right moment, with an explanation screen first | M |
| PRIV-04 | A flow exists to delete the account and the data | M |
| PRIV-05 | A secondary account (shared user) cannot see the owner's private data without permission | C |

### NOTIF – Notifications
| Code | Check | Level |
|---|---|---|
| NOTIF-01 | Classification: security > transactional / service > marketing; different channels and sounds | M |
| NOTIF-02 | Security notifications cannot be switched off together with marketing | C |
| NOTIF-03 | Tapping a notification opens the right screen (deep link) | m |

### PLAT – Platform and accessibility
| Code | Check | Threshold | Level |
|---|---|---|---|
| PLAT-01 | Touch targets | iOS ≥44×44 pt; Android ≥48×48 dp; WCAG 2.5.8 ≥24×24 | M |
| PLAT-02 | Contrast | ≥4.5:1 normal text, ≥3:1 large text and UI components (WCAG 1.4.3, 1.4.11) | M |
| PLAT-03 | Dynamic Type / font scaling to 200% without breaking the layout | WCAG 1.4.4 | M |
| PLAT-04 | Dark mode on every screen | — | m |
| PLAT-05 | Authentication without memory tests/puzzles; biometrics, passkeys, password paste supported | WCAG 3.3.8 | M |
| PLAT-06 | Dragging is never the only way (for example slide-to-confirm needs a button alternative) | WCAG 2.5.7 | M |
| PLAT-07 | Follows each platform's own patterns (navigation, back, sheets) when built for both; what belongs to the platform and what to the product: `platform-look.md` in the references of `xnm-native-prototype` | HIG, Material 3 | m |
| PLAT-08 | Surfaces outside the app (widget, lock screen, watch), where offered, show current data with its time and open the matching screen | — | m |

PLAT-01, PLAT-02, PLAT-03, PLAT-05 and PLAT-06 are a short accessibility screen. For a full review use `xnm-accessibility-review`. When both run on the same screens, skip those five here and report the problems once, under that skill's `AX` codes.

### CONS – Consistency across channels
| Code | Check | Level |
|---|---|---|
| CONS-01 | Terms, icons and names match the product's other channels (web, device, printed material, support) | M |

### TRACE and L10N
Every REQ-ID has a screen, UX ↔ UI match, all states (loading, empty, error, offline, no data, several accounts, subscription expired), strings in every language, no overflow, matching placeholders, units per market. In depth: `xnm-spec-traceability`, and `xnm-translation-check` where `xnm-globalization` is installed.

What only happens in apps (ended in the background, links, back, keyboard, permission taken away): `platforms.md` in the references of `xnm-abnormal-case-finder`. Take the lines that fit this kind of product; what the material cannot show is `TO VERIFY`, not a finding.

## Writing a finding
A finding names one screen and one element, states what the user meets, gives the evidence, and points to a fix. The rule code says which check failed; it is not the finding.

| | Weak | Strong |
|---|---|---|
| No location | "Touch targets are too small (PLAT-01)." | "Class detail, the Favourite icon (node 12:345): 28 × 28 pt, below the 44 pt minimum; the nearest target is 6 pt away." |
| No measurement | "The grey text is hard to read." | "Class list, the time label: #A0A0A0 on #FFFFFF, 2.6:1 at 13 pt regular; needs 4.5:1." |
| Code without consequence | "ACT-01 violated." | "Booking: after Book, the confirmation screen appears at once, but the studio confirms within 30 s. A user who sees Booked may find the class full on arrival (ACT-01)." |
| Assumed as seen | "There is no loading state." | "No loading state is drawn for Book in the file. To verify with the designer whether it exists elsewhere (ACT-01)." |
| Several problems in one | "Settings has many issues." | One finding per element, each with its own code and level |
| A fix with no problem | "Use a bottom sheet here." | The problem first; the fix as a direction |

Before a finding goes in: is the measured thing the tappable area or only the visible glyph? Is the element exempt (disabled, decorative, a logo)? Is the state missing from the design, or only from the frames you were given? `references/findings-and-measuring.md` has the measuring rules, the cases that are not findings, a worked example per group and the state matrix.

## Output template
```
# Mobile App Audit – <feature> – <date>
Scope · Platform · Market · Industry (pack applied, or none) · Guideline applied
Summary: C · M · m
## Top 5 to fix
## Findings
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
## Missing states per flow (flow × state matrix)
## Legal risks for legal to confirm
## Rules that could not be checked
```

Asked to repair or build it afterwards: new work, its owner is in the table of `xnm`.

---

## File: `references/findings-and-measuring.md`

# Mobile app audit: measuring, non-findings and worked examples

Read with `xnm-mobile-app-audit`. Examples use an invented app for booking gym classes.

## Measuring

| What | How | Traps |
|---|---|---|
| Touch target | The size of the tappable frame, not the icon inside it. Read the frame the prototype interaction or the component boundary is attached to | A 20 pt glyph inside a 44 pt frame passes. A 44 pt glyph whose neighbours overlap its frame does not |
| Spacing between targets | Edge to edge between tappable frames | Under WCAG 2.5.8 a target smaller than 24 px can still pass when nothing else falls within a 24 px circle around it; say which rule you applied |
| Units | iOS in points, Android in dp. A frame drawn at 2x or 3x must be divided first | Reporting pixel values from a 3x frame as points |
| Contrast | Compute from the two colour values. For text on an image or gradient, take the worst point under the text | Semi-transparent text: compute the blended colour first. Text of 18 pt, or 14 pt bold, and larger needs 3:1 |
| Font scaling | Check whether the layer is auto-layout and can grow; look for a large-text variant | "Could not be checked" when the file has fixed frames and no variant; this is not a pass |
| String length | Longest translation against the layer width with the real font; `xnm-translation-check` for bulk work, where `xnm-globalization` is installed | Judging by character count for scripts of different widths |

Give every measured value with its unit and the two inputs (colours, sizes), so that a designer can repeat it.

## Not findings

- Contrast of disabled controls, of decorative graphics and of logos (exempt from the contrast rule). A disabled state that cannot be told from enabled is a different finding.
- Placeholder content in a design ("Lorem ipsum", sample names) unless it hides a real length or state problem.
- A state that is absent from the frames you were given but may exist elsewhere: ask, and list it under "could not be checked".
- Dark mode not designed, when the product has no dark mode: say so once, at file level (PLAT-04), not per screen.
- A platform convention deliberately replaced by the product's design system: the brand guideline takes precedence; report only if it harms a task.
- Preference ("I would put this in a tab").

## Setting the level

| Level | Use when | Example |
|---|---|---|
| Critical | The user can lose money, data, access or safety; or cannot finish a main task; or is told something untrue | Success shown before the server confirms; a destructive action on one tap |
| Major | A main task is slowed or often goes wrong; or a group of users is excluded | 28 pt targets on the primary flow; body text at 2.6:1 |
| Minor | Friction outside the main tasks; polish | A notification that opens the home screen instead of the item |

A pack may raise a level for its field; it never lowers one. If two levels seem right, give the higher and say what would lower it.

## One worked finding per group

| Code | Finding |
|---|---|
| ACT-01 | Booking (node 10:22). After "Book", the screen "You're booked" appears immediately. The spec says the studio system confirms in up to 30 s and can refuse when the class has filled. Evidence: prototype link Book → Confirmation, no intermediate frame. Level C. Direction: "Requesting your place…" until confirmed, then success or "Class is full" with the next free class |
| ACT-02 | Class list (node 10:05). "3 places left" has no time of update and no refresh. A user deciding between two classes cannot tell whether the number is current. Level M |
| ACT-03 | Membership (node 14:02). "Cancel membership" ends the contract on one tap; no confirmation, no statement of what is lost. Level C |
| ACCT-02 | Family plan (node 15:10). The owner can add a member but there is no screen showing who has access or a way to remove someone. Level M |
| PRIV-03 | First launch. The system prompts for location and notifications appear before any screen explains why. Evidence: flow note in the UX file. Level M. Direction: ask for location when the user opens "Studios near me", with one line of reason |
| NOTIF-02 | Settings > Notifications (node 16:01). One switch turns off "all notifications", including payment failures. Level C |
| PLAT-01 | Class detail, Favourite icon (node 12:345): tappable frame 28 × 28 pt; minimum 44 pt; 6 pt from Share. Level M |
| CONS-01 | The app says "Session", the website and the emails say "Class". Evidence: strings HOME_012, the site's booking page. Level M |

## The state matrix

For each flow, list the states down the side and tick what is drawn. The empty cells are the findings.

| Flow | Default | Loading | Empty | Error | Offline | Success | Timeout | Permission refused |
|---|---|---|---|---|---|---|---|---|
| Browse classes | ✓ | ✓ | – | – | – | n/a | n/a | – |
| Book a class | ✓ | – | n/a | ✓ (full) | – | ✓ | – | n/a |
| Pay | ✓ | ✓ | n/a | ✓ | – | ✓ | – | n/a |

Report "–" as missing only after asking whether the state is covered by a shared component or another file.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
