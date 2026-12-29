# Returns v1.3: do requirements, screens, tests and changes fit together?

**No, not yet.** Only REQ-03 (damage photo) agrees across requirement, screen and test. The main problems:

- **Two requirements have no screen and no test:** REQ-07 (label cannot be created) and REQ-09 (support starts a return).
- **Three screens contradict the requirements:** S1, S2 and S4.
- **Three tests still check the old version:** T2, T6 and T8.
- **The change log is wrong in one place:** it says S2 was updated, but the S2 text is still the old one.

Most fixes are short text or test edits. The two missing requirements and the decisions below are what could threaten Friday.

## Fix before Friday

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01 | Critical | REQ-07 | The label error has no screen, state or test. S5 only covers success. | No row in `screens.csv` or `tests.csv` names REQ-07 | Add an error state to S5: "We could not create your return label. [Try again]". Add tests for the failure, a retry that works and a retry that fails. | Measured |
| 2 | TRACE-01 | Critical | REQ-09 | Support starting a return has no screen or test. | No row names REQ-09 | See decision A. | Measured |
| 3 | TRACE-05 | Major | S4, REQ-05 | The customer must see the refund with shipping deducted before sending. S4 shows the item price and postpones the deduction. T5 is right and would fail on this screen. | S4: "Shipping costs are deducted later" | Show three lines: item price, shipping costs, refund total. Remove "deducted later". | Measured |
| 4 | TRACE-07 | Major | S1, REQ-01, CHG-04 | S1 still counts from the order date, so customers are told a shorter period than they have. T1 is already right. | S1: "within 30 days after ordering" | "Return within 30 days after delivery." | Measured |
| 5 | TRACE-07 | Major | S2, REQ-02, CHG-01 | The text for "Other" is required, with at least 10 characters. S2 calls it optional. | S2: "tell us more (optional)"; CHG-01: "Screen S2 updated" | "Other: tell us more (at least 10 characters)". Add the state for text that is too short. Check whether the export or the design is out of date. | Measured |
| 6 | Test | Major | T2, REQ-02 | T2 expects the old behaviour, so a correct build would fail it. | T2: "leave the text empty: Next stays active" | Empty or 9 characters: cannot continue. 10 characters: can continue. | Measured |
| 7 | Test | Major | T6, REQ-06, CHG-02 | T6 allows 15 minutes; the limit is now 5. A build that is too slow would pass. | T6: "within 15 minutes" | "Email with label arrives within 5 minutes." | Measured |
| 8 | Test | Major | T8, CHG-03 | T8 tests Exchange, which was removed from this release. | T8 covers REQ-10, which is not in v1.3 | Remove T8 from this release's test set. | Measured |
| 9 | TRACE-06 | Major | S4 and T4, REQ-04 | The gift card case is neither shown nor tested. | S4 shows only "card ending 4412"; T4 covers only card | Add an S4 variant, "Refund to: new gift card", and a test for it. | Measured |

## Smaller points

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 10 | TRACE-07 | Minor | S5, REQ-06 | The screen says the label has already arrived, but it may take 5 minutes. "On its way" also sounds as if the parcel has been shipped. | S5: "Your return is on its way. The label is in your inbox." | "Your return is registered. We will email your label within 5 minutes." | Inferred |
| 11 | TRACE-04 | Minor | S6 | The screen serves no requirement, and nothing backs its promise of a refund in 3 to 5 days. It has no test. | Empty "serves" column | See decision B. | Measured |
| 12 | TRACE-07 | To verify | S1, REQ-08 | The reason must be shown. S1 has a general note, but it is unclear whether a blocked item shows its own reason. | S1: "Final sale items are greyed out." | Put "Final sale: cannot be returned" on the item. | Inferred |
| 13 | TRACE-05 | To verify | S2, REQ-02 | A reason is needed for each item. S2 reads as one question, and no test uses several items. | S2: "Why are you returning this?" | Confirm how S2 works with two items, and add a test. | Inferred |
| 14 | TRACE-07 | Minor | S3, REQ-03 | The screen sets a maximum of 3 photos that the requirement does not mention. It also does not say that one is required. | S3: "up to 3" | Add the maximum to REQ-03. On screen: "Add 1 to 3 photos of the damage." | Measured |
| 15 | Test | Minor | T1, REQ-01 | Day 30 itself is not tested. | T1 uses days 29 and 31 | Add day 30: return can start. | Measured |

## Decisions for you

No owner is named in the files, so please assign one to each.

- **A. Is REQ-09 in this release, and where does support do it?** If they use an existing support tool, name that tool in the requirement and add a test. If they need a new screen, it has to be designed. If neither can be ready, move REQ-09 out and record the change.
- **B. Does S6 belong in this handover?** If yes, write a requirement and a test, and confirm the 3 to 5 days. If no, take it out.
- **C. Which shipping costs are deducted?** REQ-05 does not say whether it means the original delivery, the return, or both. S4 cannot be finished without this.
- **D. What happens when an order was paid partly by gift card and partly by card?** REQ-04 does not cover it.
- **E. Who holds the text of the label email?** It is part of the flow but not in the files.
- **F. Has legal checked the rules for your markets?** Return periods, final sale exclusions and shipping deductions differ by country. I did not check the law.

## How each requirement stands

| Requirement | Target | Screen content | Test | Result |
|---|---|---|---|---|
| REQ-01 30 days after delivery | S1 | Old rule | T1 correct | Drift |
| REQ-02 Reason per item | S2 | Old rule | T2 old rule | Drift |
| REQ-03 Damage photo | S3 | Fits; see #14 | T3 correct | OK |
| REQ-04 Refund method | S4 | Card only | T4 card only | Gift card missing |
| REQ-05 Refund amount | S4 | Contradicts | T5 correct | Drift |
| REQ-06 Label email | Email, S5 | Wording, see #10; email text not supplied | T6 old limit | Drift |
| REQ-07 Label error | None | Missing | Missing | Missing |
| REQ-08 Final sale | S1 | Reason unclear | T7 correct | To verify |
| REQ-09 Support starts return | None named | Missing | Missing | Missing |

| Change | Requirement | Screen | Test |
|---|---|---|---|
| CHG-01 "Other" required | Updated | **S2 not updated** | **T2 not updated** |
| CHG-02 5 minutes | Updated | No time shown on S5 | **T6 not updated** |
| CHG-03 Exchange removed | Removed | No trace found | **T8 still there** |
| CHG-04 From delivery | Updated | **S1 not updated** | T1 correct |

## What was checked, and how

- **Checked by machine:** `trace_check.py`, run on the IDs from your four files, found that 7 of 9 requirements have both a target and a test. It reported 11 gaps:
  - REQ-07 and REQ-09 without a screen and without a test (4)
  - T8 and CHG-03 pointing to the removed REQ-10 (2). For CHG-03 this is expected.
  - S6 without a requirement (1)
  - No test naming a change ID (4). Your test file has no column for this, so I compared changes with tests through the requirement IDs instead.
- **Judged by reading:** whether the linked texts and steps actually agree. The script cannot see that, which is why "7 of 9" looks better than the real state.
- **Not checked:** the designs themselves (I only had the screen texts), UX against UI versions, the built product, and any change missing from the change log.
- **Pack applied:** e-commerce.

**Suggested order:** settle A, B and C first, then fix S1, S2, S4 and S5 with T2, T6 and T8, then add the missing states and tests. Send me the updated files and I can run the same check again before you hand over.
