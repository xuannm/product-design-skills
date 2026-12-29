# Accessibility review: Acme sign-up form (WCAG 2.2 AA)

**Result: the form does not meet WCAG 2.2 AA.** I found 10 problems. Three can stop someone from signing up at all: the CAPTCHA, the 2-minute reset and the missing focus indicator. Fix those first.

I reviewed the written description, not the live page or code. Contrast is calculated from the hex values you gave. Anything the description doesn't settle is under "Still to check", not counted as a failure.

## Problems

### Blockers: some people cannot finish

**1. The CAPTCHA has no alternative: 1.1.1 Non-text Content (A)**
- **Who it affects:** Blind users cannot do it. It is also hard for people with low vision or cognitive disabilities.
- **Fix:** Preferably, remove the puzzle and use checks the user never sees, such as a honeypot, rate limiting or email verification. If a CAPTCHA must stay, describe its purpose in text and offer a version that uses another sense, such as audio. Audio alone still excludes deafblind users, so add a support route too.
- **Note:** I am not counting this under 3.3.8 Accessible Authentication. That criterion covers logging in, and at AA it allows object recognition.

**2. The form resets after 2 minutes without warning: 2.2.1 Timing Adjustable (A)**
- **Who it affects:** Anyone who types or reads slowly, or uses a screen reader, switch or magnifier. They lose everything they entered.
- **Fix:** Remove the limit; a sign-up form rarely needs one. If security requires it, warn the user and give them at least 20 seconds to extend with a simple action, at least 10 times. Keep the entered data where it is safe to do so.

**3. The focus indicator is removed: 2.4.7 Focus Visible (AA)**
- **Who it affects:** Sighted keyboard users cannot see where they are. This assumes no replacement style exists; the description mentions none.
- **Fix:** Delete `outline: none` from the style guide, because it probably affects every product that uses it. Add, for example:
  ```css
  :focus-visible { outline: 3px solid #1A66D6; outline-offset: 2px; }
  ```
  This blue is 5.4:1 on white. Check it against your actual background (3:1 minimum).

### Serious: likely mistakes or missing information

**4. Errors are shown only by a red border: 1.4.1 Use of Color (A), 3.3.1 Error Identification (A)**
- **Who it affects:** Colour-blind users may miss the change. Screen reader users get nothing. Nobody is told what went wrong.
- **Fix:** Put a text message beside each field that names the problem and the solution, such as "Enter an email address like name@example.com". Suggesting the correction also covers 3.3.3 (AA).
- **In code:** Set `aria-invalid="true"` and link the message with `aria-describedby`. On submit, move focus to the first invalid field or to an error summary. If messages appear without moving focus, announce them with a live region (4.1.3, AA).

**5. Date of birth is three unlabeled dropdowns: 3.3.2 Labels or Instructions (A), 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A)**
- **Who it affects:** Screen reader users hear three nameless controls. Others must guess the order of day and month.
- **Fix:** Use a `<fieldset>` with the legend "Date of birth", and visible Day, Month and Year labels. Three short text inputs are often quicker than a long year list.

**6. Placeholders are used as labels: 3.3.2 Labels or Instructions (A)**
- **Who it affects:** The label disappears once someone types, so they cannot check what a field is for. This hits people with memory or attention difficulties hardest.
- **Fix:** Put a permanent `<label for="…">` above each field, including Country. Use placeholders only for optional examples, or not at all.
- **Note:** Some evaluators pass placeholder-only labels because they are visible at first. I recommend treating this as a failure.

**7. Button text contrast is too low: 1.4.3 Contrast (Minimum) (AA)**
- **Measured:** `#FFFFFF` on `#7FB5FF` is **2.11:1**. The minimum is 4.5:1, or 3:1 for large text, so it fails at any size.
- **Fix:** Choose one:

| Option | Text | Background | Contrast |
|---|---|---|---|
| Darken the button | `#FFFFFF` | `#1A66D6` | 5.36:1 |
| Keep your light blue | `#1A1A1A` | `#7FB5FF` | 8.25:1 |

**8. The "Terms" link looks like body text: 1.4.1 Use of Color (A)**
- **Who it affects:** Sighted users cannot tell that it is a link, though they may be agreeing to what it contains.
- **Fix:** Underline it. "Terms of service" would also be a clearer label.
- **Note:** 1.4.1 is the closest match (documented failure F73). Fix it even if an auditor maps it differently, because there is no visual cue at all.

### Moderate: quick fixes

**9. The heading is a picture of text, and the logo has no alternative: 1.4.5 Images of Text (AA), 1.1.1 (A)**
- **Heading fix:** Use real text in an `<h1>`, styled with CSS. This also lets it scale cleanly and be translated.
- **Logo fix:** Add `alt="Acme"`. If it links to the home page, use `alt="Acme home"`.

**10. The required marker is not explained: 3.3.2 Labels or Instructions (A)**
- **Fix:** Add "Fields marked * are required" above the first field and set `required` on the inputs. If every field is required, say "All fields are required" and drop the asterisks.
- **Note:** The asterisk is a symbol, so this is not a colour-only failure. The missing explanation is the issue.

## What already works

- **Page title:** "Sign up – Acme" is descriptive (2.4.2).
- **Reflow:** text reflows at 320 px (1.4.10). Confirm that the CAPTCHA and the date fields do too.
- **Country:** a native select gives you keyboard support and the correct role. It still needs a label and visible focus.

## Still to check

| Check | Criterion |
|---|---|
| Autofill tokens: `email`, `new-password`, `bday-day`, `bday-month`, `bday-year`, `country` or `country-name` | 1.3.5 (AA) |
| Contrast of placeholder text, body text, asterisk and error text: 4.5:1 | 1.4.3 (AA) |
| Contrast of field borders, including the red error state: 3:1 where needed to identify the field or state | 1.4.11 (AA) |
| Everything works by keyboard, in a logical order, with no trap in the CAPTCHA | 2.1.1, 2.1.2, 2.4.3 (A) |
| Targets are at least 24 × 24 CSS px, or meet a spacing or other exception | 2.5.8 (AA) |
| Text at 200% zoom and with increased text spacing | 1.4.4, 1.4.12 (AA) |
| Page language is set | 3.1.1 (A) |
| Password rules are shown before the user types | 3.3.2 (A) |
| If signing up is a legal commitment, users can review, correct or reverse it | 3.3.4 (AA) |

## Suggested order

1. **Now:** replace the CAPTCHA, remove the timer and restore focus.
2. **Same release:** add labels, date grouping, error messages and the required note. These all touch the same field component.
3. **Same release, small changes:** button colour, link underline, heading and logo.
4. **Before sign-off:** complete the form using only a keyboard, then with NVDA and VoiceOver, and trigger every error on purpose.

## Questions for you

1. Why does the form reset after 2 minutes? If there is no security reason, removing it is the simplest fix.
2. Is the CAPTCHA a third-party product? That decides whether you can configure an alternative or need to replace it.
3. Can you share a link, the code or the Figma file? I could then work through the "Still to check" list.
