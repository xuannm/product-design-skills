# Accessibility review: Acme sign-up form (WCAG 2.2 AA)

**Result: the form does not meet WCAG 2.2 AA as described.** I found 10 failures. Three can stop someone from signing up at all:

1. The image CAPTCHA has no alternative.
2. The form resets after 2 minutes without a warning.
3. The focus indicator is removed, so keyboard users cannot see where they are.

The fields without proper labels come next, because they affect every user on every field.

I reviewed the written description only, not the live page or its code. The contrast ratio is calculated from the hex values you gave. Points the description does not settle are listed under "Check on the real page", not counted as failures.

## Failures

"Blocker" means some people cannot finish. "Serious" means they can finish only with difficulty or by guessing. This rating is my judgement; WCAG only defines the level.

| # | Problem | WCAG criterion (level) | Severity | Fix |
|---|---|---|---|---|
| 1 | The CAPTCHA relies on sight only. Blind users cannot pass it. | 1.1.1 Non-text Content (A) | Blocker | Replace it with a check that needs no puzzle, such as a server-side risk check, honeypot field or email confirmation. If it stays, add an alternative that uses another sense, such as audio, and a text label saying what it is for. |
| 2 | The form resets after 2 minutes without a warning. People who type slowly or use assistive technology lose their work. | 2.2.1 Timing Adjustable (A) | Blocker | Remove the limit. If security requires one, warn the user, give at least 20 seconds to extend it with a simple action, and allow at least 10 extensions. Keep the data entered, except the password. |
| 3 | `outline: none` with no replacement described. | 2.4.7 Focus Visible (AA) | Blocker for sighted keyboard users | Remove the rule from the style guide, since it probably affects other pages too. Add a clear `:focus-visible` style. |
| 4 | Labels are only placeholders. They vanish on typing, so users cannot check what a field is for. | 3.3.2 Labels or Instructions (A) | Serious | Put a permanent `<label>` above each field. |
| 5 | The three date of birth dropdowns have no labels. Users cannot tell day from month, and a screen reader may announce only "combo box". | 1.3.1 Info and Relationships (A), 3.3.2 (A), 4.1.2 Name, Role, Value (A) | Serious | Label them Day, Month and Year inside a `<fieldset>` with the legend "Date of birth". Three text fields are often quicker than a long year list. |
| 6 | Errors appear only as a red border. Nothing says which field is wrong or why in text. | 3.3.1 Error Identification (A), 1.4.1 Use of Color (A) | Serious | Show a text message at each field and link it with `aria-describedby`. Set `aria-invalid="true"`. On submit, move focus to an error summary or the first invalid field. |
| 7 | No error message suggests a correction. | 3.3.3 Error Suggestion (AA) | Serious | Say how to fix it, for example "Enter an email address in the format name@example.com". |
| 8 | Button text is white on #7FB5FF: **2.11:1**, where 4.5:1 is required. Even large text needs 3:1. | 1.4.3 Contrast (Minimum) (AA) | Serious | Use white on #1A5FCC (5.91:1), or keep the blue and use dark text #0B1F3A (7.83:1). |
| 9 | The heading is an image of ordinary words. It does not adapt to users' text settings and can blur when enlarged. | 1.4.5 Images of Text (AA) | Moderate | Use real text in an `<h1>`, styled with CSS. |
| 10 | The logo has no text alternative given. | 1.1.1 (A) | Moderate | Add `alt="Acme"`. If it links to the home page, use `alt="Acme home"`. |

If the logo and the focus style have settings in the code that the description leaves out, items 3 and 10 may change.

## Unclear under WCAG, but fix them

- **"Terms" link looks like body text.** Sighted users cannot tell it is a link. Auditors often record this under 1.4.1 Use of Color (A), but the mapping is debatable because no colour cue exists either. Underline it.
- **Red asterisk without an explanation.** This is not a colour-only failure, because the asterisk is a visible symbol. Its meaning is unexplained, though, which many auditors would fail under 3.3.2 (A). Write "(required)" in the label, or explain the asterisk above the form. Add the `required` attribute as well.

## What already works

- **Page title:** "Sign up – Acme" is descriptive, so it meets 2.4.2 Page Titled (A).
- **Reflow:** text reflows at 320 px, which supports 1.4.10 Reflow (AA). Confirm that the CAPTCHA and the date fields also fit.
- **Country:** a native select gives keyboard support and a correct role. It still needs a permanent label (item 4).

The CAPTCHA does not clearly fail 3.3.8 Accessible Authentication (AA): that criterion concerns logging in, and at AA it exempts object recognition. The failure is under 1.1.1.

## Check on the real page

| Check | Criterion |
|---|---|
| Email, new password, date of birth and country have the right `autocomplete` values | 1.3.5 (AA) |
| Everything, including the CAPTCHA, works by keyboard, in a logical order and without a trap | 2.1.1, 2.1.2, 2.4.3 (A) |
| The heading image has alternative text and is marked up as a heading | 1.1.1, 1.3.1 (A) |
| Placeholder, asterisk, body and error text reach 4.5:1 | 1.4.3 (AA) |
| Field borders and the red error border reach 3:1 where they are needed to identify the field or its state | 1.4.11 (AA) |
| Targets are at least 24 × 24 CSS px or have enough spacing | 2.5.8 (AA) |
| Sticky content does not fully cover the focused field | 2.4.11 (AA) |
| Text can be enlarged to 200% and spaced out without loss | 1.4.4, 1.4.12 (AA) |
| The page language is set | 3.1.1 (A) |
| Choosing a country or date does not trigger an unexpected change | 3.2.2 (A) |
| Messages that appear without moving focus are announced | 4.1.3 (AA) |
| Password rules are shown before the user types | 3.3.2 (A) |
| If signing up creates a legal commitment, users can review and correct, or reverse it | 3.3.4 (AA) |

## Example for the main fixes

```html
<h1>Join us today</h1>
<p>All fields are required.</p>

<label for="email">Email</label>
<input id="email" name="email" type="email" autocomplete="email" required
       aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter an email address in the format name@example.com</p>

<fieldset>
  <legend>Date of birth</legend>
  <label for="dob-day">Day</label>
  <select id="dob-day" name="dob-day" autocomplete="bday-day" required>…</select>
  <!-- Month: bday-month. Year: bday-year. -->
</fieldset>
```

```css
:focus-visible {
  outline: 3px solid #0B1F3A;
  outline-offset: 2px;
}
```

The email field is shown in its error state. Leave out `aria-invalid` and the message until there is an error. The outline colour assumes a light page background.

## Order of work

1. **Before launch, or now if it is live:** CAPTCHA, time limit, focus style.
2. **Next, in one pass over the form:** labels, date of birth, errors, required fields.
3. **Then the visual fixes:** button colour, heading, logo, Terms link. These are small and can go earlier if convenient.
4. **Retest** with keyboard only, at 200% and 400% zoom, and with a screen reader such as NVDA or VoiceOver. Include a failed submit.

## Questions for you

1. Can you share the page or its code? That would settle most of the checks above.
2. Why does the form reset after 2 minutes? If it is not a security rule, remove the limit.
3. Are all fields required, and do you need the date of birth? If you only need an age check, a simpler question may do. The example assumes all are required.
