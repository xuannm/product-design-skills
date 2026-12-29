I checked all 60 fragments against WCAG 2.2, levels A and AA. There are **58 failures**: 11 blockers, 45 major and 2 minor. A further 41 points are best practice, and 5 need material I don't have. Only S23 has no barrier.

**Fix these first:**
- **S26 and S14 are safety risks.** S26 marks deadly mushrooms by colour alone. S14 may show a video with dangerous flashing.
- **Controls without a usable name:** S08, S12, S16, S27, S57 and S58.
- **Form fields people cannot identify or get help with:** S30, S47 and S59.

Each barrier starts with its level:
- **Blocker:** stops some people completing the task, or puts them at risk.
- **Major:** makes the task hard.
- **Minor:** a lesser barrier.
- **Best practice:** worth fixing, but not a WCAG A or AA failure. The criterion column then shows only the related criterion.
- **To verify:** depends on something outside the fragment.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | **Major:** The breakdown table sits inside the "Holiday" cell. Screen readers read it all as one cell, and the link between £609.98 and its parts is lost | 1.3.1 (A) | Take the inner table out. Put it below as its own "Holiday costs" table, or add the items as normal rows |
| S01 | **Best practice:** Neither table has a name | Related: 1.3.1 | Add a `<caption>` to each, such as "Expenses" |
| S02 | **Minor:** `lang="frrr"` is not a valid language code, so the French is read with English pronunciation | 3.1.2 (AA) | Use `lang="fr"` |
| S03 | **Major:** The word "Pizza" exists only in CSS. It is lost when styles are off or replaced, and some assistive technology skips it | 1.3.1 (A) | Put "Pizza" in the HTML |
| S04 | **Best practice:** "Click here" means nothing in a list of links. The rest of the sentence gives the purpose, so 2.4.4 passes | Related: 2.4.4, 2.4.9 (AAA) | Link the meaningful words: `<a href="rockies.html">More information on the Rocky Mountains</a>` |
| S05 | **Major:** The ASCII art is read out as a string of punctuation, with no text alternative | 1.1.1 (A) | Wrap the drawing in an element with `role="img"` and `aria-label="art"`, or replace it with real text. Keep "Your" and "goes here" as text |
| S06 | **Major:** The video has no caption track | 1.2.2 (A) | Add `<track kind="captions" srclang="en" src="…">` with accurate captions, unless they are burned into the picture |
| S06 | **Major:** There is no audio description or other alternative for what is only shown | 1.2.3 (A), 1.2.5 (AA) | Provide a described version, unless the soundtrack already covers everything shown. A full transcript helps too, but does not meet 1.2.5 |
| S06 | **Major:** Nothing says what the video is | 1.1.1 (A) | Add a heading or visible title, and tie it to the video with `aria-labelledby` |
| S07 | **Best practice:** Three related links are separated only by spaces. Screen readers do not announce a group or how many links it has | Related: 1.3.1 | Put them in a `<ul>`, inside a labelled `<nav>` if they are navigation |
| S08 | **Blocker:** The image button has an empty `alt`, so it has no useful name | 1.1.1 (A), 4.1.2 (A) | Use `alt="Submit"`, or name the real action, such as "Send application" |
| S09 | **Major:** "Press me!" does not say what will happen, and nothing around it helps | 2.4.4 (A) | Name the action, such as "Show greeting" |
| S09 | **Best practice:** A `javascript:` link is announced as a link but runs an action. It does not respond to Space and does nothing without JavaScript | Related: 4.1.2 | Use `<button type="button">` with a script event handler |
| S10 | **Major:** Each row has two header cells and no header has a `scope`. Screen readers may attach the wrong road or junction to a number | 1.3.1 (A) | Add `scope="col"` to the top row and `scope="row"` to the road and junction cells. Check the result with a screen reader |
| S11 | **Major:** The audio has no transcript | 1.2.1 (A) | Put a transcript next to the player, or link to one |
| S11 | **Major:** Nothing says what the recording is | 1.1.1 (A) | Add a visible title and tie it to the player with `aria-labelledby` |
| S12 | **Blocker:** The link is empty: nothing to see or click, but keyboard users still land on it and hear no purpose | 2.4.4 (A), 4.1.2 (A) | Add link text, such as "Google", or remove the link |
| S13 | **Major:** `alt="click"` does not say what the button does. If the image shows the word "Submit", speech users cannot activate it by that word either | 1.1.1 (A); 2.5.3 (A) if the image contains text | Use the action, matching any words in the image: `alt="Submit"` |
| S14 | **Blocker:** The title suggests the "banned Pokémon scene" known for rapid flashing, which can trigger seizures. I could not view the video, so confirm this first | 2.3.1 (A) | Do not embed it until a flash analysis passes. Use a safe edit or stills; a warning alone does not meet the criterion |
| S14 | **To verify:** Captions and description cannot be judged without the video | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Check for accurate captions, not only automatic ones, and for description of the visual content |
| S14 | **Best practice:** The player has a fixed 560 px width, so it is wider than a 320 px viewport | Related: 1.4.10 (video itself is exempt) | Use `width:100%; max-width:560px; aspect-ratio:16/9` |
| S15 | **Major:** Links named only "a", "b", "c" do not say what they lead to, and there is no heading or label | 2.4.4 (A) | Add a heading such as "Browse topics A to Z", and name each link, such as "Topics starting with A" (visually hidden text is fine) |
| S15 | **Best practice:** 26 links in a row have no list or group, and no way to skip them | Related: 1.3.1, 2.4.1 | Use a `<ul>` in `<nav aria-label="A to Z">`, with a skip link |
| S15 | **Best practice:** Single letters are very small targets, set close together. The browser-default exception applies only while they are unstyled | Related: 2.5.8 (AA) | Give each link at least 24 × 24 CSS px; use 44 × 44 for touch where possible |
| S16 | **Blocker:** The image button has no `alt`. Screen readers may say only "Submit" by default, or read the file name | 1.1.1 (A), 4.1.2 (A) | Add `alt="Submit"`, or name the real action |
| S17 | **Major:** A whole table sits inside a header cell. All its content becomes the header of the £609.98 cell | 1.3.1 (A) | Keep only "Holiday" in the header, and move the breakdown to a separate table |
| S17 | **Major:** "Holiday" is a row header but "Lunch" is a plain cell, so equivalent rows are announced differently | 1.3.1 (A) | Mark both as `<th scope="row">` |
| S17 | **Best practice:** Neither table has a name | Related: 1.3.1 | Add a `<caption>` to each |
| S18 | **Major:** "Read more" does not say about what. The subject is only in a separate heading and paragraph | 2.4.4 (A) | Use "Read more about polar bears" |
| S18 | **To verify:** The fragment starts at `<h4>`. If no `<h3>` comes before it on the page, a heading level is skipped | Related: 1.3.1 | Check the page outline and choose the level that follows from it |
| S19 | **Major:** The empty `alt` hides the image from screen readers. The file name suggests a BBC logo, which carries meaning | 1.1.1 (A) | Use `alt="BBC"`. Keep `alt=""` only if the image is decorative or the name is in text beside it |
| S20 | **Major:** "about football" is hidden with `display:none`, so screen readers do not get it either. The link is just "Read more" | 2.4.4 (A) | Show the words, or use a visually-hidden class (clipped, not `display:none`) |
| S21 | **Best practice:** Two neighbouring links have the same name and target: an extra tab stop, and "Red Panda" is heard twice | Related: 2.4.4, 1.1.1 | Put the image and text in one link, with `alt=""` on the image |
| S22 | **Major:** The message says there are errors, but not which fields are wrong or why | 3.3.1 (A), 3.3.3 (AA) | List each error in the summary with a link to its field. Repeat it by the field, with `aria-describedby` and `aria-invalid="true"` |
| S22 | **Major:** The date of birth field gives no expected format | 3.3.2 (A) | Add a hint such as "For example, 27 3 1985", linked with `aria-describedby`, or use labelled day, month and year fields |
| S22 | **Major:** Personal data fields do not state their purpose, so browsers cannot reliably fill them in | 1.3.5 (AA) | If they are about the user, add `autocomplete="given-name"`, `"family-name"` and `"bday"` |
| S22 | **Best practice:** "Name" next to "Surname" is ambiguous: full name or first name? | Related: 2.4.6 | Label it "First name" |
| S22 | **Best practice:** `role="alert"` is often not announced if the message is already there when the page loads | Related: 4.1.3 | After a failed submit, move focus to the error summary |
| S23 | none found | – | – |
| S24 | **Major:** The code order is First, Second, Third, but the floats show First, Third, Second. Keyboard focus jumps across the row and back | 2.4.3 (A); 1.3.2 (A) if the order carries meaning | Put the links in the HTML in the order shown, and lay them out with flexbox without reordering |
| S24 | **Best practice:** All links point to `#`, so they lead nowhere useful | Related: 2.4.4 | Give real addresses, or use `<button>` for actions |
| S24 | **Best practice:** The related links are not grouped as a list | Related: 1.3.1 | Use a `<ul>` |
| S25 | **Major:** The list is faked with asterisks and `<br>`, so it is not announced or navigable as a list | 1.3.1 (A) | Use `<ul><li>apple</li>…</ul>` |
| S26 | **Blocker:** Only colour separates edible from deadly mushrooms. Colour-blind and screen reader users cannot tell them apart; the two colours differ by just 1.1:1 in contrast | 1.4.1 (A), 1.3.1 (A) | Use two lists headed "Safe to eat" and "Poisonous: do not eat", or write the status beside each name |
| S27 | **Blocker:** The image is the link's only content and its `alt` is empty, so the link has no name | 1.1.1 (A), 2.4.4 (A), 4.1.2 (A) | Use `alt="BBC homepage"` |
| S28 | **Major:** "about rugby" uses `visibility:hidden`, so screen readers do not get it. Sighted users see "Read more" and a gap | 2.4.4 (A) | Show the words, or use a visually-hidden class |
| S29 | **Minor:** The French sentence is not marked as French | 3.1.2 (AA) | Wrap it in `<span lang="fr">` |
| S30 | **Blocker:** The help appears only on mouse hover over a `<span>`. Keyboard users cannot open it, and touch users may not be able to | 2.1.1 (A) | Best: show the help as permanent hint text. Otherwise use a real `<button>` that opens it |
| S30 | **Major:** The tooltip closes as soon as the pointer leaves the "?", so it cannot be hovered, and Escape does not close it | 1.4.13 (AA) | Permanent hint text removes the problem. Otherwise keep it open while hovered and close it with Escape |
| S30 | **Major:** "?" looks like a control but has no role or useful name. It is read as part of the field's label, while the help itself is hidden | 4.1.2 (A), 1.3.1 (A) | Take "?" and the help out of the `<label>`, and link the hint with `aria-describedby` |
| S30 | **Major:** The tooltip's fixed width and offset add up to about 326 px at a 16 px font, so it is likely to run off a 320 px screen (calculated, not rendered) | 1.4.10 (AA) | Use hint text in the normal flow, or `max-width:100%` without fixed offsets |
| S31 | **Major:** Two different fields are both labelled "Name", so users cannot tell them apart | 2.4.6 (AA), 3.3.2 (A) | Use distinct labels, such as "First name" and "Last name". If they are for two people, group each with a `<fieldset>` and `<legend>` |
| S31 | **Major:** The name fields do not state their purpose | 1.3.5 (AA) | If they are about the user, add the matching `autocomplete` value, such as `given-name` and `family-name` |
| S32 | **Major:** The image has no `alt`, so screen readers may read the file name | 1.1.1 (A) | Add `alt="BBC"` if it is the logo, or `alt=""` if it is decorative |
| S33 | **Major:** The hint is not linked to the field, so screen reader users moving between fields miss it | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input |
| S33 | **Best practice:** The example "JH 21 90 0A" is too short: a National Insurance number has two letters, six digits and a letter. It can mislead people about the format | Related: 3.3.2 | Show a full-length example, such as "QQ 12 34 56 C" |
| S34 | **Best practice:** The text is dense: long sentences, legal and funding terms, and two names for the law ("CARE Act", "Ryan White Act") | Related: 3.1.5 (AAA) | Use short sentences and one name for the law. Give each Title its own heading and paragraph |
| S34 | **Best practice:** CARE, AIDS and HIV are not explained | Related: 3.1.4 (AAA) | Write each out at first use |
| S35 | **Major:** The link looks exactly like the bold black text around it. The underline appears only on mouse hover | 1.4.1 (A) | Underline the link at all times, and keep a clear focus style |
| S36 | **Best practice:** The empty paragraph adds a blank stop for some screen readers | Related: none | Remove it, and make space with CSS margins |
| S37 | **Best practice:** The table has headers but no data. Users enter it and cannot tell whether it is empty or broken | Related: 1.3.1 | Leave the table out until it has data, and say "No results" in text |
| S37 | **Best practice:** The table has no name | Related: 1.3.1 | Add a `<caption>` |
| S38 | **Best practice:** Two elements share `id="n1"`. Labels, ARIA references and skip links would find only the first | Related: 4.1.1 (removed in WCAG 2.2) | Make each `id` unique, such as `global-nav` and `page-nav` |
| S38 | **Best practice:** The two navigation areas are plain `<div>`s, so users cannot jump to them or tell them apart | Related: 1.3.1 | Use `<nav aria-label="Global">` and `<nav aria-label="This page">` |
| S39 | **Major:** The `alt` says "Twitter" but the file name suggests a BBC logo, so screen reader users get wrong information | 1.1.1 (A) | Check the image, and use `alt="BBC"` if it is the logo |
| S40 | **To verify:** The video itself is not included, so its captions and description cannot be judged. The page offers no transcript | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Add captions, and audio description where needed. Link a transcript next to the video |
| S40 | **Best practice:** The link does not say that it opens a video file. `.mov` may download or need another player | Related: 2.4.4 | Write "Watch the interview (video, MOV, 25 MB)" with the real size, or embed an accessible player |
| S41 | **Best practice:** A stray `</span>` has no opening tag. Browsers ignore it here, but it may point to lost markup, such as a language or style | Related: 4.1.1 (removed in WCAG 2.2) | Remove it, or restore the missing `<span>` |
| S42 | **Major:** The link opens a bare image file, where there is no text alternative | 1.1.1 (A) | Show the image in a page with a descriptive `alt`, or describe the bat in the text |
| S42 | **Best practice:** "bat" does not say that the link opens a picture | Related: 2.4.4 | Use "photo of my favourite bat" |
| S43 | **Best practice:** The top-left header cell is empty, so some screen readers announce a blank header | Related: 1.3.1 | Put "Name" in it with `scope="col"`, or use `<td>` |
| S44 | **Best practice:** The `title` "BBC homepage" does not match the `alt` "BBC" and suggests a link that is not there. It may be read as well, and only mouse users can see it | Related: 1.1.1 | Remove the `title`. If the image should link to the homepage, make it a link with `alt="BBC homepage"` |
| S45 | **Best practice:** Headers run both across and down without `scope`. Most screen readers guess correctly in this simple table, but not all | Related: 1.3.1 | Add `scope="col"` to the days and `scope="row"` to the times |
| S45 | **Best practice:** The hyphen in the time and day ranges may be skipped or read as "minus" or "dash" | Related: none | Write "08:00 to 12:00" and "Monday to Friday" |
| S46 | **Best practice:** A plain paragraph takes keyboard focus. It adds a tab stop that does nothing | Related: 2.4.3 | Remove `tabindex="0"` |
| S47 | **Blocker:** The second and third fields have no label, so screen readers say only "edit text" | 1.3.1 (A), 4.1.2 (A) | Give every field its own `<label>`: Day, Month, Year |
| S47 | **Major:** Nothing visible says which box takes the day, month or year, or in what format | 3.3.2 (A) | Show the Day, Month and Year labels, with a hint such as "For example, 27 3 2018" |
| S47 | **Major:** The question labels only the first box, and the three boxes are not grouped | 1.3.1 (A) | Use a `<fieldset>` with the `<legend>` "Your child's date of birth" |
| S48 | **Best practice:** Two links with the same text, "Lions", go to different sites. The sentences do not explain the difference | Related: 2.4.4, 2.4.9 (AAA) | Use distinct text, such as "Lions on Wikipedia" and "African lions at National Geographic" |
| S49 | **Major:** "Do something" does not say what will happen | 2.4.4 (A) | Name the action, such as "Show details" |
| S49 | **Best practice:** The text describes an action but the element is a link to `#`. It is announced as a link, and may jump to the top of the page | Related: 4.1.2 | Use `<button type="button">` for an action, or a real address for a link |
| S50 | **Best practice:** The Arabic text has no text direction. Alignment, punctuation and mixed numbers or Latin words can appear in the wrong place | Related: 1.3.2 | Add `dir="rtl"` and keep `lang="ar"` |
| S51 | **Best practice:** The `alt` repeats the link text, so screen readers say "Red Panda Red Panda" | Related: 1.1.1 | Use `alt=""`, because the text already names the link |
| S52 | **Major:** The link goes to another page but is announced as a button. Space, which works on buttons, does not activate it | 4.1.2 (A) | Remove `role="button"` and keep the styling. If it submits a form, use a real `<button>` |
| S53 | **Major:** The floats reverse the order. People see Cleanse, Exfoliate, Moisturise, but screen readers read Moisturise first, so the steps are wrong | 1.3.2 (A) | Put the steps in the HTML in the right order, and lay them out with flexbox or grid |
| S53 | **Major:** The three steps are plain `<div>`s, so their number and sequence are not conveyed | 1.3.1 (A) | Use an `<ol>` with one `<li>` per step |
| S53 | **To verify:** The fragment starts at `<h4>`. If no `<h3>` comes before it on the page, a heading level is skipped | Related: 1.3.1 | Check the page outline and choose the level that follows from it |
| S54 | **Major:** The error message is white on #FAE1E1, a contrast of 1.2:1. It is practically invisible | 1.4.3 (AA) | Use dark text, such as black (16.9:1); the minimum is 4.5:1 |
| S54 | **Major:** The name and date of birth fields have a #FAE1E1 border, 1.2:1 on white, so the edges of the fields can hardly be seen | 1.4.11 (AA) | Use a border of at least 3:1, such as #DF3034 (4.6:1 on white) |
| S54 | **Major:** The message does not say which fields are wrong or why | 3.3.1 (A), 3.3.3 (AA) | List each error with a link to its field. Repeat it by the field, with `aria-describedby` and `aria-invalid="true"` |
| S54 | **Major:** Two fields seem to be marked as wrong only by the colour of their border | 1.4.1 (A) | Add error text by the field, and an icon or thicker border |
| S54 | **Major:** The date of birth field gives no expected format | 3.3.2 (A) | Add a linked hint with an example, or use labelled day, month and year fields |
| S54 | **To verify:** If the claimant is the person filling in the form, the fields should state their purpose | 1.3.5 (AA) | In that case add `autocomplete="given-name"`, `"family-name"` and `"bday"` |
| S54 | **Best practice:** "Claimant's name" next to "Claimant's surname" is ambiguous | Related: 2.4.6 | Use "Claimant's first name" |
| S54 | **Best practice:** `role="alert"` is often not announced if the message is already there when the page loads | Related: 4.1.3 | After a failed submit, move focus to the error summary |
| S55 | **Best practice:** A table is used for page layout. Screen readers may announce rows and columns that mean nothing, and the columns cannot stack on small screens | Related: 1.3.1, 1.3.2, 1.4.10 | Use `<nav>` and `<main>` with CSS grid or flexbox. As a stopgap, add `role="presentation"` to the table |
| S55 | **Best practice:** The site menu is not marked as navigation | Related: 1.3.1, 2.4.1 | Wrap the list in `<nav aria-label="Main">` |
| S56 | **Best practice:** The link opens a new tab without warning, which can disorient people and breaks the Back button | Related: 3.2.5 (AAA) | Remove `target="_blank"`, or write "Twitter (opens in a new tab)" |
| S57 | **Blocker:** The button is empty: no visible label and no name for screen readers | 4.1.2 (A) | Add text that names the action, such as "Search". For an icon button, add an `aria-label` |
| S58 | **Blocker:** The link text is only a full stop, so its name says nothing and may not be read at all | 2.4.4 (A) | Link the name: `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S58 | **Best practice:** A full stop is almost impossible to see as a link or to hit | Related: 2.5.8 (AA; links in a sentence are exempt) | The same change gives a target of normal size |
| S59 | **Blocker:** The labels are not tied to the checkboxes. Screen readers announce three unnamed checkboxes, and clicking a label does nothing | 1.3.1 (A), 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the labels, in that order |
| S59 | **Best practice:** Label and box run on in one line, with the box after its label. It is easy to tick the wrong one | Related: 3.3.2 | Put each option on its own line, with the checkbox before its label |
| S59 | **Best practice:** Nothing says that more than one answer is allowed | Related: 3.3.2 | Add the hint "Select all that apply" |
| S60 | **Major:** "Date of issue" is a second label for the Day field only. Month and Year are announced without saying which date they belong to | 1.3.1 (A) | Use a `<fieldset>` with the `<legend>` "Date of issue", and keep one label per field |

**Limits of this check**
- I read the code only. I did not render the pages or use a screen reader, so test the fixes with a keyboard and a screen reader.
- The images and media were not included. For S13, S19, S32, S39 and S44, I judged the image from its file name.
- Contrast is calculated from the CSS, assuming a white page background where none is set.
- I did not report things a fragment cannot show, such as the page title, page language or skip links. This is not a statement that any page conforms to WCAG.
