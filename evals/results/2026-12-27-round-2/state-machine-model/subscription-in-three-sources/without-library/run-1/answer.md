# Subscription life cycle: model and mismatches

**The three sources do not describe the same subscription.** There are four direct contradictions:

1. **Failed payment:** the policy and the email promise access, but the status table removes it.
2. **Cancellation:** the policy and the email promise access until the paid period ends, but the status table removes it.
3. **Coming back after the end:** the policy says 60 days, the email says 30, and the status table has no way back at all.
4. **Pause length:** the policy says 3 months at most. The email says "when you want", and the status table has no limit.

Several steps the policy needs are also missing from the status table, such as a failed first payment after the trial.

I used the policy as the reference for the model, because it is the only source that states rules. That is an assumption: please confirm that it is current. I have only seen the status table, not the live system, so check there whether customers are really losing access.

## The life cycle according to the policy

```mermaid
stateDiagram-v2
    [*] --> TRIAL: sign-up
    TRIAL --> ACTIVE: day 14, payment received
    TRIAL --> PAST_DUE: day 14, payment failed (missing)
    TRIAL --> ENDED: customer cancels (timing open)
    ACTIVE --> ACTIVE: renewal paid
    ACTIVE --> PAST_DUE: renewal failed
    PAST_DUE --> ACTIVE: retry succeeds (day 3 or 7)
    PAST_DUE --> ENDED: third failure (day 7)
    PAST_DUE --> CANCELLED: customer cancels (missing)
    ACTIVE --> PAUSED: customer pauses
    PAUSED --> ACTIVE: customer resumes
    PAUSED --> CANCELLED: customer cancels (missing)
    PAUSED --> LimitReached: 3 months reached (missing)
    ACTIVE --> CANCELLED: customer cancels
    CANCELLED --> ENDED: paid period over
    ENDED --> ACTIVE: restart within 60 days (missing)
    ENDED --> DELETED: after 60 days (missing)
    DELETED --> [*]
    LimitReached: Outcome not defined
```

"Missing" means the policy needs or implies the step, but the status table does not have it. `DELETED` is my name for the state after data deletion. "Outcome not defined" marks an open decision, not a proposed status.

| Status | Access: policy | Access: status table | Access: email | Fits? |
|---|---|---|---|---|
| TRIAL | Yes (implied) | Yes | Not stated | Yes |
| ACTIVE | Yes (implied) | Yes | No email | Yes |
| PAST_DUE | **Yes**, during retries | **No** | **Yes**, "full access" | **No** |
| PAUSED | No | No | Not stated | Yes, but the email omits it |
| CANCELLED | **Yes**, to end of paid period | **No** | **Yes**, to end of paid period | **No** |
| ENDED | No (implied) | No | Not stated | Yes |

## What does not fit

### A. Direct contradictions, most serious first

| # | Topic | Policy | Status table | Email | Effect on the customer |
|---|---|---|---|---|---|
| 1 | Access after cancelling | Until the paid period ends | None | Until the paid period ends | Loses time already paid for, just after being told otherwise |
| 2 | Access after a failed payment | Open during retries | None | Full access | Is locked out for up to 7 days while the email says the opposite |
| 3 | Return after the end | Within 60 days, with all data | No next status | Within 30 days | May find no way back. Someone on day 31–60 may wrongly think the data is gone |
| 4 | Length of a pause | Up to 3 months | No limit | "When you want" | Is not told about the limit or what happens when it is reached |

### B. Steps missing from the status table

| # | Situation | Why it is a problem |
|---|---|---|
| 5 | **The first payment after the trial fails** | TRIAL can only go to ACTIVE or ENDED. ACTIVE needs a received payment, so the customer would end at once, without the retries in rule 2. |
| 6 | **The customer cancels while PAUSED or PAST_DUE** | Rule 4 says "at any time", but neither status leads to CANCELLED. A paused customer would have to resume, and perhaps pay, in order to cancel. |
| 7 | **The customer cancels during the trial** | TRIAL → ENDED may cover this, but its trigger ("period over or third failed payment") does not mention cancelling. Rule 4 does not help, because a trial has no paid period. |
| 8 | **The pause reaches 3 months** | No source says whether the subscription resumes and charges, or ends. |
| 9 | **Data is deleted after 60 days** | No status, trigger or email covers it. ENDED therefore means both "can return" and "data gone". |
| 10 | **The customer resumes after a pause** | ACTIVE is set by "payment received". It is unclear whether resuming charges at once, and what happens if that payment fails. |

### C. Emails that are incomplete or could mislead

- **Trial, day 11:** the timing is right (14 − 11 = 3 days). But the trigger is only the day, so check that people who have already cancelled do not receive "We will then charge your card".
- **PAUSED:** does not say that access stops, that charging stops, or that there is a 3-month limit.
- **ENDED:** gives one message for every cause. Someone whose payment failed three times is not told that this is the reason.
- **No email for:** the pause limit approaching, data about to be deleted, payment recovered, or subscription resumed. The first two matter most, because the customer could be charged or lose data without warning.

### What does fit

- The first attempt plus retries on day 3 and day 7 gives three failures, so "third failure" agrees across all three sources. The policy should say that both days count from the first failure, as the email implies.
- "Paused" means no access in both the policy and the status table.

## Suggested corrections

**Can be fixed now, if the policy is confirmed**

1. Set access to **yes** for PAST_DUE and CANCELLED. If a customer cancels while PAST_DUE, there may be no paid period left; see question 3.
2. Add TRIAL → PAST_DUE, PAUSED → CANCELLED, PAST_DUE → CANCELLED and ENDED → ACTIVE (within 60 days).
3. Add a DELETED status, or a deletion date on ENDED.
4. Store the reason for ENDED: trial cancelled, subscription cancelled, or payment failed.
5. Correct two emails:
   - **ENDED:** "Your subscription has ended. Come back by [date] and all your data will still be there. After that, we delete it." Set the date to 60 days after the end.
   - **PAUSED:** "Your subscription is paused. You will not be charged and you will not have access. You can resume at any time until [date]." Add what happens on that date once it is decided.

**Until the 60 days are confirmed,** do not delete any data on day 30. Keeping it longer can be undone; deletion cannot.

## Decisions we need from you

1. **Is it 60 or 30 days,** and what does the data deletion job actually use?
2. **What happens after 3 months of pause?** I suggest ending the subscription rather than charging, with a reminder beforehand. An unexpected charge after three months without access is likely to cause complaints. The 60-day return period would then begin.
3. **When does access stop if someone cancels during the trial or while PAST_DUE?** I suggest the end of day 14 for the trial, and immediately for PAST_DUE if nothing is paid.
4. **What happens to paid days left when someone pauses?** The policy removes access during a pause but does not say whether those days are kept. I suggest keeping them and charging only once they are used.
5. **What does a restart after ENDED involve?** I assumed an immediate payment and no second trial.
6. **Can someone pause during the trial or while PAST_DUE, or pause repeatedly?** The table allows pausing only from ACTIVE, and nothing limits back-to-back pauses.

**First step:** check one real PAST_DUE account and one real CANCELLED account. If they have no access, fix that before the rest, because customers are being told something untrue today.
