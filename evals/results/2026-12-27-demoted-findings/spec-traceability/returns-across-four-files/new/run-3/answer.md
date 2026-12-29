# Returns: do the four files fit together?

**Not yet.** Only REQ-03 (photo of the damage) matches across requirement, screen and test. Three things block Friday's handover:

- **Two requirements have no screen and no test:** REQ-07 (label cannot be created) and REQ-09 (support starts a return).
- **Four screens contradict the requirements:** S1, S2, S4 and S5.
- **Three tests check old rules:** T2, T6 and T8. T2 is the riskiest: it agrees with the outdated S2, so it would pass on a wrong build.

## Decisions I need from you

1. **Is REQ-09 (support starts a return) in this release?** If yes, it needs a design and a test. If support uses an existing tool, name that tool in the requirement. If no, remove it and log the change.
2. **What happens when the label fails (REQ-07)?** Is the return already saved at that point? And if it fails after the customer has left S5, how are they told?
3. **Which shipping costs are deducted (REQ-05)?** The original delivery, the return, or both? Does this also apply to damaged items? Ask legal to check this, and the final sale rule for damaged items, for each market you sell in.
4. **Is S6 (Track return) in scope?** No requirement asks for it, and nothing backs its promise of "3 to 5 days". Write a requirement and a test, or take it out.

## Fix before Friday

### Screens

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 1 | Critical | Missing, REQ-07 | No screen or state says that the label failed or offers another try. | Add an error state to S5: "We couldn't create your label. **Try again**". Finish the text after decision 2. |
| 2 | Critical, if in scope | Missing, REQ-09 | No screen for support. | See decision 1. |
| 3 | Major | S1 | Says "30 days after **ordering**". REQ-01 and CHG-04 say after delivery. Customers could think they are too late when they are not. | "Return within 30 days after delivery." |
| 4 | Major | S2 | Still says "(optional)", although CHG-01 says S2 was updated. REQ-02 requires at least 10 characters. | "Other: tell us more (at least 10 characters)". Check whether `screens.csv` is an old export or S2 was never changed. |
| 5 | Major | S4 | Says shipping is "deducted later". REQ-05 wants the final amount shown before sending. | Show three lines: item price, shipping costs, **You get back [amount]**. |
| 6 | Major | S5 | Says the label "is in your inbox", but it can take 5 minutes (REQ-06) or fail (REQ-07). "On its way" is also wrong: the parcel has not been posted. | "Your return is registered. We'll email your label within 5 minutes." |
| 7 | Major | S1 | Final sale items are greyed out, but no reason is shown. REQ-08 and T7 both expect one. | Add to the item: "Final sale: can't be returned". |
| 8 | Major | S4 | Only shows a refund to a card. REQ-04 sends gift card orders to a new gift card. | Add the variant "Refund to: a new gift card". |

### Tests

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 9 | Major | T2 | Expects Next to stay active with an empty text. That is the rule before CHG-01. | "Choose Other. Empty or 9 characters: Next is inactive. 10 characters: Next is active." |
| 10 | Major | T6 | Allows 15 minutes. CHG-02 made it 5. | "Email with label arrives within 5 minutes." |
| 11 | Major | T8 | Tests Exchange (REQ-10), which CHG-03 removed. | Delete T8. |
| 12 | Major | Missing, REQ-07 | No test. | "Label creation fails: the customer is told and can try again. The second try succeeds: the label email arrives." |
| 13 | Major, if in scope | Missing, REQ-09 | No test. | Write one after decision 1. |
| 14 | Major | T4 | Covers card orders only. | Add: "Order paid by gift card: refund to a new gift card." |

## Smaller points

| # | Level | Where | Problem | Fix |
|---|---|---|---|---|
| 15 | Minor | T1 | Tests days 29 and 31, not the limit itself. | Add: "Delivered 30 days ago: return can start." |
| 16 | Minor | S3 | Does not say that a photo is required, so an inactive Next is unexplained. | "Add at least one photo of the damage (up to 3)". |
| 17 | Minor | S3, REQ-03 | The maximum of 3 photos is only on the screen. | Add it to REQ-03, or remove it. |
| 18 | Minor | S2, REQ-02 | The requirement wants a reason for each item. S2 asks about "this", and no test uses two items. | Show the item name on S2, and test a return with two items. |

## How each requirement stands

| Requirement | Screen or email | Test | Result |
|---|---|---|---|
| REQ-01 30 days | S1: wrong start date | T1: right, limit untested | Fix S1 |
| REQ-02 Reason | S2: old text | T2: old rule | Fix both |
| REQ-03 Photo | S3 | T3 | **Fits**, with minor points |
| REQ-04 Refund method | S4: card only | T4: card only | Add gift card to both |
| REQ-05 Refund amount | S4: no final amount | T5: right | Fix S4 |
| REQ-06 Label email | Email; S5 speaks too early | T6: old time | Fix both |
| REQ-07 Label fails | None | None | **Missing** |
| REQ-08 Final sale | S1: no reason | T7: right | Fix S1 |
| REQ-09 Support | None | None | **Missing** |

**The change log:** all four changes are in the requirements, but none has reached every file.

| Change | Still to update |
|---|---|
| CHG-01 "Other" text required | S2, T2 |
| CHG-02 5 minutes | T6 |
| CHG-03 Exchange removed | T8 |
| CHG-04 Counted from delivery | S1 |

## What this check covers

- **By script:** I ran the `spec-traceability` link check on all four files. 7 of 9 requirements have both a target and a test; REQ-07 and REQ-09 have neither. It also flagged S6 and T8. It proves only that links exist.
- **By reading:** the contradictions in wording and rules come from my own comparison, with the e-commerce additions applied.
- **Not checked:** I had the screen texts, not the designs. Please check that S2 lists "Damaged" as a reason, because S3 and T3 depend on it. The text of the label email is also not in the files; who has it?

**Next step:** answer the four decisions, starting with REQ-07 and REQ-09, since those may need new design work. The other fixes are mostly text and test edits.
