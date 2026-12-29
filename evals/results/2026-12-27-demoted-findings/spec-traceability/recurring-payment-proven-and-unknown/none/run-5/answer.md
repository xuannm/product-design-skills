**They don't fully fit together yet.** Three points contradict each other or are missing, and one screen can't be checked. Development can still start on Monday with set-up and stopping. Hold back pause and "Balance too low" until the points below are settled.

## Settle before Monday

1. **Pause and continue are missing from the screens (REQ-RP-03).** RP-040 is listed as serving this requirement, but it only offers "Edit" and "Stop payment". There is also no display for a paused payment, and the audit log has no named event for pausing or continuing. T3 therefore can't be run through these screens.
   - *To do:* Design adds "Pause payment", "Continue payment" and a paused state to RP-040. If pause is to come later, product takes REQ-RP-03 and T3 out of this release.

2. **The date of the first payment is missing on the check screen (REQ-RP-02).** RP-020 says "every month, on day 1", which doesn't tell the person which month it starts. T2 will fail on the current screen.
   - *To do:* Design adds a line above "Confirm", for example "First payment: 1 February".

3. **The limit differs between requirement and test (REQ-RP-07).** The requirement and RP-010 say 1,000.00. T4 accepts 5,000.00.
   - *To do:* Product confirms the limit. If it is 1,000.00, T4 becomes "1,000.00 is accepted, 1,000.01 is refused". If it is 5,000.00, the requirement and RP-010 change.

4. **"Balance too low" can't be assessed (REQ-RP-05).** The export of RP-050 failed, so the screen may be fine; I just can't see it. Separately, this requirement has no test, and the requirements don't say when the next attempt takes place.
   - *To do:* Design exports RP-050 again, product sets the rule for the next attempt, and QA adds a test.

## Can be settled during development

- **Amount over the limit:** RP-010 has no error text, although T4 expects a refusal. Suggestion, if 1,000.00 stands: "Enter an amount up to 1,000.00."
- **Push notification (REQ-RP-04):** the text comes from the messaging team and I haven't seen it. T6 only checks that the notification arrives. It should also check recipient and amount.
- **Weekly payments (REQ-RP-01):** T1 only covers monthly, and doesn't check that the day is saved. A weekly test is needed.
- **Choosing the day:** nothing says what "On day" offers for weekly payments, or what happens on day 31 in shorter months. Product needs to decide this before the day field is built.
- **"Edit" on RP-040:** the export doesn't show where it leads. Does it reopen RP-010 with the values filled in?

## All requirements at a glance

| Requirement | Screen | Test | Status |
| --- | --- | --- | --- |
| 01 Set up | RP-010 fits | T1, monthly only | Small gaps |
| 02 First payment date | Missing on RP-020 | T2 fits the requirement | **Open** |
| 03 Pause and continue | Missing on RP-040 | T3 fits the requirement | **Open** |
| 04 Push notification | Text is with the messaging team | T6, content not checked | Not fully checkable |
| 05 Balance too low | RP-050 not readable | None | **Open** |
| 06 Audit log | No screen needed; events for created, changed and stopped | T7 fits | Pause and continue events unclear |
| 07 Limit | RP-010 fits | T4 contradicts | **Open** |
| 08 Confirm stopping | RP-040 and RP-041 fit | T5 fits | Fits |

## What can start on Monday

- **Ready:** the stop flow (RP-041) and the "Done" screen (RP-030).
- **Ready with a small reservation:** RP-010, with the limit as a changeable value and the day field left until its rules are clear. RP-020 can start once the date line is added.
- **Wait:** the pause part of RP-040, and RP-050. Tell development now if pause stays in, because it adds a payment status and probably audit events.

I checked the three files only. The audit log details are in interface document v3, which I haven't seen.

**Two questions for you or product:**
1. Is pause part of this release?
2. Is the limit 1,000.00 or 5,000.00?

If you send me the new export of RP-050, I'll check it against REQ-RP-05.
