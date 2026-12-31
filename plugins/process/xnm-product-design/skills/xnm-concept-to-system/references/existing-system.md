# When a system exists

## Take stock
1. `token_tool.py inventory <pages and css> --tokens tokens.json` counts the values in use and lists those without a token. Other names for tiers: `--tier primitive=core`.
2. Components: name, variants, states, where used. In Figma, read variables, styles and components with the connection's tools; a picture of a library page is not an inventory.
3. Read what is approved and by whom. No date and no owner: say so.

Counting shows what is there. A value used 40 times may be a mistake 40 times. What was read, what is only seen in a picture and what could not be opened stay three different things; names of tokens and detached parts are never read from a picture.

**The team's own word first:** its documentation, decisions, exceptions, a configuration file (`design-config.md` in the references of `xnm-design-system-foundations`). What is agreed is kept, also where you would have done it otherwise.

## Is there a gap
Try in this order, and stop at the first that works:
1. An existing part as it is.
2. An existing part with other content, or two existing parts together.
3. An existing property used for the first time here.
4. A new value for an existing property (a variant, a size).
5. A new semantic token that points to an existing raw value.
6. A new component made from existing tokens.
7. A new raw value (reference token).

From 4 on it is a change to the system: need, at least two places or a strong reason for one, and who decides. A new shared component asks for more: `new-or-not.md` in the references of `xnm-component-spec`, also for replacing and forking.

**Nothing to add** is a good answer: show the existing part filled in for this case.

## When a new part is needed
- **One language of signs.** The large and the small form use the same marks; what tells the points apart in one tells them apart in the other.
- **Made for its kind, not for this one list.** Its points come in as data; it holds for the next case as well, or say why not.
- **The hard cases first:** goes back, stands still for long, late, left out, a value nobody knows. These need to stand out more than the normal way.
- **In a list** the marks of all rows stand under each other, also when a row has fewer points.
- **Existing roles before new ones.** A new token only where shape, word and an existing role do not do. A token that only passes on another is left out.
- **Hand over the additions alone,** not a copy of the whole system with the new ones somewhere in it; beside them the table of what is touched, and who decides.

## Say what it touches
`token_tool.py diff old.json new.json --pages <all pages>` lists added, changed, removed and perhaps renamed tokens and the lines that use them. Adding breaks nothing. Changing a value reaches everything that points to it. Removing or renaming breaks: keep the old name as an alias for a stated time.

| Item | Before | After | Reaches | Who has to act |
|---|---|---|---|---|

Not looked at: pages and products whose files were not given.

## A new theme for a system without one
Colours in the semantic tier get a second value; the primitives grow where needed. Raw values in the pages have to go first: they stay light in the dark. Count them before you promise a date.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
