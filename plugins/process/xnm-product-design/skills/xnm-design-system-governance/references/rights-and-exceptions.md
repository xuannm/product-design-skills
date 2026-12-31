# Who decides, and what happens when people disagree

Read for decision rights, contributions of different size, contradicting needs, exceptions, escalation. The model and the process for contributions stand in the skill; weighing the matter itself: `trade-offs.md`.

## 1. Which model
Choose by three facts, not by fashion: **how much a difference harms** (rights, safety, brand under contract → more central), **where the knowledge is** (special users, many domains → more shared), **who has time that somebody pays for**. Contributions "beside the job" are no model.

| Model | Fails by | Early sign | Then |
|---|---|---|---|
| Central | queue, far from the products | teams build round it; requests older than two releases | give single areas to teams, with the right to decide |
| Federated | nobody is free, parts drift | reviews wait, three styles inside the core | named keepers with paid time; one person with the last word |
| Hybrid | unclear who decides what | the same question twice, two answers | the table below |

Structure follows the organisation: a system shared by teams that never talk will show their borders. Change the model when the sign lasts, not after one quarrel.

## 2. Rights by kind of change
One name for each cell; a group is heard, a person decides.

| Change | Decides | Must be heard | May stop it |
|---|---|---|---|
| repair, contract kept | keeper of the part | | |
| addition, default as before | keeper of the part | design, code, accessibility | whoever answers for accessibility |
| new part or role | keeper of the system | teams who need it, teams who will get it | whoever answers for accessibility or has to keep it |
| breaking | keeper of the system, with a plan for moving | all who use it, as far as known | a team that is harmed and has no way over: until there is one |
| meaning of a sign, core pattern | keeper of the system with product leads | support, research | |
| brand | owner of the brand | keeper of the system | whoever answers for accessibility |
| departing locally from a "must" that is no floor | keeper of the rule | the team | whoever answers for accessibility |
| departing locally from a "should" | **the team**, in writing | | |

**A stop carries its reason and the condition under which it ends.** Whoever decides is the one who answers for what follows; a right without the duty to keep it going is only a veto.

Decide as low as the effect reaches: hits one product → there; several → the system; can hardly be undone → higher and slower. Easy to undo → decide today, look again.

## 3. As much process as weight
| Contribution | Way | Not needed |
|---|---|---|
| repair, text, missing state | change, one look, out with the next release | proposal, meeting |
| small addition | short need, talk before building, look at design, code, accessibility | full research |
| large addition, new part | need agreed first, then concept, then build; keeper named; starts `experimental` | |
| a finished part, unasked | welcome as evidence of the need; **not** as something that must be taken | |

Talk before anybody builds: a no after three weeks of work costs the next contribution. Say who finishes: the giver, the system, or both. Often the need is the contribution and the core builds it; count that as one.

## 4. Two products want opposite things
1. Say each as **who, task, condition, what goes wrong**, without a solution.
2. Look for the condition that differs. Found: a property, a variation, or two parts, each with "when". Only the default is in dispute: `new-or-not.md` of `xnm-component-spec`, part 4.
3. Not found: one is taste, habit or an old promise. Evidence decides: tasks done, errors, reach. No evidence: the way that is easier to leave.
4. The one who does not get it hears what they do now, and what would open the question again.
5. Write it down (`xnm-design-decision-record`).

The largest product is not right by size: its case is often the best known and least typical. Nor is the mean of both wishes a solution; it fits nobody.

## 5. An exception asked for
| Ask | Leads to |
|---|---|
| Does the system fail this user, or this plan? | user: likely valid. Plan: for a time |
| What is lost by keeping the rule, what by breaking it, for whom? | the weighing in `trade-offs.md` |
| Could the next team say the same? | then it is a change of the system, not an exception |
| Can it be taken back, by whom, when? | day, name, sign |

**Asked to go below a floor** (`trade-offs.md`, part 2): the system does not grant it, whatever the date. Measure first: text needs 4.5 : 1, large text, controls and icons that carry meaning 3 : 1 (WCAG 2.2, level AA). Then say what *can* ship by then: a brand colour that is too pale stays on the logo, decoration and large areas, and a darker relative carries text, controls and icons with a meaning; a part that is not accessible waits, or the older one stays. If somebody ships it anyway, that is a **known defect** accepted by the person who answers for law and risk, by name, with a day for the repair. It is not an exception and never stands in that register.

Answer in days, not weeks: whoever waits builds anyway. A register with what, where, why, until when; look through it on a set day. **Expired and still there** is a decision nobody took: renew with a reason, repair, or make it the rule.

Kinds of exception, and what is not open to one: `one-or-several.md` of `xnm-pattern-library`. 

## 6. Disagreement goes up, once
Keeper of the part → keeper of the system → **one named person above both**, with a time at each step. What goes up: the question in one sentence, both options at their best, what is agreed, what each costs, what happens if nothing is decided. The one above chooses between them or says what is missing; no third design from above. After that both carry it. Risks to people do not wait for the order of steps.

## Good when
Any team can say who decides on its wish and by when · refusals have a way on · small repairs are out in days · "must" is rarely departed from and "should" often enough to learn from · the keeper can be away for a month.

**Too stiff:** requests fall, own parts rise, exceptions asked for after release. **Too loose:** every wish is taken, properties grow, nobody can say what the system would refuse. Both look like peace.

Sources, read on 31 December 2026: steps with product teams, one-offs that stay with the product: [Brad Frost](https://bradfrost.com/blog/post/a-design-system-governance-process/). Concerns with and without evidence, disagreement in levels: [GOV.UK, accessibility strategy](https://design-system.service.gov.uk/community/accessibility-strategy). Tiers instead of single permissions: [A List Apart](https://alistapart.com/article/design-dialects-breaking-the-rules-not-the-system/). Table of rights, signs and questions: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
