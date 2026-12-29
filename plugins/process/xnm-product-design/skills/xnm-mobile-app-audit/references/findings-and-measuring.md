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