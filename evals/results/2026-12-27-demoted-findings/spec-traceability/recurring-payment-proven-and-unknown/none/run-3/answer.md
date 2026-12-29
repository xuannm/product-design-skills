**They do not fit together yet.** Two requirements are missing from the screens, one test contradicts the amount limit, and one screen can't be checked because its export failed. Stopping a payment is consistent and can start on Monday. So can set-up, once the limit is confirmed.

I compared the texts in the three files. I have not seen the screens themselves, the interface document v3 or the push text.

## Fix or decide before Monday

1. **Pause and continue are not designed (REQ-RP-03).** RP-040 is listed as serving this, but its only buttons are "Edit" and "Stop payment". There is also no paused state. T3 tests the function, so it would fail.
   - *Suggestion:* add a "Pause payment" button to RP-040. In the paused state, show "Paused. No payments are being made." and a "Continue payment" button, then the next date after continuing.
   - If pause is not part of the first release, take out both the requirement and T3.

2. **The date of the first payment is missing (REQ-RP-02).** RP-020 says "every month, on day 1", which doesn't tell the person which month it starts. T2 would fail.
   - *Suggestion:* add a line such as "First payment: 1 February".

3. **The amount limit is contradictory (REQ-RP-07).** The requirement and RP-010 say 1,000.00. T4 accepts 5,000.00 and refuses 5,000.01.
   - T4 looks like the wrong one, but please have the limit confirmed. If it is 1,000.00, T4 should accept 1,000.00 and refuse 1,000.01.

4. **"Balance too low" can't be assessed, and has no test (REQ-RP-05).** The export of RP-050 failed, so the screen may be fine. Please export it again and check that it says when the next attempt takes place.
   - None of the three files says when that attempt happens. Development needs that rule, and so does the missing test.

## All requirements

| Requirement | Screen | Test | Result |
| --- | --- | --- | --- |
| 01 Set up | RP-010, RP-030 | T1, partial | Fits; test has gaps |
| 02 First payment date | RP-020, date missing | T2 | **Gap in screen** |
| 03 Pause and continue | RP-040, function missing | T3 | **Gap in screen** |
| 04 Push two days before | Not in this export; text comes from messaging team | T6, partial | Text outstanding |
| 05 Balance too low | RP-050, not readable | None | **Unknown, test missing** |
| 06 Audit log | No screen needed; interface document v3 | T7 | Pause and continue unclear |
| 07 Limit 1,000.00 | RP-010 | T4 says 5,000.00 | **Contradiction** |
| 08 Confirm stop once | RP-040, RP-041 | T5 | Fits |

## Smaller open points

**Tests to extend**
- **T1:** it doesn't check that the day is saved, and there is no weekly case.
- **T6:** it checks that the push arrives, but not that it contains recipient and amount.

**Questions to settle**
- **Audit log:** are pausing and continuing recorded as `_changed`, or do they need their own events? Only created, changed and stopped are named.
- **Edit:** where does the button on RP-040 lead? No edit screen is listed, and no requirement says what can be changed.
- **Amount over the limit:** what does the person see? The export contains no error text.
- **Day:** what happens on day 31 in shorter months? And does "On day" become a weekday for weekly payments?
- **Push:** what happens if the first payment is less than two days away?
- **Push text:** when will the messaging team deliver it?

## What can start on Monday

- **Ready:** the stop flow (RP-041, and "Stop payment" on RP-040).
- **Ready once the limit is confirmed:** set-up (RP-010, RP-030). The day rules and the error text can follow during the build.
- **Ready once the date line is added:** the check screen (RP-020).
- **Hold:** pause and continue, balance too low, and "Edit".

**Two answers would help most: is pause in the first release, and is 1,000.00 the correct limit?** With those, I can write the missing screen texts and the corrected tests.
