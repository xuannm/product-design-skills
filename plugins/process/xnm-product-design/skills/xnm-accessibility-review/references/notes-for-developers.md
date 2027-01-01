# Accessibility notes for developers

What a team needs to build a screen without asking back. Below: **Which pattern**, **Where the focus goes**, **Trying it with a screen reader**; read only the part in question.

First what the design itself has to change, then per part, native elements before ARIA:
- **Each control:** element or role, name (with the row or person it acts on), states, keys, what is announced and in which words. An `aria-label` hides the visible text, also when that changes ("Saving…"). Composite parts (combobox, tabs, menu, grid): one named pattern each, chosen below.
- **Focus** whenever something opens, closes, loads or disappears. Never lost to the top of the page.
- **Announcements:** one status region, there from the start; a dialog needs its own, since the page behind is inert. One message for an action, none for every row that loads.
- **Unavailable:** the reason as text in place, not on hover.
- **Messages with an action** (Undo) stay until closed, or the action is also elsewhere.
- **Selection:** what "all" covers, the mixed state, how the keyboard gets from the rows to the actions.
- End with what to test: keyboard, 200 % and 320 px, a named screen reader with its browser.

## Which pattern
Choose by what the person does, not by how it looks. A native element that does it comes first. A role is a promise: whoever hears "menu" or "grid" expects its keys, and one without them is worse than plain buttons. Name the pattern in the note and link it; its keys stand there and are not copied: ARIA Authoring Practices, https://www.w3.org/WAI/ARIA/apg/patterns/ (*Judgement* of a working group, no requirement of WCAG).

| The person | Take | Not |
|---|---|---|
| goes to other pages, also from a bar whose groups open | links; the group is a button that shows and hides a list of links (disclosure) | menu: it promises the keys of a desktop program |
| starts one of several commands on a thing | menu button | for choosing a value: it has none to read out and cannot be required |
| chooses one of a few fixed values | radio buttons or the native select | a rebuilt select, unless the native one cannot do what is needed |
| finds one of many by typing | combobox. Say whether free text is allowed, when the list opens, what Escape keeps | a select with a search box inside that nobody announces |
| chooses several of many | search field, list of checkboxes, the chosen ones as a list with a remove button each | a list in which a key must be held down |
| chooses from entries that hold buttons or links | plain list with these controls, or grid | listbox: an entry is read as one text, its controls cannot be reached |
| reads data, sorts, uses a button in a row | table | grid: every cell then needs the arrow keys |
| works from cell to cell | grid; treegrid if rows also open into rows | a table with a field in every cell, when rows are many: Tab never ends |
| opens levels to read or go on | nested lists with disclosure buttons | tree: only for choosing and handling, as in a file manager |
| changes between views of one thing | tabs. They open on arrow keys only if the view is there at once, else on Enter | for steps, or for pages with an address: links |
| must settle something first | modal dialog, page behind inert | modal in name only: it hides from a screen reader what others still use |
| looks at or sets something small and goes on | disclosure, or a dialog that is not modal | tooltip: nothing in it can be pressed |
| enters a date | field to type in, with a button that opens the calendar | calendar only |
| reads on and on | "Load more" button | loading while scrolling, unless as a feed and with the footer in reach |

Two rows fit: take the one with fewer keys to learn. None fits: put it together from plain buttons, fields and headings before inventing keys. Table or grid in detail: `data-tables.md` of `xnm-data-visualization-design`; which control in a form: `controls.md` of `xnm-form-design`.

## Where the focus goes
Write a target for every event of the screen. In this order: the same control, if it is still there and still makes sense · what took its place · the neighbour · the heading of the group.

| Event | Focus |
|---|---|
| dialog opens | first field. Long text: its title. Cannot be undone: the harmless button |
| dialog closes | what opened it. That is gone, or the task goes on elsewhere (row created): there |
| entry deleted or moved away | the neighbour, on its name or link and not on its Delete button, where a second Enter deletes again. Order: `after-the-action.md` of `xnm-interaction-flow-design` |
| undo | the entry that came back |
| "Load more" pressed | first new entry |
| more loads by itself; filter, sort, search while typing | stays; the number is announced |
| button works or becomes unavailable after the press | stays on it: `aria-disabled` and no second effect, since `disabled` can throw the focus out |
| value edited in place, saved or cancelled | back to the value or its Edit button |
| entry moved up or down | stays on it; the new position is announced |
| next step or view without a new page | its heading; the title of the page changes too |
| sending with errors | `form-cases.md` of `xnm-form-design` |
| the part in use is taken away from outside | as for deleted, and say why |
| message appears | stays |

A heading that takes the focus only this way gets `tabindex="-1"`. The target is on screen and not under a fixed bar. Next or previous neighbour is argued about; the same one everywhere counts more. *Judgement* throughout, after the Authoring Practices, https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/ ; what fails WCAG 2.2 is an order that loses meaning or use (2.4.3), a trap (2.1.2) and a focus not seen or covered (2.4.7, 2.4.11).

## Trying it with a screen reader
For a designer, on a build or an HTML prototype; pictures that can be clicked through show nothing here. Not run: hand over the script and say so, never as passed.

**With what:** one on a computer, one on a phone, those of the users if known. Free: NVDA with Chrome or Firefox (Windows), VoiceOver with Safari (Mac, iPhone), TalkBack with Chrome (Android). JAWS is widely used and costs money. Note the versions.

| | Next | Press | Headings | Stop talking |
|---|---|---|---|---|
| NVDA | Down; Tab for controls | Enter, Space | H; list: NVDA+F7 | Ctrl |
| VoiceOver, Mac (VO = Ctrl+Option) | VO+Right; Tab for controls | VO+Space | VO+Cmd+H; list: VO+U | Ctrl |
| iPhone | swipe right | double tap | turn two fingers to "Headings", then swipe down | tap with two fingers |
| TalkBack | swipe right | double tap | swipe up then down to "Headings", then swipe down | tap with two fingers |

**Turning it off comes first,** before anybody is stuck: NVDA Insert+Q · Mac Cmd+F5 · iPhone three presses on the side button, set beforehand under Accessibility Shortcut · TalkBack both volume keys held for three seconds, the shortcut switched on beforehand.

1. **Write first what should be heard,** for each complex part: name, role, value, state, and the words after the action. Without it everything sounds plausible.
2. **List the headings.** Do they alone tell what the page is and where the task is?
3. **Read from the top** without pressing anything: order, pictures, nothing twice, nothing silent.
4. **Do the main task looking away from the screen,** mouse put aside.
5. **At each complex part:** come to it, open, move, choose, open again and leave with Escape or the way back. Each time: do I know what it is, what is chosen, where I am now?
6. **Make it go wrong:** send it empty, find nothing, delete an entry, load more. Is it said, once, and where is the focus?
7. **The same task on the phone,** by swiping.

Record: step · expected · heard, word for word · where the focus was · reader, browser, versions. Another wording than expected is no fault; a name, state, result or way on that is missing is one. Fault in one reader only: name it, it may be the reader's; try a second before the code is bent to it.

It finds gross faults. Somebody who sees and has learned ten keys is not a user of a screen reader: that a designer got through proves nothing, and slowness is no finding. Sessions with people: `including-people.md` in the references of `xnm-discovery-plan`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
