# WF-06 Prototype validation and iteration

| Field | Value |
|---|---|
| ID | WF-06 |
| Purpose | Find out whether a prototype does what it is meant to do, and improve it for reasons that can be shown |
| Use when | A prototype exists, and either a test has to be prepared or feedback and notes have to be turned into changes |
| Not when | There is nothing to try yet (WF-03); only a review of screens is wanted (WF-05); only a test plan is wanted (`xnm-usability-test-plan`) |
| Needs | IN-1 the prototype and its goal |
| Also uses | IN-2 scenarios or requirements; IN-3 session notes, recordings or feedback; IN-4 earlier findings |
| Before the start | Choose the entry. Nothing has been tried yet: start at S1. Notes or feedback exist: start at S4 and take goal and tasks from the material as R1, marked assumed |
| Skills | `xnm-usability-test-plan`, `xnm-cognitive-walkthrough-goms`, `xnm-heuristic-evaluation`, `xnm-prototype-test-readiness`, `xnm-browser-check`, `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-prioritization`, `xnm-figma-to-prototype`, `xnm-design-change-log` |
| Leads to | WF-13 for the final screens when the main task holds, with R6; WF-07 if they are final already; WF-02 or WF-01 when the idea does not |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Says what has to be learned, which tasks are critical and how they are tried | `xnm-usability-test-plan` | IN-1, IN-2, IN-4 | R1 test plan with tasks | each question can turn out badly for the design, and each task belongs to a question | yes, one question, up to three tasks |
| S2 | Walks the critical tasks as an expert | `xnm-cognitive-walkthrough-goms`; `xnm-heuristic-evaluation` for the whole prototype | IN-1, R1 | R2 expert findings | each finding names step and reason, and is labelled "expert review" | yes, the main task |
| S3 | Checks that the prototype will survive the sessions, then stops for them. Only if sessions are planned | `xnm-prototype-test-readiness`; `xnm-browser-check` runs its tasks where a browser can be driven | IN-1, R1 | R3 go or no go | every task can be finished, and blockers are fixed or their task is dropped | yes |
| S4 | Reads what people did and said. Only if IN-3 exists | `xnm-usability-test-plan` for sessions with tasks, `xnm-qualitative-analysis` for other feedback, `xnm-ux-statistics` for measured values | IN-3, R1 | R4 findings from users | each finding names its participants as "n of N", and nothing from R2 is in it | yes, the main task |
| S5 | Decides what changes, and why | `xnm-prioritization` | IN-4, R2, R4 | R5 changes in order | each change names its finding and whether an expert or users stand behind it | yes |
| S6 | Makes the changes | `xnm-figma-to-prototype`, in the file of the prototype | IN-1, R5 | R6 next version | each accepted change can be seen in it, and it has a new version number | critical ones |
| S7 | Walks the changed tasks again and records what changed | `xnm-cognitive-walkthrough-goms`; `xnm-browser-check` for the scenarios that exist; `xnm-design-change-log` with two Figma versions, otherwise a table: before, after, reason | R1, R5, R6 | R7 change log with recheck and remaining risks | each change is rechecked or named as not rechecked, and the tasks beside it still work | no |

## Branches
| If | Then |
|---|---|
| No users can be reached | Do S1, S2 and S5 to S7. Call it an expert review, and leave the questions for users open |
| The feedback is an opinion, such as "I do not like the blue" | Keep it with its author, ask what they tried to do, and do not count it as a user finding |
| Percentages are wanted from a few sessions | Give counts. Offer a measured test for the number |
| Experts and users disagree | Show both. For the task and the people studied, the sessions count |
| The idea fails, not a detail | Stop refining. State it with the sessions that show it, and go to WF-02 or WF-01 |
| The notes name no version | Use them as hints, and check each point in the present version first |

## When something is missing
No goal: take it from the main path and mark it. No scenarios: write them from the main task. Only a summary of the sessions: list it as reported, without counts or quotations. The prototype cannot be opened: plan from the description and leave out S2 and S3.

## Results
| Result | For whom | Made of |
|---|---|---|
| Test plan and readiness | whoever runs the sessions | R1, R3 |
| Expert findings | designer | R2 |
| Findings from users | team | R4 |
| Recommended changes | designer, product owner | R5 |
| Revised prototype | everybody | R6 |
| Change log and remaining risks | team | R7 |

## People
People run the sessions, with the consent of the participants. The designer accepts the changes. The product owner decides when a finding touches the scope.

## Done when
**Before a test:** plan and tasks exist and the prototype is ready, or its blockers are named. **With feedback:** each finding has led to a change, a decision not to change, or an open point, and the changed tasks were walked again.

## If it goes wrong
The prototype breaks in a session: record the task as not tested, not as failed. A change makes another task worse: take it back. The same problem returns after two rounds: the cause lies earlier, so go back to the flow (WF-03, S2).

## Example
**English:** "We tried the sign-up with five people yesterday. My notes are in here. What do we change?"
**Vietnamese:** "Tuần sau mình cho khách dùng thử bản này, giúp mình chuẩn bị nội dung thử và xem còn vướng gì."

**Answer, shortened:** (to the first request) Change the code step first: four of five people (P1, P2, P3, P5) left the app to find the code and came back to an empty form. Version 3 keeps what they typed. Second, "workspace" was read as an office by P2 and P4. It is now "team". Both tasks were walked again by an expert review, not with users. Still open: whether people understand the free trial, as no task covered it. *Then the findings and the change log.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
