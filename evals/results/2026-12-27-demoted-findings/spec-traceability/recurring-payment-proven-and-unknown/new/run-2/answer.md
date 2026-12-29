# Recurring payment: do requirements, screens and tests fit together?

**Not yet.** Only stopping a payment (REQ-RP-08) fits across all three files. Four things need settling before the parts they affect are built:

1. **Pause and continue has no screen.** REQ-RP-03 and test T3 expect it, but RP-040 offers only "Edit" and "Stop payment".
2. **The check screen does not show the date of the first payment.** REQ-RP-02 and T2 ask for it. RP-020 says only "every month, on day 1".
3. **The limit differs.** The requirement and RP-010 say 1,000.00; test T4 says 5,000.00.
4. **"Balance too low" cannot be checked and has no test.** The export of RP-050 failed, and no test covers REQ-RP-05.

**On Monday you can start** with set-up (RP-010, RP-030) and stopping (RP-041), using the 1,000.00 limit once it is confirmed. Hold pause/continue and the balance-too-low case. RP-020 can start as soon as the date is added.

## Requirement by requirement

| Requirement | Screen or other target | Test | Result |
| --- | --- | --- | --- |
| REQ-RP-01 Set up | RP-010, RP-030 | T1, monthly only | Screens fit; test incomplete |
| REQ-RP-02 First payment date | RP-020, date missing | T2 | **Gap** |
| REQ-RP-03 Pause and continue | RP-040 is linked, but has no such function | T3 | **Missing** |
| REQ-RP-04 Push two days before | Push notification; no screen needed | T6, arrival only | Text to be supplied; test incomplete |
| REQ-RP-05 Balance too low | RP-050, unreadable | None | **To verify; test missing** |
| REQ-RP-06 Audit log | Log events; no screen needed | T7 | Pause and continue events not named |
| REQ-RP-07 Limit 1,000.00 | RP-010 | T4 says 5,000.00 | **Conflict** |
| REQ-RP-08 Confirm stop once | RP-040, RP-041 | T5 | OK |

## Findings

C = critical, M = major, m = minor. "Best practice" breaks no requirement. All suggested texts are drafts.

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | TRACE-01, TRACE-06 | C | RP-040 | Pause, continue and the paused state are missing | Its only buttons are "Edit" and "Stop payment"; the export lists every button | Add "Pause payment", and a paused state: "Paused. No payments are made until you continue." with "Continue payment" | Measured |
| 2 | TRACE-07 | M | RP-020 | The first payment date is missing, so T2 would fail | "Anna K. gets 450.00 every month, on day 1" | Add "First payment: 1 February", with the real date | Measured |
| 3 | Test conflict | M | T4 | The test would accept five times the permitted amount | REQ-RP-07 and RP-010: 1,000.00; T4: 5,000.00 | If 1,000.00 is confirmed: "1,000.00 is accepted, 1,000.01 is refused" | Measured |
| 4 | Test missing | M | REQ-RP-05 | No test covers a balance that is too low | T1 to T7 do not name it | Add T8: "If the balance is too low, the person is told the date of the next attempt" | Measured |
| 5 | TRACE-07 | To verify | RP-050 | Whether the next attempt is shown cannot be checked | "export failed, no texts" | Export again; look for the date of the next attempt | – |
| 6 | TRACE-01 | M | Audit log | No events are named for pausing and continuing, although every change must be logged | Listed events: _created, _changed, _stopped | Add _paused and _continued, or state that _changed covers both; include them in T7 | Measured |
| 7 | Test incomplete | M | T6 | A push without recipient or amount would pass | REQ-RP-04 asks for both; T6 checks only arrival | Add "with recipient and amount" to T6 | Measured |
| 8 | Test incomplete | m | T1 | Weekly payments are not tested, and the saved day is not named in the result | T1: "A monthly payment on day 1 is saved with recipient, amount and rhythm" | Add a weekly case; add the day to the expected result | Measured |
| 9 | TRACE-04 | m | RP-040, "Edit" | Editing has no requirement of its own, no stated destination and no test | The button exists; REQ-RP-06 only says changes are logged | Define what can be edited and whether RP-010 and RP-020 are reused; add a test | Measured |
| 10 | TRACE-06 | m | RP-010 | There is no message for an amount above the limit | T4 expects a refusal; the screen has only the hint "Amount, up to 1,000.00" | Add "Enter an amount up to 1,000.00." as the error | Measured |
| 11 | TRACE-06, fintech pack | C | Whole flow | A payment that fails for a reason other than low balance has no requirement, screen or test | Only the low balance is covered | Decide whether it is in scope; if so, add all three. The level comes from the fintech rules, not from your requirements | Inferred |
| 12 | – | Best practice | RP-010, RP-020, RP-040 | Amounts have no currency | "450.00", "1,000.00" | Show the currency; add it to REQ-RP-07 | Measured |

## Open questions

No owners are named in the files, so the roles below are suggestions.

| # | Question | Who | Holds up |
| --- | --- | --- | --- |
| 1 | Is pause and continue in this release? If not, REQ-RP-03 and T3 must move out too. | Product | RP-040, log, T3 |
| 2 | Is 1,000.00 the valid limit? Two of three files say so. | Product | RP-010, T4 |
| 3 | When is the next attempt after a low balance, how many are there, and what happens after the last? | Product, engineering | RP-050, T8 |
| 4 | Can you send RP-050 again? | Design | REQ-RP-05 |
| 5 | What is the push text, and does it contain recipient and amount? | Messaging team | REQ-RP-04 |
| 6 | What happens to the notice if push is switched off, or the first payment is less than two days away? | Product | REQ-RP-04 |
| 7 | How is the day chosen for weekly payments, and what happens on day 31 in shorter months? | Product, engineering | RP-010, T1 |
| 8 | Are failures other than a low balance in scope? | Product, engineering | Finding 11 |
| 9 | Requirements are at v0.9. Is this the version to build from? | Product | All |

## What was checked

- **By script** (`trace_check.py`): 8 requirements, 6 screens, 7 tests. It found one missing link: REQ-RP-05 has no test. It checks only that links exist, not that the content matches.
- **By reading:** all other findings, using the traceability skill with its fintech pack.
- **Not checked:** RP-050, the push text, the interface document v3 (I know it only through your screens file), layout and design changes. A specialist should confirm any required payment notices and the approval step for payments.

**Next step:** settle questions 1 to 3 before Monday. I can then draft the corrected tests and the missing texts for RP-020 and RP-040.
