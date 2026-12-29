Six things have to change before Monday. With the screens as they are, Priya can reject orders she meant to approve, order six times the oat drink she wants, or plan for the wrong delivery date.

## Change before Monday

**1. 04, dialog buttons: the highlighted one rejects everything.**
Priya pressed a blue Approve in 01. The blue button in the dialog is "Reject all", bottom right, where she expects to confirm. One quick click rejects three orders worth £2,844.75.
→ Blue button on the right: "Approve 3 orders". Left button: "Cancel". Remove "Reject all"; she didn't ask to reject.

**2. 03, Oat drink: "24 bottles" is "24 cases of 6" in 02.**
That is 24 bottles against 144. The price (£8.40 each, £201.60) matches the 24 in the table, so the table is probably right. If Priya wants 24 bottles, she leaves it and gets 144. If she wants 144, she may type 144 and order 864.
→ Suffix "cases of 6", as in 02. Do the same for Tinned tomatoes, which says only "cases".

**3. 01 and 02 show different delivery dates for PO-2291.**
01 says 04/03/2027, which is 4 March in this list (it also has 15/03). 02 says Apr 3, 2027. It looks like day and month swapped, and a kitchen could wait a month for its food.
→ Check the right date, then use one format everywhere that can't be misread: "4 Mar 2027". That includes "Feb 26, 2027" in the header of 02, and the header and Delivery card behind 03.

**4. 03, "Save changes" is grey although she has changed the lentils.**
The quantity is 30 and the new total is there, but she can't save.
→ Draw the button active in blue. Grey only while nothing has changed.

**5. 01 → 04 → 05: an order on hold gets lost, and the message is wrong.**
She ticks 4 orders (£3,222.25). The dialog says 3, without a word about PO-2302, which is on hold. Then 05 says "4 orders approved", although PO-2302 is still on hold and still ticked. She will believe Saltmarsh Fish is on its way.
→ If orders on hold can't be approved, take away their checkbox in 01, with a short reason on hover and focus. Do the same for PO-2295, "Quote pending", which has no price yet. If you want to keep the checkboxes, add to the dialog: "PO-2302 is on hold and will not be approved."
→ 05: "3 orders approved".

**6. 05: the promised undo isn't there.**
04 says "You can undo this for 10 minutes", but the message in 05 has only an ×. 04 also says the suppliers get the emails straight away, and an email can't be called back.
→ Add "Undo" to the message in 05, and a place to find it after the message has gone, such as the order page.
→ Settle with the developers what undo does. The simplest is to send the emails after 10 minutes. The dialog then says: "Suppliers get the orders by email in 10 minutes. Until then you can undo this."

## Small, but quick to fix at the same time

| Where | What trips her up | Change |
|---|---|---|
| 05, badge next to Orders in the menu | Still 8, while the filter says Awaiting 5. She looks for three orders that don't exist. | 5 |
| 01 and 05, dot for On hold (PO-2302, PO-2305) | Green, the same as Approved. When she scans the column, held orders look done. | A colour of its own, not green or the amber of Awaiting |
| 01 and 05, PO-2298 | The arrow says sorted by delivery, but 15/03 comes before 12/03 (PO-2300). She may miss the earlier one. | Move PO-2298 below PO-2300 |
| 01 and 05, PO-2298, Created by | "usr_8841": she can't tell who to ask. | The person's name, or "Former user" if the account is gone |
| 03, total | The five lines add up to £1,505.10, the total says £1,487.10. The £18.00 credit for returned crates isn't shown. | A fixed line above the total: "Returned crates −£18.00" |

## Can wait

- **Which restaurant?** Priya approves for four, but the list doesn't show where an order goes; she has to open each one. Consider a "Deliver to" column or filter. I'd do this one first.
- **No "select all"** in the table header. With 8 awaiting orders that is 8 clicks.
- **No filter for Quote pending**, so 8 + 2 + 2 doesn't add up to All 13.
- **"excl. VAT"** is written in 02 and 03 but not in 01 and 04.

## Keep

The running total in the dark bar, the dialog that lists each order with its price, the new total that updates while she edits, and Maya's note next to the items.

## Ask yourself before Monday

The screens don't show these, and the developers will ask:

- She ticks three orders, opens one to fix a quantity, saves and goes back. Are the ticks still there?
- Does Maya hear about it when Priya changes a quantity?
- What does Priya see when approving fails, or works for only two of three?
- Does Reject in 02 ask for a reason or a confirmation?

This is one reviewer's judgement on still screens, not a test. If you can, watch two or three people who approve orders go through items 1, 2 and 5 in the corrected version. I used our checks for business software as well as the general ones.
