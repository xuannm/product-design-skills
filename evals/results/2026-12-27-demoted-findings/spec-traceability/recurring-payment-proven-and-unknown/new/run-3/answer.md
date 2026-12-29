**They do not fit together yet.** On paper, 7 of the 8 requirements have both a screen (or other target) and a test. Read against the actual texts, only one, stopping a payment (REQ-RP-08), fits all the way through.

Four things need settling before the parts they touch are built:

1. **Pause is missing from the design.** RP-040 is listed as serving it, but has only "Edit" and "Stop payment".
2. **The check screen does not show the date of the first payment.**
3. **The limit differs:** 1,000.00 in the requirement and on the screen, 5,000.00 in the test.
4. **"Balance too low" is unknown and untested:** the export of RP-050 failed, and no test covers it.

**My proposal for Monday:** start with the set-up form (RP-010), the done screen (RP-030) and stopping (RP-041). Hold pause, the check screen and the low-balance case until their points are closed. The decision is yours.

## Requirement by requirement

| Requirement | Screen or other target | Test | Result |
|---|---|---|---|
| 01 Set up | RP-010, RP-030 | T1 | Design fits; test is partial (finding 7) |
| 02 First payment date | RP-020: no date | T2 | **Gap in the design** |
| 03 Pause and continue | RP-040: no such button | T3 | **Gap in the design** |
| 04 Push two days before | Push notification, no screen needed | T6 | Text not in the files; test is partial (finding 6) |
| 05 Balance too low | RP-050: export failed | none | **Cannot be judged; test missing** |
| 06 Audit log | Interface document v3, no screen needed | T7 | Pause and continue not named (finding 5) |
| 07 Limit 1,000.00 | RP-010: "up to 1,000.00" | T4: 5,000.00 | **Contradiction** |
| 08 Confirm stop once | RP-040, RP-041 | T5 | Fits |

## Findings

| # | Level | Where | Problem | Proposed fix |
|---|---|---|---|---|
| 1 | Critical | RP-040, REQ-RP-03 | No way to pause or continue, and no paused state on any readable screen. T3 cannot be carried out on this design. | Add a "Pause" button, and a paused state with "Continue" and the date of the next payment. |
| 2 | Major | RP-020, REQ-RP-02 | The screen says "every month, on day 1" but not when the first payment is made. A date appears only later, on RP-040. T2 would fail. | Add a line such as "First payment: 1 February". |
| 3 | Major | T4, REQ-RP-07 | The test accepts 5,000.00; requirement and screen allow at most 1,000.00. A correct build would fail this test. | If 1,000.00 is right, change T4 to: 1,000.00 is accepted, 1,000.01 is refused. |
| 4 | Major | REQ-RP-05 | No test. | Add: "Balance too low: the person is told the date of the next attempt." |
| 5 | Major | Audit log, REQ-RP-06 | Only created, changed and stopped are named as events. Pausing and continuing are changes too. | Add two events, or state that "changed" covers both. |
| 6 | Minor | T6, REQ-RP-04 | Checks that the push arrives, not that it contains recipient and amount. | Add both to the expected result. |
| 7 | Minor | T1, REQ-RP-01 | Covers only the monthly rhythm, and does not check that the day is saved. | Add the day to T1, and add a weekly case. |
| 8 | Minor | RP-040 "Edit" | No requirement describes editing, and neither its screen nor its test is in the files. | Say what can be edited and whether RP-010 and RP-020 are reused; add a requirement and a test. |
| 9 | Best practice | RP-020 | "Confirm" is the only button, so the screen offers no visible way to correct a wrong recipient or amount. | Add "Back" or "Edit". |

## Open questions

**Before Monday**
- Is 1,000.00 the valid limit? Two of the three files say so, but the test may reflect a later decision.
- Is pause part of this release? If yes, it needs a design. If no, REQ-RP-03 and T3 have to go.
- Can you export RP-050 again? I need to see whether it names the next attempt.
- When is the next attempt after a low balance, and how many are there? The requirement does not say.

**Before the part concerned is built**
- Which date applies when the chosen day does not exist (day 31 in February) or is not a banking day? This also decides the date shown on RP-020.
- What happens to the push if the first payment is less than two days away?
- What does the person see if a payment fails for a reason other than the balance, such as a blocked account? None of the readable files covers this.
- Can the messaging team send the push text, so that recipient and amount can be checked?
- The requirements are marked v0.9. Is this the version development will work from?

## What I could not check

- RP-050, the push text and the interface document v3 itself. For the audit log I only had the summary in `screens.md`.
- Layout and the links between screens, because the export contains only texts.
- Legal or scheme rules for recurring payments. I used the general payment checks of the fintech pack; a specialist should confirm the rules for your market.

If you send me the RP-050 export and the answers on the limit and pause, I can recheck those points and write out the corrected tests.
