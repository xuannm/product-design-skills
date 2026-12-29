# State machine – Subscription – v0.1 – 2026-12-27 (unconfirmed)

**The three sources do not describe the same subscription.** Three contradictions affect customers directly:

1. **Failed payment:** the policy and the email promise access during the retries. The status table removes it.
2. **Cancellation:** the policy and the email promise access until the end of the paid period. The status table removes it at once.
3. **Return after the end:** the policy gives 60 days with all data, the email says 30, and the status table has no way back at all.

Check first whether the live system really blocks access in `PAST_DUE` and `CANCELLED`. If it does, paying customers are losing access they were promised in writing. If it does not, only the table is wrong.

Point of view: the business's view of one subscription. Where sources conflict, the model follows the policy, and the conflict is listed below. That is a working choice, not a decision.

## Diagram

```mermaid
---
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
  state "Past due" as PastDue
  state "Data deleted" as Deleted
  [*] --> Trial : customer signs up
  Trial --> Active : first payment received
  Active --> PastDue : payment fails
  PastDue --> Active : retry succeeds
  Active --> Cancelled : customer cancels
  Active --> Paused : pauses     ​
  Paused --> Active : resumes
  PastDue --> Ended : third failure
  Cancelled --> Ended : paid period ends
  Ended --> Active : starts again [within 60 days]
  Ended --> Deleted : 60 days pass
  Deleted --> [*]
```

*Subscription life cycle · business view · v0.1 · unconfirmed.* Not drawn: the table's `TRIAL → ENDED`, because no source says what triggers it (Q2, Q3), and cancelling from Trial, Past due or Paused, because its target is undecided (Q2).

## What does not fit

### Contradictions between sources

| # | Topic | Policy | Status table | Email | Suggested fix |
|---|---|---|---|---|---|
| 1 | Access while payment is retried | Yes (rule 2) | `PAST_DUE`: **no** | "You keep full access" | Set access to yes |
| 2 | Access after cancelling | Until the paid period ends (rule 4) | `CANCELLED`: **no** | "You can use everything until the end of the period" | Set access to yes; `ENDED` removes it |
| 3 | Time to return with data | **60 days** (rule 5) | Nothing | **30 days** | Choose one number. Until then, delete nothing before day 60 |
| 4 | Starting again after the end | Allowed (rule 5) | `ENDED` has **no next status** | "Come back" | Add the transition; its target is Q5 |
| 5 | Length of a pause | **Up to 3 months** (rule 3) | No limit or timed exit | "It starts again **when you want**" | Decide Q1, then put the limit in the table and email |
| 6 | When a customer can cancel | **At any time** (rule 4) | Only from `ACTIVE` | Nothing | Add cancelling from Trial, Past due and Paused |

### Gaps in the status table

| # | Gap | Why it matters |
|---|---|---|
| 7 | A failed first payment after the trial has no path to `PAST_DUE` | Rule 2 gives every failed payment two retries. The table allows only `ACTIVE` or `ENDED` |
| 8 | `TRIAL → ENDED` has no matching cause | `ENDED` is set by "period over or third failed payment", but a trial that is over should lead to a charge |
| 9 | No status or date marks deleted data | From `ENDED` alone, nobody can tell a customer who can return from one who cannot |

### Gaps in the emails

| # | Email | Problem |
|---|---|---|
| 10 | Paused | Does not say that access stops, or mention the 3-month limit |
| 11 | Past due | Does not say that the subscription ends after the third failure, or how to fix the payment |
| 12 | Cancelled | "The period you paid for" is untrue for someone cancelling during the trial |
| 13 | Trial day 11 | Must not go to someone who has already cancelled. It also gives no price, exact date or way to cancel |
| 14 | Missing | No source shows an email before a pause reaches its limit, before data is deleted, or when a retry succeeds |

**What does fit:** the day-11 email matches a 14-day trial; a paused subscription has no access in both policy and table; and the third failure ends the subscription in both.

## States

| State | System status | Meaning | Access in this model | Final? |
|---|---|---|---|---|
| Trial | `TRIAL` | First 14 days, nothing charged | Yes | No |
| Active | `ACTIVE` | Payment received | Yes | No |
| Past due | `PAST_DUE` | A payment failed and is being retried | Yes (table: no) | No |
| Paused | `PAUSED` | Not charged, for up to 3 months | No | No |
| Cancelled | `CANCELLED` | Will not renew; paid time is still running | Yes (table: no) | No |
| Ended | `ENDED` | Over, but can be started again for 60 days | No | No (table: yes) |
| Data deleted | *none* | The return period has passed | No | Yes |

The customer-facing label for each state is not in the sources. "Cancelled" is easily read as "already over", which may be how contradiction 2 arose; "Cancelled, ends on [date]" would be clearer.

## Transitions

| From | Event [guard] | Action | To | Source |
|---|---|---|---|---|
| Start | Customer signs up | Start 14-day trial; email on day 11 | Trial | Policy 1, table, email |
| Trial | First payment received | – | Active | Table |
| Active | Renewal payment received | – | Active | Inferred from "payment received" |
| Active | Payment fails | Send email; schedule two retries | Past due | Policy 2, table, email |
| Past due | Retry succeeds | – | Active | Table |
| Past due | Third payment failure | Remove access; send ended email | Ended | Policy 2, table, email |
| Active | Customer pauses | Stop charges and access; send email | Paused | Policy 3, table, email |
| Paused | Customer resumes | Restore access; charging is Q4 | Active | Table, email |
| Active | Customer cancels | Send email; keep access | Cancelled | Policy 4, table, email |
| Cancelled | Paid period ends | Remove access; send ended email | Ended | Policy 4, table, email |
| Ended | Customer starts again [within 60 days] | Restore data | Active (target to confirm, Q5) | Policy 5 only |
| Ended | 60 days pass | Delete data | Data deleted | Policy 5 only |

## State-by-event table

**ND** = not decided by any source, or the sources leave the result open. "–" = not possible, by my reading.

| State \ Event | Payment received | Payment fails | Third failure | Pauses | Resumes | Cancels | Paid period ends | 3 months paused | Starts again | 60 days after end |
|---|---|---|---|---|---|---|---|---|---|---|
| **Trial** | Active | **ND** Q3 | – | **ND** Q7 | – | **ND** Q2 | – | – | – | – |
| **Active** | Active | Past due | – | Paused | – | Cancelled | Renewal charge | – | – | – |
| **Past due** | Active | Past due (second failure) | Ended | **ND** Q7 | – | **ND** Q2 | – | – | – | – |
| **Paused** | – | – | – | – | Active | **ND** Q2 | **ND** Q4 | **ND** Q1 | – | – |
| **Cancelled** | – | – | – | **ND** Q7 | – | – | Ended | – | **ND** Q6 | – |
| **Ended** | – | – | – | – | – | – | – | – | Active (Q5) | Data deleted |
| **Data deleted** | – | – | – | – | – | – | – | – | **ND** Q5 | – |

## Not decided

The owners are suggestions.

| # | Question | Who decides |
|---|---|---|
| Q1 | What happens after 3 months of pause: automatic restart with a charge, or the end? Is the customer warned? Is the limit per pause or in total? | Product, finance |
| Q2 | Where does cancelling lead from Trial, Past due and Paused? There may be no paid time left. Does a trial customer keep the remaining trial days, and do retries stop when a past-due customer cancels? | Product, finance |
| Q3 | If the first payment after the trial fails, do the retries apply, with access? | Product, finance |
| Q4 | If someone pauses mid-period, are the remaining paid days lost, saved or used first? When is the next charge after resuming, and what if it fails? | Product, finance |
| Q5 | Does starting again require a payment first? Can a customer who returns after deletion have a new trial? | Product |
| Q6 | Can a customer undo a cancellation before the paid period ends? | Product |
| Q7 | Can someone pause during the trial, while past due or after cancelling? Pausing while past due could sidestep the retries. | Product, finance |
| Q8 | Are retries on days 3 and 7 after the first failure, or is the second one 7 days after the first retry (day 10)? The email suggests days 3 and 7; the policy can be read both ways. | Finance, engineering |

## Next steps

1. **Engineering:** confirm the real access rules for `PAST_DUE` and `CANCELLED`, and when data is actually deleted.
2. **Product and finance:** settle 30 or 60 days, then Q1 to Q4. These involve money or access.
3. **Then** correct the status table and the emails together, using the policy as the reference.

**Email wording to use once the rules are confirmed:**

- **Paused:** "Your subscription is paused. You won't be charged, and you won't have access until you restart it. You can pause until [date]. [What happens then: Q1]"
- **Past due:** "Your payment failed. You keep full access while we try again on [date] and [date]. If the last try fails, your subscription ends. Update your payment details: [link]"
- **Ended:** "Your subscription has ended. Start again by [date] and all your data will still be there. After that, we delete it."

## Limits of this review

- It uses the three files only. I have not seen the live system, and the billing period length is not stated in any source.
- I applied the e-commerce pack through its general brief; it has no checks specific to state machines. Legal should check the trial-to-paid notice, the cancellation terms and the data deletion promise for each market you sell in.
