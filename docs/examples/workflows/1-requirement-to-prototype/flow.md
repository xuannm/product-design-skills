# R2 Main flow and R3 prototype question

Synthetic example: product, people, documents and values are invented.

Version 1. Rests on R1. Section numbers of the technical note (LIM) refer to `input/limits.md`.

## Main flow (R2)
Outcome: the loan has a later due date, and the member knows it. Trigger: the due date is near and the work is not finished.

| Step | Screen | Member | System | Requirement |
|---|---|---|---|---|
| 1 | EXT-010 My loans | sees the loans, soonest date first; chooses Extend | offers Extend only where it knows no reason against it | 001, 003, 005 |
| 2 | EXT-020 Extend this loan? | reads new date and fee; agrees or goes back | has sent nothing yet | 002, 006 |
| 3 | EXT-020, waiting | can wait or go back to the list | asks the desk system once | 010 |
| 4 | EXT-030 Extended | sees the new date and the fee | shows it only after the answer `EXTENDED` | 002, 007, 008 |

Three points where the path turns:

```mermaid
flowchart TD
  list["EXT-010 My loans"] -->|Extend| ask["EXT-020 Extend this loan?"]
  list -->|"limit, safety check, overdue"| why["Reason at the loan, no button"]
  ask -->|agree| wait["Waiting for the desk system"]
  wait -->|EXTENDED| done["EXT-030 Extended"]
  wait -->|RESERVED| no["EXT-040 Cannot be extended"]
  wait -->|"15 s without answer"| open["EXT-050 Not known yet"]
  open -->|"check again: new date"| done
  open -->|"check again: old date"| not["EXT-060 Not extended"]
  not -->|try again| ask
```

The turn that decides the design is the difference between what the app knows before the request and what only the answer tells. Limit, safety check and overdue are in the list, so the member never starts in vain. A reservation is not (LIM 1), so that refusal can only come after the member has agreed.

## The flow, checked by script
`flow.json` holds the states of one extension request.

```bash
python3 plugins/process/xnm-product-design/skills/xnm-state-machine-model/scripts/flow_check.py docs/examples/workflows/1-requirement-to-prototype/flow.json
```

```text
# Flow check: Extending one loan

7 states, 10 transitions: 0 errors, 1 points to review, 32 undecided cells in the state-by-event table.

| # | Level | Kind | Where | Finding |
|---|---|---|---|---|
| 1 | review | guards | Result not known | Event 'member checks again' is split by guards [date has changed] [date has not changed] [no answer]: check that they exclude each other and cover every case. |

## State-by-event table

Each `?` is a case nobody has decided: fill it as a next state, ignored ("ignores") or not possible ("not_possible"). Final states are left out.

| State | answer extended | answer reserved, limit or check_due | member agrees | member checks again | member chooses extend | member goes back | member tries again | no answer after 15 seconds |
|---|---|---|---|---|---|---|---|---|
| My loans | ? | ? | ? | ? | Confirm extension | ? | ? | ? |
| Confirm extension | ? | ? | Waiting for the answer | ? | ? | My loans | ? | ? |
| Waiting for the answer | Extended | Refused | ? | ? | ? | ? | ? | Result not known |
| Result not known | ? | ? | ? | Extended / Not extended / Result not known | ? | ? | ? | ? |
| Not extended | ? | ? | ? | ? | ? | ? | Confirm extension | ? |

Final states, not in the table: Extended, Refused. Ask of each event what happens when it comes then.

## Not checked

- not checked: event not handled: no "events" list says which events every state must answer
```

How the review point and the open cells were read: the three guards exclude each other. The open cells are actions that the state does not offer, for example "try again" in the list. One is a real case: the member goes back while the app waits. The request goes on, and its result then stands at the loan in the list.

## Prototype question and scope (R3)
**Question:** when an extension is refused or its result is not known, do members understand which due date counts and what they can do now?

**Decision that depends on it:** whether the app can go out without the reservation in the list (Q-3), or has to wait for that change.

| | Choice | Why |
|---|---|---|
| Look | plain, no brand | no design system was given; the look is not a proposal |
| Texts and data | real wording, invented loans | the question is about understanding |
| Behaviour | working logic for all six results | a refusal nobody can reach cannot be tested |
| Breadth | one task, no sign-in, no menu | the rest is not in question |
| Simulated | desk system, its answers, waiting times, email | marked at the top and in the test controls |
| Afterwards | thrown away; the texts and the state list stay | it holds no code meant for the product |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
