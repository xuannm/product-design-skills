# Pair 3

## Request

> Design the states this table is missing.
> 
> Input files: orders-table.md

## Material

**orders-table.md**

````
# Orders table (web app) – only this state is designed
Columns: Order, Customer, Total, Status, Updated. 12 rows of sample data. Filters: status, date. Row action: Cancel order (irreversible once shipped). Export CSV button (large exports take about 40 seconds on the server). Data comes from two services: orders and payments; payments is sometimes down. Viewers can see orders but may not cancel.
````

---

## Report 1

You have the ideal state. Below are 12 more for the table, plus the steps of Cancel and Export, with copy you can paste into your frames. Three things matter most, because getting them wrong costs money or trust:

1. **Payments is down.** The table must keep working, with only the payment information marked as missing.
2. **Cancel order.** Before shipping it can be undone, so offer Undo. After shipping it cannot, so ask first.
3. **Export.** At about 40 seconds, it needs progress, a way to stop it, and permission to leave the page.

**Please confirm these assumptions; each one changes a design:**

| # | I assumed | If that is wrong |
|---|---|---|
| A | "Irreversible once shipped" means a shipped order can still be cancelled, but not restored | If shipped orders cannot be cancelled at all, drop the dialog (C2) and disable the action with the reason "Already shipped" |
| B | Order, Customer, Total, Updated and the shipping part of Status come from *orders*. Only the paid/refunded part of Status comes from *payments* | If Total also comes from *payments*, it gets the same "unavailable" treatment in state 6 |
| C | Cancelling a paid order triggers a refund through *payments* | If refunds are queued safely, or cancelling never refunds, keep Cancel available in state 6 |

#### 1. Table states

The page title, filters and column headers stay in place in every state except 4 (no filters) and 11 (no table). Column widths are fixed, so nothing jumps.

| # | State | What the user sees | Copy | Action |
|---|---|---|---|---|
| 1 | Loading, first time | Skeleton rows at real row height. Filters are usable; Export is disabled | Screen reader only: "Loading orders" | None |
| 2 | Loading, refresh or filter change | Old rows stay, with a thin progress line under the header. Row actions pause if the filter changed | "Updating…" | None |
| 3 | Orders loaded, payments still coming | Real rows, with a small skeleton only in the payment part of Status | None | Everything that does not need payments |
| 4 | Empty, first use | Message in the table body. Filters hidden, Export disabled | **No orders yet.** Orders appear here when a customer places one. | To decide: see question 6 |
| 5 | Empty, filtered | Message in the table body. The active filters stay visible above it | **No orders match these filters:** Shipped, 1–7 Dec. | Clear filters |
| 6 | **Partial: payments down** | All rows shown. Status shows the order part plus a grey "Payment unavailable" with an icon. Banner above the table | **Payment status is unavailable.** Orders are up to date. You can't cancel orders until it is back. | Retry |
| 7 | Error: orders down, nothing loaded | Message in the table body | **We couldn't load your orders.** Your filters are kept. | Try again |
| 8 | Error: refresh failed, old rows exist | Old rows stay, with a banner. Cancel is disabled because the data may be stale | **We couldn't update this list.** Showing orders from 14:32. | Try again |
| 9 | Offline | Old rows stay, with a banner. Cancel, Export and filters are disabled | **You're offline.** Showing orders from 14:32. We'll update when you reconnect. | None |
| 10 | Viewer (may not cancel) | Same table. "Cancel order" is in the row menu, disabled, with its reason under it | You have view-only access. Ask an admin to cancel orders. | None |
| 11 | No access to orders | Replaces the table | **You don't have access to orders.** Ask an admin for access. | Back to home |
| 12 | Too much data | Pages of 50 with the total count; sticky header. Long names cut to one line, with the full name on hover and keyboard focus. Totals right-aligned with the same decimals | "1–50 of 12,480 orders" | Next, Previous |

**Notes on state 6**
- Never show missing payment data as "Unpaid", as a blank or as a dash. Each can be read as a fact.
- If the status filter includes payment values such as Paid or Refunded, disable them with "Unavailable right now". Otherwise the list looks complete when it is not.
- If a payment filter is already on, say "Can't filter by Paid right now" with **Clear filter**. Do not show "No orders match".
- If *payments* does not answer within 10 seconds, move from state 3 to state 6.

##### Side by side

```
IDEAL
#1043  Ana Ruiz        €128.00   Shipped · Paid                   14:20   ⋯
#1042  Tom Becker       €64.50   Processing · Paid                14:02   ⋯

3  PAYMENTS STILL COMING
#1043  Ana Ruiz        €128.00   Shipped · ░░░░                   14:20   ⋯
#1042  Tom Becker       €64.50   Processing · ░░░░                14:02   ⋯

6  PAYMENTS DOWN
┌ ! Payment status is unavailable. Orders are up to date.     [Retry] ┐
└   You can't cancel orders until it is back.                         ┘
#1043  Ana Ruiz        €128.00   Shipped · ? Payment unavailable  14:20   ⋯
#1042  Tom Becker       €64.50   Processing · ? Payment unavailable  14:02 ⋯

5  FILTERED TO NOTHING
Status: Shipped ×   Date: 1–7 Dec ×
              No orders match these filters: Shipped, 1–7 Dec.
                          [Clear filters]
```

Make the Status column wide enough for its longest value, "Processing · Payment unavailable", so state 6 does not change the layout.

#### 2. Cancel order

Wait for the server before showing "Cancelled". Money is involved, so do not show the result early.

| # | Moment | What the user sees | Copy |
|---|---|---|---|
| C1 | Not shipped | No dialog. The row shows progress, then its new status | "Cancelling…", then toast: "Order #1042 cancelled · **Undo**" |
| C2 | Shipped | Dialog, with focus on the safe button | **Cancel order #1043?** It has already shipped. Cancelling it can't be undone. Buttons: **Keep order** / **Cancel order** |
| C3 | Shipped while the list was open | The server checks again. Nothing is cancelled yet; dialog C2 opens with a different body | "This order shipped a moment ago. Cancelling it now can't be undone." |
| C4 | Failed | Row returns to its earlier status. Message stays at the row | "Order #1042 was not cancelled. **Try again**" |
| C5 | No answer, result unknown | Message stays at the row. No "Try again" yet | "We don't know if order #1042 was cancelled. **Check status**" |
| C6 | Undo failed | Message stays at the row | "Order #1042 is still cancelled. We couldn't restore it. **Try again**" |

- The toast stays for about 8 seconds and pauses on hover and focus. Keep **Restore order** in the row menu afterwards, so Undo does not depend on speed.
- The dialog's safe button says "Keep order". A button labelled "Cancel" would be ambiguous here.
- If a status filter would remove the cancelled row, keep the row until the toast closes.

#### 3. Export CSV

Exporting runs in the background, and the table stays usable.

| # | Moment | What the user sees | Copy |
|---|---|---|---|
| E1 | Ready | Button; its tooltip gives the scope | "Exports the 214 orders that match your filters" |
| E2 | Running | The button is replaced by a progress panel beside it. It follows the user to other pages | "Exporting 214 orders. Large exports take about 40 seconds. You can leave this page. **Stop export**" |
| E3 | Ready to download | The panel stays until downloaded or dismissed, plus a notification if the user left | "Your export is ready. **Download CSV**" |
| E4 | Failed | The panel stays; filters are kept | "The export failed. No file was created. **Try again**" |
| E5 | Payments down | Ask before starting | "Payment status is unavailable, so the file won't include it. **Export without it** / **Not now**" |
| E6 | Nothing to export | Button disabled, with the reason | "No orders to export" |

Use a percentage bar only if the server reports real progress. Otherwise use an indeterminate bar with the estimate.

#### 4. Rules for all states

- **Response:** every click shows a pressed state at once, and progress if it takes over 1 second.
- **Where messages go:** page problems in a banner, order problems at the row, and only success in a toast. Errors never appear only in a toast.
- **Disabled controls:** keep them reachable by keyboard, with the reason in visible text or on focus.
- **Screen readers:** announce loading, results and errors without moving focus (WCAG 2.2, 4.1.3). Dialog C2 does take focus, then returns it to the row.
- **Colour:** each status has text. "Payment unavailable" is grey with an icon, not red, because the order itself is fine.

#### 5. Questions for engineering and product

1. Are assumptions A, B and C right?
2. Until when can a cancelled order be restored?
3. Is cancelling safe to send twice? This decides whether C5 can offer "Try again".
4. Can the export run in the background, report progress and be stopped? How long is the file kept? If it cannot run in the background, E2 must say "Keep this page open".
5. May viewers export? The file contains customer names.
6. How do orders arrive? If someone can create or import one, state 4 gets that button. For viewers it stays text only.
7. What happens to the parcel and the refund when a shipped order is cancelled? Dialog C2 should say so.

#### 6. What to draw first

1. State 6 (payments down)
2. C1, C2 and C3 (cancel)
3. E2, E3 and E4 (export)
4. States 1, 5, 7 and 10
5. The rest, which mostly reuse the same banner, table message and row message

You need five reusable pieces: a banner, a message in the table body, a message at the row, a toast and the export panel.

---

The 1 and 10 second limits come from response-time research (Miller 1968; Card et al. 1991). The 8 second toast and 50 rows per page are my judgement, so adjust them. I worked from your written description and have not seen the screen. A specialist should still check the permission model and the refund rules.

---

## Report 2

Your file covers one state: loaded, with 12 rows. Below are the states to add, with layout, behaviour and draft copy. **Design these three first**, because getting them wrong costs money or trust:

1. **Payments is down**: the table must still work, and must not show wrong amounts.
2. **Cancel order**: confirm, in progress, failed, and "it shipped while you were looking".
3. **Export**: a 40-second wait needs feedback that doesn't block the page.

#### Assumptions to confirm

| # | I assumed | If wrong |
|---|---|---|
| A1 | **Total** comes from payments. Order, Customer, Status and Updated come from orders. | Move the "unavailable" treatment to whichever columns payments supplies. |
| A2 | "Irreversible once shipped" means a shipped order can no longer be cancelled. | If shipped orders *can* be cancelled, but not undone, replace the disabled action with a stronger confirmation. |
| A3 | Cancelling triggers a refund through payments, so Cancel is blocked while payments is down. | If refunds are queued or separate, keep Cancel on and remove the refund copy. |
| A4 | Viewers may export, since they can already see the data. | Hide Export for viewers. |

#### 1. Whole-table states

Keep the page title, filters and column headers in place in every state except "No access", so the layout doesn't jump.

| State | When | What the user sees | Actions |
|---|---|---|---|
| **First load** | No data yet | Real headers and about 8 skeleton rows. After 10 s, add: "Still loading orders…" | Filters usable, Export disabled |
| **Updating** | Filter, page or refresh | Old rows stay, dimmed, with a thin progress bar above the table. Row actions are off until new rows arrive | Filters stay usable; the latest choice wins |
| **No orders yet** | Zero orders, no filters | **No orders yet**. "Orders appear here when customers place them." | Hide Export; disable filters |
| **No matches** | Filters return zero | **No orders match these filters**. "Status: Shipped · 1–7 May" | **Clear filters**; Export disabled |
| **Orders is down, nothing loaded** | First load fails | **We couldn't load orders**. "This is a problem on our side. Your orders are not affected." | **Try again** |
| **Orders is down, rows on screen** | Refresh fails | Keep the rows. Banner: "Couldn't refresh. Showing orders from 14:32." | **Try again**; Cancel off, because statuses may be old |
| **Payments is down** | Orders loads, payments fails | See section 2 | Most of the table works |
| **No access** | User has no permission for orders | **You don't have access to orders**. "Ask your admin for access." | None |
| **Session expired** | Sign-in lapsed | "Sign in again to continue." Return to the same filters and page | **Sign in** |

Never show "No orders yet" when a request failed. It tells people their data is gone.

#### 2. Payments is down

```
┌──────────────────────────────────────────────────────────────────┐
│ ⚠ Payment data is unavailable. Totals are missing and orders     │
│   can't be cancelled right now. Other details are up to date.    │
│                                                      [Try again] │
├────────┬────────────┬───────────────┬────────────┬──────────┬────┤
│ Order  │ Customer   │         Total │ Status     │ Updated  │    │
├────────┼────────────┼───────────────┼────────────┼──────────┼────┤
│ #1042  │ A. Rivera  │   Unavailable │ Processing │ 14:20    │ ⋯  │
│ #1041  │ J. Okafor  │   Unavailable │ Shipped    │ 13:55    │ ⋯  │
└────────┴────────────┴───────────────┴────────────┴──────────┴────┘
```

- Show **one** banner above the table, not an error in every row.
- Write "Unavailable" in muted text. Don't use `0.00` (reads as a real amount) or a bare dash (reads as "no value").
- If payments is only slow, show the rows and put a skeleton in the Total cells.
- When payments recovers, fill the totals in place and remove the banner. Don't reload the table.

#### 3. Cancel order

##### Whether the action is available

| Situation | Treatment |
|---|---|
| Can cancel | "Cancel order" in the row menu |
| Shipped | Item disabled, reason below it: "Already shipped" |
| Already cancelled | No cancel item; status reads "Cancelled" |
| Payments is down | Item disabled: "Unavailable while payment data is down" |
| **Viewer** | No cancel item on any row. If the menu is then empty, remove the menu column |

Viewers get no disabled item because they can never use it. Editors do, because the reason depends on the order. Reasons must be visible text, not hover-only. The server must also check permission and shipping status.

##### Confirmation

```
┌────────────────────────────────────────────┐
│ Cancel order #1042?                        │
│                                            │
│ A. Rivera · €84.00 · Processing            │
│                                            │
│ The customer will be refunded. You can't   │
│ undo this.                                 │
│                                            │
│              [Keep order]  [Cancel order]  │
└────────────────────────────────────────────┘
```

Use "Keep order", not "Cancel", for the safe button: a dialog with "Cancel" and "Cancel order" is easy to misread. Put initial focus on "Keep order". The refund line depends on A3.

##### After confirming

| State | Treatment |
|---|---|
| **In progress** | Button reads "Cancelling…" and both buttons are disabled. Don't show "Cancelled" before the server confirms |
| **Done** | Dialog closes, row status changes to "Cancelled", message: "Order #1042 cancelled." Keep the row in place even if it no longer matches the filter, until the next refresh |
| **Failed** | Dialog stays open: "Order #1042 was not cancelled. Try again." |
| **Shipped meanwhile** | "Order #1042 has just shipped and can't be cancelled." Only button: **Close**. Row updates to "Shipped" |
| **Result unknown (timeout)** | "We couldn't confirm whether #1042 was cancelled. Check its status before trying again." Button: **Check status** |
| **Permission removed meanwhile** | "You no longer have permission to cancel orders." |

#### 4. Export CSV

Run the export in the background so people can keep working.

| State | Treatment |
|---|---|
| **Ready to start** | "Export CSV", with the scope shown: "248 orders, current filters" |
| **Preparing** | Button reads "Preparing CSV…" and can't be pressed twice. After 3 s, add: "Large exports take about 40 seconds. You can keep working." Use an indeterminate indicator unless the server reports real progress |
| **Taking too long** (over 90 s, to tune) | "This is taking longer than usual." Offer **Stop export** |
| **Done** | "Your export is ready." **Download CSV**. Leave it until dismissed |
| **Failed** | "The export didn't finish. No file was created." **Try again** |
| **Payments is down** | Ask first: "Totals are unavailable and will be blank in this file." **Export without totals** / **Not now** |
| **Nothing to export** | Disabled, with "No orders to export" |

The export keeps the filters it started with, even if they change afterwards. If it can't survive leaving the page, warn before the user leaves.

#### 5. Rows and data

- **More than one page:** add pagination and a count ("1–50 of 248"). Changing a filter returns to page 1.
- **Long customer names:** truncate on one line, with the full name available on focus and in the order detail.
- **Missing customer:** show "No customer name", not an empty cell.
- **Totals:** right-align, always with the currency.
- **Unknown status:** show a neutral label with the raw value, so a new backend status doesn't break the row.
- **Row states:** default, hover, keyboard focus, menu open, cancelling.
- **Narrow screens:** keep Order, Status and Total; move Customer and Updated to a second line.

#### 6. Accessibility

- Announce loading, result counts, cancellation and export results through a polite live region. Use an alert for failures.
- Status needs text, not colour alone.
- After the dialog closes, return focus to that row's menu button.
- Skeletons are hidden from screen readers; the table is marked busy instead.
- Turn off the skeleton shimmer when reduced motion is on.

#### When states overlap

Show one main message, in this order:

1. Session expired or no access
2. Orders is down
3. Payments is down
4. No matches or no orders yet

Export status sits apart from the table and can appear with any of these except the first.

#### Frames to draw

Fourteen frames cover the set. The rest are copy or property variants.

1. First load
2. Updating
3. No orders yet
4. No matches
5. Orders down, empty
6. Orders down, old rows
7. Payments down
8. Viewer
9. Row menu: available, shipped, payments down
10. Cancel confirmation
11. Cancel in progress and failed
12. Shipped meanwhile
13. Export: preparing, ready, failed
14. Narrow screen

#### Questions for you

1. Which columns come from payments? This decides what frame 7 looks like.
2. Can a shipped order be cancelled at all, and does cancelling trigger a refund?
3. Can an export continue after the user leaves the page?

The timings (3, 10 and 90 seconds) are starting points, not measured values; check them against your real response times.
