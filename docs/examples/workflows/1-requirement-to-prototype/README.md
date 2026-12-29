# Example 1: from a requirement to a prototype

Synthetic example: product, people, documents and values are invented.

A product requirement document (PRD) and a developer's note become a prototype that people can click through. Workflow: WF-03 Requirement to prototype, standard mode.

## The request
> Here is the PRD for extending a loan, and a note from our developer. We meet on Thursday. Make something we can click through, and tell me what is still open.

> Đây là tài liệu yêu cầu cho tính năng gia hạn mượn đồ, kèm ghi chú của bạn lập trình. Thứ Năm bên mình họp. Làm giúp mình một bản bấm thử được, và cho mình biết còn điểm nào chưa rõ.

Input: [input/prd.md](input/prd.md) (IN-1) and [input/limits.md](input/limits.md) (IN-2).

## Why a workflow, and why this one
- The request names several results that build on each other: a prototype, its states and the open points. A list of requirements alone would be one skill, `xnm-requirements-analysis`.
- The first input that exists is a PRD, so the work starts at S1 of WF-03. The developer's note is short and limits the design; it is an extra input, no reason for WF-04.
- Nothing exists yet that could be taken over: no card, no earlier design.

## Answer
The prototype is [prototype.html](prototype.html). Save the file and open it in a browser. It runs without a network. Six loans show the six cases that matter: free, with a fee, reserved, limit reached, safety check due, overdue. The controls beside it switch to empty, loading, failure and no answer.

To settle on Thursday:
1. **One extension or two?** Section 3 of the PRD says at most twice, section 5 says once. The prototype takes two, because the fee in section 4 needs a second one. A control shows the other reading.
2. **What if the desk system does not answer?** The extension may have been made, and a second try would count again. The prototype says "We do not know yet", names the date that counts and offers only a check. This is not in the PRD and needs a yes.
3. **Can the list say that a tool is reserved?** Today the member learns it only after agreeing. This is a question for engineering.

Not in it: payment, waiting list and reminders, as the PRD leaves them out. The look is plain and no proposal.

## How the work went
| Step | Skill | Took | Made | Gate |
|---|---|---|---|---|
| S1 | `xnm-requirements-analysis` | IN-1, IN-2 | R1 [requirements.md](requirements.md) | passed: each requirement has a source; two that follow from the technical note are marked as proposed |
| S2 | `xnm-interaction-flow-design` | R1 | R2 [flow.md](flow.md) | passed: the main task runs from start to end |
| S3 | `xnm-prototype-plan` | R1, R2 | R3 [flow.md](flow.md#prototype-question-and-scope-r3) | passed: one question is named |
| S4 | none: simple HTML from R2, there is no Figma design | R2, R3 | R4 prototype, version 1 | passed: the main task can be done, simulated parts are marked |
| S5 | `xnm-states-and-feedback-design`, `xnm-abnormal-case-finder` | R1, R2, R4 | R5 [states.md](states.md) | passed: each critical requirement has its failure state |
| S6 | `xnm-review-orchestrator` | R1, R4, R5 | R6 [review.md](review.md) | passed: each requirement is shown, left out on purpose or open |
| S7 | `xnm-states-and-feedback-design`, then the HTML | R4, R6 | R7 [prototype.html](prototype.html), version 2, with its reasons in [review.md](review.md#reasons-for-the-design-r7) | passed: no critical finding is open |

Branch taken: the requirements contradict each other on the main task. Both readings are shown, and the one that fits the rest of the PRD is built as an assumption.

## What was missing
| Missing | What was done |
|---|---|
| Which rule counts, one extension or two | Assumption A-1, question Q-1, and a switch in the prototype |
| What happens to an overdue loan | Assumption A-2: not in the app. The loan shows why |
| A number for "fewer calls" | Question Q-2. No number was made up |
| Behaviour without an answer | Derived from the technical note, marked as proposed |
| Design system (IN-3) | Plain components; said in the answer |
| Research (IN-4) | The estimate of the desk stays an estimate |
| Text of the email | Named as not in the material |

## Review checklist
It stands at the end of [review.md](review.md#review-checklist), sorted by who has to answer. No person has reviewed or approved anything in this example.

## Session card
[session.md](session.md) holds the state at the end. It is enough to go on in another chat.

```bash
python3 plugins/process/xnm-product-design/skills/xnm-design-workflows/scripts/session_check.py docs/examples/workflows/1-requirement-to-prototype/session.md
```

```text
# Session check

2 inputs, 7 steps (7 done), 7 results: 0 errors, 0 to review.

## Not checked

- not checked: decisions: the card has no such section
- not checked: reviews: the card has no such section
```

"Not checked" is right here: nothing has been decided and nothing has been reviewed, so the card has no such tables.

## What comes next
After the meeting the work goes on at S6 with the answers as a new input. When the wording on EXT-040 and EXT-050 is settled, WF-06 tests it with members.

## What was checked, and what was not
- The logic of the prototype was walked by a script in a simulated page (Node with jsdom): every state in [states.md](states.md), a double press, going back during a wait, and the focus after each change of screen.
- The prototype was **not** looked at in a browser, on a phone or with a screen reader.
- `evals/scripts/run_script_evals.py` runs the commands of this example again, compares their output, and checks that the page loads nothing from outside and that every ID used in it exists.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
