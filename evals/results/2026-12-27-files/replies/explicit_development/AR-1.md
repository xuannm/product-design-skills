The most likely reason she gave up is on the details form. After a wrong email address, the page never says that anything is wrong: the only sign is that the border of the Email field turns red. If you use a magnifier or can't see red well, Continue simply doesn't work. That is my reading of the screens, not something she told you, so it is worth asking her where she stopped.

Fix that first (1 and 2). Then change three colours (3 to 5), which removes most of the rest.

## What fails WCAG 2.2 AA

Colours and sizes are measured in your PNGs, in CSS px.

| # | Where | What gets in the way | Change to | Criterion |
|---|---|---|---|---|
| 1 | Details form, Email | The error has no text. The border goes from grey 1 px to red, and the label is red on every required field anyway. People with low vision, colour blindness or a screen reader don't learn what is wrong or where. | Under the field, an icon and "Enter a full email address, like name@example.com". At the top of the form, "There is 1 problem", with a link to the field. | 3.3.1, 3.3.3, 1.4.1 |
| 2 | Details form, "Fields in red are required." | Required is shown by colour only, in the same red family as the error. | All labels in #1A1D21. Write "(optional)" after Phone and after Allergies or access needs, as you already do for the newsletter, and delete the sentence. Keep red for errors. | 1.4.1, 3.3.2 |
| 3 | Book (twice), Continue to payment, Pay £121.00 | White on coral #E8674C is 3.24:1. Text of this size needs 4.5:1. | Coral **#C24329**: 5.09:1 with white, and still clearly your coral. | 1.4.3 |
| 4 | Class list: the sentence under the title, and the studio and places line on all three cards | #9AA1A9 on white is 2.61:1. This is where "Beginners are welcome", "2 places left" and "Sold out" are written. | **#59636C**: 6.13:1. You already use it in the basket. | 1.4.3 |
| 5 | Details form, borders of First name, Last name, Phone, Allergies | #D3D8DD on white is 1.43:1, needs 3:1. An empty field is almost invisible. | **#59636C**, the same as your newsletter checkbox. | 1.4.11 |
| 6 | Basket, − / + / bin on both classes | Each is 18 × 18, and + and the bin are only 4 px apart (22 px centre to centre). The minimum is 24 × 24, or 24 px between centres. Someone adding a place can delete the class. | 44 × 44 each with 8 px between − and +. Move the bin away from +, for example to a "Remove" text button on the right. | 2.5.8 |
| 7 | Class list, "moving and cancelling rules" | Only the blue marks it as a link, and it is 1.68:1 against the text around it (3:1 needed if colour is the only sign). | Underline it. | 1.4.1 |

## Write into the handover

These can't be seen in a picture, but the build fails without them.

- **Names for the icon buttons** (4.1.2): "Account", "Back", "Remove one place, Evening wheel, starter", "Add one place, …", "Remove Evening wheel, starter".
- **Autofill** (1.3.5): mark first name, last name, email and phone with their purpose, so the browser can fill them in. This saves a lot of typing under magnification.
- **Announcements** (4.1.3): after an error, move focus to the message at the top. In the basket, announce the new number of places and total.
- **Pot pictures**: mark as decorative if they stay as they are. Real class photos need a description.

## Not a WCAG failure, but worth doing

- "Write to the studio" is plain text with no link or address. A customer who gets stuck needs it, so make it a link.
- Give the two Book buttons different names for screen readers, such as "Book Hand building".
- Let people undo removing a class from the basket.

The grey "Sold out" button is faint too, but inactive buttons are exempt, and once 4 is fixed the line above it says the same thing legibly.

## What I couldn't check

These three screens can't show the following, and the first matters most for your customer:

- **Zoom:** the page at 200% text size, and at 400% zoom (a 320 px wide window).
- **Keyboard focus:** no focus state is drawn. Every link, field and button needs a visible one.
- **Screen reader and keyboard order**, and the payment step itself.

So this list is not proof that the rest conforms. If she is willing, ask her to try the corrected version. That will tell you more than another review.
