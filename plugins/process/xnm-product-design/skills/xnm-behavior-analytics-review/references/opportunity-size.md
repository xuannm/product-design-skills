# From a finding to a decision

Read with `xnm-behavior-analytics-review` when figures should say what to improve, or what an improvement could bring. It ends at the measure of the product. Cost, money and whether to invest belong to the business case; the order of a list to `xnm-prioritization`. Examples are invented.

## 1. A finding is not yet an opportunity
| Level | Example |
|---|---|
| Finding | 38% leave at the address step; phones 52%, others 27% |
| Opportunity: whose difficulty, in which moment | People on phones cannot get a valid address accepted |
| Not one | "Raise the address step to 80%": a wish. "Add autofill": a solution |

If the reason is only a guess, the opportunity is **"find out why"**, and that is the next step. The tree from outcome to opportunity, solution and assumption: `opportunity-tree.md` in the references of `xnm-discovery-plan`.

## 2. How large
`people who meet it in a period × lift of the step × share that goes on to the result`

1. **People:** those who really reach the step, in persons and a natural period. Not all users.
2. **Lift, as low, middle, high,** each with its reason. In this order: an own earlier change of the same kind · the gap to a comparable group · repairs elsewhere · judgement, called so. Low may be nothing: most ideas that are tested do not move their measure.
3. **What follows:** those who are won back are less keen than those who came through anyway. Take a lower share for the rest of the way than today's.
4. `product_numbers.py size` reckons it, says which figure makes the range wide, and with `--need` how high the step must come to be worth it. Often that is the better question: "It pays from 69% on; the best group stands at 71%."
5. **The best group is a ceiling, no goal.** Desktop is no measure for phones as long as other people with other tasks sit there.

- Opportunities on one path are not added up: the same people are won only once. Reckon them one after the other.
- No false exactness: "about 100 to 600, most likely 300 a month".
- **No data for a factor:** leave it open, give the result for two or three values. Never an invented rate.
- **Small and grave** (safety, access, money lost, people shut out) stands beside the list, whatever its size.
- Also reckon what it costs people: more reminders, one more field, a harder way out are no gain.

## 3. What to do with it
| Reason known? | Size | Then |
|---|---|---|
| shown or likely, a fault | any | repair it; no experiment for a fault |
| likely | large enough | about three solutions, the cheapest test of the riskiest assumption |
| guess | large even in the low case | find out why first; say how long that takes |
| guess | only large in the high case | the one figure that decides, then look again |
| any | small even in the high case | leave it, and write that down |
| nothing weak found | | keep and guard; look for another group or need |

## 4. The line a team can decide on
`what we saw (kind, how sure) → whose difficulty → size low to high → what we propose → what must move first, what later, what must not get worse → what would make us stop → who decides, by when`

**Example.** "On phones the form refuses postcodes with a space (shown; error log). 12,000 people a month meet the step, 62% pass. Repaired, about 100 to 600 more orders a month, most likely 300; the width comes from how many errors end the visit. Repair it this week; nothing to test. First to move: errors on the field, within a day. Then the step on phones. Must not get worse: parcels that come back. If the step stays at 62% after two weeks, the reason was another. Decides: owner of the checkout, by Thursday."

Write the expectation down **before** the release (`prediction-and-result.md` in the references of `xnm-design-decision-record`) and set the size beside the outcome afterwards. After some rounds the team knows by how much it overrates.

**Sources:** range with reasons, comparable cases, effects further down the path, comparison afterwards: the guide to opportunity sizing of Shopify Engineering. Baseline, comparable changes, and from which lift on it is worth it: Teresa Torres, "How to estimate the expected impact of a product change". One third of the ideas tested at Microsoft improved their measure: Kohavi and others (2009), quoted in their encyclopedia entry (2023). Estimates of a return are no forecast: Nielsen Norman Group, "Calculating ROI for Design Projects".

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
