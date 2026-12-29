# Accessibility review – Sign-up form (web) – 2026-12-27

**The form does not meet WCAG 2.2 AA as described.** I found 11 problems. Two can stop people from signing up at all: the picture CAPTCHA and the 2-minute reset. Fix those first, then the errors, focus indicator and labels.

Target: WCAG 2.2 AA · Web · Source: `signup-form.md` (a written description; no screens, code or live page) · Tools: contrast calculated by script

**Summary:** 2 C · 8 M · 1 m. Of 36 checks: 8 failed, 3 passed in part, 11 did not apply, 14 could not be judged.

*C = blocks the task for some users, M = makes it hard, m = lesser barrier. AX codes are the checklist's own numbers.*

## Findings

| # | Code | WCAG | Level | Where | Problem and evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C | CAPTCHA | It asks users to pick images with traffic lights, with "no alternative". Blind users, and many with low vision, cannot get past it. | Replace it with a check that needs no user task, such as server-side risk scoring or email confirmation. If it stays, describe its purpose in text and offer a version using another sense, such as audio. Audio alone still excludes deafblind users. | High |
| 2 | AX-14 | 2.2.1 (A) | C¹ | Whole form | The form resets after 2 minutes without a warning. People who type slowly or use a screen reader or switch may never finish. | Remove the limit. If security requires one, warn users, give them at least 20 seconds to extend with one simple action, and allow at least 10 extensions. Keep the data entered. | High |
| 3 | AX-18, AX-03 | 3.3.1 (A), 1.4.1 (A), 3.3.3 (AA) | M | Error state | The only change is a red border. Nothing says which field is wrong, why, or how to fix it. Some users will not notice the colour. | Add a text message beside the field, e.g. "Enter an email address like name@example.com". Add an icon, and link the message to the field in code. | High |
| 4 | AX-11 | 2.4.7 (AA) | M | All controls | The style guide sets `outline: none` and names no replacement. Keyboard users cannot see where they are. | Remove that rule. Specify a visible style, e.g. a 2 px outline with a 2 px offset and at least 3:1 contrast. | High, unless a replacement exists elsewhere |
| 5 | AX-17 | 3.3.2 (A); probably 1.3.1, 4.1.2 (A) | M | Date of birth | Three unlabeled dropdowns. Users cannot reliably tell day from month, and a screen reader may announce no name. | Add a visible group label "Date of birth", plus "Day", "Month" and "Year" on the dropdowns. Use `fieldset` and `legend`. | High for 3.3.2; the other two need the code |
| 6 | AX-17 | 3.3.2 (A) | M | Email, Password, Country | The label is placeholder text, so it disappears once there is a value. Users cannot check what a field is for. | Put a permanent `<label>` above each field. Use placeholders only for optional examples, or not at all. | High as a barrier; reviewers differ on whether placeholder-only labels strictly fail 3.3.2 |
| 7 | AX-01 | 1.4.3 (AA) | M | "Create account" button | #FFFFFF on #7FB5FF = **2.11:1**. It needs 4.5:1, or 3:1 for large text, so it fails at any size. | Keep the blue and use #1A1A1A text (8.25:1), or keep white text on a darker blue such as #1A66D6 (5.36:1). | High |
| 8 | AX-29 | 1.4.5 (AA) | M | Heading | "Join us today" is an image of words. It cannot adapt to users' text settings and may blur when enlarged. | Use real text in an `<h1>`, styled with CSS. "Create your Acme account" would also state the purpose better. | High |
| 9 | AX-04 | 1.1.1 (A) | M | Logo | No alternative text is given. The heading image has none stated either. | Use `alt="Acme"`, or "Acme home" if the logo links there. Finding 8's fix covers the heading. | High for the design; check the build |
| 10 | AX-17 | 3.3.2 (A) | m | Required fields | A red asterisk with no legend, so its meaning is left to guesswork. | State "Required fields are marked *" before the first field, or write "(required)" in the labels. Also use the `required` attribute. | Medium |
| 11 | AX-03 | No clear AA failure | M | "Terms" link | Same colour as the text and no underline, so sighted users cannot tell it is a link. | Underline it. | High as a barrier |

¹ The checklist rates time limits M. I raised this one because it can prevent completion.

### Three points that are easy to misreport
- **CAPTCHA:** it fails 1.1.1, not 3.3.8 Accessible Authentication. That criterion covers logging in, and its AA level allows object recognition. Check your sign-in page separately.
- **"Terms" link:** 1.4.1 is about relying on colour alone. Here there is no visual cue at all, so I report a barrier rather than a certain failure.
- **Red asterisk:** it is a symbol, so it does not rely on colour alone. The problem is the missing explanation.

## What already works
- The page title, "Sign up – Acme", is descriptive (2.4.2).
- Text is reported to reflow at 320 px (1.4.10). Zoom to 200% is not mentioned.
- Country is a native select, a good base for keyboard and screen-reader support. It still needs a label.

## Annotations missing for developers
- **Autofill (1.3.5):** `email`, `country`, `bday-day`, `bday-month`, `bday-year`. Use `new-password` for the password.
- **Structure:** heading level, field grouping, focus order and page language.
- **Errors:** `aria-invalid`, `aria-describedby`, and where focus goes after a failed submit. If a message appears without moving focus, it must be announced (4.1.3).
- **Password:** the rules, shown before typing. Allow paste and password managers.

Example for one field in its error state:

```html
<label for="email">Email (required)</label>
<input id="email" name="email" type="email" autocomplete="email"
       required aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter an email address like name@example.com</p>
```

## To test on the build and with assistive technology
- Complete the form by keyboard only, including the CAPTCHA and dropdowns.
- Complete it with a screen reader: names, required state, group label and errors.
- Zoom to 200%, apply increased text spacing, and try both orientations.
- Measure contrast of placeholder text, body text, asterisk, field borders and error red. No values were given.
- Measure targets: at least 24 × 24 CSS px, or enough spacing.
- Check that choosing a country does not change the page unexpectedly.
- Try voice control, and test with people who use assistive technology.

## Risks for legal to confirm
- Accessibility law may apply, depending on your markets.
- If signing up means accepting the Terms, an unrecognisable link may weaken that consent. It also raises whether users must be able to check or reverse the submission (3.3.4).

## Questions for you
1. Which markets is this for, and is Acme in a regulated industry? I applied no industry-specific rules.
2. Why does the form reset after 2 minutes? If there is no security reason, remove the limit.
3. Is the full date of birth needed? If not, dropping it removes finding 5.
4. Can you share the Figma file or a test link? That would settle most of the 14 open checks.

<details>
<summary>Coverage of the 36 checks</summary>

- **Failed (8):** AX-01, 03, 04, 11, 14, 17, 18, 29
- **Passed in part (3):** AX-08 (reflow only), AX-16 (title and link wording; skip link not described), AX-33 (heading wording only)
- **Not applicable, or nothing of the kind described (11):** AX-05, 13, 15, 19, 20, 21, 27, 31, 32, 35, 36
- **Could not judge (14):** AX-02, 06, 07, 09, 10, 12, 22, 23, 24, 25, 26, 28, 30, 34

</details>

Fixing these 11 problems would not by itself prove conformance; the build still needs the tests above.
