# Accessibility check: fragments S01 to S24

I read the code against WCAG 2.2 level A and AA and calculated the contrast of the declared colours. I did not test in a browser or with a screen reader.

22 fragments have at least one barrier, and 2 have none (S09, S19). In four of the 22 (S03, S11, S13, S14) the barrier is real but does not fail A or AA; the criterion column says so. Start with S05, S12 and S16, which can stop someone completing a form.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | The search field has no label, only a placeholder. The placeholder disappears on typing and is a weak source for the field's name. The "Search" button beside it helps sighted users, so this is less severe than S05. | 1.3.1 Info and Relationships (A), 3.3.2 Labels or Instructions (A); arguable, because of the button and placeholder | Add `<label for="n1">Search</label>`, visible if possible. At minimum, add `aria-label="Search"`. |
| S02 | The column headers (Name, Age, Birthday) are `<td>`, so screen readers do not link the data to its headers. The names in the first column are not marked as row headers either. | 1.3.1 Info and Relationships (A) | Use `<th scope="col">` for the header row and `<th scope="row">` for Jackie and Beth. |
| S03 | The label floats to the far left and the field to the far right. In a wide container, someone using screen magnification may see one without the other. The label is correctly linked in code. | No A/AA failure; good practice related to 3.3.2 | Remove the floats. Put the label directly above the field, or right beside it. |
| S04 | "The artist on the right" identifies the winner by screen position alone. This means nothing to a screen reader user, and is wrong if the layout changes. | 1.3.3 Sensory Characteristics (A) | Name the artist: "Taylor Swift won Album of the Year". |
| S05 | The text field has no label or name of any kind, so nobody can tell what to enter. | 1.3.1 (A), 3.3.2 (A), 4.1.2 Name, Role, Value (A) | Add a visible `<label for="…">` and a matching `id` on the input. |
| S06 | The question is a heading that is not linked to the radio buttons. A screen reader user who tabs to them may hear only "Yes" or "No", without the question. | 1.3.1 Info and Relationships (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S07 | The alt text is a file name, "bbc-blocks-dark.png", not a description. | 1.1.1 Non-text Content (A) | Use `alt="BBC"` if it is the logo. If it is a link, describe the destination, such as "BBC home". If it is decorative, use `alt=""`. |
| S08 | The question is a heading that is not linked to the checkboxes, so the options are read without it. | 1.3.1 Info and Relationships (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S09 | none found | – | – |
| S10 | The error says only "is not valid". The field accepts exactly 10 digits starting with 7, but the user is never told. Someone typing 07… or +44… cannot tell what is wrong. | 3.3.3 Error Suggestion (AA) | State the format: "Enter a phone number with 10 digits, starting with 7". Better still, also accept spaces, 0 and +44. Add `aria-invalid="true"` while the error shows. |
| S11 | The link text is just "page", which says nothing when links are read out as a list. | 2.4.9 Link Purpose (Link Only) (AAA). It passes 2.4.4 (A), because the sentence gives the context. | Link more words: `Visit <a href="page.html">my profile page</a>`, adjusted to the real destination. |
| S12 | A `<label>` exists but is empty, so the field has no visible label and no name. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Put descriptive text in the label. |
| S13 | The `title` repeats the link text. Some screen readers may announce "Google" twice, and the tooltip adds nothing. | No A/AA failure; good practice | Remove the `title`. |
| S14 | "GDS" is never expanded: the `<abbr>` has no `title` and the text gives no full form. | 3.1.4 Abbreviations (AAA); no A/AA failure | Write it out at first use: "Government Digital Service (GDS)". A `title` alone does not reach touch or keyboard users. |
| S15 | `<dt>` and `<dd>` are not inside a `<dl>`, so the link between term and definition is lost. | 1.3.1 Info and Relationships (A) | Wrap the pair in `<dl>…</dl>`. If the `<dl>` was only cut from this extract, there is no barrier. |
| S16 | The two fields in error are marked only by a red border and pink fill. People who cannot perceive the colours cannot tell which fields to fix. | 1.4.1 Use of Color (A) | Add an error message in text, ideally with an icon, beside each field in error. |
| S16 | The message says there are errors, but not which fields are wrong, what is wrong or how to fix it. Nothing in the code marks the invalid fields. | 3.3.1 Error Identification (A), 3.3.3 Error Suggestion (AA) | List the errors in the summary, each linked to its field. Repeat each message at the field, such as "Enter the expiry date, for example 27 3 2031". Link it with `aria-describedby` and set `aria-invalid="true"`. |
| S17 | The empty `alt` marks the image as decorative, but `title="BBC"` gives it a meaning. Assistive technology may skip it or handle it inconsistently, and the title appears only on mouse hover. | 1.1.1 Non-text Content (A) | If it has meaning, use `alt="BBC"` and remove the `title`. If it is decorative, keep `alt=""` and remove the `title`. |
| S18 | The "important" icon is a CSS background image with no text alternative. Screen reader users do not learn that this is a warning, and the icon can disappear in high-contrast modes. | 1.1.1 Non-text Content (A) | Add the word in text, such as "Important:" or "Warning:", visible or visually hidden. |
| S18 | The box has a fixed width of `30em` plus 40px padding, about 520px at a 16px font size. On a 320px screen, or at 400% zoom, each line needs sideways scrolling. | 1.4.10 Reflow (AA), unless other CSS overrides the width | Replace `width: 30em` with `max-width: 30em`. |
| S19 | none found (the spacer image has `alt=""`, so it is ignored correctly; CSS spacing would be cleaner) | – | – |
| S20 | The link goes to an audio file and no transcript is offered in the fragment. Deaf and hard of hearing people cannot get the content. | 1.2.1 Audio-only and Video-only (Prerecorded) (A), unless a transcript is elsewhere on the page | Add a transcript link beside it: "Read the transcript". Also useful: give the format and length in the audio link. |
| S21 | The `<legend>` is empty, so the group has no name. The fieldset is also empty. | 1.3.1 Info and Relationships (A) | Write a legend that describes the group. If there is nothing to group, remove the fieldset. |
| S22 | English text is set to run right to left. It aligns to the wrong side, and any punctuation or numbers added could appear in the wrong place. | 1.3.2 Meaningful Sequence (A); arguable for this short phrase, as its words still display in order | Remove `dir="rtl"` or use `dir="ltr"`. If Arabic or similar text was meant to be here, supply the translation and set `lang` to match. |
| S23 | The French phrase is marked as Spanish (`lang="es"`), so a screen reader may use Spanish pronunciation. | 3.1.2 Language of Parts (AA) | Change to `lang="fr"`. |
| S24 | `role="breadcrumbs"` is not a valid ARIA role, so browsers ignore it. Nothing identifies the list as breadcrumb navigation. | 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A) | Remove the role and wrap the list in `<nav aria-label="Breadcrumb">`. If the last link is the current page, add `aria-current="page"` to it. |

## To check on the real pages

- **Autofill (1.3.5, AA):** if these fields ask for the user's own details, add `autocomplete`: `country-name` in S03, `tel` in S10 and `name` for "Name on passport" in S16.
- **Link size (2.5.8, AA):** if the breadcrumb in S24 wraps, its rows are only about 22px apart and the links about 16px high. The minimum is 24px, so add line height or spacing.
- **Contrast:** the red error text in S10 (#df3034) is 4.56:1 on white, just above the required 4.5:1. On the pink used in S16 (#fae1e1) it would drop to 3.67:1 and fail.
- **Possible code error:** in S16, the "Date of expiry" field is named `date-of-birth`. It is not an accessibility barrier, but it looks like a mistake.

"None found" applies only to the code shown. Page title, page language, heading order, keyboard focus and screen reader output need a test on the full pages.
