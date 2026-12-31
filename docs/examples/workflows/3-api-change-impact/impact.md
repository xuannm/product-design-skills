# Impact of ticket API 3.0 (WF-10, R1 to R4)

Synthetic example: product, people, documents and values are invented.

7 May 2026. The change is decided (`input/change-notes.md`, lines 3 and 4). Still open is how some of it works.

## Baseline before the change (R1)
| Document | Version | Source |
|---|---|---|
| Ticket API | 2.4, 17 November 2025 | `input/api-v2.4.md` |
| Requirements and specification "Send a ticket" | 1.2, 15 December 2025, approved by Lena Ortiz | `input/existing.md` |
| Screens TRF-010 to TRF-070 | version 2, approved by Paul Reyes on 12 December 2025 | `input/existing.md` |
| Texts, tests | as listed with the specification; no version of their own | `input/existing.md` |
| App | 5.8, live | `input/existing.md` |
| Design file | unknown: not handed over | not checked |

## What is different (R2)
| ID | Kind | Before (2.4) | After (3.0) | Source |
|---|---|---|---|---|
| CHG-001 | behaviour | The ticket changes its holder at once, status `done` | It is offered, status `pending`. The recipient accepts or declines | 2.4: 2.1; 3.0: 2.1, 2.2 |
| CHG-002 | behaviour | no time limit | An offer ends at `expires_at` | 3.0: 2.1, 2.2 |
| CHG-003 | behaviour | Cannot be taken back | Can be taken back while `pending`; afterwards `already_accepted` | 2.4: 2.3; 3.0: 2.3, 2.4 |
| CHG-004 | behaviour | Email address or phone number | Email address only; new refusal `recipient_email_invalid` | 2.4: 2.1; 3.0: 2.1, 2.4 |
| CHG-005 | behaviour | Recipient needs an account, else `recipient_unknown` | No account needed; a link comes by email | 2.4: 2.2; 3.0: 2.5 |
| CHG-006 | behaviour | not mentioned | One open offer per ticket, else `transfer_pending` | 3.0: 2.4 |
| CHG-007 | name only | `transferred_at` | `accepted_at` | 3.0: 2.2 |

Unchanged: a used ticket is refused with `ticket_used`.

The life of a transfer, as version 3.0 describes it:

```mermaid
stateDiagram-v2
  [*] --> pending: sender offers the ticket
  pending --> accepted: recipient accepts
  pending --> declined: recipient declines
  pending --> expired: expires_at is reached
  pending --> cancelled: sender takes the offer back
  accepted --> [*]
  declined --> [*]
  expired --> [*]
  cancelled --> [*]
```

The same as data in `transfer-states.json`, with two events added that happen in every hall: the event begins, and the sender stands at the door.

```bash
python3 plugins/process/xnm-product-design/skills/xnm-state-machine-model/scripts/flow_check.py docs/examples/workflows/3-api-change-impact/transfer-states.json
```

```text
# Flow check: A transfer in API 3.0

5 states, 4 transitions: 3 errors, 2 points to review, 2 undecided cells in the state-by-event table.

| # | Level | Kind | Where | Finding |
|---|---|---|---|---|
| 1 | error | silent change | pending → accepted | The state changes on 'recipient accepts' and nothing is specified to tell the user. |
| 2 | error | silent change | pending → declined | The state changes on 'recipient declines' and nothing is specified to tell the user. |
| 3 | error | silent change | pending → expired | The state changes on 'expires_at is reached' and nothing is specified to tell the user. |
| 4 | review | event not handled | pending | Required event 'event begins' has no transition here and is not listed as ignored. |
| 5 | review | event not handled | pending | Required event 'sender shows the ticket at the door' has no transition here and is not listed as ignored. |

## State-by-event table

Each `?` is a case nobody has decided: fill it as a next state, ignored ("ignores") or not possible ("not_possible"). Final states are left out.

| State | event begins | expires_at is reached | recipient accepts | recipient declines | sender shows the ticket at the door | sender takes the offer back |
|---|---|---|---|---|---|---|
| pending | ? | expired | accepted | declined | ? | cancelled |

Final states, not in the table: accepted, declined, expired, cancelled. Ask of each event what happens when it comes then.

## Not checked

- not checked: failure with no way back: no state is marked "exception": true
```

The errors are gaps in the document, not in the example. The API does not say how the sender's app hears of an answer (TQ-003), and nobody has decided about the event and the door (TQ-001, TQ-002).

## Impact matrix (R3)
Links between changes and requirements were made by reading and are marked as inferred until Samir Dogan has confirmed R2. Links between requirements, screens and tests come from the specification.

| Change | Requirements | Screens | Texts | Tests | Effect if nothing is done |
|---|---|---|---|---|---|
| CHG-001 | REQ-TRF-005, 006, 007, 008; REQ-TRF-001 while an offer is open | TRF-010, 020, 050, 060 | STR-TRF-051, EML-03 | TC-TRF-01, 06, 07 | The app says "This ticket now belongs to Ana" although Ana may decline. The ticket disappears for the sender and has not arrived for the recipient |
| CHG-002 | REQ-TRF-006 | TRF-010, 050 | none exists | TC-TRF-06 | An offer ends and nobody is told |
| CHG-003 | REQ-TRF-004 | TRF-020, 040 | STR-TRF-041, HLP-014 | TC-TRF-05 | "This cannot be undone" is no longer true |
| CHG-004 | REQ-TRF-002 | TRF-030 | STR-TRF-031, HLP-014 | TC-TRF-02, 03 | A phone number is accepted by the field and refused by the server |
| CHG-005 | REQ-TRF-003, 007, 008 | TRF-030, 060 | STR-TRF-032, EML-03 | TC-TRF-04, 07 | EML-03 sends people to an app they do not have |
| CHG-006 | REQ-TRF-001 | TRF-020 | none exists | TC-TRF-01 | A second offer ends in an error without a text |
| CHG-007 | none found | none found | none found | none found | none. Looked for a date of the transfer in all seven screens and in the texts |

**Contradiction with another feature.** REQ-ENT-004 says that a ticket has one holder and only the holder sees the barcode. Version 3.0 does not say who that is while an offer is open. The part that depends on it stops here: the barcode on TRF-020 during an open offer. Lena Ortiz decides with the owner of "Entry" (TQ-001).

**Already built.** App 5.8 uses version 2. After 31 July its "Send ticket" fails. What people with an old app see then is not settled (TQ-005).

**Not affected:** REQ-TRF-009 and STR-TRF-021 (used ticket), REQ-TRF-010 and TRF-070 (order history), TC-TRF-08 and 09. The purchase stays with the buyer in both versions.

**Not checked:** the design file and the app stores' texts were not handed over.

## New cases (R4)
| ID | Level | Situation | Proposed behaviour | Where |
|---|---|---|---|---|
| NC-01 | Critical | The event begins while an offer is open. Sender and recipient both stand at the door | The offer ends when the doors open, and the ticket is back with the sender `[TQ-002]` | TRF-010, TRF-020 |
| NC-02 | Critical | The sender wants to go in with a ticket that is offered | Show the barcode, and end the offer when it is scanned `[TQ-001]` | TRF-020 |
| NC-03 | Major | The recipient accepts in the moment in which the sender takes the offer back | Say "{name} has already accepted", then show the ticket as gone | TRF-020 |
| NC-04 | Major | The recipient declines, or the offer ends | The ticket is offered for sending again; the sender is told once, with the reason | TRF-010 |
| NC-05 | Major | The address was typed wrong. A stranger gets the link | Taking back stands on TRF-050 and on the ticket, not only in the help | TRF-050, TRF-020 |
| NC-06 | Major | The app shows "waiting" from its last visit, and the state has changed | Ask for the status when the screen opens; show the time of the last update when offline `[TQ-003]` | TRF-010, TRF-020 |

## Questions to engineering
| ID | Question | Why it matters | Assumed for now | Blocks | Owner |
|---|---|---|---|---|---|
| TQ-001 | Who can go in with the ticket while an offer is open? | Two people at the door with one ticket, or nobody with a valid one | the sender | TRF-020, waiting: blocking | Samir Dogan, Lena Ortiz |
| TQ-002 | How is `expires_at` set, and does it end before the event begins? | A ticket nobody can use on the evening itself | the start of the event at the latest | TRF-050, TRF-010: blocking | Samir Dogan |
| TQ-003 | Does the app hear of an answer, or does it have to ask? | Without a message the sender waits for nothing | it has to ask when a screen opens | can proceed | Samir Dogan |
| TQ-004 | Who sends the email to the recipient, and with which text? | EML-03 is wrong for people without an account | the API sends it; the text comes from us | EML-03 | Samir Dogan, Nia Brandt |
| TQ-005 | What does app 5.8 get after 31 July? | People believe that they sent a ticket | an error; a request to update is needed | can proceed | Samir Dogan |

## Links, checked by script
`trace.json` holds the ten requirements, the seven screens, the nine tests and the seven changes.

```bash
python3 plugins/process/xnm-product-design/skills/xnm-spec-traceability/scripts/trace_check.py docs/examples/workflows/3-api-change-impact/trace.json
```

```text
# Trace check

10 requirements, 7 screens, 9 tests, 7 changes: 7 gaps. 10 of 10 requirements have a screen or other target and a test.

| # | Kind | Where | Finding |
|---|---|---|---|
| 1 | change without a test | CHG-001 | No test names this change. |
| 2 | change without a test | CHG-002 | No test names this change. |
| 3 | change without a test | CHG-003 | No test names this change. |
| 4 | change without a test | CHG-004 | No test names this change. |
| 5 | change without a test | CHG-005 | No test names this change. |
| 6 | change without a test | CHG-006 | No test names this change. |
| 7 | change without a test | CHG-007 | No test names this change. |
```

As expected: before the change every requirement had a screen or email and a test, and no test knows the change yet. The new tests stand in [updates.md](updates.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
