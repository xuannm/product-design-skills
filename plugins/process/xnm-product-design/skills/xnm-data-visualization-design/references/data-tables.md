# Tables that people work with

For lists, admin tables, editable grids, monitoring tables. Charts: the skill itself. A request for a table is not a request for a chart.

**Contents:** First · Ask the service before promising · Decide · Selecting and acting on many · Levels, height, comparing · Changing in the table · Values · Small screens · Without mouse and eyes · Taking it out · Hand over

## First
What do people do in it: **find, compare, watch, change, decide on many**? One or two carry the design; the rest gives way. Then: how many rows and columns really, how they grow, who sees what, which device, what the service can do.

| Kind | Fits |
|---|---|
| simple table | few rows, read |
| comparison | things in columns, properties in rows |
| work table | find, filter, open, act on several |
| grid with cells | many entries one after the other, by keyboard |
| tree | real levels, opened one at a time |
| monitoring | few columns, change is visible, order does not jump |
| list or cards | small screen, or each thing is read alone |

A grid that behaves like a spreadsheet costs much, for everybody. Only where people type in many cells.

## Ask the service before promising
| Wish | Needs |
|---|---|
| "1 to 50 of 12,480", last page | a total |
| jump to page 90 | access by position; a cursor cannot |
| sort by any column | sorting on the server; sorting only what is loaded gives wrong answers |
| search across all | search on the server |
| select all 12,480 | an action that takes the filter, not a list of IDs |
| export all | a job for it, with a limit and a file that expires |
| edit in the cell | saving one field, and a sign of the version |

**In the browser** only when all rows are there. If a part is there, everything (order, filter, search, sums, "select all") goes to the server, or says "in the loaded rows". Not known: a question, and a design that holds in both cases.

## Decide
| Part | Decide |
|---|---|
| **Columns** | the first says which thing it is, and stays when scrolling sideways; order by use; text left, numbers right with equal decimals, unit in the heading; what may be hidden, moved, made wider, and whether it is kept for the person; long headings wrap |
| **Sort** | order at the beginning, with a reason; one column, more only if needed; a second key so that equal rows do not jump; empty ones at the end in both directions; how to get back |
| **Filter** | the two or three used daily are visible, the rest behind one button; what is on is seen as removable words; clear all; how conditions combine; kept in the address or a saved view; result counted if a count exists |
| **Search** | which columns; while typing or on Enter; the last question counts; nothing found: what was searched and filtered |
| **Reach more** | `loading.md` of `xnm-states-and-feedback-design` |
| **Rows** | what a click does, and that it differs from selecting; actions: one or two visible, the rest in a menu |
| **Density** | one that fits; a choice only if people work for hours in it |
| **Sums** | of what: page, filter or all; not over several currencies |

## Selecting and acting on many
- Box in the heading: selects **this page**, says so, and offers "All 312 that match the filter" as a second step if the service can. Partly selected has a look of its own.
- Always seen: how many, also on other pages; a way to clear.
- Changing the filter: selected things that are no longer visible are either dropped or counted ("12, 4 of them not shown"). Never acted on unseen.
- Not every one may be touched: say it **before** ("9 of 12 can be approved"), with the reason.
- Heavy action: the number and the consequence in the question. Then: running, stoppable or not, what happens on leaving.
- Result: "9 approved, 3 not", the three stay selected with their reason, repeat only those for which it makes sense.

**Who gets it?** Say which set is meant, in words and with the number: the ones seen · this page · all that match the filter · all of them that may be touched. "All" without a noun is a trap.

| Meanwhile | Then |
|---|---|
| another page | selection stays, number shows it |
| new ones match | not added in silence; "all that match" means those at the moment of pressing, or say otherwise |
| one is gone or no longer allowed | falls out, said in the result with its reason; already done by somebody else counts as done |
| the service takes at most n | say it before; ask for an action by filter, never cut in silence |

**Where does an action belong?** At the row: this thing, often. Above the table: the list itself (new, export, columns). In the bar that comes with a selection: only what makes sense for several. The same action in two places has the same name and result.

## Levels, height, comparing
- **Belongs together:** few facts more: open in the row · work on one while the list stays: list and detail side by side · real levels of one kind: tree, with what a parent adds up and whether choosing it chooses the children · other things: link with number.
- **Height:** one line where columns are compared; wrapping where the text decides. Not both by chance.
- **Lines, stripes, space:** the quietest that keeps the eye in the row; stripes can be confused with "selected". Try with real data.
- **Held while scrolling:** the heading when it is longer than the window, the name of the thing when wider. Each held part takes room from the rest: on small windows one of them.
- **Comparing two or three:** choose them, put them side by side, show what differs.
- **Own views:** order, columns, filter under a name; for me or for all, who may change it, back to the standard.
- **New from the table, after editing, after deleting:** `after-the-action.md` in the references of `xnm-interaction-flow-design`.

## Changing in the table
| Decide | |
|---|---|
| cell, row or page beside it | short single values in the cell; what belongs together, together |
| when it is saved | at once with a sign at the place, or together with Save and Discard. Never both |
| keys | Enter keeps, Escape brings the old value back, Tab goes on |
| wrong value | stays, with its message, does not lock the table |
| somebody else changed it | show both, let them choose; nothing is overwritten in silence |
| row was deleted, right taken away meanwhile | say it, let the entry be copied |
| order while editing | the row does not jump away; "order has changed" to press |
| leaving with changes | ask, or keep them |

## Values
Zero, empty, not known, not allowed: `data-and-recovery.md` of `xnm-states-and-feedback-design`. Long text: cut only where the start tells them apart, and reachable without hover; numbers are never cut. Names of files are cut in the middle. Negative by sign, not by colour alone. Currency at the value when there are several. A related thing that is gone keeps its row.

## Small screens
In this order: fewer columns by importance · second line in the same row · details opened in place · list with the three facts that decide · sideways scrolling with the first column held, when columns are compared. Cards make comparing hard. Whatever is left out stays reachable, and filter, selection and actions exist there too, or it is said that they do not.

## Without mouse and eyes
- A **table** (headings bound to their cells) for reading and acting with ordinary buttons and links. The **grid** pattern with arrow keys only when cells are worked in; then Tab enters and leaves it once.
- Order is told in the heading (`aria-sort`) and announced when changed. So are results of filter and search, selection, "loading", "24 more".
- Boxes are named by their row. The focus goes to the next row when one disappears.
- Virtualised: total and position are told (`aria-rowcount`, `aria-rowindex`), the row with focus stays; offer pages or an export as another way.

## Taking it out
What goes into the file is written on the button: this page, 12 selected, 312 filtered, all that you may see. Columns and format. Large ones become a job: go on working, ready where, until when; failed, stopped, expired. Rights hold in the file too.

## Hand over
For a simple table a few lines. For a work table:

| Part | Behaviour | Loading | Nothing | Failed | In part | Not allowed | Keyboard, spoken | Needs from the service |
|---|---|---|---|---|---|---|---|---|

with rows for: table, sort, filter, search, reaching more, selection, action on many, editing, export, small screen. Cells that do not apply are crossed out; what nobody knows is a question with an owner.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
