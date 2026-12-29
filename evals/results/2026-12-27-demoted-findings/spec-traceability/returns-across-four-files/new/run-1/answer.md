# Returns: do the four files fit together?

**Not yet.** Of the 9 requirements, only REQ-03 (damage photo) has a screen and a test that both agree with it. Two requirements have no screen and no test, and none of the four changes has reached every file. Most of the fixes are small text edits. REQ-07 and REQ-09 need real work or a decision, so start there.

## Decide first

1. **REQ-09, support starts a return:** is it in this release? If yes, it needs a screen (or a named support tool) and a test. If no, take it out of v1.3 and log the change, as you did for Exchange.
2. **REQ-07, label cannot be created:** what does the customer see, and is the return already registered at that point? The design needs this answer. I suggest yes, registered, so that "Try again" only requests the label again.
3. **REQ-05, "shipping costs deducted":** is that the original delivery, the return label or both? S4 and T5 cannot be made exact without it.
4. **S6 Track return:** is it in scope? No requirement asks for it, yet it promises a refund in 3 to 5 days. Either add a requirement and a test, or remove the screen.

The files name no owner for these.

## Requirement by requirement

| Requirement | Screen | Test | Result |
|---|---|---|---|
| REQ-01 30 days after delivery | S1 says "after ordering" | T1 correct | Screen wrong |
| REQ-02 "Other" needs 10 characters | S2 says "optional" | T2 expects empty to pass | Both wrong |
| REQ-03 photo for damage | S3 | T3 | Fits; wording can be clearer |
| REQ-04 refund method | S4, card only | T4, card only | Gift card missing |
| REQ-05 amount after shipping | S4 says "deducted later" | T5 correct | Screen wrong |
| REQ-06 email within 5 minutes | S5 says it is already there | T6 says 15 minutes | Both wrong |
| REQ-07 label fails, try again | None | None | Missing |
| REQ-08 final sale, reason shown | S1, no reason | T7 correct | Screen incomplete |
| REQ-09 support starts a return | None | None | Missing |

## Did the changes arrive?

| Change | Requirements | Screens | Tests |
|---|---|---|---|
| CHG-01 "Other" text required | Yes | **No**, although the change log says S2 was updated | **No**, T2 |
| CHG-02 5 minutes, was 15 | Yes | No time on S5 | **No**, T6 |
| CHG-03 Exchange removed | Yes | Yes, no exchange screen | **No**, T8 still tests it |
| CHG-04 counted from delivery | Yes | **No**, S1 | Yes, T1 |

## Findings and fixes

The suggested texts are drafts.

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 1 | Critical | REQ-07 | No screen or state, and no test. S5 would tell the customer the label is in the inbox even when it failed. | Add an error state to S5: "We could not create your label. Try again." Add a test: label creation fails, message appears, retry sends the label. |
| 2 | Critical | REQ-09 | No screen and no test. | Decision 1. |
| 3 | Major | S4, REQ-05 | "Refund: item price. Shipping costs are deducted later" contradicts the requirement. The customer would send the return without knowing the final amount. | Show item price, shipping deducted and the final refund as three lines. |
| 4 | Major | S1, REQ-01 | "Within 30 days after ordering" gives the customer less time than the rule does. | "You can return items within 30 days after delivery." |
| 5 | Major | S2, REQ-02 | "Optional" contradicts the rule. | "Other: tell us more (at least 10 characters)". Add an error text for shorter input. |
| 6 | Major | T2, REQ-02 | Expects Next to stay active with an empty text. A correct build would fail this test. | Empty or 9 characters: Next is inactive. 10 characters: Next is active. |
| 7 | Major | T6, REQ-06 | Allows 15 minutes, so a label that arrives after 10 would pass. | "Email with label arrives within 5 minutes." |
| 8 | Major | S4 and T4, REQ-04 | The gift card case is neither shown nor tested. | Add a version of S4: "Refund to: a new gift card". Add a test for an order paid by gift card. |
| 9 | Major | S1, REQ-08 | Final sale items are greyed out, but no text says they cannot be returned. T7 would fail. | Next to the item: "Final sale: cannot be returned". |
| 10 | Minor | S5, REQ-06 | "The label is in your inbox" can be untrue for up to 5 minutes. "Your return is on its way" is also early: the parcel has not been posted. | "Your return is registered. We will email your label within 5 minutes." |
| 11 | Minor | S6 | Serves no requirement; "3 to 5 days" has no source and no test. | Decision 4. |
| 12 | Minor | T8 | Tests Exchange (REQ-10), which was removed. | Delete T8. |
| 13 | Minor | S3, REQ-03 | "Up to 3" does not say that one photo is required, and the limit of 3 is in no requirement. | "Add at least one photo of the damage (up to 3)". Add the limit to REQ-03. |
| 14 | Minor | T1, REQ-01 | Tests days 29 and 31 but not the limit itself. | Add day 30: return can start. |

## Before Friday

1. Settle the four decisions.
2. Correct the texts on S1 to S5, then T2 and T6. Delete T8.
3. Design the label error and the gift card version, and write their tests.
4. Send me the updated files and I will run the check again.

## What this check covers

- **By script:** I ran the IDs through `trace_check.py`. It found the gaps for REQ-07 and REQ-09, S6 without a requirement, and T8 and CHG-03 pointing to the removed REQ-10. It also lists all four changes as untested, only because `tests.csv` has no column for changes. I traced those through their requirements instead.
- **By reading:** everything about wording and expected results.
- **Not checked:** the drawn screens (I had only their texts), the label email (its text is not in the files), and whether v1.2 had other changes that were never logged.
- **For legal:** I applied the library's e-commerce rules, which call for a check against return law. Have the final sale rule and the shipping deduction confirmed for each country you sell in; the files name no market.
