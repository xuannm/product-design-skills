# Recurring payment: do requirements, screens and tests fit together?

**Not yet.** Three things contradict each other or are missing: the first payment date, pause and continue, and the amount limit in the tests. A fourth, the "balance too low" screen, cannot be judged because its export failed. Setting up a payment (apart from the check screen), stopping it and the audit log can start on Monday.

## Fix or decide before the affected part is built

| # | Level | Where | Problem | Evidence | Proposed fix |
|---|---|---|---|---|---|
| 1 | Critical | RP-040 Detail, REQ-RP-03 | **Nobody can pause or continue a payment.** The screen is listed as serving this requirement, but has no control for it. | The only buttons are "Edit" and "Stop payment". T3 tests pausing and continuing, so it cannot be run. | Add "Pause payment", and design the paused state with "Continue payment" and the next payment date. Or move REQ-RP-03 and T3 to a later release. |
| 2 | Critical | RP-020 Check, REQ-RP-02 | **The date of the first payment is missing** before confirming. | The text says "every month, on day 1", which does not say which month. T2 expects the date and would fail. | Add a line, for example "First payment: 1 February". |
| 3 | Major | T4, REQ-RP-07 | **The test uses a different limit.** | Requirement and RP-010 say 1,000.00. T4 accepts 5,000.00 and refuses 5,000.01. | If 1,000.00 is confirmed, change T4: 1,000.00 is accepted, 1,000.01 is refused. |
| 4 | Not verifiable | RP-050 Balance too low, REQ-RP-05 | **The screen's content is unknown.** It may be finished; the file only says "export failed, no texts". | No text to compare with the requirement. | Export it again, then check that it gives the date of the next attempt. |
| 5 | Major | REQ-RP-05 | **No test covers a balance that is too low.** This holds whatever the new export shows. | None of T1 to T7 names REQ-RP-05. | Add a test: the balance is too low on the payment day, and the person is told the date of the next attempt. |

## Smaller gaps

- **T1 does not check the day.** Its expected result names recipient, amount and rhythm only. Add the day, and a weekly case.
- **T6 does not check the content of the push notification.** REQ-RP-04 requires recipient and amount. Add both to the expected result.
- **RP-010 has no message for an amount above the limit.** The export lists every text, and there is none for a refusal. Add one, unless the field prevents a higher entry.
- **"Edit" on RP-040 leads to no listed screen,** and no requirement says what can be edited. Confirm whether it reopens RP-010, and add a requirement.

## All eight requirements

| Requirement | Met by | Test | Result |
|---|---|---|---|
| 01 Set up | RP-010, RP-030 | T1 | Screens fit; test incomplete |
| 02 First payment date | RP-020 | T2 | **Date missing on screen** |
| 03 Pause and continue | RP-040 | T3 | **Missing on screen** |
| 04 Push two days before | Push notification, no screen needed | T6 | Text not in the files; test incomplete |
| 05 Balance too low | RP-050 | None | **Screen unverified, test missing** |
| 06 Audit log | Interface document v3, no screen needed | T7 | Fits, subject to question 4 |
| 07 Limit of 1,000.00 | RP-010 | T4 | **Test contradicts requirement and screen** |
| 08 Confirm stopping once | RP-040, RP-041 | T5 | Fits |

## Open questions

The files name no owners, except the messaging team for the push text. The others are my suggestions.

1. **Product:** Is 1,000.00 the valid limit? Requirement and screen agree, so I assume T4 is wrong.
2. **Product:** Is pause and continue part of this release? If so, are payments that fall within the pause skipped or made up later?
3. **Product and engineering:** When is the next attempt after a low balance, how many attempts are there, and how is the person told if the app is closed?
4. **Engineering:** Do pausing and continuing count as `recurring_payment_changed` in the audit log? Only created, changed and stopped are specified.
5. **Messaging team:** Can you send the push text? It must contain recipient and amount.
6. **Product:** What happens with day 29, 30 or 31 in shorter months, and with the push if the first payment is less than two days away?
7. **Compliance:** Does setting up or changing a recurring payment need extra authentication or mandatory information? The files mention neither.

## Order of work

1. Get answers to questions 1 and 2, and export RP-050 again.
2. Add the date to RP-020, and pause and continue to the design if they stay in this release.
3. Correct T4, add the test for REQ-RP-05, and complete T1 and T6.

Until then, hold back RP-020, pause and continue, and the low-balance case. RP-010 can start, but its limit stays open until question 1 is answered.

## How I checked

- **By script** (`trace_check.py`, on the IDs in your three files): every requirement has a linked screen or other target, and 7 of 8 have a test. The only gap it found is the missing test for REQ-RP-05. It checks links, not content.
- **By reading:** all other findings come from comparing the texts, using the traceability skill with the fintech pack.
- **Not checked:** layout and the UX and UI versions in Figma, the interface document v3, the push text, and changes since the export of 14 December.
