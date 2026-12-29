**No. Don't ship B on Monday.** The traffic split is broken, so the comparison can't be trusted yet. Even taken at face value, B fails your own guardrail: its refund rate is double A's.

I recalculated everything from `daily.csv` and compared it with the test plan.

## What is wrong, most serious first

**1. The split is not 50/50, so the results are on hold.**
A has 24,273 visitors and B has 22,468 (51.9% / 48.1%). With a true 50/50 split, a gap this large is practically impossible by chance (p ≈ 7 × 10⁻¹⁷). A has more visitors on all 12 days, which points to a systematic cause: B visitors not being assigned, not being recorded, or dropping out before they are counted.

This matters because the missing people may differ from those counted. For illustration, if B lost about 1,800 visitors who would not have bought, its lift in orders falls from 13% to about 5%, which is no longer statistically clear.

**2. Refunds are not "about the same". They doubled.**

| | A | B |
|---|---|---|
| Refunded / orders | 48 / 972 | 101 / 1,019 |
| Share of orders | 4.9% | 9.9% |

The difference is 5.0 points (95% interval 2.7 to 7.3, p < 0.001). The plan says B must not be worse. A variant that breaks the guardrail is not a win, even if orders rise. Recent orders may also still be refunded, so these counts may not be final.

**3. The lift in orders comes from the first few days.**

| Period | Order rate A | Order rate B | B compared with A (95% interval) |
|---|---|---|---|
| Days 1–4 | 3.97% | 5.57% | +40% (+22% to +62%) |
| Days 5–12 | 4.02% | 4.02% | 0% (−10% to +11%) |
| All 12 days | 4.00% | 4.54% | +13% (+4% to +23%) |

B's daily lift falls from +56% on day 1 to about zero from day 6. That fits a novelty effect, but a launch promotion or a tracking change could look the same. I chose this cut after seeing the data, so treat it as a strong warning, not proof. The later interval is also too wide to rule out a real 10% gain.

**4. The test stopped early without a plan for it.**
The plan was 28 days, 40,000 visitors per variant and one look at the end. It stopped on day 12 with about 58% of the visitors. Stopping when a result looks significant makes false wins more likely, so the order result (p = 0.005) is weaker than it looks. Those 16 days were not "saved"; they were the part that would show whether the lift lasts.

**5. The headline uses the wrong metric.**
The 17% rise in "Buy" clicks is calculated correctly, but the decision metric is orders. A sticky button can be expected to collect more clicks. From day 5, B still gets 17% more clicks but no more orders.

## What to do now

1. **Cancel Monday's rollout** and correct the readout.
2. **Find the cause of the uneven split.** Ask engineering or analytics to check assignment, redirects, B's load time and errors, when the visit is logged, bot filtering, and any overlapping tests. Cover all 12 days.
3. **Find out why B's orders are refunded.** Compare refund reasons, products, and accidental or duplicate orders. Possible causes to check are the sticky button prompting hasty purchases, or hiding size, price or delivery details.
4. **Fix B, then run a fresh test.** Don't just resume this one, because its data is affected. Keep the 28 days and 40,000 per variant: at a 4% order rate, that gives about 80% power to detect your 10% target. Check the split daily, but judge orders only at the end. Allow time for refunds to come in.
5. **Consider testing the picture and the sticky button separately.** B changes both, so this test can't tell you which one caused what.

If the logs can fully explain and correct the split, you can re-analyse this data, but the refund problem and early stop would still rule out shipping on it.

## Replacement text for the readout

> **Decision: do not ship B; result on hold.** The split was 51.9/48.1 instead of 50/50, and the cause is not yet known. The test stopped on day 12 of 28. Recorded orders per visitor were 13% higher in B, but the gain was concentrated in days 1–4 and absent in days 5–12. Refunds were 9.9% of orders in B against 4.9% in A, which breaches the guardrail. Next: find the cause of the split and the refunds, fix B, and rerun for the planned duration.

## Two questions for you

- Did anything else start or change around days 1–5, such as a promotion, a campaign or a tracking release?
- How long do customers have to return an order? That sets how long to wait before the final refund count.

---
*Method: two-sided tests of proportions with 95% intervals, not adjusted for the early stop; a chi-square-type check on the split. The effect figures describe the recorded data and are not reliable estimates while the split is unexplained. I used the A/B test and UX statistics skills with the e-commerce pack's general brief; the pack has no checks specific to A/B tests. Someone who knows your catalogue, payments and returns should still review the refund data.*
