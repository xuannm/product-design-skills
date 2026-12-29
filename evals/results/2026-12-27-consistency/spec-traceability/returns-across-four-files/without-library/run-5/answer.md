# Returns: not ready to hand over yet

The four files do not fit together. The requirements (v1.3) include all four changes, but the screens and tests only partly follow. Two requirements have no screen and no test. Only REQ-03 (photo) runs through requirement, screen and test without a contradiction.

I compared the text in the four files. I have not seen the screen designs or the build, so something listed as missing may exist elsewhere.

## Fix before Friday

| # | Problem | Evidence | Fix |
|---|---|---|---|
| 1 | **S1 gives the wrong deadline.** Customers would think they have less time than they do. | S1: "within 30 days after **ordering**". REQ-01 and CHG-04: after **delivery**. | Change S1. |
| 2 | **"Other" is still optional on screen and in the test.** CHG-01 says S2 was updated, but the file shows the old text. | S2: "(optional)". T2: with empty text, "Next stays active". REQ-02: at least 10 characters. | Change S2 and T2. Check whether the wrong version of S2 was exported. |
| 3 | **S4 does not show the actual refund.** The customer sends the return without knowing the amount. | S4: "item price. Shipping costs are deducted **later**". REQ-05: deducted amount shown **before** sending. T5 is correct and would fail on this screen. | Change S4; keep T5. |
| 4 | **Label failure is not covered (REQ-07).** S5 only covers success. | No screen, no test. | Add an error state with a retry, and a test. |
| 5 | **Support starting a return is not covered (REQ-09).** | No screen, no test. | Decide first (question 1). |
| 6 | **The email test uses the old limit.** An email after 12 minutes would pass. | T6: 15 minutes. REQ-06 and CHG-02: 5 minutes. | Change T6. |
| 7 | **A test remains for a removed feature.** | T8 tests Exchange (REQ-10), removed by CHG-03. | Remove T8 from this release. |
| 8 | **Gift card refunds are not covered.** | REQ-04: refund to a new gift card. S4 and T4 only cover cards. | Add an S4 variant and a test. |

## Smaller gaps

- **S1, final sale:** items are greyed out, but the text does not clearly give the reason, as REQ-08 and T7 expect. Show it next to each item.
- **S3, photo:** "up to 3" does not say that one is required. The maximum of 3 is also not in REQ-03. Confirm it and add it there.
- **S5, sent:** "The label is in your inbox" may be untrue for up to 5 minutes. "Your return is on its way" is also early, because the customer still has to send the parcel.
- **S6, track return:** it has no requirement and no test, yet promises a refund in "3 to 5 days" (question 2).
- **T1, deadline:** day 30 itself is not tested. Also use an order placed more than 30 days ago but delivered 29 days ago; otherwise the test may not catch counting from the order date.
- **Several items:** REQ-02 asks for a reason for each item. S2 says "this", and no test covers a return with two items.

## Suggested screen texts

| Screen | Draft |
|---|---|
| S1 | "You can return items within 30 days after delivery." Next to a blocked item: "Final sale: this item cannot be returned." |
| S2 | "Other: tell us more (at least 10 characters)" |
| S3 | "Add at least one photo of the damage (up to 3)", if the maximum is confirmed |
| S4 | "Item price [amount]. Shipping costs −[amount]. **You get back [amount].** Refund to: card ending 4412" |
| S4, gift card | "Refund to: a new gift card" |
| S5 | "We have received your return request. Your label will arrive by email within 5 minutes." |
| S5, label failed | "We could not create your return label. Try again." Button: "Try again" |

## Test changes

| Test | Expected result |
|---|---|
| T1, extend | Delivered 30 days ago: return can start. |
| T2, replace | "Other" with 0 or 9 characters: Next stays inactive. With 10: Next becomes active. |
| T6, replace | Email with label arrives within 5 minutes. |
| T8 | Remove. |
| New, REQ-04 | Order paid by gift card: refund goes to a new gift card. |
| New, REQ-07 | Label creation fails: customer is told and can try again. A successful retry sends the label. |
| New, REQ-09 | Support starts a return for a customer. Details depend on question 1. |
| New, REQ-02 | Two items: each needs its own reason. |

## Coverage after checking

| Requirement | Screen | Test |
|---|---|---|
| REQ-01 Deadline | S1 wrong | T1 correct, day 30 missing |
| REQ-02 Reason | S2 wrong | T2 wrong |
| REQ-03 Photo | S3 fits, "required" not stated | T3 fits |
| REQ-04 Refund method | S4 card only | T4 card only |
| REQ-05 Refund amount | S4 wrong | T5 fits |
| REQ-06 Label email | S5 wording too early | T6 wrong |
| REQ-07 Label failure | **None** | **None** |
| REQ-08 Final sale | S1 reason unclear | T7 fits |
| REQ-09 Support | **None** | **None** |
| None | S6 | None |
| REQ-10, removed | None, correct | T8 left over |

## Questions to settle first

1. **Is REQ-09 in this release?** If so, does support use the customer screens or its own tool? If not, move it out and record the change. This is the biggest risk to Friday, because it could mean new screens.
2. **Is S6 in this release?** If so, it needs a requirement, a test and a confirmed "3 to 5 days". If not, take it out of the handover.
3. **Which shipping costs are deducted in REQ-05:** the original delivery, the return, or both? S4 and T5 need the same answer.
4. **If the label fails, is the return already registered?** This decides what the error state says and prevents a retry from creating a second return.

**Suggested order:** settle questions 1 to 4, correct S1, S2 and S4, add the missing states, then update the tests. If REQ-09 or REQ-07 cannot be finished by Friday, list it as open in the handover. For REQ-07, also agree who will finish it and when, because without it customers could be stuck without a label.
