# Accessibility review – Sign-up form (web) – 27 Dec 2026

**The form does not meet WCAG 2.2 AA as described.** Two problems can stop people from signing up at all: the picture CAPTCHA and the 2-minute reset. Fix those first, then focus, labels and errors.

- **Target:** WCAG 2.2 levels A and AA, web
- **Source:** the written description in `signup-form.md`. I had no Figma file, page or code.
- **Tools:** a contrast calculation from the hex values. No browser or screen reader test was run.
- **Findings:** 10 (2 critical, 7 major, 1 minor)
- **Coverage of 36 checks:** 8 failed, 2 passed, 10 not applicable, 16 could not be judged from the description
- **Industry pack:** none applied, as no industry was named

Levels: **C** blocks sign-up for some users, **M** makes it hard, **m** is a lesser barrier.

## Findings

| # | Code | WCAG (level) | Level | Where | Problem and evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C | CAPTCHA | Users must pick images with traffic lights, and there is no alternative. Blind users, and many with low vision, cannot finish. | Best: remove the puzzle and use checks the user never sees (rate limits, a honeypot field) plus email confirmation. Minimum: a text description of its purpose and an alternative that does not rely on sight. Audio alone still excludes deafblind users. | High |
| 2 | AX-14 | 2.2.1 (A) | C | Whole form | The form resets after 2 minutes without a warning. People who type slowly or use a screen reader, switch or magnifier may never finish. | Remove the limit. If security needs one, warn the user, give at least 20 seconds to extend it with one simple action, allow that at least 10 times, and keep the answers. | High |
| 3 | AX-11 | 2.4.7 (AA) | M | Style guide, all controls | `outline: none` removes the focus indicator, and no replacement is given. Keyboard users cannot see where they are. This probably affects other pages too. | Delete the rule. Add, for example, `:focus-visible { outline: 2px solid #1F5FBF; outline-offset: 2px; }`. That blue is 6.1:1 on white. | High |
| 4 | AX-17 | 3.3.2 (A); likely 1.3.1, 4.1.2 (A) | M | All fields | The three date of birth dropdowns have no labels, so users cannot tell what each one is for. The other labels are placeholders, which disappear once the field is filled. | Put a visible `<label>` above every field. Group the date in a `<fieldset>` with the legend "Date of birth" and label its parts Day, Month and Year. | High for date of birth; medium for the others, because reviewers differ on whether a placeholder alone fails 3.3.2 |
| 5 | AX-03, AX-18 | 1.4.1, 3.3.1 (A); 3.3.3 (AA) | M | Error state | An error is shown only by a red border. No text says which field is wrong, why, or how to fix it. | Add an icon and a message beside the field, linked with `aria-describedby`, and set `aria-invalid="true"`. Keep all answers after a failed submit. | High |
| 6 | AX-01 | 1.4.3 (AA) | M | "Create account" button | White #FFFFFF on #7FB5FF is **2.11:1**. It needs 4.5:1, and fails even the 3:1 allowed for large text. | Darken the button to #1F5FBF with white text (6.1:1), or keep the light blue with #0B1F3A text (7.8:1). | High |
| 7 | AX-17 | 3.3.2 (A) | M | Required fields | A red asterisk marks required fields, but nothing explains it. | Add "Fields marked * are required" above the first field, or write "(required)" in each label. Also set `required` in code. | High |
| 8 | AX-29 | 1.4.5 (AA) | M | Heading | "Join us today" is an image of text. It cannot adapt to users' text settings and may blur when enlarged. | Use a real `<h1>` styled with CSS. "Create your Acme account" would also say more clearly what the page is for. | High |
| 9 | AX-04 | 1.1.1 (A) | M | Logo | No alternative text is given. | Use `alt="Acme"`, or `alt="Acme home"` if it links to the home page. | Medium: check the code |
| 10 | AX-03 | Related to 1.4.1; not a clear failure | m | "Terms" link | It looks exactly like the body text, so nobody can see that it is a link. 1.4.1 covers differences shown by colour alone, and here there is no difference at all. | Underline it. | High on the problem |

## Example copy for the fixes

| Field | Label and help | Error message |
|---|---|---|
| Email | **Email** (required) | "Enter an email address in the format name@example.com." |
| Password | **Password** (required), with your real rules shown before typing | "Use at least [n] characters." |
| Date of birth | **Date of birth** (required): Day, Month, Year | "Select the month you were born." |
| Country | **Country** (required) | "Select your country." |

I marked every field required for illustration. Match this to your real rules.

## What already works

- The page title, "Sign up – Acme", is clear (2.4.2).
- Text reflows at 320 px (1.4.10).
- Country is a native select, which gives good built-in keyboard and screen reader support. It still needs a label.

## Annotations missing for developers

- **Autofill purpose (1.3.5):** `email`, `bday-day`, `bday-month`, `bday-year`, and `country` or `country-name`. Also set `new-password` on the password field.
- **Focus order (2.4.3):** include the CAPTCHA replacement and the Terms link.
- **Error behaviour (4.1.3):** say how errors are announced and where focus goes after a failed submit.
- **Date dropdowns (4.1.2):** say whether they are native or custom. Custom ones need a name, role, states and keyboard behaviour.
- **Page language (3.1.1).**

## To test on the build

- Complete the form with only a keyboard, then with a screen reader such as NVDA or VoiceOver.
- Measure the contrast of placeholder text, body text, the red error text (4.5:1) and field borders (3:1).
- Check that targets are at least 24 × 24 CSS px or have enough spacing (2.5.8).
- Test 200% zoom, increased text spacing, both orientations and voice control.
- Check that choosing a dropdown value does not trigger an unexpected change (3.2.2).
- Include people who use assistive technology in testing.

This review covers a description only, so fixing these 10 items would not by itself prove conformance.

## Risks for legal to confirm

- Which accessibility law applies depends on your markets, for example the European Accessibility Act in the EU or the ADA in the US.
- If creating an account means accepting the Terms, the hidden link may weaken that consent. Legal should also confirm whether 3.3.4 (review or correct before submitting) applies.

## Questions for you

1. Is the 2-minute reset a security requirement? If not, remove it.
2. Is the CAPTCHA from a third party, and does it offer a mode without a puzzle?
3. Why do you need date of birth? If you only need to confirm age, a simpler question may do.
4. Can you share the Figma file or a test URL? That would let me check most of the 16 open items.
