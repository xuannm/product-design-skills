# Is it worth it, and can it be done?

Read for a business case, a feasibility study, or "should we do this at all". It prepares a decision; the sponsor takes it, and finance owns the figures. Direction, position, price and what one customer brings: `xnm-ux-strategy`. Ranking many items: `xnm-prioritization`. How many people a problem touches, from product data: `xnm-behavior-analytics-review`.

## Method
1. **The decision:** what is to be decided, by whom, until when, and what money or time it releases. Often it is only the next step: then only that is released, with a rough range for the whole beside it and the result that would mean stop.
2. **The need, without the solution.** Whose problem, how large, since when, with evidence. "We have no app" is a missing solution.
3. **Options, at least three:** leave it as it is · the smallest that reaches the goal, also without software (a rule, a role, training) · the proposal; a larger one if somebody wants it. All are measured against the first. "As it is" is a forecast: volume grows, contracts end, people leave; not free, and not painted black.
4. **Must-haves first.** What an option has to fulfil is written down before the options are judged. One that fails is out, whatever else it offers. "As it is" stays as the yardstick even if it fails; it can then no longer be recommended.
5. **Can it be done?** For each option left:

   | Side | Ask |
   |---|---|
   | Technical | Does it exist, fit and carry the load? `xnm-technical-input-to-design` |
   | Data | Are they there, good enough, allowed for this use? `data-in-use.md` of `xnm-domain-model` |
   | Operation | Who runs it on an ordinary Monday, at the peak, when it fails? |
   | People | Do those who must work differently gain or lose? Who can do it, and has time? |
   | Law and contract | What has to be cleared, by whom? Flag it, do not conclude |
   | Time | What must be finished first? Which date is fixed, and why? |
   | Money | Is it there in the year it is needed, also for running it? |

   Status: yes, on condition, no, not known; with evidence. **No average:** one "no" that cannot be moved ends the option. "Not known" gets the smallest test that settles it, its upper cost, and beforehand which result means stop.
   **Buy, build or with a partner** is a choice between options, not a matter of belief. Ask of each: does it set us apart, or does everybody need the same (then rather buy)? How much of the *must-haves* does it meet unchanged; every change to a bought product comes back with each new version. Who can change a rule, how fast, at what price? Who holds the data, and how do we get out? Will we have people for it in five years? What if the supplier or partner ends it? A demonstration is no evidence; try your own odd cases.
6. **Benefits as a chain:** what the solution allows → who does what differently → which result changes → what that is worth. The middle is where cases fail. Each benefit has an owner, today's value, the time it starts and how it is measured.
   - Part them: **money that really stays** · **time set free** · **loss or risk avoided** · **not in money**. Time set free is money only if somebody says what happens with it.
   - The same benefit counts once: faster handling and fewer staff hours are often one.
   - Write down who is worse off.
7. **Costs over the whole life:** build or buy, change to work, moving data, both ways side by side, training, the time of our own people, running, support, changes, switching off. Money already spent is left out: it is gone in every option.
8. **Calculate only with figures that were given.** Low, likely and high, each with source and date; the formula is shown; all options over the same period. Discount rate and period come from finance. A missing figure stays empty with the question that would find it. A "usual" return of other firms is not put in its place.
9. **Try to break it.** Which two or three assumptions carry the result? How far may each fall until the answer turns over? Late by half a year, half the use, costs at the high end: does it still hold? Estimates of one's own project tend to be too good; compare with similar ones that are finished.
10. **Recommend:** go · go to the next point of decision, on conditions · stop · leave it as it is. With what would change your mind, what you do not know, and when somebody checks whether the benefit came.

**Without figures** the answer is not "no case": say what it hangs on, which one figure would decide, the cheapest way to get it.

## Example (invented)
A form saves 6 minutes in each of 20,000 cases a year: 2,000 hours. One hour costs 30, building it 90,000, running it nothing extra. All hours turned to use: 60,000 a year, in time and not in cash; the cost is covered after 1.5 years. The decision looks at three years, so 30,000 a year are needed: it holds only while at least half of the freed hours end a payment (overtime, temporary staff) or go into work worth as much. **Which of the two, and how many hours, is the question for the head of operations,** not the 6 minutes.

## Checks
| Code | Check | Level |
|---|---|---|
| REQA-10 | Options include leaving it as it is, as a forecast, and one without new software or the reason why there is none | M |
| REQA-11 | Every figure has source, date and range; none is invented; formulas are shown | C |
| REQA-12 | Feasibility is judged side by side, with evidence, without an average; a blocker stands in the verdict | C |
| REQA-13 | Every benefit has a chain, an owner, today's value and a measure; none counts twice; freed time is not called money by itself | M |
| REQA-14 | Costs cover the whole life and the change-over; money already spent is out | M |
| REQA-15 | The point where the answer turns over is given for the assumptions that carry it | M |

## Output
```
# Business case – <change> – <date> – for decision by <name> until <date>
Recommendation, in three sentences: what, why, on which conditions
## Need and goal (today → wanted)
## Options | What | Must-haves met | Benefit | Cost over <period> | Largest risk |
## Feasibility | Side | Status | Evidence | Condition or test |
## Benefits | Benefit | Kind | Chain | Today | Target | From when | Owner |
## What the result hangs on | Assumption | Low – likely – high | Turns over at | Source |
## Not known · who is worse off · when the benefit is checked
```
A benefit becomes a business requirement (`BRQ-`) with the same measure.

**Sources:** IIBA, BABOK Guide v3, on value and recommendation, including to do nothing; HM Treasury, The Green Book, on the comparison with business as usual, sunk costs, optimism and values at which the answer turns. The wording and the checks are our own.
