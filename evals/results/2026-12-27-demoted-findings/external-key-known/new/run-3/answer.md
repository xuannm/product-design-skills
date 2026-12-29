# Accessibility check of 60 page fragments

I checked the code against WCAG 2.2, levels A and AA, and found **82 barriers in 58 fragments**: 10 critical, 33 major, 7 minor, 28 best practice and 4 to verify. S23 and S45 have none.

**Fix these first**
- **S26:** only colour tells deadly mushrooms from edible ones.
- **S14:** check the video for flashing before anyone else sees it.
- **S54:** the error message is white on pale pink and practically invisible.
- **S30:** the help text cannot be opened with a keyboard.
- **S08, S12, S16, S27, S47, S57, S59:** buttons, links or fields have no usable name.

**How to read the levels**
- **Critical** blocks a task or puts someone at risk, **Major** makes it hard, and **Minor** is a lesser barrier. All three fail the criterion shown.
- **Best practice** is a real problem that does not fail level A or AA.
- **To verify** depends on an image or video I was not given.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | **Minor.** A second data table is nested in the "Holiday" cell. Screen readers announce a table within a table, both with "Item" and "Cost" headers, so it is hard to tell which level a price belongs to. The row names (Lunch, Holiday) are not headers either. | 1.3.1 (A) | Use one flat table: Holiday – accommodation, Holiday – travel, Holiday – total. Mark row names as `<th scope="row">`. Or move the breakdown to its own captioned table. |
| S02 | **Major.** `lang="frrr"` is not a valid language code, so the French may be read with English pronunciation. | 3.1.2 (AA) | `<span lang="fr">` |
| S03 | **Major.** "Pizza" exists only in CSS generated content. It is missing without the stylesheet and some assistive technology does not read it, leaving "My favourite food is". | 1.3.1 (A) | Put it in the HTML: `<p>My favourite food is pizza</p>`. |
| S04 | **Best practice.** "Click here" says nothing when links are listed out of context. The rest of the sentence explains it, so level A is met. | Best practice (related: 2.4.4, 2.4.9 AAA) | `Read <a href="rockies.html">more information on the Rocky Mountains</a>.` |
| S05 | **Major.** The word "ASCII Art" is drawn with characters and has no text alternative. A screen reader reads out punctuation. | 1.1.1 (A) | Wrap only the drawing in `<span role="img" aria-label="ASCII Art">`, or replace it with real text. |
| S06 | **Major.** The video has no captions track. | 1.2.2 (A) | Add `<track kind="captions" srclang="en" src="…" label="English">`. Captions burned into the picture would also meet this; check the file. |
| S06 | **Major.** No audio description or other alternative is offered for what is only shown visually. | 1.2.3 (A), 1.2.5 (AA) | Provide an audio-described version, unless the soundtrack already conveys all visual information. Add a transcript too. |
| S06 | **Minor.** Nothing identifies the video: no name, heading or description. | 1.1.1 (A) | Add a visible title and link it with `aria-labelledby`, or use `aria-label`. |
| S07 | **Best practice.** A group of links is separated only by spaces. It is not announced as a group with a number of items, and the links visually run together. | Best practice (related: 1.3.1) | Use `<ul>` with one `<li>` per link, inside a labelled `<nav>` if it is navigation. Add visible spacing. |
| S08 | **Critical.** The image button has an empty `alt`, so the button has no usable name. | 1.1.1 (A), 4.1.2 (A) | Give the action as `alt`, matching any text in the image, for example `alt="Submit application"`. |
| S09 | **Minor.** A link is used for an action on the page. It is announced as a link, does not respond to Space, and fails without JavaScript. | 4.1.2 (A) | `<button type="button">Press me!</button>` with a script event handler. |
| S10 | **Best practice.** Each row has two header cells (road and junction), but no `scope`. Browsers and screen readers must guess which cells each header covers. | Best practice (related: 1.3.1) | Add `scope="col"` to the top row and `scope="row"` to both road and junction cells. |
| S11 | **Major.** No transcript is offered for the audio. | 1.2.1 (A) | Put a transcript on the page or link to it beside the player. |
| S11 | **Minor.** Nothing identifies the recording: no name, heading or description. | 1.1.1 (A) | Add a visible title and link it with `aria-labelledby`, or use `aria-label`. |
| S12 | **Critical.** The link is empty. It can take keyboard focus but has no name and nothing to see or click. | 2.4.4 (A), 4.1.2 (A) | Add link text, such as "Google", or remove the link. |
| S13 | **Major.** `alt="click"` does not say what the button does. If the image shows the word "Submit", speech users cannot activate it by that name either. | 1.1.1 (A), 4.1.2 (A); 2.5.3 (A) if the image contains text | Use the action or the visible words: `alt="Submit"`. |
| S14 | **To verify.** The title "Banned Pokemon scene" suggests the 1997 episode known for triggering seizures. If the clip has the rapid flashes, this is **critical**: a direct physical risk. The video is not in the file. | 2.3.1 (A) | Run the clip through a flash analysis tool. If it fails, remove it or use an edited version below the threshold. A warning alone is not enough. |
| S14 | **To verify.** Captions and audio description of the embedded video cannot be seen from the markup. | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Check for accurate captions (not only automatic ones) and a described version or alternative. |
| S15 | **Major.** With default styles the links are single letters a few pixels wide, about one space apart: too small and too close to hit reliably. Estimated, as no CSS is given. | 2.5.8 (AA) | Make each target at least 24 × 24 CSS px, for example with `display: inline-block`, `min-width` and padding. |
| S15 | **Best practice.** 26 links in a row are not marked as a list, and nothing says what the letters lead to. | Best practice (related: 1.3.1, 2.4.4) | Use a list in `<nav aria-label="A to Z of …">`, with a way to skip it. |
| S16 | **Critical.** The image button has no `alt`. Assistive technology falls back on a generic word or the file name. | 1.1.1 (A), 4.1.2 (A) | Add an `alt` that gives the action, matching any text in the image. |
| S17 | **Major.** A whole data table is nested inside a header cell. The header for "£609.98" becomes the full text of the inner table, and the levels are mixed up. | 1.3.1 (A) | Use one flat table, or keep only "Holiday" in `<th scope="row">` and move the breakdown to its own captioned table. Mark "Lunch" as a row header too. |
| S18 | **Major.** "Read more" does not say about what. The subject is in a separate heading and paragraph, not tied to the link. | 2.4.4 (A) | "Read more about polar bears", with the added words visible or visually hidden. |
| S19 | **To verify.** The empty `alt` hides the image from screen readers. That is right for decoration, but the file name suggests the BBC logo. If it identifies the BBC and no nearby text does, this is a failure. | 1.1.1 (A) | `alt="BBC"` if it is informative. Keep `alt=""` if it is decorative. |
| S20 | **Major.** "about football" is hidden with `display:none`, which hides it from screen readers too. Everyone gets only "Read more". | 2.4.4 (A) | Show the words, or use a visually-hidden (clip) class instead of `display:none`. |
| S21 | **Best practice.** Two neighbouring links go to the same page with the same name: "Red Panda" is announced twice and takes two Tab stops. | Best practice (related: 1.1.1, 2.4.4) | Put image and text in one link, with `alt=""` on the image. |
| S22 | **Major.** The message says there are errors, but not which fields are wrong or what is wrong. | 3.3.1 (A) | List the errors in the summary, each linked to its field. Add a text message at the field, tied with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | **Major.** No advice on how to correct the errors. | 3.3.3 (AA) | Say how: "Enter your date of birth, for example 27 3 1985". |
| S22 | **Minor.** The date of birth is a free text field with no expected format. | 3.3.2 (A) | Show the format in a hint linked with `aria-describedby`, or use labelled day, month and year fields. |
| S22 | **Major.** The purpose of the personal data fields is not given in code, so browsers and assistive technology cannot fill them reliably. | 1.3.5 (AA) | Add `autocomplete="given-name"`, `"family-name"` and `"bday"` (if the form asks for the user's own details). |
| S23 | none found | – | – |
| S24 | **Major.** Floats change the visual order to First, Third, Second. Reading and Tab order stay First, Second, Third, so focus jumps across the row and back. | 1.3.2 (A), 2.4.3 (A) | Put the links in the HTML in the order they are shown, and lay them out with flexbox without `order`. |
| S25 | **Major.** The list is faked with asterisks and line breaks. It is not announced as a list, and "star" may be read each time. | 1.3.1 (A) | `<ul><li>apple</li>…</ul>` |
| S26 | **Critical.** Colour alone shows which mushrooms are deadly. The dark red and dark green differ by only 1.1:1 in contrast, and screen readers get no difference at all. A mistake here could kill. | 1.4.1 (A), 1.3.1 (A) | Use two lists under the headings "Safe to eat" and "Poisonous – do not eat", or write the status beside each name. Keep colour as an extra. |
| S27 | **Critical.** The image is the only content of the link and has an empty `alt`, so the link has no name. | 1.1.1 (A), 2.4.4 (A), 4.1.2 (A) | `alt="BBC"` or `alt="BBC homepage"`. |
| S28 | **Major.** "about rugby" has `visibility:hidden`, which hides it from screen readers too. Everyone gets only "Read more", followed by an empty gap. | 2.4.4 (A) | Show the words, or use a visually-hidden (clip) class. |
| S29 | **Major.** The French sentence is not marked as French, so it may be read with English pronunciation. | 3.1.2 (AA) | `<span lang="fr">"Allons, Madame plaisante!"</span>` |
| S30 | **Critical.** The help text opens only on mouse hover over a `<span>`. Keyboard users cannot open it, and touch users may not be able to. | 2.1.1 (A) | Best: show the hint permanently under the label. Otherwise use a real `<button>` that toggles it. |
| S30 | **Major.** The help text is `display:none` and not linked to the field, so screen reader users do not learn that it exists. | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S30 | **Major.** The tooltip closes as soon as the pointer leaves the "?", so it cannot be hovered, for example by magnifier users. There is also no key to dismiss it. | 1.4.13 (AA) | Use permanent text. Otherwise keep it open while hovered and close it with Escape. |
| S30 | **Best practice.** The "?" is inside the label, so the field is named "Your driving licence number ?". | Best practice (related: 2.4.6) | Move the help control out of the `<label>` and name it "Help with driving licence number". |
| S31 | **Major.** Two different fields have the same label, "Name". Nobody can tell what goes where. | 2.4.6 (AA), 3.3.2 (A) | Use distinct labels, such as "First name" and "Last name". If they are two people, group each in a `<fieldset>` with a `<legend>`. |
| S32 | **Major.** The image has no `alt`. Screen readers may read the file name. | 1.1.1 (A) | `alt="BBC"` if it is the logo; `alt=""` if it is decorative. |
| S33 | **Major.** The hint is not linked to the field, so it can be missed when a screen reader user moves straight to the input. | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S33 | **Minor.** The example "JH 21 90 0A" is one digit short. A National Insurance number has two letters, six digits and a final letter, so the hint teaches a wrong format. | 3.3.2 (A) | Use a complete example, such as "QQ 12 34 56 C". |
| S34 | **Best practice.** Dense legal text: long sentences, unexplained terms (formula grants, consortia, HIV, AIDS), and two names ("CARE Act", "Ryan White Act") that may be the same law. | Best practice (related: 3.1.5, 3.1.3 and 3.1.4, all AAA) | Add a plain-language summary, shorten the sentences, explain terms at first use, use one name for the law, and give each Title its own heading. |
| S35 | **Major.** The link looks exactly like the text around it (black, bold, no underline). The underline appears only on mouse hover. | 1.4.1 (A) | Underline the link at all times. A different colour can be added. |
| S36 | **Best practice.** Empty paragraph. Some screen readers stop on it as a blank item. | Best practice (related: 1.3.1) | Remove it and create space with CSS margins. |
| S37 | **Best practice.** The table has headers but no data. A table is announced, then nothing explains why it is empty. | Best practice (related: 1.3.1) | Leave the table out until there is data, or show a message such as "No results yet". |
| S38 | **Best practice.** Two elements share `id="n1"`. Links, labels or ARIA that point to it reach only the first. (4.1.1 was removed in WCAG 2.2.) | Best practice (related: 1.3.1, 4.1.2) | Give each element a unique `id`. |
| S38 | **Best practice.** The two navigation areas are plain `<div>`s, so they cannot be found as landmarks or told apart. | Best practice (related: 1.3.1, 2.4.1) | `<nav aria-label="Global">` and `<nav aria-label="Page">`. |
| S39 | **Major.** The text alternative appears to be wrong: `alt="Twitter"` on a file named as the BBC logo. Inferred from the file name. | 1.1.1 (A) | `alt="BBC"`, or correct the image if Twitter was meant. |
| S40 | **Best practice.** Nothing warns that the link opens a video file, which may download or start another program. | Best practice (related: 2.4.4) | "Watch the interview (video, MOV, 25 MB, 4 minutes)", with real values. Better: an accessible player on a web page. |
| S40 | **To verify.** No transcript or captioned version is mentioned beside the link. The video itself is not in the file. | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Check the video for captions and description. Link a transcript next to it. |
| S41 | **Best practice.** Stray `</span>` with no opening tag. Browsers ignore it here, but such errors can break structure elsewhere. (4.1.1 was removed in WCAG 2.2.) | Best practice (related: none) | Delete the `</span>`, or add the missing opening tag if a style or `lang` was intended. |
| S42 | **Best practice.** The link text "bat" does not say that it opens a picture. | Best practice (related: 2.4.4) | "My favourite bat (photo)" |
| S42 | **Major.** The link opens a bare JPG, which has no text alternative and no page title. | 1.1.1 (A) | Show the image on a page with a descriptive `alt`, or describe it beside the link. |
| S43 | **Best practice.** The top-left header cell is empty, so the column of names has no header. | Best practice (related: 1.3.1) | `<th scope="col">Name</th>`, or an empty `<td>`. |
| S44 | **Best practice.** `alt` ("BBC") and `title` ("BBC homepage") differ. Some screen readers read both, the tooltip is mouse-only, and it promises a homepage although the image is not a link. | Best practice (related: 1.1.1) | Remove the `title`. If the image should lead to the homepage, make it a link with `alt="BBC homepage"`. |
| S45 | none found | – | – |
| S46 | **Best practice.** Plain text is in the Tab order. Keyboard users stop on something that does nothing. | Best practice (related: 2.4.3) | Remove `tabindex="0"`. |
| S47 | **Critical.** The second and third fields have no label or name. | 1.3.1 (A), 3.3.2 (A), 4.1.2 (A) | Give each field its own visible `<label for>`: Day, Month, Year. |
| S47 | **Major.** The only label, "Your child's date of birth", belongs to the first field, which does not say which part of the date it takes. The three fields are not grouped. | 1.3.1 (A), 3.3.2 (A) | Use `<fieldset>` with `<legend>Your child's date of birth</legend>` around the three labelled fields. |
| S48 | **Best practice.** Two links with the same text, "Lions", go to different sites. In a list of links they cannot be told apart. | Best practice (related: 2.4.4, 2.4.9 AAA) | "Lions (Wikipedia)" and "Lions (National Geographic)", or link words that describe each target. |
| S49 | **Best practice.** A link to `#` leads nowhere except the top of the page. If it triggers an action, it has the wrong role. | Best practice (related: 4.1.2) | `<button type="button">` for an action; a real address for a destination. |
| S49 | **Best practice.** "Do something" does not tell the user what will happen. | Best practice (related: 2.4.4) | Name the action, such as "Save draft". |
| S50 | **Best practice.** The language is marked, but not the right-to-left direction. In a left-to-right page the text is aligned to the wrong side, and punctuation or numbers added later can appear in the wrong place. | Best practice (related: 1.3.2) | `<p lang="ar" dir="rtl">` |
| S51 | **Best practice.** The `alt` repeats the link text, so the link is read as "Red Panda Red Panda". | Best practice (related: 1.1.1) | `alt=""` on the image, as the text already names the link. |
| S52 | **Best practice.** The link leads to a page but is announced as a button. Users then expect Space to work, and on a link it only scrolls the page. | Best practice (related: 4.1.2, 2.1.1) | Remove `role="button"` and keep the styling, or use a real `<button>` in a form. If the role stays, add Space key handling. |
| S53 | **Major.** `float:right` shows Cleanse, Exfoliate, Moisturise, but the HTML order is the reverse. Screen readers read the three steps backwards. | 1.3.2 (A) | Write the steps in the right order in an `<ol>` and lay them out with flexbox or grid. |
| S54 | **Critical.** White text on the pale pink error box: #FFFFFF on #FAE1E1 = 1.24:1, needs 4.5:1. The message is practically invisible. | 1.4.3 (AA) | Use dark text, such as #000000 on #FAE1E1 (16.9:1). |
| S54 | **Major.** The wrong fields (name, date of birth) are marked only by a pale pink border. No text says which fields are wrong or why. | 3.3.1 (A), 1.4.1 (A) | Add a text error at each field with `aria-describedby` and `aria-invalid="true"`. List the errors in the summary with links. |
| S54 | **Major.** The border of those two fields is almost invisible: #FAE1E1 on white = 1.24:1, needs 3:1. White page background assumed. | 1.4.11 (AA) | Use a dark border, such as #DF3034 on white (4.6:1), and make it thicker for errors. |
| S54 | **Major.** No advice on how to correct the errors. | 3.3.3 (AA) | Say how: "Enter the claimant's date of birth, for example 27 3 1985". |
| S54 | **Minor.** The date of birth is a free text field with no expected format. | 3.3.2 (A) | Show the format in a linked hint, or use labelled day, month and year fields. |
| S55 | **Best practice.** A table is used for page layout. Screen readers may announce rows and columns that mean nothing, and the columns do not stack on small screens. | Best practice (related: 1.3.1, 1.4.10) | Use CSS grid or flexbox. As a stopgap, add `role="presentation"`. |
| S55 | **Best practice.** The site menu is not marked as navigation. | Best practice (related: 1.3.1, 2.4.1) | Put the list in `<nav>` and the content in `<main>`. |
| S56 | **Best practice.** The link opens a new tab without warning, and the Back button stops working there. | Best practice (related: 3.2.5 AAA) | Remove `target="_blank"`, or write "Twitter (opens in new tab)". |
| S57 | **Critical.** The button has no text or name. It is announced only as "button", and nothing shows what it does. | 4.1.2 (A) | Add visible text, or an icon with an `aria-label`. |
| S58 | **Major.** The link text is only a full stop. Screen readers may say nothing, and sighted users will hardly notice a link. | 2.4.4 (A), 4.1.2 (A) | `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S58 | **Best practice.** The target is one full stop, a few pixels wide. Links in a sentence are exempt from 2.5.8, but this is almost impossible to hit. | Best practice (related: 2.5.8) | Solved by linking the words "GOV.UK website". |
| S59 | **Critical.** The labels are not connected to the checkboxes. Each box is announced without a name, and clicking the text does nothing. | 1.3.1 (A), 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. |
| S59 | **Best practice.** Labels come before their boxes and all run on one line, so each box sits between two labels and is easily matched to the wrong one. | Best practice (related: 3.3.2) | Put each box before its label, one pair per line. |
| S60 | **Major.** "Date of issue" is a label of the Day field only (read as "Date of issue Day"). Month and Year are announced without saying which date they belong to. | 1.3.1 (A) | Use `<fieldset>` with `<legend>Date of issue</legend>`, and leave one label per field: Day, Month, Year. |

## What this check does not cover

- I read the code and calculated the contrast values; I did not render the pages or use a screen reader. "None found" is therefore not a statement of conformance.
- Page title, page language, heading levels, focus styles, zoom and reflow need the full pages. Test those with a keyboard and a screen reader, ideally also with people who use assistive technology.
- I applied no industry-specific rules. The benefit, health and identity forms deserve a specialist look.

**Two questions**
1. What do the images in S19, S32 and S39 show, and are they decorative? That settles their `alt` text.
2. In S54, is the claimant the person filling in the form? If so, the name and date fields also need `autocomplete` values (1.3.5, AA).
