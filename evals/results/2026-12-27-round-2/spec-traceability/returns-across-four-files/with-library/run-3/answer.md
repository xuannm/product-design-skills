# Returns v1.3: do requirements, screens, tests and changes fit?

**No, not yet.** On paper, 7 of 9 requirements have both a screen and a test. When you read the content, only **REQ-03 (damage photo)** matches all the way through. Three of the four changes did not reach every file, two requirements have no screen or test, and the summary screen contradicts the refund rule.

## Fix before Friday

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | REQ-07, label cannot be created | No screen and no test. S5 only covers success, so a customer whose label fails is still told it is in their inbox. | Draw the failure state with a "Try again" action. Add tests for failure, a successful retry and a repeated failure. |
| 2 | REQ-09, support starts a return | No screen and no test. | Decide: is it in this release? If yes, name the tool or screen support uses and add a test. If no, remove it and log the change. |
| 3 | REQ-05 and S4, refund amount | The customer must see the amount with shipping already deducted. S4 shows "Refund: item price. Shipping costs are deducted later." T5 follows the requirement, so S4 as written would fail it. | Show item price, shipping deduction and final refund on S4. Remove "deducted later". |
| 4 | REQ-01, CHG-04 and S1, return period | The period now counts from **delivery**. S1 still says "within 30 days after **ordering**", which tells customers they have less time than they do. T1 is already correct. | S1: "You can return items within 30 days after delivery." |
| 5 | REQ-02, CHG-01, S2 and T2, "Other" text | The text is now required, at least 10 characters. S2 still says "(optional)", although CHG-01 says S2 was updated. T2 expects Next to stay **active** with an empty text, so it would pass the wrong behaviour. | S2: "Other: tell us more (at least 10 characters)". T2: empty or 9 characters, Next stays inactive; 10 characters, Next becomes active. |
| 6 | REQ-06, CHG-02 and T6, label email | The limit is now **5** minutes. T6 still accepts **15**, so an email after 12 minutes would pass. | Change T6 to 5 minutes. |
| 7 | REQ-04, gift cards | The refund must go to a new gift card. S4 shows only a bank card, and T4 tests only a card. | Add the gift card version of S4 and a test for it. |

## Smaller corrections

| # | Where | Problem | Fix |
|---|---|---|---|
| 8 | T8 and CHG-03 | T8 still tests Exchange (REQ-10), which was removed from this release. | Retire T8. The mention in CHG-03 is correct history; keep it. |
| 9 | S6, Track return | It serves no requirement and has no test. It also promises a "Refund in 3 to 5 days" that no requirement supports. | Add a requirement with an agreed refund time, or take S6 out of this release. |
| 10 | REQ-08 and S1 | S1 says final sale items are greyed out, but not clearly why. REQ-08 and T7 expect the reason. | Add "Final sale items cannot be returned" at the item. |
| 11 | S5, Sent | "Your return is on its way" appears before the customer has posted anything. "The label is in your inbox" may be untrue for up to 5 minutes. | "Return request sent. We'll email your label within 5 minutes." |
| 12 | Label email | It is part of the flow, but its content is not in the files. | Add the email to the screen list and link it to REQ-06. |

## Did each change arrive everywhere?

| Change | Requirements | Screen | Test |
|---|---|---|---|
| CHG-01 "Other" text required | Yes | **No**, S2 | **No**, T2 |
| CHG-02 5 minutes | Yes | No time shown on S5 | **No**, T6 |
| CHG-03 Exchange removed | Yes | Yes, no exchange screen listed | **No**, T8 remains |
| CHG-04 Counted from delivery | Yes | **No**, S1 | Yes, T1 |

No test names a change ID. Adding the IDs would make this check easier next time.

## Full matrix

| Requirement | Screen | Test | Result |
|---|---|---|---|
| REQ-01 Return period | S1 | T1 | Screen contradicts |
| REQ-02 Reason | S2 | T2 | Screen and test contradict |
| REQ-03 Damage photo | S3 | T3 | **OK** |
| REQ-04 Refund method | S4 | T4 | Gift card missing in both |
| REQ-05 Refund amount | S4 | T5 | Screen contradicts |
| REQ-06 Label email | S5 | T6 | Test contradicts |
| REQ-07 Label failure | None | None | Missing |
| REQ-08 Final sale | S1 | T7 | Reason unclear on screen |
| REQ-09 Support | None | None | Missing |
| None | S6 | None | No requirement |
| REQ-10 (removed) | None | T8 | Retire the test |

Useful extra tests: day 30 exactly for REQ-01 (T1 covers only days 29 and 31), and different reasons for two items in one return for REQ-02.

## Questions to settle

1. **Is REQ-09 in this release?** It decides whether you need another design before Friday.
2. **Which shipping costs are deducted:** the original delivery, the return, or both? REQ-05 does not say, and S4 cannot be finished without it. Ask legal too: withdrawal and refund rules differ by market, and some limit what a shop may deduct.
3. **Is S2 really updated in the design?** If so, `screens.csv` is an old export, and S1 and S4 should be rechecked as well.
4. **What happens to an order paid partly by gift card and partly by card?** REQ-04 does not cover it.

## Suggested order

1. Answer questions 1 to 3 today.
2. Correct the texts on S1, S2, S4 and S5, and tests T2, T6 and T8. These are small edits.
3. Design the label failure state and the gift card version, then write their tests.
4. Export the screens again and repeat this check before handover.

If time runs out, hand over with items 1, 2 and 7 listed as open, each with an owner and a date.

## What I checked

I checked the ID links with a script and compared the wording by hand, with e-commerce additions applied. I saw only the screen texts in the CSV, not the designs, so layout, button states and any undocumented screens are unchecked. The requirements do not mark which items are mandatory; I treated all nine as mandatory. This is not a legal review.
