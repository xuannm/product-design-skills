# Accessibility review: Acme sign-up form (WCAG 2.2 AA)

**Result: the form does not meet WCAG 2.2 AA.** I found 10 failures: 7 involve Level A criteria and 3 are AA only. Four of them can stop someone from signing up at all: the CAPTCHA, the 2-minute reset, the unlabeled date fields and the missing focus indicator.

I reviewed your written description, not the running page. Failures below follow from what it says. Anything it doesn't settle is under "To check". The contrast ratios are calculated from your hex values.

## Failures

### Fix first: these can block sign-up

**1. The CAPTCHA has no alternative: 1.1.1 Non-text Content (A)**
- **Who it affects:** Blind and many low-vision users can't complete it.
- **Fix:** Preferably replace it with a check that needs no user task, such as a honeypot field, rate limiting or email verification. If a CAPTCHA must stay, offer a version using another sense, such as audio, and label its purpose. Audio alone still excludes deafblind users, so add a support route.

**2. The form resets after 2 minutes without warning: 2.2.1 Timing Adjustable (A)**
- **Who it affects:** People who type slowly, use a screen reader or switch, or need more time to read lose everything.
- **Fix:** Remove the limit. If security requires one, warn users and give them at least 20 seconds to extend it with a simple action, at least 10 times. Keep the entered data where possible.

**3. The date of birth dropdowns have no labels: 1.3.1 (A), 3.3.2 (A), 4.1.2 (A)**
- **Who it affects:** Screen reader users hear three unnamed controls. Sighted users must guess the day/month order.
- **Fix:** Label each one visibly "Day", "Month" and "Year", inside a `fieldset` with the legend "Date of birth". Three text inputs are often quicker than long dropdowns.

**4. The focus indicator is removed: 2.4.7 Focus Visible (AA)**
- **Who it affects:** Keyboard users can't see where they are.
- **Fix:** Delete `outline: none` from the style guide, since it probably affects other pages too. Add a clear `:focus-visible` style (example below).

### Fix next

**5. Errors are shown only by a red border: 1.4.1 Use of Color (A), 3.3.1 Error Identification (A)**
- **Who it affects:** Screen reader users get no error. Colour-blind users may miss it, and nobody is told what went wrong.
- **Fix:** Put a text message next to the field, such as "Enter an email address in the format name@example.com". Link it with `aria-describedby` and set `aria-invalid="true"`. On submit, move focus to the first invalid field or to an error summary.
- **Also covered:** Where the correction is known, the message must suggest it (3.3.3, AA). If messages appear without moving focus, they must be announced (4.1.3, AA).

**6. Placeholder text is the only label: 3.3.2 Labels or Instructions (A)**
- **Who it affects:** The label disappears as soon as someone types. This is hardest for people with memory or attention difficulties, and it makes checking answers difficult for everyone.
- **Fix:** Add a permanent visible `<label>` above every field. Use placeholders only for optional examples, or not at all.

**7. The asterisk is not explained: 3.3.2 Labels or Instructions (A)**
- **Fix:** State "Required fields are marked *" before the first field, or write "(required)" in each label. Add the `required` attribute as well.
- **Note:** Some auditors would log this as advice, because the asterisk is a common convention. It isn't a colour-only failure, because the asterisk is itself a visible character.

**8. The logo has no text alternative: 1.1.1 Non-text Content (A)**
- **Fix:** Use `alt="Acme"`. If the logo is a link, describe the destination: `alt="Acme home"`.
- **Note:** If the alt text exists and was only left out of your description, this one goes away.

**9. The button text contrast is too low: 1.4.3 Contrast (Minimum) (AA)**
- **Evidence:** White on `#7FB5FF` is **2.11:1**. The minimum is 4.5:1, or 3:1 for large text, so it fails at any size.
- **Fix:** Darken the button. White on `#1F66C7` is 5.55:1. Alternatively keep the light blue with dark text: `#1A1A1A` on it is 8.25:1.

**10. The heading is an image of text: 1.4.5 Images of Text (AA)**
- **Who it affects:** Users can't change its font, colour or spacing, and it may blur when zoomed.
- **Fix:** Use real text: `<h1>Join us today</h1>`. This also gives the page a proper heading. If you keep the image for now, it needs matching alt text (1.1.1).

## A real problem, but not a clear WCAG failure

**The "Terms" link looks exactly like the body text.** Nobody can tell it is a link by looking. Many audits log this under 1.4.1 Use of Color, but that criterion covers information shown *only by colour*, and here there is no visual cue at all. Underline it regardless, especially if signing up means accepting the terms.

## To check

| Question | Criterion |
|---|---|
| Is there `autocomplete` on the fields (`email`, `bday-day`, `bday-month`, `bday-year`, `country`)? | 1.3.5 (AA) |
| Do the placeholder, asterisk and body text reach 4.5:1? | 1.4.3 (AA) |
| Do the field borders, including the red error border, reach 3:1 against their background? | 1.4.11 (AA) |
| Are the date dropdowns native? If custom, do they work by keyboard and expose role and value? | 2.1.1, 4.1.2 (A) |
| Does Country have a programmatic label? A native select has no placeholder, so its "label" is probably just the first option. | 1.3.1, 4.1.2 (A) |
| Are the password rules shown before submission? | 3.3.2 (A) |
| Does focus follow a logical order, and stay visible behind any sticky elements? | 2.4.3 (A), 2.4.11 (AA) |
| Are small targets at least 24 × 24 CSS px, or spaced enough? | 2.5.8 (AA) |
| Does the page still work at 200% text size and with increased text spacing? | 1.4.4, 1.4.12 (AA) |
| Is the page language set? | 3.1.1 (A) |
| Does submitting create a legal commitment? If so, users need a way to review, correct or reverse it. | 3.3.4 (AA) |

**About the CAPTCHA and 3.3.8 Accessible Authentication (AA):** I haven't listed this as a failure. The criterion is about authentication, and at AA it allows object-recognition tests such as "pick the traffic lights". The CAPTCHA fails under 1.1.1 instead.

## What already works

- The page title is descriptive (2.4.2).
- Text reflows at 320 px (1.4.10). Check that the CAPTCHA and dropdowns do too.
- Country is a native select, which gives you keyboard support and the correct role. Keep it, but label it.

## Starting point for the code

```html
<h1>Join us today</h1>
<p>Required fields are marked *</p>

<label for="email">Email *</label>
<input id="email" name="email" type="email" autocomplete="email" required
       aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter an email address in the format name@example.com</p>

<fieldset>
  <legend>Date of birth *</legend>
  <label for="dob-day">Day</label>
  <select id="dob-day" name="dob-day" autocomplete="bday-day" required>…</select>
  <!-- Repeat for Month and Year -->
</fieldset>
```

This shows the error state. Leave out `aria-invalid` and the message until there is an error.

```css
:focus-visible {
  outline: 3px solid #1F66C7; /* 5.55:1 on white */
  outline-offset: 2px;        /* keeps the ring visible around the blue button */
}
```

## Next steps

1. Fix items 1–4, then 5–10. Labels, error messages and focus styles are best fixed in the shared components.
2. Test the built page using only a keyboard, then with a screen reader (for example NVDA with Firefox and VoiceOver with Safari), and at 200% and 400% zoom.
3. Run an automated checker too, but don't rely on it alone. It is unlikely to catch the timeout or the colour-only errors.

**Two questions for you:**
- Is the 2-minute reset a security requirement or a leftover default? If it's a default, just remove it.
- Do you need the full date of birth? If you only need to confirm age, a single question could replace three fields.
