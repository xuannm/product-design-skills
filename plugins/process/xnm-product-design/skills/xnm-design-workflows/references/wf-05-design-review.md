# WF-05 Design review

| Field | Value |
|---|---|
| ID | WF-05 |
| Purpose | Find what is wrong in an existing design, prove it, and say what to fix first |
| Use when | Screens, frames or a prototype exist and someone wants to know whether they are good enough for the next step |
| Not when | One aspect is asked for, such as contrast or wording (that skill alone); the question is how real people cope (WF-06); a build is compared with its design (WF-09) |
| Needs | IN-1 the design: frames, screenshots or a prototype, such as R7 of WF-13 or R7 of WF-11 |
| Also uses | IN-2 context: product, users, goal, stage; IN-3 requirements or specification; IN-4 design system; IN-5 an earlier review and decisions on record |
| Before the start | The screens can be opened or seen. If only some can, review those and name the rest |
| Skills | `xnm`, `xnm-review-summary`, `xnm-browser-check`, `xnm-prioritization`, `xnm-review-publisher` |
| Leads to | WF-06 for doubts only users can settle; WF-13 when states, texts or windows are missing, with R3; WF-07 or WF-08 when the blocking findings are closed |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Settles what is reviewed, for which goal and stage, and what this material cannot show | `xnm`, `review-intake.md` in its references | IN-1, IN-2 | R1 frame of the review | every screen has a name or number, and the limits of the material are listed | yes, two lines |
| S2 | Runs the reviews that fit and merges them | the skills of `review-chains.md` of `xnm`, then `xnm-review-summary` | IN-1, IN-2, IN-3, IN-4, IN-5, R1 | R2 findings in one table | all levels are on one scale, no problem is listed twice, and skipped reviews are named | yes, its quick mode |
| S3 | Opens each critical and major finding again at the place it names | no skill: compare the finding with the screen; `xnm-browser-check` measures it when the page can be opened | IN-1, R2 | R3 checked findings | each has a place, evidence another person can see, and its effect on the user; what did not stand is dropped; the others are marked "to verify" | critical ones |
| S4 | Decides what to fix first. Only if there is more than can be fixed now | `xnm-prioritization` | IN-2, R3 | R4 list of actions in order | every action names its finding, a concrete change and who can make it, and no critical finding is lost in the order | the first three |
| S5 | Puts the accepted findings where the team works. Only if asked for | `xnm-review-publisher` | R3, R4 | R5 comments, tracker or tickets | the user has approved the findings and the place before anything was written | no |

## Branches
| If | Then |
|---|---|
| There are only screenshots | Judge what can be seen. Focus order, behaviour and missing states go under "to verify" |
| A yes or no is wanted, such as "can this go to the developers?" | S2 includes accessibility, as the review before handover does. Answer in the first line with the findings that must be closed first. A person gives the approval |
| A finding goes against a decision on record | Quote the decision. Reopen it only with new evidence |
| The project keeps research | Say after the findings what the main choices rest on: evidence, a conflict or an assumption. An assumption is no finding |
| An earlier review exists | Say what is fixed, what remains and what is new. Old findings keep their numbers; new ones go on from the last. What was rejected with a reason is not raised again without something new |
| Reviews disagree about the same point | Keep the higher level and give both reasons. If only users can settle it, it goes to WF-06 |
| People work in it with records, roles, tables or approvals | S1 also names roles, records and how often each task is done, or that nobody knows; S2 begins with the part of `xnm-web-audit` for applications people work in |
| Many findings, or one that came back after a repair | S2 also names what lies behind them, with rival causes and how sure, and S4 puts changes at the cause first |
| The question is whether this is the right solution at all | S2 as a critique of the solution (`solution-critique.md` in the references of `xnm-review-summary`): does it serve the goal, which steps can go, what would be simpler, alternatives with what they cost. S3 and S4 only if faults were found too |
| The fixes come back | Repeat S2 and S3 for the changed screens and those they lead to |

## When something is missing
No context: take product and user from the screens, say so, and lower no level because of it. No requirements: review without coverage and say that it was not checked. No design system: judge consistency within the screens only. States that are not in the material: ask whether they exist elsewhere before calling them missing.

## Results
| Result | For whom | Made of |
|---|---|---|
| Findings with level, place, evidence, effect and proposal | designer | R3 |
| What to fix first | designer, design lead | R4, or the order of R3 |
| What could not be judged | reviewer | R1, R3 |
| Findings in the team's tool | team | R5 |

## People
The designer accepts or rejects each finding, with a reason for a rejection. A design lead is needed only when a fix changes a pattern or the direction. This is an expert review. It never stands for a test with users.

## Done when
Every critical and major finding has been seen a second time at its place, the first actions are clear, what could not be judged is named, and the reader knows whether the next step can begin.

## If it goes wrong
A finding cannot be found again: take it out, or mark it "to verify" with what is missing. There are too many findings to act on: group them by cause and show the causes first. The review shows that the flow itself is wrong: stop polishing screens, say so, and offer WF-03 for that part.

## Example
**English:** "Here are the six booking screens. We hand over on Friday. What has to change before that?"
**Vietnamese:** "Xem giúp mình bộ màn hình này trước khi chuyển cho dev, chỗ nào phải sửa trước?"

**Answer, shortened:** Not yet: two things have to change before Friday. First, screen 4 shows "Booked" before the payment is confirmed. Someone whose card is refused believes they have an appointment (critical). Second, the date can only be chosen by swiping, with no other control on the screen (major). Seven smaller points can wait. Not judged: the error states, as the six pictures show none. Do they exist? *Then the table of findings and the order of work.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
