**Returns is not ready to hand over yet.** Only REQ-03 (damage photo) fits together across all files. Three screens contradict the requirements, three tests are out of date, and two requirements have neither a screen nor a test. Most fixes are text edits; REQ-07 and REQ-09 need real design work or a scope decision.

I compared the four files only. I have not seen the screen designs or the build.

## Fix before Friday

### Contradictions

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | S1, REQ-01, CHG-04 | The screen counts 30 days from **ordering**; the requirement counts from **delivery**. Customers may think they are too late when they are not. | "You can return items within 30 days after delivery." |
| 2 | S2, REQ-02, CHG-01 | The "Other" text is still marked **optional**, although the change log says S2 was updated. The 10-character minimum is not shown either. | "Other: tell us more (at least 10 characters)" |
| 3 | T2, REQ-02 | The test expects Next to stay **active** when the text is empty. That is the old rule, so a correct build would fail. | Expect Next inactive at 0 and 9 characters, active at 10. |
| 4 | S4, REQ-05 | The screen shows the item price and says shipping is deducted **later**. The customer must see the final amount before sending. T5 is correct and would fail on this screen. | Show item price, minus shipping costs, and the resulting refund. |
| 5 | T6, REQ-06, CHG-02 | The test allows **15 minutes**; the limit is now 5. A label that arrives too late would pass. | Change to 5 minutes. |
| 6 | T8, CHG-03 | Tests REQ-10 Exchange, which was removed from this release. | Remove T8 from this release. |

### Gaps

| # | Requirement | What is missing | What to add |
|---|---|---|---|
| 7 | REQ-07 Label cannot be created | No screen, no test. S5 has only the success text, so a customer without a label could be told it is in their inbox. | An error state with "Try again", plus tests for a failed label and a successful retry. |
| 8 | REQ-09 Support starts a return | No screen, no test. | A support flow and test, or a note that it is handled in another tool or moved out of this release. |
| 9 | REQ-04 Gift card | S4 shows only a card, and T4 tests only a card. | An S4 variant, "Refund to: a new gift card", and a test. |
| 10 | REQ-08 Final sale | S1 says these items are greyed out, but no reason text is listed. T7 expects a reason. | Next to the item: "Final sale: cannot be returned." |

## Smaller points

- **S5 wording:** "Your return is on its way" sounds as if the parcel has already been shipped, and the label can take up to 5 minutes. Suggestion: "Your return is registered. We'll email your label within 5 minutes."
- **S6 Track return:** it has no requirement and no test, and "3 to 5 days" has no source in these files. Add a requirement or take the screen out.
- **S3 "up to 3" photos:** the maximum is not in REQ-03. Add it there, and test it. The screen could also say that one photo is required.
- **T1:** add day 30 itself. The test covers only days 29 and 31.

## Coverage by requirement

| Requirement | Screen | Test | Change log |
|---|---|---|---|
| REQ-01 | S1 contradicts | T1 fits; day 30 missing | CHG-04 not applied to S1 |
| REQ-02 | S2 contradicts | T2 contradicts | CHG-01 not applied to S2 or T2 |
| REQ-03 | S3 fits | T3 fits | – |
| REQ-04 | S4 card only | T4 card only | – |
| REQ-05 | S4 contradicts | T5 fits | – |
| REQ-06 | S5 wording misleading | T6 contradicts | CHG-02 not applied to T6 |
| REQ-07 | **None** | **None** | – |
| REQ-08 | S1 reason missing | T7 fits | – |
| REQ-09 | **None** | **None** | – |
| REQ-10 (removed) | None, correct | T8 left over | CHG-03 not applied to T8 |

The requirements file itself reflects all four changes. The leftovers are in the screens and tests.

## Decisions I need from you

1. **Is REQ-09 (support) in this release?** If so, it is probably the largest open item. Does support follow the same 30-day and final-sale rules?
2. **Which shipping costs are deducted in REQ-05:** the original delivery, the return, or both? The S4 text depends on this. Have the deduction and the final-sale rule checked legally for your markets; some, such as the EU, limit both for online orders.
3. **Does S6 belong in this release?** If so, who confirms "3 to 5 days"?
4. **What happens if an order was paid partly by gift card and partly by card?** REQ-04 does not say.

## Suggested order

1. Settle questions 1 and 2 today, because they decide how much work is left.
2. Correct the texts on S1, S2, S4 and S5, and update T2, T6 and T8.
3. Design the label error state and the gift card variant, and write their tests.
4. Compare the four files once more before handover.

If REQ-07 or REQ-09 cannot be finished by Friday, list it in the handover as open, with an owner and a date. I would not release without REQ-07: a customer whose label fails would have no way forward.
