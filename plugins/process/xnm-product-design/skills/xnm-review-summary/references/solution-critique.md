# Critique of the solution

Not "is this screen well made?" but "is this the right thing to make, and is there too much of it?" Use it when somebody asks whether the approach is right, what could go, what would be simpler or what else one could do; before much money goes into a design; and as part 4 of `deep-review.md`. It works alone, from a flow, a prototype, a few screens or a description, without a full review.

**Order:** goal → what the design does for it → needless steps → simpler → alternatives → recommendation. Stop where the question is answered: "what can go?" needs no alternatives.

**Contents:** 1. What is it for? · 2. Is each step needed? · 3. What could be simpler? · 4. What else could one do? · 5. Recommendation · Weak and strong · Example (invented) · In the report

## 1. What is it for?
Write one line for each goal, in the words of the business:

**goal → who has to do what differently → what in this design brings that about → how one would see it**

Goals come from the brief, requirements or strategy. None there: ask one question. No answer: take the most likely goal, call it **assumed**, and say what would change with another. A sentence such as "we need a dashboard" is a solution: ask what somebody will decide with it.

Look for the place where the line breaks:

| Break | Sign | Say |
|---|---|---|
| **Another problem is solved** | the design is good at something the goal does not need | which part of the goal nothing on the screens touches |
| **Not to be solved here** | what holds people back is price, trust, delivery or a rule | what the design can still do, and who has to move first |
| **A stand-in for the goal** | it raises clicks, visits or entries, not what they stood for | the real result, and a second measure that would show harm |
| **Paid by somebody else** | support, the warehouse or the customer gets the work that is saved here | who, and how much, if known |
| **Goals against each other** | one screen is to sell, inform and collect data | which one goes first; what the others lose |
| **At the users' cost** | the goal is reached because people do not notice | `xnm-persuasive-design-review` |

Result for each goal: **serves it · in part · does not · cannot be told from this material**, with the place that shows it.

## 2. Is each step needed?
List the steps as they are, also the ones outside the screens (waiting, looking something up, asking a colleague, a mail). For each: **what would be missing, and for whom, if it were gone?**

| Answer | Then |
|---|---|
| nothing | **take out** |
| the same thing as at another step | **combine** |
| something, but not yet, or not for everybody | **move**: later, or only when it applies |
| something the system already knows or can work out | **let the system do it**, shown and easy to correct |
| a decision only this person can make | **keep**, make it easy |
| protection from loss, error or fraud, a proof, a duty by law or contract | **keep**, as light as it can be |

Go through them in this order: what is taken out needs no simplifying.

**Before a step is struck out:** ask why it is there. An approval, a second person, a reason, a summary, a confirmation or a record may protect somebody who is not in the picture. Reason found and still valid: keep it, or name what protects instead. Reason not known: "looks needless; ask [whom] what it guards against", never "remove". A step without a known reason is a question, not a fault. What each kind of control guards against, and when it may become lighter: "What a control protects" in `controls-and-data.md`, references of `xnm-web-audit`.

Fewer steps are no aim in themselves. Count what costs people something: decisions, typing, remembering, waiting, changing place. Kinds of friction and how to compare two ways: `effort.md` in the references of `xnm-interaction-flow-design`.

## 3. What could be simpler?
People who improve something tend to add and overlook what could be taken away. So look for it on purpose, from large to small:

1. **The whole:** could the need be met without this feature: by a default, a message, a rule, a part that exists?
2. **Cases:** are rare cases shown to everybody? Is one screen serving two kinds of people?
3. **Steps:** part 2.
4. **Choices and fields:** which answer does nobody use afterwards? Which choice is nearly always the same?
5. **On the screen:** what says the same thing twice?

For each chance: what goes, who gains what, **who loses something**, and where the work goes. Complexity that only moves to support, to a later step or to the rare case is not simpler; say so. Then walk through the new way once with the worst exception and once with somebody who does it every day. If it breaks there, it is not simpler either.

## 4. What else could one do?
Whoever sees one design judges it more kindly than beside others. So set at least **the design as it is** and **the smallest version that meets the goal** side by side, and one or two that really work differently. Three or four columns are enough.

Really different means that something else brings the result about. Ways to get there: another order · somebody else does it, or the system · earlier or later · decide first, correct afterwards · by exception instead of every time · another channel · remove the reason for the task. The same steps in another layout are no alternative.

Describe each as a line of steps, not as a drawing, unless drawings are asked for. Compare all on the same lines:

| | As it is | Smallest | Alternative |
|---|---|---|---|
| How it reaches the goal | | | |
| First time · every day | | | |
| When something goes wrong | | | |
| What it needs: service, data, people, rules | | | |
| Effort (estimate, or by the team) | | | |
| **What gets worse, for whom** | | | |
| What has to be true for it | | | |
| How hard to take back | | | |

Every column has something under "what gets worse". An alternative without a drawback has not been thought through. Limits of technology or law that are confirmed hold for all; one that breaks them is marked so, not hidden. If two or more stay in the race and the choice is disputed or costly: `compare-options.md`.

## 5. Recommendation
One sentence: **keep · take away · change one part · go another way**, and why it serves the goal best. Then: what is given up; **when the other choice would win**; the assumption on which most rests and the smallest way to check it before building. If two are close, say so, and name what decides.

"Keep it" is a full result. Do not make up an alternative to have one, and do not call the newest one best. None of this is measured: it is an argument from the material, and says so. The decision is a person's; if it is costly or disputed, `xnm-design-decision-record` holds it. To work out the chosen way: `xnm-ideation` or `xnm-interaction-flow-design`; to put it to people: `xnm-prototype-plan`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Goal | "It does not support business goals." | "The goal is fewer empty rooms. Nothing in the flow happens when nobody comes." |
| Step | "Too many steps, remove the approval." | "The approval stops no empty room. Ask the office manager what else it guards against; if only double use, the calendar already prevents that." |
| Simpler | "Simplify the form." | "Purpose and number of guests are asked and shown nowhere again. Take out both; the kitchen loses a hint it may use: ask." |
| Alternative | "Consider a modern wizard." | "No approval; whoever does not check in within ten minutes loses the room. Worse for people who come late." |
| Recommendation | "Option B is the best solution." | "B, if people can check in at the door. If not, the reminder with one press to cancel." |

## Example (invented)
Booking a meeting room. **Goal** (given): "Rooms are booked and stand empty; that has to stop." **Flow:** choose day → choose room → purpose, guests → send → office manager approves → mail → room is taken.

**Goal:** does not serve it. The design controls who books; the trouble is who does not come. **Steps:** purpose and guests: used nowhere, take out after asking the kitchen. Approval: costs half a day of waiting, and no reason is on record: ask. Mail: combine with the calendar entry.

| | As it is | Smallest | Release |
|---|---|---|---|
| Reaches the goal by | nothing | a reminder an hour before, "still needed?", one press to cancel | check-in at the door; free again after ten minutes |
| Every day | wait for approval | book at once | book at once, one press at the door |
| Goes wrong | manager is away | reminder is not read: room stays empty | somebody is late and loses the room |
| Needs | the manager's time | calendar, message | a sign or a code at each door |
| What gets worse | – as today – | relies on people's good will | strict to latecomers; cost per door |
| Has to be true | approval changes who comes | people know an hour before | people accept losing a room |

**Recommendation:** take the approval away if no other reason for it turns up, and begin with the reminder. It can be live soon and shows how many cancel. If rooms still stand empty, add the release. **Check first:** look at one week of bookings: how many of the empty ones were known to be off an hour before?

## In the report
```
## Does it serve the goal? (goal, given or assumed · serves, in part, does not, cannot tell · place)
## What can go (step · what it is for · take out, combine, move, system, keep · who loses something · to ask)
## Alternatives (the table) 
## Recommendation · given up · when the other wins · what to check first
```
Leave out what was not asked. A needless step that harms people now is also a finding with a level; the rest of this page has no levels.

**Sources:** overlooking what could be taken away: Gabrielle Adams, Benjamin Converse, Andrew Hales and Leidy Klotz, "People systematically overlook subtractive changes", Nature 592 (2021). Judging one design or several: Maryam Tohidi, William Buxton, Ronald Baecker and Abigail Sellen, "Getting the Right Design and the Design Right" (CHI 2006); there it was users who judged, carried over to reviewers by us. The order take out, combine, rearrange, simplify: common in work improvement, see Art Smalley, "The Art of Lean" (Lean Enterprise Institute). Excess friction against justified friction: Cass Sunstein, "Sludge Audits" (Behavioural Public Policy). Read as abstracts or pages. The breaks, the table and the rules are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
