# WF-14 Release and learn

| Field | Value |
|---|---|
| ID | WF-14 |
| Purpose | Say before a release what it should change, look afterwards whether it did, and carry what was learned into the next work |
| Use when | Something is about to be released or is live, and somebody wants to know whether it helps people and what to do next |
| Not when | The build is compared with its design (WF-09); only the measures are wanted (`xnm-ux-metrics-heart`); only one funnel is to be read (`xnm-behavior-analytics-review`); an experiment is only planned (`xnm-ab-test-plan`) |
| Needs | IN-1 what is released, for whom, and what it should change: brief, requirement or R7 of WF-12 |
| Also uses | IN-2 numbers from before; IN-3 numbers since the release; IN-4 what people said since: support, reviews, sessions; IN-5 decisions and insights it rests on; IN-6 faults it was released with: R6 of WF-09 |
| Before the start | It is known whether the release has happened. After it, nothing is written as if it had been predicted |
| Skills | `xnm-ux-metrics-heart`, `xnm-design-decision-record`, `xnm-behavior-analytics-review`, `xnm-qualitative-analysis`, `xnm-ux-statistics`, `xnm-research-repository`, `xnm-prioritization` |
| Leads to | WF-10 to change what is live, with R6; WF-12 when an insight or a requirement has to change; WF-01 when the problem is another one |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Chooses few measures: what should move, what must not get worse, how each is counted | `xnm-ux-metrics-heart` | IN-1, IN-2, IN-6 | R1 measures with value now, period and events | each measure can turn out badly, one guards against harm, and a value nobody knows is "unknown", not zero | yes, one measure and one guard |
| S2 | Writes what is expected and what would show it wrong, then stops until the day to look. After a release it is an explanation, not a prediction | `xnm-design-decision-record` | IN-1, IN-5, R1 | R2 prediction with the day to look | it names group, direction, value now and the result that would refute it | yes, two sentences |
| S3 | Reads the numbers. Only if IN-3 exists | `xnm-behavior-analytics-review` | IN-2, IN-3, R1 | R3 what happened, and whether the count can be trusted | what else changed in the period stands beside it, and no number is given a reason yet | yes, the main measure |
| S4 | Reads what people said and where they got stuck. Only if IN-4 exists | `xnm-qualitative-analysis` | IN-4, IN-6 | R4 themes from use | each theme counts its sources, and people who could not use it at all are looked for, not only those who wrote | the strongest theme |
| S5 | Compares with what was expected and says how sure it is | `xnm-ux-statistics` for the difference; `xnm-design-decision-record` for the prediction | R1, R2, R3, R4 | R5 outcome: came true, did not, or cannot be told | cause is claimed only from an experiment or a comparison that rules out the rest | yes, in words |
| S6 | Decides with the team what follows: keep, correct, take back, look closer | `xnm-prioritization` | IN-6, R4, R5 | R6 next steps in order | each names the evidence behind it and who decides | yes |
| S7 | Puts the lesson where the next project finds it. Only if the project keeps research or decisions | `xnm-research-repository` | IN-5, R2, R5 | R7 proposed entry: insight goes up, down or stays | the prediction stands as it was written, and nothing was entered without a yes | no |

## Branches
| If | Then |
|---|---|
| The release is still to come | S1 and S2, the events for the developers, and the day to look. Then stop |
| Nobody measured before | Say that a change cannot be shown. Take a settled stretch after the first weeks as the value for later changes; it says nothing about this one. Or compare groups that got it at different times (`without-a-split.md` of `xnm-ab-test-plan`) |
| Two versions run side by side | S5 follows the plan of `xnm-ab-test-plan`, and nobody decides before its planned end |
| The numbers rise and the complaints too | Show both. Look at who gained and who lost before anything is called a success |
| Something harms people, money or data | Do not wait for the day to look. Report it first, with what can be switched off |
| There are few users | No percentages. Watch five people with the live product: a plan from `xnm-usability-test-plan` |
| It is too early | Say from when on a statement is possible, and give what can be seen without a verdict |

## When something is missing
No goal: take it from the brief or the requirement, mark it, have it confirmed. No analytics: support cases, reviews and sessions, without a share of users. No prediction: call the comparison an explanation. No record of other changes in the period: ask who released what, and lower how sure it is. A segment is not recorded: say for whom nothing can be told.

## Results
| Result | For whom | Made of |
|---|---|---|
| What to measure, with the events to log | developer, analyst | R1 |
| Prediction and day to look | team | R2 |
| What happened, how sure, and what cannot be told | product owner, team | R3, R4, R5 |
| Next steps in order | product owner | R6 |
| Entry for research and decisions | researcher, next project | R7 |

## People
Analyst or developer confirms that the events count what they say. The product owner decides whether to keep, correct or take back. Privacy is settled with who is responsible for it before anything new is recorded.

## Done when
The expectation and the result stand side by side, "it worked" is said only as far as the evidence reaches, each next step has somebody who decides, and what was learned can be found without this chat.

## If it goes wrong
The numbers cannot be trusted: correct the counting first, and decide nothing on them. Everybody reads the result as they wished: go back to the sentence written in S2. No difference shows: say whether there is none or whether too few people were seen.

## Example
**English:** "The new cancellation page has been live for a month. Did it do what we hoped, and what now?"
**Vietnamese:** "Trang hủy lịch mới chạy được một tháng rồi, có hiệu quả như mình nghĩ không, giờ làm gì tiếp?"

**Answer, shortened:** Partly, and it cannot be told how much is due to the page. Fewer people call to cancel: 310 calls before, 240 since. But reminders were switched on in the same week. What did not come true: people were expected to move the appointment instead of cancelling it, and that share stayed the same. Eight of 21 messages say why: the free times appear only after cancelling. First step: show them before. *Then the measures, the comparison and what to watch next.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
