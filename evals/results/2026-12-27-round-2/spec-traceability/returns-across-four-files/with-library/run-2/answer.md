# Returns: do requirements, screens, tests and changes fit together?

**No, not ready for Friday yet.** The IDs mostly link up: 7 of 9 requirements have both a screen and a test. When you read the content, though, only REQ-03 (damage photo) holds together all the way through.

- **None of the four changes since v1.2 has reached every file.** `changes.md` says S2 was updated, but it still shows the old text.
- **Three screens contradict their requirement:** S1, S2 and S4.
- **Two tests check the old rules:** T2 and T6. T2 would fail a correct build and pass a wrong one.
- **Two requirements have no screen and no test:** REQ-07 (label fails) and REQ-09 (support starts a return).

## Fix before Friday

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | REQ-07 | No screen and no test for a label that cannot be created. S5 tells the customer the label is in their inbox, even if it failed. | Draw the failure state with "Try again", and add a test. |
| 2 | REQ-09 | No screen and no test for support starting a return. | Decide: is it in this release? If yes, add the screen or name the support tool, plus a test. If no, remove it and log the change. |
| 3 | S4 / REQ-05 | The screen says "Refund: item price. Shipping costs are deducted **later**". The requirement says the customer sees the amount with shipping **already deducted**, before sending. The customer would expect too much money. T5 is right, and S4 would fail it. | Show item price, shipping deduction and final refund on S4. |
| 4 | S1 / REQ-01, CHG-04 | The screen says 30 days "after **ordering**". The rule is now 30 days after **delivery**. Customers who still have time may think they are too late. T1 is right. | Change the text on S1. |
| 5 | S2 / REQ-02, CHG-01 | "Other" is still marked "(optional)". It is required, with at least 10 characters. | Change the text and draw the error or inactive state. |
| 6 | T2 / REQ-02, CHG-01 | Expects Next to stay **active** with an empty text. That is the old rule. | Expect Next to be inactive; test 9 and 10 characters. |
| 7 | T6 / REQ-06, CHG-02 | Allows 15 minutes; the limit is now 5. An email after 14 minutes would pass. | Change to 5 minutes. |
| 8 | S1 / REQ-08 | Final sale items are greyed out, but no reason is listed. The requirement and T7 both expect one. | Show the reason next to the item. |
| 9 | T8 / CHG-03 | Tests Exchange (REQ-10), which was removed from this release. | Remove T8 from this release's test set. |

## Smaller gaps

| Where | Problem | Fix |
|---|---|---|
| S4, T4 / REQ-04 | Only the card case is shown and tested. The new gift card case is missing. | Add an S4 variant and a test for gift card orders. |
| S5 / REQ-06 | "The label is in your inbox" can be untrue for up to 5 minutes. "Your return is on its way" is also early, because the customer has not posted the parcel yet. | Change the text (below). |
| S6 | Serves no requirement and has no test, yet it promises a refund "in 3 to 5 days". | Add a requirement with an agreed time and a test, or take S6 out. |
| S3 / REQ-03 | "Up to 3" photos is not in the requirement. The text also does not say that a photo is required. | Add the limit to REQ-03; say "at least one" on S3. |
| T1 / REQ-01 | Tests day 29 and day 31, not day 30. | Add day 30, once you confirm that it counts. |
| REQ-02 | "A reason for **each** item" is not tested, and S2's text shows only one general question. | Add a test with two items; check that S2 handles them. |
| REQ-06 | The label email is part of the flow, but its content is not in the files. | Add the email to the handover, or link to it. |

## Text and tests you can paste

**Screens** (proposed wording)
- **S1:** "Return within 30 days after delivery." On the item: "Final sale: this item can't be returned."
- **S2:** "Other: tell us more (at least 10 characters)"
- **S3:** "Add at least one photo of the damage (up to 3)", if the limit of 3 is confirmed
- **S4:** "Item price [amount] · Shipping costs −[amount] · **Your refund [amount]** · Refund to: card ending 4412"
- **S4, gift card:** "Refund to: a new gift card"
- **S5:** "Your return is registered. We'll email your label within 5 minutes."
- **New, label failed:** "We couldn't create your return label. Please try again." Button: "Try again"

**Tests**
- **T2:** Choose Other. Empty or 9 characters: Next is inactive. 10 characters: Next is active.
- **T6:** Email with label arrives within 5 minutes.
- **New, REQ-04:** Order paid by gift card: refund goes to a new gift card.
- **New, REQ-07:** Label creation fails: the customer is told and can try again. The second try succeeds: the label email arrives.
- **New, REQ-09:** Support starts a return for a customer. Write the expected result once the scope is decided.

## Matrix

| Requirement | Screen | Test | Change | Result |
|---|---|---|---|---|
| REQ-01 30 days after delivery | S1: **contradicts** | T1: OK, day 30 missing | CHG-04: not in S1 | Drift |
| REQ-02 Reason, "Other" text | S2: **contradicts** | T2: **contradicts** | CHG-01: not in S2 or T2 | Drift |
| REQ-03 Damage photo | S3: OK, limit not in requirement | T3: OK | – | OK |
| REQ-04 Refund method | S4: card only | T4: card only | – | Partial |
| REQ-05 Refund amount | S4: **contradicts** | T5: OK | – | Drift |
| REQ-06 Label email | S5: text too early | T6: **old limit** | CHG-02: not in T6 | Drift |
| REQ-07 Label fails | **none** | **none** | – | Missing |
| REQ-08 Final sale | S1: reason missing | T7: OK | – | Drift |
| REQ-09 Support starts return | **none** | **none** | – | Missing |
| REQ-10 Exchange (removed) | none, correct | T8: **left over** | CHG-03: not in tests | Remove T8 |
| No requirement | S6 | none | – | Untraced |

## Questions to settle first

1. **Is REQ-09 in this release**, and does support use its own tool?
2. **Which shipping costs are deducted:** the original delivery, the return label, or both? S4 cannot be finished without this.
3. **Does S6 belong to this release**, and who agreed "3 to 5 days"?
4. **Does day 30 count?** If an order arrives in several parcels, which delivery starts the 30 days?
5. **Can a damaged final sale item be returned?** REQ-08 currently says no.
6. **What happens to the return when the label fails:** is it saved, or must the customer start again?

Please have legal confirm questions 2 and 5 for your markets. Rules on refunding delivery costs and on faulty goods differ by country, and I have not looked them up.

## Suggested order

1. Answer questions 1–3; they decide what has to be drawn.
2. Correct S1, S2, S4 and S5, and draw the label failure state.
3. Correct T2 and T6, remove T8, and add the missing tests.
4. Correct CHG-01 in `changes.md`, or make it true by updating S2. Log any new scope decisions.
5. Run this check again on the updated files before you hand over.

## What I checked

I used the spec-traceability skill with the e-commerce pack: a script checked the ID links, and I compared the content by reading. The script also lists all four changes as "without a test", because `tests.csv` has no column for change IDs. I followed those through their requirement instead.

I only saw the texts in `screens.csv`, not the designs. A state or reason that is drawn but not listed there will look missing here, so check S1, S2 and the label failure state in the design file first.
