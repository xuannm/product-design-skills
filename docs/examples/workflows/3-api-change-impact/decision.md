# DEC-2 – How does the sender see a ticket that waits for an answer? – not decided – 7 May 2026 (WF-10, R6)

Synthetic example: product, people, documents and values are invented.

## Context
Since API 3.0 a ticket that was sent waits for the recipient. The app has no place for this. It concerns TRF-010 My tickets, TRF-020 Ticket, and REQ-TRF-006, which until now took the ticket out of the list at once.

## Options
| Option | What it means for the sender | Cost |
|---|---|---|
| A. The ticket stays where it is, marked "Waiting for {name}" | It is clear that the ticket is not gone, and taking it back is close by. The list holds a ticket that may soon belong to somebody else | one new state on TRF-010 and on TRF-020 |
| B. A list of its own, "Sent, waiting" | My tickets stay clean. People have to find the second list, and may think that the ticket is lost | a new list, its empty state, a way to it |
| C. The ticket leaves the list, a note says that it waits | Like today. If the recipient declines, a ticket comes back without notice | little; the note has to be found |

## Evidence
| Statement | Source | Strength | Speaks for |
|---|---|---|---|
| Tickets went to the wrong person because of typing mistakes | Samir Dogan, change meeting, line 1; no number | weak | A: taking back has to be easy to find |
| The API does not say how the app hears of an answer | 3.0, nothing stated; TQ-003 | strong | A or B: the sender must be able to look |
| Nobody has asked people who send tickets | | | |

## Recommendation
Option A. It keeps the promise that nothing is gone before somebody has accepted, and it needs no new place in the app.

## Trade-off
A ticket can stand in the list on the evening of the event although it was offered to somebody. What the barcode does then depends on TQ-001.

## Decided by
Not decided. Paul Reyes, design lead, is asked to decide, because the state is a new pattern in the list. Lena Ortiz is consulted.

## Reopen when
TQ-001 is answered with "the recipient", or a test shows that people take a waiting ticket for their own.

## Links
CHG-001, CHG-002, CHG-003 · NC-02, NC-04, NC-05 · places 3 and 4 in [updates.md](updates.md)

DEC-1 needs no record of its own: version 3 and email only, decided by Lena Ortiz on 6 May 2026 (`input/change-notes.md`, lines 3 and 4).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
