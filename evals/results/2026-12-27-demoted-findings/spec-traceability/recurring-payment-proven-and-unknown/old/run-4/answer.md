**They don't fully fit together yet.** Three of the eight requirements have a real mismatch: the first payment date, pausing, and the payment limit. A fourth, balance too low, can't be judged because its screen export failed, and it has no test. The other four can start on Monday, with the small points below.

## Fix before those parts are built

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01 | Critical | RP-020 Check | **The first payment date is missing.** The person confirms without seeing it. | REQ-RP-02 requires the date before confirming. RP-020 shows only "Anna K. gets 450.00 every month, on day 1". T2 would fail. | Add a line such as "First payment: 1 February". | High: your export lists every text |
| 2 | TRACE-01, TRACE-06 | Critical | RP-040 Detail | **There is no way to pause or continue.** No paused state is shown either. | REQ-RP-03 requires both. RP-040 has only "Edit" and "Stop payment", and stopping ends the payment. T3 can't be carried out on these screens. | Add "Pause", plus a paused state with "Continue" and a clear statement that no payment will be made. | High: your export lists every button |
| 3 | Test conflict | Critical | T4 | **The test uses a different limit.** A build that follows the requirement would fail it. | REQ-RP-07 and RP-010 say 1,000.00. T4 accepts 5,000.00 and refuses 5,000.01. | If 1,000.00 is right, test that 1,000.00 is accepted and 1,000.01 is refused. | High on the conflict; the correct limit needs confirming |

## Not checked: balance too low (REQ-RP-05)

- **Screen:** RP-050 exists, but its export failed. I can't tell whether it names the next attempt. Please export it again.
- **Test:** none covers this requirement. Add one that checks the person is told when the next attempt takes place.
- **Rule:** the requirement doesn't say when the next attempt happens, or what follows if that fails too. Development needs both answers.

## All eight requirements

| Requirement | Screen or other target | Test | Result |
|---|---|---|---|
| 01 Set up | RP-010, RP-030 | T1, monthly only | Fits; weekly is untested |
| 02 First payment date | RP-020, date missing | T2 | **Does not fit** |
| 03 Pause and continue | RP-040, controls missing | T3 | **Does not fit** |
| 04 Push two days before | Push notification, no screen needed | T6, arrival only | Fits; text still to come |
| 05 Balance too low | RP-050, not readable | None | **Open** |
| 06 Audit log | Log events, no screen needed | T7 | Fits; pause events to confirm |
| 07 Limit of 1,000.00 | RP-010 | T4, uses 5,000.00 | **Conflict** |
| 08 Confirm stopping once | RP-040, RP-041 | T5 | Fits |

## Smaller gaps

- **Weekly payments (Minor):** T1 covers only a monthly payment on day 1. Add a weekly case.
- **Push content (Minor):** T6 checks that the notification arrives, but not that it names the recipient and amount, as REQ-RP-04 requires.
- **Amount over the limit (Major):** RP-010 states the limit, but the export has no message for an amount above it. Add the message, or confirm that the field prevents such an entry.
- **Edit (Minor):** RP-040 has an "Edit" button, but no requirement, screen or test describes what can be changed.

## Decisions needed

No owners are named in the files, so the roles below are suggestions.

| Question | Who | Needed before |
|---|---|---|
| Is 1,000.00 the correct limit? | Product | Building the amount check |
| When is the next attempt after a low balance, and how many are there? | Product and payments development | Building REQ-RP-05 |
| Does `recurring_payment_changed` also cover pausing and continuing? Only created, changed and stopped are specified. | Development | Building pause |
| What does "Edit" allow, and does it reuse RP-010 and RP-020? | Product and design | Building "Edit" |
| What happens in a month without the chosen day, such as day 31? | Product | Building the schedule |
| When will the push text be ready, and does it include recipient and amount? | Messaging team | Testing REQ-RP-04 |

## What to do for Monday

1. Get the limit confirmed and correct T4 or the other two files.
2. Add the date to RP-020, and pause and continue to RP-040.
3. Export RP-050 again and settle the next-attempt rule.

If these aren't done by Monday, start with setup (without the final limit), stopping and the audit log. Hold the check screen, pause and balance too low.

## How I checked

- **By script:** `trace_check.py` compared the IDs and found one gap: REQ-RP-05 has no test. It proves only that links exist, so it counted 7 of 8 requirements as linked and tested.
- **By reading:** all other findings come from comparing the texts, buttons and expected results.
- **Not covered:** the screen layouts, the interface document v3 and the push text, because I didn't have them. There was also no list of design changes to check against the tests.
- **Fintech pack applied:** the files show no state for a payment that is pending or fails for a reason other than low balance. Ask a payments specialist whether these belong in this release, and compliance which notices or consent texts are required.
