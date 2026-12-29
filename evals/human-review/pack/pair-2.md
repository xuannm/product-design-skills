# Pair 2

## Request

> We hand over returns on Friday. Check that requirements, screens, tests and changes fit together.
> 
> Input files: requirements.md, screens.csv, tests.csv, changes.md

## Material

**changes.md**

````
# Changes since v1.2
- CHG-01 REQ-02: the text for "Other" is now required (was optional). Screen S2 updated.
- CHG-02 REQ-06: 5 minutes (was 15).
- CHG-03 REQ-10 Exchange: removed from this release.
- CHG-04 REQ-01: counted from delivery (was from the order date).
````

**requirements.md**

````
# Returns, requirements v1.3
- REQ-01 A customer can start a return within 30 days after delivery.
- REQ-02 The customer picks a reason for each item. "Other" needs a text of at least 10 characters.
- REQ-03 For a damaged item the customer adds at least one photo.
- REQ-04 The refund goes to the payment method of the order. For gift cards it goes to a new gift card.
- REQ-05 The customer sees the refund amount, shipping costs deducted, before sending the return.
- REQ-06 After sending, an email with the return label arrives within 5 minutes.
- REQ-07 If the label cannot be created, the customer is told and can try again.
- REQ-08 Items marked "final sale" cannot be returned; the reason is shown.
- REQ-09 Support can start a return for a customer.
````

**screens.csv**

````
id,name,texts on the screen,serves
S1,Choose items,"Return within 30 days after ordering. Final sale items are greyed out.",REQ-01 REQ-08
S2,Reason,"Why are you returning this? Other: tell us more (optional)",REQ-02
S3,Photo,"Add a photo of the damage (up to 3)",REQ-03
S4,Summary,"Refund: item price. Shipping costs are deducted later. Refund to: card ending 4412",REQ-04 REQ-05
S5,Sent,"Your return is on its way. The label is in your inbox.",REQ-06
S6,Track return,"Received. Refund in 3 to 5 days.",
````

**tests.csv**

````
id,covers,steps and expected result
T1,REQ-01,"Order delivered 29 days ago: return can start. 31 days ago: it cannot."
T2,REQ-02,"Choose Other, leave the text empty: Next stays active."
T3,REQ-03,"Choose Damaged, add no photo: Next stays inactive."
T4,REQ-04,"Order paid by card: refund to the same card."
T5,REQ-05,"Summary shows item price minus shipping costs."
T6,REQ-06,"Email with label arrives within 15 minutes."
T7,REQ-08,"Final sale item: cannot be selected, reason is shown."
T8,REQ-10,"Exchange for another size."
````

---

## Report 1

**No, not yet.** Only 1 of the 9 requirements (REQ-03, photo) agrees across all the files. Two have no screen and no test, and the other six have a mismatch or a gap. None of the four changes was carried through to every file, and the change log says S2 was updated when it was not.

Most fixes are one line of text. Four points need a decision from you before Friday (listed below).

#### Fix before handover

| # | Where | Problem | Fix |
|---|---|---|---|
| 1 | REQ-07 (label cannot be created) | No screen and no test. The only end screen, S5, always says the label was sent, so a customer whose label failed would be told the opposite. | Draw the failure state with "Try again", and add a test. |
| 2 | REQ-05, S4, T5 (refund amount) | The requirement and T5 want the amount **with shipping already deducted**. S4 shows the item price and says shipping is "deducted later". The customer sends the return expecting too much money. | S4: "Refund: [amount]. Item price [x] minus shipping [y]." T5 is right; keep it. |
| 3 | REQ-02, CHG-01, S2, T2 ("Other" text) | The text is now required, at least 10 characters. S2 still says "(optional)" although CHG-01 says it was updated. T2 still expects Next to stay active when the text is empty, so it would pass the old behaviour and fail a correct build. | S2: "Other: tell us more (at least 10 characters)". T2: empty or 9 characters, Next inactive; 10 characters, Next active. |
| 4 | REQ-01, CHG-04, S1 (30 days) | The period now counts from **delivery**. S1 still says "after ordering", so customers may think they are too late when they are not. T1 has the right rule but does not check this text. | S1: "Return within 30 days after delivery." |
| 5 | REQ-04, S4, T4 (gift card) | Only card payment is drawn and tested. The rule that a gift card order is refunded to a new gift card has neither. | Add an S4 variant, "Refund to: a new gift card", and a test. |
| 6 | REQ-06, CHG-02, T6 (label email) | The limit is now 5 minutes. T6 still accepts 15, so an email after 12 minutes would pass. | T6: "within 5 minutes". |
| 7 | REQ-09 (support starts a return) | No screen and no test. | Decision 2 below. |
| 8 | T8, CHG-03 (exchange) | T8 tests REQ-10, which was removed from this release. | Delete T8 or move it to a later release. |

#### Smaller points

- **S6 Track return** names no requirement and has no test. Its "Refund in 3 to 5 days" is a promise nobody has specified (decision 3).
- **S5** says "Your return is on its way", but the customer has not posted anything yet. It also says the label "is in your inbox", though the email may take 5 minutes. Suggested: "Return registered. We will email your label within 5 minutes."
- **S1, REQ-08:** the screen says final sale items are greyed out, but not clearly why they cannot be chosen. Suggested on the item: "Final sale: cannot be returned". T7 already expects a reason.
- **S2, REQ-02** asks for a reason *for each item*; S2 asks about "this". Check that the design handles two items with different reasons, and add a test.
- **S3** does not say that a photo is required, although T3 blocks Next without one. Its limit of 3 photos is not in the requirements. Suggested: "Add 1 to 3 photos of the damage", with the limit added to REQ-03.
- **T1** skips day 30 itself. Add it. Also use an order placed more than 30 days ago but delivered less than 30 days ago; that proves the count starts at delivery.
- **The label email** is part of this flow, but its content is not in the files.

#### Full picture

| Requirement | Screen | Test | Change carried through? | Result |
|---|---|---|---|---|
| REQ-01 30 days | S1: old rule | T1: correct, day 30 missing | CHG-04: not in S1 | Mismatch |
| REQ-02 Reason | S2: old rule | T2: old rule | CHG-01: not in S2 or T2 | Mismatch |
| REQ-03 Photo | S3 | T3 | – | Fits; wording above |
| REQ-04 Refund method | S4: card only | T4: card only | – | Half covered |
| REQ-05 Refund amount | S4: contradicts it | T5: correct | – | Mismatch |
| REQ-06 Label email | S5: wording | T6: old limit | CHG-02: not in T6 | Mismatch |
| REQ-07 Label fails | none | none | – | **Missing** |
| REQ-08 Final sale | S1: reason unclear | T7: correct | – | Partly |
| REQ-09 Support | none | none | – | **Missing** |
| REQ-10 Exchange (removed) | none, correct | T8: left over | CHG-03: not in tests | Remove T8 |

By links alone, 7 of 9 requirements have both a screen and a test. That number looks better than the content is.

#### Decisions I need from you

1. **Which shipping costs are deducted (REQ-05)?** The original delivery, the return label, or both? The requirement does not say, and S4 and T5 depend on it.
2. **Is REQ-09 in this release?** If support uses another tool, name it in the requirement and add a test there. If not, move the requirement out and log the change.
3. **Does S6 ship?** If yes, it needs a requirement (statuses, the 3 to 5 days, and what they count from) and a test. If not, take it out of the handover.
4. **What happens to the return when the label fails (REQ-07)?** Is it saved, so that the customer only retries the label, or must they send it again? This decides the message.

#### Suggested order until Friday

1. Take the four decisions today.
2. Correct the texts on S1, S2, S4 and S5, and tests T2 and T6; remove T8.
3. Draw the label failure and the gift card variant, and write their tests.
4. Correct the CHG-01 entry, log the new changes, then compare the files once more.

If time runs short, items 1 to 5 matter most: they affect the customer's money, right to return, or ability to finish.

#### What I did not check

I had the screen texts as a list, not the designs or a build, so layout, button states and undrawn error states are unchecked. "S2 was not updated" is based on that list: if `screens.csv` is an old export, check S2 in the design file first.

Ask legal whether you may deduct the original delivery cost, and whether "final sale" can also exclude damaged items. Both can depend on the country.

---

## Report 2

The four files do not fit together. Of the 9 requirements, only REQ-03 (photo) matches across its screen and test. The main cause is that the v1.3 changes reached the requirements but not all the screens and tests. In addition, REQ-07 and REQ-09 have no screen and no test at all.

Most of the fixes are text edits you can make before Friday. Three points need a decision first: support returns, gift cards and shipping costs.

I compared the texts in the four files only. I have not seen the designs themselves, the build or v1.2.

#### Fix before Friday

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

#### Smaller points

- **S5 promises too much.** "The label is in your inbox" can be untrue for up to 5 minutes. "Your return is on its way" is also early, because the customer still has the parcel.
- **S1 may not show the final sale reason.** REQ-08 and T7 ask for a reason; S1 only mentions greyed-out items. Check that the reason is visible as text, not just through the grey.
- **S6 (Track return) has no requirement and no test.** "Refund in 3 to 5 days" is a promise with no source here. Add a requirement or take the screen out of the handover.
- **S3 says "up to 3" photos.** REQ-03 sets only a minimum of one. Confirm the maximum and add it to the requirement.
- **S2 does not show that a reason is picked per item.** REQ-02 asks for this. Check the design with two items in one return.

#### Coverage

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

#### Suggested screen texts

- **S1:** "You can return items within 30 days after delivery." On a final sale item: "Final sale: this item cannot be returned."
- **S2:** "Other: tell us more (at least 10 characters)"
- **S4:** "Item price [amount] / Shipping costs −[amount] / **Your refund [amount]**"
- **S4, gift card:** "Refund to: a new gift card"
- **S5:** "We have received your return request. You will get an email with your label within 5 minutes."
- **S5, label failed:** "We could not create your label. Please try again." Button: "Try again". If the return itself is already saved at that point, say so.

#### Tests to change or add

| Test | Steps and expected result |
|---|---|
| T1, extend | Delivered exactly 30 days ago: return can start. Ordered 35 days ago and delivered 29 days ago: return can start. |
| T2, replace | "Other" with an empty text or 9 characters: Next stays inactive. With 10 characters: Next is active. |
| T6, correct | Email with label arrives within 5 minutes. |
| New, REQ-04 | Order paid by gift card: refund goes to a new gift card, and S4 says so. |
| New, REQ-07 | Label creation fails: customer sees the message and can try again. The second try succeeds, with one return and one label. |
| New, REQ-09 | Support starts a return for a customer. Write this once the scope is decided. |

#### Questions to answer first

1. **Is REQ-09 (support returns) in this release?** This is the biggest risk to Friday, because nothing has been designed for it.
2. **Which shipping costs are deducted: the original delivery, the return, or both?** REQ-05 does not say, and S4 cannot be finished without it.
3. **What happens if an order was paid partly by gift card and partly by card?** REQ-04 does not cover it.
4. **Is S6 part of this handover?** If so, who confirms the 3 to 5 days?

**Suggested order:** get answers to 1 and 2 today, then correct S1, S2, S4, T2, T6 and T8. Next, design the failed-label and gift card states and add their tests. If REQ-09 cannot be settled by Friday, hand over with it clearly listed as open or out of scope.
