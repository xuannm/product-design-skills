# Recurring payment: do requirements, screens and tests fit together?

**Not yet.** Three contradictions need fixing before the affected parts are built: the first payment date is missing, pause is missing, and the limit test uses the wrong amount. A fourth part, "Balance too low", can't be judged because its export failed.

Set-up fields, stopping and the reminder can start on Monday. The audit log can too, once question 3 is answered.

## Fix before building these parts

| # | Where | What does not fit | Proposed fix |
| --- | --- | --- | --- |
| 1 | REQ-RP-02, RP-020, T2 | The person must see the date of the first payment before confirming. RP-020 only says "every month, on day 1", so T2 would fail. | Add a line to RP-020, for example "First payment: 1 February". |
| 2 | REQ-RP-03, RP-040, T3 | Pausing and continuing are required and tested. RP-040 has only "Edit" and "Stop payment", and no screen shows a paused payment. | Add "Pause payment" to RP-040. Draw the paused state with a "Paused" status and a "Resume payment" button. |
| 3 | REQ-RP-07, RP-010, T4 | The requirement and the screen say at most 1,000.00. T4 accepts 5,000.00. | Change T4 to "1,000.00 is accepted, 1,000.01 is refused", unless the limit was raised (question 1). |

## Not checkable yet: balance too low

- **Screen:** RP-050 exists, but its export has no texts. I can't say whether it names the next attempt, as REQ-RP-05 requires. Please export it again.
- **Test:** REQ-RP-05 is the only requirement without a test. Proposal: "If the balance is too low, no payment is made and the person sees the date of the next attempt."

## Smaller gaps

- **Amount over the limit (RP-010):** T4 expects a refusal, but no error text is listed. Proposal: "Enter an amount up to 1,000.00."
- **T1:** it covers only the monthly rhythm, and its expected result does not list the day as saved. Add the day and a weekly case.
- **T6:** it checks that the notification arrives, but not that it names recipient and amount, as REQ-RP-04 requires.

## Coverage

All 8 requirements have a named screen or other target, and 7 have a test. The links alone look almost complete; the contradictions show up only in the content.

| Requirement | Met by | Test | Result |
| --- | --- | --- | --- |
| 01 Set up | RP-010, RP-030 | T1 | Fits; test incomplete |
| 02 First payment date | RP-020 | T2 | **Date missing on screen** |
| 03 Pause and continue | RP-040 | T3 | **Missing on screen** |
| 04 Reminder | Push notification, no screen needed | T6 | Test incomplete; text not in the files |
| 05 Balance too low | RP-050 | None | **Not checkable; test missing** |
| 06 Audit log | Interface document v3, no screen needed | T7 | Fits for create, change and stop; pause open |
| 07 Limit | RP-010 | T4 | **Test contradicts requirement and screen** |
| 08 Stop | RP-040, RP-041 | T5 | Fits |

## Questions to settle

**Before the affected part is built**
1. **Product owner:** is 1,000.00 still the limit? I assume so, because requirement and screen agree.
2. **Product owner:** when is the next attempt after a low balance, how many attempts are there, and how is the person told if the app is closed?
3. **Backend:** are pause and continue logged as `recurring_payment_changed`, or do they need their own events? Only created, changed and stopped are specified.
4. **Design:** where does "Edit" on RP-040 lead? If it reuses RP-010 and RP-020, note that; otherwise a screen is missing.

**During development**

5. **Messaging team:** what is the final notification text, and does it contain recipient and amount?
6. **Product owner:** what happens with day 29, 30 or 31 in shorter months, and with the reminder if the first payment is less than two days away?
7. **Product owner:** what does the person see if a payment fails for another reason, or is returned? The requirements cover only a low balance.

## What I checked

I compared the three files, using the fintech additions for payments. I did not see the screen images, the interface document v3 or the notification text. Legal or compliance should confirm which notices and consents your market requires for recurring payments; the files name none.

**Next step:** fix 1 to 3, export RP-050 again and send me the new files. I can then recheck those parts.
