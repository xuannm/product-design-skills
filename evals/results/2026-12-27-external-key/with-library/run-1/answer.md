I checked S01 to S60 against WCAG 2.2, level A and AA, by reading the code. Nothing was run in a browser or with a screen reader.

A row with no prefix is a WCAG failure. The other rows start with one of two words:
- **To confirm:** it fails only if something I cannot see (image, video, surrounding page, default styling) is as I describe.
- **Advisory:** it makes the page harder to use but is not a level A or AA failure.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | Advisory: a full data table sits inside a cell of another table. Screen reader users can lose track of which "Item" and "Cost" headers apply. | Related: 1.3.1 (A) | Use one flat table with Accommodation and Travel as rows and Holiday as a subtotal, or two separate captioned tables. |
| S02 | `lang="frrr"` is not a valid language code, so the French is read with English pronunciation. | 3.1.2 (AA) | `lang="fr"` |
| S03 | "Pizza" exists only in CSS `content`. It is lost when styles are off or replaced, and some assistive technology may miss it. | 1.3.1 (A) | Put the word in the HTML: `<p>My favourite food is pizza</p>`. |
| S04 | Advisory: "Click here" means nothing in a list of links. The rest of the sentence gives the purpose, so level A is met. | 2.4.9 (AAA); 2.4.4 (A) met through context | `Find out more about <a href="rockies.html">the Rocky Mountains</a>.` |
| S05 | ASCII art has no text alternative. A screen reader reads out a string of punctuation. | 1.1.1 (A) | Wrap the art in an element with `role="img"` and an `aria-label` saying what it shows, or use an image with `alt`. If decorative, use `aria-hidden="true"`. Keep any real words as normal text. |
| S06 | To confirm: no captions track. This fails if the video has speech and the captions are not burned into the picture. | 1.2.2 (A) | Add `<track kind="captions" srclang="en" src="…" label="English">`. |
| S06 | To confirm: no audio description or text alternative for what is only shown visually. | 1.2.3 (A), 1.2.5 (AA) | Provide an audio-described version. A full transcript alone meets 1.2.3 but not 1.2.5. |
| S06 | The video has no name or description, so users cannot tell what it is before playing it. | 1.1.1 (A) | Add a heading or visible title and link it with `aria-labelledby`, or use `aria-label`. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no name. | 1.1.1 (A), 4.1.2 (A) | `alt="Submit"`, or a more exact action such as "Send application". |
| S09 | A link runs a script instead of going somewhere. It is announced as a link but behaves as a button. | 4.1.2 (A) | `<button type="button">` with a script event handler. |
| S09 | "Press me!" does not say what will happen. | 2.4.4 (A) | Name the action, for example "Show greeting". |
| S10 | Each row has two header cells (road and junction), but no `scope`. Which cells they label is left to guesswork, and some screen readers get it wrong. | 1.3.1 (A) | Add `scope="col"` to the top row and `scope="row"` to the road and junction cells. |
| S11 | To confirm: no transcript is offered next to the audio. This fails if there is none elsewhere on the page. | 1.2.1 (A) | Add a transcript, or a link to one, next to the player. |
| S11 | The audio player has no name or description. | 1.1.1 (A) | Add a visible title and link it with `aria-labelledby`, or use `aria-label`. |
| S12 | The link is empty. It takes keyboard focus but has no name and nothing to see. | 2.4.4 (A), 4.1.2 (A) | Add link text, for example "Google", or remove the link. |
| S13 | `alt="click"` does not say what the button does. | 1.1.1 (A) | `alt="Submit"`, matching any words shown in the image (2.5.3). |
| S14 | To confirm: the title suggests the Pokémon episode that was withdrawn after its flashing scenes caused seizures. I have not seen the video. | 2.3.1 (A) | Test it with a flash analysis tool. If it fails, remove it or use an edited version. A warning alone is not enough. |
| S14 | To confirm: whether the embedded video has accurate captions. | 1.2.2 (A) | Check on YouTube and add corrected captions if needed. |
| S15 | Single letters do not say what the links lead to, unless nearby text explains them. | 2.4.4 (A) | Add a heading such as "Browse by letter", put the links in a labelled `<nav>`, and give fuller names, for example `aria-label="A – animals"`. |
| S15 | To confirm: at default text size the letters are narrower than 24 px and stand only a space apart. | 2.5.8 (AA) | Make each link at least 24 × 24 CSS px, using padding or spacing. |
| S15 | Advisory: 26 loose links are not marked up as a list and take 26 tab stops to pass. | Related: 1.3.1 (A), 2.4.1 (A) | Use `<ul>` and offer a way to skip the index. |
| S16 | The image button has no `alt`, so it has no reliable name. | 1.1.1 (A), 4.1.2 (A) | `alt="Submit"`, or the exact action. |
| S17 | A whole table sits inside a header cell. The header for "£609.98" becomes the full text of the inner table. | 1.3.1 (A) | Keep only "Holiday" in the `<th scope="row">`. Move the breakdown into rows or a separate table. |
| S17 | "Holiday" is marked as a row header, but "Lunch", which has the same role, is a plain cell. | 1.3.1 (A) | Mark both as `<th scope="row">`. |
| S18 | Advisory: "Read more" is unclear out of context. The heading above it gives the purpose. | 2.4.9 (AAA); 2.4.4 (A) met through context | "Read more about polar bears" |
| S19 | To confirm: `alt=""` is right only if the image is decorative. The file name suggests the BBC logo. | 1.1.1 (A) | If it conveys anything, `alt="BBC"`. If decorative, leave it as it is. |
| S20 | "about football" has `display:none`, which hides it from screen readers too. The link is just "Read more". | 2.4.4 (A) | Show the full text, or use a visually-hidden class that keeps it available to screen readers. |
| S21 | Advisory: two links in a row go to the same page with the same name. This adds an extra tab stop and is announced twice. | Related: 2.4.4 (A), 1.1.1 (A) | Put image and text in one link, with `alt=""` on the image. |
| S22 | The error message does not say which fields are wrong or what is wrong with them. | 3.3.1 (A) | List each error in the summary with a link to its field. Add a text message at the field, linked with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | There is no suggestion of how to correct the errors. | 3.3.3 (AA) | Say how to fix it, for example "Enter your date of birth, like 31 3 1980". |
| S22 | To confirm: if a certain date format is required, the user is not told. | 3.3.2 (A) | Add a format hint linked with `aria-describedby`, or use day, month and year fields. |
| S22 | To confirm: if the form asks about the user, the fields do not declare their purpose. | 1.3.5 (AA) | `autocomplete="given-name"`, `"family-name"` and `"bday"` |
| S23 | none found | – | – |
| S24 | The second link floats right, so the visual order is First, Third, Second, but reading and focus order is First, Second, Third. This fails where the order matters. | 1.3.2 (A), 2.4.3 (A) | Put the links in the HTML in the order they appear, and lay them out with flexbox without reordering. |
| S25 | A list is faked with asterisks and line breaks, so it is not announced as a list. | 1.3.1 (A) | `<ul><li>apple</li>…</ul>` |
| S26 | Only colour separates edible from deadly mushrooms. Colour-blind and screen reader users cannot tell them apart. The two colours differ by only 1.12:1. **Safety risk: fix first.** | 1.4.1 (A), 1.3.1 (A) | Use two lists with headings, "Safe to eat" and "Poisonous", or put the word beside each name. |
| S26 | The instructions refer to "green" and "red" mushrooms only. | 1.4.1 (A) | Refer to the headings or labels instead. |
| S27 | The link contains only an image with an empty `alt`, so it has no name. | 1.1.1 (A), 2.4.4 (A), 4.1.2 (A) | `alt="BBC homepage"` |
| S28 | "about rugby" has `visibility:hidden`, which hides it from screen readers too. The link is just "Read more". | 2.4.4 (A) | Show the full text, or use a visually-hidden class. |
| S29 | The French phrase is not marked as French. | 3.1.2 (AA) | `<span lang="fr">"Allons, Madame plaisante!"</span>` |
| S30 | The help text appears only on mouse hover. The "?" cannot be focused, so keyboard users never get the help. | 2.1.1 (A) | Show the help as permanent hint text under the label, linked with `aria-describedby`. Or use a `<button>` that opens it. |
| S30 | The help text is `display:none` and not linked to the field, so screen reader users do not get it. The label is read as "Your driving licence number ?". | 1.3.1 (A) | As above, and take the "?" out of the label. |
| S30 | The tooltip cannot be closed without moving the pointer, and it disappears when the pointer moves towards it. | 1.4.13 (AA) | Permanent hint text removes the problem. Otherwise let Escape close it and keep it open while hovered. |
| S31 | Two fields have the same label, "Name", so users cannot tell what goes in each. | 2.4.6 (AA), 3.3.2 (A) | Use distinct labels, for example "First name" and "Last name". Add `autocomplete` if they are about the user (1.3.5). |
| S32 | The image has no `alt`. Screen readers may read out the file name. | 1.1.1 (A) | `alt="BBC"` if it is the logo, or `alt=""` if decorative. |
| S33 | The hint sits outside the label and is not linked to the field. Screen reader users moving between fields miss it. | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S34 | Advisory: dense legal text with long sentences and unexplained terms and abbreviations (CARE Act, HIV, AIDS, "formula grants"). | 3.1.3, 3.1.4, 3.1.5 (all AAA) | Write a plain-language version or summary, use short sentences, and expand abbreviations at first use. |
| S34 | Advisory: Title I, Title II and the 10 percent rule run together in one unmarked block. | Related: 1.3.1 (A) | Split into `<p>` elements or a list, with headings. |
| S35 | The link looks the same as the bold text around it: same colour and weight, no underline until hover. | 1.4.1 (A) | Underline the link at all times. |
| S36 | none found | – | – |
| S37 | Advisory: the table has headers but no data. Screen readers announce a table with nothing in it. | Related: 1.3.1 (A) | Do not output the table until there is data. Show a message such as "No results". |
| S38 | none found | – | – |
| S39 | To confirm: the `alt` says "Twitter", but the file name says it is the BBC logo. | 1.1.1 (A) | Make the `alt` match the image, probably `alt="BBC"`. |
| S40 | To confirm: the link goes straight to a video file, with no sign of captions, a transcript or audio description. | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Link to a page with a captioned player and transcript, and provide audio description where needed. |
| S40 | Advisory: the user is not told that the link opens or downloads a .mov file. | Related: 2.4.4 (A) | "Watch the interview (video, MOV, 24 MB)", with the real size |
| S41 | none found | – | – |
| S42 | Advisory: "bat" opens a picture, not a page, and nothing says so. | Related: 2.4.4 (A) | `<a href="images/bat.jpg">Photo of my favourite bat (JPG)</a>`, or show the image on the page with `alt`. |
| S43 | none found | – | – |
| S44 | none found | – | – |
| S45 | none found | – | – |
| S46 | Advisory: a plain paragraph takes keyboard focus although it does nothing. It adds a pointless tab stop. | Related: 2.4.3 (A) | Remove `tabindex="0"`. |
| S47 | The second and third fields have no label. Only the first is linked to "Your child's date of birth". | 1.3.1 (A), 4.1.2 (A) | Use `<fieldset>` with `<legend>Your child's date of birth</legend>`, and a `<label>` for each field. |
| S47 | Nothing visible says which field is day, month or year. | 3.3.2 (A) | Show the labels "Day", "Month" and "Year", with an example. |
| S48 | Two links are both called "Lions" but go to different sites, and the sentences do not explain the difference. | 2.4.4 (A) | "Lions on Wikipedia" and "African lions on National Geographic" |
| S49 | To confirm: `href="#"` with "Do something" suggests an action, not a destination. It is announced as a link but works as a button. | 4.1.2 (A) | `<button type="button">` for an action, or a real address for a link. |
| S49 | "Do something" does not say what happens. | 2.4.4 (A) | Name the action, for example "Save draft". |
| S50 | none found | – | – |
| S51 | Advisory: the `alt` repeats the link text, so the link is read as "Red Panda Red Panda". | Related: 1.1.1 (A) | `alt=""` on the image; the text already names the link. |
| S52 | Advisory: a link that opens a page is announced as a button. Users expect Space to work, but only Enter does. | Related: 4.1.2 (A), 2.1.1 (A) | Remove `role="button"` and keep the look, or use a real `<button>` in a form. |
| S53 | The steps float right, so they are seen as Cleanse, Exfoliate, Moisturise but read as Moisturise, Exfoliate, Cleanse. The routine is announced backwards. | 1.3.2 (A) | Put the steps in the right order in the HTML and use flexbox or grid. |
| S53 | Advisory: the three steps are plain `<div>` elements, not a numbered list. | Related: 1.3.1 (A) | `<ol>` with three `<li>` |
| S54 | The error message is white on pale pink (#ffffff on #fae1e1), 1.24:1. It is almost invisible. | 1.4.3 (AA) | Use dark text, for example #000000 on the same pink. At least 4.5:1 is needed. |
| S54 | The name and date fields have a pale pink border, 1.24:1 against white (assuming a white page). The edge of the field is hard to see. | 1.4.11 (AA) | Use a border of at least 3:1, for example #6f777b (4.56:1 on white). |
| S54 | The error message does not say which fields are wrong or what is wrong with them. If the pale border is meant to mark them, it is colour alone and barely visible. | 3.3.1 (A), 1.4.1 (A) | List the errors with links to the fields. Add a text message at each field with `aria-describedby` and `aria-invalid="true"`. |
| S54 | There is no suggestion of how to correct the errors. | 3.3.3 (AA) | Say how to fix each one, with an example. |
| S54 | To confirm: if a certain date format is required, the user is not told. | 3.3.2 (A) | Add a linked format hint, or use day, month and year fields. |
| S54 | To confirm: if the claimant is the user, the fields do not declare their purpose. | 1.3.5 (AA) | `autocomplete="given-name"`, `"family-name"` and `"bday"` |
| S55 | Advisory: a table is used for page layout. Some screen readers announce rows and columns that mean nothing, and the columns do not stack on small screens. | Related: 1.3.1 (A), 1.4.10 (AA) | Use `<nav>` and `<main>` with CSS layout. As a stopgap, add `role="presentation"` to the table. |
| S56 | Advisory: the link opens a new tab without warning. The Back button then does not work as expected. | 3.2.5 (AAA) | Remove `target="_blank"`, or write "Twitter (opens in new tab)". |
| S57 | The button is empty: no name for screen readers or voice control, and nothing to see. | 4.1.2 (A) | Add text that names the action, or remove the button. |
| S58 | Only the full stop is a link. Its name is ".", which says nothing, and it is very hard to see or hit. | 2.4.4 (A) | `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | The labels are not linked to the checkboxes: no `for`, and the inputs are not inside them. The checkboxes have no name, and clicking the text does nothing. | 1.3.1 (A), 4.1.2 (A) | `<label for="n2">`, `<label for="n3">` and `<label for="n1">`, in that order |
| S60 | "Date of issue" is a second label for the Day field, not a group label. Month and Year are announced without saying which date they belong to. | 1.3.1 (A) | Use `<fieldset>` with `<legend>Date of issue</legend>`, and keep one label per field. |

**Fix first:** S26 (deadly mushrooms marked only by colour), S14 (possible seizure risk), then controls and fields with no name: S08, S12, S16, S27, S47, S57 and S59.

**Code to tidy in the "none found" fragments**
- **S38:** the `id` "n1" is used twice. This failed 4.1.1 in WCAG 2.0 and 2.1, but WCAG 2.2 removed that criterion. It becomes a real barrier if a label, ARIA attribute or skip link points to it. If these are real navigation blocks, use `<nav>` with distinct labels.
- **S41:** remove the stray `</span>`. Browsers ignore it.
- **S36:** remove the empty paragraph and use CSS for spacing.
- **S43:** change the empty corner `<th>` to `<td>`.
- **S44:** remove the `title`. It says "homepage", but the image is not a link.
- **S50:** add `dir="rtl"`. This text displays in the right order without it, but mixed text or punctuation may not.

**Still to test:** the page language and titles, heading levels, focus visibility, zoom and reflow, and the images and media themselves. This check does not show that any page conforms to WCAG.
