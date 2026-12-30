# WF-04 Technical input to design

| Field | Value |
|---|---|
| ID | WF-04 |
| Purpose | Get from what engineering has written to a design the system can really deliver, with the unconfirmed parts in plain sight |
| Use when | The start is an API, a specification, a sequence or state diagram, a list of events or known limits |
| Not when | The input is what people want (WF-03); a design exists and the API changed (WF-10); only the questions to engineering are wanted (`xnm-technical-input-to-design`) |
| Needs | IN-1 engineering documents |
| Also uses | IN-2 purpose, users, requirements; IN-3 design system or existing screens |
| Before the start | The version and date of each document are known, or marked unknown |
| Skills | `xnm-technical-input-to-design`, `xnm-sequence-model`, `xnm-state-machine-model`, `xnm-interaction-flow-design`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-figma-to-prototype` |
| Leads to | WF-06 to test it, with R7; WF-13 for the final screens, with R3, R4 and R7, once no blocking question is open |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists what the system can do, how fast, how it fails and where it stops | `xnm-technical-input-to-design` | IN-1, IN-2 | R1 capability table | every row names document and place, and is marked stated, inferred or unknown | yes, for the main task |
| S2 | Draws the exchange or the life cycle to find the holes. Only if several systems answer each other, or an object has statuses | `xnm-sequence-model`, `xnm-state-machine-model` | IN-1, R1 | R2 model with its gaps | every request has an answer, a failure and a time limit, or a question; every state has a way out or is an end | no |
| S3 | Designs the path of the user on top of it | `xnm-interaction-flow-design` | IN-2, IN-3, R1, R2 | R3 interaction flow | each step rests on a row of R1 or on a question, and success is shown only after it is confirmed | yes |
| S4 | Says what the user sees while the system waits, refuses, fails or recovers | `xnm-states-and-feedback-design` | R1, R2, R3 | R4 state matrix | late, refused, failed, out of date and no connection each have a screen answer, or a reason why they cannot happen | waiting and failure |
| S5 | Looks for situations the documents do not mention | `xnm-abnormal-case-finder` | R3, R4 | R5 missing cases | each case that can cost money, data or safety has a proposal or a question | only those cases |
| S6 | Writes the questions and wishes to engineering | `xnm-technical-input-to-design` | R1, R2, R3, R4, R5 | R6 numbered questions and requests | each has its effect on the user, the options, what is assumed for now, and who answers | yes, the blocking ones |
| S7 | Makes screens or a prototype, with the assumed parts marked | `xnm-figma-to-prototype`; numbered screens in text where nothing can be built | IN-3, R3, R4, R5, R6 | R7 screen proposal or prototype | every part that rests on a question carries its number, simulated behaviour is marked, and waiting, refused and no answer can be tried | yes, rough |

## Branches
| If | Then |
|---|---|
| Two documents disagree | Quote both places, take neither as the truth, design for the safer one and ask |
| The documents say nothing about time or errors | Leave the value open. Design for a wait of unknown length |
| The system cannot do what the task needs | Write a request with what the user gains, and design the version without it |
| The user learns the result only later | Show "sent" and "confirmed" as two states, and what happens if the confirmation never comes |
| Answers come back | Update R6 with name, date and source, then only the screens that carry these numbers |
| There is only a diagram as a picture | Write down what was read from it and have engineering confirm that first |

## When something is missing
No purpose or user: name the tasks that the capabilities allow, ask which one is meant and for whom, and wait. Nobody can say: take the likeliest, mark it, and list the question for the product owner. No owner on the engineering side: address the questions to a role. No design system: plain components. Nothing can be run here: say that the model was read, not checked by a script.

## Results
| Result | For whom | Made of |
|---|---|---|
| What the system can and cannot do | designer | R1, R2 |
| Interaction flow | team | R3 |
| State matrix with missing cases | designer, developer | R4, R5 |
| Questions and requests | engineering | R6 |
| Prototype or screens | everybody | R7 |
| Trace from document to screen | reviewer | R1, R7 |

## People
The engineer who owns the system answers R6 in writing or in one session. Until then the design is a proposal. Nothing goes to specification while a blocking question is open.

## Done when
Every step of the flow rests on a source or a numbered question, every way the system can fail has an answer on the screen, and engineering has a list it can answer without reading the design.

## If it goes wrong
An answer overturns the flow: go back to S3 for that part and keep the rest. No answer comes: keep the assumption visible, say which screens would change, and mark only these blocked. The document changes while the work goes on: compare the versions first, with WF-10 if much rests on it.

## Example
**English:** "Backend sent the API for refunds. Can you work out the screens from it?"
**Vietnamese:** "Bên kỹ thuật vừa gửi tài liệu API đặt lịch, từ đó giúp mình dựng luồng màn hình và các trạng thái nhé."

**Answer, shortened:** A refund takes two steps in this API: accepted at once, confirmed later (`refunds.md`, section 2). So there are four screens, and the third says "requested", not "refunded". Blocking: TQ-001, what comes back when the card has expired? The document lists no such error. Assumed for now: the refund fails and support is offered (screen 4, marked). Wish: a date by which the money arrives. *Then the capability table, the state matrix and the questions.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
