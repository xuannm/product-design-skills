**Not ready to start as a whole on Monday.** Three points block the parts they touch: the amount limit is contradictory, pausing has no design, and the check screen lacks the date of the first payment. A fourth, the "Balance too low" screen, cannot be judged because its export failed. The rest can start.

On paper the links look almost complete: 7 of 8 requirements have both a target and a test. Reading the contents, only stopping (REQ-RP-08) fits throughout.

## Settle before Monday

1. **Which limit applies, 1,000.00 or 5,000.00?** REQ-RP-07 and screen RP-010 say 1,000.00. Test T4 accepts 5,000.00. I would correct T4 to "1,000.00 is accepted, 1,000.01 is refused", unless the limit was raised on purpose. *Product owner*
2. **How does a person pause and continue?** RP-040 is listed as serving REQ-RP-03 but only has "Edit" and "Stop payment". Either design it or move REQ-RP-03 and T3 out of this release. *Product owner, then design*
3. **Add the first payment date to RP-020.** For example: "First payment: [date]". Without it, REQ-RP-02 is not met and T2 fails. *Design*
4. **Export RP-050 again.** Then check that it says when the next attempt takes place. The retry rule itself (when, how often, what happens after the last attempt) is in none of the files. *Design; product owner for the rule*

## Requirement by requirement

| Requirement | Screen or other target | Test | Result |
| --- | --- | --- | --- |
| 01 Set up | RP-010, RP-030 | T1, monthly only | Partly: weekly is untested |
| 02 First payment date | RP-020, date missing | T2 | **Does not fit** |
| 03 Pause and continue | RP-040, no such control | T3 | **Does not fit** |
| 04 Push notification | Message, no screen needed; text not supplied | T6, arrival only | Partly: content is untested |
| 05 Balance too low | RP-050, unreadable | None | **Cannot be judged, and no test** |
| 06 Audit log | Log, no screen needed; created, changed, stopped | T7 | Partly: pause and continue not named |
| 07 Limit | RP-010, 1,000.00 | T4, 5,000.00 | **Contradiction** |
| 08 Stop | RP-040, RP-041 | T5 | Fits |

## All findings

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | TRACE-01 | Critical | RP-040 | Pause and continue have no control, and no paused state is drawn | REQ-RP-03; the complete button list of RP-040 | Add "Pause payment", a paused state and "Continue payment" | Confirmed |
| 2 | TRACE-08 | Critical | T4 | The test contradicts the requirement and the screen; a build that passes it lets through five times the limit | REQ-RP-07, RP-010, T4 | Decide the limit, then align all three | Confirmed |
| 3 | TRACE-07 | Major | RP-020 | The first payment date is missing; "on day 1" does not say which month | REQ-RP-02; complete texts of RP-020 | Add "First payment: [date]" | Confirmed |
| 4 | No code | Major | REQ-RP-05 | No test covers the requirement | tests.csv | Add: "Balance too low: the person is told the date of the next attempt" | Confirmed |
| 5 | TRACE-07 | To verify | RP-050 | It is unknown whether the next attempt is shown | "export failed, no texts" | Export again | To verify |
| 6 | TRACE-06 | Major | RP-010 | There is no error text for an amount above the limit, although T4 expects a refusal | Complete texts of RP-010 | "Enter an amount up to 1,000.00", once the limit is settled | Confirmed |
| 7 | TRACE-04 | Minor | RP-040 | "Edit" has no requirement, no described destination and no test of its own | requirements.md, screens.md, tests.csv | State what can be edited and from which payment it applies; add a test | Confirmed |
| 8 | No code | Minor | T1 | Weekly payments are not tested, and the expected result leaves out the saved day | REQ-RP-01, T1 | Add a weekly case and include the day | Confirmed |
| 9 | No code | Minor | T6 | The test checks arrival, not recipient and amount | REQ-RP-04, T6 | Add both to the expected result | Confirmed |
| 10 | Best practice | Best practice | RP-020 | No button leads back to correct an entry | "Confirm" is the only button listed | Add "Back" or "Edit", unless the app's navigation provides it | Confirmed |

## Other open questions

| Question | Who |
| --- | --- |
| Are pausing and continuing logged as `recurring_payment_changed`, or do they need their own events? REQ-RP-06 asks for every change. | Development |
| What is the final push text, and does it name recipient and amount? | Messaging team |
| What happens on day 29, 30 or 31 in shorter months, and on bank holidays? | Product owner |
| What does "On day" offer for a weekly payment: a weekday? | Design |
| If the first payment is less than two days away, is a notification sent? | Product owner |
| What does the person see if a payment fails for another reason, such as a closed account? | Product owner |
| Requirements are at v0.9: who approves the final version? | Product owner |

The owners are my suggestions; the files name only the messaging team.

## What can start on Monday

- **Can start:** the stop flow, the three specified log events, and the basic setup screen with the limit as a configurable value.
- **Should wait:** pausing, the final check screen, the "Balance too low" handling, and "Edit".

## What this check covers

- **Checked by script:** `trace_check.py` on 8 requirements, 6 screens and 7 tests found one gap: REQ-RP-05 has no test. It only proves that links exist. Design changes were not checked, as there is no change list.
- **Judged by reading:** everything else, using the traceability skill with its fintech additions.
- **Not checked:** the layouts (I had texts only), the interface document v3 and the push text. Compliance still needs to confirm whether required notices or an extra authentication step are missing; the files mention neither.

Once you have decided the limit and whether pausing stays in, I can write the corrected tests and the missing screen texts.
