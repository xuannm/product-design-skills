# WF-01 Intake and brief

| Field | Value |
|---|---|
| ID | WF-01 |
| Purpose | Turn a request into a brief the team can start from: the problem, the scope, what is not known, and which work comes next |
| Use when | A request, a product brief, meeting notes or a list of wishes arrives and nobody has said clearly what problem it solves |
| Not when | The requirements are clear and the user wants to see something (WF-03); the input is research (WF-02) or an engineering document (WF-04); the whole project needs a plan (`xnm-design-thinking-plan`) |
| Needs | IN-1 the request, in any form |
| Also uses | IN-2 earlier research, data or attempts; IN-3 known limits: time, budget, technology, law |
| Before the start | Nothing. One sentence is enough to begin |
| Skills | `xnm-discovery-plan`, `xnm-requirements-analysis` |
| Leads to | WF-02, WF-03, WF-04, WF-10 or WF-12, as named in the brief; before a release WF-14 takes its goal from here |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Turns the request into a problem and sorts what is known, assumed and unknown | `xnm-discovery-plan` | IN-1, IN-2 | R1 problem statement with the three lists | it says who has the problem, when, and what it costs them, or which of these nobody knows | yes, five lines |
| S2 | Lists the people concerned and sorts the wishes into needs, limits, ideas and conflicts, inside and outside the scope | `xnm-requirements-analysis` | IN-1, IN-3, R1 | R2 stakeholders, scope and sorted statements | every statement has a source, and every conflict names who decides | only scope and conflicts |
| S3 | Plans how to settle the unknowns. Only if an unknown could change the problem or the scope | `xnm-discovery-plan` | R1, R2 | R3 short plan: activity, owner, end date | each activity settles a named unknown and serves a decision | no |
| S4 | Puts the brief together and names the next workflow | no skill: written from R1 to R3, nothing new added | R1, R2, R3 | R4 design brief with the next step | someone who was not there can say the problem, the user, what is out and what is open | yes, half a page |

## Branches
| If | Then |
|---|---|
| The requirements can be used and no unknown could overturn them | Next is WF-03. The open points are settled with the prototype |
| Notes, feedback or findings came with the request | Next is WF-02 with them, before anything new is collected |
| An unknown could overturn the work and there is no material on it | Hand over R3 and stop. Next is WF-02 when the notes are back |
| The input turns out to be an interface or a system description | Write only problem and scope here. Next is WF-04 |
| The request changes something already designed or specified | Next is WF-10. Write no new brief |
| Two stakeholders want different things | Put both into the brief with what each would mean, and name who decides. Do not write a middle way |
| The request names a solution | Keep it as an idea, and state the problem it is meant to solve as an assumption |

## When something is missing
No user, situation, goal or kind of product named: ask in short rounds of one to four, what turns the work most first, with choices, and wait before S1. The answer is "I do not know", or the user wants no questions: take the likeliest and mark it. No measure: propose one as an assumption. Nobody named who decides: list it first under the open questions. No limits: say that time, budget and technology were not given.

## Results
| Result | For whom | Made of |
|---|---|---|
| Design brief: problem, users, wanted outcome, limits | everybody | R4 |
| Scope and what is not in it | product owner | R2, R4 |
| Open questions, each with who can answer | the people named | R1, R2 |
| List of assumptions with the risk if wrong | team | R1 |
| What to find out first | researcher | R3 |
| Next step and why | designer | R4 |

## People
The person who gave the request confirms the problem and the scope. A stakeholder approval is needed only when money, law or a promise to customers is touched. Work that can be undone, such as a first prototype, may begin before the answer.

## Done when
Problem, user, scope and what is left out stand on one page, every assumption is marked, every open question has a role, and one next step is named with its reason.

## If it goes wrong
The sponsor insists on the solution: record it as a limit with its source, and state what it must achieve and how the team would notice that it does not. New material contradicts the brief: repeat S1 for that part and give the brief a new version. The open questions outnumber the facts: say that this is not ready for design, and hand over R3.

## Example
**English:** "Sales wants a dashboard for our customers. These are the notes from Monday. What should we do with this?"
**Vietnamese:** "Sếp nhắn muốn thêm phần tích điểm vào ứng dụng, giúp mình làm rõ yêu cầu trước khi bắt tay vào thiết kế."

**Answer, shortened:** The notes ask for a dashboard, but the problem in them is another one: customers call to ask where their order is (notes, lines 4 and 11). The brief starts from that. In scope: order status for existing customers. Out: sales reports, which only one person asked for. Assumed: customers would look it up themselves if they could. Open: how many calls are about this (support lead). Next: a small prototype of the order status, because the need is stated twice and a wrong guess is cheap. *Then the brief and the assumptions.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
