I checked the code against WCAG 2.2. Three labels in the criterion column show how firm each finding is:

- **No label:** a failure of the criterion that is visible in the code.
- **Check:** it depends on an image, a recording or page context that I can't see.
- **Best practice:** a real obstacle or annoyance for some users, but not a clear WCAG A/AA failure.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | A data table is nested inside a cell of another table. Screen reader users lose track of which table and headers they are in. | 1.3.1 Info and Relationships (A) | Use one flat table with rows for the holiday items and a subtotal, or two separate tables with captions. |
| S02 | `lang="frrr"` is not a valid language code, so the French is read with English pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | The word "Pizza" exists only in CSS. It is lost when styles are off and may not be read out. | 1.3.1 Info and Relationships (A) | Put "Pizza" in the HTML. |
| S04 | "Click here" means nothing when links are read out of context. The rest of the sentence does explain it, so 2.4.4 (A) is met. | 2.4.9 Link Purpose (Link Only) (AAA) | Link the meaningful words: `<a href="rockies.html">More information on the Rocky Mountains</a>`. |
| S05 | The word "Art" is drawn in ASCII characters. Screen readers read a string of punctuation. | 1.1.1 Non-text Content (A) | Use real text, or wrap the drawing in an element with `role="img"` and `aria-label="Your art goes here"`. |
| S06 | The video has no captions track. | 1.2.2 Captions (Prerecorded) (A). Check: captions may be burned in. | Add `<track kind="captions" srclang="en" src="…">`. |
| S06 | There is no audio description or text alternative for what is only shown visually. | 1.2.3 (A) and 1.2.5 Audio Description (AA). Check: not needed if the speech covers everything. | Add an audio-described version, and link a full transcript. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no accessible name. | 1.1.1 Non-text Content (A); 4.1.2 Name, Role, Value (A) | Give the action: `alt="Submit"`, or something more specific such as `alt="Send application"`. |
| S09 | "Press me!" does not say what will happen. | 2.4.4 Link Purpose (In Context) (A). Check: nearby text may explain it. | Name the action, for example "Show greeting". |
| S09 | A link runs a script instead of going somewhere. It is announced as a link, and does nothing without JavaScript. | Best practice (related to 4.1.2) | Use `<button type="button">` with an event handler. |
| S10 | Each row has two header cells (road and junction) but no `scope`, so some screen readers may not link both headers to the figures. | 1.3.1 Info and Relationships (A). Check: support varies. | Add `scope="col"` to the top headers and `scope="row"` to the road and junction headers. |
| S11 | The audio has no transcript. | 1.2.1 Audio-only and Video-only (Prerecorded) (A). Check: a transcript may be elsewhere on the page. | Put a transcript next to the player or link to one. |
| S12 | The link is empty. It can take keyboard focus but has no name and nothing visible. | 2.4.4 Link Purpose (A); 4.1.2 Name, Role, Value (A) | Add link text such as "Google", or remove the link. |
| S13 | `alt="click"` does not say what the image button does. | 1.1.1 Non-text Content (A); 2.4.6 Headings and Labels (AA) | Give the action: `alt="Submit"`. |
| S14 | The title suggests the withdrawn Pokémon scene known for triggering seizures. Flashing content may cause seizures. | 2.3.1 Three Flashes or Below Threshold (A). Check: test the video. | Remove it, or use an edited version without the flashes. A warning alone is not enough. |
| S14 | The embedded video may lack captions or have only automatic ones. | 1.2.2 Captions (Prerecorded) (A). Check. | Add accurate captions, or choose a captioned version. |
| S15 | The one-letter links are tiny and close together, so they are hard to hit. | 2.5.8 Target Size (Minimum) (AA). Check: unstyled browser-default sizes may be exempt. | Make each target at least 24 by 24 CSS px, with padding. |
| S15 | The 26 links are not marked up as a group, and a single letter gives little idea of the destination. | Best practice (related to 1.3.1 and 2.4.4) | Use a list inside `<nav aria-label="A to Z index">`. |
| S16 | The image button has no `alt`. Screen readers may read the file name or a default word. | 1.1.1 Non-text Content (A); 4.1.2 Name, Role, Value (A) | Add `alt="Submit"` or the specific action. |
| S17 | A whole table is nested inside a header cell, so the header for £609.98 is the entire inner table. | 1.3.1 Info and Relationships (A) | Keep only "Holiday" in the `<th>`, and move the breakdown to rows or a separate table. |
| S18 | "Read more" does not say what about. The link is outside the paragraph, so its context is not tied to it in code. | 2.4.4 Link Purpose (In Context) (A) | Use "Read more about polar bears". |
| S19 | An empty `alt` hides the image. The file name suggests the BBC logo, which carries meaning. | 1.1.1 Non-text Content (A). Check: correct if the image is purely decorative. | Use `alt="BBC"` if it identifies the BBC. |
| S20 | `display:none` hides "about football" from screen readers too, so everyone gets only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the text, or use a visually-hidden class that keeps it available to screen readers. |
| S21 | The image and the text are two adjacent links to the same page. The name is announced twice and there is an extra tab stop. | Best practice (related to 1.1.1 and 2.4.4) | Put both in one link and use `alt=""` on the image. |
| S22 | The message says there are errors but not which fields are wrong or why. | 3.3.1 Error Identification (A) | List each error with a link to its field. Add a message at the field, tied to it with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | The date of birth field does not say which format is expected. | 3.3.2 Labels or Instructions (A) | Add a hint such as "For example, 31 3 1980", tied to the field, or use separate day, month and year fields. |
| S22 | Fields about the user have no `autocomplete` values. | 1.3.5 Identify Input Purpose (AA). Check: applies if the user enters their own details. | Add `given-name`, `family-name` and `bday`. |
| S23 | none found | – | – |
| S24 | The floats show the links as First, Third, Second, but keyboard and reading order is First, Second, Third. Focus jumps to the far right and back. | 2.4.3 Focus Order (A). Check: a failure if the order affects use or meaning. | Put the links in the HTML in the order they are shown, and lay them out without reordering. |
| S25 | The list is made with asterisks and line breaks, so it is not announced as a list. | 1.3.1 Info and Relationships (A) | Use `<ul>` and `<li>`. |
| S26 | Only colour shows which mushrooms are deadly. People who are colour blind or use a screen reader cannot tell. | 1.4.1 Use of Color (A); 1.3.1 Info and Relationships (A) | Say it in text: two lists headed "Safe to eat" and "Poisonous", or a word after each name. |
| S27 | The only content of the link is an image with an empty `alt`, so the link has no name. | 1.1.1 (A); 2.4.4 (A); 4.1.2 (A) | Use `alt="BBC homepage"`. |
| S28 | `visibility:hidden` hides "about rugby" from screen readers too, so everyone gets only "Read more". | 2.4.4 Link Purpose (In Context) (A) | Show the text, or use a visually-hidden class. |
| S29 | The French sentence is not marked as French, so it is read with English pronunciation. | 3.1.2 Language of Parts (AA) | Wrap it in `<span lang="fr">`. |
| S30 | The help appears only on mouse hover. Keyboard users cannot open it, and touch users may not be able to. | 2.1.1 Keyboard (A) | Show the hint as permanent text under the label. Otherwise use a real `<button>` that opens it. |
| S30 | The help cannot be closed without moving the mouse, and it vanishes when the pointer moves onto it. | 1.4.13 Content on Hover or Focus (AA) | Permanent text solves this. Otherwise allow Escape to close it and keep it open while hovered. |
| S30 | Screen readers get only a stray "?" in the field name, with no control role and no access to the hidden hint. | 1.3.1 (A); 4.1.2 (A) | Take the "?" out of the label, and tie the hint to the input with `aria-describedby`. |
| S31 | Two different fields are both labelled "Name", so users cannot tell them apart. | 2.4.6 Headings and Labels (AA); 3.3.2 Labels or Instructions (A) | Use distinct labels such as "First name" and "Last name". |
| S32 | The image has no `alt`. Screen readers may read the file name. | 1.1.1 Non-text Content (A) | Add `alt="BBC"` if it is the logo, or `alt=""` if it is decorative. |
| S33 | The hint and example are not tied to the field, so screen reader users moving between fields may miss them. | 1.3.1 Info and Relationships (A) | Give the hint an `id` and reference it with `aria-describedby` on the input. |
| S34 | The text is dense, with long legal sentences that are hard for many people to read. | 3.1.5 Reading Level (AAA) | Add a plain-language summary, shorten the sentences and use a list for the services. |
| S34 | CARE, AIDS and HIV are not expanded. | 3.1.4 Abbreviations (AAA) | Write each out at first use. |
| S35 | The link looks exactly like the surrounding bold black text until hovered over. | 1.4.1 Use of Color (A), the closest match | Underline the link at all times. |
| S36 | none found | – | – |
| S37 | The table has headers but no data. Screen readers announce a table with nothing in it and no explanation. | Best practice (related to 1.3.1) | Leave the table out until there is data, or show a message such as "No results". |
| S38 | Two elements share `id="n1"`. Any skip link, label or ARIA reference to it can only reach the first. | Best practice (4.1.1 Parsing in WCAG 2.0/2.1; removed in 2.2) | Make each `id` unique. |
| S38 | The areas called "global nav" and "page nav" are plain `<div>`s, so they are not exposed as navigation. | 1.3.1 Info and Relationships (A). Check: applies if they hold real navigation. | Use `<nav aria-label="Global">` and `<nav aria-label="Page">`. |
| S39 | `alt="Twitter"` does not match the image, which by its file name is the BBC logo. | 1.1.1 Non-text Content (A). Check against the image. | Use `alt="BBC"`. |
| S40 | The link goes straight to a video file, with no sign of captions, a transcript or audio description. | 1.2.2 (A); 1.2.3 (A); 1.2.5 (AA). Check the file. | Caption the video, link a transcript next to it, and describe important visuals. |
| S40 | Nothing warns that the link opens a video file in a format some devices cannot play. | Best practice | Give type and size, such as "Watch the interview (video, MOV, 40 MB)", or embed an accessible player. |
| S41 | none found | – | – |
| S42 | The link text "bat" does not say that it opens a picture, or which kind of bat. | 2.4.4 Link Purpose (In Context) (A). Check: nearby text may explain it. | Use "Photo of my favourite bat", or show the image on the page with `alt` text. |
| S43 | none found | – | – |
| S44 | The `title` "BBC homepage" differs from the `alt` "BBC". It suggests a link that isn't there, and keyboard and touch users cannot see it. | Best practice (related to 1.1.1) | Remove the `title`. If the image should link to the homepage, make it a link with `alt="BBC homepage"`. |
| S45 | none found | – | – |
| S46 | Plain text can take keyboard focus although it does nothing. This adds a pointless tab stop. | Best practice (related to 2.4.3) | Remove `tabindex="0"`. |
| S47 | The second and third fields have no label. | 1.3.1 (A); 3.3.2 (A); 4.1.2 (A) | Give every field its own visible label: Day, Month, Year. |
| S47 | The question is tied only to the first field, so the three fields are not presented as one date. | 1.3.1 Info and Relationships (A) | Wrap them in a `<fieldset>` with the legend "Your child's date of birth". |
| S48 | Two links have the same text, "Lions", but go to different sites. | 2.4.9 Link Purpose (Link Only) (AAA); arguably also 2.4.4 (A) | Use distinct text, such as "Lions on Wikipedia" and "African lions at National Geographic". |
| S49 | "Do something" goes to `#`. It is announced as a link but has no destination, and may jump to the top of the page. | Best practice (related to 4.1.2) | Use a `<button>` for an action or a real URL for navigation, and name what it does. |
| S50 | The Arabic text has no right-to-left direction, so alignment, punctuation and mixed content can come out wrong. | Best practice (related to 1.3.2) | Add `dir="rtl"`. |
| S51 | The image `alt` repeats the link text, so "Red Panda" is announced twice. | Best practice (related to 1.1.1) | Use `alt=""`, since the text already names the link. |
| S52 | A link to another page is announced as a button. The Space key, which users expect to work on a button, only scrolls the page. | Best practice (related to 4.1.2) | Remove `role="button"` and keep the styling. If it submits something, use a real `<button>`. |
| S53 | The steps show as Cleanse, Exfoliate, Moisturise but are read out in reverse. | 1.3.2 Meaningful Sequence (A) | Put them in the correct order in the HTML and use flexbox or grid without reversing. |
| S53 | The three steps are not marked up as a sequence. | 1.3.1 Info and Relationships (A) | Use `<ol>` and `<li>`. |
| S54 | The error message is white on pale pink, with a contrast of 1.24:1 (4.5:1 needed). | 1.4.3 Contrast (Minimum) (AA) | Use dark text. Black on this pink is 16.9:1. |
| S54 | The message does not say which fields are wrong or why. | 3.3.1 Error Identification (A) | List each error with a link to its field, add text at the field, and set `aria-invalid` and `aria-describedby`. |
| S54 | Two fields seem to be marked as wrong only by a pale pink border, with a contrast of 1.24:1 on white (3:1 needed). | 1.4.1 Use of Color (A); 1.4.11 Non-text Contrast (AA) | Use a thicker dark red border together with an error message in text. |
| S54 | The date of birth field does not say which format is expected. | 3.3.2 Labels or Instructions (A) | Add an example tied to the field, or use separate day, month and year fields. |
| S55 | A table is used for page layout. It may be announced as a data table, and its columns adapt poorly to zoom and small screens. | Best practice (related to 1.3.1 and 1.4.10) | Use CSS grid or flexbox, with `<nav>` and `<main>`. As a stopgap, add `role="presentation"` to the table. |
| S56 | The link opens a new tab without warning, which can disorient users and breaks the Back button. | 3.2.5 Change on Request (AAA) | Remove `target="_blank"`, or add "(opens in new tab)" to the link text. |
| S57 | The button is empty and has no name. | 4.1.2 Name, Role, Value (A) | Add text that states the action, or remove the button. |
| S58 | Only the full stop is linked. It is almost impossible to see or hit, and a screen reader may announce just "link". | 2.4.4 Link Purpose (A); 4.1.2 Name, Role, Value (A) | Link the words: `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | The labels are not tied to the checkboxes. The boxes have no name, and clicking a label does not tick its box. | 1.3.1 (A); 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. |
| S60 | "Date of issue" is a second label on the Day field only. Month and Year are not linked to the question, and two labels on one field are read inconsistently. | 1.3.1 Info and Relationships (A) | Replace the first label with a `<fieldset>` and `<legend>Date of issue</legend>`. |

**Fix these first:** S14 (possible seizure risk) and S26 (deadly mushrooms shown only by colour). Then take the controls that some people cannot identify or use: S08, S12, S16, S27, S30, S47, S57, S58 and S59.

**Tidying, not barriers**, in some of the "none found" fragments:
- **S07:** a list would help if these links are a menu.
- **S23:** `role="navigation"` is redundant on `<nav>`.
- **S36:** remove the empty paragraph and use CSS for spacing.
- **S41:** remove the stray `</span>`.
- **S43:** the empty top-left header could say "Name".
- **S45:** adding `scope` would make the headers more robust.

**Limits:** I read the code only. I did not see the images, play the media or test with a screen reader. Contrast on the page itself assumes a white background. Page-level points such as page language, title and heading order can't be judged from fragments.
