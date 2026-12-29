The structure works, but the approve step doesn't yet. As drawn, Priya can reject three orders when she means to approve them, and afterwards the screen tells her that 4 were approved when 3 were. **Eight things have to change before Monday.** The first four are about money or orders going wrong.

## Change before Monday

**1. 04, dialog buttons: the blue button rejects everything**
She has just pressed a blue "Approve" at the bottom right of 01. In the dialog, the blue button at the bottom right is "Reject all". A quick second click rejects all three orders.
→ Blue, right: "Approve 3 orders". Outlined, left: "Cancel". Remove "Reject all" here, since she didn't ask to reject. Rejecting belongs on the order itself (02).

**2. 01 → 04 → 05: 4 orders become 3, then 4 again**
- 01 bar: "4 selected · £3,222.25". 04: "Approve 3 orders?", £2,844.75. 05: "4 orders approved".
- The missing one is PO-2302 (Saltmarsh Fish, £377.50), which is on hold. Nobody tells her. She will believe the fish is ordered.

→ First decide the rule: can an order on hold be approved in bulk? If not, she may tick it, but has to be told:
- 04: add a line under the list: "PO-2302 Saltmarsh Fish is on hold and won't be approved."
- 05: "3 orders approved. PO-2302 is still on hold."

The same question applies to PO-2295 (Hollin Bakery), "Quote pending". It has a checkbox but no price, so it should not be approvable.

**3. 02 and 03: is it 24 cases or 24 bottles?**
02 says oat drink, "case of 6", quantity 24, £8.40 each. The field in 03 says 24 "bottles". Someone who wants 144 bottles would type 144 and order 864.
→ 03: "cases of 6" in the field, for tinned tomatoes too. A small "= 144 bottles" next to it would remove all doubt.

**4. 01 and 02: the delivery date is a month apart**
PO-2291 is 04/03/2027 in the list and "Apr 3, 2027" on the order page. One of them has day and month swapped. The rest of the list suggests 4 March.
→ Use one format that can't be misread everywhere: "4 Mar 2027". That includes "created … on Feb 26, 2027" in 02. Ask the developers to check how the date is stored, in case the mix-up is in the data too.

**5. 03, "Save changes" is greyed out after a change**
Lentils went from 12 to 30 and the total is updated, but she can't save.
→ Active (blue) as soon as something differs. Grey only when nothing has changed. If it is grey for another reason, that reason has to be on the screen.

**6. 04 and 05: the promised undo doesn't exist**
04 says "You can undo this for 10 minutes". 05 has no undo, only a close button. And 04 also says suppliers get the email "straight away", so what would undo do?
→ Settle it with the developers: either the emails wait 10 minutes ("Suppliers get the orders by email in 10 minutes. You can undo until then."), or there is no undo and the sentence goes. If undo stays, put "Undo" in the message on 05. It also has to be reachable after the message closes, for example on the order page.

**7. 01 and 05: "On hold" has the same green dot as "Approved"**
When she scans the column, PO-2302 and PO-2305 look done. This is probably how PO-2302 got ticked.
→ Give "On hold" its own colour and a different shape, such as a pause icon. Green only for approved.

**8. 01 and 05: the list isn't sorted as it says**
The arrow is on Delivery, but PO-2298 (15/03) comes before PO-2300 (12/03). She will miss the earlier delivery.
→ Swap the two rows, and tell the developers to sort by date.

## Small fixes, worth doing in the same pass

- **05, menu badge** still says 8, while the "Awaiting" filter says 5. Should be 5.
- **05, PO-2302** is still ticked, but the bar with "Clear" and "Approve" is gone. Clear the tick, or keep the bar with "1 selected".
- **01, PO-2298** shows "usr_8841" under Created by. Show the name, and decide what to show if the account no longer exists, for example "Former user".
- **03, total:** the lines add up to £1,505.10, but the total is £1,487.10. That is correct, because it includes the £18.00 credit for returned crates, which isn't shown. Add it as a read-only line.
- **03, comparison:** show what changed: "was 12" at the lentils and "was £1,284.60" at the total.
- **01, filters:** they add up to 12 of 13. "Quote pending" has no filter.

## Can wait, but decide it

- **The list doesn't show which restaurant an order is for.** She approves for four of them, and only 02 has "Deliver to". I'd add the column. If it doesn't fit, "Created by" is the first candidate to give up space.
- **What happens after "Reject" in 02?** Does Maya get told, and with a reason? Not drawn yet.
- **What happens if she closes 03 with unsaved changes?** One question, "Discard changes?", is enough.
- **"Excl. VAT"** is stated in 02 and 03, but not in the list or the dialog.

## Leave as it is

The dialog lists each order with supplier and amount, the bar shows count and sum while she ticks, statuses have words next to the dots, and Maya's note is on the order. All line totals and sums in 01, 02 and 04 are right; I recalculated them.

These are my findings from reading the screens, not from watching Priya. Before Monday, ask one person who approves orders to go through 01, 04 and 05 and then tell you what was ordered. If they say "four orders", number 2 isn't solved yet.
