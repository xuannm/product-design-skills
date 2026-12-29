# Specification: send a water meter reading (WF-07, R1 to R6)

Synthetic example: product, people, documents and values are invented.

Version 1, 13 April 2026, for design Meter reading 1.3. Status: ready for review. Light mode of `xnm-spec-writer`. No industry pack applied: what billing or consumer law asks of a meter reading has to be checked by a specialist.

**Three points hold up parts of the build:** whether a photo is required when the use is high (OI-1), what a customer with a replaced meter does (OI-3), and what the page says when billing does not answer (OI-4).

Marks: *inferred* means read from the design, to be confirmed by the product owner. *Proposed* means that neither design nor requirements say it.

## Screen inventory (R1)
| ScreenID | Frames | Purpose | Entered from | Leads to |
|---|---|---|---|---|
| MTR-010 Overview | 40:100 reading due, 40:140 reading sent | shows the last or the sent reading | account page (not in this design) | MTR-020 |
| MTR-020 Enter reading | 40:200 default, 40:240 lower than last | takes the reading and a photo | MTR-010, MTR-030 | MTR-030 |
| MTR-030 Check reading | 40:300 default, 40:340 unusually high | shows the use before sending | MTR-020 | MTR-040, MTR-020 |
| MTR-040 Reading sent | 40:400 | confirms | MTR-030 | MTR-010 |

In: these seven frames. Out: account page, sign-in, the help behind "Where do I find my meter?", more than one meter (decided on 8 April, notes.md, 3).

The links between the frames were checked by script:

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-baseline/scripts/screen_flow_check.py docs/examples/workflows/2-design-to-handoff/input/inventory.json
```

```text
# Screen flow check: Meter reading 1.3 signoff 2026-04-09

7 frames, 9 links, 1 starts, 2 marked ends: 2 problems.

| # | Kind | Where | Finding |
|---|---|---|---|
| 1 | not reachable | MTR-020 Enter reading / lower than last (40:240) | No path of links leads here from MTR-010 Overview / reading due (40:100). |
| 2 | not reachable | MTR-030 Check reading / unusually high (40:340) | No path of links leads here from MTR-010 Overview / reading due (40:100). |
```

Both lines are explained: the page shows these frames after its own check (notes.md, 1). The conditions are REQ-MTR-006 and REQ-MTR-009.

R2, use cases, was left out: one kind of user, one path.

## MTR-010 Overview
| ID | Force | Requirement | Serves | Source |
|---|---|---|---|---|
| REQ-MTR-001 | Mandatory | When MTR-010 opens, the system shall show the last reading with its date (STR-MTR-002). | StR-MTR-001 | 40:102, 40:103 |
| REQ-MTR-002 | Mandatory | While the reading period is open and no reading was sent for it, the system shall offer STR-MTR-004. | StR-MTR-002 | 40:104, 40:105 |
| REQ-MTR-003 | Mandatory | While the reading period is open and a reading was sent for it, the system shall show that reading with its date and offer STR-MTR-007. | StR-MTR-006 | 40:142 to 40:145 |
| REQ-MTR-004 | Mandatory | While the reading period is closed, the system shall not offer STR-MTR-004 or STR-MTR-007 and shall say when the next period begins. | StR-MTR-002 | proposed, no frame (AB-03) |

- AC-MTR-001-1 Given a last reading of 1284 m³ on 4 October 2025, when MTR-010 opens, then 1284 m³ and 4 October 2025 are shown.
- AC-MTR-002-1 Given 1 April and no reading for this period, when MTR-010 opens, then "Enter reading" is offered. The same on 15 April.
- AC-MTR-003-1 Given a reading of 1342 m³ sent on 9 April, when MTR-010 opens on 10 April, then 1342 m³, the date and "Correct reading" are shown, and "Enter reading" is not.
- AC-MTR-004-1 Given 16 April, when MTR-010 opens, then neither button is offered and 1 October is named.

## MTR-020 Enter reading
| ID | Force | Requirement | Serves | Source |
|---|---|---|---|---|
| REQ-MTR-005 | Mandatory | The system shall accept only whole numbers as a reading. `[TO CONFIRM: number of digits, owner: engineering]` | StR-MTR-001 | inferred from STR-MTR-012, "Only the black digits" |
| REQ-MTR-006 | Mandatory | If the reading is lower than the last one, then the system shall stay on MTR-020, keep the entry and show STR-MTR-013 at the field. | StR-MTR-003 | 40:240, 40:246 |
| REQ-MTR-007 | Mandatory | The system shall let the customer add a photo and go on without one. | StR-MTR-004 | 40:205, "optional" |

- AC-MTR-005-1 Given MTR-020, when 1342,5 is entered and "Continue" is pressed, then MTR-030 does not open. The message for this case has no text yet (OI-7).
- AC-MTR-006-1 Given a last reading of 1284, when 1283 is entered and "Continue" is pressed, then STR-MTR-013 is shown at the field and 1283 is still there.
- AC-MTR-006-2 Given a last reading of 1284, when 1284 is entered, then MTR-030 opens.
- AC-MTR-007-1 Given a valid reading and no photo, when "Continue" is pressed, then MTR-030 opens.

## MTR-030 Check reading
| ID | Force | Requirement | Serves | Source |
|---|---|---|---|---|
| REQ-MTR-008 | Mandatory | Before a reading is sent, the system shall show it together with the use since the last reading. | StR-MTR-005 | 40:302, 40:303 |
| REQ-MTR-009 | Mandatory | If the use is above `[TO CONFIRM: limit, owner: billing]`, then the system shall show STR-MTR-021. | StR-MTR-007 | 40:344 |
| REQ-MTR-010 | On hold | What the system does without a photo when the use is above the limit: see OI-1. | StR-MTR-007 | contradiction |
| REQ-MTR-011 | Mandatory | While a reading is being sent, the system shall ignore further presses of "Send reading" and show that it is working. | StR-MTR-005 | proposed, no frame (AB-04) |
| REQ-MTR-012 | Mandatory | If billing does not confirm the reading within `[TO CONFIRM: time, owner: engineering]`, then the system shall keep reading and photo, say that the reading is not confirmed, and offer to try again. | StR-MTR-005 | proposed, no frame (AB-01) |

- AC-MTR-008-1 Given a last reading of 1284, when 1342 is checked, then 1342 m³ and 58 m³ are shown.
- AC-MTR-009-1 Given a use just above the limit, when MTR-030 opens, then STR-MTR-021 is shown. With a use equal to the limit it is not.
- AC-MTR-011-1 Given MTR-030, when "Send reading" is pressed twice within one second, then billing receives one reading.
- AC-MTR-012-1 Given billing does not answer, when the time is over, then MTR-040 is not shown, and 1342 is still there after "Try again".

## MTR-040 Reading sent
| ID | Force | Requirement | Serves | Source |
|---|---|---|---|---|
| REQ-MTR-013 | Mandatory | When billing has confirmed the reading, the system shall show MTR-040. | StR-MTR-005 | inferred: the text says "sent" |
| REQ-MTR-014 | Mandatory | When billing has confirmed the reading, the system shall send a confirmation by email. `[TO CONFIRM: text and time, OI-5]` | StR-MTR-008 | STR-MTR-031; target: email |

- AC-MTR-013-1 Given billing has not answered yet, when "Send reading" was pressed, then MTR-040 is not shown.
- REQ-MTR-014 gets its criterion when OI-5 is answered.

## State matrix (R3)
| Screen | Loading | Empty | Error | Recovery | No connection |
|---|---|---|---|---|---|
| MTR-010 | missing | missing: first reading ever (AB-06) | missing: last reading cannot be loaded | missing | missing |
| MTR-020 | not needed, no data is loaded | drawn, 40:200 | drawn for "lower than last", 40:240; missing for letters and an empty field | drawn: correct the entry | not needed, nothing is sent |
| MTR-030 | missing: while sending (AB-04) | not needed, a reading is always there | missing: not confirmed (AB-01) | drawn: Change; missing: try again | missing, as AB-01 |
| MTR-040 | not needed, opens after the confirmation | not needed | not needed | not needed | not needed |

**Interaction rules**
- Going back with "Change" keeps reading and photo (notes.md, 1; for the photo: proposed).
- An error stands at its field and is announced to screen readers. The focus goes to the field.
- When a new screen opens, the focus goes to its title.
- App in the background or phone locked: the entry stays until the page is closed (proposed).

## Missing cases (R4)
| ID | Level | Step | Situation | Proposed behaviour | Design |
|---|---|---|---|---|---|
| AB-01 | Critical | Send | The connection drops after "Send reading". The customer does not know whether the reading arrived, and the period ends | REQ-MTR-012 | Missing |
| AB-02 | Critical | Enter | The meter was replaced and starts at 0. REQ-MTR-006 refuses every true reading, and there is no other way on | A second way out at the error: "My meter was replaced", leading to a contact `[PO TO CONFIRM]` | Missing |
| AB-03 | Major | Overview | The period is closed | REQ-MTR-004 | Missing |
| AB-04 | Major | Send | Two presses, or a slow answer | REQ-MTR-011 | Missing |
| AB-05 | Major | Photo | The photo was taken. No frame shows it, how to remove it, or on 40:340 how to go on with it | Preview with "Remove"; on 40:340 "Send reading" takes the place of "Add a photo" | Missing |
| AB-06 | Major | Overview | First reading ever: there is no last reading, so no use can be shown either | Own text on 40:100; on MTR-030 only the reading | Missing |
| AB-07 | Major | Photo | The camera is not allowed | Say so, offer to choose a picture or go on without one | Missing |
| AB-08 | Minor | Send | The period ends between entering and sending | Accept a reading begun in time `[PO TO CONFIRM]` | Missing |

## Traceability (R6)
| Requirement | Frames | Serves | Result |
|---|---|---|---|
| REQ-MTR-001 | 40:100 | StR-MTR-001 | OK |
| REQ-MTR-002 | 40:100 | StR-MTR-002 | OK |
| REQ-MTR-003 | 40:140 | StR-MTR-006 | OK |
| REQ-MTR-004 | none | StR-MTR-002 | Missing frame |
| REQ-MTR-005 | 40:200 | StR-MTR-001 | OK, digits open |
| REQ-MTR-006 | 40:240 | StR-MTR-003 | OK, but see AB-02 |
| REQ-MTR-007 | 40:200, 40:240 | StR-MTR-004 | OK, state with photo missing |
| REQ-MTR-008 | 40:300, 40:340 | StR-MTR-005 | OK |
| REQ-MTR-009 | 40:340 | StR-MTR-007 | OK, limit open |
| REQ-MTR-010 | 40:340 | StR-MTR-007 | Contradiction OI-1 |
| REQ-MTR-011 | none | StR-MTR-005 | Missing frame |
| REQ-MTR-012 | none | StR-MTR-005 | Missing frame |
| REQ-MTR-013 | 40:400 | StR-MTR-005 | OK |
| REQ-MTR-014 | email | StR-MTR-008 | OK, text and criterion missing |

All eight needs are served. Every frame has a requirement. `trace.json` holds the same links:

```bash
python3 plugins/process/xnm-product-design/skills/xnm-spec-traceability/scripts/trace_check.py docs/examples/workflows/2-design-to-handoff/trace.json
```

```text
# Trace check

14 requirements, 7 screens, 13 tests, 0 changes: 5 gaps. 9 of 14 requirements have a screen or other target and a test.

| # | Kind | Where | Finding |
|---|---|---|---|
| 1 | requirement without a screen | REQ-MTR-004 | Say when the next period begins: no screen names it. |
| 2 | requirement without a screen | REQ-MTR-011 | Send once: no screen names it. |
| 3 | requirement without a screen | REQ-MTR-012 | Say that a reading is not confirmed: no screen names it. |
| 4 | requirement without a test | REQ-MTR-010 | Unusually high use without a photo (on hold): no test names it. |
| 5 | requirement without a test | REQ-MTR-014 | Confirm by email: no test names it. |
```

## Open issues
| ID | Question | Two sides, or effect | Who decides | Holds up |
|---|---|---|---|---|
| OI-1 | Is a photo required when the use is unusually high? | StR-MTR-007: "a photo is required". Frame 40:340 offers "Send without photo" (40:346) | Henrik Aas with billing | 40:340, REQ-MTR-010, STR-MTR-021 |
| OI-2 | From which use on is it "unusually high"? | Without the limit the warning never appears | billing | REQ-MTR-009 |
| OI-3 | What does a customer with a replaced meter do? | Today a dead end (AB-02) | Henrik Aas | going live |
| OI-4 | How long does the page wait for billing, and can it ask later whether a reading arrived? | If it cannot, "Try again" may send twice | engineering | REQ-MTR-012 |
| OI-5 | Text and time of the email | | UX writer, billing | REQ-MTR-014 |
| OI-6 | How many digits does a meter have? | | engineering | REQ-MTR-005 |
| OI-7 | Frames and texts for AB-01 to AB-07, and for a wrong or empty entry | | design, UX writer | release, not the start of the build |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
