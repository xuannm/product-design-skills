# One leading measure, and the tree below it

Read with `xnm-ux-metrics-heart` for a north star, a metric tree, KPIs of several teams, or "which number should we steer by". The definition of a single measure: `metric-record.md`. Why a number in the tree moved: `root-cause.md` in the references of `xnm-behavior-analytics-review`. Examples are invented.

## Is one needed?
For a product that several people or teams improve over time. Not for one feature or one release: three to five measures do. Two products in one, such as buyers and sellers: one for the exchange that serves both, else one each and an order between them. Before anybody stays, no star: find out whether a few people get lasting use.

## The leading measure
**Who gets which value, how often:** "teams that finished a week's plan, per week".

| Test | Falls through |
|---|---|
| Rises only when people got what they came for | sign-ups, visits, time in the app, messages sent |
| Holds number **and** value: people × act of value within the rhythm | an average for each user, which rises when the weak ones leave |
| Moves within weeks, and the teams can move it | yearly renewals, share price |
| Goes ahead of income, with a reason; looked at in the data, not only believed | "engagement drives revenue" |
| Can fall | any total since the beginning |
| Hard to raise by harm | see "When the goal does harm" in `metric-record.md` |

Income is a result and stands beside it, not in its place: it comes late and also rises by harm. Propose two or three candidates, play each through **a good month and a bad one of the past**, and take the one that would have told the truth. State what it is blind to and set one guard beside it.

## The tree
From the leading measure down to what a team can change. Two kinds of line, never drawn alike:

| Line | Means | Proof |
|---|---|---|
| **Reckons** (=) | the lower ones add up or multiply to the upper one | put in last month's figures: does it come out? |
| **Influences** (~) | we believe that it helps | how sure: tried by experiment · goes together in our data · only assumed |

1. First split so that it **reckons**: active teams = kept + new + returned; plans = teams × plans for each. No part missing, none counted twice.
2. Below, what influences each part, with its proof. Two people moving together in a chart is "goes together", also when a tool prints a score on the line.
3. Two or three levels, three to five below one. Stop where a team can act within a quarter. What nobody can move is context, not a branch.
4. For each lowest one: owner, value now or "not known", guard, usual ups and downs.
5. **Try it:** take a past change of the upper one. Can the tree say where it came from? If not, a branch is missing.

```
teams that finish a week's plan            1,840 a week
= kept from last week        1,510   ~ plan carried over by itself (tried: +3 points)
= new this week                190   ~ first plan within a day (goes together; cause open)
= returned after a pause       140   ~ reminder on Friday (assumed) · guard: reminders turned off
```

## Use it for decisions
- **Which branch first?** The size of what can be won: `opportunity-size.md` in the references of `xnm-behavior-analytics-review`. Not the reddest one.
- A bet hangs on a line "influences". When it fails, first ask whether the lower one moved. It did and the upper one did not: **the line is wrong**, correct the tree.
- The upper one is for the month, the lower ones for the week. No goal on a line nobody has tried.
- A branch without a decision in half a year goes.
- HEART says which **kinds** of measure are missing: a tree of only adoption and use has no happiness and no task success.

How it is shown: "Rank of the figures" in `dashboards.md` of `xnm-data-visualization-design`.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Star | "Monthly active users" | "Households with a week of meals cooked from their plan" |
| Tree | every KPI of the company, in boxes | parts that add up, below them bets with their proof |
| Line | "NPS drives retention" | "~ goes together in two cohorts; not tried" |

**Sources:** value for customers, ahead of income, in reach of the teams, three to five inputs; downloads, page views and daily users as bad examples: Amplitude, "What makes a good vs bad north star metric". Parts that reckon against parts that influence, leading and late measures, an owner for each: Mixpanel, "Metric trees best practices"; that scores on the lines show no cause: Mixpanel Docs, "Metric trees". The tests with a good and a bad month and the grades of proof are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
