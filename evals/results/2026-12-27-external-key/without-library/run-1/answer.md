I checked all 60 fragments against WCAG 2.2, from the code only. I calculated contrast ratios assuming a white page background where none is set.

- **Clear failures** have just a criterion number and level.
- **"Check"** means it depends on an image, a recording or surrounding page content I can't see.
- **"Best practice"** means it makes the page harder to use but does not clearly fail an A or AA criterion.

**Fix first:**
- **S14:** possible seizure risk.
- **S26:** colour alone separates edible from deadly mushrooms.
- **S08, S12, S16, S27, S57:** controls or links with no name.
- **S47, S59:** form fields with no label.
- **S22, S54:** errors that don't say what is wrong. In S54 the message is also almost invisible.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | A data table is nested inside a cell of another table. Screen reader users lose track of which table and headers apply. | 1.3.1 Info and Relationships (A) | Use one flat table with the holiday items as rows, or two separate captioned tables. |
| S02 | `lang="frrr"` is not a valid language code, so the French may be read with English pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | "Pizza" exists only in CSS generated content. It is lost if styles are off or replaced, and may not be read out. | 1.3.1 Info and Relationships (A) | Put "Pizza" in the HTML text. |
| S04 | The link text "Click here" says nothing when read out of context, for example in a list of links. The rest of the sentence does supply the purpose. | 2.4.9 Link Purpose (Link Only) (AAA); 2.4.4 (A) is arguably met through the sentence | `Read <a href="rockies.html">more information on the Rocky Mountains</a>.` |
| S05 | ASCII art has no text alternative. Screen readers read out a string of punctuation. | 1.1.1 Non-text Content (A) | Replace it with real text, or wrap the art in an element with `role="img"` and an `aria-label` giving its meaning. |
| S06 | The video has no captions track. | 1.2.2 Captions (Prerecorded) (A). Check: captions may be burned in | Add `<track kind="captions" srclang="en" src="…">`. |
| S06 | No audio description or text alternative is provided for the visual content. | 1.2.3 (A) and 1.2.5 Audio Description (AA). Check: not needed if the soundtrack already conveys everything | Add an audio-described version, and a full transcript. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no accessible name. | 1.1.1 Non-text Content (A); 4.1.2 Name, Role, Value (A) | Describe the action: `alt="Submit"`, or something more specific such as "Send application". |
| S09 | A link is used to run a script. It is announced as a link but goes nowhere, and does nothing without JavaScript. | 4.1.2 Name, Role, Value (A) | Use `<button type="button">` with a script event handler. |
| S09 | "Press me!" does not say what will happen. | 2.4.4 Link Purpose (In Context) (A) | Name the action, for example "Show greeting". |
| S10 | There are two levels of row header (Road and Junction) with no `scope`. The second header column may not be linked to the data reliably. | 1.3.1 Info and Relationships (A) | Add `scope="col"` to the top row and `scope="row"` to the road and junction headers. |
| S11 | The audio has no transcript or link to one. | 1.2.1 Audio-only and Video-only (Prerecorded) (A). Check: a transcript may be elsewhere on the page; if so, link it here | Add a transcript next to the player. |
| S11 | Nothing says what the recording is. | Best practice | Add a visible heading or title, and an `aria-label` on the player. |
| S12 | The link is empty. Keyboard users can reach it but it has no name and nothing visible. | 2.4.4 Link Purpose (A); 4.1.2 Name, Role, Value (A) | Add link text, such as "Google", or remove the link. |
| S13 | `alt="click"` does not describe what the image button does. | 1.1.1 Non-text Content (A) | Use the action, for example `alt="Submit"`. |
| S14 | The title suggests the withdrawn Pokémon scene known for causing seizures through rapid flashing. | 2.3.1 Three Flashes or Below Threshold (A). Check: test the video | Do not embed it unless a flash analysis tool passes it. Use a safe edit or a text description. A warning alone does not meet the criterion. |
| S14 | Captions cannot be confirmed from the code. | 1.2.2 Captions (Prerecorded) (A). Check | Make sure accurate captions are available, not only automatic ones. |
| S15 | Links are single letters with only a space between them. Narrow ones such as "i", "j" and "l" are likely to be smaller than 24 by 24 CSS pixels and too close together. | 2.5.8 Target Size (Minimum) (AA). Check at the final styles | Give each link at least 24 by 24 px, through padding or spacing. |
| S15 | The purpose of links named "a", "b", "c" is unclear, and 26 separate links are not grouped as a list. | 2.4.4 Link Purpose (A) and 1.3.1 (A). Check: a nearby heading may explain them | Use a `<ul>` inside `<nav aria-label="A to Z index">`. Consider names such as "Topics starting with A". Let keyboard users skip the block. |
| S16 | The image button has no `alt`, so it has no reliable name. Some screen readers read the file name. | 1.1.1 Non-text Content (A); 4.1.2 Name, Role, Value (A) | Add `alt="Submit"` or a more specific action. |
| S17 | A whole table is nested inside a header cell. All its content becomes the header for "£609.98". | 1.3.1 Info and Relationships (A) | Keep only "Holiday" in the `<th scope="row">`. Move the breakdown to rows or a separate table. |
| S18 | "Read more" is unclear out of context. The heading above does give context. | 2.4.9 Link Purpose (Link Only) (AAA); 2.4.4 (A) is arguably met through the heading | Use "Read more about polar bears". |
| S19 | The empty `alt` hides the image from screen readers. The file name suggests a BBC logo, which carries meaning. | 1.1.1 Non-text Content (A). Check: correct as it is if the image is only decorative | If it is informative, use `alt="BBC"`. |
| S20 | "about football" is hidden with `display:none`, so screen readers also hear only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or use a visually-hidden class that stays available to screen readers. |
| S21 | Two adjacent links go to the same page with the same name. This gives a repeated announcement and an extra tab stop. | Best practice (technique H2, linked to 1.1.1) | Put the image and text in one link, with `alt=""` on the image. |
| S22 | The message says there are errors but not which fields are wrong or why. | 3.3.1 Error Identification (A) | List each error, linked to its field. Add a text message at the field, joined with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | There is no advice on how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter your date of birth, like 31 3 1980". |
| S22 | Date of birth gives no expected format. | 3.3.2 Labels or Instructions (A) | Add a format hint linked to the field, or use separate day, month and year fields. |
| S22 | Fields about the user have no `autocomplete` values. | 1.3.5 Identify Input Purpose (AA), if the form is about the user | Add `given-name` (or `name`), `family-name` and `bday`. |
| S23 | none found | – | – |
| S24 | Floats change the visual order to First, Third, Second, but the code and tab order is First, Second, Third. Focus jumps across the row. | 2.4.3 Focus Order (A); 1.3.2 Meaningful Sequence (A) if the order matters | Put the links in the code in the order they are seen. |
| S25 | The list is made with asterisks and `<br>`, so it is not announced as a list. | 1.3.1 Info and Relationships (A) | Use `<ul>` and `<li>`. |
| S26 | Only text colour shows which mushrooms are edible and which are deadly. The red and green are also nearly equal in lightness (1.12:1 against each other). | 1.4.1 Use of Color (A); 1.3.1 Info and Relationships (A) | Use two lists under the headings "Safe to eat" and "Poisonous", or add the words to each item. |
| S27 | The link contains only an image with an empty `alt`, so the link has no name. | 1.1.1 (A); 2.4.4 (A); 4.1.2 (A) | Use the destination: `alt="BBC homepage"`. |
| S28 | "about rugby" is hidden with `visibility:hidden`, so screen readers also hear only "Read more". It also leaves a blank gap in the link. | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or use a visually-hidden class. |
| S29 | The French phrase has no language markup. | 3.1.2 Language of Parts (AA) | Wrap it in `<span lang="fr">`. |
| S30 | The help text appears only on mouse hover. The "?" cannot take keyboard focus, and the text is not exposed to screen readers. | 2.1.1 Keyboard (A); 1.3.1 (A) | Best: show the help as permanent hint text, linked with `aria-describedby`. Otherwise use a real `<button>` that opens it. |
| S30 | The pop-up cannot be dismissed without moving the pointer, and closes when the pointer moves onto it. | 1.4.13 Content on Hover or Focus (AA) | Permanent hint text removes the problem. Otherwise support Esc, and keep it open while the pointer is over it. |
| S31 | Two different fields have the same label, "Name". Users cannot tell them apart. | 2.4.6 Headings and Labels (AA); 3.3.2 Labels or Instructions (A) | Use distinct labels, such as "First name" and "Last name", or group them under legends such as "Applicant" and "Partner". |
| S32 | The image has no `alt`. Screen readers may read out the file name. | 1.1.1 Non-text Content (A) | Add `alt="BBC"` if it is the logo, or `alt=""` if it is decorative. |
| S33 | The hint is not linked to the field, so people who tab to the field may miss it. The grey text passes contrast at 4.56:1. | 1.3.1 Info and Relationships (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S34 | The text is dense, with long sentences and legal language. | 3.1.5 Reading Level (AAA) | Rewrite in plain English, with short sentences, or add a summary. |
| S34 | AIDS, HIV and CARE are not expanded. | 3.1.4 Abbreviations (AAA) | Expand each at first use. |
| S34 | Several topics run together in one block without paragraph markup. | Best practice | Use `<p>`, subheadings, and a list for the two Titles. |
| S35 | The link has the same colour and weight as the text around it, with an underline only on mouse hover. Nothing shows that it is a link. | 1.4.1 Use of Color (A), closest match: there is no visual cue at all | Underline the link at all times. Keep a clear focus style. |
| S36 | none found | – | – (An empty paragraph is harmless to most users, but remove it and use CSS for spacing.) |
| S37 | The table has headers but no data. Screen readers announce a table with nothing in it. | Best practice (related to 1.3.1) | Add the data, or replace the table with a message such as "No results". |
| S38 | Two elements share the id `n1`. Labels, skip links and scripts that point to it reach only the first. | 4.1.1 Parsing (A) in WCAG 2.0 and 2.1 only; removed in 2.2. In 2.2 it fails only if it breaks a name or relationship (1.3.1 or 4.1.2) | Make each id unique. |
| S38 | The navigation areas are plain `<div>` elements, so they are not available as landmarks. | 1.3.1 Info and Relationships (A). Check against the real content | Use `<nav aria-label="Global">` and `<nav aria-label="This page">`. |
| S39 | `alt="Twitter"` does not match the file name, which suggests a BBC logo. | 1.1.1 Non-text Content (A). Check the image | Use an `alt` that matches the image, probably `alt="BBC"`. |
| S40 | The link opens a `.mov` file without saying so. Users may get an unexpected download or a format they cannot play. | Best practice | Give the type, length and size: "Watch the interview (video, MOV, 5 minutes, 40 MB)". Preferably embed an accessible player. |
| S40 | No captions, transcript or audio description are mentioned. | 1.2.2 (A), 1.2.3 (A) and 1.2.5 (AA). Check the video | Provide captions and a transcript, and audio description if needed. |
| S41 | There is a stray `</span>` with no opening tag. Browsers ignore it, so there is no direct effect on users. | 4.1.1 Parsing (A) in WCAG 2.0 and 2.1 only; removed in 2.2 | Delete the stray tag and validate the HTML. |
| S42 | The link "bat" opens an image file, not a page about bats. The text does not say so. | 2.4.4 Link Purpose (In Context) (A) | Use "Photo of my favourite bat (JPG)". |
| S42 | An image file opened directly has no text alternative. | 1.1.1 Non-text Content (A) | Show the image on a page with a suitable `alt`. |
| S43 | none found | – | – |
| S44 | The `title` "BBC homepage" differs from the `alt` "BBC". It suggests a link that is not there, may be read as extra noise, and shows only on mouse hover. | Best practice (the `alt` itself meets 1.1.1 if this is the BBC logo) | Remove the `title`. If the image should be a link, add the link and use `alt="BBC homepage"`. |
| S45 | The table has both column and row headers but no `scope`. With an empty `<td>` in the corner, the times may not be recognised as row headers. | 1.3.1 Info and Relationships (A) | Add `scope="col"` to the days and `scope="row"` to the times. |
| S46 | A plain paragraph has `tabindex="0"`. Keyboard users stop on something they cannot operate. | 2.4.3 Focus Order (A), arguable for one extra stop | Remove the `tabindex`. |
| S47 | The second and third inputs have no label. | 1.3.1 (A); 3.3.2 (A); 4.1.2 (A) | Label them "Day", "Month" and "Year". |
| S47 | The question is attached only to the first input, so the three fields are not grouped and the first is not identified as the day. | 1.3.1 (A); 2.4.6 (AA) | Use `<fieldset>` with `<legend>Your child's date of birth</legend>`. |
| S48 | Two links with the same text, "Lions", go to different pages. | 2.4.9 Link Purpose (Link Only) (AAA); 2.4.4 (A) is doubtful, as the sentences do not name the destinations | Use distinct text, such as "Lions on Wikipedia" and "African lions at National Geographic". |
| S49 | `href="#"` is used for an action. It is announced as a link but goes to no destination, and may jump to the top of the page. | 4.1.2 Name, Role, Value (A) | Use `<button type="button">` for an action, or a real URL for a link. |
| S49 | "Do something" does not describe the purpose. | 2.4.4 Link Purpose (In Context) (A) | Name the action. |
| S50 | The Arabic has the right `lang` but no text direction. Alignment, punctuation and mixed text may display wrongly. | Best practice here (related to 1.3.2 Meaningful Sequence, A), as this short text should still read in the right order | Add `dir="rtl"`. |
| S51 | The image `alt` repeats the link text, so the link is announced as "Red Panda Red Panda". | Best practice (technique H2, linked to 1.1.1) | Use `alt=""` on the image. |
| S52 | A link to another page has `role="button"`. Users expect the Space key to work, but it only scrolls the page. Contrast passes at 4.93:1. | Best practice (related to 4.1.2 and 2.1.1; Enter does work) | Remove the `role`, as it goes to a page. If you keep it, add Space key support. |
| S53 | Right floats show Cleanse, Exfoliate, Moisturise, but the code order is the reverse. Screen reader users get the steps backwards. | 1.3.2 Meaningful Sequence (A) | Put the steps in the correct order in the code, and lay them out with flexbox or grid. |
| S53 | The three steps are plain `<div>` elements, not a numbered sequence. | 1.3.1 Info and Relationships (A) | Use `<ol>` and `<li>`. |
| S54 | The error message is white on pale pink, at 1.24:1. The minimum is 4.5:1. | 1.4.3 Contrast (Minimum) (AA) | Use dark text. Black on this pink is 16.92:1. |
| S54 | Two inputs have a pale pink border, at 1.24:1 on white. The minimum is 3:1, so the edges of the fields are almost invisible. | 1.4.11 Non-text Contrast (AA) | Use a border of at least 3:1, such as `#6f777b`. |
| S54 | Only the border colour appears to mark the fields with errors. | 1.4.1 Use of Color (A) | Add a text error message and an icon at each field. |
| S54 | The message does not say which fields are wrong or how to correct them. | 3.3.1 Error Identification (A); 3.3.3 Error Suggestion (AA) | List the errors with links to the fields. Add linked messages and `aria-invalid="true"`. |
| S54 | Date of birth gives no expected format. | 3.3.2 Labels or Instructions (A) | Add a linked format hint, or separate day, month and year fields. |
| S55 | A table is used for page layout, so screen readers may announce rows and columns that mean nothing. It also reflows badly on small screens. | Best practice (related to 1.3.1; the reading order is correct) | Use CSS grid or flexbox. As a stopgap, add `role="presentation"`. |
| S55 | The site navigation is not marked as navigation. | 1.3.1 Info and Relationships (A), arguable | Wrap the list in `<nav>` and the content in `<main>`. |
| S56 | The link opens a new tab without warning. The Back button then does not work as expected. | 3.2.5 Change on Request (AAA) | Remove `target="_blank"`, or add "(opens in new tab)" to the link text. |
| S57 | The button is empty and has no name. | 4.1.2 Name, Role, Value (A) | Add visible text for the action. For an icon button, add an `aria-label`. |
| S58 | The link text is only a full stop. It is almost impossible to see or click, and has no meaningful name. | 2.4.4 Link Purpose (In Context) (A) | `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | The labels have no `for` attribute and do not wrap the inputs, so all three checkboxes have no name. Clicking the text does nothing. | 1.3.1 (A); 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. |
| S60 | "Date of issue" is a second label for the Day field only. Month and Year are not linked to the question. | 1.3.1 Info and Relationships (A) | Replace that label with `<fieldset><legend>Date of issue</legend>`, and keep the Day, Month and Year labels. |

**To settle the "Check" rows,** can you send me:
1. The images for S19, S32, S39 and S44?
2. The recordings, or their caption and transcript status, for S06, S11, S14 and S40?
3. The WCAG version and level you are working to? If it is 2.2 AA, you can treat the AAA and 4.1.1 rows as optional.
