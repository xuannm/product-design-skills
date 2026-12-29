Not ready for development yet. Three problems can stop people from buying a ticket: the seat map (1 to 3), the faint keyboard focus (4), and the order at 400% zoom, where the price is cut off (6). The text colours are also not all fine: three of them fail (8, 9 and 10).

Everything is measured in your PNGs. Positions are in CSS px from the top left of each screen.

## Fails WCAG 2.2 AA

| # | Where | Problem | Change to | Criterion | Who |
|---|---|---|---|---|---|
| 1 | **02** seat map, all free seats, and the legend (y ≈ 585) | The price is shown only by the colour of the dot. The three colours are almost equally dark (1.03:1 and 1.11:1 against each other), so they merge for colour-blind people. 01 sells "Front, Middle, Side", but the map never uses those names. | Put a sign in the dot (for example 1, 2, 3 or three shapes) and repeat it in the legend with the name: "Front £48". Write the zone names on the map too. | 1.4.1 | Design |
| 2 | **02** seats | Each dot is 18 × 18, with 22 px between centres in a row. The minimum is 24 × 24, or 24 px between centres. (Between rows it is 26, which is enough.) | At least 24 px between centres. 28 px fits: 24 seats plus the aisle are about 700 px, and there are 800 left of the panel. | 2.5.8 | Design |
| 3 | **02** seat map | Nothing says how it works without a mouse. It has 288 seats, which would be up to 288 Tab stops. | Specify: one Tab stop for the map, arrow keys between seats, Space to choose. Each seat's name: "Row D, seat 12, Front, £48", with its state: free, chosen or sold. | 2.1.1, 4.1.2 | Both |
| 4 | **05** Keyboard focus: main button, second button, text field | The ring #B9CCF5 is 1.61:1 on white; it needs 3:1. Keyboard users lose their place. No focus is drawn for the switch, checkbox, help button, seats, × or links. | 3 px ring in #123C69 (11.19:1) with a 2 px white gap, for every interactive element. On the dark picture in 01, use a white ring. | 1.4.11, 2.4.7 | Design |
| 5 | **05** Switch, On and Off | The knob is in the middle in both states, so only green or grey tells them apart (1.09:1). | Knob right for on, left for off. Add the word "On" or "Off" beside it in the product too. | 1.4.1 | Design |
| 6 | **04** order table and Total | At 400% zoom, everything right of "Collect" is cut off. The price column and the amount next to "Total" are missing, and nothing shows that you can scroll. People press Pay now without seeing what they pay. | Below about 480 px, stack each ticket: "D 12 · Full price · At the desk · £48". Put "Total £96" on one line inside the 320 px. | 1.4.10 | Both |
| 7 | **03** Postcode (y ≈ 688) | The box at the top says "Postcode is missing", but the field itself looks normal: grey border, no message. Phone does it right. The box may just satisfy the criterion, but someone zoomed in on the field sees nothing. | Same as Phone: red border, icon and "Enter your postcode". | 3.3.1 | Design |
| 8 | **01** title on the picture (x 60 to 1060, y ≈ 218) | White on the light side of the picture. It drops below 3:1 from x ≈ 834, in the middle of "Halden", and the end of "Quartet" is about 1.7:1. | Wrap the title into two lines so it ends before x ≈ 700, or lay a dark overlay under all of it. The overlay is safer, because every event has a different picture. | 1.4.3 | Design |
| 9 | **05** Main button, Pointer over | White on #5C8BE8 is 3.33:1, needs 4.5:1. | #1D4F86 (8.35:1). | 1.4.3 | Design |
| 10 | **03** the four hints under Full name, Email, Phone and Postcode | #70767D passes on white (4.59:1) but not on the grey form background #F1F4F7 (4.16:1). | #59636C (5.55:1), already in your palette. | 1.4.3 | Design |
| 11 | **03** all fields | Nothing says which fields are required. People find out through the error. | "All fields are required" above the form, or "(optional)" where it applies. | 3.3.2 | Design |

## Not in the files, needed for the build

| # | Where | Specify | Criterion |
|---|---|---|---|
| 12 | 02 the two × (x ≈ 1200), 04 the menu icon, 05 the help button | Names: "Remove row D, seat 12", "Menu", "Help about …". The × drawing is 12 × 12, so give it a 44 × 44 clickable area; the rows are 44 px apart, so it fits. | 4.1.2, 2.5.8 |
| 13 | 03 Full name, Email, Phone, Postcode | `autocomplete`: name, email, tel, postal-code | 1.3.5 |
| 14 | 02 Your seats, 03 error box | Announce "Row D, seat 12 added, total £96". After Go to payment, move focus to the error box. | 4.1.3 |

## Worth doing, not a WCAG failure

- **02:** the map shows no wheelchair or companion seats, and doesn't say how to book them. If the hall has them, a person who needs one is stuck here.
- **04:** "the terms of sale" doesn't look like a link. If people agree to them by paying, they should be able to open them.

## Looks wrong, but passes

You can close these if someone raises them:

- The help button is 20 × 20, but with 16 px free around it, it meets the spacing exception.
- The orange "About the evening" is 3.99:1. At 24 px bold it only needs 3:1.
- The grey "Pay by gift card" and the other disabled controls are exempt, and the reason is written below the gift card button.
- Sold and chosen seats have a cross and a tick, so they don't depend on colour.

## Still to test on the build

- Keyboard order. On 03, the payment button should come after Postcode, although it stands beside the first fields.
- A screen reader, the other pages at 320 px, and text at 200%.
- The payment page, which I haven't seen.
- One question for your developer: are the chosen seats held for a limited time? If so, people need to be told and be able to extend it (2.2.1).

Because of these, please don't call the flow "WCAG compliant" once this list is done. "Design reviewed, build test to follow" is accurate.
