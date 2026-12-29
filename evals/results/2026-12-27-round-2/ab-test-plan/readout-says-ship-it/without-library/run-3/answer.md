**No. Don't ship B on Monday.** I recalculated the readout from `daily.csv`. B breaks the refund guardrail, its order lift is gone after the first five days, and the 50/50 split did not work, so the comparison itself is in doubt.

| Days 1–12 | A | B | Difference |
|---|---|---|---|
| Visitors | 24,273 | 22,468 | 51.9 / 48.1, planned 50 / 50 |
| Clicked "Buy" | 18.2 % | 21.3 % | +17 % |
| **Ordered (decision metric)** | 4.00 % | 4.54 % | +13 % (95 % interval +4 % to +23 %) |
| **Refunded, share of orders (guardrail)** | 4.9 % | 9.9 % | **about double** (p < 0.001) |
| Orders not refunded, per visitor | 3.81 % | 4.09 % | +7 % (−2 % to +17 %), not conclusive |

## What is wrong, most serious first

**1. Refunds are not "about the same".** The figures are 48 of 972 orders in A and 101 of 1,019 in B. Your plan says B must not be worse, so B fails on that alone. The gap appears in the early days and the later ones. Recent orders may still be refunded, so both rates could rise.

**2. The split is broken.** B has 1,805 fewer visitors than A, and fewer on every single day. With a true 50/50 split, a gap this large is practically impossible by chance (p < 0.000001). Some B visitors may not be assigned, may not be counted, or may leave before tracking fires. If the missing people differ from the rest, every comparison above is biased, in a direction we can't know.

**3. The order lift does not last.**

| Order rate | A | B | B compared with A |
|---|---|---|---|
| Day 1 | 3.9 % | 6.1 % | +56 % |
| Days 1–5 | 4.0 % | 5.3 % | +34 % |
| Days 6–12 | 4.0 % | 4.0 % | −1 % (−12 % to +11 %) |

The +13 % average comes entirely from the first five days. This looks like a novelty effect, but a launch-week promotion or a tracking change could produce the same shape. Days 6–12 are too few data to prove there is no lift, but they give no sign of one. I chose the day 5/6 cut after seeing the data, so treat it as a strong warning, not a formal test.

**4. The test was stopped early.** The plan was 40,000 visitors per variant, 28 days and one look at the end. You have about 58 % of the visitors and 12 days. Stopping when a result turns significant makes false wins more likely, so the p-value for orders (0.005 at face value) is weaker than it looks. The 16 days were not "saved": they were the part that would show whether the lift lasts.

**5. The headline uses the wrong metric.** Clicks on "Buy" are not the decision metric. A sticky button is always in reach, so more clicks are expected. The click lift holds at about 17 % throughout, while the order lift disappears. In days 6–12, 18.6 % of B's clickers ordered, against 22.1 % in A. The extra clicks are not becoming orders.

## What I would do

1. **Keep A live and pause B.** Don't just resume to day 28: more data will not repair a broken split.
2. **Find the split fault.** Check assignment, redirects, load time and errors on B, bot filtering, and when the visitor is counted. Look by device and browser. Then run A against A briefly to confirm 50/50.
3. **Find out why B's orders are refunded.** Compare refund reasons, products and devices. Two ideas to check, neither shown by this data:
   - The sticky button causes accidental or hasty orders, for example before size or delivery cost is seen.
   - The larger picture sets a wrong expectation or pushes key details down the page.
4. **Fix B, then rerun the full plan:** 40,000 per variant, 28 days, one look. Before starting, write down:
   - the largest refund increase you would accept, and how long to wait for refunds to arrive
   - a daily check of the split
   - a harm rule that allows an early stop for refunds, but not for a win
   - a breakdown by new and returning visitors, to test the novelty idea
5. **Consider testing the picture and the sticky button separately.** Together, you can't tell which one causes the refunds.

## Text you can use to replace the readout

> **Do not ship B.** The test stopped on day 12 of 28. Refunds doubled, from 4.9 % to 9.9 % of orders, which fails the guardrail. Orders were up 13 % overall, but the lift came from days 1–5 and was absent in days 6–12. Traffic split 51.9 / 48.1 instead of 50 / 50, so the results are not reliable. Next: fix the split, investigate the refunds, and rerun for the full 28 days.

## Two questions for you

- Did anything else start or change around days 1–5, such as a campaign, a price or the tracking?
- Is there a reason B must go out on Monday? If so, that deadline needs its own discussion, because this test does not support it.
