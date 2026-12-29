**No, they don't fit together yet.** Only REQ-03 (damage photo) agrees across requirement, screen and test. Three of the four changes have not reached every file, and two requirements have no screen and no test. Most fixes are small text edits. REQ-07 and REQ-09 need design work or a scope decision before Friday.

I compared the four files only. I have not seen the designs or the build.

## Fix before handover

**Missing completely**

1. **REQ-07, label cannot be created:** there is no screen and no test. S5 only covers success, so a customer whose label fails would still read "The label is in your inbox." Design the error state with a retry, and add a test.
2. **REQ-09, support starts a return:** there is no screen and no test. If support uses a separate tool, write that down and name the owner. Otherwise design it or move it out of this release.

**Contradictions**

3. **REQ-05, refund amount (S4):** the customer must see the amount with shipping deducted *before* sending. S4 shows the item price and says shipping is "deducted later". T5 is right, so S4 would fail it. Show item price, shipping deduction and total refund.
4. **REQ-02, "Other" text (S2 and T2):** the text is now required, with at least 10 characters. S2 still says "(optional)", although CHG-01 says the screen was updated. T2 expects Next to stay active when the text is empty, so **the test would pass the wrong behaviour**. Correct both, and check whether the updated S2 was ever exported.
5. **REQ-01, 30 days (S1):** S1 says "after ordering", but CHG-04 changed this to after delivery. Customers would think they have less time than they do. T1 is already correct.
6. **REQ-06, label email (T6):** T6 still allows 15 minutes, but CHG-02 made it 5. An email after 12 minutes would wrongly pass.
7. **REQ-08, final sale (S1):** items are greyed out, but no reason is shown. T7 expects a reason, so S1 would fail it.

**Half covered or left over**

8. **REQ-04, gift cards:** S4 only shows "card ending 4412", and T4 only tests cards. Add the "new gift card" version of S4 and a test.
9. **T8, exchange:** it tests REQ-10, which CHG-03 removed from this release. Delete or park the test.

## Coverage

| Requirement | Screen | Test | Status |
|---|---|---|---|
| REQ-01 30 days | S1 wrong | T1 OK | Fix S1 |
| REQ-02 Reason | S2 wrong | T2 wrong | Fix both |
| REQ-03 Photo | S3 OK | T3 OK | Fits |
| REQ-04 Refund method | S4 card only | T4 card only | Add gift card |
| REQ-05 Refund amount | S4 wrong | T5 OK | Fix S4 |
| REQ-06 Label email | S5 wording, see below | T6 wrong | Fix T6 |
| REQ-07 Label fails | None | None | **Missing** |
| REQ-08 Final sale | S1 has no reason | T7 OK | Fix S1 |
| REQ-09 Support | None | None | **Missing** |
| REQ-10 Exchange (removed) | None | T8 left over | Remove T8 |
| No requirement | S6 | None | Decide |

## Suggested replacements

| Where | Now | Suggested |
|---|---|---|
| S1 | Return within 30 days after ordering. | Return within 30 days after delivery. |
| S1, on the item | Greyed out only | Final sale: this item can't be returned. |
| S2 | Other: tell us more (optional) | Other: tell us more (at least 10 characters) |
| S4 | Refund: item price. Shipping costs are deducted later. | Item price [x]. Shipping costs −[y]. Your refund: [z]. |
| S4, gift card | Missing | Refund to: a new gift card |
| S5 | Your return is on its way. The label is in your inbox. | Return registered. We'll email your label within 5 minutes. |
| New, label fails | Missing | We couldn't create your label. Your return is saved. [Try again] |
| T2 | Text empty: Next stays active. | Empty or 9 characters: Next inactive. 10 characters: Next active. |
| T6 | Within 15 minutes | Within 5 minutes |

- **S5:** the current text is too early. The parcel has not been sent yet, and the email may take up to 5 minutes.
- **Label error:** "Your return is saved" is my assumption. Check it with development.

**New tests needed:**
- Gift card order: refund goes to a new gift card.
- Label creation fails: the customer is told, and trying again works.
- Support starts a return for a customer, if this stays in scope.

## Smaller points, can follow after Friday

- **T1** skips day 30 itself. Add it, because that is where errors are likely.
- **S3** says "up to 3" photos, but REQ-03 sets no maximum. Add the limit to the requirement or remove it. The screen could also say that one photo is required.
- **REQ-02** asks for a reason *for each item*, while S2 says "this". Check that the design handles several items, and add a test.
- **The 10-character minimum** is in REQ-02 but not in the change log. If it is new in v1.3, add it to CHG-01.

## Questions to settle

1. **Is REQ-09 in this release?** If so, where does support do it?
2. **Is S6 (Track return) in this release?** It has no requirement or test, yet it promises a "Refund in 3 to 5 days". Someone must confirm that promise, or the screen should come out.
3. **Which shipping costs are deducted in REQ-05: the original delivery, the return, or both?** Does this also apply to damaged items? S4 cannot be finished without this. Have legal check the answer for the countries you sell in, because consumer rules may limit such deductions.

## Order of work

1. Answer the three questions.
2. Correct S1, S2, S4 and S5, and design the label error and gift card versions.
3. Correct T2 and T6, remove T8, and add the new tests.
4. Compare all four files once more before you send them.

If REQ-07 or REQ-09 cannot be ready by Friday, list it as open in the handover so that development does not assume it is covered.
