**They don't fit together yet.** Of the eight requirements, one (stopping) matches across all three files. Three have a clear conflict or gap: first payment date, pause, and amount limit. One, low balance, can't be checked because its screen export failed. The other three match in part.

Development can still start on Monday with the parts listed at the end, but pause and low balance should wait.

## Settle before Monday

1. **Pause and continue are not designed (REQ-RP-03).** RP-040 claims to cover this, but its only buttons are "Edit" and "Stop payment". There is no paused state and no way to continue, so T3 can't be carried out.
   - **Decide:** is pause in the first release? If yes, RP-040 needs a "Pause" button, a paused state and a "Resume" button. If no, take REQ-RP-03 and T3 out of scope.

2. **The amount limit differs (REQ-RP-07).** The requirement and RP-010 say 1,000.00. T4 accepts 5,000.00.
   - **Decide:** which limit is right? Two of the three sources say 1,000.00, so the test is probably wrong, but have the owner of the limit confirm it. T4 would then read: "1,000.00 is accepted, 1,000.01 is refused."

3. **The first payment date is missing (REQ-RP-02).** RP-020 shows "every month, on day 1" but no date, so T2 would fail.
   - **Fix:** add a line to RP-020, for example "First payment: 1 February". The rule for calculating that date also needs writing down, for example when someone sets up a payment for day 1 on day 1.

4. **The low balance screen is unknown (REQ-RP-05).** The export of RP-050 failed, so the screen may be fine. There is also no test for this requirement.
   - **Fix:** export RP-050 again and check that it says when the next attempt takes place. Add a test for it. The files also don't say when that attempt happens or how many there are.

## Clarify during the first days

- **Weekly payments (REQ-RP-01):** "On day" works for a day of the month, but a weekly payment needs a weekday. T1 only tests monthly, and its expected result leaves out the day.
- **Days 29 to 31:** nothing says what happens in shorter months.
- **Amount above the limit:** no refusal message appears on RP-010, although the export says its texts are complete.
- **Edit:** the button on RP-040 has no described destination. Does it reopen RP-010, and is the change confirmed on RP-020? No requirement says what can be edited.
- **Push notification (REQ-RP-04):** the text comes from the messaging team, so its absence here is not a gap. Ask them to confirm it includes recipient and amount, because T6 only checks that a message arrives. Also decide what happens if the first payment is less than two days away.
- **Audit log (REQ-RP-06):** created, changed and stopped are specified in the interface document, which I haven't seen. If pause stays, check whether pausing and continuing count as "changed" or need their own events.

## Overview

| Requirement | Screen | Test | Status |
| --- | --- | --- | --- |
| 01 Set up | RP-010, RP-030 | T1, monthly only | Partial: weekly unclear |
| 02 First date | RP-020, date missing | T2 | **Gap** |
| 03 Pause | RP-040, no controls | T3 | **Gap** |
| 04 Push | Messaging team | T6, content not checked | Partial: text not seen |
| 05 Low balance | RP-050, export failed | None | **Can't be checked** |
| 06 Audit log | No screen needed | T7 | Partial: pause events open |
| 07 Limit | RP-010: 1,000.00 | T4: 5,000.00 | **Conflict** |
| 08 Stop | RP-040, RP-041 | T5 | Fits |

## What can start on Monday

- **Ready:** the stop flow (RP-041) and the done screen (RP-030).
- **Ready with care:** monthly set-up (RP-010), with the limit as a configurable value, and the check screen (RP-020), once the date line is added.
- **Wait:** pause, low balance, weekly set-up and edit.

**Two questions for you:** is pause in the first release, and who can confirm the 1,000.00 limit? If you send me the new RP-050 export, I can check it against REQ-RP-05.
