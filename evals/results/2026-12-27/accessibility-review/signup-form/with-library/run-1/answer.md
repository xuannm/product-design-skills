# Accessibility review – Acme sign-up form – 27 December 2026

**Target:** WCAG 2.2 level AA · **Platform:** web · **Source:** written description (`signup-form.md`); no Figma file, screenshot or live page · **Tools:** contrast calculated from the hex values

**The form does not meet WCAG 2.2 AA as described.** I found 11 problems. Two can stop people from signing up at all: the picture CAPTCHA and the 2-minute reset. Fix those first, then the focus indicator, labels and error messages.

**Summary:** 2 C (blocks some users) · 8 M (makes the task hard) · 1 m (lesser barrier)

**Coverage of the 36 checks:** 8 failed · 1 passed · 9 do not apply · 18 cannot be judged from the description

## Top issues by impact on users

1. **Blind users cannot pass the CAPTCHA**, and it has no alternative.
2. **People who type or read slowly lose their entries** after 2 minutes, without warning.
3. **Keyboard users cannot see where they are**, because the focus outline is removed.
4. **Screen reader users may not know which date dropdown is which**, and everyone loses the other labels once a field is filled.
5. **A failed submission is hard to recover from.** A red border does not say what is wrong or how to fix it.

## Findings

| # | Code | WCAG | Level | Where | Problem and evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | AX-04 | 1.1.1 (A) | C* | CAPTCHA | "Pick all images with traffic lights", with no alternative. It relies on sight alone. | Replace it with checks that need no user action, such as rate limiting, a hidden trap field and email confirmation. If a CAPTCHA must stay, offer a version that uses another sense, such as audio. | High |
| 2 | AX-14 | 2.2.1 (A) | C* | Whole form | The form resets after 2 minutes without a warning. | Remove the limit. If security requires one, warn the user, give at least 20 seconds to extend it with one simple action, and allow at least 10 extensions. Keep the entries, except the password. | High |
| 3 | AX-11 | 2.4.7 (AA) | M | All controls; style guide | `outline: none`, with no replacement described. | Delete the rule. Add a visible `:focus-visible` style, for example a 2 px outline with a 2 px offset and at least 3:1 contrast with its surroundings. | High |
| 4 | AX-17 | 3.3.2, 1.3.1, 4.1.2 (A) | M | Date of birth | Three dropdowns without labels. | Group them in a `fieldset` with the legend "Date of birth". Label them "Day", "Month" and "Year". | High for the missing labels; check names in code |
| 5 | AX-17 | 3.3.2 (A) | M | Other fields | The labels are placeholder text, so they disappear once the field has a value. | Put a permanent label above each field and link it with `for`/`id`. Keep placeholders for optional examples only. | High |
| 6 | AX-03, AX-18 | 1.4.1, 3.3.1 (A), 3.3.3 (AA) | M | Error state | An invalid field only gets a red border: no text, no icon, no instructions. | Add a text message beside the field that says how to fix it, plus an icon. Link it with `aria-describedby` and set `aria-invalid="true"`. | High |
| 7 | AX-01 | 1.4.3 (AA) | M | "Create account" button | #FFFFFF on #7FB5FF = **2.11:1**. It needs 4.5:1, and misses even the 3:1 for large text. | Darken the button: white on #1A5FCC = 5.91:1. Or keep the blue with dark text: #1A1A1A on #7FB5FF = 8.25:1. | High (calculated) |
| 8 | AX-29 | 1.4.5 (AA) | M | Heading | "Join us today" is an image of words. | Use real text in an `h1`. "Create your Acme account" would also describe the page better. | High |
| 9 | AX-03 | 1.4.1 (A) | M | "Terms" link | Same colour as the body text and no underline, so nobody can see that it is a link. | Underline it. | High on the problem; medium on the criterion† |
| 10 | AX-04 | 1.1.1 (A) | M | Logo | No alternative text is given. | Use `alt="Acme"`. If the logo links to the home page, use `alt="Acme home"`. | High for the design; check the build |
| 11 | AX-17 | 3.3.2 (A) | m | Required fields | A red asterisk with no explanation. | Add "Fields marked * are required" above the form, or write "(required)" in each label. Set `required` in code. | Medium |

\* The checklist's default for these two is M. I raised both to C because some users cannot finish the task.

† WCAG 1.4.1 is written about colour as the only cue. Here there is no cue at all, so an auditor might not record it under that criterion. The fix is needed either way.

### Two points that are easy to misreport

- **The CAPTCHA fails 1.1.1, not 3.3.8 (Accessible Authentication).** 3.3.8 covers logging in, and at level AA it allows object recognition. If the same CAPTCHA appears at sign-in, removing it is still the better choice.
- **The asterisk does not fail the colour rule.** It is a symbol as well as a colour. The problem is that nothing explains it.

## What already works

- **Page title:** "Sign up – Acme" is clear (2.4.2).
- **Reflow:** the text is reported to reflow at 320 px (1.4.10). I have not tested it, and zoom to 200% is not mentioned.
- **Country field:** a native select has keyboard support built in. It still needs a permanent label.

## Annotations missing for developers

- **Autofill (1.3.5):** `email`, `new-password`, `bday-day`, `bday-month`, `bday-year` and `country` (or `country-name`, if the values are full names).
- **Focus order:** suggested as email, password, day, month, year, country, Terms, Create account. Match it to the visual order.
- **After a failed submission:** move focus to an error summary or the first invalid field. Announce any message that appears without moving focus (4.1.3).
- **Structure and language:** the `h1`, the form's name and the page's `lang` value.
- **Password rules:** show them before the user types, and allow paste and password managers.

## To test on the build and with assistive technology

**Values I need from the design**
- Contrast of placeholder text, asterisk, field borders and the red error border
- Target sizes: at least 24 × 24 CSS px, or enough spacing (inline text links are exempt)

**Browser tests**
- Complete the form with the keyboard only, including the date dropdowns
- Zoom to 200%, increase text spacing, and try both screen orientations
- Check that choosing a country or date does not trigger an unexpected change

**Assistive technology**
- Complete the form, including an error, with NVDA or JAWS on Windows and VoiceOver on macOS and iOS
- Try voice control: saying "Click Create account" should work

Include people who use assistive technology in the testing. This review does not replace that, and it cannot show that the page conforms to WCAG.

## Risks for legal to confirm

- **Accessibility law:** which rules apply depends on your markets and service, for example the European Accessibility Act in the EU or the ADA in the US.
- **Accepting the Terms:** if creating an account is a legal commitment, 3.3.4 requires that it can be reversed, checked or confirmed. A link that nobody can see may also weaken the claim that users were shown the Terms.

I applied no industry pack, because the description names no industry. If this is a health, finance or children's service, a specialist should check the identity, consent and age rules.

## Questions for you

1. Why does the form reset after 2 minutes? If there is no security reason, remove the limit.
2. Does the style guide define any replacement for the focus outline? If not, the problem probably affects every Acme page that uses it.
3. Can you share the Figma file or a test link? That would let me judge many of the 18 open checks.
