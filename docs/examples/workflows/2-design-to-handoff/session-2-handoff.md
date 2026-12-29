Synthetic example: product, people, documents and values are invented.

# Session – Send a meter reading – 15 April 2026, 15:00
Workflow: WF-08 Developer handoff · Mode: standard · Status: ready for review
Next: Tomas Berg, developer, looks at R6 and answers OI-4; Henrik Aas decides OI-1

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | Design Meter reading | 1.3, 9 April | input/design.md, input/inventory.json |
| IN-2 | Specification, R5 of the card session-1-specification.md, not approved | 1, 13 April | specification.md |
| IN-4 | Design system, as far as the frame list names it | 9 April | input/design.md, last two sections |
| IN-5 | Final texts | 9 April | input/design.md; input/notes.md, 2 |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1, R7 | IN-1 |
| S2 | partial: read from the frame list, not from a design file | R2 | IN-1, IN-4, R1 |
| S3 | done | R3 | IN-1, IN-2, R1 |
| S4 | done | R4 | IN-2, R1 |
| S5 | done | R5 | IN-1, IN-5, R1 |
| S6 | done | R6 | IN-2, R1, R2, R3, R4, R5 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Design 1.3 without 40:340, as in the baseline record | 1.3 | approved | handoff.md, baseline record |
| R2 | Components and tokens | 1 | draft | handoff.md |
| R3 | States and behaviour | 1 | ready for review | handoff.md, specification.md |
| R4 | Specification against design | 1 | ready for review | handoff.md |
| R5 | Assets | 1 | ready for review | handoff.md |
| R6 | Handoff package, ready with named gaps | 1 | ready for review | handoff.md |
| R7 | Frame 40:340 "unusually high" of design 1.3 | 1.3 | changes requested | input/design.md |

## Decisions
| ID | Decision | By | When | Where it was said |
|---|---|---|---|---|
| DEC-1 | Customers with more than one meter are not in this release | Henrik Aas, product owner | 8 April 2026 | input/notes.md, 3 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| Q-1 | open | Photo required when the use is high? (OI-1) | product owner with billing |
| Q-2 | open | Limit for unusually high use (OI-2) | billing |
| Q-3 | open | Replaced meter (OI-3) | product owner |
| Q-4 | open | How long to wait for billing, and can it be asked again? (OI-4) | engineering |
| Q-5 | open | Darker secondary text for the whole product? (finding 1) | design system |
| Q-6 | open | Is there a second language? | product owner |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
|---|---|---|---|---|---|---|
| R1 | 1.3 | design lead | Ines Falk | approved | 9 April 2026, 14:12 | channel #meter-reading; input/notes.md, 2 |
| R7 | 1.3 | design lead | Ines Falk | changes requested | 9 April 2026, 14:12 | channel #meter-reading; input/notes.md, 2 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
