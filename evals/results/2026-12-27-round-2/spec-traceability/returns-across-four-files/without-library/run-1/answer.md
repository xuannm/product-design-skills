# Returns handover check: not ready yet

The four files do not fit together. Of the 9 requirements, only REQ-03 (photo) matches across its screen and test. The main cause is that the v1.3 changes reached the requirements but not all the screens and tests. In addition, REQ-07 and REQ-09 have no screen and no test at all.

Most of the fixes are text edits you can make before Friday. Three points need a decision first: support returns, gift cards and shipping costs.

I compared the texts in the four files only. I have not seen the designs themselves, the build or v1.2.

## Fix before Friday

| # | Problem | Evidence | Fix |
|---|---|---|---|
| 1 | **The refund amount is not shown before sending.** The customer sends the return without knowing what they get back. | REQ-05 and T5: amount with shipping deducted, before sending. S4: "Shipping costs are deducted **later**". | Show item price, shipping deduction and refund total on S4. |
| 2 | **There is nothing for a failed label.** S5 always reports success, so the customer waits for an email that never comes. | REQ-07 has no screen and no test. | Add an error state with "Try again", and a test. |
| 3 | **The return period is wrong on screen.** Customers who are still in time may think they are too late. | REQ-01, CHG-04 and T1: 30 days after **delivery**. S1: "after **ordering**". | Correct S1. |
| 4 | **"Other" is still optional on screen and in the test.** The change log says S2 was updated, but the text in screens.csv was not. | REQ-02 and CHG-01: required, at least 10 characters. S2: "(optional)". T2 expects Next to stay **active** with an empty text. | Correct S2 and reverse T2. |
| 5 | **Support returns are not designed.** | REQ-09 has no screen and no test. | Decide: design it, name the existing tool that covers it, or move it out of this release. |
| 6 | **The gift card refund is missing.** | REQ-04: refund goes to a new gift card. S4 shows only "card ending 4412"; T4 covers only card. | Add a gift card version of S4 and a test. |
| 7 | **The email test uses the old limit.** A label that takes 12 minutes would pass and still break the requirement. | REQ-06 and CHG-02: 5 minutes. T6: 15 minutes. | Change T6 to 5 minutes. |
| 8 | **One test covers a removed feature.** | T8 tests REQ-10 (exchange), removed by CHG-03. | Remove T8 from this release. |

## Smaller points

- **S5 promises too much.** "The label is in your inbox" can be untrue for up to 5 minutes. "Your return is on its way" is also early, because the customer still has the parcel.
- **S1 may not show the final sale reason.** REQ-08 and T7 ask for a reason; S1 only mentions greyed-out items. Check that the reason is visible as text, not just through the grey.
- **S6 (Track return) has no requirement and no test.** "Refund in 3 to 5 days" is a promise with no source here. Add a requirement or take the screen out of the handover.
- **S3 says "up to 3" photos.** REQ-03 sets only a minimum of one. Confirm the maximum and add it to the requirement.
- **S2 does not show that a reason is picked per item.** REQ-02 asks for this. Check the design with two items in one return.

## Coverage

| Requirement | Screen | Test | Result |
|---|---|---|---|
| REQ-01 Return period | S1, wrong | T1, correct | Fix screen |
| REQ-02 Reason | S2, wrong | T2, wrong | Fix both |
| REQ-03 Photo | S3, fits | T3, fits | OK; confirm maximum |
| REQ-04 Refund method | S4, card only | T4, card only | Add gift card |
| REQ-05 Refund amount | S4, wrong | T5, correct | Fix screen |
| REQ-06 Label email | S5, wording too early | T6, old limit | Fix both |
| REQ-07 Label fails | None | None | Add both |
| REQ-08 Final sale | S1, reason unclear | T7, correct | Check screen |
| REQ-09 Support return | None | None | Decide scope |
| None | S6 | None | Add requirement or remove |
| REQ-10 (removed) | None | T8 | Remove test |

All four changes are correctly in requirements.md. What was missed: CHG-01 in S2 and T2, CHG-02 in T6, CHG-03 in T8, CHG-04 in S1.

## Suggested screen texts

- **S1:** "You can return items within 30 days after delivery." On a final sale item: "Final sale: this item cannot be returned."
- **S2:** "Other: tell us more (at least 10 characters)"
- **S4:** "Item price [amount] / Shipping costs −[amount] / **Your refund [amount]**"
- **S4, gift card:** "Refund to: a new gift card"
- **S5:** "We have received your return request. You will get an email with your label within 5 minutes."
- **S5, label failed:** "We could not create your label. Please try again." Button: "Try again". If the return itself is already saved at that point, say so.

## Tests to change or add

| Test | Steps and expected result |
|---|---|
| T1, extend | Delivered exactly 30 days ago: return can start. Ordered 35 days ago and delivered 29 days ago: return can start. |
| T2, replace | "Other" with an empty text or 9 characters: Next stays inactive. With 10 characters: Next is active. |
| T6, correct | Email with label arrives within 5 minutes. |
| New, REQ-04 | Order paid by gift card: refund goes to a new gift card, and S4 says so. |
| New, REQ-07 | Label creation fails: customer sees the message and can try again. The second try succeeds, with one return and one label. |
| New, REQ-09 | Support starts a return for a customer. Write this once the scope is decided. |

## Questions to answer first

1. **Is REQ-09 (support returns) in this release?** This is the biggest risk to Friday, because nothing has been designed for it.
2. **Which shipping costs are deducted: the original delivery, the return, or both?** REQ-05 does not say, and S4 cannot be finished without it.
3. **What happens if an order was paid partly by gift card and partly by card?** REQ-04 does not cover it.
4. **Is S6 part of this handover?** If so, who confirms the 3 to 5 days?

**Suggested order:** get answers to 1 and 2 today, then correct S1, S2, S4, T2, T6 and T8. Next, design the failed-label and gift card states and add their tests. If REQ-09 cannot be settled by Friday, hand over with it clearly listed as open or out of scope.
