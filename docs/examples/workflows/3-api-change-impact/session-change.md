Synthetic example: product, people, documents and values are invented.

# Session – Ticket API 3.0, what it touches – 7 May 2026, 16:00
Workflow: WF-10 Change and impact · Mode: standard · Status: ready for review
Next: Samir Dogan, developer, confirms R2 and answers TQ-001 and TQ-002

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | Ticket API, new version, and the notes of the change meeting | v3.0, 4 May 2026 | input/api-v3.0.md, input/change-notes.md |
| IN-2 | Requirements, screens, texts, tests | 1.2, 15 December 2025 | input/existing.md |
| IN-3 | Ticket API before | v2.4, 17 November 2025 | input/api-v2.4.md |
| IN-4 | Links between requirements, screens and tests | 15 December 2025 | input/existing.md, trace.json |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1 | IN-2, IN-3 |
| S2 | done | R2 | IN-1, IN-3, R1 |
| S3 | done | R3 | IN-2, IN-4, R1, R2 |
| S4 | done | R4 | IN-2, R2, R3 |
| S5 | done | R5 | R2, R3, R4 |
| S6 | done | R6 | R2, R3, R5 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Baseline before the change | 1 | ready for review | impact.md |
| R2 | Change list, CHG-001 to CHG-007 | 1 | ready for review | impact.md |
| R3 | Impact matrix | 1 | ready for review | impact.md, trace.json |
| R4 | New cases and questions | 1 | ready for review | impact.md |
| R5 | Update plan and regression checklist | 1 | ready for review | updates.md |
| R6 | Decision record DEC-2, not decided | 1 | ready for review | decision.md |

## Decisions
| ID | Decision | By | When | Where it was said |
|---|---|---|---|---|
| DEC-1 | Version 3 before 31 July, email only, no replacement for the phone number | Lena Ortiz, product owner | 6 May 2026 | input/change-notes.md, lines 3 and 4 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| A-1 | assumed | While an offer is open, the sender can still go in with the ticket (TQ-001) | engineering, product owner |
| A-2 | assumed | An offer ends at the start of the event at the latest (TQ-002) | engineering |
| A-3 | assumed | The app has to ask for the status itself (TQ-003) | engineering |
| Q-1 | open | How does the sender see a waiting ticket (DEC-2)? | design lead |
| Q-2 | open | Who sends the email to the recipient (TQ-004)? | engineering, UX writer |
| Q-3 | open | What does app 5.8 get after 31 July (TQ-005)? | engineering |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
