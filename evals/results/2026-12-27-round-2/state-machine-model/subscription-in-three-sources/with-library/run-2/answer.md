# State machine: Subscription, v0.1 (unconfirmed)

**The three sources do not describe the same subscription.** Three conflicts need fixing first:

1. **Failed payment:** the status table removes access at once. The policy and the email both promise access while you retry.
2. **Cancellation:** the status table removes access at once. The policy and the email both promise access until the paid period ends.
3. **Coming back:** the policy gives 60 days, the email says 30, and the status table has no way back at all.

In the first two, a customer reads "you keep full access" while locked out. I only have the status table, not the live system, so first check whether the product really behaves as the table says.

Point of view: the business's view of one subscription. The model follows `policy.md` where the sources conflict, because it states the rules. That is my working choice; please confirm it.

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
  state "On trial" as Trial
  state "Past due" as PastDue
  state "Ended (data kept)" as Ended
  state "Closed (data deleted)" as Closed
  [*] --> Trial : customer signs up
  Trial --> Active : trial ends [paid]
  Trial --> PastDue : trial ends [unpaid]
  Active --> PastDue : renewal due [unpaid]
  PastDue --> Active : retry succeeds
  Active --> Paused : customer pauses
  Paused --> Active : customer resumes
  Active --> Cancelled : customer cancels
  Cancelled --> Ended : paid period ends
  PastDue --> Ended : third failure
  Ended --> Active : customer restarts
  Ended --> Closed : 60 days pass
  Closed --> [*]
  classDef exception fill:#F9B9B7,stroke:#B91C1C,color:#7F1D1D,stroke-dasharray:4 3
  class PastDue exception
```

*Subscription life cycle, business view, as the policy describes it. v0.1, unconfirmed. Successful renewals and the second failed payment change no state, so they are not drawn. Undecided cases are listed below, not drawn.*

## States

| State | System status | Meaning | Access: policy | Access: status table | Access: email |
|---|---|---|---|---|---|
| On trial | TRIAL | First 14 days, no payment taken | Not stated; implied yes | Yes | Not stated |
| Active | ACTIVE | Paid and running | Implied yes | Yes | No email |
| Past due | PAST_DUE | A payment failed, retries are running | **Yes** | **No** | **Yes** |
| Paused | PAUSED | Stopped by the customer, not charged, up to 3 months | No | No | Not stated |
| Cancelled | CANCELLED | Will not renew, paid period still running | **Yes** | **No** | **Yes** |
| Ended (data kept) | ENDED | Over, can be restarted for 60 days | Not stated | No | Not stated |
| Closed (data deleted) | **none** | Final, nothing left to restore | Not stated | Missing | Not stated |

"Ended" and "Closed" must be separate: one can be restarted with its data, the other cannot. The system uses ENDED for both.

## Transitions

| From | Event [guard] | To | Policy rule | In the status table? |
|---|---|---|---|---|
| Start | customer signs up | On trial | 1 | Yes |
| On trial | trial ends [payment succeeds] | Active | 1, implied | Yes |
| On trial | trial ends [payment fails] | Past due | 2, if it covers the first payment | **No** |
| Active | renewal due [payment succeeds] | Active | Implied | Not listed |
| Active | renewal due [payment fails] | Past due | 2 | Yes |
| Past due | retry succeeds | Active | 2, implied | Yes |
| Past due | second failure | Past due | 2 | Not listed |
| Past due | third failure | Ended | 2 | Yes |
| Active | customer pauses | Paused | 3 | Yes |
| Paused | customer resumes [within 3 months] | Active | 3, implied | Yes, without the limit |
| Active | customer cancels | Cancelled | 4 | Yes |
| Cancelled | paid period ends | Ended | 4 | Yes |
| Ended | customer restarts [within 60 days] | Active, once paid (to confirm) | 5 | **No** |
| Ended | 60 days pass / delete data | Closed | 5 | **No** |

## What does not fit

### Sources that contradict each other

| # | Severity | Conflict | Suggested fix |
|---|---|---|---|
| 1 | Critical | **Past due access.** Policy rule 2 and the email: open. Status table: no. | Set PAST_DUE access to yes |
| 2 | Critical | **Cancelled access.** Policy rule 4 and the email: until the paid period ends. Status table: no. The customer loses time already paid for. | Set CANCELLED access to yes, and to no only at ENDED |
| 3 | Critical | **Return window.** Policy rule 5: 60 days. Email: 30. Also find out which number the deletion job uses: if it is 30, data is deleted earlier than the policy allows. | Agree one number, then use it in the policy, the email and the job |
| 4 | Critical | **No way back.** Policy and email both invite a return, but ENDED has no next status. | Add ENDED → ACTIVE |
| 5 | High | **Cancel "at any time".** Only ACTIVE leads to CANCELLED. TRIAL, PAST_DUE and PAUSED have no cancel route. TRIAL can reach ENDED, but cancelling is not among the causes listed for ENDED. | Add a cancel route from all three (questions 2 to 4) |
| 6 | High | **First payment fails after the trial.** Rule 2 promises retries, but TRIAL cannot become PAST_DUE. | Add TRIAL → PAST_DUE, or write an exception into the policy |
| 7 | Medium | **Pause length.** Policy: 3 months at most. Email: "It starts again when you want." The table has no limit either. | Put the end date in the email, and add the time limit to the system |

### Missing from the sources

- **The end of a pause.** Nobody says what happens after 3 months. As written, a paused subscription can stay paused for ever.
- **Data deletion.** There is no status for it and no warning email.
- **Other silent moments.** There is no email for a recovered payment, for a pause about to end, or for a restart.
- **One ENDED email for every cause.** Someone whose card failed three times gets the same text as someone who cancelled, with no reason given.

### What does fit

- The first charge plus two retries makes three failures, so rule 2 is consistent with itself.
- The email on trial day 11 saying "3 days" agrees with a 14-day trial.
- The day 3 and day 7 retries match between the policy and the email.

## State-by-event table

ND = not decided; the number is the question below. "–" = not possible, because the event belongs to another state.

| State \ Event | Charge succeeds | Charge fails | Customer cancels | Customer pauses | Customer resumes or restarts | Time limit reached |
|---|---|---|---|---|---|---|
| On trial | Active | Past due (Q1) | ND (Q2) | ND (Q6) | – | Day 14: first charge is made |
| Active | Active | Past due | Cancelled | Paused | – | Period ends: renewal charge is made |
| Past due | Active | 1st retry: Past due; 2nd retry: Ended | ND (Q3) | ND (Q6) | – | Day 3 and day 7: retry |
| Paused | – | – | ND (Q4) | – | Active (if a charge is due and fails: Q7) | 3 months: ND (Q5) |
| Cancelled | – | – | – | ND (Q6) | Undo the cancellation: ND (Q8) | Period ends: Ended |
| Ended | – | – | – | – | Active (if the charge fails: Q9) | 60 days: Closed |
| Closed | – | – | – | – | New sign-up; second trial: ND (Q9) | – |

## Not decided

The owners are suggestions.

| # | Question | Who decides |
|---|---|---|
| Q1 | Does a failed first payment get the same retries and open access? That would give up to 7 more unpaid days after the trial. | Product, finance |
| Q2 | If someone cancels during the trial, does access stop at once or on day 14? Rule 4 speaks only of a "paid period", and there is none. | Product |
| Q3 | If someone cancels while past due, do retries stop, and does access end at once? | Product, finance |
| Q4 | If someone cancels while paused, does it end at once? Is unused paid time returned? | Product, finance |
| Q5 | **After 3 months of pause: restart and charge, or end?** If it restarts, what notice does the customer get? | Product, legal |
| Q6 | Can someone pause during the trial, while past due or after cancelling? Can they pause repeatedly, and is 3 months the limit per pause or in total? | Product |
| Q7 | Pausing removes access at once. What happens to days already paid for, and when is the next charge after resuming? | Product, finance |
| Q8 | Can a customer undo a cancellation before the period ends? | Product |
| Q9 | Does a restart need payment first, including any unpaid amount? What if that payment fails? Can a closed customer have another trial? | Product, finance |
| Q10 | Is "after 7 days" counted from the first failure (day 7) or from the first retry (day 10)? The email suggests day 7. | Finance, engineering |
| Q11 | Is a card required at sign-up? The trial email assumes one; the policy does not say. | Product |

## Suggested order of work

1. Check live behaviour for conflicts 1 to 4, starting with access in PAST_DUE and CANCELLED and the deletion date.
2. Decide the return window (60 or 30 days) and Q5. Both affect customers' data or money.
3. Correct the status table: two access values, the missing routes, and a closed status.
4. Correct the ENDED and PAUSED emails. The PAST_DUE and CANCELLED emails already match the policy, so leave them.

If the number stays at 60, this ENDED text would match: "Your subscription has ended. Restart it within 60 days and all your data will still be there. After that, we delete it."

## Limits of this model

- No industry pack was applied, because the files do not say what the product is or whether it is sold to consumers or businesses. Tell me which, and I can add the checks for that field.
- Legal should check the rules on automatic renewal, cancellation and data retention for your markets. I have not assessed them.
- I ran a structure check on the model. Its one error was the pause with no time limit (Q5).
