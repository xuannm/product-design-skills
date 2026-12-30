# Two matrices that show the gaps

Make them from what the screens, the specification or the system show. A small product needs ten minutes and half a page. For a large one take the module under review and the records it touches.

## Records × operations
One row for each kind of record people speak of ("supplier", "return"), not for each table of the database. Cells hold where it is done, or one of the signs.

| Record | Create | Find | Open | Change | Change many | End | Bring back | Copy | Take out | History |
|---|---|---|---|---|---|---|---|---|---|---|

| Sign | Means |
|---|---|
| name of the screen | seen there |
| – | not needed, and why in a few words |
| x | forbidden on purpose, by which rule |
| ? | not in the material: ask before calling it missing |
| ! | needed for a task and nobody can do it: a finding |

Then look at it three ways:
- **By row:** can the record live its whole life? Who corrects a typing error in it a year later?
- **By column:** is the same operation called the same, and found in the same place, for each record?
- **By state:** what may be done changes with the state. For a record with more than three states, add a line for each: draft, waiting, approved, booked, closed. Large ones: `xnm-state-machine-model`.

Forgotten most often: changing a thing after it was used elsewhere; ending what others point to; the record that was created by an import; reference lists (reasons, categories, units) that somebody has to maintain; bringing back.

## Roles × rights
One row for each act that matters, not for each button.

| Act | Role A | Role B | Role C | Limit | Not allowed: sees |
|---|---|---|---|---|---|

In the cells: **no** · **sees** · **does** · **asks** (another approves) · **approves** · **administers**. "Limit" holds what a yes depends on: own records only, own department, up to an amount, only in this state, until a date.

Ask of it:
1. **Same right, every door.** Take one thing a role must not see or do, and go through: list, detail, search and its suggestions, export, printed page, message by mail, address opened directly, action on many, history, sums that give it away.
2. **Two halves of one harmful act.** Which two acts must not be with one person: create a payee and release the payment; change a price and approve the refund; give rights and read the log of it? Mark each pair, and look whether one role, or two roles of one person, holds both.
3. **In the end.** A person with three roles: what holds, the widest or the narrowest? Where can one see it?
4. **Coming and going.** New person, other department, away for a month, left the firm: what do they get, keep, lose, and who takes over what they own?
5. **The last one.** Who can still get in when the only administrator is gone?

## Example (invented): returns in a warehouse tool
| Record | Create | Find | Open | Change | Change many | End | Bring back | Take out | History |
|---|---|---|---|---|---|---|---|---|---|
| Return | Desk form | Returns list | Return page | Return page, until approved | List: assign only | Close | ! | List export | Return page |
| Reason for a return | ! | ? | – | ? | – | ? | – | – | – |

| Act | Desk clerk | Shift lead | Bookkeeping | Limit | Not allowed: sees |
|---|---|---|---|---|---|
| Record a return | does | does | sees | – | – |
| Refund | asks | approves | sees | above 200, bookkeeping approves | button absent, no reason given |
| Approve one's own | no | **does** | – | – | – |

What comes out of it, before any screen is judged:
- A return closed by mistake cannot be opened again, by anybody (CRUD-05, C).
- A shift lead can record a return and approve its refund alone (APPR-03, PERM-05, C). To decide by the owner of the rule: is that meant for small amounts?
- Nobody is seen who maintains the list of reasons: ask whether that screen exists elsewhere (CRUD-01, to verify).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
