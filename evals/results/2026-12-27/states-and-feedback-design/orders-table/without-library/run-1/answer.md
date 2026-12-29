# Orders table: the missing states

Your file covers one state: loaded, with 12 rows. Below are the states to add, with layout, behaviour and draft copy. **Design these three first**, because getting them wrong costs money or trust:

1. **Payments is down**: the table must still work, and must not show wrong amounts.
2. **Cancel order**: confirm, in progress, failed, and "it shipped while you were looking".
3. **Export**: a 40-second wait needs feedback that doesn't block the page.

## Assumptions to confirm

| # | I assumed | If wrong |
|---|---|---|
| A1 | **Total** comes from payments. Order, Customer, Status and Updated come from orders. | Move the "unavailable" treatment to whichever columns payments supplies. |
| A2 | "Irreversible once shipped" means a shipped order can no longer be cancelled. | If shipped orders *can* be cancelled, but not undone, replace the disabled action with a stronger confirmation. |
| A3 | Cancelling triggers a refund through payments, so Cancel is blocked while payments is down. | If refunds are queued or separate, keep Cancel on and remove the refund copy. |
| A4 | Viewers may export, since they can already see the data. | Hide Export for viewers. |

## 1. Whole-table states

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

## 2. Payments is down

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

## 3. Cancel order

### Whether the action is available

| Situation | Treatment |
|---|---|
| Can cancel | "Cancel order" in the row menu |
| Shipped | Item disabled, reason below it: "Already shipped" |
| Already cancelled | No cancel item; status reads "Cancelled" |
| Payments is down | Item disabled: "Unavailable while payment data is down" |
| **Viewer** | No cancel item on any row. If the menu is then empty, remove the menu column |

Viewers get no disabled item because they can never use it. Editors do, because the reason depends on the order. Reasons must be visible text, not hover-only. The server must also check permission and shipping status.

### Confirmation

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

### After confirming

| State | Treatment |
|---|---|
| **In progress** | Button reads "Cancelling…" and both buttons are disabled. Don't show "Cancelled" before the server confirms |
| **Done** | Dialog closes, row status changes to "Cancelled", message: "Order #1042 cancelled." Keep the row in place even if it no longer matches the filter, until the next refresh |
| **Failed** | Dialog stays open: "Order #1042 was not cancelled. Try again." |
| **Shipped meanwhile** | "Order #1042 has just shipped and can't be cancelled." Only button: **Close**. Row updates to "Shipped" |
| **Result unknown (timeout)** | "We couldn't confirm whether #1042 was cancelled. Check its status before trying again." Button: **Check status** |
| **Permission removed meanwhile** | "You no longer have permission to cancel orders." |

## 4. Export CSV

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

## 5. Rows and data

- **More than one page:** add pagination and a count ("1–50 of 248"). Changing a filter returns to page 1.
- **Long customer names:** truncate on one line, with the full name available on focus and in the order detail.
- **Missing customer:** show "No customer name", not an empty cell.
- **Totals:** right-align, always with the currency.
- **Unknown status:** show a neutral label with the raw value, so a new backend status doesn't break the row.
- **Row states:** default, hover, keyboard focus, menu open, cancelling.
- **Narrow screens:** keep Order, Status and Total; move Customer and Updated to a second line.

## 6. Accessibility

- Announce loading, result counts, cancellation and export results through a polite live region. Use an alert for failures.
- Status needs text, not colour alone.
- After the dialog closes, return focus to that row's menu button.
- Skeletons are hidden from screen readers; the table is marked busy instead.
- Turn off the skeleton shimmer when reduced motion is on.

## When states overlap

Show one main message, in this order:

1. Session expired or no access
2. Orders is down
3. Payments is down
4. No matches or no orders yet

Export status sits apart from the table and can appear with any of these except the first.

## Frames to draw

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

## Questions for you

1. Which columns come from payments? This decides what frame 7 looks like.
2. Can a shipped order be cancelled at all, and does cancelling trigger a refund?
3. Can an export continue after the user leaves the page?

The timings (3, 10 and 90 seconds) are starting points, not measured values; check them against your real response times.
