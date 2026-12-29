# Accessibility check of fragments S01 to S60

I checked the code against WCAG 2.2, levels A and AA. No row is a level A or AA failure if its criterion column says **advisory**: it is a lesser barrier, a level AAA point or good practice. Rows marked **to confirm** depend on something the fragment does not show, such as an image, a video or the page's CSS.

**Fix first:**
- **S14:** the video may trigger seizures.
- **S26:** only colour separates edible from deadly mushrooms.
- **S30:** the help text can't be reached by keyboard.
- **S08, S12, S16, S27, S57:** these controls have no name.
- **S47, S59:** these fields have no label in code.
- **S54:** the error message is almost invisible.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | none found | – | – |
| S02 | `lang="frrr"` is not a valid language code, so a screen reader won't switch to French pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | The word "Pizza" exists only in CSS generated content. It is lost when styles are off and may not be read out. | 1.3.1 Info and Relationships (A) | Put "Pizza" in the HTML text. |
| S04 | The link text "Click here" means nothing in a list of links. The rest of the sentence does explain it, so level A is met. | 2.4.9 Link Purpose (Link Only) (AAA), advisory | Link the meaningful words: `<a href="rockies.html">More information on the Rocky Mountains</a>`. |
| S05 | The ASCII art has no text alternative. A screen reader reads out a string of punctuation. | 1.1.1 Non-text Content (A) | Use real text, or wrap the art in an element with `role="img"` and an `aria-label` giving its meaning. |
| S06 | The video has no captions track. To confirm: captions could be burnt into the picture. | 1.2.2 Captions (Prerecorded) (A) | Add `<track kind="captions" srclang="en" label="English" src="…">`. |
| S06 | No audio description or text alternative is offered for what is only shown visually. To confirm by watching the video. | 1.2.3 Audio Description or Media Alternative (A), 1.2.5 Audio Description (AA) | Provide an audio-described version. A full transcript alone meets 1.2.3 but not 1.2.5. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no name. | 1.1.1 Non-text Content (A), 4.1.2 Name, Role, Value (A) | Describe the action, for example `alt="Submit application"`. |
| S09 | A link is used to run a script. It is announced as a link but goes nowhere, and it fails without JavaScript. | 4.1.2 Name, Role, Value (A) | Use `<button type="button">` with a script event handler. |
| S09 | "Press me!" does not say what will happen. | 2.4.4 Link Purpose (In Context) (A) | Name the action, for example "Show greeting". |
| S10 | There are two columns of row headers and no `scope`. Screen readers may not link each figure to both its road and its junction. | 1.3.1 Info and Relationships (A) | Add `scope="col"` to the top headers and `scope="row"` to the road and junction headers. Test with a screen reader; if needed, use `id` and `headers`. |
| S11 | No transcript is offered for the audio. To confirm: there may be one elsewhere on the page. | 1.2.1 Audio-only and Video-only (Prerecorded) (A) | Put a transcript, or a link to one, next to the player. |
| S12 | The link is empty. Keyboard users land on it, but it has no name and nothing to see. | 2.4.4 Link Purpose (In Context) (A), 4.1.2 Name, Role, Value (A) | Add link text, for example "Google", or remove the link. |
| S13 | `alt="click"` does not say what the image button does. | 1.1.1 Non-text Content (A), 2.4.6 Headings and Labels (AA) | Describe the action, for example `alt="Submit application"`. |
| S14 | The title suggests the Pokémon scene known for causing seizures through flashing. To confirm with a flash analysis tool, not by watching. | 2.3.1 Three Flashes or Below Threshold (A) | Remove the video, or use a version edited to stay below the flash threshold. A warning alone does not meet the criterion. |
| S15 | Each link is a single letter with nothing to say what it leads to. To confirm: a heading on the page may explain it. | 2.4.4 Link Purpose (In Context) (A) | Put the links in a list inside `<nav aria-label="A to Z index">`, with names such as "Topics starting with A". |
| S15 | The targets are too small and too close: about 7–8 px wide, 17 px high and 11–12 px from centre to centre in Chrome's default style. To confirm with the page's CSS. | 2.5.8 Target Size (Minimum) (AA) | Give each link an area of at least 24 × 24 CSS px. |
| S16 | The image button has no `alt`. A screen reader may read the file name or just "button". | 1.1.1 Non-text Content (A), 4.1.2 Name, Role, Value (A) | Add an `alt` that describes the action, for example `alt="Submit application"`. |
| S17 | A whole table sits inside a header cell. The header for £609.98 becomes the full content of the inner table. | 1.3.1 Info and Relationships (A) | Keep only "Holiday" in the `<th scope="row">`. Move the breakdown to its own table with a caption, or to ordinary rows. |
| S18 | "Read more" means nothing in a list of links. The heading above gives the context, so level A is met. | 2.4.9 Link Purpose (Link Only) (AAA), advisory | Use "Read more about polar bears". |
| S19 | The image is marked as decorative, but its file name suggests the BBC logo. To confirm: if it is purely decorative, the empty `alt` is right. | 1.1.1 Non-text Content (A) | If it carries meaning, use `alt="BBC"`. |
| S20 | "about football" is hidden with `display:none`, so screen readers don't get it either. The link is only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or hide it with a visually-hidden class that keeps it available to screen readers. |
| S21 | The image and the text are two separate links to the same page. "Red Panda" is announced twice and there are two tab stops. | 1.1.1 Non-text Content (A), technique H2, advisory | Put the image and text in one link and give the image `alt=""`. |
| S22 | The alert says there are errors but not which fields are wrong or what the errors are. | 3.3.1 Error Identification (A) | List each error in the alert with a link to its field. Repeat it beside the field, with `aria-describedby` and `aria-invalid="true"`. |
| S22 | Nothing says how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter your date of birth, like 27 3 1985". |
| S22 | The date of birth field does not show the expected format. | 3.3.2 Labels or Instructions (A) | Add a format hint and link it with `aria-describedby`. |
| S22 | Fields that appear to ask for the user's own details do not state their purpose, so browsers can't reliably fill them in. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="given-name"`, `"family-name"` and `"bday"`. |
| S23 | none found | – | – |
| S24 | Floats change the order. The eye sees First, Third, Second; the keyboard goes First, Second, Third. | 2.4.3 Focus Order (A), 1.3.2 Meaningful Sequence (A) | Put the links in the HTML in the order they appear, and lay them out with flexbox without reordering. |
| S24 | The links all point to `#`, so they lead nowhere. If they run scripts, their role is wrong. To confirm: this may be placeholder code. | 4.1.2 Name, Role, Value (A) | Give each link a real address, or use `<button>` for actions. |
| S25 | The list is made with asterisks and line breaks, so it is not announced as a list. | 1.3.1 Info and Relationships (A) | Use `<ul>` and `<li>`. |
| S26 | Only red or green text shows which mushrooms are deadly. People who are colour-blind or use a screen reader can't tell. | 1.4.1 Use of Color (A), 1.3.1 Info and Relationships (A) | Make two lists headed "Safe to eat" and "Poisonous", or add the word to each item. |
| S27 | The link contains only an image with an empty `alt`, so it has no name. | 1.1.1 Non-text Content (A), 2.4.4 Link Purpose (In Context) (A), 4.1.2 Name, Role, Value (A) | Use `alt="BBC homepage"`. |
| S28 | "about rugby" is hidden with `visibility:hidden`, so screen readers don't get it either. The link is only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or use a visually-hidden class. |
| S29 | The French sentence is not marked as French, so it is read with English pronunciation. | 3.1.2 Language of Parts (AA) | Wrap it in `<span lang="fr">`. |
| S30 | The help text opens only on mouse hover. The "?" is a `span` that can't take keyboard focus. | 2.1.1 Keyboard (A) | Show the hint permanently under the label. Otherwise use a `<button>` with `aria-expanded` that opens it. |
| S30 | The help text closes when the pointer moves onto it, and it can't be dismissed without moving the pointer. | 1.4.13 Content on Hover or Focus (AA) | Permanent text solves this. Otherwise keep it open while hovered and close it with Esc. |
| S30 | The help text is not reliably linked to the field while hidden, and the "?" becomes part of the field's name. | 1.3.1 Info and Relationships (A) | Move the "?" and the hint out of the `<label>`. Give the hint an `id` and point to it with `aria-describedby`. |
| S31 | Two different fields have the same label, "Name". | 2.4.6 Headings and Labels (AA), 3.3.2 Labels or Instructions (A) | Use distinct labels, for example "First name" and "Last name", or group each field under its own `<legend>`. |
| S32 | The image has no `alt`. A screen reader may read the file name. | 1.1.1 Non-text Content (A) | Add `alt="BBC"`, or `alt=""` if it is decorative. |
| S33 | The hint is not linked to the field. Someone tabbing through the form with a screen reader won't hear it. | 1.3.1 Info and Relationships (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S34 | The text is dense, with long sentences and legal terms, and is hard to read for many people. | 3.1.5 Reading Level (AAA), advisory | Use short sentences and a list of what each Title funds, or add a plain-language summary. |
| S34 | CARE, AIDS and HIV are not explained, and the same law appears to have two names ("CARE Act" and "Ryan White Act"). | 3.1.4 Abbreviations (AAA), advisory | Expand each abbreviation at first use and keep to one name for the law. |
| S35 | The link looks the same as the bold black text around it. It is underlined only on mouse hover. | 1.4.1 Use of Color (A), failure F73 | Underline the link at all times. |
| S36 | none found | – | – |
| S37 | The table has headers but no data, so the headers describe nothing. | 1.3.1 Info and Relationships (A), advisory | Add the data rows. If there is no data, replace the table with a message such as "No results". |
| S38 | "global nav" and "page nav" are plain `div`s. If they hold navigation, screen reader users can't find or jump to it. | 1.3.1 Info and Relationships (A) | Use `<nav aria-label="Global">` and `<nav aria-label="Page">`. |
| S38 | Both elements have the same `id`. Labels, skip links or scripts that use it will reach only the first. | 4.1.1 Parsing (removed in WCAG 2.2; level A in 2.1), advisory | Give each element a unique `id`. |
| S39 | The `alt` says "Twitter", but the file name suggests the BBC logo. To confirm by looking at the image. | 1.1.1 Non-text Content (A) | Make the `alt` match the image, for example `alt="BBC"`. |
| S40 | The link opens a video file without saying so. The user may get an unexpected download or player. | 2.4.4 Link Purpose (In Context) (A), advisory | Add type, length and size: "Watch the interview (video, MOV, 5 minutes, 40 MB)". |
| S40 | No captions or transcript are offered with the video. To confirm: the file may contain captions. | 1.2.2 Captions (Prerecorded) (A), 1.2.3 Audio Description or Media Alternative (A) | Publish it in an accessible player with captions, and link a transcript. |
| S41 | none found | – | – |
| S42 | The link opens a bare image file. The text "bat" doesn't say so, and the opened image has no text alternative. | 1.1.1 Non-text Content (A), 2.4.4 Link Purpose (In Context) (A), advisory | Show the image on a page with a proper `alt`, and use link text such as "Photo of my favourite bat". |
| S43 | none found | – | – |
| S44 | none found | – | – |
| S45 | none found | – | – |
| S46 | A plain paragraph takes keyboard focus although nothing can be done with it. It adds a useless tab stop. | 2.4.3 Focus Order (A), advisory | Remove `tabindex="0"`. |
| S47 | The second and third fields have no label in code. A screen reader says only "edit text". | 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A) | Give each field its own `<label>`: "Day", "Month", "Year". Group them in a `<fieldset>` with the legend "Your child's date of birth". |
| S47 | Nothing visible says which field is day, month or year. | 3.3.2 Labels or Instructions (A) | Show the three labels, plus an example such as "27 3 2015". |
| S48 | Two links have the same text, "Lions", but go to different sites. | 2.4.4 Link Purpose (In Context) (A) | Name the destination: "Lions (Wikipedia)" and "African lion (National Geographic)". |
| S49 | A link to `#` is used for an action. It is announced as a link but goes nowhere. | 4.1.2 Name, Role, Value (A) | Use `<button type="button">`. |
| S49 | "Do something" does not say what will happen. To confirm: this may be placeholder text. | 2.4.4 Link Purpose (In Context) (A) | Name the action, for example "Save draft". |
| S50 | none found | – | – |
| S51 | The `alt` repeats the text beside it, so the link is read as "Red Panda Red Panda". | 1.1.1 Non-text Content (A), technique H2, advisory | Use `alt=""` on the image. |
| S52 | A link to another page is announced as a button. Button users expect the Space key to work, but on a link it does not. | 4.1.2 Name, Role, Value (A) | Remove `role="button"` and keep the styling. If it submits a form, use a real `<button>`. |
| S53 | Floats reverse the steps. The eye sees Cleanse, Exfoliate, Moisturise; a screen reader reads Moisturise, Exfoliate, Cleanse. | 1.3.2 Meaningful Sequence (A) | Write the steps in the right order in an `<ol>` and lay them out with flexbox or grid. |
| S54 | The error message is white on pale pink (`#fff` on `#fae1e1`), a contrast of 1.24:1. The minimum is 4.5:1. | 1.4.3 Contrast (Minimum) (AA) | Use dark text, for example `#0b0c0c`. |
| S54 | Two fields have a pale pink border (`#fae1e1`) with a contrast of 1.24:1 on white. The minimum is 3:1, so the edge of the field is almost invisible. | 1.4.11 Non-text Contrast (AA) | Use a border with at least 3:1, for example `#df3034` (4.56:1 on white). |
| S54 | The fields in error are marked only by border colour. | 1.4.1 Use of Color (A) | Add an error text, with an icon if you like, beside each field. |
| S54 | No text says which fields are wrong or what the errors are. | 3.3.1 Error Identification (A) | List the errors in the alert with links to the fields. Add `aria-invalid="true"` and `aria-describedby`. |
| S54 | Nothing says how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter the claimant's surname". |
| S54 | The date of birth field does not show the expected format. | 3.3.2 Labels or Instructions (A) | Add a format hint and link it with `aria-describedby`. |
| S55 | A table is used for page layout. Screen readers may announce rows and columns that mean nothing, and the columns can't stack on a small screen. | 1.3.1 Info and Relationships (A), advisory | Use CSS grid or flexbox with `<nav>` and `<main>`. As a stopgap, add `role="presentation"` to the table. |
| S56 | The link opens a new tab without warning, and the Back button stops working as expected. | 3.2.5 Change on Request (AAA), advisory | Remove `target="_blank"`, or write "Twitter (opens in new tab)". |
| S57 | The button is empty and has no name. | 4.1.2 Name, Role, Value (A) | Add text for the action. For an icon button, use an `aria-label`. |
| S58 | The link text is only a full stop. It is hard to see, hard to click and says nothing in a screen reader. | 2.4.4 Link Purpose (In Context) (A) | Link the words: `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | The labels are not connected to the checkboxes: they have no `for` and don't wrap the input. The checkboxes have no name, and clicking the text does nothing. | 1.3.1 Info and Relationships (A), 4.1.2 Name, Role, Value (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. Put each checkbox before its label, one per line. |
| S60 | "Date of issue" is a second label for the Day field only. Month and Year are not linked to it, so a screen reader user hears just "Month" and "Year". | 1.3.1 Info and Relationships (A) | Replace the first label with `<fieldset><legend>Date of issue</legend>…</fieldset>` around the three fields. |

## Notes on fragments marked "none found"

These have no barrier, but some are worth tidying:

- **S01:** the inner table is valid and has its own headers. A separate table would still be easier to follow.
- **S36:** remove the empty paragraph and use CSS for spacing.
- **S41:** the stray `</span>` is a code error that browsers ignore.
- **S43:** the empty corner header could be a `<td>`, or say "Name".
- **S44:** the `title` says "BBC homepage", but the image isn't a link. Remove the `title`.
- **S50:** add `dir="rtl"` so that the paragraph aligns correctly and any added punctuation or numbers stay in order.

## What this check does not cover

- I worked from the code only. I calculated the contrast values and measured S15, S24 and S53 in Chrome with default styles.
- I did not see the images or play the audio and video, and I did not test with a screen reader.
- For the S14 video, captions and audio description also need checking on YouTube.
- Page-level points such as page language, page title, heading order and skip links can't be judged from fragments. "None found" therefore does not mean that the page conforms to WCAG.
