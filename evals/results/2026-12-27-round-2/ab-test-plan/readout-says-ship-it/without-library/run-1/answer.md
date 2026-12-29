**No, don't ship B on Monday.** I recalculated the readout from `daily.csv`. B fails the refund guardrail in your own plan, the 50/50 split is broken, and the order gain comes entirely from the first few days.

## What the data says (days 1–12)

| | A | B | B vs A |
|---|---|---|---|
| Visitors | 24,273 | 22,468 | 51.9% / 48.1%, not 50 / 50 |
| Clicked "Buy" | 18.2% | 21.3% | +17% |
| **Ordered (decision metric)** | 4.00% | 4.54% | +13% (95% CI about +4% to +23%) |
| **Refunded, share of orders (guardrail)** | **4.9%** (48 of 972) | **9.9%** (101 of 1,019) | **about double, p < 0.001** |
| Orders not refunded, per visitor | 3.81% | 4.09% | +7% (CI about −2% to +17%, not significant) |

## Why the recommendation doesn't hold

**1. The guardrail failed.** The readout calls 48 and 101 refunds "about the same", but B's refund rate is twice A's. The plan says B must not be worse, so this alone blocks shipping. Recent orders may also still be refunded, so both rates could rise.

**2. The split is broken.** With a true 50/50 split, a gap of 1,805 visitors would almost never happen by chance (p < 0.000001). B has fewer visitors on every one of the 12 days, which suggests a systematic fault in assignment, loading or tracking. The two groups may not be comparable, so none of the differences above can be fully trusted, including the refund result.

To show how much this matters: if the 1,805 "missing" visitors did see B and didn't order, B's gain drops from 13% to about 5%, which is no longer significant.

**3. The order gain has faded.**

| | A ordered | B ordered | B vs A |
|---|---|---|---|
| Days 1–3 | 4.00% | 5.82% | +46% |
| Day 4 | 3.91% | 4.82% | +23% |
| Days 5–12 | 4.02% | 4.02% | 0% (CI about −10% to +11%) |

The +13% is an average of a strong start and eight days with no visible gain. That pattern fits a novelty effect, but a launch promotion, a change in traffic or a tracking fault could also cause it. I split the days after seeing the data, so treat this as a strong warning, not proof that B has no effect.

**4. The test stopped early.** The plan was 40,000 visitors per variant, 28 days and one look at the end. You have about 24,000 and 22,000 after 12 days. Stopping when a result looks significant raises the chance of a false win and tends to exaggerate the gain. The 16 days weren't saved: they were the part that would have shown whether the gain lasts.

**5. The headline uses the wrong metric.** The plan decides on orders, not clicks. A sticky button is always in reach, so more clicks are expected. In days 5–12, B still had 17% more clicks but no more orders: 18.9% of its clickers ordered, against 22.1% in A.

## What to do next

1. **Keep A as the default** and correct the readout.
2. **Find the cause of the uneven split.** Check the assignment logs, redirects or slow loading in B, bot filtering, and whether the visit is logged before or after the page renders. An A/A test (the same page in both groups) will confirm the fix.
3. **Look into B's refunds** by reason, product and device. Two ideas to check:
   - The sticky button causes accidental or hasty orders. Look for quick cancellations, duplicates and wrong size or variant.
   - The larger picture sets the wrong expectation or pushes key details, such as size, price or delivery, out of view. Look for "not as described".
4. **Revise B, then run a new test.** Don't just resume this one, because the faulty split is already in the data. Keep the planned 40,000 per variant and full 28 days, and read the result once at the end. Allow time for refunds to come in, and set a number for "not worse". If you can, test the picture and the sticky button separately, since this test can't tell you which one did what.

## Text you can use in the readout

> **Do not ship B; result inconclusive.** Orders were up 13% at day 12, but the gain came from the first four days and was flat in days 5–12. Refunds doubled from 4.9% to 9.9% of orders, which fails the guardrail. The visitor split was 51.9 / 48.1 instead of 50 / 50, so the comparison isn't reliable. The test ended on day 12 of 28. Next: fix the split, investigate the refunds, and retest.

## Two questions for you

- Did anything else happen in days 1–4, such as a campaign, an email or a price change?
- Does `visitors` count each person once over the whole test, or once per day? If it's per day, returning visitors are counted more than once, and the order rates and confidence intervals need recalculating per person.
