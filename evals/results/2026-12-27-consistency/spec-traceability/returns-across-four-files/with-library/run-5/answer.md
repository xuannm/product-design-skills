# Returns: do requirements, screens, tests and changes fit together?

**No, not yet.** Of 9 requirements, only REQ-03 (damage photo) agrees everywhere. Two have no screen and no test, six have a mismatch, a gap or a point to verify, and one of the four recorded changes was logged as done on a screen that still shows the old text.

## Fix before Friday

1. **Update S1, S2 and S4.** They tell customers the wrong deadline, the wrong rule for "Other" and the wrong refund amount.
2. **Draw the "label could not be created" state (REQ-07)** and write its test.
3. **Decide where Support starts a return (REQ-09).** It has no screen and no test.
4. **Correct T2 and T6, and remove T8.** They test rules that no longer apply.
5. **Cover gift card refunds (REQ-04)** on S4 and in a test.

If 2 or 3 cannot be done by Friday, hand over with them listed as open, with an owner and a date, or take them out of this release.

## Matrix

| Requirement | Screen or other target | Test | Result |
|---|---|---|---|
| REQ-01 Start within 30 days after delivery | S1: says "after ordering" | T1: correct | **Screen wrong** |
| REQ-02 Reason per item; "Other" needs 10 characters | S2: says "optional" | T2: expects empty text to pass | **Screen and test wrong** |
| REQ-03 Photo for a damaged item | S3 | T3 | OK |
| REQ-04 Refund to the order's payment method; gift card to a new gift card | S4: card only | T4: card only | **Gift card missing** |
| REQ-05 Refund with shipping deducted, shown before sending | S4: item price, "deducted later" | T5: correct | **Screen wrong** |
| REQ-06 Label email within 5 minutes | Email; S5 says it has already arrived | T6: 15 minutes | **Test wrong, S5 misleading** |
| REQ-07 Label fails: tell the customer, allow retry | None | None | **Missing** |
| REQ-08 Final sale items blocked, reason shown | S1: greyed out | T7: correct | **To verify:** is the reason shown? |
| REQ-09 Support starts a return | None | None | **Missing** |

S6 (Track return) belongs to no requirement and has no test.

## Were the changes carried through?

| Change | Requirements v1.3 | Screens | Tests |
|---|---|---|---|
| CHG-01 "Other" text required | Yes | **No.** The log says "Screen S2 updated", but S2 still says "(optional)" | **No**, T2 |
| CHG-02 5 minutes, was 15 | Yes | No time shown | **No**, T6 |
| CHG-03 Exchange removed | Yes | Yes, no exchange screen | **No**, T8 remains |
| CHG-04 Counted from delivery | Yes | **No**, S1 | Yes, T1 |

## Findings

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | TRACE-01 | Critical | REQ-07 | No screen or state, and no test | Not named in `screens.csv` or `tests.csv` | Add a failure state with a retry. Test: label creation fails, the customer is told, the retry succeeds and the email arrives | Measured |
| 2 | TRACE-01 | Critical | REQ-09 | No screen and no test | As above | Add the Support flow and a test, or name the tool that covers it | Measured |
| 3 | TRACE-07 | Major | S4, REQ-05 | The customer sees the full item price and learns of the deduction only as "later". T5 would fail on this screen | "Refund: item price. Shipping costs are deducted later" | Show three lines: item price, shipping costs, **refund total** | Measured |
| 4 | TRACE-07 | Major | S1, REQ-01 | Wrong start date. Customers may think their time is up when it is not | "Return within 30 days after ordering" | "Return within 30 days after delivery." | Measured |
| 5 | TRACE-07 | Major | S2, REQ-02 | A required field is labelled optional | "Other: tell us more (optional)" | "Other: tell us more (at least 10 characters)". Correct CHG-01 or finish the update | Measured |
| 6 | – | Major | T2, REQ-02 | The test passes the old behaviour and would fail a correct build | "leave the text empty: Next stays active" | Empty or 9 characters: Next inactive. 10 characters: Next active | Measured |
| 7 | – | Major | T6, REQ-06 | Old time limit: an email after 12 minutes would pass | "within 15 minutes" | "within 5 minutes" | Measured |
| 8 | TRACE-06 | Major | S4 and T4, REQ-04 | The gift card case is neither shown nor tested | S4 "card ending 4412"; T4 "paid by card" | Add an S4 variant, "Refund to: a new gift card", and a test | Measured |
| 9 | – | Major | S5, REQ-06, REQ-07 | It says the label has arrived, but the email may take 5 minutes or the label may fail | "The label is in your inbox" | "Return registered. We'll email your label within 5 minutes." | Inferred |
| 10 | – | Minor | T8 | Tests a removed feature | Covers REQ-10, removed by CHG-03 | Remove T8 from this release | Measured |
| 11 | TRACE-04 | Minor | S6 | No requirement, yet it promises the customer a refund time | "Refund in 3 to 5 days" | Add a requirement and a test, or take S6 out | Measured |

I rated the wording mismatches in 3 to 5 Major, above the usual Minor, because they misstate money, a deadline or a required field.

**Smaller points**
- S5 also says "Your return is on its way", although the customer has not posted the parcel yet. The wording in 9 avoids this.
- S3 allows "up to 3" photos, but REQ-03 sets no maximum. Add it to the requirement if it is intended.
- T1 checks days 29 and 31. Add day 30, the last allowed day.

## For you to decide

No owners are named in the files; please assign them.

| # | Question | Why it matters |
|---|---|---|
| 1 | Does Support use its own tool or these screens? Is it in this release? | Decides how to close REQ-09 |
| 2 | If the label fails, is the return already registered? Can it fail after the customer has left S5? | Decides whether REQ-07 needs a screen, an email or both |
| 3 | Which shipping costs are deducted: original delivery, return shipping or both? Also for damaged items? | REQ-05 does not say, so S4 cannot show a reliable total |
| 4 | Has legal confirmed the shipping deduction and the final sale exclusion for each market? | Consumer rules differ by market; this is a risk to confirm, not a finding |
| 5 | Where does S1 show why a final sale item is blocked? | T7 expects a reason; the file only says "greyed out" |
| 6 | Does S2 ask for a reason for each item? | REQ-02 requires it; S2 has one general question |
| 7 | How is an order paid partly by gift card refunded? | REQ-04 does not cover it |
| 8 | Who holds the text of the label email? | It is part of the handover but not in the files |

## What was checked

- **By script** (`trace_check.py` on the IDs in your four files): 7 of 9 requirements have a target and a test. It found the missing links for REQ-07 and REQ-09, S6 without a requirement, and T8 pointing to the removed REQ-10. It also reported that no test names a change ID; I traced the changes through their requirement IDs instead. The script proves only that links exist.
- **By reading:** every mismatch in wording and rules. I treated all requirements as mandatory, because none is marked optional.
- **Not checked:** the designs themselves, since I had only the screen texts. That leaves out layout, UX against UI, and undrawn states such as loading, offline or a passed return deadline. No tests were run.
- **Method:** the `spec-traceability` skill with the e-commerce pack.
