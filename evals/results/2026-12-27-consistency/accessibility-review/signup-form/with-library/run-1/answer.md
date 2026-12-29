# Accessibility review – Acme sign-up form – 2026-12-27

**Target:** WCAG 2.2 level A and AA · **Platform:** web · **Source:** `signup-form.md` (a written description; no Figma file, URL or code) · **Tools:** contrast calculated with the WCAG formula

**The form does not meet WCAG 2.2 AA as described.** Some people cannot finish signing up: the CAPTCHA has no alternative, errors are shown only by a red border, and the form erases itself after 2 minutes.

**Summary:** 11 findings: 3 C · 8 M · 0 m
**Checks (36):** 8 failed · 2 passed · 5 not applicable · 21 could not be judged from a description

Levels: **C** blocks the task for some users, **M** makes it hard, **m** is a lesser barrier. I raised findings 1–3 from the checklist's usual M to C because here they can stop someone from creating an account.

## Fix these first

1. **CAPTCHA:** replace it with a check that needs no puzzle. Blind users cannot pass it today.
2. **2-minute reset:** remove it. Anyone who types slowly or uses a screen reader or switch may lose everything, without knowing why.
3. **Errors:** say in text which field is wrong and how to fix it.
4. **Labels:** put a visible label above every field, including day, month and year.
5. **Focus indicator:** delete `outline: none` from the style guide. This probably affects every page that uses it, not only this form.

## Findings

| # | Code | WCAG | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | **C** | CAPTCHA | The only way through is visual. People who are blind or have low vision are locked out. | "pick all images with traffic lights; no alternative" | Best: a check with no user task, such as a hidden trap field, rate limiting and email confirmation. If a CAPTCHA must stay, say in text what it is for and offer a version using another sense, such as audio. Audio alone still excludes deafblind users, so add a support route. | High |
| 2 | AX-14 | 2.2.1 (A) | **C** | Whole form | Entered data is lost with no warning and no way to extend the time. | "resets after 2 minutes without a warning" | Remove the limit. If security truly needs one, warn first, give at least 20 seconds to extend with a simple action, and allow at least 10 extensions. | High |
| 3 | AX-18, AX-03 | 3.3.1 (A), 1.4.1 (A), 3.3.3 (AA) | **C** | Error state, all fields | The error is colour only. Screen reader users get no message, colour-blind users may miss it, and nobody learns what to correct. | "the field border turns red" | Add an icon and a text message below the field, e.g. "Enter an email address like name@example.com". Link the message to the field, keep what was typed, and move focus to the first invalid field on submit. | High |
| 4 | AX-17 | 3.3.2 (A) | M | Email, Password, Country | The label disappears once the field has a value, so users cannot check what a field is for. | "Labels are placeholder text inside the fields" | Permanent visible label above each field. Use hint text below the label for format or password rules. | High |
| 5 | AX-17 | 3.3.2 (A); probably 1.3.1 and 4.1.2 (A) | M | Date of birth | Three dropdowns with nothing to say which is day, month or year. | "three unlabeled dropdowns" | Group label "Date of birth", plus visible labels "Day", "Month", "Year". Consider typed fields for day and year: long lists are slow by keyboard. | High for 3.3.2; confirm the others in code |
| 6 | AX-11 | 2.4.7 (AA) | M | All links, fields and buttons | Keyboard users cannot see where they are. | Style guide: "outline: none" | Restore a visible indicator, e.g. a 2 px outline with a 2 px gap, at least 3:1 against the colours next to it. `:focus-visible` can limit it mainly to keyboard use. | High, unless another focus style exists |
| 7 | AX-01 | 1.4.3 (AA) | M | "Create account" button | The label is too faint. | #FFFFFF on #7FB5FF = **2.11:1**. Needs 4.5:1, or 3:1 for large text, so it fails at any size. | Keep the blue with black text (9.96:1), or keep white text on a darker blue such as #0B57D0 (6.39:1). Check hover and pressed states too. | High (calculated) |
| 8 | AX-17 | 3.3.2 (A) | M | Required fields | The asterisk is never explained. | "red asterisk only; no legend" | Write "(required)" in the label. If most fields are required, mark only the optional ones. At minimum add "* means required" above the first field. Also set `required` in code. | High |
| 9 | AX-03 | Nearest: 1.4.1 (A) | M | "Terms" link | Nothing shows that it is a link, so people may agree to terms they never found. | "same colour as the text, no underline" | Underline it. | High on the problem; medium on the criterion (see note) |
| 10 | AX-29 | 1.4.5 (AA) | M | Heading "Join us today" | Text in a picture blurs when enlarged and ignores users' font and colour settings. | "an image of the words" | Real text styled with CSS, marked up as the page's `h1`. | High |
| 11 | AX-04 | 1.1.1 (A) | M | Logo; possibly the heading image | A screen reader may skip the image or read out a file name. | "no alternative text given" for the logo; none mentioned for the heading | Logo: `alt="Acme"`, or "Acme home" if it links home. The heading needs none once it is real text. | High for the logo; confirm the heading |

**Notes on the criteria**
- **Asterisk (8):** I did not report this as colour alone. The asterisk is a symbol, so it is visible without colour. The missing explanation is the problem.
- **Terms (9):** 1.4.1 covers links marked *only* by colour. Here there is no marking at all, so an auditor may record it as a usability problem instead. Fix it either way.
- **CAPTCHA (1):** I did not report 3.3.8 Accessible Authentication. It covers authentication such as logging in, and at level AA it allows object recognition. Do not reuse this puzzle at login, though: it is still hard for many people.

## What already works
- The page title "Sign up – Acme" is clear (2.4.2).
- Text reflows at 320 px (1.4.10), as stated. Confirm it on the build, including the CAPTCHA.
- Country is a native select, a good base for keyboard and screen reader use. It still needs a real label.
- The logo may stay an image: logos are exempt from the images-of-text rule.

## Annotations missing for developers

| Element | Specify |
|---|---|
| Email | `<label>`, `type="email"`, `autocomplete="email"` |
| Password | `<label>`, `autocomplete="new-password"`, rules visible before typing, pasting allowed |
| Date of birth | `<fieldset>` with `<legend>`; a label for each part; `autocomplete` = `bday-day`, `bday-month`, `bday-year` |
| Country | `<label>`, `autocomplete="country"` for country codes or `country-name` for names |
| Errors | `aria-invalid="true"`; message linked with `aria-describedby`; any summary or status that appears without moving focus is announced (4.1.3) |
| Page | `lang`, one `h1`, landmarks, focus order that follows the visual order |

`autocomplete` on email, date of birth and country falls under 1.3.5 (AA). The description does not mention it, so I list it here and not as a failure.

## To test on the build and with assistive technology
- **Keyboard only:** complete the form, including the CAPTCHA, with no trap and a logical order.
- **Screen reader:** names of all fields, the date group, required state and error announcements.
- **Contrast not given:** labels and hints, the red asterisk, the "Terms" text, field borders and the red error border.
- **Size and zoom:** targets at least 24 × 24 CSS px or with enough spacing; text at 200%; increased text spacing; both orientations.
- **Behaviour:** choosing a country or date does not trigger an unexpected change; voice control works with the visible labels.
- **Rest of the site:** consistent navigation and help, a skip link, more than one way to reach pages.

Include people who use assistive technology in the testing. This review does not replace that, and fixing these 11 findings does not by itself prove conformance.

## Risks for legal to confirm
- **Accessibility law:** which rules apply depends on your market and service, for example the European Accessibility Act in the EU or the ADA in the US.
- **Terms:** whether agreement is valid when the link cannot be recognised.
- **Date of birth:** whether you need it at all. If you only need to confirm a minimum age, a simpler question may do, and would remove three fields.

No industry was named, so I applied no industry-specific rules. A specialist should check any that apply, such as age or identity checks.

## Questions for you
1. Why does the form reset after 2 minutes? If there is no firm security reason, remove the timer.
2. Does any other focus style replace the removed outline?
3. Which markets and industry is this for?
4. Can you share a Figma link or a URL? I could then check many of the 21 open points.
