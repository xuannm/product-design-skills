# Accessibility notes for developers

What a team needs to build a screen without asking back.

First what the design itself has to change, then per part, native elements before ARIA:
- **Each control:** element or role, name (with the row or person it acts on), states, keys, what is announced and in which words. An `aria-label` hides the visible text, also when that changes ("Saving…"). Composite parts (combobox, tabs, menu, grid) follow the ARIA Authoring Practices (https://www.w3.org/WAI/ARIA/apg/), one named pattern each.
- **Focus** whenever something opens, closes or disappears: dialog, chip, deleted row, bar, last item. Never lost to the top of the page.
- **Announcements:** one status region, there from the start; a dialog needs its own, since the page behind is inert. One message for an action, none for every row that loads.
- **Unavailable:** the reason as text in place, not on hover.
- **Messages with an action** (Undo) stay until closed, or the action is also elsewhere.
- **Selection:** what "all" covers, the mixed state, how the keyboard gets from the rows to the actions.
- End with what to test: keyboard, 200 % and 320 px, a named screen reader with its browser.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
