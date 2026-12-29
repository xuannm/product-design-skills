# States and feedback: Orders table

Your file covers the ideal state only. Below are the missing states, with copy you can paste into the frames. **Draw these four first**, because getting them wrong misleads people or cancels the wrong order:

1. Payments is down, but orders still load
2. Cancel order, before and after shipping
3. Orders fail to load (this must never look like "no orders")
4. The 40-second export

I made three assumptions. Please correct any that are wrong, as they change the design:

- **A1. Payments supplies the payment part of Status** (paid, refunded). Orders supplies everything else, including Total and whether the order has shipped.
- **A2. "Irreversible once shipped" means** a cancellation can be undone until the order ships, and is permanent after that. If you meant that shipped orders cannot be cancelled at all, use the alternative in section 3.
- **A3. Export contains the filtered rows,** not only the visible page.

## 1. Regions and data sources

| Region | Source | If it fails |
|---|---|---|
| Header, filters, Export button | The app | Stay on screen in every state except "no access to the page" |
| Order, Customer, Total, shipping status, Updated | Orders | There is no table to show: error in the table area |
| Payment status | Payments | Only those cells are affected: the table stays |
| Cancel order | Orders, and probably payments for refunds | Error on that row |
| Export CSV | Server job, both services | Error in the export panel |

## 2. Table states

| State | What the user sees | Copy | Action |
|---|---|---|---|
| **Loading, first time** | Real column headers and 12 skeleton rows at the final row height. Filters are usable; Export is unavailable until rows arrive. | Screen reader: "Loading orders" | None |
| **Orders ready, payments slow** | Rows appear at once. Only the payment part of Status is a skeleton, at a fixed width so nothing shifts. | None | None |
| **Refreshing or changing a filter** | Old rows stay, with a thin progress line under the header. Row actions pause until the new rows arrive. | "Updating…" | None |
| **Refresh failed** | Old rows stay, with a banner above the table. | "Couldn't refresh. Showing orders from 14:32." | Try again |
| **Empty, first use** | Headers hidden, message in the table area, Export unavailable. | "No orders yet. Orders appear here when customers place them." | None until we know how orders are created (Q5) |
| **Empty, filtered** | Headers and filters stay, with active filters visible. | "No orders match Shipped, 1–7 March." | Clear filters |
| **Payments down** | Full table. Affected cells say "Unavailable" in text, never "0", "Unpaid" or a blank. One banner above. | "Payment status is unavailable right now. Other order details are up to date." | Try again |
| **Orders down** | Error in the table area. Header and chosen filters are kept. | "Couldn't load orders. Your filters are kept." | Try again |
| **Offline** | Rows already loaded stay readable. Cancel and Export are unavailable. Nothing is queued: a cancellation sent later could reach an order that has since shipped. | "You're offline. Showing orders from 14:32. You can't cancel or export until you reconnect." | Reloads on reconnect |
| **Too many orders** | Pages with a total count. Header stays fixed while scrolling. Changing a filter returns to page 1. | "1–50 of 3,214 orders" | Previous, Next |
| **Long or extreme values** | Customer: one line, cut with "…", full name on hover, on keyboard focus and in the order. Total: right-aligned, never cut, with currency. Order number: never cut. | None | None |
| **Viewer** | All rows and filters. No Cancel in the row menu, and one label beside the page title instead of a disabled control on every row. | "View only. Ask an admin if you need to cancel orders." | None |
| **No access to the page** | Replaces the page. No order data or counts. | "You don't have access to orders. Ask an admin for access." | Back to home |

**Status filter while payments is down.** If someone filters by a payment status, the result cannot be trusted, so do not show an empty list. Disable those options with the note "Unavailable while payment status is down". If one is already applied, show: "Can't filter by payment status right now. Remove this filter to see orders."

### Payments down

```
Orders                                              [ Export CSV ]
[ Status: All v ]  [ Date: 1–7 March v ]
------------------------------------------------------------------
 !  Payment status is unavailable right now. Other order
    details are up to date.                          [ Try again ]
------------------------------------------------------------------
Order    Customer         Total  Status                   Updated
#1042    Ana Ruiz        $84.00  Shipped                  14:20  …
                                 Payment: Unavailable
#1041    Lee Park     $1,210.50  Processing               14:11  …
                                 Payment: Unavailable
```

## 3. Cancel order

Wait for the server before showing "Cancelled". Money and a customer are involved, so do not show the result early.

| Step | What the user sees | Copy |
|---|---|---|
| **Not shipped** | No dialog. The row shows progress, then the new status with Undo in the row. | "Cancelling…" then "Cancelled · **Undo**" |
| **Already shipped** | Dialog. Initial focus is on "Keep order". | Title: "Cancel shipped order #1042?" Body: "Ana Ruiz · $84.00. This order has shipped, so cancelling can't be undone." Buttons: **Cancel order** / **Keep order** |
| **Ships while the user is deciding** | The server checks again and does not cancel. The row updates and the shipped dialog opens. | "Order #1042 has just shipped. Cancelling now can't be undone." |
| **Failed** | Row returns to its earlier status, with the error on the row until dismissed. | "Order #1042 wasn't cancelled. Try again." |
| **No reply** | Do not claim success or failure. Block a second attempt until the status is known. | "We couldn't confirm whether #1042 was cancelled. **Check status**" |
| **Someone else cancelled it** | Row updates. | "Order #1042 was already cancelled." |
| **Permission removed meanwhile** | Row unchanged, Cancel removed. | "You no longer have permission to cancel orders." |
| **Already cancelled** | Cancel is not in the menu; the status explains why. | None |

- **If cancelling immediately refunds or emails the customer,** Undo would be a false promise. Use a dialog for unshipped orders too, and drop Undo.
- **If shipped orders cannot be cancelled at all,** replace the shipped dialog with a disabled menu item and a visible reason: "Can't cancel: already shipped".
- **While payments is down,** my default is to disable Cancel with "Unavailable until payment status is back", because a refund may fail. The cost is that an order may ship in the meantime, so confirm this with the team (Q3).

## 4. Export CSV

An export of about 40 seconds needs progress, a way to cancel, and freedom to keep working. Use a small panel at the bottom corner, not a dialog.

| Step | Copy | Actions |
|---|---|---|
| **Pressed** (button responds at once) | "Preparing export…" Button unavailable while one is running. | None |
| **Running** | "Exporting 1,240 of 3,214 orders. You can keep working." | Cancel export |
| **Ready** (stays until dismissed) | "Export ready · 3,214 orders" | Download |
| **Failed** | "Export failed. No file was created." | Try again |
| **Cancelled by the user** | "Export cancelled." | None |
| **Payments down** (dialog before starting) | "Export without payment status? Payment status is unavailable, so that column will be marked 'Unavailable'." | Export anyway / Not now |
| **Nothing to export** | Button unavailable, reason beside it: "No orders to export" | None |

- Small exports that finish within a second or so can skip the panel and download directly.
- If the server cannot report a row count, show "Exporting… large exports take about 40 seconds" with an indeterminate bar. Do not invent a percentage.
- Keep the panel while the user moves around the app. Add "You can close this tab" only if the server keeps the file and can notify them.

```
+--------------------------------------------+
| Exporting orders                           |
| [##########--------------]  1,240 of 3,214 |
| You can keep working.    [ Cancel export ] |
+--------------------------------------------+
```

## 5. Rules for every state

- **Where messages go:** page problems in a banner, row problems on the row, export in its panel. No error appears only in a toast.
- **One banner at a time:** offline first, then refresh failed, then payments down.
- **No jumping:** headers, column widths and row height stay the same in loading, refreshing and partial states.
- **Screen readers:** announce loading, results count, cancellation and export results without moving focus (WCAG 2.2, 4.1.3). When a dialog closes, return focus to that row's menu button.
- **Not by colour alone:** every status has a text label.

## 6. Questions for the team

1. **Product:** which reading of "irreversible once shipped" is right (A2)? Does cancelling refund or email the customer immediately?
2. **Engineering:** which columns come from payments (A1)? If Total does, it also needs "Unavailable".
3. **Product and engineering:** may someone cancel while payments is down?
4. **Engineering:** can export report progress, be cancelled, and continue after the tab closes?
5. **Product:** how do orders get in: from a shop, an import, or by hand? This decides the action in the first-use empty state.
6. **Product:** may viewers export? The file contains customer names. I left Export available to them because your notes only restrict cancelling.
7. **Product:** who grants cancel permission? I wrote "an admin".

## 7. Frames to draw

**Table:** loading · payments slow · refreshing · refresh failed · first-use empty · filtered empty · payments down · orders down · offline · many orders with long values · viewer · no access

**Cancel:** in progress · cancelled with Undo · shipped dialog · failed · not confirmed

**Export:** running · ready · failed · payments-down dialog

Place the table frames side by side at the same size to check that nothing jumps.

*Basis: the 50-row page, the panel position and the banner order are design judgement, so adjust them freely. No industry-specific rules were applied. If this is for an online shop, have someone check the refund and cancellation rules for each market.*
