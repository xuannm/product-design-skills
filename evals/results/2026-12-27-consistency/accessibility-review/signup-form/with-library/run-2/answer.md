# Accessibility review – Acme sign-up form (web) – 27 December 2026

**The form does not meet WCAG 2.2 AA.** I found 10 problems. Two can stop people from creating an account at all: the picture-only CAPTCHA and the 2-minute reset.

- **Target:** WCAG 2.2 level A and AA, web
- **Source:** your written description (`signup-form.md`). I had no Figma file, URL or build.
- **Method:** `accessibility-review` skill, 36 checks. Contrast was calculated by script from the hex values you gave.
- **Industry rules:** none applied, because the file doesn't name an industry. If this is a health, finance or children's service, a specialist should check the extra rules.

| Findings by severity | Coverage of the 36 checks |
|---|---|
| 2 C: blocks some users | 8 failed |
| 8 M: makes the task hard | 18 could not be judged from the description |
| 0 m: lesser barrier | 10 do not apply to this one-page form |

No check passed in full. Three parts look fine as described: the page title (2.4.2), reflow at 320 px (1.4.10) and the use of a native select for Country. I haven't tested them.

## Fix these first

1. **CAPTCHA:** blind users cannot get past it.
2. **2-minute reset:** slower users lose everything they typed, without warning.
3. **Focus indicator:** keyboard users cannot see where they are. The cause is in the style guide, so other pages probably have the same problem.
4. **Labels and errors:** users may not know what a field is for, or what went wrong.

## Findings

| # | Code | WCAG | Level | Where | Problem and evidence | Fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C* | CAPTCHA | The only challenge is picking images with traffic lights. People who cannot see the images have no other route. | Prefer a check that needs no user action, such as server-side risk scoring or a honeypot field. If a CAPTCHA stays, offer a second type that uses another sense, such as audio, and give the challenge a text name that states its purpose. | High |
| 2 | AX-14 | 2.2.1 (A) | C* | Whole form | The form resets after 2 minutes without a warning. | Remove the limit. If security requires one, warn the user, allow at least 20 seconds to extend it with one simple action, and let them extend it at least 10 times. Keep the entered data. | High |
| 3 | AX-11 | 2.4.7 (AA) | M | All controls; style guide | `outline: none` removes the focus indicator, and no replacement is described. | Delete the rule. Add one shared style, for example `:focus-visible { outline: 2px solid #10233F; outline-offset: 2px; }`. Check that it has at least 3:1 contrast with the page background. | High |
| 4 | AX-17 | 3.3.2, 1.3.1 (A) | M | Date of birth | Three dropdowns have no labels, so nothing says which is day, month or year. | Group them in a `fieldset` with the legend "Date of birth", and label each one "Day", "Month" and "Year". Consider three short text fields, which avoid a long year list. | High |
| 5 | AX-17 | 3.3.2 (A) | M | Email, Password, Country | The label is placeholder text, which disappears once the field has a value. | Put a visible `<label>` above each field and connect it in code. Use placeholders only for optional examples, or not at all. | High that it is a barrier; medium as a strict WCAG failure, because interpretations differ |
| 6 | AX-17 | 3.3.2 (A) | M | Required fields | A red asterisk marks required fields, but nothing explains it. | Write "(required)" in the label, or explain the asterisk above the first field. Also set `required` in code. | Medium |
| 7 | AX-03, AX-18 | 1.4.1, 3.3.1 (A); 3.3.3 (AA) | M | Error state | Only the border colour changes. There is no text saying which field is wrong or how to fix it. | Add an icon and a message below the field, for example "Enter an email address in the format name@example.com". Set `aria-invalid` and connect the message with `aria-describedby`. | High |
| 8 | AX-01 | 1.4.3 (AA) | M | "Create account" button | White #FFFFFF on #7FB5FF is **2.11:1**. It needs 4.5:1, or 3:1 if the text is large. It fails both. | Keep white text on a darker blue, such as #1F66C7 (5.55:1), or keep the light blue with dark text, such as #10233F (7.46:1). | High |
| 9 | AX-29, AX-04 | 1.4.5 (AA), 1.1.1 (A) | M | Heading and logo | "Join us today" is a picture of text. The logo has no alternative text. | Make the heading a real `<h1>` styled with CSS. Give the logo `alt="Acme"`, or the link's purpose if it is a link. | High; whether the heading image has alternative text is not stated |
| 10 | AX-03 | 1.4.1 (A) | M | "Terms" link | It has the same colour as the body text and no underline, so nobody can see that it is a link. | Underline it. | High that it is a barrier; medium as a 1.4.1 failure, because here colour doesn't mark the link either |

\* The skill rates these checks M by default. I raised them to C because they can stop a user from finishing.

**A note on the CAPTCHA:** I did not report it under 3.3.8 Accessible Authentication. That criterion concerns logging in, and its AA level allows object-recognition tests. The failure is under 1.1.1. An audio option would meet 1.1.1 but can still exclude deafblind users, so removing the puzzle is the better fix.

## Annotations missing for developers

- **Autofill (1.3.5):** `email`, `new-password`, `bday-day`, `bday-month`, `bday-year` and `country`.
- **Structure and order:** heading level, page regions, reading order and focus order.
- **Names in code:** the accessible name of every field. The button's name must contain "Create account".
- **Errors:** when validation runs, where focus goes after a failed submit, and how messages are announced (4.1.3).
- **Language:** the `lang` value of the page.
- **Password:** the rules, shown before the user types.

## To test on the build and with assistive technology

- **Keyboard only:** complete the form, including the CAPTCHA, with no trap.
- **Screen reader:** field names, the date group, required state and errors. Try NVDA with Firefox or Chrome, and VoiceOver with Safari.
- **Zoom and spacing:** text at 200%, the 320 px reflow you describe, and increased text spacing.
- **Sizes and colours not in the file:** targets of at least 24 × 24 CSS px; contrast of placeholder text, body text, field borders and the red error border.
- **Password field:** paste and password managers work.
- **Voice control:** saying "Click Create account" works.
- **People:** include users who rely on assistive technology. This review does not replace that.

## Risks for legal to confirm

- **Accessibility law:** which one applies depends on your market and service, for example the European Accessibility Act in the EU.
- **Date of birth:** confirm that you need it, and what happens when a child signs up. If you don't need it, removing it also removes finding 4.
- **Terms:** if creating an account means accepting them, a link nobody can see may weaken that consent. If it creates a legal commitment, users must also be able to check, correct or reverse the submission (3.3.4).

## Questions for you

1. Which markets and industry is this for?
2. Is the 2-minute reset a security requirement, or a default nobody chose?
3. Can you share the Figma file or a build? Most of the 18 open checks could then be judged.
