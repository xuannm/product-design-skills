# Reading a number before explaining it

Read with `xnm-behavior-analytics-review`. All examples are invented.

## Is it counted right?
| Ask | Because | Quick look |
|---|---|---|
| What makes the event fire: opening, tapping, or the answer of the server? Once, or each time? | "Order sent" may only mean that the button was shown | the definition, then one own run through the flow with the log open |
| Did the top or the bottom of the share move? | A campaign brings people who only look. The share falls and as many buy as before | the two plain counts side by side |
| Must everybody pass this step, in this order? | People skip it, come back later, or enter in the middle | who reached the end without it |
| How long does one have to finish? | Those who return tomorrow count as lost today | the same funnel with a longer window |
| What else changed that week? | release, price, campaign, holiday, breakdown, new consent banner, new tracking | a line of dates under the chart |
| Is one person one row? | devices, cleared cookies, shared accounts | visits and signed-in people compared |
| Does it hold in each group? | The mix can change while no group does, and a total can even point the other way from all its parts | the same number by device, new or known, source |
| Is it large enough to mean anything? | small counts jump | the interval, `xnm-ux-statistics` |

If the difference disappears in one of these, say so and stop: that is the result. A figure that looks too good or too strange is checked twice.

## What the shape suggests
| Shape | Look first at | It could also be |
|---|---|---|
| One steep step, flat before and after | something that blocks there: a demand, an error, a price, a thing they do not have at hand | an optional step; an event that is missing on one device |
| A steady loss at every step | length and effort of the whole, or people who never meant to finish. Cutting one step moves the end only a little | a wide entrance: the wrong people come in |
| Coming back falls, then levels off | those who stay have found a use: what do they do in the first days that the others do not? | only those with an old habit are left |
| Coming back falls and keeps falling | whether it is worth returning at all, before the first screens are polished | something needed once a year, looked at by the week |
| Falls, then rises again | what brought people back: a reminder, a season, a new function | people who left are no longer in the base |
| Two humps in time or number | two kinds of people or tasks: separate them before any average | a time-out, or a tab left open |
| A sudden step up or down on one day | what was released or measured differently that day | an outside event |
| A slow slope over months | who comes in, how the mix changes | a season: compare with last year |

An average between two humps describes nobody. Each row is a place to look, with at least one other reading; none is a cause.

## When a number got better
Ask what people came for, and look one step later: finished more often and understood less, faster and with more corrections, fewer calls because the number is hidden. How a measure rises while people are worse off: `metric-record.md` in the references of `xnm-ux-metrics-heart`.

## The order of testing
| Hypothesis | Wrong if | Cheapest look | Time |
|---|---|---|---|
| The event is missing on tablets | tablets show orders without it | one query | an hour |
| The postcode field refuses valid entries | its errors are as rare as elsewhere | error log | an hour |
| People want to see the delivery cost first | those who saw it earlier leave as often | recordings, then five sessions | a week |

Leave out a hypothesis that no result could speak against. If all are cheap, start with the one that would change the decision most.

**Sources:** Nielsen Norman Group, "Three Uses for Analytics in User-Experience Practice" (2013): look for the place, form a hypothesis, check with another method. Reading of retention curves: Amplitude, "Retention curve". The rest is common practice in product analysis.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
