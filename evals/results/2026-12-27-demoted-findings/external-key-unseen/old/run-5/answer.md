**21 of the 24 fragments have at least one barrier; S09, S13 and S19 have none.** Fix S05, S12 and S16 first: they can stop someone completing a form.

I checked the code against WCAG 2.2 A and AA. Rows marked **Advisory** are real obstacles for some people, but not clear A or AA failures.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | **Advisory.** The search field has no label, only a placeholder, which disappears on typing and is a weak source for the field's name. The "Search" button beside it helps sighted users. | 3.3.2 Labels or Instructions (A), borderline | Add `<label for="n1">Search</label>` (it can be visually hidden, since the button is visible), or `aria-label="Search"`. |
| S02 | The column headers are `<td>`, so screen readers do not link "Age" or "Birthday" to the values below. | 1.3.1 Info and Relationships (A) | Use `<th scope="col">` for Name, Age and Birthday, and `<th scope="row">` for Jackie and Beth. |
| S03 | **Advisory.** The label floats to the far left and the field to the far right. People using magnification may not see both together. The code link between them is correct. | No direct A/AA failure; relates to 3.3.2 | Remove the floats and put the label directly above the field. |
| S04 | "The artist on the right" identifies the winner by position only. This means nothing to screen reader users. | 1.3.3 Sensory Characteristics (A) | Name the artist: "Taylor Swift won the Album of the year". |
| S05 | The text field has no label or accessible name, so nobody can tell what to enter. | 1.3.1 (A), 3.3.2 (A), 4.1.2 Name, Role, Value (A) | Add a visible `<label for="…">` and a matching `id` on the input. |
| S06 | The question is a heading that is not tied to the radio buttons. A screen reader user may hear only "Yes" or "No". | 1.3.1 (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S07 | The alt text is a file name, not a description of the image. | 1.1.1 Non-text Content (A) | Write the meaning, probably `alt="BBC"`. Use `alt=""` if the image is decorative. |
| S08 | The question is a heading that is not tied to the checkboxes, so the options are announced without it. | 1.3.1 (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. Add "Select all that apply". |
| S09 | none found | – | – |
| S10 | The error says only "is not valid", although the code knows the expected format. | 3.3.3 Error Suggestion (AA) | Say how to correct it: "Enter 10 digits starting with 7, for example 7123456789". |
| S10 | The required format is not explained before the user types. | 3.3.2 (A) | Add a permanent hint with the format. Better still, also accept spaces, a leading 0 and a country code. |
| S10 | The field is mandatory (`required`), but nothing visible says so. | 3.3.2 (A) | Add "(required)" to the label, or state that all fields are required. |
| S10 | The field's purpose is not given in code, so autofill support is unreliable. Applies if this is the user's own number. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="tel"`, or `tel-national` if no country code is accepted. |
| S11 | **Advisory.** The link text "page" is vague when read in a list of links. The sentence around it does give the context, so 2.4.4 (A) passes. | 2.4.9 Link Purpose (Link Only) (AAA) | Link a meaningful phrase: `<a href="page.html">More about me</a>`. |
| S12 | The label exists but is empty, so the field has no name. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Put descriptive text inside the `<label>`. |
| S13 | none found | – | Optional: remove `title="Google"`. It repeats the link text and some screen readers may read it twice. |
| S14 | **Advisory.** The abbreviation "GDS" is not expanded. | 3.1.4 Abbreviations (AAA) | Write "Government Digital Service (GDS)" at first use. A `title` alone is not reachable by keyboard or touch. |
| S15 | `<dt>` and `<dd>` have no parent `<dl>`, so the term and definition are not exposed reliably as a list. Applies if the `<dl>` is really missing from the page. | 1.3.1 (A) | Wrap the pair in `<dl>…</dl>`. |
| S16 | The two fields in error are marked only by a red border and pink background. | 1.4.1 Use of Color (A) | Add a text message, and ideally an icon, to each field in error. |
| S16 | The message at the top does not say which fields are wrong, what is wrong or how to fix it. | 3.3.1 Error Identification (A), 3.3.3 (AA) | List the errors at the top with links to the fields. Repeat each one beside its field, for example "Enter your passport number". |
| S16 | The error state exists only in the styling, so screen readers do not announce which fields are invalid. | 1.3.1 (A) | Add `aria-invalid="true"` to those inputs and link each message with `aria-describedby`. |
| S16 | "Date of expiry" is a free text field with no format shown. | 3.3.2 (A) | Add a hint, such as "For example, 27 3 2031", or use separate day, month and year fields. |
| S16 | The purpose of "Name on passport" is not given in code. Applies if it is the user's own passport. | 1.3.5 (AA) | Add `autocomplete="name"`. Also correct the misleading `name` values: "name" is on the passport number and "date-of-birth" on the expiry date. |
| S17 | The image is marked as decorative (`alt=""`) but has the title "BBC". The two conflict, and screen readers may skip it. | 1.1.1 (A) | If it is meaningful, use `alt="BBC"` and remove the `title`. If decorative, keep `alt=""` and remove the `title`. |
| S18 | The "important" icon is a CSS background image with no text equivalent, so screen reader users miss that this is a warning. | 1.1.1 (A) | Add real text, such as "Important:" or "Warning:", before the message. It can be visually hidden if the icon stays. |
| S18 | The fixed `width: 30em` is about 520 px with padding at 16 px text. It forces sideways scrolling on a 320 px viewport or at high zoom. | 1.4.10 Reflow (AA) | Replace it with `max-width: 30em`. |
| S19 | none found | – | Optional: replace the spacer image with CSS spacing. Its `alt=""` is correct. |
| S20 | The interview is audio only and no transcript is offered, so deaf and hard of hearing people cannot use it. Applies if there is no transcript elsewhere on the page. | 1.2.1 Audio-only and Video-only (Prerecorded) (A) | Publish a transcript and link it beside the audio. Also show the format and length: "Listen to the interview (MP3, 12 minutes)". |
| S21 | The `<legend>` is empty, so the group has no name. | 1.3.1 (A) | Write the group's question or topic in the `<legend>`. If the fieldset is not needed, remove it. |
| S22 | English text is set to run right to left. It aligns to the wrong side, and any punctuation or numbers added could appear out of order. | 1.3.2 Meaningful Sequence (A); a risk with this exact text, not a certain failure | Remove `dir="rtl"` or use `dir="ltr"`. If a right-to-left translation was intended, add it and set the correct `lang`. |
| S23 | The French phrase is marked as Spanish (`lang="es"`), so a screen reader uses the wrong pronunciation. | 3.1.2 Language of Parts (AA) | Change it to `lang="fr"`. |
| S24 | `role="breadcrumbs"` is not a valid ARIA role. Browsers ignore it, so the list is not identified as breadcrumb navigation. | 1.3.1 (A); 4.1.2 (A) is also often cited | Remove the role and wrap the list in `<nav aria-label="Breadcrumb">`. If the last link is the current page, add `aria-current="page"`. |

**What the fragments cannot show**

- **Images:** I did not see them, so the alt text for S07 and S17 is inferred from the file name and title.
- **Contrast:** the red error text in S10 (`#df3034`) is about 4.55:1 on white, just above the 4.5:1 minimum. It would fail on most tinted backgrounds.
- **S24 on narrow screens:** if the breadcrumb wraps, its rows sit about 22 px apart, so the links may miss the 24 px target size (2.5.8, AA). Check this in the browser.
- **Whole-page checks:** page language, title, heading order, keyboard use, focus visibility and screen reader output need the live pages. "None found" applies to the fragment, not to its page.
