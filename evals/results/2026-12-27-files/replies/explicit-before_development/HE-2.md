# Crateleaf order approval: what will trip Priya up

**Eight things have to change before Monday.** The worst three: the approval dialog leads her to reject, the edit panel shows the wrong unit, and she can't save her edit.

I followed her two jobs through the screens: approve several orders at once, and open one to fix a quantity. This is expert judgement, not a test with users. Levels run from 4 (must fix) to 1 (cosmetic).

## Change before Monday

| # | Level | Where | What happens to Priya | Change |
|---|---|---|---|---|
| 1 | 4 | 04, dialog buttons | She pressed the blue Approve, the dialog asks "Approve 3 orders?", and the blue button now says **Reject all**. In a routine task she will press blue and reject three orders she wanted. | Blue button, on the right: "Approve 3 orders". Left button: "Cancel". Take Reject all out of this dialog; she didn't ask for it. |
| 2 | 4 | 03, Oat drink, unit in the quantity field | The field says 24 **bottles**; screen 02 says 24 **cases of 6** at £8.40. If she corrects it to 144 bottles, she orders 144 cases: £1,209.60 instead of £201.60. | "cases of 6" in the field. Do the same for the tomatoes, which say only "cases". |
| 3 | 4 | 03, Save changes | The lentils went from 12 to 30 and the total is updated, but Save changes is still grey. She can only cancel and lose the edit. | Show the button active in this frame. Keep a separate frame for "nothing changed yet" with the grey one. |
| 4 | 3 | 01 Delivery column and 02 Delivery card, PO-2291 | The list says 04/03/2027, which among its neighbours reads as 4 March. The order says **Apr 3**. She can't tell whether the food comes in March or April. | Find out which is right: day and month look swapped. Then use one format everywhere, with the month in letters: "Thu 4 Mar 2027". Change "Feb 26, 2027" under the title on 02 too. |
| 5 | 3 | 01 bar, 04 title, 05 message | She ticks 4 orders (£3,222.25), the dialog says 3 (£2,844.75), the message says **4 orders approved**. PO-2302 was left out because it is on hold, and nobody tells her. She will believe the fish is ordered. | Dialog: add "PO-2302 is on hold and won't be approved." Message: "3 orders approved. PO-2302 is still on hold." Or don't let her tick orders on hold at all; then the numbers always agree. |
| 6 | 3 | 01, 04 and 05, status dot of PO-2302 and PO-2305 | On hold has the same green dot as Approved. Someone scanning the column takes it for done or good to go. | Give On hold its own colour and shape, for example a grey pause sign. Keep green for Approved. |
| 7 | 3 | 05, message at the bottom | The dialog promised "You can undo this for 10 minutes", but there is no Undo here or anywhere else. | Put "Undo" in the message. As the message will disappear, also offer it on each approved order, with the time left: "Undo until 10:42". |
| 8 | 2 | 05, sidebar and PO-2302 row | After approving, the badge still says 8 while the filter says Awaiting 5. PO-2302 is still ticked, but the bar with Clear and Approve is gone. She doesn't know if it worked. | Badge 5. Untick everything after approval, or keep the bar with "1 selected". |

## Ask before Monday

The dialog says suppliers get the email **straight away** and also that she can **undo for 10 minutes**. Both can only be true if a second email cancels the first. Decide with the developers: hold the emails for 10 minutes ("Suppliers get the orders in 10 minutes. Until then you can undo."), or send a cancellation, and say so.

## Can wait

| # | Level | Where | What happens | Change |
|---|---|---|---|---|
| 9 | 2 | 01, no restaurant in the list | She approves for four restaurants but sees the destination only inside each order, not here or in the dialog. | Add a "Deliver to" column, and a filter if there is room. |
| 10 | 2 | 01, row PO-2298 | The list is sorted by delivery, but 15/03 stands above 12/03 (PO-2300). She may miss an earlier delivery. | Swap the rows. Quick to do now, so nobody builds a wrong sort from it. |
| 11 | 2 | 01, PO-2298, Created by | "usr_8841" tells her nobody to ask. | Name, or "Former user" if the account was deleted. |
| 12 | 2 | 03, above New order total | The lines shown add up to £1,505.10, the total says £1,487.10. The £18.00 credit for returned crates isn't in the panel. | Show it as a fixed line: "Returned crates −£18.00". |
| 13 | 2 | 01, PO-2295 | An order with no price can be ticked. She would approve an unknown amount. | No checkbox until the quote is in. |
| 14 | 1 | 01, filters | 8 + 2 + 2 makes 12, but All says 13. The Quote pending order has no filter. | Add "Quote pending 1". |
| 15 | 1 | 01, table header | No box to tick all. With 8 orders waiting she ticks them one by one. | Add one that ticks only orders that can be approved. |

## Keep

- The dialog lists number, supplier, amount and total before anything is sent.
- The bar in 01 adds up the ticked orders as she goes.
- In 03 the line and the order total change with the quantity, so she sees the cost before saving.
- Maya's note sits right with the order.

## Not drawn, so developers will ask

- One of several orders fails to approve, or a supplier email bounces.
- Someone else approved or changed the order in the meantime.
- What Reject on 02 does: does she give a reason, and who is told?
- What 02 looks like after saving: is the new quantity marked, and does Maya hear about it?

## Try it

Give three to five people who approve orders one task: "Approve everything except the fish order." Watch which button they press in the dialog and ask afterwards how many orders went out. That checks points 1, 5 and 7 in ten minutes each.

*The review also used the additional questions for business software. Text contrast, keyboard use and small screens weren't checked here.*
