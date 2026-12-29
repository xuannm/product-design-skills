# Halden Hall ticket flow: accessibility check, WCAG 2.2 AA

**Not ready to hand over yet.** There are 11 failures (1 critical, 9 major, 1 minor) and 2 best-practice points. The critical one: at 400% zoom the buyer can press Pay now without seeing the price.

**The text colours are not all fine.** They pass on plain white, but three fail elsewhere: the hero title, the hints on the grey form panel, and the button label on hover (rows 5 to 7).

Colours and sizes are measured on your PNGs, in CSS px. Positions are x, y from the top left.

## The list

| # | Level | Where | Problem | Change | WCAG |
|---|---|---|---|---|---|
| 1 | Critical | 04 order at 320 px: table and Total row | The table runs off the right edge in the middle of "At the desk". The Total row shows no amount, and nothing suggests there is more to the right. | Below about 480 px, stack each ticket as a block: "D 12, full price, £48". Put "Total £96" on one line directly above Pay now. If you keep a table, only the table may scroll sideways and the total must stand outside it. | 1.4.10 |
| 2 | Major | 05 Keyboard focus column: main button, second button, text field | The focus ring #B9CCF5 on white is 1.6:1; it needs 3:1. Keyboard users lose their place. | 3 px ring in #123C69 with a 2 px white gap (11.2:1 on white, 10.1:1 on the form panel). On the dark hero, add a white line outside the blue one, because navy alone disappears there. | 1.4.11 |
| 3 | Major | 05: switch, checkbox, help button. 02: seats and the × buttons. 01: header links | No focus state is drawn, so each developer will invent one or leave it out. | Add the ring from row 2 to each. For a seat, draw it around available and chosen seats. | 2.4.7 |
| 4 | Major | 02 seat map: available seats and the price legend | Price is told by colour alone. Green #3A8F85, ochre #A07A2C and pink #B0608F are almost equally light (1.0 to 1.1:1 between them), so in greyscale they are one colour. | Give each price its own shape as well as its colour, for example circle, square, diamond, in the map and in the legend. Name them as on 01: "Front £48", "Middle £36", "Side £24". | 1.4.1 |
| 5 | Major | 01 hero title, from the middle of "Halden" to the end (x 834 to 1060, y 200 to 240) | White on the pale side of the picture falls from 3:1 to 1.65:1 at the last letter. Large text needs 3:1. | Break the title into two lines that end before x 700, or darken the picture under it. Specify the overlay so that it works with any future photo: nothing lighter than #787561 behind white text gives 4.5:1. | 1.4.3 |
| 6 | Major | 03 hints under Full name, Email, Phone, Postcode | #70767D on the panel #F1F4F7 is 4.2:1; it needs 4.5:1. The same grey on white passes (4.6:1), which is probably why it was missed. | Use #59636C, already in your palette (5.6:1 on the panel). | 1.4.3 |
| 7 | Major | 05 main button, Pointer over | White on #5C8BE8 is 3.3:1; it needs 4.5:1. | Go darker, not lighter, on hover: #0E2F53 (13.5:1). If you want it lighter, #24619F (6.4:1). | 1.4.3 |
| 8 | Major | 02 all seats | Each seat is 18 × 18 and the next one starts 4 px away, so centres are 22 apart. The minimum is 24 × 24, or 24 between centres. The row distance (26) is fine. | Seats 24 × 24 at 26 px steps. The map then ends near x 809, still clear of the panel at x 840. Smallest change that passes: keep 18 px and use 24 px steps. | 2.5.8 |
| 9 | Major | 05 switch | The knob sits in the middle in both states. Only green or grey tells on from off (1.1:1 between the two). I read "On" and "Off" above it as captions of the sheet. | Knob right for on, left for off, plus a tick or the word "On"/"Off" as part of the component. | 1.4.1 |
| 10 | Major | 03 Postcode field | The summary says "Postcode is missing", but the field looks untouched: no red border, icon or message, unlike Phone. The text in the summary may satisfy the letter of the criterion; at high zoom the user still arrives at a field with no sign of an error. | Same treatment as Phone, with the text "Enter the postcode of your billing address". | 3.3.1 |
| 11 | Minor | 03 all fields | Nothing says which fields are required. Phone reads as optional ("Only used if the concert changes") but blocks the form. | Add "All fields are required" above Full name, or make Phone optional and label it so. | 3.3.2 |
| 12 | Best practice | 03 Phone error text (x 543 to 685) | The message stands to the right of a 460 px wide field. With a magnifier it is out of view. No criterion is broken. | Place error texts under the label, above the field. | none |
| 13 | Best practice | 01 Tickets card, 02 seat map | Nothing says which seats are step-free, where wheelchair and companion places are, or whom to ask. No criterion is broken, but it decides whether some people can buy at all. | Mark these places in map and legend, or put a phone number and an email address beside the map. | none |

## Not problems

- **"About the evening"**, #D4583D, 4.0:1: large bold text needs only 3:1. Don't use this orange for smaller text.
- **Disabled buttons and field**: exempt. "Pay by gift card" even says why it is off.
- **Sold seats**: the cross makes them clear without colour. The tick does the same for chosen seats.
- **Help button, 20 × 20**: passes, as long as the 16 px of free space is kept.
- **The error summary on 03**: links to the fields, clear words. Keep it.

## Write these into the handover

- [ ] **Seat map by keyboard.** 12 rows of 24 seats must not be 288 Tab stops: one stop for the map, arrow keys inside, Space to choose.
- [ ] **Seat names**: "Row D, seat 12, Front, £48, available". Say sold and chosen the same way.
- [ ] **Seat map at 320 px.** No frame exists. Draw it, or offer a list by row and price as an equal way to choose.
- [ ] **Icon names**: "Remove row D, seat 12" for each ×, "Menu" on 04, and what the help button explains.
- [ ] **Clickable area** of × (drawn 12 × 12), the menu icon (18 × 13) and the help button: at least 24 × 24, better 44.
- [ ] **Announcements**: seat added or removed, the new total, "You have chosen 8 of 8 seats".
- [ ] **After Go to payment with errors**: focus moves to the summary, and each summary link moves focus to its field.
- [ ] **Autofill types**: name, email, tel, postal-code (1.3.5).

## Questions for you

1. Are the seats held for a limited time? If so, the buyer needs a warning and a way to extend it (2.2.1). No screen shows it.
2. On 03 the email hint says "We send your tickets here"; on 04 the tickets are collected "At the desk". Which is right?
3. On 04, is "terms of sale" a link? It doesn't look like one.

## What this check doesn't cover

I could judge about 17 of the 36 checks from pictures; 8 failed. Real keyboard order, screen reader output, 200% zoom, wider text spacing and the payment step need the build. So this isn't a statement that the flow conforms, even once the list is done. Try the seat map early with a few people who use a keyboard, a magnifier or a screen reader, because it is the hardest part to change later.

*The e-commerce additions to the review were applied. Row 1 comes first; rows 2, 3, 7 and 9 are fixed once in the component sheet.*
