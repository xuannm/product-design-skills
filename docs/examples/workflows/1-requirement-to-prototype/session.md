Synthetic example: product, people, documents and values are invented.

# Session – Extend a loan, member app – 16 March 2026, 16:30
Workflow: WF-03 Requirement to prototype · Mode: standard · Status: ready for review
Next: Mara Lindqvist, product owner, decides Q-1 (one extension or two) in the meeting on 19 March

## Inputs
| ID | What | Version or date | Where |
|---|---|---|---|
| IN-1 | PRD "Extend a loan" | v0.3, 9 March | input/prd.md |
| IN-2 | Technical limits, Jonas Pahl | 11 March | input/limits.md |

## Steps
| Step | State | Result | Rests on |
|---|---|---|---|
| S1 | done | R1 | IN-1, IN-2 |
| S2 | done | R2 | R1 |
| S3 | done | R3 | R1, R2 |
| S4 | done | R4 | R2, R3 |
| S5 | done | R5 | R1, R2, R4 |
| S6 | done | R6 | R1, R4, R5 |
| S7 | done | R7 | R4, R6 |

## Results
| ID | What | Version | Status | Where |
|---|---|---|---|---|
| R1 | Requirement list | 1 | ready for review | requirements.md |
| R2 | Main flow | 1 | ready for review | flow.md, flow.json |
| R3 | Prototype question and scope | 1 | draft | flow.md, last section |
| R4 | Prototype, first version | 1 | draft | not kept; review.md says what was different |
| R5 | Screens and states | 2 | ready for review | states.md |
| R6 | Review of the first version | 1 | draft | review.md |
| R7 | Prototype, second version, with reasons | 2 | ready for review | prototype.html, review.md |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
|---|---|---|---|
| A-1 | assumed | Two extensions per loan, the second one for EUR 2.00 | product owner |
| A-2 | assumed | An overdue loan cannot be extended in the app | product owner |
| Q-1 | open | PRD section 3 says two extensions, section 5 says one. Which counts? | product owner |
| Q-2 | open | How many calls are there today, and what is the target? | product owner, desk |
| Q-3 | open | Can the list of loans say that a tool is reserved? | engineering |
| Q-4 | open | Does the app name a phone number of the desk? | desk |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
