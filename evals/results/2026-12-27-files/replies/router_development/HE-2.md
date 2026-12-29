Eight things have to change before Monday. The worst is in 04: the blue button, where Priya expects Approve, says "Reject all". This is my expert reading of the screens, not a test with users.

## Before Monday

**1. 04, dialog buttons: she will reject orders she meant to approve.**
In 01 and 02 the blue button on the right is Approve. In 04 that place and colour belong to "Reject all", and Approve is the pale one.
→ Blue, right: "Approve 3 orders". Pale, left: "Cancel". Remove "Reject all"; she pressed Approve, so rejecting doesn't belong here.

**2. 02 and 03, oat drink: cases or bottles?**
02 says 24 × "case of 6" at £8.40. The panel in 03 says "24 bottles" for the same £201.60. That is 144 bottles or 24. If she "corrects" it, she orders the wrong amount.
→ In 03 use the unit from 02: "cases of 6".

**3. 01 and 02, delivery date of PO-2291: 4 March or 3 April?**
The list says 04/03/2027, the order says Apr 3, 2027. Day and month have most likely been swapped.
→ One format everywhere, with the month as a word: "4 Mar 2027". Also in "created … on Feb 26, 2027". Ask the developers to check that the data itself isn't swapped.

**4. 01 and 04, PO-2302: an order on hold can be ticked, then silently disappears.**
The bar says "4 selected · £3,222.25". The dialog says 3 orders, £2,844.75, without a word about the missing one.
→ Either no checkbox on orders that can't be approved (PO-2302, PO-2305, and PO-2295, which has no price yet), or a line in the dialog: "PO-2302 is on hold and will not be approved." The first is simpler.

**5. 03, "Save changes" looks switched off.**
She has changed the lentils from 12 to 30 and the total has moved to £1,487.10, but the button is grey on grey. She will think the change isn't allowed, or leave without saving.
→ Draw it blue as soon as something has changed. Keep the grey version for "nothing changed yet".

**6. 05, message at the bottom: wrong number and no Undo.**
It says "4 orders approved"; three were (PO-2291, PO-2294, PO-2297). And 04 promised ten minutes to undo, but there is no way to do it.
→ "3 orders approved · Undo". Since the message goes away, Undo also needs a lasting place, for example on the order page until the time is up.

**7. 04, text: "by email straight away" and "undo for 10 minutes" contradict each other.**
What happens to an email that has already reached the supplier?
→ This needs a decision, because it changes what gets built. The clean solution is to send the emails after ten minutes: "Suppliers get the orders in 10 minutes. Until then you can undo this."

**8. 01, 04 and 05, status dot: On hold is green, like Approved.**
Someone scanning the column takes PO-2302 and PO-2305 for done.
→ Give On hold its own colour and, better still, its own symbol.

## Small, quick to fix in the same pass

- **01, sorting:** the arrow says sorted by delivery, but PO-2298 (15/03) stands above PO-2300 (12/03).
- **01, PO-2298, Created by:** "usr_8841" instead of a name. Show the name, or "Former user" if the account is gone.
- **05, menu:** the badge still says 8, while the filter says "Awaiting 5".
- **05, PO-2302:** still ticked, but the bar with Clear and Approve is gone.
- **03, total:** the five lines add up to £1,505.10, the total says £1,487.10. The £18.00 credit for returned crates is missing. Show it as a line that can't be edited.

## Can wait

- **01, list:** Priya approves for four restaurants, but the list doesn't say which one an order is for. That only appears in 02 ("Marlowe Street kitchen"). A "Deliver to" column would save her from opening orders.
- **01, filters:** the order with "Quote pending" belongs to no filter, so 8 + 2 + 2 makes 12, not 13.

## Not in the set, and developers will ask

- What happens after Reject in 02? Is there a reason field, and is Maya told?
- Does Approve in 02 open the same dialog as in 04?
- What does she see if one of the three orders can't be approved, or the email to a supplier fails?
- When she changes a quantity, does the person who created the order get told?

## Keep

The dialog lists each order with supplier and amount before anything is sent. The new total appears while she edits. Totals are right-aligned and easy to compare.
