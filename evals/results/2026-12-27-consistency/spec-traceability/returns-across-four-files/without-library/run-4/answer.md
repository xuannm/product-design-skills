**The four files do not fit together yet, so returns is not ready to hand over.** Four requirements are contradicted by a screen or a test, two have no screen and no test, and two are only partly covered. Only REQ-03 (photo) lines up. Most fixes are text edits. The two missing flows, REQ-07 and REQ-09, are the real risk for Friday.

I treated requirements v1.3 as correct wherever files disagree. I only had the texts in `screens.csv`, not the designs themselves.

## Fix before Friday

| # | Requirement | What clashes | Fix |
|---|---|---|---|
| 1 | REQ-07 Label fails | No screen and no test. The customer has no way to retry. | Design the error state with "Try again", and add a test. |
| 2 | REQ-09 Support starts a return | No screen and no test. | Decide: design it, name the existing support tool that covers it, or move it out of this release. |
| 3 | REQ-05 Refund amount | S4 shows the item price and says shipping is deducted **later**. The requirement and T5 want the amount after shipping, before sending. | Change S4 to show the calculation (text below). |
| 4 | REQ-02 "Other" reason | S2 still says "optional", although CHG-01 says S2 was updated. T2 also expects Next to stay active when the text is empty. | Change S2 and T2. Check whether the S2 update was lost or never exported. |
| 5 | REQ-01 30 days | S1 says "after **ordering**". The requirement, CHG-04 and T1 count from **delivery**. | Change S1. |
| 6 | REQ-06 Label email | T6 still allows 15 minutes; it is now 5 (CHG-02). S5 says the label is already in the inbox, but it may take up to 5 minutes. | Change T6 and S5. |
| 7 | REQ-08 Final sale | S1 says the items are greyed out, but not why they can't be returned. T7 expects a reason. | Add the reason at the item. |
| 8 | REQ-04 Refund method | S4 and T4 cover only cards. The gift card case is missing. | Add an S4 variant and a test. |
| 9 | REQ-10 Exchange | Removed by CHG-03, but T8 still tests it. | Remove T8 from this release. |

## Suggested texts

- **S1:** "You can return items within 30 days after delivery."
- **S1, at a final sale item:** "Final sale: this item can't be returned."
- **S2:** "Other: tell us more (at least 10 characters)"
- **S4:** "Item price [amount], shipping costs −[amount], **your refund [amount]**"
- **S4, gift card:** "Refund to: a new gift card"
- **S5:** "We've received your return request. We'll email your label within 5 minutes." The current "Your return is on its way" sounds as if the parcel has already been sent.
- **Label error (new):** "We couldn't create your return label. Try again." Also say whether the return itself was saved.

## Tests to change or add

- **T2, replace:** choose Other. With empty text or 9 characters, Next stays inactive. With 10 characters, Next is active.
- **T6, change:** the email arrives within 5 minutes.
- **T8, remove.**
- **New, REQ-04:** order paid by gift card, refund goes to a new gift card.
- **New, REQ-07:** label creation fails, the customer is told, and a retry succeeds. Also test a retry that fails again.
- **New, REQ-09:** support starts a return for a customer (if it stays in scope).
- **Worth adding, REQ-01:** exactly 30 days after delivery. T1 tests only days 29 and 31.

## Coverage

| Requirement | Screen | Test | Status |
|---|---|---|---|
| REQ-01 | S1, wrong | T1, correct | Conflict |
| REQ-02 | S2, wrong | T2, wrong | Conflict |
| REQ-03 | S3 | T3 | Fits |
| REQ-04 | S4, card only | T4, card only | Partial |
| REQ-05 | S4, wrong | T5, correct | Conflict |
| REQ-06 | S5, misleading | T6, wrong | Conflict |
| REQ-07 | None | None | Missing |
| REQ-08 | S1, no reason | T7, correct | Partial |
| REQ-09 | None | None | Missing |

All four changes made it into the requirements. None of them is carried through everywhere:

- **CHG-01:** missing in S2 and T2
- **CHG-02:** missing in T6
- **CHG-03:** T8 left over
- **CHG-04:** missing in S1

## Questions for you

1. **Is REQ-09 in this release?** If it is, does the 30-day limit also apply when support starts the return?
2. **Is S6 "Track return" in scope?** It has no requirement, test or change entry, yet it promises a refund in "3 to 5 days". Either add a requirement and confirm that period, or take S6 out.
3. **Which shipping costs are deducted: the original delivery, the return, or both?** Does this also apply to damaged items? REQ-05 doesn't say. Have legal check it for the countries you sell in, because consumer law may limit what you can deduct.
4. **Where does "up to 3" photos on S3 come from?** REQ-03 sets only a minimum of one. If 3 is the limit, add it to the requirement. S3 could also say that a photo is required.
5. **How does S2 handle several items?** REQ-02 asks for a reason per item, but the text "returning this" doesn't show how that works.

## Suggested order

1. Settle questions 1 to 3 today, because they decide how much design work is left.
2. Design the label error state, and the support flow if it stays.
3. Correct S1, S2, S4 and S5, then the tests.
4. Compare the four files once more before handing over.

If REQ-07 or REQ-09 can't be finished by Friday, hand over with them listed as open, each with an owner and a date.
