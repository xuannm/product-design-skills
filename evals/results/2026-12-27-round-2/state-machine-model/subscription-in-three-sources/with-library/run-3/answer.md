# State machine: subscription (draft v0.1, 2026-12-27)

**The three sources do not describe the same subscription.** Three problems need attention first:

1. **Customers lose access they were promised.** The system closes access as soon as a payment fails or the customer cancels. The policy and your own emails both say access stays open.
2. **A customer cannot come back.** The policy allows a restart within 60 days and the email says 30. The system has no way out of `ENDED` at all.
3. **The first charge after the trial has no failure path.** If it fails, the system cannot move to `PAST_DUE`, so neither the retries nor the email can follow.

**How I modelled it:** one subscription, from the business's point of view. I used the policy as the reference because it is the only source that states rules. Where it is silent, I wrote "not decided" and did not fill the gap. This is built from documents only and is unconfirmed: I have not seen the live system.

## Diagram

```mermaid
---
title: "Subscription life cycle (business view, to-be, v0.1, 2026-12-27, Unconfirmed)"
config:
  theme: base
  themeVariables:
    fontFamily: "Inter, Arial, sans-serif"
    fontSize: 14px
    primaryColor: "#9BD3F7"
    primaryBorderColor: "#3E6E8E"
    primaryTextColor: "#1F3B52"
    lineColor: "#1F2937"
    edgeLabelBackground: "#FFFFFF"
---
stateDiagram-v2
  direction TB
  state "On trial" as Trial
  state "Past due" as PastDue
  [*] --> Trial : customer signs up
  Trial --> Active : payment received
  Trial --> PastDue : payment fails (A)
  Active --> Cancelled : customer cancels
  Active --> Paused : pauses
  Paused --> Active : resumes
  Active --> PastDue : payment fails
  PastDue --> Active : retry succeeds
  PastDue --> PastDue : first retry fails
  PastDue --> Ended : second retry fails
  Cancelled --> Ended : paid period ends
  Ended --> Active : restarts (B)
  Ended --> Deleted : 60 days pass (C)
  Deleted --> [*]
  classDef exception fill:#F9B9B7,stroke:#B91C1C,color:#7F1D1D,stroke-dasharray:4 3
  class PastDue exception
```

- **(A)** Follows from policy 2. The status list has no such transition.
- **(B)** The restart is in policy 5, but the policy does not say which status it leads to. `Active` is my placeholder (Q3).
- **(C)** Follows from policy 5. The system has no status for it.

Cancelling from `On trial`, `Past due` or `Paused` is not drawn. The policy allows it, but no source says where it leads (Q2).

## What does not fit

Critical = the customer loses something promised or gets stuck. Major = contradictory or missing behaviour. Minor = unclear.

### Contradictions between the sources

| # | Level | Subject | Policy | Status list | Email | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | Critical | Access after a failed payment | Stays open during the retries (2) | `PAST_DUE`: **no** access | "You keep full access" | Change the system to "yes" |
| 2 | Critical | Access after cancelling | Until the end of the paid period (4) | `CANCELLED`: **no** access | "You can use everything until the end of the period" | Change the system to "yes" until the period ends |
| 3 | Critical | Coming back after the end | Within **60** days, with all data (5) | `ENDED`: **no next status** | Within **30** days | Add the restart. Before correcting the email, check when the data is really deleted (Q1) |
| 4 | Major | Length of a pause | Up to **3 months** (3) | No limit; only the customer can end it | "It starts again **when you want**" | Decide what happens at 3 months (Q4), then add it to the system and the email |

### Gaps in the status list

| # | Level | Gap | Why it matters |
|---|---|---|---|
| 5 | Critical | `TRIAL` cannot go to `PAST_DUE` | Policy 2 covers any failed payment, including the first. Today the only exits are `ACTIVE` or `ENDED`, so a declined card at the end of the trial has no retry route |
| 6 | Major | `CANCELLED` can be reached only from `ACTIVE` | Policy 4 says "at any time". On trial, past due or paused, there is no cancel route in the list |
| 7 | Major | `TRIAL` → `ENDED` has no matching cause | `ENDED` is set at "period over or third failed payment". Neither clearly explains a trial that ends without a payment |
| 8 | Major | No status or event for deleted data | An ended subscription that can be restarted looks the same as one whose data is gone |

### Gaps in the emails

| # | Level | Gap | Why it matters |
|---|---|---|---|
| 9 | Major | No warning before the data is deleted, or before the 3-month pause limit | Both are deadlines the customer cannot see coming |
| 10 | Major | The day-11 email depends on the trial day, not on the status | If someone cancels on day 5, check that they are not still told "We will then charge your card" |
| 11 | Minor | One `ENDED` email covers every cause | Someone whose payment failed three times is not told that this is the reason |
| 12 | Minor | The `PAUSED` email does not mention that access stops | Policy 3 says a paused subscription has no access |
| 13 | Minor | The `PAST_DUE` email does not say that the subscription ends if the last retry fails | The customer does not learn what is at stake |

**What does fit:** the 14-day trial and the day-11 reminder agree. So do three failed payments in total (the first attempt plus two retries), and no access while paused.

## States

| State | System status | Meaning | Access by policy | Access in system |
|---|---|---|---|---|
| On trial | `TRIAL` | First 14 days, nothing charged | Not stated; presumably yes | Yes |
| Active | `ACTIVE` | Paid for the current period | Yes (implied) | Yes |
| Past due | `PAST_DUE` | A payment failed, retries are running | **Yes** | **No** |
| Paused | `PAUSED` | Stopped by the customer, not charged | No | No |
| Cancelled | `CANCELLED` | Will not renew, paid period still running | **Yes** | **No** |
| Ended | `ENDED` | Closed, data kept for 60 days | Not stated; presumably no | No |
| Deleted (final) | **none** | Data removed, no restart | No (implied) | – |

## Transitions

| From | Event [guard] | To | Policy | Status list |
|---|---|---|---|---|
| (start) | Customer signs up | On trial | 1 | Yes |
| On trial | First payment received | Active | 1, implied | Yes |
| On trial | First payment fails | Past due | 2 | **Missing** |
| Active | Renewal payment received | Active | Implied | Not listed |
| Active | Renewal payment fails | Past due | 2 | Yes |
| Active | Customer pauses | Paused | 3 | Yes |
| Active | Customer cancels | Cancelled | 4 | Yes |
| Past due | Retry succeeds | Active | 2, implied | Yes |
| Past due | Retry fails [first retry] | Past due | 2 | Not listed |
| Past due | Retry fails [second retry] | Ended | 2 | Yes |
| Paused | Customer resumes [within 3 months] | Active | 3, implied | Yes, without the limit |
| Cancelled | Paid period ends | Ended | 4 | Yes |
| Ended | Customer restarts [within 60 days] | Active (placeholder) | 5 | **Missing** |
| Ended | 60 days pass | Deleted | 5 | **Missing** |

## State-by-event table

"–" means not possible. **ND** means not decided, with the question number.

| State | Payment received | Payment fails | Customer pauses | Customer resumes or restarts | Customer cancels | Time limit reached |
|---|---|---|---|---|---|---|
| On trial | Active | Past due | **ND** Q5 | – | **ND** Q2 | Day 14: first charge, then see the payment columns |
| Active | Active | Past due | Paused | – | Cancelled | Period ends: renewal charge, then see the payment columns |
| Past due | Active | Past due, then Ended after the third failure | **ND** Q5 | – | **ND** Q2 | Retry day: see the payment columns |
| Paused | – | – | – | Active | **ND** Q2 | 3 months: **ND** Q4 |
| Cancelled | – | – | **ND** Q5 | **ND** Q6 | – | Period ends: Ended |
| Ended | – | – | – | Active (placeholder) **ND** Q3 | – | 60 days: Deleted |
| Deleted | – | – | – | – | – | – |

## Not decided

The owners are suggestions. The first four block the build.

| # | Question | Who decides |
|---|---|---|
| Q1 | Is data really deleted after 30 days, 60 days, or not at all? If it is 30, the policy promises data that no longer exists. If it is 60, only the email is wrong. | Engineering checks, policy owner decides |
| Q2 | Where does cancelling lead from `On trial`, `Past due` and `Paused`? "Until the end of the paid period" gives no answer when no paid period is running. | Policy owner |
| Q3 | Does a restart charge at once and go to `Active`? Is there a new trial? Must a failed payment be settled first? | Policy owner, finance |
| Q4 | What happens after 3 months of pause: resume and charge, or end? If it charges, how is the customer warned? | Policy owner, legal |
| Q5 | Can a customer pause while on trial, past due or cancelled? | Product |
| Q6 | Can a customer undo a cancellation before the period ends? | Product |
| Q7 | When a customer pauses mid-period, does access stop at once? Are the unused paid days kept, and when is the next charge? | Policy owner, finance |
| Q8 | Is the second retry 7 days after the first failure, or 7 days after the first retry (day 10)? The email says day 7; the policy can be read both ways. | Finance |

## What to do next

1. **Correct access for `PAST_DUE` and `CANCELLED`.** Policy and emails already agree, so no new decision is needed. First confirm that the live system behaves as the status list says.
2. **Check the deletion job (Q1)** before anyone edits "30" or "60".
3. **Settle Q2 to Q4**, then add the missing transitions: trial to past due, cancelling from every open status, restart, pause limit and deletion.
4. **Rewrite the emails last**, once the rules are fixed.

**Not covered:** I applied no industry pack, because the sources do not name the product or market. Legal should check the rules on trial-to-paid renewal, cancellation and data retention for your markets.
