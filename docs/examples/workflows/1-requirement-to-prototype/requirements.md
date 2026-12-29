# R1 Requirement list: extend a loan

Synthetic example: product, people, documents and values are invented.

Version 1. Sources: IN-1 `input/prd.md` v0.3 (PRD), IN-2 `input/limits.md` of 11 March (LIM). No industry pack applied.

**User goal:** a member who still needs a tool gets a later due date without calling, and knows for sure which date counts.

## Requirements
Priorities are a proposal. "Must" means that the PRD states it for this release.

| ID | Requirement | Source | Priority | Status |
|---|---|---|---|---|
| BRQ-EXT-01 | Fewer calls to the desk about extensions. Measure and target: Q-2 | PRD 2 | | draft, no number yet |
| REQ-EXT-001 | The system shall show all loans of the member with their due dates. | PRD 3.1 | Must | verified |
| REQ-EXT-002 | When a loan is extended, its new due date shall be 7 days after the old one. | PRD 3.2 | Must | verified |
| REQ-EXT-003 | The system shall allow at most two extensions per loan. | PRD 3.3 | Must | conflict C-1 |
| REQ-EXT-004 | If another member has reserved the tool, then the system shall refuse the extension and give this reason. | PRD 3.4 | Must | verified |
| REQ-EXT-005 | While a safety check of the tool is due, the system shall not offer an extension and shall give this reason. | PRD 3.5 | Must | verified |
| REQ-EXT-006 | Before the member agrees, the system shall show the new due date and the fee. | PRD 3.6 | Must | verified |
| REQ-EXT-007 | When the second extension of a loan is made, the system shall add EUR 2.00 to the member account. | PRD 4 | Must | verified, depends on C-1 |
| REQ-EXT-008 | When a loan is extended, the member shall get a confirmation by email. | PRD 3.7 | Must | verified; target is an email, not a screen |
| REQ-EXT-009 | If no answer comes within 15 seconds, then the system shall say that the result is not known and which date counts for now. | LIM 4 | Must | proposed, to be confirmed |
| REQ-EXT-010 | The system shall not send a second request while the result of the first is not known. | LIM 5 | Must | proposed, to be confirmed |

"Verified" means clear, testable and with a source. Whether each one is wanted is for Mara Lindqvist to confirm. REQ-EXT-009 and 010 are in no wish list. They follow from the way the desk system works, and without them a member can be charged twice.

## Conflict
| ID | What | Both places | Taken for the prototype | Who decides |
|---|---|---|---|---|
| C-1 | How often can a loan be extended? | PRD 3.3 "at most twice", PRD 4 "the second one costs EUR 2.00"; PRD 5 "you can extend each loan once, for free" | Twice (A-1): two sections of the PRD rest on it | Mara Lindqvist (Q-1) |

## Assumptions and questions
| ID | Kind | Statement | Effect on the design | Settled by |
|---|---|---|---|---|
| A-1 | assumed | Two extensions, the second one with a fee | With one extension, the fee and one screen text fall away | product owner |
| A-2 | assumed | An overdue loan cannot be extended in the app | The loan shows why, and the opening hours of the desk | product owner |
| Q-1 | open | Which of the two rules counts? | See C-1 | product owner |
| Q-2 | open | How many calls are there today, and how many fewer are a success? "About half" is an estimate of the desk (PRD 1) | None on the screens; without it nobody can say whether the feature worked | product owner, desk |
| Q-3 | open | Can the list of loans say whether a tool is reserved (LIM 1)? | The member would see the refusal before trying | engineering |
| Q-4 | open | Does "talk to the desk" need a phone number in the app? | One line of text | desk |

## Not turned into a requirement
- "Extending should be quick and easy" (PRD 3.8) cannot be passed or failed. The prototype holds it to one decision and two taps after the list. A measure can come from a test.
- Payment in the app, waiting list, reminders and changes to reservations are out of scope (PRD 6).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
