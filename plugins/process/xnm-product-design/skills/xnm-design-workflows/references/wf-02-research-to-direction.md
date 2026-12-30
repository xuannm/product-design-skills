# WF-02 Research to direction

| Field | Value |
|---|---|
| ID | WF-02 |
| Purpose | Get from what people said and did to a direction for the design that others can check back to the evidence |
| Use when | Interview notes, feedback, tickets or research findings exist and the team asks what to design |
| Not when | There is no material yet (WF-01, or `xnm-user-interviews` for a guide); the notes come from testing a prototype (WF-06); only the themes are wanted (`xnm-qualitative-analysis`); requirements are wanted and not a direction (WF-12) |
| Needs | IN-1 notes, transcripts, feedback or findings |
| Also uses | IN-2 research questions or the brief; IN-3 numbers: survey, analytics; IN-4 what is known about the present product |
| Before the start | Each piece of material can be told apart: who or which channel, when. If not, number the pieces and say what is unknown |
| Skills | `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-ux-statistics`, `xnm-persona-jtbd`, `xnm-journey-map-service-blueprint`, `xnm-prioritization`, `xnm-ideation`, `xnm-findings-presentation` |
| Leads to | WF-03 to try the direction, with R3 and R5 as its research; WF-12 if requirements are to come first, with R1; WF-01 if the problem turns out to be another one |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Orders the material and finds the patterns, with what was seen apart from what it may mean | `xnm-qualitative-analysis`; `xnm-research-synthesis` if several studies or notes and numbers speak to the same question | IN-1, IN-2 | R1 themes with evidence and gaps | every theme names its participants as "n of N", and what speaks against it stands beside it | yes, the strongest themes |
| S2 | Checks what the numbers can carry. Only if a statement rests on numbers | `xnm-ux-statistics` | IN-2, IN-3 | R2 note on the numbers | every number used later has its sample and its uncertainty, or is marked as not usable | only for the main claim |
| S3 | Says who the users are and what they try to get done | `xnm-persona-jtbd`; `xnm-journey-map-service-blueprint` if the experience crosses channels or teams | R1, R2, IN-4 | R3 user needs | every need points to a theme or is marked assumed | one to three needs, no persona |
| S4 | Turns needs into opportunities and ranks them | `xnm-prioritization` | R1, R2, R3 | R4 ranked opportunities | each one is a need or an obstacle, not a feature, and its rank has a reason | yes, the first three |
| S5 | Finds two or three directions and recommends one | `xnm-ideation` | R3, R4, IN-4 | R5 direction with its alternatives | the recommendation names the opportunity it serves, what speaks against it and what would show it wrong | yes, one direction |
| S6 | Shapes it for the people who decide. Only if others have to agree | `xnm-findings-presentation` | R1, R4, R5 | R6 short report or slides | the decision wanted stands on the first page | no |

## Branches
| If | Then |
|---|---|
| The material is already analysed | Take it over as R1. Check that each finding has a source, and mark those that have none |
| Sources contradict each other | Look whether they come from different groups or situations. If not, keep both and make it a research gap |
| There are few voices, or only complaints | Say for whom the material cannot speak, call the direction a bet, and offer a guide for more interviews |
| Notes and numbers disagree | `xnm-research-synthesis`: same group, time, version and definition? Never settle it by an average |
| Somebody doubts the insights, or much hangs on them | Have them checked with `xnm-research-review` before S4 |
| The evidence points away from what was ordered | Say it in the first line with the evidence, and offer to change the brief (WF-01) |
| No direction is wanted yet | Stop after S4 |

## When something is missing
No research questions: work with "what stands in people's way" and say so. No information about the participants: leave the groups open and invent no persona. No numbers: say how many participants, never how common something is. Notes that hold only summaries: use them, without quotations.

## Results
| Result | For whom | Made of |
|---|---|---|
| Synthesis and insights with evidence | team | R1, R2 |
| User needs | designer | R3 |
| Opportunities in order | product owner | R4 |
| Recommended direction and alternatives | those who decide | R5, R6 |
| What research has not answered | researcher | R1, R2 |

## People
Someone who was in the sessions checks the themes, because grouping by similar words can miss the meaning. The product owner chooses the direction. It stays a recommendation until then. The choice, what spoke against it and what would reopen it are kept with `xnm-design-decision-record`.

## Done when
Every insight leads back to its sources, observation and interpretation are apart, the opportunities have an order with reasons, a direction is recommended or left out on purpose, and the gaps are named.

## If it goes wrong
No pattern holds: say that the material does not carry a direction, and list what to ask next. A theme rests on one source: call it a single observation and let nothing depend on it alone. New notes arrive: add them to S1 and repeat only the needs and opportunities whose themes changed.

## Example
**English:** "We talked to seven customers about reordering. Notes are attached. Where should the design go?"
**Vietnamese:** "Đây là ghi chép phỏng vấn và góp ý của khách, giúp mình xem nên thiết kế theo hướng nào."

**Answer, shortened:** Start with the last order, not with search. Five of seven people (P1, P2, P4, P5, P7) reorder nearly the same basket and rebuild it by hand. P3 never does: she buys for events. Direction: open the last basket and let people change it. Against it: nobody was asked about prices that changed since. It is wrong if people empty the basket and begin again. Not answered: customers who stopped ordering, as none were interviewed. *Then the themes with quotations and the opportunities.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
