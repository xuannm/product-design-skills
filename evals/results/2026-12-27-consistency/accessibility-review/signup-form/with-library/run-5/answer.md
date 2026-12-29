# Accessibility review – sign-up form (web) – 27 December 2026

**The form does not meet WCAG 2.2 AA as described.** There are 11 findings: 10 fail at least one criterion, and 1 is a usability problem that is not a clear failure. Two of them can stop people signing up at all: the CAPTCHA and the 2-minute reset.

- **Target:** WCAG 2.2 AA, web
- **Source:** your written description (`signup-form.md`). I have not seen the screen, code or a live page.
- **Tools:** a script for the WCAG contrast formula
- **Industry pack:** none applied
- **Levels:** C blocks the task for some users, M makes it hard, m is a lesser barrier
- **Summary:** 2 C, 7 M, 2 m. Of 36 checks, 10 could be judged (8 failed, 2 passed), 7 do not apply and 19 need more material.

## Fix these first

1. **Replace the CAPTCHA or add an alternative.** Blind users cannot complete it.
2. **Remove the 2-minute reset.** People who type slowly, or use a screen reader or switch, can lose everything repeatedly.
3. **Restore a visible focus indicator.** Without it, keyboard users cannot see where they are. The cause is in the style guide, so other pages are probably affected too.
4. **Add visible labels and written error messages.** This covers findings 4 to 7.

## Findings

"Measured" means calculated from your values. "Inferred" means taken from the description and not seen on screen.

| # | Code | WCAG | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C | CAPTCHA | It relies on sight alone. | "Pick all images with traffic lights; no alternative" | Best: use a check that needs no user action, such as server-side risk scoring, a hidden trap field or email confirmation. If a CAPTCHA stays, add a version for another sense, such as audio, and a text alternative that says what it is for. | Inferred |
| 2 | AX-14 | 2.2.1 (A) | C | Whole form | A time limit clears the form without warning. | "Resets after 2 minutes without a warning" | Remove the limit. If security requires one, warn users, give them at least 20 seconds to extend it with a simple action, and allow at least 10 extensions. Keep the entered data. | Inferred |
| 3 | AX-11 | 2.4.7 (AA) | M | All interactive elements | Keyboard focus is not visible. | Style guide: `outline: none` | Remove that rule. Add for example a 2 px outline with a 2 px offset, at least 3:1 against the colours next to it. | Inferred; confirm that no replacement style exists |
| 4 | AX-18, AX-03 | 3.3.1 (A), 1.4.1 (A), 3.3.3 (AA) | M | Error state | An error shows only as a colour change. Nothing says which field is wrong or how to fix it. | "The field border turns red" | Add text below the field, for example "Enter an email address in the format name@example.com". Add an icon, and link the text to the field with `aria-describedby` and `aria-invalid`. | Inferred |
| 5 | AX-17 | 3.3.2 (A); probably 1.3.1 and 4.1.2 (A) | M | Date of birth | Users cannot tell reliably which dropdown is day, month or year. | "Three unlabeled dropdowns" | Group them in a `fieldset` with the legend "Date of birth", and give each a visible label: Day, Month, Year. Three short text fields are often quicker than a long year list. | Inferred; check 1.3.1 and 4.1.2 in code |
| 6 | AX-17 | 3.3.2 (A) | M | Fields with placeholder labels | The label disappears once the user types, so entries are hard to check or correct. | "Labels are placeholder text inside the fields" | Put a permanent `<label>` above every field, including Country. Use placeholders only for examples, or not at all. | Inferred |
| 7 | AX-17 | 3.3.2 (A) | m | Required fields | The asterisk is never explained. | "Red asterisk only; no legend" | Write "(required)" in the label, or add "* Required" above the first field. Add the `required` attribute. | Inferred |
| 8 | AX-01 | 1.4.3 (AA) | M | "Create account" button | The text contrast is too low. It would fail even as large text (3:1). | #FFFFFF on #7FB5FF = **2.1:1**; needs 4.5:1 | Keep the blue and use dark text: #1A1A1A gives 8.3:1. Or keep white text and darken the button: #1F66C1 gives 5.6:1. | Measured |
| 9 | AX-29 | 1.4.5 (AA) | M | Heading "Join us today" | The heading is a picture of text, so users cannot restyle it and it may blur when enlarged. | "Heading is an image of the words" | Use a real `<h1>` with a web font. If the image stays for now, give it the alt text "Join us today" inside the `<h1>`; that does not fix 1.4.5. | Inferred |
| 10 | AX-04 | 1.1.1 (A) | M | Logo | A screen reader may skip it or read the file name. | "No alternative text given" | Use `alt="Acme"`, or `alt="Acme home"` if it links to the home page. | Inferred; check the code |
| 11 | AX-03 | Related to 1.4.1; **not a clear failure** | m | "Terms" link | Nobody can see that it is a link. 1.4.1 covers differences shown by colour alone, and here there is no visible difference at all. | "Same colour as the text, no underline" | Underline it. | Inferred |

## What passes as described

- **Page title:** "Sign up – Acme" is clear (2.4.2).
- **Wording:** "Create account" and "Terms" say what they do (2.4.4, 2.4.6).
- **Reflow:** text is reported to reflow at 320 px (1.4.10). I have not verified this, and zoom to 200% is still open.
- **Country:** a native select is a good choice, because the browser supplies its role and keyboard behaviour. It still needs a proper label.

**A common misreading:** I have not reported the CAPTCHA under 3.3.8 Accessible Authentication. That criterion covers logging in, not creating an account, and its AA level allows object recognition. The CAPTCHA fails under 1.1.1. If your login page uses it too, 1.1.1 applies there as well.

## Notes missing for developers

- **Autofill (1.3.5):** `email`, `new-password`, `bday-day`, `bday-month`, `bday-year`, and `country` or `country-name`, depending on the values used.
- **Structure and order:** heading level, page language, reading order and focus order.
- **Errors:** when they appear, where focus goes, and how they are announced (4.1.3).
- **Password:** any rules should be visible before typing, and pasting should be allowed.

## Still to check

**From the design file**
- Contrast of placeholder text, field borders, the red asterisk and the red error border
- Target sizes, at least 24 × 24 CSS px or enough spacing, including the CAPTCHA tiles

**On the build**
- Complete the form by keyboard only, including the date dropdowns and CAPTCHA
- Complete it with a screen reader and with voice control
- Zoom to 200%, apply increased text spacing, and rotate the screen
- Check that choosing a dropdown value does not trigger an unexpected change
- Check consistent navigation, help and component names against other pages

Then test with people who use assistive technology. This review does not replace that, and fixing these findings would not by itself prove conformance.

## Risks for legal to confirm

- Accessibility law may apply, depending on your market and service, for example the European Accessibility Act in the EU or the ADA in the US.
- If signing up means accepting the Terms, a link that users cannot recognise may weaken that consent.
- A privacy specialist should check whether you need the full date of birth. If not, removing it also removes finding 5.

## Questions for you

1. Does the 2-minute limit run from page load or from the last activity, and is there a security reason for it?
2. Does the style guide define any replacement for the removed outline?
3. Which markets will this launch in?
4. Can you share the Figma file or a test URL? That would let me check most of the open points.
