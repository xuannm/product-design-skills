# Choosing between designs

For two or more designs, flows or ways of the same thing: which one, and why. Not for a list of features (`xnm-prioritization`), a direction before anything is drawn (`choosing-direction.md` of `xnm-art-direction`), how two pictures look (`xnm-visual-design-review`), whether to pay for it at all (`business-case.md` of `xnm-requirements-analysis`) or a running experiment (`xnm-ab-test-plan`).

**Two options and one fact that decides: say it in three sentences and stop.** The steps are for options that each win somewhere, a dispute, or a choice costly to undo.

**Contents:** 1 same footing · 2 what must hold · 3 situations · 4 criteria · 5 judge · 6 given up · 7 turn it round · 8 recommend · weak and strong · sources

## 1. The same footing
- Write the question and the goal it serves. Goal missing: take the likeliest, call it assumed.
- Put beside the options what is there today, or the usual way. It is the **reference**.
- Same task, real content, window and state for all. One is drawn further than the others: say so; polish is no evidence, and a state nobody drew is "not shown", not "missing".
- Two that differ only in detail are one. If you made one of them, say so.

## 2. What must hold
A must is a line that no advantage makes up for: harm, access for everybody, law, a contract, a **confirmed** technical or business limit, the main task can be finished. Each has a source and a test with yes or no. Often there is none: then skip this part, invent none. "Should feel modern" and "the team prefers" are criteria at most; if somebody called one a must, answer that by name.

| Result | Then |
|---|---|
| holds | goes on |
| fails, can be repaired | compare the repaired version, with what the repair costs and takes away |
| fails, cannot be repaired | **out**, however good the rest is; stays in the report with the reason |
| not known | goes on, marked; nothing is recommended without this check as its condition |

All fail: say so, and do not crown the least bad. A business limit can be lifted by the person who owns it, by name; harm and law are not ours to weigh.

**Limits that are no must are costs.** Ask three ways: to **build** (parts, data, services, time), for the **business** (rules, contracts, money, brand), to **run** (who answers, checks, translates and keeps it up, on the first day and a year later). The last is forgotten most. Each is confirmed, said or assumed; effort comes from those who do the work, or is called a guess.

## 3. Situations
Three to five, taken from research, support or logs, else assumed and called so: the usual one · the first time · when it goes wrong · the largest real case · the people it serves worst. For each: who, how often, what a mistake costs. Walk every option through every situation, step by step, and note **where it breaks**.

Do not average. An option that is a little better every day and fails in the rare case that costs money or trust has that failure in the first lines of the answer. If the options win in different situations, look first whether both can be had: by role, by moment, by window.

## 4. Criteria
Three to six, fixed before judging:
- **From the goal, as a result for somebody:** "finds the free slot while on the phone", not "uses a calendar", "clean" or "intuitive".
- **Each once.** "Fast", "few steps" and "efficient" are one; split in three it counts three times.
- **It tells these options apart.** Where all are alike it decides nothing here, however important it is: name it and leave it out.
- **Importance:** decisive, important or minor, with the reason from the goal. Ask: "all options are at their worst everywhere; what would you lift to its best first?" That weighs the difference that is really there, not the word. Whoever owns the goal sets it; until then it is your proposal and called so.

## 5. Judge
One criterion through all options, then the next, so that a good impression does not spread. Against the reference: much better, better, same, worse, much worse. In every cell **what was seen and what it rests on**: measured · observed elsewhere · constraint · judgement (as in `xnm-design-decision-record`) · **not known**, which is a fair entry and never "same".

Judgement gives a range ("same to better"), not a point. What a study of another product showed is no measurement of this one, and a number proves only what was measured: that all finished does not show that they understood. Several judges: each alone first, then talk about the cells where they differ.

**Words first.** The table of words is the result; usually it is enough. Marks only for three options or more, four criteria or more, or people who weigh differently, and only to test the choice: by `scripts/compare_options.py`, which works out part 7 and prints no totals. No decimals, percentages or "8.4 against 7.9": the difference would come from the marks, not from the designs.

## 6. What is given up
- One that is nowhere better than another and somewhere worse falls out.
- For the rest, in pairs: **gets · gives up · who pays · how often · can it be softened**. Every option gives something up; one that does not has not been looked at.
- Name the exchange: "One tap less every day against twelve wrong orders a month: worth it?" Only the owner of the goal can answer, and this question is worth more than the table.
- Taking the best part of another option makes a **new option**: it gets a column of its own and goes through parts 2 and 3 as well. Often the two parts do not live together.

## 7. Turn it round
Does the choice still stand when
1. all criteria count the same, and each in turn counts more or less;
2. each uncertain cell comes out against the leader;
3. somebody else's order of importance is taken (support, business, the second group of users)?

**Firm:** nothing turns it; if it all hangs on one criterion, name it. **Depends:** name what turns it and to which option. If it is an importance, more study does not help: the owner decides. If it is a cell, that is the thing to find out, cheaply. **Close:** say so; take the one easier to undo, or try both with people (`xnm-usability-test-plan`; live and with enough visitors `xnm-ab-test-plan`). What could not turn the choice needs no further look.

The result goes against your own judgement: look for the criterion that is missing, add it openly and judge all options again. Never move importance until the favourite wins.

## 8. Recommend
One of: **choose** · choose **if** (condition, who checks) · **combine** · **both**, by situation · **try first** · **none**. Then, as much as the reader needs, each point in one place only:

```
Choose: <option>, because <the one or two differences that decide>
Gives up: <what, who pays, how it is softened>
Out: <option: the must it fails, source> 
| What decides (importance) | <reference> | A | B |      what was seen, what it rests on
Breaks: <situation: which option, where>
How sure: firm | depends on … | close · turns to <option> if …
To decide or check: <question, by whom, cheapest way>
```
It is an argument from the material and not a measurement; a person decides. Costly or disputed: `xnm-design-decision-record` keeps it, with what turns it round as "Reopen when".

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Must | "Must be simple" | "Works by keyboard: contract, annex 2. B cannot: dragging is the only way" |
| Criterion | "Usability 30 %" | "Sees a double booking before saving: decisive, each one cancels a class" |
| Cell | "B: 4 out of 5" | "B: worse. The clash shows only after saving (seen, screen 6)" |
| Given up | "A is slightly less flexible" | "A: the two planners lose moving by hand, about 30 times a day (said)" |
| Sure | "A wins with 7.9 to 7.4" | "A, unless speed for the planners counts more than clashes. That is the head of planning's decision" |
| Out | "C scored lowest" | "C was best for speed and is out: it shows patients' names in the corridor" |

## What this rests on
| Used for | Source | How far it goes |
|---|---|---|
| Options that fail a must go; closely ranked ones all go to the person who decides; doubt matters only if it could change the order | NASA, Systems Engineering Handbook, 6.8, https://www.nasa.gov/reference/6-8-decision-analysis | Practice of engineering, carried over to design by us |
| Importance from the difference that is there; change one input at a time | UK Government Analysis Function, "An Introductory Guide to MCDA", https://analysisfunction.civilservice.gov.uk/policy-store/an-introductory-guide-to-mcda | Guidance for public spending; its weighing in numbers is not taken over |
| Importance asked for by the bare word ignores that difference | Fischer 1995, https://doi.org/10.1006/obhd.1995.1048 | Research: two experiments, read in summary |
| What is split into parts gets more weight | Weber, Eisenführ, von Winterfeldt 1988, https://doi.org/10.1287/mnsc.34.4.431 | Research, read in summary |
| Each thing judged by itself, the whole last | Kahneman, Lovallo, Sibony, "A Structured Approach to Strategic Decisions", MIT Sloan Management Review 2019 | Judgement resting on research into interviews |
| Trading one thing against another; dropping what is nowhere better | Hammond, Keeney, Raiffa, "Even Swaps", Harvard Business Review 1998 | A method, read in summary |
| Trying a structure on situations, noting where qualities pull apart | Software Engineering Institute, Architecture Tradeoff Analysis Method | Practice for software, carried over by us |
| Comparing with a reference in words | Stuart Pugh, *Total Design* (1991) | A known method, not read again |

The number of criteria and situations, the ranges and the kinds of answer are our own judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
