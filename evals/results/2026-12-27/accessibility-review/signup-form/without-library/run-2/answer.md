# Accessibility review: Acme sign-up form (WCAG 2.2 AA)

**Verdict: does not meet WCAG 2.2 AA.** I found 10 issues. Four can stop someone from signing up at all: the CAPTCHA, the 2-minute reset, the missing focus indicator and the unlabelled date of birth.

I reviewed the written description only, not the live page or its code. Items marked "likely" depend on details the description doesn't give.

## Fix first: these can block sign-up

### 1. The CAPTCHA has no alternative
- **Fails:** 1.1.1 Non-text Content (A)
- **Who is affected:** blind and many low-vision users cannot complete it, so they cannot create an account.
- **Fix:** use a check that needs no puzzle, such as a honeypot, rate limiting, risk scoring or email verification. If a CAPTCHA must stay, add a text alternative that says what it is for, plus a version using another sense, such as audio.
- **Note:** 3.3.8 Accessible Authentication is not the criterion to cite here. It covers logging in, and at AA it allows object recognition. If the same CAPTCHA appears at login, 1.1.1 still applies.

### 2. The form resets after 2 minutes without warning
- **Fails:** 2.2.1 Timing Adjustable (A)
- **Who is affected:** people using screen readers, switch control or voice input, people with cognitive disabilities, and anyone who is interrupted.
- **Fix:** remove the limit; a sign-up form rarely needs one. If security requires it, warn the user, give at least 20 seconds to extend with a simple action, and allow at least 10 extensions. Keep the data already entered.

### 3. The focus indicator is removed
- **Fails:** 2.4.7 Focus Visible (AA)
- **Who is affected:** sighted keyboard users cannot see where they are.
- **Fix:** delete `outline: none` **from the style guide**, not just this page, because every product using the guide inherits the problem. Replace it with a visible style:

```css
:focus-visible {
  outline: 3px solid #1F5FBF; /* 6.1:1 on white */
  outline-offset: 2px;
}
```

### 4. The date of birth is three unlabelled dropdowns
- **Fails:** 1.3.1 Info and Relationships (A), 3.3.2 Labels or Instructions (A), 4.1.2 Name, Role, Value (A)
- **Who is affected:** screen reader users hear three dropdowns with no names. Voice control users have no name to say.
- **Fix:** put the three controls in a `<fieldset>` with the legend "Date of birth", and give each a visible label: Day, Month, Year. Text inputs for day and year are usually quicker than long lists.

## Other failures

### 5. Placeholder text is used as the label
- **Fails:** 3.3.2 (A). Likely 1.3.1 (A), if there is no label in the code.
- **Why it matters:** the label disappears once the user types, so they cannot check what a field is for. Placeholder text is also often too pale (see "Still to check").
- **Fix:** add a permanent visible `<label>` above each field, linked with `for` and `id`. Use placeholders only for optional examples, or not at all.

### 6. The button text has too little contrast
- **Fails:** 1.4.3 Contrast (Minimum) (AA)
- **Measured:** white `#FFFFFF` on `#7FB5FF` is **2.11:1**. It needs 4.5:1, or 3:1 for large text, so it fails at any size.
- **Fix, either option:**

| Option | Text | Background | Contrast |
|---|---|---|---|
| Darken the button | `#FFFFFF` | `#1F5FBF` | 6.09:1 |
| Keep the light blue | `#0B1F3A` | `#7FB5FF` | 7.83:1 |

### 7. Errors are shown only by a red border
- **Fails:** 1.4.1 Use of Color (A), 3.3.1 Error Identification (A). Also 3.3.3 Error Suggestion (AA) where the fix is known, such as an invalid email format.
- **Who is affected:** colour-blind and screen reader users may not know there is an error. Nobody is told what went wrong.
- **Fix:**
  - Put a text message beside the field that says how to fix it: "Enter an email address like name@example.com".
  - Set `aria-invalid="true"` and link the message with `aria-describedby`.
  - On submit, move focus to the first invalid field or to an error summary. If focus does not move, announce the message with a live region (4.1.3 Status Messages, AA).

### 8. The heading is an image of text
- **Fails:** 1.4.5 Images of Text (AA). Likely 1.1.1 (A) if it has no alternative text, and 1.3.1 (A) if it is not marked up as a heading.
- **Fix:** use real text, `<h1>Join us today</h1>`, styled with CSS.

### 9. The logo has no alternative text
- **Fails:** 1.1.1 (A), assuming none exists in the code either
- **Fix:** `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`.

### 10. The asterisk is never explained
- **Fails:** 3.3.2 (A), likely. The meaning of the asterisk is left to guesswork.
- **Fix:** write "(required)" in the label, or explain the asterisk above the form. Add the `required` attribute to each required field.
- **Note:** this is not a 1.4.1 colour failure, because the asterisk is a symbol as well as a colour.

## Serious usability problem, unclear as a WCAG failure

**The "Terms" link looks the same as body text.** Nobody can see that it is a link. 1.4.1 is often cited, but it covers links marked by colour alone, and this link has no visual marking at all. I would fix it with the same urgency as a failure, because users may be agreeing to terms they don't know they can open. **Underline it.**

## What already works

- **Page title:** "Sign up – Acme" is descriptive (2.4.2).
- **Reflow:** text reflows at 320 px (1.4.10). Confirm that the CAPTCHA and the date row do too.
- **Country:** a native select gives keyboard support and the correct role. It still needs a proper label (issue 5).

## Still to check on the real page

| Check | Criterion |
|---|---|
| `autocomplete` values: `email`, `new-password`, `bday-day`, `bday-month`, `bday-year`, `country` or `country-name` | 1.3.5 (AA) |
| Placeholder and error text contrast at least 4.5:1 | 1.4.3 (AA) |
| Field borders and error borders at least 3:1 | 1.4.11 (AA) |
| Everything works by keyboard, in a logical order, with no trap | 2.1.1, 2.1.2, 2.4.3 (A) |
| Focused items are not hidden by sticky headers or banners | 2.4.11 (AA) |
| Targets at least 24 × 24 px, or sufficiently spaced | 2.5.8 (AA) |
| Text at 200% zoom and with increased text spacing | 1.4.4, 1.4.12 (AA) |
| Page language is set | 3.1.1 (A) |
| If signing up creates a legal commitment: users can review, correct or reverse it | 3.3.4 (AA) |

## Suggested order of work

1. **Quick fixes:** focus style, button colour, logo alt text, real heading, link underline, required-field text.
2. **Form rebuild:** visible labels, date of birth group, error messages.
3. **Needs engineering or security input:** CAPTCHA replacement and session limit. Start this conversation now, as it may take longest.

Then test with a keyboard only, and with NVDA and VoiceOver, from page load to a created account, including at least one error.

## Questions for you

1. Is the 2-minute reset a security requirement or a default setting?
2. Is the CAPTCHA a third-party service, and does it offer an audio or no-puzzle mode?
3. Can you share the page or its HTML? I could then settle the "likely" items and work through the remaining checks.
