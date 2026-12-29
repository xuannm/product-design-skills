# Subscription life cycle: model and mismatches

The three sources do not describe the same product. Four direct contradictions need fixing first:

1. **Failed payment:** the policy and the email promise access, but the system removes it.
2. **Cancellation:** the policy and the email promise access until the paid period ends, but the system removes it at once.
3. **Coming back:** the policy and the email both offer it, but the system has no way out of `ENDED`.
4. **Time to come back:** the policy says 60 days, the email says 30.

There are also paths the policy needs and the system lacks: a first payment that fails after the trial, cancelling while paused or past due, the 3-month pause limit, and data deletion.

I treated the policy as the intended behaviour, because the emails agree with it on both access questions. Please confirm that. I only have the status table, not the running system, so test on a real account whether access is really cut or the table is out of date.

## The model, following the policy

Transitions marked **[+]** are missing from the system table. **[D1]** to **[D3]** depend on the decisions listed further down.

```mermaid
stateDiagram-v2
    [*] --> TRIAL: sign-up
    TRIAL --> ACTIVE: day 14, payment succeeds
    TRIAL --> PAST_DUE: day 14, payment fails [+]
    TRIAL --> ENDED: customer cancels [D1]
    ACTIVE --> PAST_DUE: renewal payment fails
    ACTIVE --> PAUSED: customer pauses
    ACTIVE --> CANCELLED: customer cancels
    PAST_DUE --> ACTIVE: retry succeeds
    PAST_DUE --> ENDED: third failure
    PAST_DUE --> ENDED: customer cancels [+] [D2]
    PAUSED --> ACTIVE: customer resumes
    PAUSED --> ACTIVE: 3 months reached [+] [D3]
    PAUSED --> ENDED: customer cancels [+] [D2]
    CANCELLED --> ENDED: paid period ends
    ENDED --> ACTIVE: restart within 60 days, payment succeeds [+]
    ENDED --> DELETED: 60 days passed [+]
    DELETED --> [*]
```

`DELETED` can be a status or a date on `ENDED`. Either way, the system must be able to tell "can come back with data" from "data is gone".

### Access, source by source

| Status | Policy | System | Email | Fits? |
|---|---|---|---|---|
| TRIAL | Not stated, implied yes | Yes | Not stated | Yes |
| ACTIVE | Implied yes | Yes | No email | Yes |
| PAST_DUE | **Yes**, during retries | **No** | **Yes**, "full access" | **No** |
| PAUSED | No | No | Does not say | Partly: the email leaves it out |
| CANCELLED | **Yes**, to end of paid period | **No** | **Yes** | **No** |
| ENDED | Not stated, implied no | No | Not stated | Yes |

## What does not fit

### Critical: customers lose something they were promised

| # | Mismatch | Effect | Fix |
|---|---|---|---|
| 1 | `PAST_DUE` has no access in the system. Policy rule 2 and the email say it does. | A customer with an expired card is locked out while reading that they have full access. | Set access to **yes** in `PAST_DUE`. |
| 2 | `CANCELLED` has no access in the system. Policy rule 4 and the email say it lasts until the paid period ends. | Customers lose time they have paid for. Expect refund requests and complaints. | Set access to **yes** in `CANCELLED`; remove it at `ENDED`. |
| 3 | `ENDED` has no next status. Policy rule 5 and the email invite the customer back. | The email leads to a dead end, or to a new sign-up that may not have the old data. | Add `ENDED → ACTIVE` within the window. |

### High: a needed path or limit is missing or wrong

| # | Mismatch | Effect | Fix |
|---|---|---|---|
| 4 | The policy gives 60 days to return, the email 30. | Customers on days 31–60 think their data is gone and do not return. Data is also kept longer than they were told. | Choose one number and use it everywhere, including the deletion job. |
| 5 | `TRIAL` cannot go to `PAST_DUE`. | If the first charge fails, the system can only activate without payment or end at once. Policy rule 2 gives two more attempts. | Add `TRIAL → PAST_DUE`, or state in the policy that the first charge has no retries. |
| 6 | The policy says cancel "at any time". The system offers `CANCELLED` only from `ACTIVE`, and no cancel path from `PAUSED` or `PAST_DUE`. | A paused customer must resume, and may be charged, in order to cancel. A past-due customer may still be charged by a retry. | Add cancel from both, and stop pending retries. |
| 7 | The policy limits a pause to 3 months. The system has no such limit, and the email says "It starts again when you want." | The pause may never end, or billing may restart without warning. | Add the limit and what follows it (D3). Put the end date in the email. |
| 8 | The policy deletes data after 60 days. No status, date or email covers this. | Nobody can see from these sources whether deletion happens, and customers get no last warning. | Add a deletion date and a reminder before it. |

### Medium: unclear rules and triggers

| # | Issue | Fix |
|---|---|---|
| 9 | `ACTIVE` is set by "payment received", but a customer can also resume from `PAUSED`. It is unclear whether resuming takes a payment. | List a trigger for each transition, not one per status. |
| 10 | `ENDED` is set by "period over or third failed payment". Cancelling a trial fits neither clearly. | Add the trigger and store the reason for ending. |
| 11 | "After 3 and after 7 days" can mean days 3 and 7, or day 3 and then 7 days later (day 10). The email reads it as days 3 and 7. | Write "3 and 7 days after the first failure" in the policy. |
| 12 | One `ENDED` email covers a cancelled trial, a finished cancellation and a failed payment. | Vary it by reason. After failed payments, ask for a new card. |

## Emails to change or add

**Change** (assuming 60 days and the policy's access rules)

- **PAUSED:** "Your subscription is paused. You won't be charged and you won't have access. You can restart any time before [date]. On [date], [what happens]."
- **ENDED:** "Your subscription ended on [date] because [reason]. Restart by [date] and all your data will still be there. After that we delete it."
- **PAST_DUE:** the wording is right once access is fixed. Add an "Update your card" link and the date access would end.
- **Trial day 11:** the timing fits a 14-day trial. Add the amount, the charge date and how to cancel. Do not send it to people who have already cancelled.

**Add**

- Payment recovered: "Your payment went through. Nothing else to do."
- Pause ending soon, with the date and amount if a charge follows.
- Data about to be deleted, with the date and a restart link.
- Subscription resumed or restarted, with the next charge date.

## Decisions we need from you

| | Question | My suggestion |
|---|---|---|
| **D1** | Does cancelling a trial end access now or on day 14? The policy only covers a *paid* period. | Keep access until day 14 and take no payment. This means using `CANCELLED` for trials, with its own email, because the current one mentions a period "you paid for". |
| **D2** | What does cancelling mean in `PAUSED` and `PAST_DUE`? | End at once and stop all charges. If a paused customer has unused paid days, settle D4 first. |
| **D3** | What happens when a pause reaches 3 months? | Resume and charge, but only after a reminder with the date and amount. If you cannot send one reliably, end the subscription instead. |
| **D4** | A customer pauses halfway through a paid month. What happens to the remaining days? | Save them and add them back on resume. Otherwise pausing costs paid time that cancelling would not. |
| **D5** | Is the return window 30 or 60 days, and does it start when the status becomes `ENDED`? | 60 days from `ENDED`, as in the policy, if your data-retention rules allow it. |
| **D6** | Can a customer undo a cancellation before the period ends? The system only allows `CANCELLED → ENDED`. | Yes, add `CANCELLED → ACTIVE` with no new charge until the renewal date. |
| **D7** | Does a restart charge at once, or give a new trial? | Charge at once, with no second trial. |

## What to do first

1. Check access on one real `PAST_DUE` and one real `CANCELLED` account. If the table is right, fix both now.
2. Agree on 30 or 60 days. Until then, make sure no data is deleted before day 60.
3. Add the way back from `ENDED`, or remove the invitation from the email until it exists.
4. Settle D1–D7, then add the missing transitions and update the emails together.

**What already fits:** the 14-day trial and its day-11 reminder, three payment attempts in total (the first plus two retries), and no access while paused.
