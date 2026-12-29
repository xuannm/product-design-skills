# States and feedback: Orders table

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

## 1. Table states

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

### Side by side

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

## 2. Cancel order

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

## 3. Export CSV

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

## 4. Rules for all states

- **Response:** every click shows a pressed state at once, and progress if it takes over 1 second.
- **Where messages go:** page problems in a banner, order problems at the row, and only success in a toast. Errors never appear only in a toast.
- **Disabled controls:** keep them reachable by keyboard, with the reason in visible text or on focus.
- **Screen readers:** announce loading, results and errors without moving focus (WCAG 2.2, 4.1.3). Dialog C2 does take focus, then returns it to the row.
- **Colour:** each status has text. "Payment unavailable" is grey with an icon, not red, because the order itself is fine.

## 5. Questions for engineering and product

1. Are assumptions A, B and C right?
2. Until when can a cancelled order be restored?
3. Is cancelling safe to send twice? This decides whether C5 can offer "Try again".
4. Can the export run in the background, report progress and be stopped? How long is the file kept? If it cannot run in the background, E2 must say "Keep this page open".
5. May viewers export? The file contains customer names.
6. How do orders arrive? If someone can create or import one, state 4 gets that button. For viewers it stays text only.
7. What happens to the parcel and the refund when a shipped order is cancelled? Dialog C2 should say so.

## 6. What to draw first

1. State 6 (payments down)
2. C1, C2 and C3 (cancel)
3. E2, E3 and E4 (export)
4. States 1, 5, 7 and 10
5. The rest, which mostly reuse the same banner, table message and row message

You need five reusable pieces: a banner, a message in the table body, a message at the row, a toast and the export panel.

---

*Method: the states-and-feedback-design skill, with general guidance from the SaaS / B2B pack, which has no checks specific to states. The 1 and 10 second limits come from response-time research (Miller 1968; Card et al. 1991). The 8 second toast and 50 rows per page are my judgement, so adjust them. I worked from your written description and have not seen the screen. A specialist should still check the permission model and the refund rules.*
