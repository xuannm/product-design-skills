# WF-03 Requirement to prototype

| Field | Value |
|---|---|
| ID | WF-03 |
| Purpose | Get from requirements to something people can try, early, so that the core interaction is tested before much is written |
| Use when | A PRD, a feature request or business requirements exist and the user wants to see and try the idea |
| Not when | Nobody has checked the problem (WF-01); the input is an API or state logic (WF-04); one screen or a finished design only needs to become clickable (`xnm-figma-to-prototype`) |
| Needs | IN-1 requirements or a feature request |
| Also uses | IN-2 technical limits; IN-3 design system or existing screens; IN-4 research and direction: R3 and R5 of WF-02, R6 of WF-12 |
| Before the start | It is known who the user is and what they want to get done. If not, assume it, mark it, go on |
| Skills | `xnm-requirements-analysis`, `xnm-interaction-flow-design`, `xnm-prototype-plan`, `xnm-figma-to-prototype`, `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder`, `xnm-browser-check`, `xnm-review-orchestrator` |
| Leads to | WF-06 to test it, with R7; WF-13 for the final screens, with R2, R5 and R7; WF-07 only if the screens are final already |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists what the feature must do, for whom, and what contradicts or is missing | `xnm-requirements-analysis` | IN-1, IN-2, IN-4 | R1 requirement list | every requirement has a source or is marked assumed, and the user goal is one sentence | yes, only the requirements of the main task |
| S2 | Draws the main path and the points where it can turn | `xnm-interaction-flow-design` | R1, IN-3 | R2 main flow | the main task can be walked from start to end | yes |
| S3 | Decides what the prototype must answer and how rough it may be | `xnm-prototype-plan` | R1, R2 | R3 prototype question and scope | one question is named that the prototype will answer | yes, two sentences |
| S4 | Builds the first prototype of the main path | `xnm-figma-to-prototype` | R2, R3, IN-3 | R4 prototype | the main task can be done in it, simulated parts are marked, and it was opened and went through the gate of its skill, or it says that nobody has seen it | yes |
| S5 | Adds the states that decide whether the idea holds: failure, empty, slow, no permission | `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder` | R1, R2, R4 | R5 screen and state inventory | every critical requirement has its failure state | only the critical ones |
| S6 | Runs the main task and its failures, checks the prototype against the requirements and reviews it | `xnm-browser-check` where a browser can be driven, `xnm-review-orchestrator` | R1, R4, R5 | R6 review with gaps | every requirement is shown, left out on purpose, or open, and what shuts out people who use a keyboard, enlarged text or no colour is named | a short list |
| S7 | Improves the prototype and notes the reasons | the skill of the step that has to change | R4, R6 | R7 prototype, next version, with the reasons for the design | the critical findings are solved or named as open | no |

## Branches
| If | Then |
|---|---|
| The requirements contradict each other on the main task | Show both readings, take the one that serves the user goal as an assumption, build that one |
| The request names a solution but no problem | Say it in one sentence and build the smallest prototype that shows whether it helps; offer WF-01 |
| The design depends on what a system can do | Do S1 of WF-04 for that part and mark unconfirmed behaviour in the prototype |
| No code or file can be made here | R4 is a numbered set of screens in text or simple drawings, with what happens on each action |
| Only a look at an idea was asked for | S1, S2 and S4 in one go, open it once, hand it over |
| Feedback arrives later | Start again at S6 with the feedback as an input |

## When something is missing
No target user or purpose, and the requirements do not show it: ask before S1 and wait; mark it as assumed only when the user cannot say or wants no questions. No design system: plain components, and say that the look is not a proposal. No technical limits: list the behaviour that engineering has to confirm. No requirement list at all, only an idea: settle the brief with the user first, then write three to seven requirements from it, marked as assumptions, and have them confirmed with the prototype.

## Results
| Result | For whom | Made of |
|---|---|---|
| Requirement summary | product owner | R1 |
| User flow | team | R2 |
| Prototype | everybody | R7, or R4 |
| Screen and state inventory | designer, developer | R5 |
| Reasons for the design, open questions, review checklist | reviewer | R6, R7 |

## People
Self-review before the prototype is shown. No approval is needed to build or change a prototype. A design lead sees it when it brings a new pattern. The product owner confirms assumptions about scope.

## Done when
The main task can be tried, every requirement is shown, left out on purpose or open, the critical failure states exist, and the question from R3 has an answer or a plan for getting one.

## If it goes wrong
The prototype shows that a requirement cannot work: stop refining, state it with the screen where it fails, and offer the change of the requirement. The scope grows during the work: finish the main path first and list the rest.

## Example
**English:** "Here is the PRD for guest checkout. Make something we can click through on Thursday."
**Vietnamese:** "Từ tài liệu yêu cầu này, làm giúp tôi bản dùng thử được để họp thứ Năm."

**Answer, shortened:** Prototype for guest checkout: four screens, from basket to confirmation, in `checkout.html`. Payment is simulated. Two things to settle on Thursday: whether a phone number is required (REQ-CHK-004 says yes, the form in section 3 leaves it out), and what a guest sees when the card is refused. Not in it: discount codes, as the PRD puts them in phase 2. *Then the state inventory and the requirement table.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
