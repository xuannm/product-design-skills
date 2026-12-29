# Developer handoff: send a water meter reading (WF-08, R1 to R7)

Synthetic example: product, people, documents and values are invented.

15 April 2026. Design Meter reading 1.3, specification version 1.

## Readiness: ready with named gaps
| Screen | Build it now? | Waits for |
|---|---|---|
| MTR-010 Overview, 40:100 and 40:140 | yes | frames for "period closed" and "first reading" (OI-7) |
| MTR-020 Enter reading, 40:200 and 40:240 | yes | state with a photo (AB-05), number of digits (OI-6) |
| MTR-030 Check reading, 40:300 | yes, the screen; sending comes later | time limit of billing (OI-4), frames for sending and not confirmed (OI-7) |
| MTR-030 Check reading, unusually high, 40:340 | **no** | approval of Ines Falk, which waits for the photo rule (OI-1); the limit (OI-2) |
| MTR-040 Reading sent, 40:400 | yes | nothing; the email is OI-5 |

**Do not go live** before OI-3 (replaced meter) and OI-4 (no answer from billing) are settled. Both leave a customer without a way on, or with a reading that may not have arrived.

## Baseline record (R1)
| Item | Value |
|---|---|
| Name | Meter reading 1.3 dev 2026-04-15 |
| Content | the seven frames of `input/inventory.json`, unchanged since 9 April |
| Approval | Ines Falk, design lead, 9 April 2026, 14:12, channel #meter-reading (`input/notes.md`, 2), for version 1.3 **without 40:340** |
| Changes requested | the same message, for 40:340 "unusually high": to be shown again when the photo rule is settled (R7) |
| Version link | none. This example has no Figma file. In a real job the saved version is linked here |
| Open comments | the frame list holds none; whether the design file has comments was not checked |

## Components and tokens (R2)
Partial: read from the frame list `input/design.md`, not from a design file. Hidden layers, variants and auto layout were not checked.

| # | Code | Level | Where (screen, node-id or URL) | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | DS-06 | Major | MTR-010 40:102 and 40:142; MTR-020 40:204 | Dates and the hint are too pale to read for many people | `color/text/secondary` #8A8A8A on #FFFFFF is 3.45:1; 4.5:1 is asked for (WCAG 2.2, 1.4.3) | Darker value for the token, by the owner of the design system. #767676 gives 4.54:1 | Measured |
| 2 | DS-04 | Major | MTR-030 40:346 "Send without photo" | The button is detached and will not follow the library | component column of 40:346 | `Button/secondary` again, if the button stays (OI-1) | Measured |
| 3 | DS-01 | Minor | MTR-020 40:246, error text | The colour is written as a value | #B3261E, the same value as `color/text/error` | Bind it to `color/text/error` | Measured |
| 4 | DS-09 | Best practice | MTR-020 40:202 and 40:242, link to the help | The link is 20 high. It has 16 of free space above and below, so the exception for spacing in WCAG 2.2, 2.5.8 is likely to hold | size column | Give the link a height of 24 or more | Measured |

Finding 3 can be built right without waiting: use the token. Finding 1 changes the whole product and is not decided here.

## States and behaviour (R3)
They stand in [specification.md](specification.md): state matrix, interaction rules and missing cases. Each critical case has an owner:

| Case | Where it stands now | Owner |
|---|---|---|
| AB-01 no answer from billing | written as REQ-MTR-012, not drawn | engineering for the time (OI-4), design for the frame (OI-7) |
| AB-02 replaced meter | question OI-3 | Henrik Aas |
| AB-05 photo taken | proposal, not drawn | design (OI-7) |

## Specification against design (R4)
| What | Design | Specification | Who decides |
|---|---|---|---|
| Photo when the use is high | 40:346 "Send without photo" | StR-MTR-007 "a photo is required"; REQ-MTR-010 is on hold | Henrik Aas with billing (OI-1) |
| Frames without a requirement | none | | |
| Requirements without a frame | | REQ-MTR-004, 011, 012 | design (OI-7) |

## Assets (R5)
| Asset | Used in | Format | State | Who delivers |
|---|---|---|---|---|
| icon/camera, icon/warning, icon/check-circle | MTR-020, MTR-030, MTR-040 | in the library | there | design system |
| Texts STR-MTR-001 to 032, without 021 | all | `input/design.md` | final (Oda Lien, 9 April) | done |
| STR-MTR-021, warning | 40:344 | text | not final, waits for OI-1 | Oda Lien |
| Texts for period closed, first reading, sending, not confirmed, camera refused, wrong entry | see OI-7 | text | missing | Oda Lien |
| Picture or page behind "Where do I find my meter?" | 40:202, 40:242 | not in the material | missing; use a link to the present help page until then | Henrik Aas |
| Text of the confirmation email | REQ-MTR-014 | text | missing (OI-5) | Oda Lien with billing |
| Other languages | all | | not in the material; ask before the build whether there are any | Henrik Aas |

## Notes for the build
- Order: MTR-010, MTR-020, MTR-030 default, MTR-040. Leave a place for the second form of MTR-030.
- Everything comes from the library except the layout. New components: none.
- The check "lower than the last reading" and the limit for high use run before MTR-030 opens. If the limit is not known in the page, billing has to send it (OI-2).
- MTR-040 opens after the confirmation, never on pressing the button (REQ-MTR-013).
- The number field: numeric keyboard, a label that stays, the hint and the error connected to the field.
- Dates such as "4 October 2025" and "15 April" are values, not fixed text.

## Dependencies
| What | Who settles it | Needed before |
|---|---|---|
| OI-1 photo rule, OI-3 replaced meter | Henrik Aas, product owner | 40:340; going live |
| OI-2 limit | billing | 40:340 |
| OI-4 time limit, and whether billing can be asked again; OI-6 digits | engineering | sending |
| OI-7 frames | design | sending; test |
| Finding 1, colour of the secondary text | design system | test |

## QA checklist
The criteria are in the specification. This list says in which order to use them.

- [ ] Overview: AC-MTR-001-1, 002-1, 003-1, 004-1, with the days 31 March, 1 April, 15 April and 16 April
- [ ] Entry: AC-MTR-005-1, 006-1, 006-2, 007-1, with 1283, 1284 and 1285
- [ ] Check: AC-MTR-008-1; AC-MTR-009-1 when the limit is known
- [ ] Sending: AC-MTR-011-1, 012-1, 013-1, with the connection cut after the button was pressed
- [ ] Keyboard only: every control is reached, the focus is visible, an error moves the focus to the field
- [ ] Screen reader: the error is read with the field, a new screen is read by its title
- [ ] Text at 200 percent on a width of 320: nothing is cut off
- [ ] Every text against its StringID
- [ ] Not to be tested yet: 40:340, REQ-MTR-010, REQ-MTR-014

## For the talk with Tomas Berg
1. OI-4: how long, and can the page ask later whether a reading arrived? Without it "Try again" may send the reading twice.
2. Who knows the limit for high use: the page or billing?
3. Is anything in the first four screens unclear enough to stop the start?

His message of 14 April, "looks good to me", is recorded as a comment. He can speak for the build, not for the approval of the specification.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
