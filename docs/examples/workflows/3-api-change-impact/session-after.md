Synthetic example: product, people, documents and values are invented.

# Session – Send a ticket – 7 May 2026, 16:00
Workflow: WF-04 Technical input to design · Mode: standard · Status: draft
Next: Samir Dogan, developer, answers TQ-001 and TQ-002; then S1 for the changed parts only

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | Ticket API, part "Transfers" | v3.0, 4 May 2026 | input/api-v3.0.md |
| IN-2 | Requirements | 1.2, 15 December 2025 | input/existing.md |
| IN-4 | Change and impact, R1 to R6 of the card session-change.md | 7 May 2026 | impact.md, updates.md, decision.md |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | pending | R1 | IN-1, IN-2, IN-4 |
| S2 | pending | | IN-1, R1 |
| S3 | pending | R3 | IN-2, R1 |
| S4 | pending | R4 | R1, R3 |
| S5 | pending | R5 | R3, R4 |
| S6 | blocked: waits for TQ-001 and TQ-002 | R6 | R1, R3, R4, R5 |
| S7 | pending | R7 | R3, R4, R5, R6 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Capability table, written for API 2.4 | 1 | draft | not part of this example |
| R3 | Interaction flow; TRF-050 onwards does not fit any more | 1 | draft | not part of this example |
| R4 | State matrix; waiting, declined, ended and taken back are missing | 1 | draft | not part of this example |
| R5 | Missing cases; NC-01 to NC-06 are new | 1 | draft | not part of this example |
| R6 | Questions to engineering; TQ-001 to TQ-005 are new | 2 | draft | impact.md |
| R7 | Screens; TRF-010 to TRF-060 are touched, TRF-070 is not | 2 | draft | input/existing.md |

## Decisions
| ID | Decision | By | When | Where it was said |
|---|---|---|---|---|
| DEC-1 | Version 3 before 31 July, email only, no replacement for the phone number | Lena Ortiz, product owner | 6 May 2026 | input/change-notes.md, lines 3 and 4 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| A-1 | assumed | While an offer is open, the sender can still go in with the ticket (TQ-001) | engineering, product owner |
| A-2 | assumed | An offer ends at the start of the event at the latest (TQ-002) | engineering |
| Q-1 | open | How does the sender see a waiting ticket (DEC-2, not decided)? | design lead |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
|---|---|---|---|---|---|---|
| R3 | 1 | design lead | Paul Reyes | approved | 5 December 2025 | comment in the design file |
| R7 | 1 | design lead | Paul Reyes | changes requested | 10 December 2025 | comment in the design file |
| R7 | 2 | design lead | Paul Reyes | approved | 12 December 2025 | comment in the design file |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
