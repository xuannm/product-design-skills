**No, don't ship B on Monday.** The data doesn't support the readout's recommendation, for three reasons:

1. The 50/50 split is broken, so the effect of B can't be trusted yet.
2. Refunds roughly doubled in B, which fails your own guardrail.
3. The test was stopped at day 12 of 28, and the order gain had already faded.

Keep A live for now. I recalculated everything below from `daily.csv`.

## What is wrong

### 1. The split is off
| | A | B |
|---|---|---|
| Visitors | 24,273 | 22,468 |
| Share (planned 50 / 50) | 51.9% | 48.1% |

A gap this large is not chance (p < 0.001), and B is short on every one of the 12 days. Some B visitors may be going uncounted, for example because the page loads slowly, tracking fails, or a redirect or bot filter treats B differently.

This matters because the result depends on who is missing. If the roughly 1,800 "missing" B visitors existed and did not order, the order gain falls from 13% to about 5% and is no longer significant (p = 0.28). That is an illustration, not a correction. **Until the cause is known, treat every A/B comparison here, including the ones below, as provisional.**

### 2. Refunds are not "about the same"
| | A | B |
|---|---|---|
| Refunded orders | 48 of 972 | 101 of 1,019 |
| Share of orders | 4.9% | 9.9% |

The difference is 5.0 points (95% interval 2.7 to 7.3, p < 0.001). The plan says B must not be worse, so B would not be a win even if the order gain were real.

After refunds, A kept 924 orders and B kept 918. Per visitor, that is 3.81% against 4.09%, which is not a significant difference (p = 0.12). This measure was not in the plan, so use it as context only. Recent orders may also still be refunded.

### 3. It stopped early, and the gain was fading
The plan was 40,000 visitors per variant, 28 days and one look at the end. The test reached about 61% of the planned visitors in A and 56% in B.

The readout says the result became significant on day 12. In fact, the running total was below p = 0.05 every day from day 1, while the gain kept shrinking:

| Orders per visitor | A | B | Relative difference (95% interval) |
|---|---|---|---|
| Days 1–5 | 3.99% | 5.35% | +34% (+18% to +52%) |
| Days 6–12 | 4.01% | 3.96% | −1% (−12% to +11%) |
| **All 12 days** | **4.00%** | **4.54%** | **+13% (+4% to +23%)** |

I chose the day 5/6 cut after seeing the data, so it is a warning sign, not proof. It fits a novelty effect, but a tracking or traffic change could look the same. The later days neither show a gain nor rule out the 10% you were looking for.

### 4. The headline uses the wrong metric
The 17% rise in "Buy" clicks matches the data (18.2% to 21.3%), but the decision metric is orders. A sticky button makes clicking easier, so more clicks alone don't show more value. In days 6–12, clicks were still up 17% while orders were flat.

The 13% order gain is also calculated correctly. However, its interval starts at 4%, so even at face value it doesn't establish the 10% minimum you set.

## What to do next
1. **Find the cause of the split.** Ask engineering or analytics to compare assignment logs with recorded page views, by device, browser and traffic source.
2. **Look into B's refunds.** Check the reasons, products and devices. Accidental purchases, or a larger picture setting the wrong expectation, are possible causes to test. The data doesn't show why.
3. **Fix B if needed, then run a new test.** Start with fresh assignment, and check the split in the first days without reading the effect. Then run the full 28 days and at least 40,000 visitors per variant, with one look at the end. That sample is about right for detecting a 10% lift from a 4% baseline with 80% power.
4. **Tighten the plan first.** Define how much worse refunds may get and how long to wait for them to arrive. If you need to know which change works, test the picture and the sticky button separately, because B combines both.

**Ship B only if** the split is sound, orders meet your agreed threshold at the planned end, and refunds stay within the limit.

## Replacement text for the readout
> **Decision: do not ship B. Result on hold.** Visitors split 51.9 / 48.1 instead of 50 / 50, cause unknown. The test stopped on day 12 of 28. Recorded orders per visitor were 13% higher in B (95% interval 4% to 23%), but the gain was concentrated in the first five days. Refunds were 9.9% of orders in B against 4.9% in A, which fails the guardrail. Next: find the cause of the split, investigate refunds, then rerun to the planned end.

## Two questions that could change the details
- **Does `visitors` count each person once over the whole test, or once per day?** If it is once per day, returning people are counted several times, and the intervals and p-values need redoing.
- **Did anything change around days 4–6,** such as a campaign, a release or a tracking update?

---
*Method: two-proportion tests, 95% intervals, and a chi-square test for the split. I used the A/B test and UX statistics skills with the e-commerce pack's general brief, which has no checks specific to A/B tests. The files don't describe the market, devices or customer mix. A specialist should still check payment and fraud patterns in the refunds, and return rules for your market.*
