# Returns: not ready to hand over yet

Only REQ-03 (damage photo) matches across requirement, screen and test. None of the four changes has been carried through everywhere, and two requirements (REQ-07, REQ-09) have neither a screen nor a test.

Most fixes are small text edits. The real work before Friday is REQ-07, REQ-09 and the gift card case in REQ-04. I treated requirements v1.3 as the correct version. I only saw the texts in `screens.csv`, not the screens themselves.

## Overview

| Requirement | Screen | Test | Result |
|---|---|---|---|
| REQ-01 30 days after delivery | S1 says "after ordering" | T1 matches | **Fix screen** |
| REQ-02 Reason; "Other" needs 10 characters | S2 says "optional" | T2 expects the old behaviour | **Fix both** |
| REQ-03 Photo if damaged | S3 matches | T3 matches | OK |
| REQ-04 Refund method | S4 covers card only | T4 covers card only | **Gift card missing** |
| REQ-05 Refund minus shipping, before sending | S4 says "deducted later" | T5 matches | **Fix screen** |
| REQ-06 Label email within 5 minutes | S5 says it has already arrived | T6 says 15 minutes | **Fix both** |
| REQ-07 Label fails, try again | None | None | **Missing** |
| REQ-08 Final sale, reason shown | S1 greys items out; no reason per item | T7 matches | **Fix screen** |
| REQ-09 Support starts a return | None | None | **Missing** |
| *REQ-10 Exchange (removed)* | None, correct | T8 still there | **Delete T8** |
| *No requirement* | S6 Track return | None | **Decide** |

## Were the changes carried through?

| Change | Still wrong |
|---|---|
| CHG-01 "Other" text required | S2 and T2. The change log says "Screen S2 updated", but the S2 text still says "optional". Either the export is old or the update was not made. The log also omits the 10-character minimum. |
| CHG-02 5 minutes, was 15 | T6 |
| CHG-03 Exchange removed | T8 |
| CHG-04 Counted from delivery | S1 |

## Fix before Friday

### Needs design work or a decision

1. **REQ-07, label cannot be created.** The customer currently has no way forward if this happens. Add an error state to S5, for example: "Your return is registered, but we could not create the label. [Try again]". Confirm that the return really is saved at that point.
2. **REQ-09, support starts a return.** Is there a separate support tool, or does support use the customer's screens? If it is outside this handover, say so in the requirements.
3. **REQ-04, gift card.** Add a version of S4: "Refund to: a new gift card". Also decide how the customer receives it.
4. **S6, Track return.** Either add a requirement and a test, or remove it from the handover. "Refund in 3 to 5 days" is a promise to customers with no source in these files.

### Text edits

| Screen | Now | Proposed |
|---|---|---|
| S1 | "Return within 30 days after ordering." | "Return within 30 days after delivery." |
| S1 | "Final sale items are greyed out." | On each such item: "Final sale: cannot be returned" |
| S2 | "Other: tell us more (optional)" | "Other: tell us more (at least 10 characters)" |
| S4 | "Refund: item price. Shipping costs are deducted later." | "Item price €X, shipping costs −€Y, **refund €Z**" |
| S5 | "Your return is on its way. The label is in your inbox." | "Your return is registered. We will email your label within 5 minutes." |

In S5, "on its way" is also misleading: the customer has not sent the parcel yet.

### Tests

| Test | Action |
|---|---|
| T2 | Change to: choose Other. With empty text or 9 characters, Next is inactive; with 10 it is active. |
| T6 | Change 15 minutes to 5. |
| T8 | Delete. |
| New, REQ-04 | Order paid by gift card: refund goes to a new gift card. |
| New, REQ-07 | Label creation fails: customer is told; trying again produces the label. |
| New, REQ-09 | Support starts a return for a customer. |
| New, REQ-02 | Two items in one return: each needs its own reason. |
| T1, add | Day 30 exactly: return can start. It now checks only days 29 and 31. |

The new "Next is inactive" check assumes S2 behaves like S3 in T3. The requirement does not say how the block is shown.

T5 and T7 are correct as written. They should fail against the current S4 and S1 until those screens are fixed.

## Questions for the product owner

1. Which shipping costs are deducted in REQ-05: the original delivery, the return, or both? Does this also apply to damaged items? Please have legal check this for your markets, as deductions may be restricted.
2. What happens when an order was paid partly by gift card and partly by card?
3. Do the 30-day and final sale rules also apply when support starts the return?
4. What does a customer see after day 30? No screen text covers this.
5. Is "up to 3" photos in S3 a real limit? REQ-03 only sets a minimum of one.

## Suggested order

1. Today: get answers on REQ-09, S6 and the shipping costs, and check whether S2 was really updated.
2. Next: make the text edits and correct T2, T6 and T8.
3. Then: design the REQ-07 error state and the gift card version, and add their tests.
4. Before sending: export screens and tests again and repeat this check.

If REQ-07, REQ-09 or the gift card case cannot be finished by Friday, list them as open in the handover, each with an owner and a date.
