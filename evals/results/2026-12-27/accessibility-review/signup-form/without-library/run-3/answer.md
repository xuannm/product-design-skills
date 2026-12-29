# Accessibility review: Acme sign-up form, WCAG 2.2 AA

**Result: the form does not meet WCAG 2.2 AA.** I found 9 failures. Three can stop someone from signing up at all: the CAPTCHA, the unlabelled fields and the 2-minute reset. Fix those first.

I reviewed the written description, not the live page or its code. Items that depend on the code are under "Not checked".

## Failures

"Blocker" means some people cannot finish. "Serious" means they can finish, but with real difficulty or a high chance of error. These ratings are my judgement; WCAG does not rank severity.

| # | Problem | WCAG criterion (level) | Severity | Fix |
|---|---|---|---|---|
| 1 | **The CAPTCHA is images only.** Blind users, and some people with low vision or cognitive disabilities, cannot pass it. | 1.1.1 Non-text Content (A) | Blocker | Best: replace it with a check that needs no user task, such as a honeypot, rate limiting or email verification. If it stays, add a text description of its purpose and an alternative that uses another sense, such as audio. |
| 2 | **The fields have no proper labels.** The three date dropdowns have none, so a screen reader may announce only "combo box". Elsewhere the placeholder is the label, and it disappears on typing. | 3.3.2 Labels or Instructions (A), 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A) | Blocker | Put a visible `<label>` above every field. Group the date fields in a `<fieldset>` with the legend "Date of birth", and label them Day, Month and Year. |
| 3 | **The form resets after 2 minutes without warning.** Slow typists and screen reader or switch users lose their work. | 2.2.1 Timing Adjustable (A) | Blocker | Remove the limit. If security requires one, warn the user and give at least 20 seconds to extend it with a simple action, at least 10 times. |
| 4 | **The focus indicator is removed.** Keyboard users cannot see where they are. | 2.4.7 Focus Visible (AA) | Serious | Delete `outline: none` from the style guide, because it affects every page that follows it. Add a `:focus-visible` style, such as a 2 px outline with a 2 px offset and at least 3:1 contrast. |
| 5 | **An error is shown only by a red border.** It is invisible to screen readers, easy to miss with colour blindness, and does not say what is wrong. | 3.3.1 Error Identification (A), 1.4.1 Use of Color (A), 3.3.3 Error Suggestion (AA) | Serious | Add a text message by the field that says how to fix it. Link it with `aria-describedby` and set `aria-invalid="true"`. On submit, move focus to the first field with an error or to an error summary. |
| 6 | **The button text has too little contrast.** White on #7FB5FF is **2.11:1**; normal text needs 4.5:1 and large text 3:1. | 1.4.3 Contrast (Minimum) (AA) | Serious | Darken the button: white on #1A5FCC is 5.91:1. Or keep the blue and use dark text: #0B1F3A on #7FB5FF is 7.83:1. |
| 7 | **The asterisk is not explained.** | 3.3.2 Labels or Instructions (A) | Moderate | Add "Fields marked * are required" above the form, or write "(required)" in each label. Also use the `required` attribute. |
| 8 | **The heading is an image of text.** It blurs when enlarged and ignores the user's text settings. | 1.4.5 Images of Text (AA) | Moderate | Use a real `<h1>` with the text "Join us today", styled in CSS. |
| 9 | **The logo has no text alternative.** | 1.1.1 Non-text Content (A) | Moderate | Add `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`. |

**On the labels (2):** browsers may use placeholder text as a fallback name, so Email and Password might technically pass 4.1.2. The date dropdowns have no such fallback. Country is a native select, which has no placeholder attribute, so a first option reading "Country" is not a label either.

## Fix this too, although it is not a clear WCAG failure

**The "Terms" link looks exactly like body text.** Nobody can tell that it is a link. WCAG 1.4.1 covers links marked by colour *alone*, and this one is not marked at all, so I would not log it as a definite failure. Underline it anyway: people are being asked to accept those terms.

## What already works

- **Page title:** "Sign up – Acme" is descriptive (2.4.2).
- **Reflow:** text reflows at 320 px (1.4.10). Check that the CAPTCHA and the date dropdowns do too.
- **Country:** a native select has built-in keyboard support. It still needs a label.

## Not checked

The description does not cover these, so they are neither passes nor failures:

- **Keyboard (2.1.1, 2.1.2, 2.4.3):** can every control, including the CAPTCHA, be reached, used and left in a logical order?
- **Autofill (1.3.5, AA):** do the fields have `autocomplete` values, such as `email`, `bday-day`, `bday-month`, `bday-year` and `country`? Use `new-password` on the password field.
- **Other contrast (1.4.3, 1.4.11):** placeholder text, body text, the asterisk, and normal and error field borders.
- **Target size (2.5.8, AA):** are targets at least 24 × 24 CSS px, or covered by an exception?
- **Zoom and text spacing (1.4.4, 1.4.12):** does anything get cut off?
- **Page language (3.1.1):** is `lang` set?
- **Password rules (3.3.2):** if there are any, are they shown before the user submits?
- **Status messages (4.1.3, AA):** are messages such as "Account created" announced without moving focus?

**One point for your log:** do not file the CAPTCHA under 3.3.8 Accessible Authentication. That criterion covers logging in, not signing up, and at AA it allows object recognition. The failure here is 1.1.1.

## Order of work

1. **Remove the blockers:** CAPTCHA, labels, timeout.
2. **Make small changes with wide effect:** focus style, button colour, required-field note, logo alt text, real heading, link underline.
3. **Design the error state:** message text, position, icon and focus behaviour.
4. **Test the build:** keyboard only, then NVDA with Firefox or Chrome and VoiceOver with Safari, then 200% and 400% zoom.

## Questions for you

1. Why does the form reset after 2 minutes? If there is no security reason, remove the limit.
2. Is the CAPTCHA a third-party service? If so, it may already have an audio or no-task mode you can turn on.
3. Can you share the page URL or the code? I could then work through part of the "Not checked" list.
