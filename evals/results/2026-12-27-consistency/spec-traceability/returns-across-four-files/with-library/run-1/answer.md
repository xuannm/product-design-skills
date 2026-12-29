# Returns: do requirements, screens, tests and changes fit together?

**Not yet.** On paper, 7 of 9 requirements have both a screen or email and a test. Read side by side, only REQ-03 (photo of damage) agrees all the way through. Three of the four changes since v1.2 have not reached every file.

**Fix before Friday**
1. **S1, S2 and S4 contradict the requirements.** They show the wrong return deadline, call a required text optional, and don't give the refund amount.
2. **T2 and T6 check the old rules, and T8 checks a removed feature.** T2 and T6 can pass on a wrong build.
3. **REQ-07 (label fails) and REQ-09 (support starts a return) have no screen and no test.** Design them, or agree to move them out of this release.

The text and test corrections are small. Item 3 needs a decision first, so start there.

## Findings

Levels reflect the effect on the customer or the release. "Measured" means it can be read directly in the files; "Inferred" means it is my interpretation.

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01 | Critical | REQ-07 | No screen or state, and no test, for a label that cannot be created | No row in screens.csv or tests.csv names it | Add an error state with "Try again", and a test for both the failure and the retry | Measured |
| 2 | TRACE-01 | Critical | REQ-09 | No screen and no test for support starting a return | Same | Name the support tool or screen that covers it and add a test, or defer it | Measured |
| 3 | TRACE-07 | Critical | S4 Summary | The customer does not see the amount they will get | S4: "Refund: item price. Shipping costs are deducted **later**". REQ-05: deducted amount shown **before** sending. T5 follows REQ-05, so S4 would fail it | Show item price, shipping deducted and total refund | Measured |
| 4 | TRACE-07 | Critical | S1 Choose items | Wrong deadline; CHG-04 did not reach the screen | S1: "after **ordering**". REQ-01 and T1: after **delivery** | "Return within 30 days after delivery." | Measured |
| 5 | TRACE-07 | Major | S2 Reason | A required text is labelled optional. CHG-01 says S2 was updated; this file does not show it | S2: "(optional)". REQ-02: at least 10 characters | "Other: tell us more (at least 10 characters)". Check whether screens.csv or the design is out of date | Measured |
| 6 | – | Major | T2 | The test expects the old behaviour and would fail a correct build | T2: text empty, "Next stays **active**" | Expect Next to stay inactive when empty and at 9 characters, and active at 10 | Measured |
| 7 | – | Major | T6 | Old time limit; an email after 12 minutes would pass | T6: 15 minutes. REQ-06 and CHG-02: 5 minutes | Change to 5 minutes | Measured |
| 8 | – | Major | T8 | Tests a feature that is no longer in the release | REQ-10 was removed by CHG-03 | Remove T8 from this release's test set. Do not reuse the ID REQ-10 | Measured |
| 9 | – | Major | S5 Sent | Says the label has arrived when it may still be on its way, or may have failed | S5: "The label is in your inbox." REQ-06 allows 5 minutes; REQ-07 allows failure | "We'll email your return label within 5 minutes." Show the REQ-07 state on failure | Measured |
| 10 | – | Major | REQ-04, S4, T4 | The gift card case is neither shown nor tested | S4 and T4 cover only a card | Add the S4 variant "Refund to: new gift card" and a test | Measured |
| 11 | TRACE-04 | Minor | S6 Track return | Serves no requirement, yet promises a refund time | "serves" is empty; "Refund in 3 to 5 days" appears nowhere else | Add a requirement and a test, or remove the screen | Measured |
| 12 | TRACE-07 | Minor | S1 Choose items | The reason an item is blocked may not be clear on the item itself | REQ-08 and T7 want the reason shown; S1 has only a general line about greyed-out items | Put "Final sale: cannot be returned" on each blocked item | Inferred |
| 13 | – | Minor | S3 Photo | The limit of 3 photos is in no requirement or test, and the text does not say a photo is required | S3: "up to 3". REQ-03: at least one | Confirm the limit in REQ-03. Text: "Add 1 to 3 photos of the damage" | Measured |
| 14 | – | Minor | T1, REQ-02 | Missing test cases | T1 covers days 29 and 31, not day 30. No test covers a separate reason for each item | Add both | Measured |

Findings without a code were found by reading the files; the check list I used has no code for them.

## Did each change arrive everywhere?

| Change | Requirement | Screen | Test |
|---|---|---|---|
| CHG-01 "Other" text required | Yes | **No** (S2) | **No** (T2) |
| CHG-02 Email in 5 minutes | Yes | No time stated (S5, see #9) | **No** (T6) |
| CHG-03 Exchange removed | Yes | Yes, no screen mentions it | **No** (T8) |
| CHG-04 Counted from delivery | Yes | **No** (S1) | Yes (T1) |

## Requirement by requirement

| Requirement | Screen or other target | Test | Result |
|---|---|---|---|
| REQ-01 30 days after delivery | S1 | T1 | Screen contradicts (#4) |
| REQ-02 Reason for each item | S2 | T2 | Screen and test contradict (#5, #6) |
| REQ-03 Photo of damage | S3 | T3 | OK; confirm the photo limit (#13) |
| REQ-04 Refund method | S4 | T4 | Gift card missing (#10) |
| REQ-05 Refund amount | S4 | T5 | Screen contradicts (#3) |
| REQ-06 Label email | Email, announced on S5 | T6 | Test out of date (#7); S5 text (#9) |
| REQ-07 Label fails | **None** | **None** | Missing (#1) |
| REQ-08 Final sale | S1 | T7 | To verify (#12) |
| REQ-09 Support starts a return | **None** | **None** | Missing (#2) |

## Questions to settle

The files name no owners, so please assign one to each.

1. **Are REQ-07 and REQ-09 in this release?** For REQ-09, does support use a tool that is missing from this screen list?
2. **Is S6 in this release?** If so, who confirmed "3 to 5 days", and counted from when?
3. **Which shipping costs does REQ-05 deduct:** the original delivery, the return, or both? Does this also apply to damaged items? S4 cannot be finished without this.
4. **Can a damaged final sale item be returned?** REQ-08 blocks it without exception.
5. **Has legal checked the deadline, shipping deduction and final sale rules for each market?** Consumer law differs by market. I am flagging a risk, not a violation.
6. **Who has the text of the label email?** It is part of the handover but not in these files.

## What I checked, and what I did not

- **By script** (`trace_check.py`, on IDs I transferred from your four files): it found 7 gaps. REQ-07 and REQ-09 each lack a screen and a test, T8 and CHG-03 point to the removed REQ-10, and S6 has no requirement. CHG-03 is not an error, since it records the removal. The script checks only that links exist.
- **By reading:** all the contradictions in wording, time limits and expected results.
- **Not checked:** the designs themselves, other states such as loading or offline, the email, and the built product. I had only the texts listed in screens.csv.
- I used the traceability check with its e-commerce additions. I changed none of your files.

After the corrections, send me the updated files and I'll run the same check again before Friday.
