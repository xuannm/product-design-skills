# Comparing two or more designs fairly

Read with `xnm-usability-test-plan` when a test is to say which design does better, before tasks and people are fixed. Live, with chance assigning real users: `xnm-ab-test-plan`. Ideas on paper: `concept-test.md` in the references of `xnm-discovery-plan`. Which design to take when nobody can be tested: `xnm-review-orchestrator`.

The aim: when the result differs, the **design** is the only thing left that can explain it.

## 1. From the word to the measure
| Step | Example (invented) |
|---|---|
| Claim | "B is easier" |
| Meant here | a first-time customer changes a booking without help |
| Seen by | done or not by the written rule; wrong turns; time of those who finish; one question on ease |
| **Main measure, one** | done without help |
| Difference that would decide | at least 15 points more; below that A stays, since rebuilding costs |
| Would speak against it | done more often, and more wrong bookings |

A measure that does not touch the word ("time on page" for easy) is thrown out now. Two measures of different kind for a word that matters.

## 2. The same people on both, or different ones?
| | Same people on all (within) | Different people for each (between) |
|---|---|---|
| Take it when | people are few, and one design teaches little about the other | seeing one spoils the other: learning, first impression, a surprise, a habit; or the session gets too long |
| Gains | far fewer people: each is compared with themselves | no traces of the other design |
| Price | order, learning, tiredness; ratings drift apart, since side by side the weaker looks worse than alone | many more people; groups may differ by chance |
| Ratings say | which of the two is preferred | how each is judged by itself |

The kind that fits a claim about **first use** is different people, or only each person's first design.

## 3. Order
- **Two designs:** half begin with A, half with B, by lot. Everybody A first shows nothing: practice and design cannot be told apart.
- **Three or more:** a balanced Latin square, in which each stands equally often in each place and follows each other one equally often (one square for an even number of designs, two for an odd one). The number of people is a multiple of its rows.
- **Tasks too:** two sets of equal difficulty, swapped between the designs; otherwise the second time is remembered.
- **Changing the order spreads the effect of the order; it does not remove it.** If A helps for B more than B for A, the comparison stays skewed. **Look:** is the gap the same in both orders? Compare also only what each person saw first. They do not fit: report the first ones, as a comparison of different people with a smaller number.

## 4. What else must be alike
| Differs without being meant | Remedy |
|---|---|
| finish, speed, real content, faults: one is a prototype, one the product | same state for both, or the claim is about this state |
| practice: people know A from daily use | newcomers; or practice with B before; or say that it measures the change-over. Old users mostly do worse with anything new at first |
| help and tone of the moderator | script; count each help; at best somebody who made neither |
| tasks taken from the strengths of one design | tasks from what people come to do, written before looking at B |
| time of day, device, place, moderator tied to one design | spread both evenly over all |
| who drops out | count everybody who began, for each design |
| several changes in B | the result holds for the bundle. Which part did it is open |

**By lot** means a list drawn beforehand, not "every second one" and not "whoever fits". With small groups draw separately for each kind that matters (newcomers, practised), so that both get as many.

## 5. How many people, how many tasks
People: from the difference in part 1, with `size-compare-rates` or `size-compare-means` of `xnm-ux-statistics`. Both reckon with different people for each design. The same people on both: for means `--paired` with the spread of the **differences**; for done or not done it depends on how many change sides (McNemar), so show that calculation: `limits-of-formulas.md` part 4, in the references of `xnm-ux-statistics`. The interval: there in the main file, below the table of commands. **This number shows that there is a difference, not that it exceeds the one that decides:** if B is truly 15 points better, the whole interval lies above 15 in only about 1 study of 40. Either plan with the gap you expect minus the gap that decides, or agree beforehand on a softer rule: "above zero, and the best estimate at least 15". With the number reckoned for 15 points this one says yes in only about half of the studies when B is exactly 15 better, and in about 8 of 10 from a true gap of about 20: it suits a B you expect to be clearly better. Too many for the means at hand: change the claim, not the reckoning. A round to find faults in both is honest and often more useful.

**Tasks are a sample as well.** Three tasks on which B wins show it for these three. For "B is better" take several that differ, show the result of each, and treat a result carried by one task as one about that task.

## 6. Write down before the first person
Main measure and the difference that decides · design, order, how drawn · who counts, what is left out · what is done with failures and missing times · which groups are looked at · **what happens if no difference is shown**: keep A, the cheaper one, or test on. Pilot with both orders.

## 7. What may be said
| Seen | Say |
|---|---|
| the interval lies beyond the difference that decides | "B: more finish, 18 to 40 points, for first-time customers on phones in these four tasks" |
| above zero, but may be smaller than what decides | "B does better; whether by enough is open" |
| zero inside | "no difference shown; up to … points either way are possible". "Equal" needs its own proof: part 2 of `judging-results.md` in the references of `xnm-ux-statistics` |
| success and preference part | both, side by side. What people like is a finding of its own and decides nothing about use |
| order or drop-outs differ | that first, then the figure |

Six people for each design: "in A 4 of 6 overlooked the date, in B 1 of 6", and why. No winner by numbers.

**Sources:** same or different people, sample, ratings side by side: Jeff Sauro, "Comparing Between and Within Subjects Studies", MeasuringU (2015). Balanced Latin squares and one design helping the other: I. Scott MacKenzie, "Within-subjects vs. Between-subjects Designs: Which to Use?", York University (2013). Tasks or examples as a sample: Judd, Westfall and Kenny, Journal of Personality and Social Psychology (2012), read in its abstract. The two squares for an odd number are textbook knowledge. The table of what must be alike, the order of steps and the wording are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
