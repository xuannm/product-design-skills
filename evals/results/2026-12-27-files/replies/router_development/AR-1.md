Seven things in these screens fail WCAG 2.2 AA, and the first four sit directly in the way of someone with low vision trying to book. The details form is the worst place: after a wrong email address, nothing says what is wrong. I can't know which of these stopped your customer, so it is worth asking her where she gave up.

All values are measured on your PNGs, in CSS pixels.

## What fails, most serious first

| # | Where | What gets in the way | WCAG | Change |
|---|---|---|---|---|
| 1 | Details form, Email | The only sign of the error is a red outline. No text, no icon, and the labels of all three required fields are red anyway. With low vision, colour blindness or a screen reader, Continue simply seems not to work. | 3.3.1, 3.3.3, 1.4.1 | Under the field, with an icon: "Enter the full email address, for example name@example.com". Move the cursor to the field after Continue. |
| 2 | Details form, "Fields in red are required." | Required is shown by colour alone. | 1.4.1 | Make all labels #1A1D21. Write "Fill in every field unless it is marked optional", and add "(optional)" to Phone and to Allergies or access needs, if they are. |
| 3 | "Book" (twice), "Continue to payment", "Pay £121.00" | White on coral #E8674C is 3.24:1. Text of this size needs 4.5:1. These are the buttons that carry the whole booking. | 1.4.3 | Darker coral, see below. |
| 4 | Class list: the line under the heading, and studio and places left on all three cards | Grey #9AA1A9 on white is 2.61:1. "2 places left" and "Sold out" are among the facts people decide on. | 1.4.3 | #59636C, the grey you already use in the basket: 6.13:1. |
| 5 | Details form, field outlines | #D3D8DD on white is 1.43:1, and it needs 3:1. An empty field such as Phone is almost invisible. | 1.4.11 | #59636C, as on your checkbox. |
| 6 | Basket, plus and bin (both classes) | Each is 18 × 18 px and their centres are 22 px apart. The minimum is 24 × 24, or 24 px between centres. Aiming for one more place can hit the bin. The minus only passes because it has space around it. | 2.5.8 | Make all three 44 × 44 px and move the bin away from the plus, for example to the right edge of the row. |
| 7 | Class list, "moving and cancelling rules" | The link differs from the text around it by colour only (1.68:1 between the two, 3:1 would be needed). | 1.4.1 | Underline it. |

## Colours

| Use | Now | New | On white |
|---|---|---|---|
| Buttons with white text | #E8674C | **#BD4228** | 5.28:1 |
| The same, pointer over or pressed | not shown | #A83B24 | 6.33:1 |
| Secondary text | #9AA1A9 | #59636C | 6.13:1 |
| Field outlines | #D3D8DD | #59636C | 6.13:1 |

The new coral keeps the hue of the old one. You can keep #E8674C for large areas that carry no text. The darker coral comes close to your error red (#B3261E), one more reason why errors need an icon and words.

## Worth doing, though not a failure

- "Or write to the studio" has no link or address. For someone who is stuck, that is the way out. Make it a link.
- Two buttons are both called "Book". A screen reader should hear "Book Hand building, Sat 20 March".

## To write down for your developer

- Spoken names for the icon-only buttons: account, back, and in the basket "One place fewer, Evening wheel", "One place more, Evening wheel", "Remove Evening wheel".
- Autofill for first name, last name, email and phone (1.3.5).
- The new total and the error message are announced without the person having to look for them (4.1.3).
- The three class pictures are marked as decoration if they stay the same illustration.

## What the pictures can't show

Keyboard use and the focus outline, enlarging to 200% and 400%, what a screen reader says, and the payment step. Enlarging matters most here: open the three pages at 400% zoom in a 1280 px window and check that nothing is cut off and no sideways scrolling is needed. If your customer is willing, ask her to try the corrected version.

These are fine and can stay: headings, dates and prices, the footer, the checkbox and the "not held yet" notice (9.29:1).

If you only have an hour, do 1, 3 and 4.
