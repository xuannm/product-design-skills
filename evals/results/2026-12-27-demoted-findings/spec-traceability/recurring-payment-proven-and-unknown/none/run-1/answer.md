**They don't fit together yet.** Three of the eight requirements have a conflict or a gap: the first payment date (02), pausing (03) and the limit (07). A fourth, balance too low (05), can't be checked because its export failed. Setup, stop and the audit log can start on Monday. Hold pause and balance too low until the points below are settled.

## Settle before Monday

1. **Pausing has no screen (REQ-RP-03).** RP-040 is listed as serving it, but its only buttons are "Edit" and "Stop payment". T3 tests pause and continue, which nobody can reach.
   - *Proposal:* add "Pause payment" to RP-040, plus a paused state with "Paused. No payments will be made until you continue." and the button "Continue payment".

2. **The first payment date is missing (REQ-RP-02).** RP-020 says "every month, on day 1", which doesn't tell the person which month it starts. T2 would fail on this screen as drawn.
   - *Proposal:* add "First payment: 1 February", with the real date filled in.

3. **The limit is contradictory (REQ-RP-07).** The requirement and RP-010 say 1,000.00, but T4 accepts 5,000.00.
   - *Proposal:* if 1,000.00 is right, change T4 to "1,000.00 is accepted, 1,000.01 is refused". The two matching sources suggest the test is wrong, but the owner of the limit should confirm.

4. **Balance too low is unknown and untested (REQ-RP-05).** The RP-050 export failed, so the screen may be fine or may not. No test covers this requirement either.
   - *Next step:* export RP-050 again and check that it says when the next attempt takes place. Then add a test for that.

## All requirements

| Requirement | Screens | Tests | Result |
| --- | --- | --- | --- |
| 01 Set up | RP-010 has all four fields | T1: monthly only, and saving the day isn't checked | Fits; extend test |
| 02 First payment date | Missing on RP-020 | T2 | **Gap in screen** |
| 03 Pause and continue | Missing on RP-040 | T3 | **Gap in screen** |
| 04 Push two days before | Not in this export; messaging team writes the text | T6 checks timing, not recipient and amount | Text open; extend test |
| 05 Balance too low | RP-050 not readable | None | **Unknown, and no test** |
| 06 Audit log | No screen needed; interface document v3 | T7 | Fits, except pause (see below) |
| 07 Limit | RP-010: 1,000.00 | T4: 5,000.00 | **Contradiction** |
| 08 Confirm stop | RP-040, RP-041 | T5 | Fits |

## Can be settled during development

- **Tests:** add a weekly payment and the saved day to T1, and recipient and amount to T6.
- **Amount over the limit:** RP-010 has no error text. Proposal: "Enter an amount up to 1,000.00."
- **Push text:** ask the messaging team for it and check that it names recipient and amount.

## Questions for you

1. Is 1,000.00 the right limit?
2. Is pausing part of the first release? If not, REQ-RP-03 and T3 should move out with it.
3. Are pause and continue logged as `recurring_payment_changed`, or do they need their own events? Your notes list only created, changed and stopped. I haven't seen the interface document itself.
4. Where does "Edit" on RP-040 lead: back to RP-010, or to a screen that isn't in the export?
5. What does "On day" offer for a weekly payment, and what happens to a monthly payment on day 31 in a shorter month?
6. What happens to the push notification if the first payment is less than two days away?

I compared only the three files, with the screens as texts from the 14 December export. If the design has changed since then, points 1 and 2 may already be solved.
