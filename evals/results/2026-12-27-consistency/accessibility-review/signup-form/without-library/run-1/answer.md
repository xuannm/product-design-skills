# Accessibility review: sign-up form (WCAG 2.2 AA)

**Result: the form does not meet WCAG 2.2 AA.** I found 9 issues to fix. Three can stop people from signing up at all: the CAPTCHA, the 2-minute reset and the missing focus indicator.

I reviewed the written description, not the live page or its code. "Fails" means the description is enough to decide. "Likely" means it depends on code or a detail I can't see.

## Fix first: these can block sign-up

### 1. CAPTCHA has no alternative
- **Fails:** 1.1.1 Non-text Content (A)
- **Who is affected:** Blind and many low-vision users cannot complete it. It is also hard for some people with cognitive disabilities.
- **Fix:** Prefer a check that needs no puzzle, such as server-side bot detection, a honeypot field, rate limiting or email confirmation. If the CAPTCHA stays, describe its purpose in text and offer a version that uses another sense, such as audio. Audio alone still excludes deafblind users, so also give a contact route.
- **Note:** I am not counting this under 3.3.8 Accessible Authentication (AA). That criterion covers logging in and allows object recognition. If the same CAPTCHA appears at log-in, it would still pass 3.3.8 but fail 3.3.9 (AAA).

### 2. Form resets after 2 minutes without warning
- **Fails:** 2.2.1 Timing Adjustable (A)
- **Who is affected:** Anyone who needs longer to read or type, including screen reader, switch and magnifier users.
- **Fix:** Remove the limit. If security requires one, warn the user at least 20 seconds before it ends and let them extend it with a simple action, at least 10 times. Keep the data already entered, apart from the password.

### 3. Focus indicator removed
- **Fails:** 2.4.7 Focus Visible (AA), unless a replacement style exists that isn't mentioned
- **Who is affected:** Keyboard users cannot see where they are.
- **Fix:** Delete `outline: none` from the style guide, as it probably affects other pages too. Use a visible style with at least 3:1 contrast against adjacent colours:

```css
:focus-visible { outline: 3px solid #1A1A1A; outline-offset: 2px; }
```

This example assumes a light page background.

## Also required for AA

### 4. Fields have no lasting, visible labels
- **Fails:** 3.3.2 Labels or Instructions (A) for the three date of birth dropdowns, which are unlabelled
- **Likely fails:** 1.3.1 Info and Relationships (A) and 4.1.2 Name, Role, Value (A) for those dropdowns, if the code has no names or grouping either
- **Placeholder labels:** These disappear once the user types, so people lose track of what a field is for. Treat them as a 3.3.2 problem. Placeholder text must also reach 4.5:1 contrast (1.4.3), and its colour isn't given.
- **Fix:** Put a visible `<label>` above every field. Group the date fields:

```html
<label for="email">Email (required)</label>
<input id="email" name="email" type="email" autocomplete="email" required>

<fieldset>
  <legend>Date of birth (required)</legend>
  <label for="day">Day</label>
  <select id="day" name="day" autocomplete="bday-day" required>…</select>
  <!-- repeat for Month and Year -->
</fieldset>
```

### 5. Errors are shown only by a red border
- **Fails:** 1.4.1 Use of Color (A) and 3.3.1 Error Identification (A)
- **Likely fails:** 3.3.3 Error Suggestion (AA), as no message suggests a correction
- **Who is affected:** Colour-blind users may miss the change. Screen reader users get no text about it.
- **Fix:** Keep the border, and add a text message beside the field that says what is wrong and how to fix it. For example: "Enter an email address in the format name@example.com".
- **In code:** Set `aria-invalid="true"` and link the message with `aria-describedby`. On submit, move focus to the first invalid field or to an error summary. If messages appear without moving focus, announce them with a live region (4.1.3, AA).

### 6. Button text contrast is too low
- **Fails:** 1.4.3 Contrast (Minimum) (AA)
- **Measured:** White `#FFFFFF` on `#7FB5FF` is **2.11:1**. Normal text needs 4.5:1. Large text needs 3:1, so a bigger font would not fix it.
- **Fix, either option:**
  - White text on a darker blue such as `#1A66CC`: 5.50:1
  - Dark text `#1A1A1A` on the current blue: 8.25:1
- Check the hover and pressed states too.

### 7. Heading and logo images
- **Fails:** 1.4.5 Images of Text (AA) for "Join us today", unless the image is essential
- **Fails if there is really no alt text:** 1.1.1 Non-text Content (A) for the logo. The description doesn't say whether the heading image has any.
- **Fix:** Use real text for the heading, `<h1>Join us today</h1>`, styled with CSS. This also gives the page a proper heading (1.3.1). Give the logo `alt="Acme"`, or `alt="Acme home"` if it links to the home page.

### 8. Required fields use an unexplained asterisk
- **Fails:** 3.3.2 Labels or Instructions (A), because nothing says what the asterisk means
- **Not a colour failure:** The asterisk is a symbol, so its red colour is not the only cue. The red still needs 4.5:1 contrast.
- **Fix:** Write "(required)" in the label, or add "* Required field" above the form. Also use the `required` attribute. If every field is required, one line saying so is enough.

### 9. "Terms" link looks like body text
- **Closest criterion:** 1.4.1 Use of Color (A). Reviewers may disagree here, because strictly this covers links marked *only* by colour, and this link has no visual marking at all.
- **Fix it either way:** Sighted users cannot tell it is a link, and it may contain conditions they are agreeing to. Underline it, and consider clearer text such as "Terms of service".

## What already works

- **Page title:** "Sign up – Acme" is descriptive (2.4.2).
- **Reflow:** Text reflows at 320 px (1.4.10). Check that the CAPTCHA and date fields do too.
- **Country field:** A native select has good built-in keyboard support. It still needs a label.

## Not checked: needs the page or code

- **Keyboard:** full operation, logical order and no traps, especially in the CAPTCHA (2.1.1, 2.1.2, 2.4.3)
- **Autofill:** `autocomplete` values on email, date of birth and country (1.3.5)
- **Other contrast:** body text, placeholders and asterisk (1.4.3); field borders and error border (1.4.11)
- **Zoom and spacing:** 200% text size and increased text spacing (1.4.4, 1.4.12)
- **Target size:** at least 24 × 24 CSS px, or enough spacing (2.5.8)
- **Focus hidden:** sticky headers or banners covering the focused field (2.4.11)
- **Page language:** `lang` set in the HTML (3.1.1)
- **Legal commitment:** if creating an account makes a binding agreement, users need a way to review, correct or reverse it (3.3.4)

After the fixes, test the whole form with keyboard only, with a screen reader (NVDA and VoiceOver, for example) and at 400% zoom. Include an error and a successful sign-up.

## Questions for you

1. Is the 2-minute reset a security requirement or a default setting? If it's a default, remove it.
2. Can the CAPTCHA be replaced, or does a vendor or policy require it?
3. Do you need the full date of birth? If you only need to confirm age, a single checkbox or year field might remove two or three controls.
