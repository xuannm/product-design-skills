# Updates in order and regression checklist (WF-10, R5)

Synthetic example: product, people, documents and values are invented.

7 May 2026. Nothing has been updated yet. Date to keep: version 2 is switched off on 31 July 2026.

## Why this order
What blocks others comes first. Then comes what would tell people something untrue about their ticket, then what stops them, then what only explains. No scores were given: seven changes can be ordered by reading, and there are no numbers on use.

## Updates
| Place | Update | Changes | Owner | Waits for | Done when |
|---|---|---|---|---|---|
| 1 | Answer TQ-001 and TQ-002; confirm the change list R2 | 001, 002 | Samir Dogan, for TQ-001 with Lena Ortiz | | answers stand in the notes with name and date |
| 2 | Requirements, see the table below | 001 to 006 | Lena Ortiz | 1 | version 1.3 of the requirements is ready for review |
| 3 | TRF-050 "Ticket sent": from "now belongs to" to "offered to", with the date until which it waits and "Take back" | 001, 002, 003 | designer, Nia Brandt | 1 | no text claims that the ticket has changed its holder before `accepted` |
| 4 | TRF-010 and TRF-020: the state "waiting for {name}"; how it is shown is DEC-2 | 001, 002, 003, 006 | designer | 1, DEC-2 | waiting, accepted, declined, expired and taken back each have a screen answer |
| 5 | TRF-030: email only, new label, message for `recipient_email_invalid`; STR-TRF-032 goes | 004, 005 | designer, Nia Brandt | R2 confirmed | a phone number is refused in the field with a reason |
| 6 | TRF-040: STR-TRF-041 replaced. It says that the recipient has to accept and that the offer can be taken back until then | 001, 003 | Nia Brandt | R2 confirmed | text is final |
| 7 | New screen for the recipient: accept or decline, also for people who come from the link and have no account | 001, 005 | designer, with WF-04 | 1 | both answers and an offer that has ended are drawn |
| 8 | EML-03 | 001, 005 | Nia Brandt | TQ-004 | text fits people with and without an account |
| 9 | Specification 1.3, only the parts named here, with WF-07 | 001 to 006 | designer | 2 to 8 | no gap in `trace.json` |
| 10 | Approval of the changed screens and of specification 1.3 | all | Paul Reyes, Lena Ortiz | 9 | recorded with name, date and place |
| 11 | Help article HLP-014; message for app 5.8 | 003, 004 | Nia Brandt, Samir Dogan | 6, TQ-005 | live before 31 July |

Places 5 and 6 can start as soon as R2 is confirmed. They wait for no other answer.

### Requirements (place 2)
Old IDs stay. None is used again for something else. The new ones are proposals.

| ID | Action |
|---|---|
| REQ-TRF-001 | add: not while an offer for the ticket is open |
| REQ-TRF-002 | change: email address only |
| REQ-TRF-003 | deprecated: there is no refusal for a missing account any more |
| REQ-TRF-004 | change: the text of the warning |
| REQ-TRF-005, 006, 007 | change the trigger: "when the recipient has accepted" |
| REQ-TRF-008 | change the trigger: "when the ticket has been offered" |
| REQ-TRF-011 (new) | While an offer is open, the system shall show the ticket to the sender as waiting, with recipient and end of the offer. |
| REQ-TRF-012 (new) | While an offer is open, the system shall offer to take it back. |
| REQ-TRF-013 (new) | When an offer is declined or has ended, the system shall tell the sender and offer the ticket for sending again. |
| REQ-TRF-014 (new) | When the recipient opens an offer, the system shall show the ticket and offer to accept or to decline it. |
| REQ-TRF-009, 010 | untouched |

## Regression checklist
| ID | Check | Covers | Kind |
|---|---|---|---|
| TC-TRF-01 | "Send to someone" on an unused ticket; not while an offer is open | CHG-001, 006 | change |
| TC-TRF-02 | send to an email address: the ticket is offered | CHG-001, 004 | change |
| TC-TRF-03 | a phone number is refused in the field | CHG-004 | change |
| TC-TRF-04 | a recipient without an account gets the link and can accept | CHG-005 | change |
| TC-TRF-05 | TRF-040 shows the new warning | CHG-003 | change |
| TC-TRF-06 | after sending the ticket still stands in the list, as waiting; after accepting it is gone | CHG-001 | change |
| TC-TRF-07 | the recipient sees the ticket only after accepting | CHG-001, 005 | change |
| TC-TRF-08 | a used ticket is refused | unchanged | run again |
| TC-TRF-09 | the order history is the same before the offer, while waiting and after accepting | unchanged | run again |
| TC-TRF-10 | the offer ends: the ticket can be sent again, and the sender is told | CHG-002, NC-04 | new |
| TC-TRF-11 | take back while waiting; take back after it was accepted | CHG-003, NC-03 | new |
| TC-TRF-12 | the recipient declines | CHG-001, NC-04 | new |
| TC-TRF-13 | the event begins while an offer is open | CHG-002, NC-01 | new, needs TQ-002 |
| TC-TRF-14 | the sender goes in while an offer is open | CHG-001, NC-02 | new, needs TQ-001 |
| TC-TRF-15 | the app reads `accepted_at` and nowhere asks for `transferred_at`; nothing to see on a screen | CHG-007 | new, for the developer |
| TC-TRF-16 | app 5.8 after version 2 is switched off | TQ-005 | new |

Also look at once: sign-in from the link in the email, because the way for people without an account did not exist before.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
