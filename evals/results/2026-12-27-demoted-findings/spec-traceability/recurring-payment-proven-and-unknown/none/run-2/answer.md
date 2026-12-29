**They don't fit together yet.** Three points contradict each other, and one can't be checked because its export failed. Settle these four before Monday. If that isn't possible, development can start on the parts listed at the end.

## Settle before Monday

| # | What doesn't fit | What to do | Who |
| --- | --- | --- | --- |
| 1 | **The first payment date is missing.** REQ-RP-02 and T2 require it before confirming. RP-020 only says "every month, on day 1", so T2 would fail. | Add a line to RP-020, for example "First payment: 1 February". | Design |
| 2 | **Pausing has no way in.** REQ-RP-03 and T3 require pause and continue. RP-040 only has "Edit" and "Stop payment", and no other screen offers it. | Add "Pause" to RP-040, plus a paused state, for example "Paused. No payments are being made." with the button "Continue payments". | Design |
| 3 | **The limit differs.** REQ-RP-07 and RP-010 say 1,000.00. T4 accepts 5,000.00. | Confirm the amount. If 1,000.00 is right, only T4 changes: 1,000.00 is accepted, 1,000.01 is refused. | Product, then QA |
| 4 | **"Balance too low" is unknown.** The export of RP-050 failed, so the screen may be fine or may lack the next attempt (REQ-RP-05). No test covers this requirement either. | Export RP-050 again and check that it names the date of the next attempt. Add a test. | Design, QA |

In 1 and 2, the "Serves" column of the screen list marks the requirement as covered, although the screen texts don't show it.

## Status by requirement

| Requirement | Screen | Test | Status |
| --- | --- | --- | --- |
| 01 Set up | RP-010 | T1 | Fits; test has gaps |
| 02 First payment date | Missing on RP-020 | T2 | **Open** |
| 03 Pause and continue | Missing on RP-040 | T3 | **Open** |
| 04 Push notification | None in this export; text is with the messaging team | T6 | No conflict; text not seen, test has a gap |
| 05 Balance too low | RP-050 not readable | None | **Open** |
| 06 Audit log | None needed; specified in interface document v3 | T7 | Fits, except for one question on pausing |
| 07 Limit | RP-010 | T4 has a different amount | **Open** |
| 08 Confirm stopping | RP-040, RP-041 | T5 | Fits |

## Can follow during development

- **T1** checks neither the saved day nor a weekly payment.
- **T6** checks that the push notification arrives, but not that it names recipient and amount.
- **Amount too high:** RP-010 has no error text, although the export is said to be complete. Suggestion: "Enter an amount up to 1,000.00."
- **"Edit" on RP-040:** the export doesn't show where it leads. Does it reopen RP-010 and RP-020?

## Questions for you

1. Is 1,000.00 the right limit?
2. When does the next attempt take place if the balance is too low? The requirement asks us to tell the person, but none of the files gives the rule.
3. Are pausing and continuing logged as `recurring_payment_changed`, or do they need their own events? The screen notes name only created, changed and stopped. I haven't seen the interface document itself.
4. What happens with a monthly payment on day 31 in a shorter month? And does "On day" become a weekday for weekly payments? The files don't say.

## If Monday stays fixed

- **Can start:** the set-up form (RP-010) once the limit is confirmed, Done (RP-030), Stop (RP-041) and the audit log for creating, changing and stopping.
- **Should wait:** the check screen (RP-020), pause and continue on RP-040, and everything about a balance that is too low.

I checked the text export and the test list, not the visual layouts.
