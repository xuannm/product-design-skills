# Did it work, when nobody was split by chance?

Read with `xnm-ab-test-plan` when a change went out to everybody, cannot be split, or is already live. What follows is weaker than an experiment; say so in the result, not in a footnote. Examples are invented.

## Before the release: can chance still get in?
In this order: a split · **a release in steps, with the order drawn by lot** (cities, shops, companies) · a part that gets it later · switching on and off by days or hours, for things without a memory. An hour of planning here is worth more than any reckoning afterwards. A handful of places is a small sample, whatever the number of people in them.

## Afterwards: the best comparison that exists
| There is | Take | Rests on | Test it by |
|---|---|---|---|
| a group that did not get it, and figures from before for both | **change of the one minus change of the other** | without the release both would have moved alike | the 6 to 12 periods before: did they run side by side? |
| no such group, a long even series | **the series before, carried on**, against what came | nothing else happened at that time | 12 periods or more, season in it; a measure that should not move |
| a limit that decides who gets it, such as accounts opened before a day nobody knew of | **those just above and just below** | they are alike | nobody can place themselves on the right side. Shoppers fill up a basket to pass "free delivery from 50", so that limit would not do |
| only users against non-users of a feature | nearly nothing: those who chose it differ | that all that matters was recorded, which is seldom so | the same people **before** they used it: were they ahead already? |
| before and after, one figure each | description only | | |

**Reckoned** (invented): Lyon got the new booking page, Nantes did not. Lyon 41% to 47%, Nantes 40% to 43%. Not +6 points but 6 − 3 = **+3**, if Lyon would have moved like Nantes.

## Try to break it
1. **A false date:** the same reckoning for a day before the release. An effect there means that the method makes effects.
2. **A measure that should not move,** such as visits to the opening hours. It moved: something else is at work.
3. **Dose:** more where more people saw it? Those who could not see it unchanged?
4. **Chosen because it was bad?** The worst shops get better by themselves. Compare with others that were as bad and got nothing.
5. **Spill-over:** did the ones without it feel it (same stock, same staff, friends)?
6. **How uncertain?** Count places and periods, not people. With two cities there is no honest interval: show the usual ups and downs of the difference instead.

## What may be said
| Came through | Say |
|---|---|
| comparison group, ran side by side before, 1 to 5 clean, and larger than the usual ups and downs of the difference (6) | "probably about +3 points through the change" |
| series only, clean | "since the release about +3 points; no other reason found among …" |
| one test failed or could not be made | "cannot be told", with what would be needed |

Never "the release brought +6 points" from before and after alone. Keep, correct or take back can still be decided: by the guard measures, by what a wrong decision costs, and by whether it can be undone.

**Sources:** differences between two groups over time, and that watching gives weaker proof than chance: Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments* (2020), read through a summary (A. Akimenko, 2023), which also quotes Young and Karr (2011): of 52 claims from observation none was confirmed in trials by chance. Threats to a cause: V3 in `validity.md` of `xnm-research-review`. The order, the tests chosen and the wording are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
