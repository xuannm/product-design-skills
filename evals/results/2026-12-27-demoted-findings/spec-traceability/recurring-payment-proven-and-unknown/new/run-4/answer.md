# Recurring payment: do requirements, screens and tests fit?

**Not yet.** Four things need fixing or an answer before the parts they affect are built:

1. **Pause and continue have no button on any screen** (REQ-RP-03).
2. **The check screen does not show the date of the first payment** (REQ-RP-02).
3. **The limit test uses 5,000.00; the requirement and the screen say 1,000.00** (REQ-RP-07).
4. **"Balance too low" has no test, and its screen did not export**, so nobody can check it yet (REQ-RP-05).

**My proposal for Monday:** start with set-up (RP-010, limit 1,000.00) and stopping (RP-041). Hold pause/continue and "balance too low" until they are settled. The check screen can start once the date line is added. The decision is yours.

## Requirement by requirement

| Requirement | Screen or other target | Test | Result |
| --- | --- | --- | --- |
| 01 Set up | RP-010, RP-030 | T1, monthly only | Screen fits, test incomplete |
| 02 First payment date | RP-020, date missing | T2 is right and would fail | **Gap** |
| 03 Pause and continue | RP-040 is listed, but has no such button | T3 cannot be carried out on these screens | **Gap** |
| 04 Push, two days before | Push notification, no screen needed | T6 checks the arrival, not the content | Text not in the files |
| 05 Balance too low | RP-050, export failed | None | **Cannot be checked, no test** |
| 06 Audit log | Interface document v3, no screen needed | T7 | Fits for create, change and stop; pause is open |
| 07 Limit 1,000.00 | RP-010 | T4 uses 5,000.00 | **Conflict** |
| 08 Stop asks once | RP-040, RP-041 | T5 | Fits |

## Findings

Read directly from your files, except where a row says "to verify". The fixes are proposals.

| # | Level | Where | Problem | Proposed fix |
| --- | --- | --- | --- | --- |
| 1 | Critical | RP-040, REQ-RP-03 | The only buttons are "Edit" and "Stop payment". Pause, continue and the paused state are missing, although the screen is listed as serving this requirement. | Add "Pause payment". When paused, show "Paused. No payments are made until you continue." and "Continue payment". |
| 2 | Major | RP-020, REQ-RP-02 | The screen says "every month, on day 1" but gives no first date. The date appears only later, on RP-040, after the person has confirmed. | Add a line such as "First payment: 1 February". |
| 3 | Major | T4, REQ-RP-07 | A build that follows the requirement refuses 5,000.00, so T4 fails. A build that passes T4 breaks the limit. | If 1,000.00 is right: "1,000.00 is accepted, 1,000.01 is refused." |
| 4 | Major | REQ-RP-05 | No test covers it. | Add T8: "The balance is too low on the payment day. The person is told the date of the next attempt, and the attempt takes place on that date." |
| 5 | To verify | RP-050 | The export failed. The screen may be fine; its content is unknown. | Export it again and check that it names the next attempt. |
| 6 | Minor | T1, REQ-RP-01 | Weekly is never tested, and the expected result does not mention that the day is saved. | Add the day to T1, and add a weekly test. |
| 7 | Minor | T6, REQ-RP-04 | The test passes even if recipient or amount is missing from the notification. | Add "with recipient and amount". |
| 8 | Minor | RP-010, REQ-RP-07 | An amount above the limit must be refused, but the screen has no text for that. | Add an error text, such as "Enter an amount up to 1,000.00." |
| 9 | Minor | RP-040, "Edit" | No requirement says what can be edited, and no screen shows where the button leads. | Add a requirement. State whether RP-010 and RP-020 are reused. |
| 10 | Best practice | RP-020 | "Confirm" is the only button, so the screen offers no visible way to correct a mistake. | Add "Back" or "Edit", unless the app's header already provides it. |

## Open questions

**Before the affected part is built**

| Question | Who can probably answer |
| --- | --- |
| Is 1,000.00 the valid limit? Two of the three files say so, but T4 may reflect a newer decision. | Product owner |
| When is the next attempt after a low balance, how many attempts are there, and what happens after the last one? The requirements do not say. | Product owner, payments team |
| Are pause and continue logged as `recurring_payment_changed`, or do they need their own events? Only created, changed and stopped are listed. | Owner of interface document v3 |
| What happens in a monthly payment set to day 29, 30 or 31 when the month is shorter? | Product owner |
| For a weekly payment, does "On day" offer weekdays? | You |

**Can be settled during development**

| Question | Who can probably answer |
| --- | --- |
| What does the push text say, and does it contain recipient and amount? | Messaging team |
| What happens to the notification if the first payment is less than two days away? | Product owner |
| What does the person see if a payment fails for another reason, such as a closed recipient account? No requirement covers this. | Product owner, payments team |
| How does the person get back to RP-040 later? RP-030 offers only "Close", and the export has no list of payments. | You |
| Which currency applies? No amount shows one. | Product owner |

## How I checked

- **By script:** `trace_check.py` compared the IDs and found one gap, the missing test for REQ-RP-05. It only proves that links exist, so the other findings come from reading the contents.
- **Standard used:** the traceability check with its additions for financial products.
- **Not checked:** the content of RP-050, the push text, interface document v3, layout and accessibility. I had only texts, no images. Whether the set-up needs a legal notice or consent text is a question for your legal team.

If you send me the new RP-050 export and the answer on the limit, I can recheck those two points and write out the corrected `tests.csv`.
