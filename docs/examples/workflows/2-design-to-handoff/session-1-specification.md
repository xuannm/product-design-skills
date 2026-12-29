Synthetic example: product, people, documents and values are invented.

# Session – Send a meter reading – 14 April 2026, 11:00
Workflow: WF-07 Design to specification · Mode: standard · Status: ready for review
Next: start WF-08 with design 1.3 and R5; Henrik Aas answers OI-1 and OI-3

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | Design Meter reading | 1.3, 9 April | input/design.md, input/screens.svg, input/inventory.json |
| IN-2 | Requirements | 1.1, 27 March | input/requirements.md |
| IN-3 | Interaction notes | 8 April | input/notes.md, 1 |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1 | IN-1 |
| S2 | left out: one kind of user, one path | | |
| S3 | done | R3 | IN-1, IN-3, R1 |
| S4 | done | R4 | IN-1, R1, R3 |
| S5 | done | R5 | IN-1, IN-2, IN-3, R1, R3, R4 |
| S6 | done | R6 | IN-2, R1, R5 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Screen inventory | 1 | ready for review | specification.md |
| R3 | State matrix | 1 | ready for review | specification.md |
| R4 | Missing cases | 1 | ready for review | specification.md |
| R5 | Specification | 1 | ready for review | specification.md |
| R6 | Traceability | 1 | ready for review | specification.md, trace.json |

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
| A-1 | assumed | Requirements 005 and 013, read from the design, are wanted | product owner |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
|---|---|---|---|---|---|---|
| R5 | 1 | engineering | Tomas Berg | comment | 14 April 2026 | input/notes.md, 4 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
