**Requirements, screens and tests do not fit together yet.** Four points need fixing before the affected parts are built: pausing has no controls, the check screen lacks the first payment date, the amount limit differs between requirement and test, and the balance-too-low case has no test. The screen for that last case can't be judged either, because its export failed.

The set-up form, stopping and the change log for create, change and stop can start on Monday. Hold the pause function, the check screen, the amount check and the balance-too-low case until the points below are settled.

## Fix before building

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01, TRACE-06 | Critical | RP-040 Detail | Nobody can pause or continue a payment. | REQ-RP-03 requires both. The only buttons are "Edit" and "Stop payment", and no screen shows a paused payment. T3 can't be carried out on these screens. | Add "Pause payment", a paused state and "Continue payment". | Confirmed; the screen texts are stated to be complete |
| 2 | TRACE-01 | Critical | RP-020 Check | The date of the first payment is missing. | REQ-RP-02 requires it before confirming. The screen says only "every month, on day 1". T2 would fail. | Add a line such as "First payment: 1 February". | Confirmed |
| 3 | TRACE-08 | Major | T4, against REQ-RP-07 and RP-010 | The limit is contradictory. | The requirement and the screen say 1,000.00. T4 accepts 5,000.00. | If 1,000.00 is right, change T4: 1,000.00 is accepted, 1,000.01 is refused. | Conflict confirmed; which value is right is for you to confirm |
| 4 | Test gap | Major | REQ-RP-05 | No test covers a balance that is too low. | None of T1 to T7 names REQ-RP-05. | Add a test: the balance is too low, and the person is told when the next attempt takes place. | Confirmed |

## Decisions and material still needed

No owners are named in the files, so please assign them.

**Needed for the parts on hold**
1. **Which limit applies, 1,000.00 or 5,000.00?** I would keep 1,000.00, since two of the three sources agree.
2. **Can you export RP-050 again?** Until then it is unknown whether the screen meets REQ-RP-05. This is not evidence that the design is missing.
3. **When is the next attempt after a failed payment, and how many attempts are there?** The requirement promises a date but gives no rule for it.
4. **How are pausing and continuing logged?** REQ-RP-06 covers every change, but the listed events are only created, changed and stopped. Either add two events or confirm that "changed" covers both.
5. **What does the person see when the amount is too high?** T4 expects a refusal, but the export has no message for it.

**Can be settled during development**

6. **What can "Edit" change, and where does it lead?** The button is on RP-040, but no requirement, screen or test describes editing.
7. **What does the push notification say?** The messaging team has the text. Check that it names recipient and amount, as REQ-RP-04 requires.

## Coverage

| Requirement | Met by | Test | Result |
|---|---|---|---|
| REQ-RP-01 Set up | RP-010, RP-030 | T1 | Fits; the test needs extending |
| REQ-RP-02 First payment date | RP-020 | T2 | **Date missing on the screen** |
| REQ-RP-03 Pause and continue | RP-040 | T3 | **Controls missing** |
| REQ-RP-04 Notification | Push notification, no screen needed | T6 | Text not seen; the test needs extending |
| REQ-RP-05 Balance too low | RP-050 | None | **Screen can't be judged, test missing** |
| REQ-RP-06 Change log | Audit log, no screen needed | T7 | Create, change and stop specified; pause and continue open |
| REQ-RP-07 Limit | RP-010 | T4 | **Test contradicts requirement and screen** |
| REQ-RP-08 Stop | RP-040, RP-041 | T5 | Fits |

Two tests cover less than their requirement (both minor):
- **T1** checks only a monthly payment, and does not check that the day is saved. Add a weekly case and the day.
- **T6** checks only that the notification arrives. Add recipient and amount.

## What this check covers

- **Checked by machine:** `trace_check.py` compared the IDs from your three files. Every requirement has a linked screen or other target, and 7 of 8 have a test. The one gap is the test for REQ-RP-05. The script proves only that links exist; the content gaps above come from my reading.
- **Not checked:** the drawn layouts, UX against UI versions, design changes, the interface document v3 and the push text. None of these were in the files.
- **Assumption:** I treated all eight requirements as mandatory, since the file sets no priorities.
- **Fintech pack applied:** it also asks for states such as pending, failed for other reasons, and returned. The files don't mention them, so ask engineering which can occur here.

Once you have the new RP-050 export and the decision on the limit, send them to me and I'll check those parts again.
