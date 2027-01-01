# What does a change touch?

Read when a requirement, rule, role, process or system changes and somebody asks what follows, for whom, and whether to do it. Only the technology or the design changes: `feasibility.md` of `xnm-technical-input-to-design` and WF-10 of `xnm-design-workflows`.

## Method
1. **Say the change in one line:** before → after, from when, why, asked by whom, source. "New refund policy" is no change; "refund up to 60 days instead of 30, from 1 March" is. A project that keeps a change log gives it an ID, `CHG-<nnn>`, in one count with the changes of the design.
2. **Follow the traces** from the thing that changes:
   - what **names** it: requirements, rules, steps, screens, texts, tests, manuals, contracts;
   - what **uses its result**: later steps, other decisions, reports, partners, bills, pay;
   - what **says the same elsewhere**: the same rule in another channel, country, form, spreadsheet or in people's heads;
   - what **assumed the old state**: limits, staffing, stock, deadlines, promises to customers;
   - what it **needs others to be able to do**: a payment provider, a partner, an old system. A change can fail on one thing that was never asked.
   Go on from each hit until nothing changes any more. Search all files for the ID that changes: that finds what names it. `trace_check.py` of `xnm-spec-traceability` shows only missing links, and an old test that names a changed requirement still counts there: list the change under `changes`, and let a test name it only once it was adapted. What has no ID is found by asking those who do the work.
3. **Look at each area once:** customers · roles, authority, workload · process and handovers · rules and controls · data, old records and reports · events and interfaces · screens and texts · law and contracts · support and training · measures and targets · other changes at the same time. Mark each: **touched** (shown) · **perhaps** (reason) · **looked at, not touched** · **not known** (who knows). An area left out in silence reads as "nothing".
4. **For each group of people:** what do they stop, start, do differently, keep? How many, how often? **What do they lose:** time, a say, income, routine, standing? What else changes for them in the same weeks? Averages over groups hide the one that carries the change. A group that must act so that the benefit comes, and gains nothing, is the largest risk.
5. **Cases already running.** For each open state (`xnm-state-machine-model`): old way to the end, new way from now, or by choice? Which date counts: application, event or decision? Who tells those concerned? Old records: move, keep, or mark?
6. **Rate by what happens,** not by a sum of points: **work or a right stops, or money, data or safety is harmed**, also a little and unnoticed · **work is done differently** · **to know about**. Beside it: can it be taken back, until when, how.
7. **Decide.** Benefit, cost with the work done again, delay for what is promised, urgency (law, safety, a date), and what happens without it. Choices: accept · a smaller version · later · refuse. The owner of the thing decides, not the analyst; the decision goes to `xnm-design-decision-record` when it is costly or disputed.
8. **Afterwards:** bring requirements, models, rules, tests and texts to one new version; check them with `model-consistency.md`. Agree how one will see that people really work the new way, and what makes us go back.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-16 | The change is stated as before and after, with date, reason and source | M |
| REQA-17 | Every area is marked touched, perhaps, not touched or not known; the list says what it rests on | M |
| REQA-18 | Running cases and old records have a rule and a date that counts, or an open question with its owner | C |
| REQA-19 | Each group touched has what stops, starts, stays and is lost; a group that loses is named | M |
| REQA-20 | Taking it back is described, or the point after which it is impossible | M; C for money, rights or safety |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Result | "Impact: high (7.5 of 10)" | "Stops work: 40 open refunds between day 31 and 60 have no rule. Done differently: support. Not known: the partner shops' contract." |
| People | "Users need training." | "Shift leads lose the right to refuse and get the complaints. Nobody has spoken with them." |

## Output
**For a meeting that decides:** the verdict, then the decisions, few enough for the time there is. For each: the choices with what each costs in money and for whom, the one you advise (always one, also when the data is thin: say so), who decides, and what happens if nobody does. Then the work by person, with the last day on which one can still turn back. No requirement list: that is for those who build, afterwards.

**For those who carry it out:** verdict first (accept, smaller, later or refuse, with the one thing that must be settled before), then
`| # | Area | What is touched (ID) | Before → after | Who | Mark | Effect | To do, owner | Until |`
and running cases, groups, taking it back, not known.
