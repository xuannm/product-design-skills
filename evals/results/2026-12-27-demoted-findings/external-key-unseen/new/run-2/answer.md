# Accessibility review: fragments S01 to S24

I checked the code against WCAG 2.2, levels A and AA. **17 of the 24 fragments fail or may fail at least one criterion**, 5 have only best-practice points, and 2 have no barrier (S09, S19).

**Fix first:** the fields with no label (S05, S12) and the errors that don't say what is wrong (S16, S10). These are the most likely to stop someone completing a task.

Each barrier starts with its weight:
- **Major**: makes a task hard or impossible for some users.
- **Minor**: a lesser barrier.
- **Best practice**: breaks no A or AA criterion. The criterion column then shows only the related one.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | **Major.** The search field has no label, only a placeholder. The placeholder disappears on typing and is an unreliable accessible name. The "Search" button beside it helps sighted users, so a strict auditor may treat this as a lesser issue. | 3.3.2 Labels or Instructions (A) | Add `<label for="n1">Search</label>`. If the design has no room for it, hide it visually or use `aria-label="Search"`. |
| S02 | **Major.** The header cells (Name, Age, Birthday) are `<td>`, and the names in the first column are not row headers. Screen readers cannot announce which header a value belongs to. | 1.3.1 Info and Relationships (A) | Use `<th scope="col">` for the column headers and `<th scope="row">` for Jackie and Beth. |
| S03 | **Best practice.** The label floats to the far left and the field to the far right. In a wide container, people using screen magnification may not see both together. The label is correctly linked in code. | None broken; related: 3.3.2 (A) | Put the label directly above or beside the field and remove the opposing floats. |
| S03 | **Minor, if the field asks for the user's own country.** The field's purpose is not given in code, so browsers and assistive technology cannot reliably fill it in. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="country-name"`. |
| S04 | **Major.** The artist is identified only by position ("on the right"). This means nothing to screen reader users, and is wrong if the layout changes. | 1.3.3 Sensory Characteristics (A) | Name the artist: "Taylor Swift won the Album of the year". |
| S04 | **Best practice.** The floats reverse the order: people see Ed Sheeran then Taylor Swift, but keyboard and screen reader users get Taylor Swift first. The links are independent, so the meaning survives. | None broken; related: 1.3.2 (A), 2.4.3 (A) | Put the links in the code in the order they appear, and lay them out without opposing floats. |
| S05 | **Major.** The text field has no label or accessible name. Nobody can tell what to enter. | 1.3.1 (A), 3.3.2 (A), 4.1.2 Name, Role, Value (A) | Add a visible `<label for="…">` that says what to enter, and a matching `id` on the field. |
| S06 | **Major.** The question is a heading that is not linked to the radio buttons. A screen reader user moving between fields may hear only "Yes" and "No". | 1.3.1 (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S07 | **Major.** The text alternative is a file name, "bbc-blocks-dark.png", not a description. | 1.1.1 Non-text Content (A) | Describe the image's purpose, for example `alt="BBC"` if it is the logo. Use `alt=""` if it is decorative. |
| S08 | **Major.** The question is a heading that is not linked to the checkboxes, so the options are announced without it. | 1.3.1 (A) | Wrap the group in `<fieldset>` and put the question in `<legend>`. |
| S09 | none found | – | – |
| S10 | **Major.** The error says the number "is not valid" but not how to correct it, although the code knows the rule: 10 digits starting with 7. | 3.3.3 Error Suggestion (AA) | Say what to do: "Enter a phone number with 10 digits, starting with 7". Better still, also accept a leading 0, +44 and spaces. |
| S10 | **Major.** The required format is not explained, and nothing visible says the field is required. A number typed as 07… is rejected without warning. | 3.3.2 (A) | Add a hint with an example, linked with `aria-describedby`. Mark the field as required, or mark the optional fields if most are required. |
| S10 | **Minor, if this is the user's own number.** The field's purpose is not given in code. | 1.3.5 (AA) | Add `autocomplete="tel"`, or `tel-national` if the country code is not accepted. |
| S10 | **Best practice.** The error is announced as part of the label, but the field itself is not marked as invalid. | None broken; related: 4.1.2 (A) | Add `aria-invalid="true"` while the error is showing. Move the message into its own element linked with `aria-describedby`. |
| S11 | **Best practice.** The link text "page" says nothing when read alone, as in a screen reader's list of links. The sentence around it does explain it, so 2.4.4 (A) passes. | None broken at A or AA; related: 2.4.9 Link Purpose (Link Only) (AAA) | Link more words: "Read `<a href="page.html">more about me</a>`". |
| S12 | **Major.** The label exists but is empty, so the field has no visible label and no accessible name. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Put descriptive text inside the `<label>`. |
| S13 | **Best practice.** The `title` repeats the link text. Some screen readers may read "Google" twice, and the tooltip adds nothing. | None broken; related: none | Remove the `title` attribute. |
| S14 | **Best practice.** "GDS" is never expanded, and the `<abbr>` has no `title`. Readers who don't know it get no help. | None broken at A or AA; related: 3.1.4 Abbreviations (AAA) | Write it out at first use: "Government Digital Service (GDS)". A `title` alone is not enough, because touch and keyboard users cannot easily reach it. |
| S15 | **Major.** `<dt>` and `<dd>` have no parent `<dl>`, so the term and its definition may not be announced as a pair. | 1.3.1 (A) | Wrap them in `<dl>…</dl>`. |
| S16 | **Major.** The message says there are errors but not which fields are wrong or what is wrong with them. | 3.3.1 Error Identification (A) | List each error in the summary with a link to its field. Repeat the message beside the field, linked with `aria-describedby`, and set `aria-invalid="true"`. |
| S16 | **Major.** The two fields in error (Passport number, Date of expiry) are marked only by a red border and pink background. People who cannot see the colour difference cannot find them. | 1.4.1 Use of Color (A) | Add a text error message to each field. An icon or thicker border can support the text, not replace it. |
| S16 | **Major.** Nothing explains how to correct either field. | 3.3.3 (AA) | Give the correction, for example "Enter the expiry date as it appears on your passport, such as 27 3 2031". |
| S16 | **Major.** "Date of expiry" is a free text field with no format or example. | 3.3.2 (A) | Add a visible hint with an example, or use separate labelled day, month and year fields in a `<fieldset>`. |
| S16 | **Minor, if this is the user's own passport.** The purpose of "Name on passport" is not given in code. | 1.3.5 (AA) | Add `autocomplete="name"`. |
| S17 | **Major.** The code contradicts itself: `alt=""` says the image is decorative, but `title="BBC"` gives it meaning. Assistive technology may skip it or read the title, and the tooltip is out of reach for keyboard and touch users. | 1.1.1 (A) | If the image has meaning, use `alt="BBC"` and remove the `title`. If it is decorative, keep `alt=""` and remove the `title`. |
| S18 | **Major.** The "important" icon is a CSS background image with no text alternative. Screen reader users do not learn that this is a warning. | 1.1.1 (A) | Add the word in text, such as "Warning:" or "Important:" before the message. It can be visually hidden if the icon stays. |
| S18 | **Major.** The box has a fixed width of 30em plus 40px padding, about 520px at a 16px font size. On a 320px-wide screen, or at 400% zoom, each line needs sideways scrolling. | 1.4.10 Reflow (AA) | Replace `width: 30em` with `max-width: 30em`. |
| S19 | none found | – | – |
| S20 | **Major.** The interview is audio only, and the fragment offers no transcript. Deaf and hard of hearing people cannot get the content. | 1.2.1 Audio-only and Video-only (Prerecorded) (A) | Publish a full transcript and link to it next to the audio link. |
| S20 | **Best practice.** The link does not say that it opens an audio file, or its length or size. | None broken; related: 2.4.4 (A) | "Listen to the interview (MP3, [length], [size])". |
| S21 | **Major.** The `<legend>` is empty, so the group has no name. The fieldset is also empty, so a screen reader may announce a group with nothing in it. | 1.3.1 (A) | Write a legend that describes the group. If there are no fields to group, remove the `<fieldset>`. |
| S22 | **Best practice for this text.** English text is set to run right to left. These three words still read in the right order, but they align to the right, and any added punctuation or numbers could appear in the wrong place. | None broken yet; related: 1.3.2 Meaningful Sequence (A) | Use `dir="ltr"`, or remove `dir` if the page already runs left to right. If the text should be in a right-to-left language, translate it and correct `lang`. |
| S23 | **Minor.** The French phrase is marked as Spanish (`lang="es"`), so a screen reader may read it with Spanish pronunciation. | 3.1.2 Language of Parts (AA) | Change it to `lang="fr"`. |
| S24 | **Best practice.** `role="breadcrumbs"` is not a real ARIA role, so browsers ignore it. The list still works as a list, but is not identified as breadcrumb navigation. | None broken; related: 1.3.1 (A), 4.1.2 (A) | Remove the role and wrap the list in `<nav aria-label="Breadcrumb">`. |
| S24 | **Best practice, if the last item is the current page.** Nothing identifies it as current: the `<strong>` is styled to look like the other items. | None broken; related: 1.3.1 (A) | Add `aria-current="page"` to the last link and give it a visible difference. If it is a parent page, just remove the `<strong>`. |

## What the fragments can't show
- **S07, S17, S18:** I didn't have the images, so the suggested text is based on file names and titles.
- **S10:** the red error text (#df3034) measures 4.56:1 on white, just above the 4.5:1 minimum. Check it if the page background is not white.
- **S16:** test with a screen reader whether the `role="alert"` message is announced. Alerts already present when a page loads often are not.
- **S20:** if a transcript exists elsewhere on the page, 1.2.1 may already be met.
- **S24:** the links are about 16px high. If they wrap on a narrow screen, the lines sit about 22px apart, so check target size there (2.5.8, 24px minimum).
- **All fragments:** page language, heading order, focus visibility and keyboard behaviour need the full pages. This was a code reading only, with no browser or screen reader test, so it does not show that any page conforms to WCAG.
