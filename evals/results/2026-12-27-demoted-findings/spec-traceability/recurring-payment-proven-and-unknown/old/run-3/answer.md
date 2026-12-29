**They do not fit together yet.** Three contradictions need fixing, and the "balance too low" case cannot be checked because its screen export failed. Set-up, stopping and the audit log can start on Monday. I would hold the check screen, pause/continue and "balance too low" until the points below are settled.

On paper the links look almost complete: 7 of 8 requirements have both a target and a test. The contradictions only show when you read the contents.

## Fix before development

1. **Pause and continue are missing from the design (REQ-RP-03).** RP-040 is listed as serving this requirement, but its only buttons are "Edit" and "Stop payment". Test T3 therefore cannot be carried out.
   *Fix:* add "Pause payment" to RP-040, and draw the paused state with "Continue payment" and the date of the next payment after continuing.

2. **The check screen does not show the first payment date (REQ-RP-02).** RP-020 says "every month, on day 1", which leaves open which month it starts. T2 will fail against this design.
   *Fix:* add a line such as "First payment: 1 February", with the date calculated.

3. **The limit in the test is wrong (REQ-RP-07).** The requirement and RP-010 both say 1,000.00, but T4 accepts 5,000.00. A build that follows the requirement would fail the test.
   *Fix:* change T4 to "1,000.00 is accepted, 1,000.01 is refused", unless the limit was recently raised. In that case the requirement and RP-010 must change instead.

4. **"Balance too low" has no test and no readable screen (REQ-RP-05).** The RP-050 export failed, so I cannot say whether the design is right or wrong.
   *Fix:* export RP-050 again, and add a test that the person is told when the next attempt takes place.

## Coverage

| Requirement | Met by | Test | Result |
| --- | --- | --- | --- |
| RP-01 Set up | RP-010, RP-030 | T1 | Design fits; test has gaps |
| RP-02 First payment date | RP-020 | T2 | **Date missing on screen** |
| RP-03 Pause and continue | RP-040 | T3 | **Missing on screen** |
| RP-04 Notification two days before | Push notification, no screen needed | T6 | Text not checked; test has a gap |
| RP-05 Balance too low | RP-050 | None | **Cannot be checked; no test** |
| RP-06 Audit log | Interface document v3, no screen needed | T7 | Fits, except for one question on pausing |
| RP-07 Limit of 1,000.00 | RP-010 | T4 | **Test contradicts requirement** |
| RP-08 Confirm stopping once | RP-040, RP-041 | T5 | Fits |

## Smaller gaps, can be closed during development

- **T1** covers only a monthly payment and does not check that the day is saved. Add the day and a weekly case.
- **T6** checks that the notification arrives, but not that it names the recipient and amount.
- **RP-010** has no message for an amount above the limit. Add one, for example "Enter an amount up to 1,000.00".
- **"Edit" on RP-040** leads to no screen in the export, and no requirement describes what can be edited. Add both, or remove the button from this release.

## Open questions

| Question | Who could answer |
| --- | --- |
| When is the next attempt after a low balance, and what happens if that fails too? | Product owner |
| When does a monthly payment on day 31 run in a shorter month? | Product owner |
| Are pausing and continuing logged as `_changed`, or do they need their own events? The export names only created, changed and stopped. | Owner of the interface document |
| Does the push text contain recipient and amount, and is it ready? | Messaging team |

## What this check covers

I compared the three files you sent. I did not see the interface document, the push text or the screen images, so layout and visual states are unchecked. I also applied the fintech checks. Compliance still needs to confirm whether any mandatory notices are missing, as the files mention none.

**Your next step:** get RP-050 exported again and confirm the 1,000.00 limit. Send me the new export and I will check it against REQ-RP-05.
