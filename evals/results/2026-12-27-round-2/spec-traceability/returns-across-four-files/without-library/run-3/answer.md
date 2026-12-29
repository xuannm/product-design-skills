**Not ready to hand over yet.** Only REQ-03 (photo) fits across requirement, screen and test. Two requirements have no screen and no test, three screens contradict the requirements, and three tests check old rules. Most fixes are text edits. The two missing flows, REQ-07 and REQ-09, are the real risk for Friday.

I checked the screen texts in the CSV, not the designs themselves. A state that is drawn but not listed there will show up here as missing.

## Fix before Friday

**Missing**

1. **REQ-07, label cannot be created: no screen, no test.** S5 only covers success. Add an error state with a retry, and a test for it.
2. **REQ-09, support starts a return: no screen, no test.** Either design it, name the existing support tool that covers it, or move it out of this release and log that in the changes.
3. **REQ-04, gift cards: only the card case is covered.** S4 shows "card ending 4412" and T4 tests a card. Add the gift card version of S4 and a test.

**Screens that contradict the requirements**

4. **S4 against REQ-05.** S4 shows the item price and says shipping is deducted later. The requirement is that the customer sees the amount *after* deduction, before sending. T5 is correct and would fail on this screen.
5. **S1 against REQ-01.** S1 says 30 days "after ordering"; the rule is after delivery (CHG-04). Customers would think they have less time than they do.
6. **S2 against REQ-02.** S2 still says "optional". CHG-01 says "Screen S2 updated", but the file does not show it. Check whether the export is old or the update was never made. The 10-character minimum is not on the screen either.

**Tests that check the wrong thing**

7. **T2** expects Next to stay active when the "Other" text is empty. It should be inactive. As written, a correct build fails and a wrong one passes.
8. **T6** allows 15 minutes; the limit is now 5 (CHG-02). A 12-minute email would pass.
9. **T8** tests exchange (REQ-10), which CHG-03 removed. Delete it.

## Smaller gaps

- **S1, REQ-08:** the text says final sale items are greyed out, but shows no reason at the item. T7 expects one.
- **S5, REQ-06:** "The label is in your inbox" may be untrue for up to 5 minutes. "Your return is on its way" is also wrong: the customer has not posted the parcel yet.
- **S6 has no requirement and no test.** "Refund in 3 to 5 days" is a promise nobody has specified. Add a requirement or take the screen out.
- **S3, REQ-03:** the screen does not say that a photo is required, although T3 blocks Next without one. The "up to 3" limit is not in the requirements.
- **Limits not tested:** day 30 exactly (T1 covers 29 and 31), and "Other" with 9 and 10 characters.
- **Change log:** CHG-01 does not mention the 10-character minimum. If that is also new in v1.3, add it.

## Overview

| Requirement | Screen | Test |
|---|---|---|
| REQ-01 30 days | S1 **wrong start date** | T1 correct, day 30 missing |
| REQ-02 reason | S2 **says optional** | T2 **old rule** |
| REQ-03 photo | S3 fits, "required" not stated | T3 correct |
| REQ-04 refund method | S4 card only | T4 card only |
| REQ-05 refund amount | S4 **contradicts** | T5 correct |
| REQ-06 label email | S5 says it has already arrived | T6 **old limit** |
| REQ-07 label fails | **none** | **none** |
| REQ-08 final sale | S1 reason missing | T7 correct |
| REQ-09 support | **none** | **none** |
| REQ-10 removed | none, correct | T8 **left over** |
| No requirement | S6 | none |

All four changes are in the requirements. CHG-01 did not reach S2 or T2, CHG-02 did not reach T6, CHG-03 did not reach T8, and CHG-04 did not reach S1.

## Suggested texts

| Where | Text |
|---|---|
| S1 | "You can return items within 30 days after delivery." At the item: "Final sale: cannot be returned." |
| S2 | "Other: tell us more (required, at least 10 characters)" |
| S3 | "Add at least one photo of the damage (up to 3)" |
| S4 | "Item price [amount] / Shipping costs −[amount] / **Your refund [amount]**" |
| S4, gift card | "Refund to: a new gift card" |
| S5 | "Return request sent. We will email your return label within 5 minutes." |
| S5, error | "We could not create your return label. Please try again." Button: "Try again" |

## Suggested tests

| Test | Covers | Steps and expected result |
|---|---|---|
| T1, add | REQ-01 | Delivered exactly 30 days ago: return can start. |
| T2, replace | REQ-02 | Choose Other. Empty or 9 characters: Next inactive. 10 characters: Next active. |
| T6, replace | REQ-06 | Email with label arrives within 5 minutes. |
| New | REQ-04 | Order paid by gift card: refund goes to a new gift card. |
| New | REQ-07 | Label creation fails: customer sees the message and can retry. Retry works: the email arrives. |
| New | REQ-09 | Support starts a return for a customer. Expected result depends on question 1. |

## Questions to settle

1. Is REQ-09 in this release? If so, who gets the label email, and who adds the photo for a damaged item?
2. Which shipping costs does REQ-05 deduct: the original delivery, the return, or both? S4 and T5 cannot be final without this.
3. What happens when an order was paid partly by gift card and partly by card? REQ-04 does not say.
4. If the label fails, is the return already registered? A retry must not create a second one. And what does the customer do if retrying keeps failing?
5. Does S6 belong in this release, and who confirmed "3 to 5 days"?

**Suggested order:** answer questions 1 and 2 first, since they decide whether Friday is realistic. Then design the REQ-07 error state and the gift card version, correct the texts and tests, and export the screens again for a last check. If REQ-07 or REQ-09 cannot be done in time, hand over with them listed as open, not silently missing.
