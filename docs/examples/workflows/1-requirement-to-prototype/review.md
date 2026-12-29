# R6 Review of version 1 and R7 what changed in version 2

Synthetic example: product, people, documents and values are invented.

An expert review against the requirements, not a user test. Nobody outside the example has used the prototype. Version 1 is not kept as a file; the table says what was different.

## Findings on version 1 (R6)
| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | STF-06 | Critical | EXT-050 | After 15 seconds the screen said "Not extended. Try again." The extension may have been made. A second try would be a second extension, with a fee | LIM 4 and 5; REQ-EXT-010 | Say that the result is not known, name the date that counts, and offer only a check | Inferred |
| 2 | IXF-05 | Major | EXT-020 | The fee stood below the button. A member could agree without having seen it | REQ-EXT-006 | Fee above the button, and the amount on the button | Inferred |
| 3 | STF-08 | Major | EXT-010, wallpaper steamer and hedge trimmer | Extend was greyed out without a reason | REQ-EXT-005; PRD 3.3 | No button; the reason in its place | Inferred |
| 4 | IXF-07 | Major | EXT-040 | The refusal ended with "Reserved". It named no date and no next step | REQ-EXT-004 | Date to bring the tool back, "no fee", hours of the desk | Inferred |
| 5 | AX-07 | Major | all screens | After a change of screen the focus stayed on the button that had disappeared | the script of version 1 set no focus when it changed the screen | Focus on the heading of the new screen | Inferred |
| 6 | STF-04 | Minor | EXT-020 | A wait of up to 10 seconds looked the same from start to end | LIM 2 | A second text after 3 seconds, and the way back stays open | Inferred |

## Every requirement in version 2
| Requirement | In the prototype |
|---|---|
| REQ-EXT-001, 002, 004, 005, 006 | shown |
| REQ-EXT-003 | shown with two extensions; the test controls switch to one, because C-1 is open |
| REQ-EXT-007 | shown on EXT-020 and EXT-030; the account itself is left out on purpose |
| REQ-EXT-008 | announced on EXT-030, listed under "What was simulated"; the text of the email is not in the material |
| REQ-EXT-009, 010 | shown; both wait for the product owner's yes |
| BRQ-EXT-01 | cannot be shown in a prototype; see Q-2 |

## Reasons for the design (R7)
| Decision | Reason | Given up |
|---|---|---|
| All reasons against an extension stand in the list, not behind a button | The member learns it without trying | A longer list |
| One screen to agree, also for the free extension | The same step for both cases; the date is the thing to check | One tap more |
| "Not known" is a result of its own | The app must not say "failed" when it does not know (LIM 4) | A message that is less comfortable |
| Nothing is shown as extended before the answer | A wrong date leads to an overdue tool | One to three seconds of waiting |
| The result finds the member in the list after going back | Up to 10 seconds is too long to hold somebody on a screen | More states to build |

Findings 1 to 6 are solved in version 2. No critical finding is open. C-1 and Q-3 can still change the design.

## Review checklist
For the meeting on Thursday 19 March. The boxes are for the people who review.

Product owner
- [ ] One extension or two (Q-1). Switch "Extensions per loan" to see both.
- [ ] Overdue loans stay out of the app (A-2).
- [ ] REQ-EXT-009 and 010 are wanted, with the wording on EXT-050.
- [ ] A number for success (Q-2).

Engineering
- [ ] The loan list can or cannot tell about reservations (Q-3).
- [ ] Asking for the list again is enough to learn the result (LIM 4).
- [ ] What happens when two devices extend the same loan.

Designer
- [ ] Keyboard and screen reader on a real phone. So far the logic was walked in a script, not in a browser.
- [ ] Longest tool names and large text.
- [ ] Texts on EXT-040 and EXT-050 read by somebody who does not know the feature.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
