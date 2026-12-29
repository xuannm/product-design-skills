**No. Don't ship B on Monday.** The data doesn't support the readout, for four reasons:

1. The 50/50 split is broken, so the comparison itself can't be trusted yet.
2. Refunds doubled in B. Your plan said B must not be worse on refunds.
3. The order gain comes from the first few days and then disappears.
4. The test stopped on day 12 of 28, although the plan allowed one look, at the end.

This doesn't prove B is a bad page. It means this test can't show that B is better.

## What I recalculated from `daily.csv`

| | A | B | B compared with A (95% interval) |
|---|---|---|---|
| Visitors | 24,273 | 22,468 | 52 / 48 split; planned 50 / 50 |
| Clicked "Buy" | 4,418 (18.2%) | 4,784 (21.3%) | +17% (+13% to +21%) |
| **Ordered** (decision metric) | 972 (4.00%) | 1,019 (4.54%) | +13% (+4% to +23%), p = 0.005 |
| **Refunded, share of orders** (guardrail) | 48 (4.9%) | 101 (9.9%) | **about 2×** (1.4× to 2.8×), p < 0.001 |
| Orders not refunded, per visitor | 924 (3.81%) | 918 (4.09%) | +7% (−2% to +17%), p = 0.12 |

The last row is my addition, not a planned metric. The readout's 17% and 13% are calculated correctly. The problem is what it concludes from them. The p-values and intervals take the data at face value, so the split problem affects all of them.

## Why the result doesn't hold

**1. The split is off.** B has 1,805 fewer visitors than A, and is short on all 12 days. With a true 50/50 split, a gap this large is practically impossible by chance (p < 10⁻¹⁵). B may be losing visitors before they are counted, for example through slow loading, a redirect, a script error or bot filtering.

This could change the answer. If B's missing visitors were real people who didn't order, the order gain drops from 13% to about 5%, which is within noise (p ≈ 0.28). That is an illustration, not an estimate.

**2. The guardrail failed.** "48 and 101, about the same" is wrong: B's refund share is double. B took 47 more orders but had 53 more refunds, so it ended with **6 fewer** kept orders, from fewer visitors. Refunds often arrive late, so both totals may still rise.

**3. The gain fades.**

| Days | A order rate | B order rate | Difference |
|---|---|---|---|
| 1–4 | 3.97% | 5.57% | +40% |
| 5–12 | 4.02% | 4.02% | about 0% (−10% to +11%) |

I chose this cut after seeing the data, so treat it as a warning sign, not a finding. It fits a novelty effect, but a launch promotion or a tracking change could look the same. Meanwhile, B's click rate stayed about 21% throughout. More clicks did not keep producing more orders, so clicks are not evidence of a win.

**4. It stopped early.** Each variant had about 23,000 of the planned 40,000 visitors, and 12 days is not a whole number of weeks. Stopping because a result looks good makes false wins more likely. The order result also did not *become* significant on day 12: it was already below 0.05 on day 1, and the measured gain shrank from 56% to 13% by day 12. The 16 days "saved" are the ones that would have shown whether anything lasts.

## What I'd do

1. **Hold the launch** and keep A as the default.
2. **Find the cause of the split problem.** Ask engineering or analytics to compare assigned with recorded visitors, by device, browser and page speed. An A/A test (the same page on both sides) can confirm the fix.
3. **Look into B's refunds.** Check reasons, products and devices. Two hypotheses: the sticky button causes accidental or hasty orders, or the larger picture pushes details such as size, price or delivery out of view.
4. **Fix B, then run a fresh test.** Don't add new days to this data. Run the full 28 days with at least 40,000 visitors per variant, and look once at the end. Wait for the refund window to close before the final decision.
5. **Tighten the plan.** Set a numeric limit for "not worse" on refunds and consider making *orders not refunded* the decision metric. B also changes two things at once, so test the picture and the button separately if you need to know which one matters.

Ship only if the split is sound, the order gain is convincing against your 10% target, and refunds stay within the limit.

## Replacement text for the readout

> **Result on hold; do not ship B.** The test stopped on day 12 of 28 and the visitor split was off (52/48 instead of 50/50), so the effect on orders is not reliable. Recorded orders per visitor were 13% higher in B, but the gain was concentrated in the first four days. Refunds were 9.9% of orders in B against 4.9% in A, which fails the guardrail. Next: find the cause of the split, investigate refunds, and rerun for the full 28 days.

## Questions that could sharpen this

- Was there a promotion, campaign or tracking change around days 1–5?
- Is `visitors` unique across the whole test, or per day? If per day, returning visitors are counted more than once and the intervals above are too narrow.
- Are refunds listed by order date or refund date, and how long is the refund window?

*Checked with the A/B test and UX statistics skills, plus the general brief of the e-commerce pack, which has no A/B-specific checks. Method: two-proportion tests, and a chi-square test for the split. Someone who knows your payments and catalogue should review the refund causes.*
