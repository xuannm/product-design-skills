# Where the formulas stop being reliable

Read with `xnm-ux-statistics` when people or events are few, a share is near 0 or 100%, values are very uneven, samples are weighted or come in groups, or a number of people was planned by a short formula. Most formulas for UX figures are approximations. This page says for shares, means, planned numbers, weights and whole groups how far they carry, which way they err, and what to take instead. Kappa: `two-readers.md` in the references of `xnm-qualitative-analysis`. Alpha and ICC: `measurement.md` in the references of `xnm-survey-design`.

**Contents:** 1 Three questions first · 2 Shares · 3 The same people twice · 4 Planning a number · 5 "Not worse" · 6 Means and money · 7 Weights and whole groups · 8 Reckoning with intervals · 9 How to say it

The figures marked (R) were reckoned for this page: exactly where possible, otherwise by simulation, for the cases named. For cases far from these, reckon again. "Holds what it promises" means: a 95% interval contains the true value in about 95 of 100 studies.

## 1. Three questions first
1. **Is each row independent?** Several rows for each person, people from the same firm: no formula for single persons holds, however large the number. Part 7, and `judging-results.md` part 5.
2. **How many events, not how many people?** 10,000 visitors with 6 purchases are a study of six events.
3. **Does the sample stand for those it is about?** No formula sees that. Precision about the wrong people is still wrong (STAT-10).

If two sound methods give different verdicts, the data does not carry the verdict. **Say that; do not choose the nicer one.**

## 2. Shares
| Formula | Carries | Stops | Instead |
|---|---|---|---|
| `rate` (adjusted Wald) | 5 people and more. Between 10 and 90% it holds its promise on average; at single true values 90 to 94 of 100 with 5 to 20 people (R) | a guaranteed 95% is needed (safety, a contract). At 0 or all: somewhat too wide, 0 of 10 gives up to 32% where the exact two-sided one gives 31% | exact interval (Clopper-Pearson); nobody had it: 1 − 0.05^(1/n), a one-sided limit |
| `compare-rates`, p | false alarms mostly near or below 5%; at single sizes and true shares up to 6.5% with 10 to 50 people for each version, and 7% with 10 against 1,500 (R). A p just under 0.05 carries no verdict by itself | **few people and rare events:** it then finds almost nothing. 10 against 10 with a true 10%: about 1 false alarm in 100, so it also misses real differences | more people, or a measure that happens more often. "Not shown" says nearly nothing here |
| `compare-rates`, interval | rather too wide at rare events, so on the safe side (R) | p and interval come from two methods and can part at the border | verdict by the test fixed beforehand; show both |
| 3 / n for "nobody" | from about 30 | below that too large: n = 5 gives 60% in place of 45% | 1 − 0.05^(1/n) |

**3 / n supposes that the problem would have been seen every time.** If the test notices it only every second time, the limit is twice as high.

## 3. The same people on both versions
- **The interval of Bonett and Price** (SKILL.md, step 5): holds its promise from about 15 people; with 8 to 10 it lies beside zero in up to 7 to 9 of 100 studies without any difference, instead of 5 (R). **The verdict comes from `paired-rates`** (exact); the interval shows how large the difference may be.
- What counts is **how many changed sides**. Under six who did, the exact test cannot give p below 0.05, whatever they did. Say "too few changed sides", not "no difference".
- Learning from the first version to the second is not in any formula: order drawn by lot, `comparing-designs.md` in the references of `xnm-usability-test-plan`.

## 4. Planning a number
| Formula | Errs | So |
|---|---|---|
| `size-compare-rates` | from 15 to about 770 for each version it gave the 80% it promises, or slightly more (R) | the weak point is the **base rate put in**. Show it for two or three values |
| the same people, done or not: n = (1.96 × √d + 0.84 × √(d − D²))² ÷ D², with d = share who change sides, D = difference | 5 to 10% too low for the exact test: d = 30%, D = 15 points gives 103, needed are about 112 (R) | add a tenth. d is hardly ever known: a small pilot, or 25 and 45% side by side (85 and 155) |
| `size-rate` | near 0 or 100% it promises an evenness that is not there: expected 2%, ± 2 points gives 189 people, and the interval afterwards runs from about 0.6 to 5.5% (R) | if the margin is not clearly smaller than the share itself: plan for an upper limit, or for a number of events |
| the correction for a small whole (`--population`) | holds for a random draw from exactly this list, to speak about this list today | not for next year's customers, and not for those who volunteered |
| `size-mean`, `size-compare-means` | suppose a known spread and no long tail | spread from earlier data, with a higher value beside it; money: part 6 |

**Unequal split:** both comparison sizes suppose groups of the same size. If a share q gets the new version, multiply the **total** by 1 ÷ (4 × q × (1 − q)): 10 against 90 needs 2.8 times as many people, 30 against 70 1.2 times.

All give people **whose data can be used**, not those invited: divide by the share that is usable (757 needed, 12% lost: 757 ÷ 0.88 = 861 to recruit), and price that number. Someone who gives up is a result, not a loss. Plan and verdict use the same risk: a number for one-sided 5% does not fit a rule with a 95% interval. All suppose a single look at the end. None says that the difference planned with is realistic: a wished-for effect gives a small number and a study that finds nothing.

## 5. "Not worse": how close is the short cut?
`size-compare-rates <base> <base + border> --confidence 90` plans for a real difference as large as the border. That is a neighbouring question. Compared with the right one, if in truth nothing changes (R):

| Base and border | Short cut gives |
|---|---|
| the border moves the share **towards 50%**, small beside the base (3% to 3.5%) | 1.1 times as many |
| the same, border large beside the base (0.2% to 0.3%; 1% to 2%; 98% to 96%) | 1.25 to 1.5 times as many: wasteful, not dangerous |
| around the middle (50% to 55%) | the same |
| the border moves the share **away from 50%** (3% to 2.5%; 95% to 97%) | **0.8 to 0.9 times: too few** |

- **Direct, and shorter:** n for each version = 2 × p × (1 − p) × (1.645 + 0.84)² ÷ border², with p the base. For 3% and 0.5 points: about 14,400. For one-sided 2.5% put 1.96 in place of 1.645.
- **If you expect it to get a little worse,** put (border − expected worsening) in place of the border. At 3% and 0.5: 0.1 worse needs about 22,500, 0.2 about 40,000.
- **Rare harm** (under about ten events expected in a version): no formula of this kind. Count each case, look into it, and start in steps with a limit for stopping.

## 6. Means and money
A t-interval needs an average that has settled down. With long tails it does so late, and it errs one way: **too narrow, and mostly too low,** because the rare large values are missing.

Values of which the mean is three times the median (simulated): a 95% interval held in 86 of 100 studies with 100 people, 91 with 500, 92 with 2,000 (R). The bootstrap did **not** repair it: about the same as the t-interval, and one common form a little worse. It cannot draw a large value that is not in the sample.

- **The difference of two versions** is less touchy. With equal numbers and similar tails the errors largely cancel: 96 of 100, from 100 people each, though it finds little. With unequal numbers they do not: 100 against 900 held 90, 50 against 1,000 held 85 (R).
- Ask two questions in place of one: how many buy (share), and how much those spend who buy.
- A cap for single values, fixed **before** the data, with the number of those capped. The result then holds for the capped measure, and says so.
- Show the result without the largest one to three values. If the verdict turns, one customer has decided it.
- Times: `--times` reckons with logarithms. The result is a **typical** time and a **ratio** ("B takes 0.8 times as long"), not the average, and not a sum of hours for a cost estimate. With fewer than about ten people show the single values as well.

## 7. Weights and whole groups
**Weights.** (Sum)² ÷ (sum of squares) is a rule of thumb for weights that have **nothing to do with the answer**.
- If the weights are made from something that explains the answer well (age, where age decides), the true precision can be better. A survey package with the design in it reckons this.
- A few people with very large weights: the result hangs on them. State the largest weight and the share of the sum the top five hold. Capping weights lowers the noise and brings some of the bias back: say that it was done.
- Weights set the mixture right, not the reasons why somebody took part.

**Whole groups.** 1 + (m − 1) × r supposes groups of equal size and a known r.
- **Unequal sizes:** 1 + ((c² + 1) × m − 1) × r, with c = spread of the group sizes ÷ their mean. Average 20, c = 0.9, r = 0.05: 2.8 in place of 1.95.
- **Few groups:** below about 30 use the t value for (groups − 1), not 1.96: with 4 groups 3.2, with 8 groups 2.4. Simplest: one figure for each group, then `mean`. That speaks about the average **group**; for the average person where groups differ in size, a survey package, and say which one is meant. Two sets of groups compared: t for (all groups − 2). In the simulation this held 94 to 95 of 100 from 4 groups on; reckoning as if all were strangers held 83 (r = 0.05, 20 each) (R).
- **There is a ceiling.** More people in the same groups count for at most *groups ÷ r*: ten firms at r = 0.05 never count for more than 200 people.
- r from few groups is itself nearly a guess. Take it from comparable studies, and show the result for several values.

Weights **and** groups: multiplying both factors is a first estimate only. For a published figure, a survey package or a specialist.

## 8. Reckoning with intervals
- **SE = width ÷ 3.92** holds for a 95% interval that is as wide to the left as to the right (90%: ÷ 3.29). Not for shares near 0 or 100%, not for ratios of times (take the logarithm of both ends first), and not for small groups, where the t value belongs in place of 1.96.
- **Two intervals that overlap** do not show that there is no difference. Reckon the interval of the difference.
- **Rounded figures** from a report carry rounding into the result: a difference of 1 point between "12%" and "13%" can be anything from 0 to 2.
- Benefit or harm reckoned from one interval and three assumptions: the assumptions carry most of the doubt. Vary them, not only the interval.

## 9. How to say it
Name formula and condition in half a sentence, and which way it errs: "Exact test, since only 9 changed sides." · "Upper limit reckoned as if the test always notices the problem; it may be higher." · "Eight firms: the firms were compared, not the 160 people."

**Hand over to a specialist or a package** when three of these meet, or one of them carries a costly decision: weights and groups together, repeated measurement over time, rare harm, very uneven money, many missing on the main measure, looking several times before the end.

**Sources:** interval for the same people: Bonett and Price, "Adjusted Wald Confidence Interval for a Difference of Binomial Proportions Based on Paired Data", Journal of Educational and Behavioral Statistics (2012), not read; the formula gives the published figures of the example in the R package ratesci. Unequal and few groups: a review of sample sizes for trials with whole groups, International Journal of Epidemiology (2015). The other formulas are textbook knowledge. The figures marked (R) come from our own reckoning. All examples are invented.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
