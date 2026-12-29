I checked the code only, not rendered pages. 18 of the 24 fragments fail, or probably fail, WCAG 2.2 at level A or AA. S03, S11 and S14 have barriers that do not fail A or AA. S09, S13 and S19 have none, though S13 and S19 could be tidied.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | The search field has no label, only a placeholder. The hint disappears on typing and is not a reliable name. The "Search" button beside it helps sighted users, so this is a less severe case than S05. | 1.3.1 Info and Relationships (A), 3.3.2 Labels or Instructions (A); arguable, because the adjacent button can count as the visible label | Add `<label for="n1">Search</label>`. It can be visually hidden if the button stays next to the field. |
| S02 | The column headers are `<td>`, so screen readers do not announce them with the data cells. The names are not marked as row headers either. | 1.3.1 Info and Relationships (A) | Use `<th scope="col">` for Name, Age and Birthday, and `<th scope="row">` for Jackie and Beth. |
| S03 | The label is pushed to the far left and the input to the far right. On a wide page, people using magnification may not see them together. | No clear failure: the label is correctly linked in code. Best practice related to 3.3.2 (A) | Remove the floats. Put the label directly above the input, or close beside it. |
| S04 | "The artist on the right" identifies the winner by position alone. This means nothing to screen reader users, and breaks if the layout changes. | 1.3.3 Sensory Characteristics (A) | Name the artist: "Taylor Swift won the Album of the year". |
| S05 | The text field has no label or accessible name, so nobody can tell what to enter. | 1.3.1 (A), 3.3.2 (A), 4.1.2 Name, Role, Value (A) | Add a visible `<label for="…">` and a matching `id` on the input. |
| S06 | The question is a heading that is not linked to the radio buttons. A screen reader user moving to them may hear only "Yes" or "No". | 1.3.1 Info and Relationships (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S07 | The alt text is a file name, which does not say what the image shows. | 1.1.1 Non-text Content (A) | Describe the content or purpose, probably `alt="BBC"`. Use `alt=""` if it is decorative. |
| S08 | The question is a heading that is not linked to the checkboxes, so the options are announced without it. | 1.3.1 Info and Relationships (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S09 | none found | – | – |
| S10 | The error says only "is not valid". It does not explain what is wrong or how to correct it. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter a 10-digit phone number starting with 7". |
| S10 | The field accepts only 10 digits starting with 7 and is required, but neither rule is shown. A number typed with a leading 0, a country code or spaces is rejected. | 3.3.2 Labels or Instructions (A) | Show the format and that the field is required. Better still, accept common formats and clean up the number in code. |
| S11 | The link text "page" is vague when read out of context, such as in a screen reader's list of links. | 2.4.9 Link Purpose (Link Only) (AAA). Passes 2.4.4 (A), because the sentence gives the context | Link a meaningful phrase: `<a href="page.html">More about me</a>`. |
| S12 | The label exists but is empty, so the field has no visible label or accessible name. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Put descriptive text inside the `<label>`. |
| S13 | none found | – | Optional: remove `title="Google"`. It repeats the link text, and some screen readers may read it twice. |
| S14 | "GDS" is never expanded, and the `<abbr>` has no `title`. | 3.1.4 Abbreviations (AAA) | Write it out on first use: "Government Digital Service (GDS)". Do not rely on `title` alone, as touch and keyboard users cannot easily reach it. |
| S15 | `<dt>` and `<dd>` have no parent `<dl>`, so the term and its definition are not exposed as a list. | 1.3.1 Info and Relationships (A) | Wrap them in `<dl>…</dl>`. |
| S16 | The fields with errors are marked only by a red border and pink background. People who cannot see the colour difference cannot find them. | 1.4.1 Use of Color (A) | Add a text error message next to each affected field, with an icon if you like. |
| S16 | The alert says there are errors, but not which fields are wrong or what the errors are. Nothing in the code marks the fields either. | 3.3.1 Error Identification (A) | List each error in the summary and link it to its field. Add `aria-invalid="true"`, and connect each field message with `aria-describedby`. |
| S16 | There is no advice on how to correct the passport number or the expiry date. | 3.3.3 Error Suggestion (AA) | Give specific help, for example "Enter the expiry date as DD MM YYYY". |
| S16 | "Date of expiry" is a free text field with no format shown. | 3.3.2 Labels or Instructions (A) | Add a visible hint such as "For example, 27 03 2030", or use separate labelled day, month and year fields. |
| S17 | `alt=""` marks the image as decorative, but `title="BBC"` suggests it has meaning. Screen readers may skip it, and the title appears only on mouse hover. | 1.1.1 Non-text Content (A) | If it has meaning, use `alt="BBC"` and remove the `title`. If it is decorative, keep `alt=""` and remove the `title`. |
| S18 | The "important" icon is a CSS background image with no text alternative. Screen reader users do not learn that this is a warning. | 1.1.1 Non-text Content (A) | Add the meaning as text, such as "Important:" or "Warning:", visible or visually hidden. |
| S18 | The box has a fixed width of `30em` plus padding (about 520px at a 16px font size). On a 320px-wide screen or at 400% zoom, reading needs sideways scrolling. | 1.4.10 Reflow (AA), unless another style overrides the width | Use `max-width: 30em` instead of `width: 30em`. |
| S19 | none found | – | Optional: replace the spacer image with CSS spacing. The empty alt is correct. |
| S20 | The audio interview has no transcript in this fragment, so deaf and hard of hearing people cannot access it. | 1.2.1 Audio-only and Video-only (Prerecorded) (A), unless a transcript is elsewhere on the page | Publish a full transcript and link to it next to the audio. It also helps to state the format and length in the link. |
| S21 | The `<legend>` is empty, so the group has no name. The fieldset also contains no fields. | 1.3.1 Info and Relationships (A) | Write a legend that describes the group, or remove the fieldset if it is not needed. |
| S22 | English text is set to run right to left. It will align to the wrong side, and any punctuation added later could appear in the wrong place. | 1.3.2 Meaningful Sequence (A) is the closest match. The effect is mild here, because these words still display in the right order | Remove `dir="rtl"` or use `dir="ltr"`. |
| S23 | The quote is French but is marked as Spanish (`lang="es"`), so a screen reader will use the wrong pronunciation. | 3.1.2 Language of Parts (AA) | Change it to `lang="fr"`. |
| S24 | `role="breadcrumbs"` is not a valid ARIA role. Browsers ignore it, so the list is not identified as breadcrumb navigation. | 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A) | Remove the role and wrap the list in `<nav aria-label="Breadcrumb">`. If the last link is the current page, add `aria-current="page"`. |

**Also check: autocomplete.** If these fields ask for the user's own details, they also need an `autocomplete` value under 1.3.5 Identify Input Purpose (AA):

- **S03:** `country-name`
- **S10:** `tel`, or `tel-national` if you keep the number without a country code
- **S16, "Name on passport":** `name`

**Fix first:** S05, S12 and S16. They are the most likely to stop someone completing a form.
