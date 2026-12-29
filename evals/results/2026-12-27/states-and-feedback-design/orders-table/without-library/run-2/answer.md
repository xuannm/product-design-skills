# Orders table: the missing states

Only the "everything loaded" state exists today. I designed 14 more, in four groups. If time is short, do these three first, because getting them wrong costs money or trust:

1. **Payments is down** (1.5): the table must keep working, and must never show a missing amount as $0.
2. **Cancel order** (group 2): including the case where the order ships while the dialog is open.
3. **Export** (group 3): 40 seconds of silence invites repeat clicks.

## Assumptions to confirm

Your file leaves these open. I picked an answer so the design is complete; the last column says what changes if I'm wrong.

| # | I assumed | If not |
|---|---|---|
| A | **Total** comes from payments. The other four columns come from orders. | Move the "Unavailable" treatment to whichever columns payments feeds. If that includes Status, disable the status filter during an outage too. |
| B | A shipped order cannot be cancelled. Before shipping it can, but the cancellation cannot be undone. | If it can be undone before shipping, replace the dialog with an immediate cancel and an "Undo" message. If shipped orders *can* be cancelled, keep the action and add a stronger warning. |
| C | The server can finish an export after the user leaves the page. | Remove "You can keep working" and warn before leaving instead. |
| D | Export includes all rows matching the filters, not just the visible page. | Change the button and progress text to say what is included. |

## Rules for every state

- The page title, filters and column headers stay in place. Only the table body changes, so the layout does not jump.
- Say what happened, what still works, and what to do next.
- Never rely on color alone: pair it with an icon or text.
- Messages about the whole table go in a banner above it. Messages about one order stay on its row.

## 1. Loading and showing data

| State | When | What the user sees | Copy and action |
|---|---|---|---|
| **1.1 First load** | No data yet | Real headers, 12 placeholder rows at final row height. Filters visible; Export disabled. After 10 s, add a line of text. | After 10 s: "Still loading orders…" |
| **1.2 Updating** | Filter changed or data refreshed | Old rows stay, dimmed, with a thin progress bar under the headers. Row actions are off until new rows arrive. | "Updating orders…" |
| **1.3 No orders yet** | The account has none, no filters set | Message in the table body. Filters and Export disabled. | **No orders yet** / "Orders will appear here when customers place them." |
| **1.4 No matches** | Filters return nothing | Filters stay active and visible. Export disabled. | **No orders match these filters** / "Try a wider date range or another status." / **Clear filters** |
| **1.5 Payments down** | Orders loads, payments fails | Full table with a warning banner. Total cells read "Unavailable" in muted text. Status and date filters still work. | See below |
| **1.6 Orders down** | Orders fails, whether or not payments works | Error message in the table body. Filters keep their values. Export disabled. | **We couldn't load orders** / "The problem is on our side. Your filters are saved." / **Try again** |
| **1.7 Refresh failed** | Rows are on screen but the refresh failed, or the user is offline | Keep the rows, with a banner showing their age. Cancel and Export are off, because the data may be out of date. | "Couldn't refresh. Showing orders from 14:32." / **Try again** |

If a *filter change* fails, do not leave the old rows under the new filter: use 1.6.

### Payments down, in detail

```
Orders                                              [Export CSV]
[Status: All v]  [Date: Last 30 days v]
+--------------------------------------------------------------+
| ! Totals are temporarily unavailable.            [Try again] |
|   Everything else is up to date.                             |
+--------------------------------------------------------------+
Order    Customer        Total         Status       Updated
#1042    Ana Ruiz        Unavailable   Processing   14:20    ...
#1041    Tom Berg        Unavailable   Shipped      13:55    ...
```

- Do not use "$0.00", a blank or a dash: each can be read as a real value.
- If payments is only slow, show the order rows at once with placeholders in Total alone. Switch to "Unavailable" after 10 s.
- When payments returns, fill in the totals and remove the banner without moving the rows.
- **Cancel** is off here if cancelling triggers a refund through payments: "Can't cancel right now. Payments is unavailable." If refunds are queued, leave it on.
- **Export** asks first: "This file won't include totals." / **Export without totals** / **Not now**.

## 2. Cancel order

**2.1 Who sees the action**

| Person and order | Row action |
|---|---|
| Can cancel, not shipped | "Cancel order" |
| Can cancel, shipped | Disabled, with visible text in the menu: "Already shipped, so it can't be cancelled" |
| Can cancel, already cancelled | No cancel action |
| Viewer | No cancel action on any row. One quiet line above the table: "You have view-only access." |

Hiding the action for viewers avoids a dead control on every row. The server must still refuse the request. If permission changes mid-session, show: "You no longer have permission to cancel orders."

**2.2 Confirm**

```
+-----------------------------------------------+
| Cancel order #1042?                           |
|                                               |
| Ana Ruiz, $184.00, Processing                 |
| This can't be undone.                         |
|                                               |
|               [Keep order]  [Cancel order]    |
+-----------------------------------------------+
```

Use "Keep order", never "Cancel", for the way out: two "Cancel" buttons would be ambiguous. Focus starts on "Keep order". Add a line about the refund once you know the rule.

**2.3 Progress and result**

| State | What the user sees | Copy |
|---|---|---|
| **Working** | Dialog stays open, both buttons off, spinner in the main button. Do not mark the row cancelled yet. | "Cancelling…" |
| **Done** | Dialog closes, the row's Status changes to Cancelled, brief message. The row stays until the next refresh, even if it no longer matches the filter. | "Order #1042 cancelled." |
| **Shipped meanwhile** | Dialog content is replaced and the row updates to Shipped. No retry. | **This order has already shipped** / "It can't be cancelled now." / **Close** |
| **Failed** | Dialog stays open with an inline error. | "The order wasn't cancelled. Try again." / **Try again** / **Keep order** |
| **Result unknown** (timeout) | Do not claim failure. Check the order's status before offering a retry. | "We're checking whether order #1042 was cancelled." |

## 3. Export CSV

| State | What the user sees | Copy and action |
|---|---|---|
| **3.1 Preparing** | Button is off and changes label. A small panel in the corner stays while the user works or changes page. Use a moving bar, not a percentage, unless the server reports real progress. | "Preparing your CSV. Large exports take about 40 seconds. You can keep working." |
| **3.2 Ready** | The panel changes and stays until dismissed. | "Your CSV is ready." / **Download** |
| **3.3 Failed** | The panel stays; the original filters are kept for the retry. | "The export didn't finish. No file was created." / **Try again** |

- The export uses the filters as they were at the click. List them in the panel ("Shipped, last 30 days") in case the user changes them while waiting.
- For exports that finish within about 2 seconds, skip the panel and download directly.
- I assumed viewers can export, since they can see the same data. Please confirm: customer data leaves the app.

## 4. Real data

**4.1 Content the 12 sample rows don't show**

- **Long customer name:** one line, cut with "…", full name on hover *and* keyboard focus.
- **Large totals:** right-aligned, equal-width digits, never cut. Show the currency.
- **More than one page:** pagination under the table with a count, "1–50 of 2,310". Changing a filter returns to page 1.
- **Narrow window:** keep Order and Status visible and let the table scroll sideways. Do not hide Total silently.

## When states overlap

Show one banner at most, in this order:

1. Orders down (replaces the table body)
2. Refresh failed
3. Payments down

The view-only line and the export panel can appear alongside any of these. If payments is down *and* the filters match nothing, show only "No orders match", since there are no totals to miss.

## Accessibility

- Announce "Updating", result counts, "cancelled" and "CSV is ready" to screen readers without moving focus. Announce errors at once.
- Placeholder rows are hidden from screen readers; the table is marked busy.
- In the dialog, focus stays inside and Escape means "Keep order", except while cancelling. On close, focus returns to the row's menu.
- Explain disabled actions in visible text, not only in a tooltip.
- Turn off placeholder shimmer when the user prefers reduced motion.

## Check before handoff

- [ ] Turn payments off: orders still load, and no total reads as zero.
- [ ] Ship an order while its cancel dialog is open: the user gets "already shipped".
- [ ] Double-click Cancel order and Export: each runs once.
- [ ] Sign in as a viewer: no cancel action, and a direct request is refused.
- [ ] Change filters during an export: the file matches the original filters.

## Questions for you

1. Which columns does payments feed? (A)
2. Can a cancellation be undone before the order ships, and does it trigger a refund? (B)
3. Can an export continue after the user leaves, and may viewers export? (C)

The first two could change the design most. The 10-second and 2-second thresholds are starting points, so tune them to your real response times.
