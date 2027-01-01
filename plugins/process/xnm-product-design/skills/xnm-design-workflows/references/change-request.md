# A change request, from its arrival to the released change

Read this when somebody outside the design team asks for a change to something that is agreed or released, with or without a ticket, and wants an answer. What the change touches is found by WF-10; this page says what comes before and after it.

**Contents:** Understand it · The answer · Carrying it out · Several products or versions · Several requests at once

## Understand it
One line each, from the request; what is not there is asked of the person who sent it: what is wanted · what is wrong today, for whom · why now (law, fault, customer, cost) · where it holds: products, versions, markets · by when, and what hangs on the date · the requirement behind it, with its version.

A request often names a solution. Write the need beside it. A request without a requirement is not refused for that: the answer may be yes, the work begins when somebody has written what has to happen.

## The answer
Given soon, before the design: half a page that can be sent.

| Answer | When | Holds |
|---|---|---|
| **Yes** | the need is clear, the cost is known | what changes, what it touches, by when, who does what |
| **Yes, another way** | the need is right, the solution harms something | the other way, and what it does for the same need |
| **Not now** | it is right, and something else comes first | what it waits for |
| **No** | the harm is greater than the use, or the product does it already | the reason with its evidence, and what helps the person now |
| **Cannot be said yet** | something is missing that changes the answer | the questions, the person for each, the date of the answer |

Before a yes look at the impact: S1 to S5 of WF-10, quick for a small change. Name what people would lose who are used to the present way. Law and safety are decided by the people responsible, not by this answer. **The user reads it and sends it.**

## Carrying it out
1. Baseline of today, if there is none (`xnm-design-baseline`).
2. New behaviour: flow and states first, then the screens (WF-13). A change inside one screen goes straight to the screen.
3. Screens, documents and texts together, places marked, before beside after: "After the release" in `topic-life.md`.
4. Back to the sender: done, in which version, what to test. The ID of the request stands in the change log, so that both find each other.

## Several products or versions
A table, one row for each product: has the function or not · same answer, another one, or not touched · difference in the design · version in which it comes. "Holds for all" is a statement to be checked row by row. Not known whether a product has it: a question, never an empty cell.

## Several requests at once
Put together what touches the same screen or rule; two that contradict each other go to the one who decides, side by side. Then order them: law, harm and faults first, then fixed dates, then use against effort. One answer for each request all the same: every sender looks for their own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
