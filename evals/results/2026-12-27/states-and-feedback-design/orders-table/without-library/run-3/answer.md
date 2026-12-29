# Orders table: missing states

Only the normal, filled table exists today. Design these four areas first, because getting them wrong misleads people or costs money:

1. **Payments is down:** orders still load, but some data is missing.
2. **Cancel order:** confirm, in progress, failed, and "it shipped while you were looking".
3. **Export:** a 40-second wait, with nothing on screen today to explain it.
4. **Viewer:** can see orders but can't cancel them.

## Assumptions to check

Your file doesn't settle these points. I picked a default for each so the design is complete.

| Question | My default | If I'm wrong |
|---|---|---|
| Which columns come from payments? | Only **Total**. Order, Customer, Status and Updated come from orders. | If Status also uses payments, its cells and the Status filter need the "unavailable" treatment too. |
| What does "irreversible once shipped" mean? | A shipped order can still be cancelled, but that can't be undone. An unshipped one can be restored. | If shipped orders can't be cancelled at all, drop dialog B and disable the action with "Already shipped". |
| Does cancelling need payments, for example for a refund? | Yes, so Cancel is off while payments is down. | If refunds can be queued, keep Cancel on and say the refund will follow. |
| Can Viewers export? | Yes, because they can already see the data. | Hide the Export button for them. |

## 1. Loading and empty

The page title, filters and column headers stay in place in all of these, so the layout doesn't jump.

| State | When | What the user sees | Actions |
|---|---|---|---|
| **First load** | No data yet | 12 skeleton rows at real row height. Export is disabled. | Filters are usable |
| **Slow load** | Over about 10 s | Skeleton stays, with "Still loading orders…" above it | **Try again** |
| **Refreshing** | Filter or date changed | Current rows stay, dimmed, with a thin progress bar under the header. Row actions are off until the new rows arrive. | Filters stay usable; the latest choice wins |
| **No orders yet** | Account has no orders | **No orders yet**<br>"New orders will appear here." Filters and Export are hidden. | None |
| **No matches** | Filters return nothing | **No orders match these filters**<br>"Status: Shipped · 1–7 May". Filters stay visible and Export is disabled. | **Clear filters** |

Keep the last two separate. "No orders yet" shown to someone with a filter on looks like lost data.

## 2. Service problems

| State | What the user sees | Still works | Blocked |
|---|---|---|---|
| **Payments down** | Warning banner above the table; each Total cell reads "Unavailable" | Viewing, filtering, opening orders | Cancel |
| **Orders down, nothing loaded** | Error message in the table body | Filters keep their values | Everything else |
| **Orders down, rows already loaded** | Rows stay, with a banner giving their age | Reading | Cancel, Export |

**Payments down**

```
┌──────────────────────────────────────────────────────────────────┐
│ ⚠ Totals are unavailable right now. Order details are up to date.│
│   You can't cancel orders until this is fixed.       [Try again] │
└──────────────────────────────────────────────────────────────────┘
 Order    Customer        Total          Status       Updated
 #1042    Ana Ruiz        Unavailable    Processing   10:42     ⋯
 #1041    Leo Park        Unavailable    Shipped      10:31     ⋯
```

- Never show 0.00, a blank or a dash for a missing total. Each can be read as a real value.
- If payments is only slow, show the rows at once and keep a skeleton in the Total cells.
- When it recovers, fill in the totals and remove the banner without a page reload.
- Exporting now would create a file with no totals. Ask first: **"Export without totals?"** with **Export without totals** and **Not now**.

**Orders down, nothing loaded**
> **We couldn't load your orders**
> This is a problem on our side. Your filters are saved.
> **[Try again]**

**Orders down, rows already loaded**
> These orders were last updated at 10:42. We can't refresh them right now. **[Try again]**

## 3. Cancel order

| Who and what | Row menu |
|---|---|
| Can cancel, not shipped | **Cancel order** → dialog A |
| Can cancel, shipped | **Cancel order** → dialog B |
| Already cancelled | No Cancel item |
| Payments down | Disabled, with visible text: "Unavailable while payments is down" |
| Viewer | No Cancel item. If the menu is then empty, remove the ⋯ column. |

For Viewers, add one quiet line near the title: **"View only. Ask an admin if you need to cancel an order."** The server must also refuse the request, since a role can change while the page is open.

**Dialog A: not shipped**
> **Cancel order #1042?**
> Ana Ruiz · 84.00
> You can restore this order until it ships.
> **[Keep order]** **[Cancel order]**

**Dialog B: shipped**
> **Cancel shipped order #1041?**
> Leo Park · 126.00
> This order has already shipped. **Cancelling it can't be undone.**
> **[Keep order]** **[Cancel permanently]**

Use "Keep order", never a button that says only "Cancel": in this dialog it could mean either thing. Put initial focus on "Keep order".

**After confirming**

| State | Behaviour and copy |
|---|---|
| **In progress** | The dialog stays open, both buttons are disabled and the main one reads "Cancelling…". Don't mark the row as cancelled yet. |
| **Done** | The dialog closes, the status becomes Cancelled, and a message says "Order #1042 cancelled." Offer **Restore** only if it hadn't shipped. |
| **Failed** | In the dialog: "We couldn't cancel this order. Nothing has changed." **[Try again]** |
| **Result unknown** (timed out) | "We're not sure if this order was cancelled. Check its status before trying again." **[Check status]** |
| **Shipped meanwhile** | Don't cancel. Swap to dialog B with "This order shipped while you were viewing it", and ask again. |
| **Permission removed** | "You no longer have permission to cancel orders." Then remove the action. |

If a Status filter is on, the cancelled row no longer matches it. Keep the row until the next refresh so it doesn't vanish without explanation.

## 4. Export CSV

Run the export in the background so nobody has to wait on the page.

| State | Button | Message |
|---|---|---|
| **Ready** | Export CSV | Before starting, show the scope: "Exports 1,284 orders matching your filters" |
| **Preparing** | Preparing… (disabled) | "Preparing your file. Large exports take about 40 seconds. You can keep working." |
| **Taking longer** (over 60 s) | Preparing… | "This is taking longer than usual. We're still working on it." **[Stop export]** |
| **Ready to download** | Export CSV | "Your export is ready." **[Download]** Stays until dismissed. |
| **Failed** | Export CSV | "The export didn't finish. No file was created." **[Try again]** |

- Use a moving indicator without a percentage unless the server reports real progress.
- The file uses the filters set when the export started, even if they change afterwards. Say so in the message: "Shipped, 1–7 May".
- If someone leaves the page, the finished export should be waiting when they return. If the server can't do that, change the copy to "Keep this page open".

## 5. Real data and small screens

- **More than 12 rows:** add paging and a count, "1–50 of 1,284". Filters apply to all orders, not just this page.
- **Long customer names:** cut to one line, with the full name available on focus and hover.
- **Totals:** right-align, with the currency shown if there can be more than one.
- **Narrow windows:** keep Order, Status and Total; move Customer under Order, and Updated into the order detail.

## 6. Accessibility

- Announce loading, result counts and export changes politely to screen readers. Announce a failed cancel immediately.
- Status needs text, not colour alone.
- Disabled actions need a visible reason. A tooltip alone won't reach touch or many keyboard users.
- When a dialog closes, return focus to the row's ⋯ button.

## Frames to draw

| Priority | Frames |
|---|---|
| **Must have before build** | Payments down · Orders down · Dialog A · Dialog B · Cancel in progress, failed and shipped meanwhile · Viewer · Export preparing, ready and failed |
| **Next** | First load · Refreshing · No orders yet · No matches · Outdated rows |
| **Can be a written note** | Slow load · Result unknown · Permission removed · Export taking longer · Narrow layout |

The 10-second and 60-second limits are starting points; adjust them to your real response times. The names, totals and counts are placeholders.

**Please confirm first:** can a shipped order be cancelled at all? That decides whether dialog B exists.
