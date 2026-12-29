# Halden Hall ticket flow: accessibility check, WCAG 2.2 AA

**Not ready for development yet.** I found 8 failures. Three of them are text colours, so the last agency was wrong on that. The two that stop people from buying are on the seat map (price shown by colour only) and on the zoomed order page (the amount to pay is out of sight).

Sizes and positions are CSS px (PNG divided by 2). Colours are measured from your files.

## Fix before handover

**1. 04 Order at 400% zoom: price column and total are cut off**
1.4.10 Reflow, 3.3.4 Error Prevention (Financial)
- Where: the table runs past the right edge after "Collect". "Total" stands there without an amount, directly above "Pay now".
- Tables may scroll sideways under WCAG, but nothing here shows that this one does, and nobody should have to search for the amount before paying.
- Change: below about 480 px, turn each ticket into a stacked block (seat, ticket type, collection, price). Take the total out of the table, with its amount always visible. Repeat it on the button: "Pay £96".

**2. 02 Seat map: the price of a seat is shown by colour only**
1.4.1 Use of Color
- Where: all free seats. The three colours also have almost the same brightness (1.02 to 1.11:1 against each other), so for many colour-blind people or on a poor screen they become one colour.
- Change: add a second sign per price, for example a letter in the seat (F, M, S for Front, Middle, Side), and repeat it in the legend: "F Front £48", "M Middle £36", "S Side £24". That also ties the map to the names on the event page, which it doesn't use today.
- Sold (cross) and Your seats (tick) already work without colour.

**3. 02 Seat map: seats are too small for how close they are**
2.5.8 Target Size (Minimum)
- Where: seats are 18 × 18, with 22 from centre to centre in a row. The minimum is 24 × 24, or 24 between centres. The rows, 26 apart, are fine.
- Change: space seats 24 apart and make the clickable area 24 × 24. The map gets about 50 px wider, and there are about 130 px free before the "Your seats" panel. Bigger is better if you also put letters in the seats.

**4. 05 Components, Keyboard focus: the ring is too pale**
1.4.11 Non-text Contrast (with 2.4.7 Focus Visible)
- Where: the ring on main button, second button and text field. `#B9CCF5` on white is 1.61:1; it needs 3:1.
- Change: 3 px ring in `#123C69` (11.19:1) with the same 2 px gap. On the dark photo on 01 the navy ring would disappear, so use a white ring there.
- Focus is not designed for the switch, checkbox, help button, links, seats and the × buttons. Add it.

**5. 05 Components, Switch: on and off differ only by colour**
1.4.1 Use of Color
- Where: the knob sits in the middle in both states. Only the green `#1E7F5C` and grey `#6E7780` differ, and they are equally dark (1.09:1).
- Change: knob right for on, left for off. A tick in the "on" state or a visible word "On" / "Off" helps further. If the words above the switches are part of the component and not just captions on the sheet, this passes, but the knob should still move.

**6. 01 Event page: the end of the title fades into the photo**
1.4.3 Contrast
- Where: "An evening of quiet strings with the Halden Quartet". From about x = 834, inside "Halden", white on the photo falls below the 3:1 that large text needs. At the end of "Quartet" it is 1.67:1.
- Change: put a dark overlay on the photo behind the text, `#101C26` at 60%. That gives white at least 5.5:1 even on the brightest part. Also limit the title to about 640 px so it wraps. Don't rely on wrapping alone, because the photo shifts behind the text at other window widths.
- The date line (5.6:1 at its weakest point) is fine.

**7. 03 Details: the grey hints under the labels are too pale on the tinted panel**
1.4.3 Contrast
- Where: "As on your bank card", "We send your tickets here", "Only used if the concert changes", "Of your billing address". `#70767D` on `#F1F4F7` is 4.16:1; it needs 4.5:1. The same grey on white passes (4.59:1), which may be why this was missed.
- Change: `#59636C`, 5.55:1 on the panel. You already use it on 02. Best to replace `#70767D` everywhere and drop the borderline grey.

**8. 05 Components, Main button, Pointer over: white on light blue**
1.4.3 Contrast
- Where: white on `#5C8BE8` is 3.33:1; it needs 4.5:1.
- Change: `#1B4F87`, 8.35:1, or go darker than the default with `#0D2D50`, 13.92:1.

## Fix in the same round, though not a clear failure

**9. 03 Postcode has no error at the field.** The summary names it, which just about satisfies 3.3.1, but the field looks untouched while Phone has a red outline and a message. Give it both: "Enter your postcode".

**10. 03 Error text to the right of the field.** At high zoom it can end up far from the field or out of view. Place it between hint and field.

**11. 03 Rules appear only after the mistake (3.3.2).** Nothing says which fields are required. Mark optional ones "(optional)", and put the 11 digits in the phone hint: "11 digits, only used if the concert changes". Check whether visitors with foreign numbers can book at all.

**12. 04 "terms of sale" doesn't look like a link.** People agree to it by paying, so link it, with an underline.

**13. 03 and 04 contradict each other.** 03 says tickets are sent by email, 04 says "Collect: At the desk". Decide which is right.

**14. 02 No wheelchair or companion seats are marked.** WCAG doesn't ask for it, but people who need them can't book here. Show them on the map, or add a line saying how to book them.

## For the developer: not visible in pictures

- **Seat map:** each seat is a real button or checkbox, usable by keyboard, with a name such as "Row D, seat 12, Front, £48", and its state (selected, sold). Don't make people tab through 288 seats: use arrow keys within the map. (2.1.1, 4.1.2)
- **Changes on 02:** adding or removing a seat announces the new number and total. (4.1.3)
- **× buttons in "Your seats":** name each one, "Remove row D, seat 12". Clickable area at least 24 × 24; the icon is 12. (4.1.2, 2.5.8)
- **Menu icon on 04:** name "Menu" and open/closed state. (4.1.2)
- **Errors on 03:** after submitting, focus goes to the summary. Its links move focus to the field, and each message is tied to its field. (3.3.1, 1.3.1)
- **Fields on 03:** `autocomplete` for name, email, phone and postcode. (1.3.5)
- **Order table on 04:** real header cells, and they must still make sense when stacked. (1.3.1)
- **Zoom:** test 01, 02 and 03 at 320 px too; I only have 04. The seat map may scroll sideways, the rest of the page may not. (1.4.10)

## Checked and fine, no change needed

- The coral heading "About the evening": 3.99:1 passes, because it is large bold text. Don't use that coral for small text.
- "Pay by gift card" and the disabled states: disabled controls are exempt, and the reason is written underneath.
- The help button at 20 × 20: allowed because of the 16 px free space. Keep that rule in the spec.
- Field outlines, checkbox, seat colours against white, sold and selected marks.

This covers what five pictures can show. Conformance can only be confirmed on the built pages, with keyboard, screen reader and zoom.
