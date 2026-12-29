# Accessibility check: fragments S01 to S60

I found 87 barriers in 59 of the 60 fragments; only S23 has none. Of these, 60 concern a WCAG A or AA criterion, and 5 of those need checking against material I did not have (marked **To verify**). The other 27 are best practice, and 19 fragments have only best-practice points.

**Fix these first:**
- **S26:** only colour separates the deadly mushrooms from the edible ones.
- **S14:** the embedded video may show the flashing Pokémon scene that is known for causing seizures.
- **S08, S12, S16, S27, S57:** these links and buttons have no name, so a screen reader user cannot tell what they do.
- **S47, S59:** form fields have no label connected to them.
- **S54:** the error message is almost invisible (1.24:1), and the form does not say which fields are wrong.

I checked the code against WCAG 2.2, levels A and AA. Each barrier starts with its level:
- **[C]** blocks a task for some users.
- **[M]** makes a task hard.
- **[m]** is a smaller barrier.
- **[BP]** is best practice: it breaks no A or AA criterion, and the criterion shown is only the nearest related one.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | [BP] A data table sits inside a cell of another data table. Screen reader users can lose track of which table and which "Item / Cost" headers they are in. | Best practice (related: 1.3.1) | Move the holiday costs to a separate table with its own `<caption>`, or make them ordinary rows of one table. |
| S02 | [m] `lang="frrr"` is not a valid language code, so the French may be read with English pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | [M] The word "Pizza" exists only in CSS. It is lost when styles are off, and some assistive technology may miss it. | 1.3.1 Info and Relationships (A) | Put "Pizza" in the HTML: `<p>My favourite food is pizza</p>`. |
| S04 | [BP] "Click here" says nothing when links are read out of context, for example in a list of links. The rest of the sentence gives the purpose, so 2.4.4 is met. | Best practice (related: 2.4.4; 2.4.9, AAA) | Link the meaningful words: `Find out more about <a href="rockies.html">the Rocky Mountains</a>`. |
| S05 | [M] A word is drawn in ASCII art with no text alternative. A screen reader reads out the punctuation marks. | 1.1.1 Non-text Content (A) | Use real text styled with CSS. Or put the drawing in an element with `role="img"` and an `aria-label` that gives the full message. |
| S06 | [M] The video has no captions track. | 1.2.2 Captions (Prerecorded) (A) | Add `<track kind="captions" srclang="en" src="…">` with accurate captions, unless they are already part of the picture. |
| S06 | [M] No audio description or other alternative is provided for what is only shown on screen. | 1.2.3 (A), 1.2.5 Audio Description (AA) | Provide a described version, unless the soundtrack already conveys everything. A full transcript helps too, but meets only 1.2.3. |
| S06 | [m] Nothing identifies the video. | 1.1.1 Non-text Content (A) | Add a heading or visible title, and link it to the video with `aria-labelledby`. |
| S07 | [BP] Three related links are separated only by spaces. They are not marked up as a group, and their number is not announced. | Best practice (related: 1.3.1) | Put them in a `<ul>`. If they are navigation, wrap it in `<nav aria-label="…">`. |
| S08 | [C] The image button has an empty `alt`, so it has no name. | 1.1.1 Non-text Content (A), 4.1.2 Name, Role, Value (A) | Describe the action: `alt="Submit"`, or something more exact such as `alt="Send application"`. |
| S09 | [M] "Press me!" does not say what will happen, and there is no context to explain it. | 2.4.4 Link Purpose (In Context) (A) | Name the action, for example "Show greeting". |
| S09 | [BP] A `javascript:` link performs an action but is announced as a link. It also fails without JavaScript. | Best practice (related: 4.1.2) | Use `<button type="button">` with a script event handler. |
| S10 | [M] Each row has two header cells (road and junction), and no header has a `scope`. Screen readers may connect the figures with the wrong headers. | 1.3.1 Info and Relationships (A) | Add `scope="col"` to the top headers and `scope="row"` to the road and junction headers. |
| S11 | [M] The audio has no transcript. | 1.2.1 Audio-only and Video-only (Prerecorded) (A) | Put a transcript on the page or link to it next to the player. |
| S11 | [m] Nothing identifies the recording. | 1.1.1 Non-text Content (A) | Add a visible title and link it to the player with `aria-labelledby`. |
| S12 | [C] The link is empty. It can receive keyboard focus but has no name and nothing to see. | 2.4.4 Link Purpose (In Context) (A), 4.1.2 Name, Role, Value (A) | Add text such as "Google", or remove the link. |
| S13 | [M] The button's `alt="click"` does not say what the button does. | 1.1.1 Non-text Content (A) | Use the action, for example `alt="Submit"`. Match any words shown in the image. |
| S14 | [C] The title points to the Pokémon scene known for causing seizures through rapid flashing. **To verify:** I could not view the video. | 2.3.1 Three Flashes or Below Threshold (A) | Test it with a flash analysis tool. If it fails, remove it or use a version with the flashing reduced. A warning alone is not enough. |
| S14 | [M] **To verify:** the code cannot show whether the video has captions and audio description. | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Check on YouTube. Add corrected captions, not only automatic ones, and a description where needed. |
| S15 | [M] The single-letter links are very small and close together. With default browser styles (my estimate), many are under 24 px wide and their centres are less than 24 px apart. | 2.5.8 Target Size (Minimum) (AA) | Give each link at least 24 × 24 CSS px, using padding or `min-width` and `min-height`. |
| S15 | [M] A link named only "a" or "b" does not say where it goes, and nothing introduces the set. | 2.4.4 Link Purpose (In Context) (A) | Add a heading such as "A to Z of topics", and fuller names such as "Topics starting with A" (extra words can be visually hidden). |
| S15 | [BP] The 26 links are not a list, and keyboard users must tab through all of them. | Best practice (related: 1.3.1, 2.4.1) | Use a `<ul>` inside `<nav aria-label="A to Z">`, with a skip link before it. |
| S16 | [C] The image button has no `alt`. A screen reader may announce only a generic name or the file name. | 1.1.1 Non-text Content (A), 4.1.2 Name, Role, Value (A) | Add an `alt` that names the action, such as `alt="Submit"`. |
| S17 | [M] A whole table sits inside a header cell (`<th>`). All its content becomes the row header for "£609.98". | 1.3.1 Info and Relationships (A) | Keep only "Holiday" in the `<th scope="row">`. Move the cost breakdown to a separate captioned table. |
| S18 | [M] "Read more" does not say what it is about. The topic is only in the separate heading and paragraph. | 2.4.4 Link Purpose (In Context) (A) | Use "Read more about polar bears". |
| S19 | [M] The image has an empty `alt`, so screen readers skip it. The file name suggests the BBC logo, which carries meaning. | 1.1.1 Non-text Content (A) | Use `alt="BBC"`. Keep `alt=""` only if the image is decorative or "BBC" is written beside it. |
| S20 | [M] "about football" is hidden with `display:none`, which also hides it from screen readers. Everyone gets only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or use a visually-hidden class that keeps it available to screen readers. |
| S21 | [BP] The image and the text are two separate links to the same page. "Red Panda" is announced twice, and keyboard users get an extra stop. | Best practice (related: 1.1.1, 2.4.4) | Put the image and text in one link, and give the image `alt=""`. |
| S22 | [M] The message says there are errors but not which fields are wrong or what the errors are. | 3.3.1 Error Identification (A) | List each error in the summary with a link to its field. Repeat the message beside the field, using `aria-describedby` and `aria-invalid="true"`. |
| S22 | [M] There is no advice on how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter your date of birth, like 27 3 1985". |
| S22 | [M] The date of birth field does not show the expected format. | 3.3.2 Labels or Instructions (A) | Add a visible example, linked with `aria-describedby`, or use labelled day, month and year fields. |
| S22 | [M] The fields for personal details do not state their purpose, so browsers cannot reliably fill them in. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="given-name"`, `"family-name"` and `"bday"`. |
| S23 | none found | – | – |
| S24 | [M] Floats change the order on screen to First, Third, Second. The keyboard and screen reader order is First, Second, Third. | 2.4.3 Focus Order (A), 1.3.2 Meaningful Sequence (A) | Put the links in the HTML in the order they appear. Use flexbox with `margin-left: auto` to push the last one right. |
| S25 | [M] The list is made with typed asterisks and `<br>`, so it is not announced as a list. | 1.3.1 Info and Relationships (A) | Use `<ul>` with one `<li>` per fruit. |
| S26 | [C] Only red or green text shows which mushrooms are deadly. People who are colour-blind or use a screen reader cannot tell. The two colours also have almost the same brightness (1.12:1). | 1.4.1 Use of Color (A), 1.3.1 Info and Relationships (A) | Make two lists with the headings "Safe to eat" and "Poisonous: do not eat". Colour can stay as an extra cue. |
| S26 | [M] The instructions refer to "green" and "red" mushrooms, so they rely on seeing colour. | 1.3.3 Sensory Characteristics (A) | Refer to the named lists instead of the colours. |
| S27 | [C] The link contains only an image with an empty `alt`, so the link has no name. | 1.1.1 (A), 2.4.4 (A), 4.1.2 (A) | Use `alt="BBC homepage"`. |
| S28 | [M] "about rugby" is hidden with `visibility:hidden`, which also hides it from screen readers. It leaves only "Read more" and a blank gap. | 2.4.4 Link Purpose (In Context) (A) | Show the full text, or use a visually-hidden class. |
| S29 | [m] The French sentence is not marked as French, so it may be read with English pronunciation. | 3.1.2 Language of Parts (AA) | Wrap it: `<span lang="fr">Allons, Madame plaisante!</span>`. |
| S30 | [C] The help text opens only on mouse hover. The "?" is a `<span>` that cannot receive focus, so keyboard users cannot open it, and touch users may not be able to. | 2.1.1 Keyboard (A) | Best: show the help all the time as hint text under the label. Otherwise use a real `<button>` that opens and closes it. |
| S30 | [M] The help disappears when the pointer moves from "?" towards it, and it cannot be dismissed without moving the pointer. | 1.4.13 Content on Hover or Focus (AA) | Always-visible hint text removes the problem. Otherwise let the pointer move over the help, and close it with Esc. |
| S30 | [M] The help is not connected to the field, and the stray "?" becomes part of the field's name. | 1.3.1 Info and Relationships (A) | Move both out of the `<label>`, and link the hint with `aria-describedby`. |
| S31 | [M] Two fields have the same label, "Name", so users cannot tell what goes in each. | 2.4.6 Headings and Labels (AA), 3.3.2 Labels or Instructions (A) | Use distinct labels, such as "First name" and "Last name". If they ask for the user's own name, add matching `autocomplete` values (1.3.5). |
| S32 | [M] The image has no `alt`. Screen readers may read out the file name. | 1.1.1 Non-text Content (A) | Add `alt="BBC"` if it is the logo, or `alt=""` if it is decorative. |
| S33 | [M] The hint is not connected to the field. Screen reader users who move straight to the field will miss it. | 1.3.1 Info and Relationships (A) | Give the hint an `id`, and add `aria-describedby` with that `id` to the input. |
| S34 | [BP] The text is dense and legalistic. "CARE", "AIDS" and "HIV" are not expanded, and one law appears under two names ("CARE Act" and "Ryan White Act"). | Best practice (related: 3.1.4 and 3.1.5, both AAA) | Use shorter sentences and plain words, explain abbreviations at first use, and keep to one name for the law. |
| S34 | [BP] Several topics run together in one block with no paragraph or heading markup. | Best practice (related: 1.3.1) | Use a `<p>` for each topic, with a heading or list for Title I and Title II. |
| S35 | [M] The link looks exactly like the text around it: same black, same bold, no underline until hover. | 1.4.1 Use of Color (A) | Underline the link at all times. |
| S36 | [BP] The paragraph is empty. Some screen readers may stop on it or announce a blank. | Best practice (related: 1.3.1) | Remove it, and use CSS margins for spacing. |
| S37 | [BP] The table has headers but no data, and nothing explains why. | Best practice (related: 1.3.1) | Add the data rows, or replace the table with a message such as "No results". |
| S38 | [BP] Two elements share `id="n1"`. Labels, skip links and ARIA references to it can reach the wrong one. | Best practice (formerly 4.1.1 Parsing, removed in WCAG 2.2) | Give each element a unique `id`. |
| S38 | [M] The two navigation areas are plain `<div>`s, so screen reader users cannot find them or jump to them as navigation. | 1.3.1 Info and Relationships (A) | Use `<nav aria-label="Global">` and `<nav aria-label="Page">`. |
| S39 | [M] The `alt` says "Twitter", but the file name points to the BBC logo. **To verify** against the image. | 1.1.1 Non-text Content (A) | If it is the BBC logo, use `alt="BBC"`. |
| S40 | [BP] The link opens a video file with no warning of the format, size or length. | Best practice (related: 2.4.4) | Say so in the link: "Watch the interview (MOV video, 5 minutes, 40 MB)", with the real values. |
| S40 | [M] No captions, transcript or description are offered beside the link. **To verify** in the video file. | 1.2.2 (A), 1.2.3 (A), 1.2.5 (AA) | Add captions, plus audio description where needed. Link to a transcript next to the video. |
| S41 | [BP] There is a closing `</span>` with no opening tag. Browsers ignore it, but it may mean that some markup, such as a language or style, was lost. | Best practice (formerly 4.1.1 Parsing, removed in WCAG 2.2) | Delete the stray tag, or restore the missing `<span>`. |
| S42 | [BP] The link opens a bare image file with no warning. The image has no text alternative there, and "bat" could mean the animal or the sports bat. | Best practice (related: 2.4.4, 1.1.1) | Show the image in the page with a descriptive `alt`, or write "Photo of a … bat (JPG)". |
| S43 | [BP] The top-left header cell is empty, so the column of names has no heading. | Best practice (related: 1.3.1) | Use `<th scope="col">Name</th>`. |
| S44 | [BP] The `title` ("BBC homepage") differs from the `alt` ("BBC"). Keyboard and touch users will usually not see it, and it suggests a link where there is none. | Best practice (related: 1.1.1) | Remove the `title`. If the logo should be a link, wrap it in one and use `alt="BBC homepage"`. |
| S45 | [BP] There are headers across the top and down the side, but no `scope` to show their direction. Most screen readers will guess correctly. | Best practice (related: 1.3.1) | Add `scope="col"` to the days and `scope="row"` to the times. |
| S46 | [BP] Plain text can receive keyboard focus although it does nothing. This adds a useless stop. | Best practice (related: 2.4.3) | Remove `tabindex="0"`. |
| S47 | [C] The second and third fields have no label in the code, so a screen reader announces only "edit text". | 1.3.1 (A), 4.1.2 Name, Role, Value (A) | Give each field its own `<label>`: Day, Month, Year. |
| S47 | [M] Nothing on screen says which box is for the day, month or year. | 3.3.2 Labels or Instructions (A) | Make the three labels visible, and add an example date. |
| S47 | [M] The question is connected only to the first box, not to the group. | 1.3.1 Info and Relationships (A) | Put the fields in a `<fieldset>` with the question as the `<legend>`. |
| S48 | [BP] Two links have the same text, "Lions", but go to different sites. | Best practice (related: 2.4.4; 2.4.9, AAA) | Make them distinct, for example "Lions (Wikipedia)" and "African lions (National Geographic)". |
| S49 | [M] "Do something" does not say what the link does. | 2.4.4 Link Purpose (In Context) (A) | Name the real action or destination. |
| S49 | [BP] `href="#"` goes nowhere useful. If a script runs an action here, the control is announced as a link when it is really a button. | Best practice (related: 4.1.2) | Use `<button type="button">` for an action, or a real URL for a link. |
| S50 | [BP] The Arabic text has a language but no direction. Alignment, punctuation and any mixed-in English or numbers can end up in the wrong place. | Best practice (related: 1.3.2) | Add `dir="rtl"`: `<p lang="ar" dir="rtl">`. |
| S51 | [BP] The `alt` repeats the text beside it, so the link is announced as "Red Panda Red Panda". | Best practice (related: 1.1.1) | Use `alt=""` on the image, as the text already names the link. |
| S52 | [BP] The link goes to a new page but is announced as a button. Users will expect the Space key to work, and on a link it does not. | Best practice (related: 4.1.2, 2.1.1) | Remove `role="button"` and keep the button look. If the role must stay, add a script for the Space key. |
| S53 | [M] The steps are in reverse order in the code. The screen shows Cleanse, Exfoliate, Moisturise, but a screen reader reads Moisturise, Exfoliate, Cleanse. | 1.3.2 Meaningful Sequence (A) | Put the steps in the right order in the HTML, and lay them out with flexbox or grid. |
| S53 | [M] The numbered process is made of plain `<div>`s, so the steps are not announced as a sequence. | 1.3.1 Info and Relationships (A) | Use an `<ol>` with three `<li>`s. |
| S54 | [M] The error message is white on pale pink (#FFFFFF on #FAE1E1), a contrast of 1.24:1. It needs 4.5:1. | 1.4.3 Contrast (Minimum) (AA) | Use dark text, such as #0B0C0C, on the pink. |
| S54 | [C] The message does not say which fields are wrong or why. | 3.3.1 Error Identification (A) | List each error with a link to its field. Repeat it in text beside the field, using `aria-describedby` and `aria-invalid="true"`. |
| S54 | [M] Only a different border colour marks the two fields that seem to be wrong. | 1.4.1 Use of Color (A) | Add an error text and an icon or thicker border to each of these fields. |
| S54 | [M] That border is pale pink (#FAE1E1), 1.24:1 against a white page. It needs 3:1, so the edges of the fields almost disappear. | 1.4.11 Non-text Contrast (AA) | Use a darker border, such as #DF3034 (4.56:1 on white). |
| S54 | [M] There is no advice on how to correct the errors. | 3.3.3 Error Suggestion (AA) | Say what to do, for example "Enter the claimant's surname". |
| S54 | [M] The date of birth field does not show the expected format. | 3.3.2 Labels or Instructions (A) | Add a visible example, linked with `aria-describedby`, or use labelled day, month and year fields. |
| S54 | [M] If the claimant is the person filling in the form, the fields do not state their purpose. **To verify:** this does not apply if someone else fills it in. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="given-name"`, `"family-name"` and `"bday"` in that case. |
| S55 | [BP] A table is used for page layout. Some screen readers may announce rows and columns that mean nothing, and the layout adapts badly to small screens. | Best practice (related: 1.3.1, 1.4.10) | Use CSS grid or flexbox. As a stopgap, add `role="presentation"` to the table. |
| S55 | [BP] The menu and main content are not marked as page regions, so users cannot jump between them. | Best practice (related: 1.3.1, 2.4.1) | Put the menu in `<nav>` and the content in `<main>`. |
| S56 | [BP] The link opens a new tab without warning. This can confuse people, and the Back button stops working. | Best practice (related: 3.2.5, AAA) | Remove `target="_blank"`, or write "Twitter (opens in new tab)". |
| S57 | [C] The button is empty: it has no name and nothing to see. | 4.1.2 Name, Role, Value (A) | Add text that names the action, or an `aria-label` if it shows only an icon. |
| S58 | [M] Only the full stop is a link. It is almost impossible to see or click, and its name says nothing. | 2.4.4 Link Purpose (In Context) (A) | Link the words: `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | [C] The labels are not connected to the checkboxes. A screen reader announces three unnamed checkboxes, and clicking a label does nothing. | 1.3.1 (A), 4.1.2 Name, Role, Value (A) | Add a matching `for` to each label: `for="n2"`, `for="n3"`, `for="n1"`. |
| S59 | [BP] Each label comes before its checkbox, and all run on in one line. It is easy to tick the wrong box, above all when zoomed in. | Best practice (related: 1.3.1, 3.3.2) | Put each checkbox before its label, with one pair per line. |
| S60 | [M] "Date of issue" is a second label for the Day field only. For Month and Year, a screen reader does not say which date is meant. | 1.3.1 Info and Relationships (A) | Use `<fieldset>` with `<legend>Date of issue</legend>`, and keep the Day, Month and Year labels. |

**What this check cannot tell you**
- Without the images, videos and whole pages, I could not check image content, heading levels, page titles, page language or keyboard focus styles.
- Contrast figures assume a white page wherever the code sets no background.
- "None found" means that the code shows no barrier. It does not mean that the page conforms to WCAG.
- Test the fixed pages with a keyboard, at 200% and 400% zoom, and with a screen reader, ideally with people who use one.
