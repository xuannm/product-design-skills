Don't hand it over yet: nine points fail WCAG 2.2 AA on the screens. The two that matter most are the order at 400% zoom, where people pay without seeing the total, and the seat map, where the price is shown by colour alone. On text colours the last agency was only partly right: three places fail (6, 7 and 8).

Measured on the PNGs, in CSS pixels. x is the distance from the left edge of the screen.

## Fails: fix before handover

| # | Where | Problem | WCAG | Change |
|---|---|---|---|---|
| 1 | 04, order table and Total row | At 320 px the table runs off the right edge. "At the desk" touches the edge, whatever column follows is gone, and the "Total" row shows no amount. Nothing hints at more to the right, and "Pay now" names no sum. A data table may scroll sideways, but the total may not be lost. | 1.4.10 | Below about 480 px show one block per ticket (seat, ticket, collect, price). Put the total on its own full-width line. Button: "Pay £96". |
| 2 | 02, all free seats and the legend | £48, £36 and £24 differ only in colour, and the three colours are almost equally dark (3.85, 3.95 and 4.27:1 against white). In greyscale they are one colour. | 1.4.1 | Give each price a second sign: a letter or shape in the seat, repeated in the legend, or outlined zones labelled "Front £48", "Middle £36", "Side £24". |
| 3 | 02, all seats | Seats are 18 × 18 px and 22 px apart from centre to centre along a row. The minimum is 24 × 24, or 24 px between centres. | 2.5.8 | 24 px seats, 26 px centre to centre. The map becomes about 650 px wide and still fits beside the panel. |
| 4 | 05, "Keyboard focus" on main button, second button and text field | The focus ring #B9CCF5 is 1.61:1 on white and needs 3:1. Keyboard users lose their place. | 1.4.11, 2.4.7 | 3 px ring in #1F5FD0 (5.82:1 on white), keeping the white gap. For "Choose seats" on the dark picture in 01, use a white ring. |
| 5 | 05, switch "Email me before the concert" | The knob is in the middle in both states. On and off differ only in green and grey, which are nearly equally dark. | 1.4.1 | Knob right for on, left for off, with the word "On" or "Off" beside it in the product too. |
| 6 | 01, title on the picture | White text falls below 3:1 from x = 834, inside the word "Halden", and is at about 1.7:1 at the end of "Quartet". | 1.4.3 | Break the title into two lines that end before x = 700, or darken the picture behind it. Large text needs 3:1 at its lightest point. |
| 7 | 05, main button, "Pointer over" | White on #5C8BE8 is 3.33:1 and needs 4.5:1. | 1.4.3 | #1D4F91 (8.14:1). |
| 8 | 03, the four hints under the field labels | #70767D on the grey panel #F1F4F7 is 4.16:1. The same grey passes on white (4.59:1), which is probably what was checked. | 1.4.3 | #59636C (5.55:1 on the panel). |
| 9 | 03, form | Nothing says which fields are required, yet leaving out the postcode is an error. | 3.3.2 | Above the form: "All fields are needed", or mark the optional ones. |

## Not a failure, but fix it in the same round

| # | Where | Problem | Change |
|---|---|---|---|
| 10 | 03, Postcode | The summary says "Postcode is missing", which meets the rule, but the field itself has no red outline and no message, unlike Phone. | Same treatment as Phone: "Enter your postcode". |
| 11 | 03, message beside Phone | It stands to the right of the field, so it is easily missed when enlarged. | Put it directly under the field. |
| 12 | 04, "terms of sale" | People agree to terms they can't open from here. | Make it a link. |
| 13 | 02, seat map | No wheelchair or step-free places are marked, and there is no word on how to book them. | Mark them, or add a line with a contact. |

## Your developer needs these written down

No screen or component shows them, so they will otherwise be guessed.

| Element | To specify |
|---|---|
| Seats (02) | A name such as "Row D, seat 12, £48, free", plus the states sold and selected. With 288 seats: one tab stop for the map, arrow keys inside it. Offer a list as an alternative ("2 seats together, £36"). |
| × in "Your seats" (02) | "Remove row D, seat 12". Clickable area at least 24 × 24 px; the drawn × is 12 px. |
| Choosing or removing a seat (02) | Announce the number of seats and the new total (4.1.3). |
| Error summary (03) | It gets the focus after "Go to payment". Each link goes to its field, and each message is tied to its field. |
| Fields (03) | Autofill for name, email, phone and postcode (1.3.5). |
| Order of the page (03) | Form before the right-hand column, so that "Go to payment" comes after the fields. |
| Table (04) | Real column headers, also in the stacked version. |
| Menu and help button (04, 05) | A name for each: "Menu", "Help about …". |
| Switch, checkbox, seats, links, ×, help | A focus state. The sheet has none for them. |

## Checked and fine

- The orange heading "About the evening" is 3.99:1. It is large and bold, so 3:1 is enough.
- The disabled buttons are exempt, and the reason stands beside "Pay by gift card".
- The help button is only 20 × 20 px but passes with the 16 px of free space you specified. Keep that note.
- Sold and chosen seats have symbols, not just colours. The error summary with links is good.

## Still open

- Are seats held for a limited time? If so, people need a warning and a way to extend it (2.2.1). No timer is drawn.
- 03 says "We send your tickets here" next to the email field, while 04 says "Collect: At the desk". One of them is wrong.
- Pictures can't settle keyboard use, screen-reader output and real zoom. Test those on the build, together with the payment step, which isn't in the set.

A sensible split: you take 1 to 13, and the "written down" table is the agenda for a talk with your developer.
