# Potterlane: what blocks people on these three screens

The most likely place your customer gave up is the details form. When an email is wrong, the only sign is a red outline on the field. No text says that anything is wrong, and the outline sits about 270 px above the button she just pressed. If she zooms in, or can't tell the red from the grey, it looks as if Continue does nothing. Pale grey text and white-on-coral buttons make the way there harder. That is my reading from the screens, so ask her if she is willing to tell you.

I found 7 failures of WCAG 2.2 AA. Sizes are CSS px, colours are measured from your PNGs.

## Fix these, most serious first

**1. The email error has no message** (details form, Email field) · 3.3.1 Error Identification, 3.3.3 Error Suggestion, 1.4.1 Use of Color
- Now: the outline changes from grey `#D3D8DD` to red `#C62828`. That is all.
- Change: put a message with an icon directly under the field, for example "Enter the full email address, like name@example.com". Move keyboard focus to the field when Continue is pressed, so that magnifiers and screen readers land there. In code, link the message to the field (`aria-describedby`) and set `aria-invalid="true"`.

**2. White text on coral is too weak** (Book, Continue to payment, Pay £121.00) · 1.4.3 Contrast
- Now: white on `#E8674C` is 3.24:1. It needs 4.5:1, because at about 16 to 18 px semibold this doesn't count as large text.
- Change: use the darker coral below.

**3. Pale grey text is hard to read** (class list) · 1.4.3 Contrast
- Now: `#9AA1A9` on white is 2.61:1; it needs 4.5:1. It is used for the intro under the heading and for the studio and places line on all three cards. So "2 places left" and "Sold out" are among the faintest text on the page.
- Change: `#59636C`, 6.13:1. You already use it in the basket.

**4. Required fields are marked by red only** (details form, "Fields in red are required") · 1.4.1 Use of Color
- Someone who can't see the red can't tell which fields are required. The red also makes First name and Last name look like errors next to the real one.
- Change: make all labels dark. Write "(optional)" after Phone and Allergies or access needs, as you already do on the newsletter box, and replace the sentence with "Fill in every field unless it says optional." Set `required` in code.

**5. Field outlines are nearly invisible** (First name, Last name, Phone, Allergies) · 1.4.11 Non-text Contrast
- Now: `#D3D8DD` on white is 1.43:1; it needs 3:1. An empty field such as Phone almost disappears.
- Change: `#59636C`, the same as your checkbox outline.

**6. Plus and bin are too small and too close** (basket, both classes) · 2.5.8 Target Size (Minimum)
- Now: the buttons are 18 × 18 px, and plus and bin are only 4 px apart. The minimum is 24 × 24 px, or enough empty space around a smaller button, which these two don't have. A slip on "add one" removes the class.
- Change: make all three buttons 44 × 44 px (24 is the minimum, 44 is comfortable) with at least 8 px between them. Move the bin away from the counter, for example to a "Remove" text button at the right edge of the row, and offer Undo after removing.
- If the PNG shows only the icon frame and the clickable area is already bigger, check that area instead.

**7. The link looks like ordinary text** (class list, "moving and cancelling rules") · 1.4.1 Use of Color
- Now: it differs from the text around it by colour only, blue `#3A5A86` against `#33383D`, a difference of 1.68:1 where 3:1 would be needed.
- Change: underline it. The blue can stay.

## Colours

| Use | Now | Suggested | Contrast |
|---|---|---|---|
| Buttons, with white text | `#E8674C` | `#C7432A` | 4.92:1 |
| Button, hover and pressed | not shown | `#A8351D` | 6.58:1 |
| Secondary text | `#9AA1A9` | `#59636C` | 6.13:1 |
| Field outline | `#D3D8DD` | `#59636C` | 6.13:1 |

`#C7432A` keeps close to the same hue, just deeper. The bright coral can stay for illustrations and large areas without text.

## Worth doing, not a failure

- "Sold out" on the grey button is 2.16:1. Disabled buttons are exempt, but this is information people want. Once the line above it is dark enough (point 3), the button text is no longer the only source.
- "or write to the studio" gives no address or link. Make it one: it is the way out for someone who is stuck.

## What the pictures can't show

Have these checked in the live site before you say it meets AA:
- Everything works by keyboard alone, with a clearly visible focus outline.
- At 400% zoom (a 320 px wide view) nothing is cut off or needs sideways scrolling. For your customer this matters as much as the colours.
- Icon buttons have names, such as "Account", "Back" and "Add a place, Hand building". The three Book buttons should each name their class.
- When a quantity changes, the new total is announced to screen readers.
- Name, email and phone fields have `autocomplete` set.

The dark main text, the text in the "not held yet" notice (9.29:1), the checkbox outline and the footer are all fine as they are.

**Order of work:** the error message first, then the three colour values, which fix points 2, 3 and 5 everywhere at once, then the basket buttons. Then ask the customer to try again. Her answer will tell you more than another check.
