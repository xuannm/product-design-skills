# From today to tomorrow: gap analysis of a process

Read when an as-is and a to-be process are compared, or when somebody asks what has to change to reach a target.

## Before comparing
- **Comparable:** both models have the same trigger, the same end results, the same kind of case and the same level of detail. Otherwise the differences come from the drawing.
- **True today:** follow a few real cases from start to end, one that went wrong among them. Where the procedure, what people say and the cases differ, all three are noted; the as-is model shows what the cases show.
- **A target:** the result that is to improve, its measure, today's value and the wanted one, and what must not get worse (errors, control, load on another team). No target: it is a list of differences, and the first question is what better means.

## Method
1. **Pair the steps by the result they give,** not by their names. Every step of both models gets one row and one word: keep, change, move (another role), merge, split, automate, remove, add. A step of today without a partner is removed on purpose or was forgotten: say which.
2. **Look for what a removed or moved step carried** besides its work: a check, a second pair of eyes, evidence for an audit, a record another team reads, the only moment somebody noticed an error. It is placed elsewhere, or its loss is accepted by a named owner.
3. **Compare beyond the steps:** results and measures · roles and who may decide · rules · data and its quality · systems · events and waits · exceptions · controls · volume at peak. Skip a line with no difference.
4. **Find the cause before the remedy.** Ask why until you reach something that can be changed, with evidence for each link; where the evidence ends, write "assumed" and how to check it. Several causes may hold at once. Name the kind: rule, role, information, system, skill, capacity, incentive. Test: if only the tool changed, would the gap come back?
5. **Find the constraint.** Faster work in front of the slowest point only makes its queue longer. Say which step limits the whole today, and which would limit it after the change.
6. **Write each gap** so that it can be closed: today, tomorrow, evidence, cause, effect, what closes it, what it depends on, how one sees that it is closed. The remedy may be a rule, a role or training; software is one of several.
7. **Decide: close, close in part, accept.** An accepted gap has an owner and a reason. Rank with `xnm-prioritization`; what other gaps depend on goes first.
8. **The time between.** Not everything changes at once: say which mixed state runs meanwhile, whether it works on its own, and what happens to cases already running (`change-impact.md` of `xnm-requirements-analysis`).

## Reading the figures
- Part **working time** from **waiting time**. Mostly the wait is the larger part, and a faster step then changes little.
- Give the median and a high value (nine of ten cases), not only the average: people complain about the slow tail.
- **Right first time:** the share that passes without going back. For steps in a row the shares multiply: four steps at 90 % leave about 66 %.
- Plausible? Open cases ≈ cases finished per day × days each takes on average (here the average, not the median), if the load is steady. Figures far from it have another scope or period.
- Same period, same kind of case, and the source, for both sides. The to-be value is a target or an estimate and is called so.

## Checks
| Code | Check | Level |
|---|---|---|
| BPM-14 | As-is and to-be have the same trigger, results, kind of case and level of detail | C |
| BPM-15 | Every step of both models is paired or marked removed or added, on purpose | M |
| BPM-16 | What a removed or moved step controlled or recorded has a new place, or an owner who accepts the loss | C |
| BPM-17 | Every gap has evidence, a cause marked shown or assumed, and a sign that it is closed | M |
| BPM-18 | Remedies answer causes; "a new system" is not the answer to a missing rule or owner | M |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Gap | "Manual today, automated tomorrow." | "Refunds wait 2 to 3 days for the second signature (12 of 15 cases, March). Cause, shown: the limit for one signature dates from when orders were smaller. Closed by: a new limit, finance lead decides. Seen closed: median wait under 4 hours." |
| Removed step | "Second check dropped." | "The second check also caught wrong account numbers (3 of 15). It moves to the entry of the account." |

## Output
`| # | Today (step) | Tomorrow (step) | Word | Gap | Evidence | Cause (shown / assumed) | Closed by | Depends on | Seen closed when | Decision, owner |`
First the verdict in two sentences: what holds the process back, and which few gaps reach the target. Then the table, controls that moved, the time between, open questions.
