# Subscription life cycle, and what does not fit

The three sources agree on the six stages, but not on what happens in them. The most serious problems:

1. **Customers who cancel lose access they have paid for.** The policy and the email both promise access until the end of the paid period. The status table says no access.
2. **Customers with a failed payment are locked out while the email tells them they have full access.**
3. **An ended subscription cannot be restarted.** The policy allows 60 days, the email says 30, and the status table has no way back at all.

I read only the three files. `statuses.csv` may not match what the live system does, so check the access flags there before anyone changes code.

## 1. The life cycle

This is the model the policy describes, using the system's status names. Transitions marked **[missing]** are needed by the policy but are not in the status table. Those marked **[open]** are my reading of a case the policy does not settle.

```mermaid
stateDiagram-v2
    [*] --> TRIAL : sign-up
    TRIAL --> ACTIVE : day 14, payment received
    TRIAL --> PAST_DUE : first payment fails [missing]
    TRIAL --> ENDED : customer cancels [open - now or on day 14]
    ACTIVE --> ACTIVE : renewal paid
    ACTIVE --> PAST_DUE : renewal payment fails
    ACTIVE --> PAUSED : customer pauses
    ACTIVE --> CANCELLED : customer cancels
    PAST_DUE --> ACTIVE : a retry succeeds
    PAST_DUE --> ENDED : third failure
    PAST_DUE --> ENDED : customer cancels [missing]
    PAUSED --> ACTIVE : customer resumes
    PAUSED --> ENDED : customer cancels [missing]
    PAUSED --> ACTIVE : 3 months reached [open - resume or end]
    CANCELLED --> ENDED : paid period over
    ENDED --> ACTIVE : restart within 60 days [missing]
    ENDED --> DELETED : after 60 days [missing]
    DELETED --> [*]
```

`DELETED` is my name for the last step. The system has no such status.

### Stage by stage

| Status | Starts when | Access: policy | Access: system | Access: email | Charged? (policy) | Fits? |
|---|---|---|---|---|---|---|
| TRIAL | Sign-up | Not stated, implied yes | Yes | Not stated | No, for 14 days | Yes |
| ACTIVE | Payment received | Implied yes | Yes | No email | Yes | Yes |
| PAST_DUE | Payment failed | **Yes** | **No** | **Yes, "full access"** | Retried after 3 and 7 days | **No** |
| PAUSED | Customer pauses | No | No | Not stated | No | Access fits, the time limit does not |
| CANCELLED | Customer cancels | **Yes, to end of paid period** | **No** | **Yes, to end of paid period** | Not stated, presumably no | **No** |
| ENDED | Period over or third failure | Not stated, implied no | No | Not stated | Not stated, presumably no | Access fits, the way back does not |

## 2. Where the sources contradict each other

Most serious first.

| # | Conflict | Policy | System | Email | What the customer experiences | Suggested fix |
|---|---|---|---|---|---|---|
| 1 | Access after cancelling | Until end of paid period (rule 4) | None | Until end of paid period | Pays for a month, cancels on day 5, loses the other 25 or so days | Set CANCELLED access to yes. It becomes no at ENDED |
| 2 | Access while payment is retried | Open (rule 2) | None | "Full access" | Locked out just after reading that they are not | Set PAST_DUE access to yes |
| 3 | Restarting after the end | 60 days, with all data (rule 5) | No next status | 30 days | Comes back as invited and finds no route. Or stays away on day 45, believing the data is gone | Add ENDED → ACTIVE. Use one number everywhere |
| 4 | Length of a pause | Up to 3 months (rule 3) | No limit and no timed exit | "Starts again when you want" | Is never told there is a limit, so whatever happens at 3 months is a surprise | Decide what happens at 3 months, then put the date in the email |

For 1 and 2, two sources agree against the system, so the status table is the likely error. For 3, nothing shows which number is right. **Find out when data is really deleted before changing the email**: if deletion runs at 30 days, changing the email to 60 would create a false promise.

## 3. What is missing

**Transitions**

| Gap | Why it matters |
|---|---|
| TRIAL → PAST_DUE | The first charge can fail like any other. Today TRIAL leads only to ACTIVE or ENDED, so the retries in rule 2 may be skipped |
| Cancelling from PAST_DUE or PAUSED | Rule 4 says "at any time". The table allows it only from ACTIVE. A paused customer must first resume, and may be charged, in order to leave |
| Cancelling during the trial | TRIAL → ENDED exists, but the trigger for ENDED ("period over or third failed payment") does not mention cancelling. There is also no "paid period" to give access until |
| Data deletion | Rule 5 deletes data after 60 days. No status, trigger or email covers it |
| PAUSED → ACTIVE without a payment | ACTIVE is set only by "payment received". If a customer resumes with paid days left, nothing is due and the trigger never fires |

**Emails**

- **Before deletion:** no warning. This is the one step that cannot be undone, so I would add this first.
- **Before a pause reaches 3 months:** no reminder.
- **After a retry succeeds:** nothing tells the customer the problem is solved.
- **PAST_DUE:** it does not say how to fix the card, or that the subscription ends after the last retry.
- **PAUSED:** it does not say that access stops and charging stops.
- **ENDED:** one text serves three situations: cancelled, payment failed and trial over. Someone whose card failed needs a different next step from someone who chose to leave.
- **Trial day 11:** the trigger is a day, not a status. Check that people who have already cancelled do not receive "we will then charge your card".

## 4. What does fit

- **Three failures:** the first attempt plus two retries makes three, so rule 2 is consistent with the ENDED trigger.
- **Trial reminder:** day 11 plus 3 days is day 14.
- **Retry days:** the email says day 3 and day 7. The policy could also be read as 7 days after the first retry, which would be day 10. I used day 7. The policy should say "after the first failure".

## 5. Questions to decide

1. **What happens when a pause reaches 3 months?** I would resume only after a reminder with the date and an easy way to cancel. Ending instead avoids an unexpected charge, but starts the 60-day deletion clock.
2. **What happens to paid days when someone pauses mid-period?** As written, access stops at once and the days seem lost. Either start the pause at the end of the period or carry the days over.
3. **Is it 60 days or 30?** And does the clock start at ENDED, not at the day of cancelling? I assumed ENDED.
4. **If someone cancels in the trial, does access stop now or on day 14?** I suggest day 14, in line with rule 4.
5. **If someone cancels while PAST_DUE or PAUSED, do they end at once?** No unused paid period may remain. For PAST_DUE, retries should also stop.
6. **Does a restart include a new trial?** Rule 1 says a subscription starts with one. The diagram assumes no trial and payment first.
7. **Can a cancelled customer change their mind before the period ends?** No source mentions it. I suggest allowing CANCELLED → ACTIVE.

## 6. Suggested status table

It uses my suggestions above. Items marked * depend on section 5.

| Status | Set when | Access | Next status |
|---|---|---|---|
| TRIAL | Sign-up | Yes | ACTIVE, PAST_DUE, ENDED* |
| ACTIVE | Payment received, or resumed with paid days left* | Yes | PAST_DUE, PAUSED, CANCELLED |
| PAST_DUE | Any payment fails, including the first | **Yes** | ACTIVE, ENDED (third failure or customer cancels*) |
| PAUSED | Customer pauses | No | ACTIVE, ENDED (customer cancels*), 3-month exit* |
| CANCELLED | Customer cancels while a paid period is running | **Yes** | ENDED, ACTIVE* |
| ENDED | Paid period over, third failure, or cancelled with no paid time left* | No | ACTIVE (within 60 days*), DELETED |
| DELETED | 60 days after ENDED* | No | None |

**Order of work:** confirm the live access behaviour for CANCELLED and PAST_DUE and correct it. Next, confirm the real deletion date and open a way to restart. Then settle the pause questions, and rewrite the emails last so that they describe the final rules.
