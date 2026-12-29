# Accessibility check, S01 to S60

I checked the code against WCAG 2.2. The criterion column shows how firm each finding is:

- **Number and level only**: a WCAG failure in the code as shown.
- **"Risk"**: whether it fails depends on the image, the media, the rest of the page or the assistive technology.
- **"Best practice"**: it causes friction for some users but is not an A or AA failure.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | A data table is nested inside a cell of another table. Screen reader users lose track of which table, row and header they are in. | 1.3.1 Info and Relationships (A), risk | Use one flat table with "Accommodation" and "Travel" as rows under "Holiday", or put the holiday breakdown in a separate captioned table. |
| S02 | `lang="frrr"` is not a valid language code, so the French is read with the wrong pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | The word "Pizza" exists only in CSS generated content. It is lost if styles are off or replaced, and some assistive technology may not read it. | 1.3.1 (A) | Put "Pizza" in the HTML text. |
| S04 | The link text "Click here" says nothing when read out of context, for example in a list of links. The sentence around it does give the purpose. | 2.4.9 Link Purpose, Link Only (AAA); passes 2.4.4 (A) | `Read <a href="rockies.html">more information on the Rocky Mountains</a>.` |
| S05 | ASCII art has no text alternative. A screen reader reads out a string of punctuation. | 1.1.1 Non-text Content (A) | Replace it with real text or an image with `alt`, or wrap the art in an element with `role="img"` and an `aria-label` such as "Your art goes here". |
| S06 | The video has no captions track. | 1.2.2 Captions (A), unless captions are burned in | Add `<track kind="captions" srclang="en" src="…">`. |
| S06 | There is no audio description or other alternative for visual information. | 1.2.3 (A) and 1.2.5 (AA), risk: depends on the content | Provide an audio-described version. A full transcript meets 1.2.3 only. |
| S06 | The video has no name or introduction that says what it is. | 1.1.1 (A) | Add a heading or visible title and an `aria-label` or `aria-labelledby`. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no reliable name. | 1.1.1 (A), 4.1.2 Name, Role, Value (A) | Describe the action: `alt="Submit"`, or more specific, such as `alt="Send application"`. |
| S09 | A link is used to run a script. It is announced as a link but goes nowhere, and does nothing without JavaScript. | 4.1.2 (A), risk | Use `<button type="button">` with a script event handler. |
| S09 | "Press me!" does not say what will happen. | 2.4.4 Link Purpose, In Context (A) | Name the action, for example "Show greeting". |
| S10 | The table has column headers and two levels of row header, but no `scope`. Assistive technology has to guess which header belongs to which cell. | 1.3.1 (A), risk | Add `scope="col"` to the top row and `scope="row"` to the road and junction headers. |
| S11 | The audio has no transcript. | 1.2.1 Audio-only (A), unless there is one elsewhere on the page | Put a transcript next to the player or link to it. |
| S11 | The player has no name or introduction that says what the recording is. | 1.1.1 (A) | Add a visible title and an `aria-label` or `aria-labelledby`. |
| S12 | The link is empty. It can take keyboard focus but is invisible and has no name. | 2.4.4 (A), 4.1.2 (A) | Add link text, such as "Google", or remove the link. |
| S13 | The `alt` "click" does not describe what the button does. | 1.1.1 (A), 2.4.6 Headings and Labels (AA) | Use the action: `alt="Submit"`. |
| S14 | none found | – | – |
| S15 | There are 26 separate links with no list or navigation markup and no way past them. Keyboard users must tab through all of them. | 1.3.1 (A) and 2.4.1 Bypass Blocks (A), risk: depends on the page | Put them in a `<ul>` inside `<nav aria-label="A to Z">`, with a skip link before it. |
| S15 | Single-letter links are very narrow and close together, so they are hard to hit. | 2.5.8 Target Size, Minimum (AA), risk: depends on the page styles | Give each link an area of at least 24 by 24 CSS pixels. |
| S16 | The image button has no `alt`. | 1.1.1 (A), 4.1.2 (A) | Add `alt="Submit"` or a more specific action. |
| S17 | A whole data table is nested inside a `<th>`. All its content becomes the header text for the "£609.98" cell. | 1.3.1 (A) | Keep only "Holiday" in the header, with `scope="row"`. Move the breakdown to rows of the same table or to a separate table. |
| S18 | "Read more" is unclear out of context and will repeat if there are several cards. The heading before it does give some context. | 2.4.9 (AAA); 2.4.4 (A), risk | Use "Read more about polar bears", or make the heading the link. |
| S19 | The empty `alt` hides the image from screen readers. The file name suggests a BBC logo, which carries meaning. | 1.1.1 (A), risk: correct if the image is only decorative | If it is informative, use `alt="BBC"`. If it is decorative, leave it. |
| S20 | " about football" is hidden with `display:none`, so screen readers do not get it either. The link is only "Read more". | 2.4.4 (A) | Show the full text, or hide it with a visually-hidden (clipping) class instead. |
| S21 | Two adjacent links go to the same page with the same name. This means an extra tab stop and "Red Panda" announced twice. | Best practice (technique H2) | Put the image and text in one link, with `alt=""` on the image. |
| S22 | The error message says there are errors, but not which fields are wrong or why. | 3.3.1 Error Identification (A) | List each error in the summary, linked to its field. Add a text message at the field, tied to it with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | There is no suggestion of how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter your date of birth, for example 27 3 1985". |
| S22 | The date of birth field does not state the expected format. | 3.3.2 Labels or Instructions (A) | Add a format hint tied to the field with `aria-describedby`, or use separate day, month and year fields. |
| S22 | Fields about the user have no `autocomplete` purpose. | 1.3.5 Identify Input Purpose (AA), if the form asks about the user | Add `autocomplete="given-name"`, `"family-name"` and `"bday"`. |
| S23 | none found | – | – |
| S24 | Floats make the visual order First, Third, Second, but the code and focus order is First, Second, Third. Focus jumps across the screen and back. | 2.4.3 Focus Order (A) and 1.3.2 Meaningful Sequence (A), risk: a failure if the order matters | Put the links in the code in the order they are shown, and lay them out with flexbox without reordering. |
| S25 | The list is faked with asterisks and `<br>`, so it is not announced as a list and has no item count. | 1.3.1 (A) | Use `<ul>` with `<li>` items. |
| S26 | Only colour shows which mushrooms are safe and which are deadly. Colour-blind and screen reader users cannot tell, and here the risk is death. | 1.4.1 Use of Color (A), 1.3.1 (A) | Use two lists with headings, "Safe to eat" and "Poisonous", or add the word to each item. |
| S27 | The only content of the link is an image with an empty `alt`, so the link has no name. | 1.1.1 (A), 2.4.4 (A), 4.1.2 (A) | Describe the destination: `alt="BBC homepage"`. |
| S28 | " about rugby" is hidden with `visibility:hidden`, so screen readers do not get it. The link is only "Read more". | 2.4.4 (A) | Show the full text, or use a visually-hidden (clipping) class. |
| S29 | The French sentence is not marked as French, so it is read with English pronunciation. | 3.1.2 (AA) | Wrap it in `<span lang="fr">`. |
| S30 | The help text appears only on mouse hover. Keyboard users cannot open it, and touch users may not be able to. | 2.1.1 Keyboard (A) | Show the help as permanent hint text under the label, or use a real `<button>` that opens it. |
| S30 | The help text is `display:none` and not tied to the input, so screen reader users do not get it. The field's name also ends in a stray "?". | 1.3.1 (A) | Move the hint out of the label, give it an `id`, and point to it with `aria-describedby` on the input. |
| S30 | The tooltip cannot be dismissed without moving the pointer, and it vanishes when the pointer moves towards it. This affects people who use magnification. | 1.4.13 Content on Hover or Focus (AA) | Permanent hint text solves this too. Otherwise, let Escape close it and keep it open while it is hovered. |
| S31 | Two fields have the same label, "Name", so users cannot tell them apart. | 2.4.6 (AA), 3.3.2 (A) | Use distinct labels, such as "First name" and "Last name", or group each field under its own `<fieldset>` and `<legend>`. |
| S32 | The image has no `alt`. Screen readers may read out the file name. | 1.1.1 (A) | Add `alt="BBC"` if it is informative, or `alt=""` if it is decorative. |
| S33 | The hint is not tied to the input. Screen reader users who tab to the field miss it. | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S34 | Abbreviations (CARE, AIDS, HIV) are not explained. | 3.1.4 Abbreviations (AAA) | Expand each at first use. |
| S34 | The text is dense, with long legal sentences and no breaks. This is hard for people with cognitive or reading difficulties. | 3.1.5 Reading Level (AAA) | Split it into short paragraphs or a list, one per Title, or add a plain-language summary. |
| S35 | The link looks the same as the text around it: same bold, same black, no underline until hover. | 1.4.1 (A) | Underline the link at all times. |
| S36 | none found | – | – |
| S37 | The table has headers but no data rows. Users hear a table and find nothing in it. | Best practice | Add the data, show a message such as "No results", or leave the table out until there is data. |
| S38 | Two elements share `id="n1"`. Links, labels or ARIA references to it will reach only the first. | Best practice (4.1.1 Parsing was removed in WCAG 2.2; it fails 4.1.1 (A) in WCAG 2.0 and 2.1) | Make each `id` unique. |
| S38 | The navigation areas are plain `<div>`s, so they are not exposed as landmarks. | 1.3.1 (A), risk | Use `<nav aria-label="Global">` and `<nav aria-label="Page">`. |
| S39 | The `alt` says "Twitter", but the file name suggests BBC blocks. The text alternative appears to be wrong. | 1.1.1 (A), risk: confirm against the image | Make the `alt` match the image, for example `alt="BBC"`. |
| S40 | The link opens a video file with no warning of the format or size. | Best practice | Say so in the link: "Watch the interview (video, MOV, 25 MB)", with the real size. |
| S40 | There is no sign of captions or a transcript for the video. | 1.2.2 (A), 1.2.3 (A), risk: check the file | Add captions and link to a transcript next to the video. |
| S41 | none found | – | – |
| S42 | The link goes straight to an image file, which cannot carry a text alternative. | 1.1.1 (A), risk | Link to a page that shows the image with a suitable `alt`, or describe the image next to the link. |
| S42 | "bat" does not say that the link opens a picture. It could be the animal or sports equipment. | 2.4.4 (A), risk | Use text such as "Photo of my favourite bat (the animal)". |
| S43 | none found | – | – |
| S44 | `title="BBC homepage"` conflicts with `alt="BBC"`. The image is not a link, so the title misleads. It appears only on mouse hover and may be read as extra noise. | Best practice | Remove the `title`. If it should be a link, wrap the image in one and use `alt="BBC homepage"`. |
| S45 | The table has both column and row headers, but no `scope`, so the link between cell and header is left to guesswork. | 1.3.1 (A), risk | Add `scope="col"` to the days and `scope="row"` to the times. |
| S46 | A plain paragraph takes keyboard focus although it does nothing. This adds a useless tab stop and suggests it is interactive. | 2.4.3 (A), risk | Remove `tabindex="0"`. |
| S47 | The second and third inputs have no label. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Give each input its own `<label>`: Day, Month, Year. |
| S47 | The question labels only the first input, so the three fields are not grouped. | 1.3.1 (A) | Use a `<fieldset>` with `<legend>Your child's date of birth</legend>`. |
| S48 | Two links with the same text, "Lions", go to different sites. | 2.4.4 (A), risk; 2.4.9 (AAA) | Make each unique, for example "Lions on Wikipedia" and "African lions, National Geographic". |
| S49 | `href="#"` leads nowhere. If a script runs an action, the control is announced as a link instead of a button. | 4.1.2 (A), risk | Use `<button type="button">` for an action, or a real URL for a link. |
| S49 | "Do something" does not state the purpose. | 2.4.4 (A) | Name the action or the destination. |
| S50 | The Arabic text has no `dir="rtl"`. It is aligned to the left, and punctuation or mixed content could appear in the wrong order. | 1.3.2 (A), risk: this sentence alone still reads correctly | Use `<p lang="ar" dir="rtl">`. |
| S51 | The `alt` repeats the text in the same link, so it is read as "Red Panda Red Panda". | Best practice (technique H2) | Use `alt=""` on the image. |
| S52 | A link to another page has `role="button"`. Screen readers announce a button, but the Space key does not work it as it would a button. | 4.1.2 (A), risk | Remove `role="button"` and keep the styling, or use a real `<button>` if it submits a form. |
| S53 | The steps are in reverse order in the code (Moisturise, Exfoliate, Cleanse) and only look right because of the floats. Screen readers read them backwards. | 1.3.2 (A) | Put them in the code as Cleanse, Exfoliate, Moisturise, and lay them out with flexbox or grid. |
| S53 | The steps are plain `<div>`s, so nothing says that they are a sequence of three. | 1.3.1 (A) | Use an `<ol>`. |
| S54 | The error text is white on pale pink (#fff on #fae1e1), a contrast of about 1.2:1. It is practically invisible. | 1.4.3 Contrast, Minimum (AA) | Use dark text. Black on this pink is about 16.9:1. |
| S54 | Only a border colour marks the fields with errors. | 1.4.1 (A) | Add a text error message at each field and `aria-invalid="true"`. |
| S54 | The pale pink border is about 1.2:1 against white, so neither the error mark nor the edge of the field can be seen. | 1.4.11 Non-text Contrast (AA), assuming a white page | Use a border of at least 3:1. |
| S54 | The message does not say which fields are wrong or how to correct them. | 3.3.1 (A), 3.3.3 (AA) | List the errors with links to the fields, and tie each message to its field with `aria-describedby`. |
| S54 | The date of birth field does not state the expected format. | 3.3.2 (A) | Add a format hint tied to the field, or use separate day, month and year fields. |
| S55 | A table is used for page layout, so screen readers may announce rows and columns that mean nothing. The reading order is still correct. | Best practice | Use CSS for the layout. As a stopgap, add `role="presentation"` to the table. |
| S55 | The site navigation is not marked as navigation. | 1.3.1 (A), risk | Put the list inside `<nav>`. |
| S56 | The link opens a new window or tab without warning. This can disorient people, and the Back button does not work there. | 3.2.5 Change on Request (AAA) | Remove `target="_blank"`, or add "(opens in new tab)" to the link text. |
| S57 | The button is empty and has no name. | 4.1.2 (A) | Add visible text, or an `aria-label` if it shows only an icon. |
| S58 | Only the full stop is linked. The link has no meaningful name and is hard to see. | 2.4.4 (A), 4.1.2 (A) | `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S58 | The click area is a single dot. | Best practice (2.5.8 (AA) exempts links in a sentence) | The same fix makes the target larger. |
| S59 | The labels are not connected to the checkboxes: there is no `for` attribute and the input is not inside the label. The checkboxes have no name, and clicking the text does nothing. | 1.3.1 (A), 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. |
| S60 | "Date of issue" is a label for the day field only, which then has two labels. Month and Year are not connected to the question. | 1.3.1 (A) | Use `<fieldset><legend>Date of issue</legend>…</fieldset>` and keep one label per input. |

## Fix these first

1. **S26**: safety information shown by colour alone.
2. **Controls or fields with no usable name**: S08, S12, S16, S27, S47, S57, S58, S59.
3. **Errors people cannot see or understand**: S54, S22.
4. **Help that keyboard and screen reader users cannot reach**: S30.
5. **Steps read in reverse order**: S53.

## Notes on some "none found" rows

- **S07**: a list would be tidier if these links are a menu.
- **S14**: the frame has a title. Check the video itself for captions.
- **S36**: remove the empty paragraph and use CSS for spacing.
- **S41**: there is a stray `</span>`. Browsers ignore it, but the code should be corrected.
- **S43**: the empty top-left `<th>` would be better as a `<td>`.

## What I could not check

- **Images and media:** I did not see or play them. Please confirm S19, S32 and S39 against the picture, and S06, S11, S14 and S40 against the recording.
- **Whole-page points:** page language, heading order, skip links and focus styles cannot be judged from fragments.
- **Colour:** contrast is calculated from the colours in the code, assuming a white page where no background is set. The grey hint in S33 and the white tooltip text in S30 (both about 4.56:1), and the button in S52 (about 4.9:1), pass the 4.5:1 minimum.
