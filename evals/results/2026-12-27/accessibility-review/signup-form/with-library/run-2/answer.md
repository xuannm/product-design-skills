# Accessibility review – sign-up form (web) – 27 December 2026

**The form does not meet WCAG 2.2 AA as described.** I found 11 problems. Two of them can stop some people from creating an account at all: the image-only CAPTCHA and the 2-minute reset.

- **Target:** WCAG 2.2 level A and AA
- **Source:** the written description in `signup-form.md`. I had no Figma file, screenshot or live page.
- **Tools:** contrast calculated with the WCAG formula; nothing else was measured
- **Severity:** 2 C (blocks a task for some users) · 9 M (makes it hard) · 0 m (lesser barrier)
- **Coverage:** 36 checks in total: 8 failed, 1 passed, 17 could not be judged, 10 do not apply to this page
- **Industry:** no industry-specific rules applied, because the file names no industry

## Fix first

1. **CAPTCHA:** replace it with a check that needs no user action, or add a non-visual alternative.
2. **2-minute reset:** remove it, or warn people and let them extend.
3. **Labels:** put a visible label above every field, including Day, Month and Year.
4. **Errors:** say in text what is wrong and how to fix it.
5. **Focus:** remove `outline: none` from the style guide. This probably affects other pages too.

## Findings

| # | Code | WCAG | Severity | Where | Problem and evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C | CAPTCHA | It asks for all images with traffic lights and has "no alternative". People who cannot see the images cannot sign up. | Use a server-side or invisible bot check. If a CAPTCHA must stay, offer a form that uses another sense, such as audio, and a text description of its purpose. Offer a support route for people who can use neither. | High |
| 2 | AX-14 | 2.2.1 (A) | C | Whole form | The form resets after 2 minutes without a warning. People who type slowly or use a screen reader or switch can lose their data every time. | Remove the limit. Otherwise, warn before it ends, give at least 20 seconds to extend with one simple action, and allow at least 10 extensions. Keep the entered data. | High |
| 3 | AX-17 | 3.3.2 (A), 1.3.1 (A), 4.1.2 (A) | M | Date of birth | Three unlabeled dropdowns. Nothing says which is day, month or year. | Group them under "Date of birth" (`fieldset` and `legend`), with visible labels "Day", "Month" and "Year". | High |
| 4 | AX-17 | 3.3.2 (A) | M | Email, Password, Country | Labels are placeholder text, so they disappear once the user types and cannot be checked afterwards. | Put a persistent label above each field, linked with `for` and `id`. Keep hints below the label. | High on the barrier; medium on strict failure, because the label is visible at first |
| 5 | AX-18, AX-03 | 3.3.1 (A), 1.4.1 (A), 3.3.3 (AA) | M | Error state | The only signal is a red border. There is no text or icon, so the error is invisible to screen reader users and easy to miss with colour blindness. | Add a message next to the field, such as "Enter an email address like name@example.com". Link it with `aria-describedby` and set `aria-invalid`. | High |
| 6 | AX-11 | 2.4.7 (AA) | M | All interactive elements | The style guide removes the focus indicator (`outline: none`) and no replacement is described. Keyboard users cannot see where they are. | Use `:focus-visible` with, for example, a 2 px outline and 2 px offset, at 3:1 or more against adjacent colours. | High |
| 7 | AX-01 | 1.4.3 (AA) | M | "Create account" button | White #FFFFFF on #7FB5FF is **2.11:1**. It needs 4.5:1, and would fail even the 3:1 large-text limit. | Keep white text and darken the button to #1F6FD6 (**4.88:1**), or keep the blue and use #0B1F3A text (**7.83:1**). Check hover, pressed and disabled states too. | High (calculated) |
| 8 | AX-29 | 1.4.5 (AA) | M | Heading | "Join us today" is a picture of text. It cannot adapt to the user's font, spacing or colours. | Use real text in an `h1`, styled with CSS. "Create your Acme account" would also describe the page better. | High |
| 9 | AX-04 | 1.1.1 (A) | M | Logo | No alternative text is given. | Use `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`. | High |
| 10 | AX-03 | 1.4.1 (A) | M | "Terms" link | It has the same colour as the text and no underline, so nobody can see that it is a link. | Underline it. "Terms of service" is also a clearer name. | High on the barrier; medium on the criterion, which is about relying on colour, while here there is no cue at all |
| 11 | AX-17 | 3.3.2 (A) | M | Required fields | A red asterisk is the only mark and no legend explains it. | Add "Fields marked * are required" before the first field, or write "(required)" in the label. Also set the `required` attribute. | Medium: the asterisk is a shape as well as a colour, so the main gap is the missing explanation |

I rated findings 1 and 2 as C, above the checklist's default of M, because here they can prevent sign-up completely.

## What already works

- **Page title:** "Sign up – Acme" is clear (2.4.2).
- **Reflow:** the text reflows at 320 px (1.4.10). Zooming text to 200% still needs a test.
- **Country:** a native select is a good base for keyboard and screen reader use. It still needs a proper label.

**The CAPTCHA and 3.3.8:** I did not report it under Accessible Authentication. That criterion covers authentication steps, and its AA level exempts object recognition such as finding traffic lights. The failure is under 1.1.1.

## Missing from the developer specification

- **Autofill (1.3.5):** `email`, `bday-day`, `bday-month`, `bday-year` and `country`. Use `new-password` for the password.
- **Error announcement (4.1.3):** how errors reach screen readers, and where focus goes after a failed submit.
- **Structure (1.3.1):** heading level, form landmark and field grouping.
- **Focus order (2.4.3):** the intended order through the fields, CAPTCHA, link and button.
- **Password rules (3.3.2):** if there are any, show them before the user types.
- **Page language (3.1.1):** the `lang` value.

## To test on the build

- Complete the form with only a keyboard, including the CAPTCHA.
- Complete it with a screen reader, such as NVDA or VoiceOver. Listen for names, required states and errors.
- Zoom text to 200%, and apply increased text spacing (1.4.12).
- Measure target sizes (24 × 24 CSS px minimum), and the contrast of field borders, the red error border, placeholders and body text.
- Check that choosing a country or date does not trigger an unexpected change (3.2.2).
- Check speech control: visible labels must match accessible names (2.5.3).

This review does not replace testing with people who use assistive technology. Fixing these 11 items would not by itself prove conformance.

## For legal to confirm

- Which accessibility laws apply in your markets, for example the European Accessibility Act in the EU or the ADA in the US.
- Whether creating an account is a legal commitment. If so, users need a way to review, correct or reverse it (3.3.4).
- Whether the hard-to-see Terms link weakens users' acceptance of the terms.

## Questions for you

1. Which markets will this launch in?
2. Why does the form reset after 2 minutes? If it is for security, a longer limit with a warning may be enough.
3. Can you share the Figma link or a test URL? I could then check many of the 17 open items.
