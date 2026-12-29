# Accessibility review – Sign-up form (web) – 27 December 2026

**The form does not meet WCAG 2.2 AA as described.** I found 11 problems. Two can stop people from signing up at all: the image-only CAPTCHA and the 2-minute reset.

- **Target:** WCAG 2.2 level A and AA
- **Source:** the written description in `signup-form.md`. I had no screens, code or live page.
- **Tools:** a script for contrast ratios
- **Levels:** C = blocks a task for some users, M = makes it hard, m = lesser barrier
- **Findings:** 2 C · 8 M · 1 m
- **Checks:** 12 of 36 checked (9 failed, 1 passed, 2 passed in part). 15 could not be judged and 9 do not apply.
- **Industry:** none given, so no industry-specific rules were applied.

## Fix these first

1. **CAPTCHA:** people who cannot see the images cannot create an account.
2. **2-minute reset:** people who type slowly or use a screen reader or switch can lose everything, repeatedly.
3. **Focus indicator:** sighted keyboard users cannot see where they are. The cause is in the style guide, so other pages probably have the same problem.
4. **Labels and errors:** labels disappear on typing, the date dropdowns have none, and errors show only as a red border.

## Findings

All locations are on the one sign-up page. Codes are from the accessibility checklist I used.

| # | Code | WCAG | Level | Where | Problem and evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C | CAPTCHA | "Pick all images with traffic lights", with no alternative. It depends entirely on sight. | Best: replace it with a check that needs no user action (server-side risk scoring, rate limiting, email confirmation). If a CAPTCHA stays, add a version that uses another sense, such as audio, and a text description of its purpose. | High |
| 2 | AX-14 | 2.2.1 (A) | C | Whole form | The form resets after 2 minutes without a warning. | Remove the limit. If security requires one, warn users, give them at least 20 seconds to extend it with a simple action, and allow at least 10 extensions. Keep the entered data, except the password. | High |
| 3 | AX-11 | 2.4.7 (AA) | M | All links, fields and buttons | The style guide sets `outline: none`, and no replacement is mentioned. | Remove the rule. Add, for example, `:focus-visible { outline: 2px solid <colour>; outline-offset: 2px; }`, with at least 3:1 contrast against adjacent colours. | High, unless a replacement style exists |
| 4 | AX-17 | 3.3.2, 1.3.1 (A) | M | Email, Password, Country | Labels are placeholder text inside the fields. In text fields they vanish on typing, so users cannot check what a field is for. | Put a visible `<label>` above each field, linked with `for`/`id`. Use placeholders for examples only, or not at all. | High |
| 5 | AX-17, AX-06 | 3.3.2, 1.3.1 (A) | M | Date of birth | Three unlabelled dropdowns. Nothing says which is day, month or year. | Use a `<fieldset>` with the legend "Date of birth" and visible labels "Day", "Month" and "Year". Three text fields are often quicker than long lists. | High |
| 6 | AX-18, AX-03 | 3.3.1, 1.4.1 (A); 3.3.3 (AA) | M | Error state | An error is shown only by the border turning red. No text says which field is wrong, why, or how to fix it. | Add an icon and text next to the field, e.g. "Enter an email address in the format name@example.com". Link it with `aria-describedby` and set `aria-invalid="true"`. On submit, move focus to the first invalid field or an error summary. | High |
| 7 | AX-01 | 1.4.3 (AA) | M | "Create account" button | White #FFFFFF on #7FB5FF is **2.11:1**. It needs 4.5:1, or 3:1 for large text, so it fails at any size. | Keep the blue and use dark text: #1A1A1A gives 8.25:1. Or keep white text and darken the button: #1F66CC gives 5.48:1. | High (measured from the stated colours) |
| 8 | AX-29, AX-06 | 1.4.5 (AA); 1.3.1 (A) | M | "Join us today" | The heading is a picture of text. No heading level or alternative text is mentioned. | Use real text in an `<h1>`, styled with CSS. "Create your account" would describe the page better. | High for the image; medium for the missing heading markup |
| 9 | AX-04 | 1.1.1 (A) | M | Logo | No text alternative is given. | Use `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`. | High on the specification; check the build |
| 10 | AX-03 | 1.4.1 (A), closest match | M | "Terms" link | It has the same colour as the body text and no underline, so nothing shows that it is a link. | Underline it. "Terms of service" would also be a clearer name if that is what it opens. | High that it is a barrier; medium on the criterion (see note) |
| 11 | AX-17 | 3.3.2 (A) | m | Required fields | They are marked with a red asterisk, and no legend explains it. | Add "Fields marked * are required" before the first field, or write "(required)" in each label. Also set the `required` attribute. | Medium |

**Notes on the less obvious calls**

- **CAPTCHA:** I did not cite 3.3.8 Accessible Authentication. It covers logging in, not signing up, and at level AA it permits object-recognition tests. The failure here is 1.1.1.
- **Terms link:** 1.4.1 is about relying on colour alone, and this link does not even use colour. An auditor may therefore not record it as a formal failure. Fix it anyway, because people cannot find the terms they may be agreeing to.
- **Required asterisk:** this is not a colour-only problem, because the asterisk is itself a visible symbol. The missing explanation is the problem.
- **Raised levels:** the checklist rates findings 1 and 2 as M by default. I raised them to C because they can block sign-up completely.

## What already works

- The page title "Sign up – Acme" is descriptive (2.4.2).
- Text reflows at 320 px (1.4.10). Enlarging text to 200% still needs a test (1.4.4).
- Country is a native select, which gives good built-in keyboard and screen-reader support. Keep it, but add a real label.
- The wording of the existing heading and labels is understandable (2.4.6). The problem is how they are presented.

## Annotations missing for developers

- **Autofill purpose (1.3.5):** `email`, `new-password`, `bday-day`, `bday-month`, `bday-year`, `country`
- **Names and roles (4.1.2):** accessible names for every field and the CAPTCHA, and whether the date dropdowns are native selects
- **Announcements (4.1.3):** how errors, the time-out warning and the success message are announced without moving focus
- **Order and language:** focus order (2.4.3) and page language (3.1.1)
- **Password rules:** show them before the user types, and allow paste and password managers

## To test on the build and with assistive technology

- **Keyboard only:** complete the whole form, including the CAPTCHA, with no traps
- **Screen reader:** field names, the date group, errors and the CAPTCHA
- **Voice control:** activate fields and the button by their visible names
- **Zoom and spacing:** 200% text, increased text spacing, both screen orientations
- **Measurements I could not make:** contrast of placeholder and body text, field borders, the red border and the asterisk; target sizes of at least 24 × 24 CSS px, or adequate spacing
- **Behaviour:** nothing unexpected happens when a dropdown value changes

Also test with people who use assistive technology. This review does not replace that, and fixing the 11 findings would not by itself prove conformance.

## Risks for legal to confirm

- Accessibility law may apply, depending on your market and service (for example the European Accessibility Act in the EU, or the ADA in the US).
- If creating an account accepts the terms, ask whether a hard-to-find Terms link weakens that acceptance. Also ask whether 3.3.4 (review or correct before a legal commitment) applies.

## Questions for you

1. Does the 2-minute limit run from page load or from the last activity, and is there a security reason for it? The current behaviour fails either way, but the answer decides the fix.
2. Does the style guide define any focus style to replace the outline?
3. Can you share a URL or Figma link? That would let me check most of the open visual items.
