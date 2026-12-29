# Accessibility review: Acme sign-up form (WCAG 2.2 AA)

**Result: the form does not conform to WCAG 2.2 AA.** I found nine failures. Three can stop people from signing up at all: the CAPTCHA, the 2-minute reset and the removed focus indicator.

I reviewed the written description, not a live page or code. Findings marked *Confirm in code* depend on markup I could not see.

## Fix first

1. Offer a non-visual alternative to the CAPTCHA, or replace it with a check that needs no user action.
2. Remove the 2-minute reset, or warn users and let them extend it.
3. Restore a visible focus indicator, in the style guide as well as on this page.
4. Give every field a visible, persistent label, including Day, Month and Year.
5. Add text error messages.

## Failures

| # | Issue | WCAG criterion | Who is affected | Fix |
|---|---|---|---|---|
| 1 | **The CAPTCHA only works by sight.** | 1.1.1 Non-text Content (A) | Blind and many low-vision users cannot finish. | Use a server-side or no-interaction check. If a CAPTCHA stays, add a version for another sense, such as audio, and a text label stating its purpose. Offer a support route too, since audio does not help deafblind users. |
| 2 | **The form resets after 2 minutes without warning.** | 2.2.1 Timing Adjustable (A) | People who type slowly, use a screen reader or switch, or need more reading time lose their work. | Remove the limit. If security requires one, warn at least 20 seconds before it ends, let users extend it with a simple action at least 10 times, and keep their data. |
| 3 | **The focus indicator is removed** (`outline: none`). | 2.4.7 Focus Visible (AA) | Keyboard users cannot see where they are. | Add a `:focus-visible` style with at least 3:1 contrast against adjacent colours. |
| 4 | **Labels are missing or disappear.** The three date dropdowns have none. The others use placeholder text, which vanishes once a value is entered. | 3.3.2 Labels or Instructions (A); for the date fields also 1.3.1 (A) and 4.1.2 (A) | Screen reader users hear three unnamed dropdowns. People with memory or attention difficulties cannot check their entries. | Put a `<label>` above each field. Group the date fields in a `<fieldset>` with the legend "Date of birth". *Confirm in code* whether Country has a name: a first option such as "Country" is not a label. |
| 5 | **Errors are shown only by a red border.** | 1.4.1 Use of Color (A), 3.3.1 Error Identification (A) | Colour-blind users may miss the error. Screen reader users are not told. | Name the field and the problem in text beside it. Link the text with `aria-describedby` and set `aria-invalid="true"`. |
| 6 | **Errors give no help with correction.** | 3.3.3 Error Suggestion (AA) | Everyone, especially people with cognitive disabilities. | Say how to fix it, for example "Enter an email address in the format name@example.com". |
| 7 | **The button text has too little contrast.** White on `#7FB5FF` is **2.11:1**; normal text needs 4.5:1, large text 3:1. | 1.4.3 Contrast (Minimum) (AA) | Low-vision users, and anyone in bright light. | Darken the button: white on `#1A66CC` is 5.50:1. Or keep the blue and use dark text: `#0B1F3A` on `#7FB5FF` is 7.83:1. |
| 8 | **The heading is an image of text.** | 1.4.5 Images of Text (AA) | People who enlarge text or change fonts and colours. | Use real text in an `<h1>`, styled with CSS. *Confirm in code:* if the image has no alternative text or heading markup, it also fails 1.1.1 and 1.3.1. |
| 9 | **The logo has no alternative text.** | 1.1.1 Non-text Content (A) | Screen reader users. | Use `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`. *Confirm in code:* the description may simply have left the text out. |

## Barriers without a clear-cut failure

- **The "Terms" link looks like body text.** Sighted users have no cue that it is a link. This is a serious usability problem, but I would not record it as a definite 1.4.1 failure: that criterion covers information shown *only* by colour, and here there is no cue at all. Underline it. Auditors may differ.
- **The red asterisk is not explained.** Some auditors would fail this under 3.3.2. It is not a colour-only failure, because the asterisk is itself a symbol. Add "Fields marked * are required" above the form and use the `required` attribute. Marking the optional fields in words is clearer still.

## What works

- **Page title:** "Sign up – Acme" is descriptive (2.4.2).
- **Reflow:** text reflows at 320 px (1.4.10). Check that the CAPTCHA and date fields do too.
- **Country field:** a native select brings built-in keyboard support and a correct role. It still needs a label.

**3.3.8 Accessible Authentication** is not a failure here. It covers logging in, not creating an account, and its AA level allows object-recognition tests. The CAPTCHA still fails 1.1.1.

## Suggested markup

```html
<h1>Join us today</h1>
<p>Fields marked * are required.</p>

<label for="email">Email *</label>
<input id="email" name="email" type="email" autocomplete="email" required
       aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter an email address in the format name@example.com.</p>

<fieldset>
  <legend>Date of birth *</legend>
  <label for="dob-day">Day</label>
  <select id="dob-day" autocomplete="bday-day" required>…</select>
  <!-- Repeat for Month (bday-month) and Year (bday-year) -->
</fieldset>
```

```css
:focus-visible { outline: 3px solid #1A66CC; outline-offset: 2px; }
```

This shows the email field in its error state. Leave out `aria-invalid` and the message until there is an error. The outline colour assumes a white or very light page.

## Not checked: needs the live page or code

- **Keyboard:** full operation, focus order, and no traps in the CAPTCHA (2.1.1, 2.1.2, 2.4.3).
- **Autofill:** `autocomplete` values on the personal fields (1.3.5).
- **Other contrast:** body text, placeholders, field borders and the red error border (1.4.3, 1.4.11).
- **Text and targets:** 200% text resize, text spacing and target size (1.4.4, 1.4.12, 2.5.8).
- **Structure:** page language, and names and roles of controls (3.1.1, 4.1.2).
- **Announcements:** whether new error or status messages reach screen readers without moving focus (4.1.3).

After the fixes, test sign-up with a keyboard only, with NVDA and VoiceOver, and at 400% zoom.

## Questions for you

1. Why does the form reset after 2 minutes? If there is no firm security reason, removing the limit is the simplest fix.
2. Does creating an account commit the user to a contract or payment? If so, 3.3.4 Error Prevention (AA) also applies: users must be able to reverse, check or confirm the submission.
3. Can you share the HTML or a test link? That would settle the *Confirm in code* items and most of the unchecked list.
