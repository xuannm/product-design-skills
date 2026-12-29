# Potterlane: what gets in the way, WCAG 2.2 AA

**Most likely reason she gave up:** on the details form, a wrong email address is shown only by a thin red outline. There is no message. The instruction above says red means "required", so the outline doesn't even read as an error. She pressed Continue and, as far as she could tell, nothing happened. That is my best guess from the screens, so please ask her which step she stopped at.

I found 7 failures of WCAG 2.2 AA (1 critical, 5 major, 1 minor) and 1 best-practice point. All colours and sizes below are measured on your PNGs, in CSS px.

## What to change

| # | Level | Where | What gets in the way | Change | WCAG |
|---|---|---|---|---|---|
| 1 | Critical | Details form, Email | "edith.marsh@" is wrong, but the only sign is the outline turning from grey to red. No text says what is wrong or how to fix it. People who don't notice red, or who use a screen reader or a magnifier, are stuck. | Put a message with an icon directly under the field: "Enter the full email address, for example name@example.com". Tie it to the field and move focus to the field after Continue. | 3.3.1, 3.3.3, 1.4.1 |
| 2 | Major | Details form, "Fields in red are required" and the labels First name, Last name, Email | Required is told by colour alone. Red also means "error" on the same screen. | Make all labels #1A1D21. Write "(optional)" after Phone and Allergies or access needs, as you already do on the news checkbox, and replace the sentence with "Fill in every field unless it says optional". Keep red for errors only. | 1.4.1, 3.3.2 |
| 3 | Major | Class list: the intro line, and the studio and places line on all three cards | Grey #9AA1A9 on white is 2.6:1; it needs 4.5:1. This text holds the studio, "2 places left", "Sold out" and the advice for beginners. | Use **#59636C** (6.1:1). It is already your grey on the other two screens. | 1.4.3 |
| 4 | Major | Main buttons on all three screens: Book, Continue to payment, Pay £121.00 | White on coral #E8674C is 3.2:1; labels of this size need 4.5:1. | See the coral options below. | 1.4.3 |
| 5 | Major | Details form, borders of First name, Last name, Phone, Allergies | The border #D3D8DD on white is 1.4:1; it needs 3:1. The field is white on white, so the border is the only thing that shows where to click. | Use **#59636C** (6.1:1), the colour your checkbox already has. #7A858F (3.8:1) is the lighter option. | 1.4.11 |
| 6 | Major | Basket, the + and bin buttons in both rows | Each is 18 × 18, and their centres are only 22 apart. The minimum is 24 × 24, or 24 between centres. Someone with a tremor or low vision who wants one more place can delete the class instead. | Make −, + and bin 44 × 44 where possible, 24 × 24 at the very least. Move the bin away from +, for example to the right edge under the price, with the word "Remove". | 2.5.8 |
| 7 | Minor | Class list, "moving and cancelling rules" | The link is told apart from the sentence only by blue against dark grey, 1.7:1 between them. | Underline it. The blue itself is fine (7.0:1). | 1.4.1 |
| 8 | Best practice | Class list, "or write to the studio" | This is the way out for someone who is stuck, but no address or link is shown. No WCAG criterion is broken. | Make it a link to the email address or contact form, and repeat it on the details form and the basket. | none |

## The coral

| Option | Values | Contrast |
|---|---|---|
| **Darker coral, white text (my pick)** | #FFFFFF on **#C4472D** | 4.9:1 |
| Today's coral, dark text | #1A1D21 on #E8674C | 5.2:1 |

Both pass. The first keeps the look of your buttons. The second leaves the brand colour as it is. #E8674C can stay for large shapes and illustrations. If you add a hover colour, make it darker, not lighter.

## Leave as it is

- **"Sold out" button** (2.2:1): disabled buttons are exempt. The same words in the grey line above it are not exempt; that is row 3.
- **The − button**: also 18 × 18, but far enough from + to pass. It should still grow with the other two.
- **Red text #B3261E, the notice in the basket, the footer and the grey #59636C**: all pass.

## Tell your developer

- Names for icon-only controls: the account icon, the back arrow, and in the basket "One place more, Evening wheel, starter", "One place fewer, …" and "Remove Evening wheel, starter from basket".
- Both Book buttons need the class in their name: "Book Evening wheel, starter".
- A new quantity and total, and the form error, should be announced by a screen reader.
- Autofill types on first name, last name, email and phone (1.3.5).
- A visible keyboard focus on everything. None is drawn; a 2 px #1A1D21 outline with a 2 px white gap works on white and beside the coral.

## What pictures can't show

About 14 of the 36 checks could be judged here. Test these on the live site: zoom to 200% and 400% (start here, it is how many people with low vision browse), keyboard only, and a screen reader. The payment step wasn't among the screens and needs the same check. So this is a list of what to fix, not proof that the rest conforms.

If you change only three things this week, take 1, 3 and 4. Then ask the customer to try again with you. Her walkthrough will tell you more than this list.

*Also applied: the e-commerce additions to the review (basket and checkout).*
