# Session card

One card for one job. It holds where the work stands, so that it can go on in another chat, on another day or with another person. Copy the template, fill what is known and leave the rest out. Everyday jobs need ten lines.

## Template
```
# Session – <project or feature> – <date and time>
Workflow: WF-03 Requirement to prototype · Mode: standard · Status: draft
Next: <one action, who does it>

## Inputs
| ID | What | Version or date | Where |
| IN-1 | PRD "Guest checkout" | v0.4, 12 March | prd.md |

## Steps
| Step | State | Result | Rests on |
| S1 | done | R1 | IN-1 |
| S2 | done | R2 | R1 |
| S3 | done | R3 | R1, R2 |
| S4 | partial: no token file | R4 | R2, R3 |
| S5 | pending | | |

## Results
| ID | What | Version | Status | Where |
| R1 | Requirement list | 2 | ready for review | requirements.md |

## Decisions
| ID | Decision | By | When | Where it was said |
| DEC-1 | Guests may pay without an account | Dana, product owner | 14 March | meeting notes, line 12 |

## Assumptions and open questions
| ID | Kind | Text | Settled by |
| A-1 | assumed | Guests give an email address | product owner |
| Q-1 | open | How long is a cart kept? | engineering |

## Missing
| ID | What | State | Touches | Done instead | Go on when |
| M-1 | Token file of the design system | inaccessible | S4 | plain components | design system owner gives access |

## Reviews
| Result | Version | Kind | By | Outcome | When | Where it was said |
| R1 | 1 | design lead | Kim | changes requested | 15 March | comment in the file |
```

**For a topic that lives through several versions** (`topic-life.md`) two more tables, and "Part 4 of 7, next version" in the first line:
```
## Versions
| Version | Date | Shown to | Where | What changed, and who asked |
| V2 | 21 March | engineering, product owner | page "V2" in the design file | swap needs a yes of the other (F-3) |

## Feedback
| ID | Said, in their words | By, where | Kind | Answer and reason | In version |
| F-3 | "They must agree first" | Dana, meeting 18 March | limit | taken in | V2 |
```
- **States of a step:** `pending`, `in work`, `done`, `partial: <what is missing>`, `left out: <reason>`, `blocked: <what it waits for>`.
- **Missing** lists what a step needs and does not have. States: `missing`, `inaccessible`, `incompatible`, `unknown`, and `available` once it has arrived. **Touches** names the steps and results that wait for it; such a step is `partial` or `blocked`, never `done`. When it arrives, take up exactly these. Leave the table out when nothing is missing.
- **Rests on** names inputs and results. It is what tells you, after a change, which results are out of date.
- A result that changes gets the next version number. The old one stays named in the reviews that saw it.
- Leave personal data, secrets and passwords out of the card.

## Resume
1. Read the card, then open the results it names. The files count, not the card: if they disagree, say so and correct the card.
2. Compare the versions of the inputs with the present ones. Everything that rests on a changed input is out of date.
3. Say in two or three lines where the work stands and what comes next, and go on. Do not ask again for what the card holds.

## Continue from something that exists
No card, but a prototype, a specification or a brief: enter it as a result, note what is not known about it (who approved it, which requirements it rests on), check it against the gate of the step that would have made it, and start at the next step.

## Hand over to another person
Give the card, the results it names, and three sentences: what is decided, what is open, what to do first. The receiver needs nothing from this chat.

## From one workflow to the next
"Leads to" names the next workflow and the results it takes. "Needs" and "Also uses" there say the same from the other side.
1. Enter each result as an input of the new card, with its version and where it came from: `IN-2 | State inventory, R5 of WF-03 | v2 | states.md`.
2. Its open questions, assumptions and decisions go over with it and keep their IDs. A screen, a text and a requirement keep theirs too.
3. It passes the gate of the step that would make it, or that step is done again. A result is not made a second time because its name is another one here.
4. What the next workflow expects and the last one did not make stands under Missing, on the first day and not at the end.

## After a change
Mark the changed input, follow "Rests on" downwards, and list the results to check again. Make only those again. For a larger change use WF-10.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
