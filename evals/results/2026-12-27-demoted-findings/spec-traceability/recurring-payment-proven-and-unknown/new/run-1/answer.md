# Recurring payment: do requirements, screens and tests fit together?

**Not yet.** Three things contradict each other, and a fourth cannot be checked:

1. **Pausing has no design.** REQ-RP-03 and test T3 require pause and continue. No screen offers either.
2. **The check screen lacks the first payment date.** REQ-RP-02 and T2 require it.
3. **The limit differs.** The requirement and the set-up screen say 1,000.00. Test T4 says 5,000.00.
4. **"Balance too low" is unknown.** The export of RP-050 failed, and REQ-RP-05 has no test.

**For Monday:** set-up (RP-010) and stopping (RP-041) can start, with the limit confirmed first. Hold pause and continue, the check screen and the low-balance case until the points below are settled.

## Coverage by requirement

| Requirement | Screen or other target | Test | Result |
|---|---|---|---|
| REQ-RP-01 Set up | RP-010, RP-030 | T1, monthly only | Fits; test incomplete (#5) |
| REQ-RP-02 First payment date | RP-020, date absent | T2 | **Gap** (#2) |
| REQ-RP-03 Pause and continue | RP-040 is assigned, but has no such button | T3 | **Gap** (#1) |
| REQ-RP-04 Push two days before | Push notification; no screen needed | T6, timing only | Text to verify; test incomplete (#6) |
| REQ-RP-05 Balance too low | RP-050, not readable | None | **To verify, and no test** (#4) |
| REQ-RP-06 Audit log | Log events in interface document v3; no screen needed | T7 | Pause and continue unclear (#7) |
| REQ-RP-07 Limit 1,000.00 | RP-010 | T4, uses 5,000.00 | **Contradiction** (#3) |
| REQ-RP-08 Confirm stopping | RP-040, RP-041 | T5 | Fits |

## Findings

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01 | Critical | RP-040 | Pause and continue are missing, and so is the paused state. T3 cannot pass. | The only buttons are "Edit" and "Stop payment"; the export lists every button | Add "Pause payment". When paused, replace the next payment date with "Paused. No payments are made until you continue." and offer "Continue payments" | Confirmed |
| 2 | TRACE-07 | Major | RP-020 | The first payment date is missing. "On day 1" does not say which month. T2 fails. | "Anna K. gets 450.00 every month, on day 1" | Add a line such as "First payment: 1 February" | Confirmed |
| 3 | Test mismatch | Major | T4 | The test would pass a build that allows five times the limit, and fail a correct one. | T4: 5,000.00 accepted. REQ-RP-07 and RP-010: 1,000.00 | If 1,000.00 is confirmed: 1,000.00 is accepted, 1,000.01 is refused | Confirmed |
| 4 | Missing test | Major | REQ-RP-05, RP-050 | No test covers the low-balance case. Whether the screen names the next attempt is unknown. | No row in tests.csv; "export failed, no texts" | Export RP-050 again. Add a test: with too low a balance, the person sees the date of the next attempt | Test gap confirmed; screen to verify |
| 5 | Incomplete test | Minor | T1 | Weekly payments are not tested, and the saved day is not checked. | T1 covers "a monthly payment on day 1" and checks recipient, amount and rhythm | Add a weekly case, and check the day in both | Confirmed |
| 6 | Incomplete test | Minor | T6 | A notification without recipient or amount would pass. | REQ-RP-04 asks for both; T6 checks only arrival | Add recipient and amount to the expected result | Confirmed |
| 7 | TRACE-01 | Major | Audit log | No event is named for pause or continue, though every change must be logged. | Events listed: _created, _changed, _stopped | Add _paused and _continued, or state in the interface document that _changed covers them. Name both actions in T7 | To verify in the interface document |
| 8 | TRACE-04 | Minor | RP-040, "Edit" | It is not stated what can be edited or which screen opens. No test names editing. | No requirement describes editing; only the log event _changed implies it | Write a requirement and a test, or remove the button from this release | Confirmed |
| 9 | TRACE-06 | Minor | RP-010 | There is no text for an amount above the limit, though T4 expects a refusal. | The export lists only the label "Amount, up to 1,000.00" | Add an error, for example "Enter an amount up to 1,000.00" | Confirmed |

## Open: decisions and missing material

The files name no owners, except the messaging team for the push text. Please assign the rest.

**Before the affected part is built**

| Question | Suggested owner | Holds up |
|---|---|---|
| Is 1,000.00 the valid limit? Two of the three files say so. | Product | Limit check, T4 |
| Is pause and continue in this release? If yes, it needs a design. If no, REQ-RP-03 and T3 must go. | Product, design | RP-040, log |
| When is the next attempt after a low balance, and how many attempts are there? REQ-RP-05 gives no rule. | Product, payments | RP-050 and its test |
| Can you send the RP-050 texts? | Design | Low-balance case |

**Can follow during development**

- **Push text:** does the messaging team's text contain recipient and amount?
- **Short notice:** what happens to the push if the first payment, or the first one after a pause, is less than two days away?
- **Missing days:** when is a monthly payment on day 31 made in a shorter month? This also affects the date on RP-020.
- **Other failures:** what does the person see if "Confirm" gets no answer, or a payment fails for a reason other than the balance? No requirement or screen covers this. Settle it before the confirm step is finished, because the person may not know whether the payment was set up.

## How I checked

- **By script:** `trace_check.py` compared the IDs of 8 requirements, 6 screens and 7 tests. It found one gap: REQ-RP-05 has no test. It proves only that links exist.
- **By reading:** all other findings come from comparing the contents. I applied the fintech additions to the traceability check.
- **Not checked:** the visual design, RP-050, the push text, interface document v3 and any legal requirements for recurring payments. Compliance should confirm the last.
