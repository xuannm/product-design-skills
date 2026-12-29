# States and feedback – Orders table (web app) – 27 December 2026

Your file covers one state: 12 perfect rows. Below are the missing ones, with copy you can paste into frames.

**If you can only draw five first:** payments down, cancel a shipped order, large export, filtered to nothing, orders failed to load. These are where users could act on wrong data, lose an order, or get stuck.

**Three assumptions shape the design. Please correct any that are wrong:**
1. The orders service supplies the rows. Payments supplies only the payment part of **Status**. If it also supplies **Total**, treat Total the same way when payments is down.
2. "Irreversible once shipped" means a shipped order *can* be cancelled, but not restored. If shipped orders *cannot* be cancelled, use the alternative under "Cancel order".
3. Everyone who can see the table can export it.

## Regions and their data sources

| Region | Source | If it fails |
|---|---|---|
| Title, filters, Export button | The app | Stay visible in every state |
| Rows | Orders | Table area shows an error |
| Payment part of Status | Payments (sometimes down) | Rows stay; only the affected cells change |
| Cancel order | Orders, and probably payments for refunds | Message in the row |
| CSV file | Server, about 40 s when large | Message in the export panel |

## State matrix

### Whole table

| State | What the user sees | Copy | Action |
|---|---|---|---|
| **First load** | Real header, and skeleton rows at real row height. Filters are usable. | None visible. Screen reader: "Loading orders" | – |
| **Refresh, or filter changed** | Old rows stay, with a thin progress line under the header | "Updating…" | – |
| **No orders yet** | Header row removed, message in the table area. Filters and Export disabled. | **No orders yet**<br>Orders appear here when customers place them. | None, unless users can create orders here |
| **Filtered to nothing** | Header and active filters stay | **No orders match Shipped, 1–7 March**<br>Try a wider date range or another status. | Clear filters |
| **Orders failed to load** | Filters keep their values; error in the table area | **We could not load orders**<br>Your filters are kept. | Try again |
| **Refresh failed** | Old rows stay, banner above. Cancel is disabled until data is current. | **These orders may be out of date**<br>Last updated 10:42. | Try again |
| **Payments down** | All rows stay, banner above, affected cells marked | See below | Try again |
| **Offline** | Loaded rows stay readable. Cancel and Export are disabled. | **You are offline**<br>Showing orders from 10:42. You can cancel and export when you reconnect. | Reconnects by itself |
| **View only** | No Cancel action in the rows, one line above the table | You can view orders but not cancel them. To cancel one, ask an administrator. | – |
| **No access to orders** | Message replaces the table | **You do not have access to orders**<br>Ask an administrator for access. | Back to home |
| **Too much data** | See below | "1–50 of 12,480 orders" | Previous / Next |

For viewers, I would leave Cancel out rather than show a disabled button on every row. The line above the table gives the reason once.

### Payments down

```
Orders                                                [Export CSV]
Status: All v    Date: Last 7 days v
+----------------------------------------------------------------+
| ! Payment details are unavailable                              |
|   Orders are up to date. Payment status is missing. [Try again]|
+----------------------------------------------------------------+
Order   Customer      Total     Status                    Updated
#1042   Ana Ruiz      $84.00    Packed                    10:41
                                Payment unavailable
#1041   Leo Brandt    $129.50   Shipped                   10:38
                                Payment unavailable
```

- Never show a blank, a dash, "Unpaid" or $0. Each looks like a real value.
- **Status filter:** disable payment-based options, with the note "Unavailable until payment details return". If one is already applied, say that results cannot be checked; do not show "No orders match".
- **Cancel:** disable it with "Cancelling is paused because we cannot check the payment", unless engineering confirms that refunds queue safely.
- **Export:** ask first (see "Export CSV").
- **On recovery:** fill the cells in place and remove the banner. Rows must not move.
- **Payments slow, not down:** show the rows at once, with a small skeleton in the payment part only.

### Too much data

- **Rows:** page them (50 per page is a starting point) and keep the header visible while scrolling.
- **Customer:** one line, then an ellipsis. The full name must be reachable by keyboard and touch, not only on hover.
- **Total:** right-aligned, never truncated. Test with $1,284,300.00.
- **Order and Status:** never truncated. Test with your longest status label.

### Row states

| State | What the user sees |
|---|---|
| Hover or keyboard focus | Row highlight, visible focus ring on the action |
| Cancelling | "Cancelling…" in Status; this row's action disabled, other rows usable |
| Cancelled | "Cancelled" in Status; the row stays until the next refresh, even if the filter excludes it |
| Cancel failed | Previous status returns, with the error under the row |
| Already cancelled | No Cancel action |

## Action feedback

### Cancel order

Always wait for the server before showing "Cancelled", because money may be involved. The order's **current** status decides the path.

| Situation | Behaviour | Copy |
|---|---|---|
| **Not shipped** | No dialog. Cancel, then offer Undo in the row. | "Cancelled · Undo" |
| **Shipped** | Dialog. Initial focus on "Keep order". | **Cancel shipped order #1041?**<br>This order has already shipped. Cancelling it cannot be undone.<br>[Keep order] [Cancel order #1041] |
| **Shipped after the page loaded** | The server rejects the no-dialog route. Update the row and open the shipped dialog. | **Order #1042 has just shipped**<br>If you cancel it now, you cannot undo it.<br>[Keep order] [Cancel order #1042] |
| **Failed** | Error in the row | "Order #1042 was not cancelled. Try again." |
| **No answer from the server** | Do not claim either result. Check the status before allowing a retry. | "We could not confirm the cancellation. Check status." |
| **Someone else cancelled it** | Update the row | "Already cancelled by another user." |

Keep Undo in the row until the user leaves or refreshes, instead of using a timed toast. If Undo fails: "Order #1042 could not be restored. It is still cancelled."

**Alternative for assumption 2:** if shipped orders cannot be cancelled, remove the dialog. Show Cancel as unavailable with "Shipped orders cannot be cancelled". In the "just shipped" case, say "Order #1042 has just shipped and can no longer be cancelled."

### Export CSV

The button starts the export, and a small panel at the bottom right shows progress. The table stays usable.

```
+----------------------------------------------+
| Exporting 12,480 orders                      |
| [##########--------------]  5,200 of 12,480  |
| Large exports take about 40 seconds.         |
| You can keep working.        [Cancel export] |
+----------------------------------------------+
```

| State | What the user sees | Copy |
|---|---|---|
| Pressed | Button shows progress; a second click does not start a second export | "Preparing export…" |
| Small export | File downloads; no panel if it takes under about 1 s | "Export downloaded" |
| Large export | Panel above. If the server cannot report progress, show an indeterminate bar and no invented percentage. | As drawn |
| Ready | Panel stays until dismissed | **Export ready**<br>12,480 orders. [Download CSV] |
| Failed | Panel stays | **Export failed**<br>No file was created. Your filters are kept. [Try again] |
| Cancelled | Panel closes, short confirmation | "Export cancelled" |
| Payments down | Dialog before starting | **Export without payment details?**<br>Payment details are unavailable, so those columns will be empty.<br>[Not now] [Export without payments] |
| Nothing to export | Button disabled, reason beside it | "No orders to export" |

The export should follow the active filters and say how many orders it includes. If the user leaves the page, the finished file needs somewhere to appear, such as a notification.

## Message channels used

| Message | Channel |
|---|---|
| Payments down, old data, offline | Banner above the table, stays until solved |
| Orders failed, empty, no access | Inside the table area |
| Cancel result or error | In the row |
| Cancel a shipped order, export with gaps | Dialog |
| Export progress and result | Panel that stays |
| Export cancelled, small export downloaded | Brief toast; nothing is lost if it is missed |

**Accessibility:** announce loading, result counts, cancel results and export results without moving focus (WCAG 2.2, 4.1.3). Pair every status colour with text. When a dialog closes, return focus to the row's action.

## States that cannot occur

None can be ruled out from your file. "No orders yet" can be dropped if every account already has orders.

## Open questions for engineering and product

**These change the design:**
1. Which columns and status values come from payments?
2. Can a shipped order be cancelled? Before shipping, can a cancellation be undone, and until when?
3. Does cancelling trigger a refund, and what happens to it while payments is down?
4. Can the server recheck the shipping status at the moment of cancelling?

**These change details:**

5. Can the export report progress, be stopped, and continue after the user leaves?
6. May viewers export? The file contains customer names and purchase history.
7. Who grants cancel rights? I wrote "administrator" as a placeholder.
8. How many orders does a large account have, and how long does the first load take?

---
**Basis:** The method is the states-and-feedback-design skill. The e-commerce pack was applied through its general brief only; it has no checks specific to states. A specialist should still check refund and cancellation rules for each market. The page size and the 1-second panel threshold are starting points to adjust; sample names, times and totals are invented.
