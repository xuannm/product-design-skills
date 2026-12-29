# Accessibility review: sign-up form (WCAG 2.2, A and AA)

**Result: the form does not meet WCAG 2.2 AA.** I found 9 failures and 2 further problems where the criterion is open to interpretation. Four can stop someone from signing up at all: the CAPTCHA, the 2-minute reset, the missing focus indicator and the unlabeled dropdowns. Fix those first.

I reviewed the written description, not a running page or code. Anything that depends on the build is listed under "Not checked".

## Failures

### Fix first: these can block sign-up

**1. The CAPTCHA has no alternative: 1.1.1 Non-text Content (A)**
- **Who is affected:** Blind people cannot complete it, and many people with low vision will struggle.
- **Fix:** Preferably replace it with a check that needs no user action, such as a honeypot field, rate limiting or email verification. If a CAPTCHA must stay, add a text alternative stating its purpose and a version using another sense, such as audio. Audio alone still excludes deafblind people, so also offer a support route.
- **Note:** I have not failed this under 3.3.8 Accessible Authentication. That criterion covers logging in, and at AA it permits object recognition.

**2. The form resets after 2 minutes without warning: 2.2.1 Timing Adjustable (A)**
- **Who is affected:** People using screen readers, switches or magnification, and anyone who reads or types slowly, can lose everything they entered.
- **Fix:** Remove the limit; nothing in the description suggests a sign-up form needs one. If security requires it, warn the user, give them at least 20 seconds to extend with a simple action, and allow at least 10 extensions. Keep the entered data where possible.

**3. The focus indicator is removed: 2.4.7 Focus Visible (AA)**
- **Who is affected:** Sighted keyboard users cannot tell where they are.
- **Fix:** Delete `outline: none` from the style guide, since it may affect other pages too. Add a `:focus-visible` style, for example a 2 px solid outline with a 2 px offset and at least 3:1 contrast with its surroundings.

**4. The date of birth dropdowns are unlabeled: 1.3.1 Info and Relationships, 3.3.2 Labels or Instructions, 4.1.2 Name, Role, Value (all A)**
- **Who is affected:** Screen reader users hear three dropdowns with no indication of which is day, month or year.
- **Fix:** Give each a visible label, and group them in a `fieldset` with the legend "Date of birth".

### Fix next

**5. Errors are shown only by a red border: 3.3.1 Error Identification (A), 1.4.1 Use of Color (A), 3.3.3 Error Suggestion (AA)**
- **Who is affected:** Color-blind users may miss the change, screen reader users get nothing, and nobody is told what is wrong.
- **Fix:** Put a text message beside each field that names the problem and the solution, such as "Enter an email address in the format name@example.com". Link it with `aria-describedby` and set `aria-invalid="true"`. On submit, move focus to the first invalid field or an error summary. Messages that appear without a focus move must be announced (4.1.3 Status Messages, AA).

**6. Labels exist only as placeholders: 3.3.2 Labels or Instructions (A)**
- **Who is affected:** The label disappears once the user types, which hurts people with memory or attention difficulties and anyone checking their answers.
- **Country needs particular care:** A native select has no placeholder. If its "label" is just the first option, it has no accessible name and also fails 4.1.2 (A).
- **Fix:** Put a permanent, visible `<label>` above every field. Use placeholders only for optional examples, if at all.

**7. The button text has too little contrast: 1.4.3 Contrast (Minimum) (AA)**
- **Measured:** #FFFFFF on #7FB5FF is **2.11:1**. The minimum is 4.5:1, or 3:1 for large text, so it fails at any size.
- **Fix:** Use white on a darker blue, such as #1F5FBF (6.09:1), or keep the blue and use black text (9.96:1). Check the hover and pressed states too.

**8. The heading is an image of text: 1.4.5 Images of Text (AA)**
- **Who is affected:** People who change text size, font or colors cannot adapt it.
- **Fix:** Use real text in an `<h1>`, styled with CSS. This also avoids possible 1.1.1 and 1.3.1 failures if the image has no alternative text or heading markup, which the description does not say.

**9. The logo has no alternative text: 1.1.1 Non-text Content (A)**
- **Fix:** Use `alt="Acme"`. If the logo is a link, describe the destination, such as `alt="Acme home"`. If the description merely omitted existing alt text, this finding falls away.

## Problems where the criterion is open to interpretation

**10. The asterisk is never explained: likely 3.3.2 (A)**
- The asterisk is a symbol, so this is not a color-only failure under 1.4.1. The problem is that its meaning is not stated.
- **Fix:** Add "Fields marked * are required" before the first field, or write "(required)" in each label. Add the `required` attribute as well.

**11. The "Terms" link looks like body text: no clear-cut failure**
- Reviewers often cite 1.4.1 (A), but that criterion concerns relying on color, and here there is no visual cue at all. Whatever the classification, sighted users cannot find the link, and they may be agreeing to those terms.
- **Fix:** Underline it. "Terms of service" would also be a clearer label.

## What already works

- **Page title:** "Sign up – Acme" is descriptive and meets 2.4.2 (A).
- **Reflow:** Text reflows at 320 px, which supports 1.4.10 (AA). Confirm that the CAPTCHA fits too.
- **Country:** A native select is a good choice for keyboard and assistive technology support. Keep it and add a label.

## Example markup

```html
<h1>Join us today</h1>
<p>Fields marked * are required.</p>

<label for="email">Email *</label>
<input id="email" name="email" type="email" autocomplete="email"
       required aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter an email address in the format name@example.com.</p>

<fieldset>
  <legend>Date of birth *</legend>
  <label for="dob-day">Day</label>
  <select id="dob-day" name="dob-day" autocomplete="bday-day" required>…</select>
  <!-- Repeat for month (bday-month) and year (bday-year) -->
</fieldset>
```

This shows the email field in its error state. Leave out `aria-invalid` and the message until there is an error. I assumed date of birth is required.

## Not checked

The description does not cover these, so I am not reporting them as failures:

| Check | Criterion |
|---|---|
| Autocomplete values on email, password (`new-password`), date of birth and country | 1.3.5 (AA) |
| Contrast of body text, placeholders and the red asterisk | 1.4.3 (AA) |
| Contrast of field borders, including the red error border | 1.4.11 (AA) |
| Full keyboard operation, no traps, logical focus order | 2.1.1, 2.1.2, 2.4.3 (A) |
| Whether the date dropdowns are native or custom | 4.1.2 (A) |
| Password rules shown before submission | 3.3.2 (A) |
| Page language set in code | 3.1.1 (A) |
| 200% text resize and increased text spacing | 1.4.4, 1.4.12 (AA) |
| Targets at least 24 by 24 px, or an exception applies | 2.5.8 (AA) |
| Focused items not hidden behind sticky content | 2.4.11 (AA) |
| If signing up creates a legal commitment: a way to reverse, check or confirm | 3.3.4 (AA) |

After the fixes, test the built page by keyboard alone, with a screen reader (such as NVDA with Firefox and VoiceOver with Safari), and at 400% zoom.

## Questions for you

1. Why does the form reset after 2 minutes? If there is no firm security reason, removing the limit is the simplest fix.
2. Can the CAPTCHA be replaced, or is it required by a vendor or policy?
3. Can you share the page or its code? That would let me work through the "Not checked" list.
