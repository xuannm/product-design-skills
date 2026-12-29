**No. Don't ship B on Monday.** I recalculated everything from `daily.csv`. B fails the refund guardrail in your own plan, its order gain is gone by about day 5, and the traffic split looks broken. Keep A live for now.

## What the data says (12 days)

| | A | B | Difference |
|---|---|---|---|
| Visitors | 24,273 | 22,468 | 51.9 / 48.1, not 50 / 50 |
| Clicked "Buy" | 18.2 % | 21.3 % | +17 % |
| **Ordered (decision metric)** | 4.00 % | 4.54 % | +13 % (95 % interval +4 % to +23 %) |
| **Refunded, share of orders (guardrail)** | 48 of 972 = **4.9 %** | 101 of 1,019 = **9.9 %** | **about double**, p < 0.001 |
| Orders not refunded, per visitor | 3.81 % | 4.09 % | +7 % (interval −2 % to +17 %), not significant |

## Why the readout doesn't hold

**1. The guardrail failed.** The readout calls 48 and 101 refunds "about the same". They are not: B's refund rate is twice A's, and it is higher on every one of the 12 days. The plan says B must not be worse, so this alone blocks shipping.

**2. The order gain comes from the first few days.**

| Days | A ordered | B ordered | B vs A |
|---|---|---|---|
| 1–3 | 4.00 % | 5.82 % | +46 % |
| 4 | 3.91 % | 4.82 % | +23 % |
| 5 | 4.07 % | 4.43 % | +9 % |
| 6–12 | 4.01 % | 3.96 % | −1 % |

The +13 % is an average of a strong start and a week with no visible gain. That pattern fits a novelty effect, but a launch campaign or a tracking change could look the same. Days 6–12 alone are too few to prove there is no effect (interval −12 % to +11 %), but they give no support for a 10 % lift.

**3. The visitor split is off.** B has 1,805 fewer visitors than A. With a true 50 / 50 split, a gap this large is practically impossible by chance (p < 10⁻¹⁵), and A is ahead every day. Some B visitors may be missing, for example through a slow load, a redirect or a tracking fault. If the missing visitors were real and did not order, B's lift would fall from 13 % to about 5 %. Until this is explained, no comparison here is safe, including the ones above.

**4. The test stopped early because it looked good.** The plan was 28 days, 40,000 visitors per variant and one look at the end. You have about 60 % of the visitors and 43 % of the days. Stopping when a result turns significant makes false wins more likely and tends to exaggerate the effect. The 16 days were not "saved".

**5. The headline uses the wrong metric.** Clicks on "Buy" are not the decision metric. A sticky button is always in reach, so more clicks are expected. In days 6–12, 22 % of A's clickers ordered, against 19 % of B's. The extra clicks did not become extra orders.

## What I would do

1. **Hold the launch** and correct the readout: "Not ready to ship: guardrail failed, split invalid, stopped early."
2. **Find the split fault.** Ask engineering to compare assignment counts with logged page views, by device and browser, and to check load time, redirects and bot filtering.
3. **Find out why B gets more refunds.** Read the refund reasons and compare products, sizes and devices. Two design ideas to check, neither shown by this data:
   - The sticky button lets people buy before they see size, delivery or product details.
   - The larger picture sets a wrong expectation, or pushes key details down the page.
4. **Revise B if the reasons point to the design.** For example, show the chosen size, price and delivery next to the sticky button. Test the picture and the button separately if traffic allows, because this test cannot tell you which one caused what.
5. **Run a new test** with fresh assignment, rather than adding days to this one. Run it for the full 28 days with one final look at orders. Check the split in the first days, and agree in advance on a refund level that would stop the test for harm.

Set a fixed refund window too, such as refunds within 14 days of the order. Refunds often arrive late, so both rates may still rise.

## Two questions for you

- Did anything else happen on days 1–4, such as a campaign, a promotion or a release?
- Is `refunded` counted by order date or by refund date? If it is by refund date, the daily refund rates are only approximate.

**Replacement text for the readout:**

> B raised clicks on "Buy" by 17 %, but we cannot recommend it. Its refund rate was twice A's (9.9 % vs 4.9 %), which fails our guardrail. Orders were up 13 % overall, but the gain was concentrated in the first days and absent in days 6–12. The visitor split was also uneven, and the test ended 16 days early. We will keep A, find the causes of the split and the refunds, then retest.
