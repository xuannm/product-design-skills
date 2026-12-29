**Not ready to hand over yet.** Only 1 of the 9 requirements (REQ-03, damage photo) has a screen and a test that both agree with it. Two requirements have no screen and no test, and none of the four changes has reached every file it affects. Most fixes are single lines of text. Label failure and returns by support need real design work or a decision, so start there.

## How each requirement holds up

| Requirement | Screen | Test | Result |
|---|---|---|---|
| REQ-01 30 days after delivery | S1 says "after ordering" | T1 fits | Screen wrong (#3) |
| REQ-02 Reason, "Other" needs 10 characters | S2 says "optional" | T2 expects the old rule | Both wrong (#4, #5) |
| REQ-03 Photo of damage | S3 | T3 fits | Fits; small wording gap (#11) |
| REQ-04 Refund to payment method or gift card | S4 shows a card only | T4 tests a card only | Gift card missing (#6) |
| REQ-05 Refund amount, shipping deducted | S4 says "deducted later" | T5 fits | Screen wrong (#7) |
| REQ-06 Label email within 5 minutes | Email; S5 confirms it | T6 says 15 minutes | Test wrong (#9), S5 wording (#12) |
| REQ-07 Label fails: tell customer, allow retry | None | None | Missing (#1) |
| REQ-08 Final sale: reason shown | S1 greys items out, gives no reason | T7 fits | Screen incomplete (#8) |
| REQ-09 Support starts a return | None | None | Missing (#2) |

## Whether the changes were carried through

| Change | Requirements | Screens | Tests |
|---|---|---|---|
| CHG-01 "Other" text required | Done | **Not done**, although the log says "Screen S2 updated" | **Not done** (T2) |
| CHG-02 5 minutes, was 15 | Done | No time shown | **Not done** (T6) |
| CHG-03 Exchange removed | Done | No exchange screen | **Not done** (T8) |
| CHG-04 Count from delivery | Done | **Not done** (S1) | Done (T1) |

If S2 is already right in the design file, `screens.csv` is out of date. In that case, export it again and recheck every screen finding below.

## Findings

2 critical, 7 major, 4 minor, 1 best practice. The proposed texts are drafts.

| # | Level | Where | Problem | Proposed fix |
|---|---|---|---|---|
| 1 | Critical | REQ-07 | No screen or state tells the customer that the label failed, and no test covers it. | Design the failure state with a "Try again" action. Add a test: label creation fails, the customer is told, retry works. |
| 2 | Critical | REQ-09 | Nothing shows how support starts a return, and no test covers it. | Link the support screen and add a test, or move REQ-09 out of this release. |
| 3 | Major | S1 | "Within 30 days after ordering" contradicts REQ-01 and CHG-04. Customers would think they have less time than they do. | "Return within 30 days after delivery." |
| 4 | Major | S2 | "(optional)" contradicts REQ-02 and CHG-01. The 10-character minimum is not mentioned. | "Other: tell us more (at least 10 characters)" |
| 5 | Major | T2 | Expects Next to stay active when the text is empty. A correct build would fail this test. | "Leave the text empty: Next stays inactive." |
| 6 | Major | S4, T4 | The gift card refund in REQ-04 is neither shown nor tested. | Add the variant "Refund to: new gift card" and a test for an order paid by gift card. |
| 7 | Major | S4 | Shows the item price and says shipping is "deducted later". REQ-05 wants the final amount before sending, so T5 would fail. | Show three lines: item price, shipping costs, refund total. Remove "deducted later". |
| 8 | Major | S1 | Final sale items are greyed out with no reason. REQ-08 and T7 both expect one. | Add to the item: "Final sale: cannot be returned." |
| 9 | Major | T6 | Accepts 15 minutes. An email that takes 12 would pass the test and break REQ-06. | "Arrives within 5 minutes." |
| 10 | Minor | T8 | Tests exchange (REQ-10), which CHG-03 removed. | Remove T8 from this release. |
| 11 | Minor | S3, REQ-03 | S3 does not say a photo is required. Its limit of 3 is not in the requirements. | "Add at least 1 photo of the damage (up to 3)". Add the limit to REQ-03. |
| 12 | Minor | S5 | Says the label "is in your inbox", but it may take 5 minutes or fail. "On its way" also sounds as if the parcel has been sent. | "Return registered. We'll email your label within 5 minutes." |
| 13 | Minor | S6 | Serves no requirement and has no test. Its promise, "Refund in 3 to 5 days", has no source. | Write a requirement and a test, or take S6 out of the handover. |
| 14 | Best practice | T1, T2 | The exact limits are untested: day 30, and 9 versus 10 characters. | Add these cases. |

## Decisions needed before Friday

1. **Is REQ-09 in this release?** If support uses a separate tool, who has its screens?
2. **Is S6 in this release?** If so, who confirms "3 to 5 days"?
3. **Where does the customer learn that the label failed?** It may fail after S5 is shown, so decide between S5, an email, or both.
4. **Which shipping costs does REQ-05 deduct:** the original delivery, the return, or both? Does this also apply to damaged items?
5. **Has legal checked the shipping deduction and the final sale rule**, especially for damaged items? Return rights differ by country, and the files name no market.

## Order of work

1. Settle the five decisions.
2. Design the label failure state, the gift card variant and, if it stays in, the support route.
3. Correct the texts on S1 to S5.
4. Correct T2 and T6, remove T8, and add the missing tests.
5. Correct the CHG-01 entry if S2 was never updated, then run this check again.

## What this check covers

I ran the library's link check (`trace_check.py`) on the IDs, then compared the wording by hand, with the e-commerce additions applied. I saw only the texts in `screens.csv`, not the designs, so layout, accessibility and other undrawn states are unchecked. The text of the label email is not in the files either; please include it in the handover.
