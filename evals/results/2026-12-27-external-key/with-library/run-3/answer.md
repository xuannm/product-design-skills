I checked the code of all 60 fragments against WCAG 2.2, levels A and AA. I did not have the images, videos or full pages.

- **AAA** marks a real barrier that fails only a level AAA criterion.
- **Check** marks a finding that depends on something I could not see.

**Fix first:**
- **S26:** colour alone tells people which mushrooms are deadly.
- **S14:** the title suggests a video that may contain dangerous flashing.
- **S30:** the help text cannot be reached by keyboard.
- **S08, S12, S16, S27, S57:** these controls have no name.
- **S47, S59:** these fields have no usable label.

| Fragment | Barrier | WCAG criterion | Fix |
|---|---|---|---|
| S01 | none found | – | – |
| S02 | `lang="frrr"` is not a valid language code, so a screen reader will not switch to French pronunciation. | 3.1.2 Language of Parts (AA) | Use `lang="fr"`. |
| S03 | The word "Pizza" exists only in CSS. It is lost when styles are off or replaced, and some assistive technology may miss it. | 1.3.1 Info and Relationships (A) | Put "Pizza" in the HTML text. |
| S04 | The link text "Click here" means nothing in a list of links. The rest of the sentence explains it, so 2.4.4 (A) passes. | 2.4.9 Link Purpose (Link Only) (AAA) | `<a href="rockies.html">More information on the Rocky Mountains</a>` |
| S05 | A word is drawn in ASCII art with no text alternative. A screen reader reads out punctuation. | 1.1.1 Non-text Content (A) | Use real text, or wrap the art in an element with `role="img"` and an `aria-label` giving the word. |
| S06 | The video has no captions track. **Check** that captions are not burned into the picture. | 1.2.2 Captions (Prerecorded) (A) | Add `<track kind="captions" srclang="en" label="English" src="…">`. |
| S06 | There is no audio description or other alternative for what is only shown. **Check** whether the soundtrack already covers it. | 1.2.3 Audio Description or Media Alternative (A); 1.2.5 Audio Description (AA) | Provide an audio-described version, and preferably a full transcript too. A transcript alone meets 1.2.3 but not 1.2.5. |
| S07 | none found | – | – |
| S08 | The image button has an empty `alt`, so it has no name. | 1.1.1 (A); 4.1.2 Name, Role, Value (A) | Describe the action: `alt="Submit"`, or better, `alt="Send application"`. |
| S09 | The link runs a script instead of going somewhere. It is announced as a link but behaves as a button. | 4.1.2 Name, Role, Value (A) | Use `<button type="button">` with a script handler. |
| S09 | "Press me!" does not say what will happen, and nothing around it explains. | 2.4.4 Link Purpose (In Context) (A); 2.4.6 Headings and Labels (AA) once it is a button | Name the action, for example "Show greeting". |
| S10 | none found | – | – |
| S11 | The audio has no transcript. **Check** that there is none elsewhere on the page. | 1.2.1 Audio-only and Video-only (Prerecorded) (A) | Put a transcript next to the player, or link to it. |
| S12 | The link is empty: it can take focus but has no name and nothing visible to click. | 2.4.4 (A); 4.1.2 (A) | Add link text such as "Google", or remove the link. |
| S13 | `alt="click"` does not say what the button does. If the picture shows "Submit", speech users also cannot activate it by the word they see. | 1.1.1 (A); 2.5.3 Label in Name (A), **check** the image | Use the action, matching any words in the image: `alt="Submit"`. |
| S14 | The title "Banned Pokemon scene" suggests the broadcast withdrawn after its flashing images caused seizures. **Check** with a flash analysis tool, not by watching it. | 2.3.1 Three Flashes or Below Threshold (A) | Do not embed it until it is tested. If it fails, remove it or use a version with the flashes reduced. A warning alone is not enough. |
| S15 | The links are single letters set close together. At default browser styles the targets are about 8 px wide with about 4 px between them (estimate). | 2.5.8 Target Size (Minimum) (AA) | Make each target at least 24 × 24 CSS px, or space them to match. |
| S15 | Nothing says what the letters lead to, or that they form one set. | 2.4.4 (A); 1.3.1 (A) | Use a list inside `<nav aria-label="A to Z of …">` and give fuller names, such as "Topics starting with A". If it repeats across pages, add a skip link. |
| S16 | The image button has no `alt`. A screen reader may read the file name or a generic word. | 1.1.1 (A); 4.1.2 (A) | Add `alt` with the action, for example `alt="Submit"`. |
| S17 | A whole table sits inside a header cell. The header for £609.98 becomes "Holiday Item Cost Accommodation £499.99…". | 1.3.1 (A) | Keep only "Holiday" in the `<th>`. Put the breakdown in its own captioned table or in ordinary rows. |
| S18 | "Read more" does not name its subject. Only the separate heading above gives a clue. | 2.4.4 (A), arguable because of the heading; 2.4.9 (AAA) | "Read more about polar bears" |
| S19 | The empty `alt` hides what appears to be a BBC logo. **Check:** it is correct only if the image is decorative or the name is in text beside it. | 1.1.1 (A) | `alt="BBC"` if the logo carries information. |
| S20 | "about football" is hidden with `display:none`, so it is hidden from screen readers too. The link is just "Read more". | 2.4.4 (A) | Show the words, or hide them with a visually-hidden (clipped) class. |
| S21 | none found | – | – |
| S22 | The error message does not say which fields are wrong or why, and no field is marked. | 3.3.1 Error Identification (A); 3.3.3 Error Suggestion (AA) | List each error with a link to its field. Put the message beside the field, link it with `aria-describedby`, and set `aria-invalid="true"`. |
| S22 | Name, surname and date of birth do not state their purpose for autofill. **Check** that the form asks about the user. | 1.3.5 Identify Input Purpose (AA) | Add `autocomplete="given-name"`, `"family-name"` and `"bday"`. |
| S23 | none found | – | – |
| S24 | The floats show the links as First, Third, Second, but focus moves First, Second, Third. | 2.4.3 Focus Order (A); 1.3.2 Meaningful Sequence (A) | Put the HTML in the order shown, or lay the links out so that the visual order matches the HTML. |
| S25 | The list is made with asterisks and line breaks, so it is not announced as a list. | 1.3.1 (A) | Use `<ul>` with `<li>`. |
| S26 | Only red or green text says which mushrooms are deadly. Colour-blind and screen reader users cannot tell. The two colours differ by only 1.1:1. | 1.4.1 Use of Color (A); 1.3.1 (A) | Use two headed lists, "Safe to eat" and "Deadly", or write the status after each name. |
| S27 | The only content of the link is an image with an empty `alt`, so the link has no name. | 1.1.1 (A); 2.4.4 (A); 4.1.2 (A) | `alt="BBC homepage"` |
| S28 | "about rugby" is hidden with `visibility:hidden`, so it is hidden from screen readers too. It also leaves an underlined gap. | 2.4.4 (A) | Show the words, or hide them with a visually-hidden (clipped) class. |
| S29 | The French sentence is not marked as French. | 3.1.2 (AA) | Wrap it in `<span lang="fr">`. |
| S30 | The help appears only when a mouse hovers over a `<span>`. Keyboard users cannot open it, touch may not either, and screen readers do not get the text. | 2.1.1 Keyboard (A); 4.1.2 (A) | Best: show the help as permanent hint text linked with `aria-describedby`. Otherwise use a real `<button>` that opens it. |
| S30 | The tooltip closes when the pointer leaves the "?", so magnifier users cannot move onto it. Esc does not close it. | 1.4.13 Content on Hover or Focus (AA) | Permanent hint text solves this too. Otherwise keep it open while hovered and let Esc close it. |
| S31 | Two fields have the same label, "Name", so nobody can tell what goes in each. | 2.4.6 Headings and Labels (AA); 3.3.2 Labels or Instructions (A) | Use distinct labels, for example "First name" and "Last name". |
| S32 | The image has no `alt`. A screen reader may read the file name. | 1.1.1 (A) | Add `alt="BBC"`, or `alt=""` if it is decorative. |
| S33 | The hint about where to find the number is not linked to the field, so a screen reader user moving by field misses it. | 1.3.1 (A) | Give the hint an `id` and add `aria-describedby` to the input. |
| S34 | The text is dense legal and administrative language with long sentences, unexplained terms and two names for what seems to be one Act. | 3.1.5 Reading Level (AAA); 3.1.4 Abbreviations (AAA) | Add a plain-language summary, split the text into short paragraphs or a list, expand AIDS and HIV once, and use one name for the Act. |
| S35 | The link looks the same as the bold black text around it. The underline appears only on hover. | 1.4.1 Use of Color (A) | Underline the link at all times. |
| S36 | none found | – | – |
| S37 | The table has four headers and no data cells, so the headers describe nothing. | 1.3.1 (A) | Add the data, or leave the table out and say "No results". |
| S38 | none found | – | – |
| S39 | The `alt` says "Twitter", but the file name indicates a BBC logo. **Check** the image. | 1.1.1 (A) | Make the `alt` match the image: `alt="BBC"`. |
| S40 | The link opens a bare video file, and no captions or transcript are offered. **Check** whether the file contains captions. | 1.2.2 (A); also 1.2.3 (A) and 1.2.5 (AA) | Use a player page with captions, audio description where needed and a transcript. Say in the link that it is a video, with its length or size. |
| S41 | none found | – | – |
| S42 | The link opens a bare image file, which cannot carry a text alternative. The link text does not say it is a picture. | 1.1.1 (A); 2.4.4 (A), arguable | Link to a page that shows the image with `alt` text, and write "photo of a bat". |
| S43 | none found | – | – |
| S44 | none found | – | – |
| S45 | none found | – | – |
| S46 | A plain paragraph is a keyboard stop, although there is nothing to do there. | 2.4.3 Focus Order (A), arguable | Remove `tabindex="0"`. Screen readers can read the text without it. |
| S47 | One label serves three fields. The second and third have no name, and the first is announced as if it took the whole date. | 1.3.1 (A); 3.3.2 (A); 4.1.2 (A) | Use a `<fieldset>` with the question as `<legend>`, and label the inputs "Day", "Month" and "Year". |
| S48 | Two links are both called "Lions" but go to different sites, and the text does not say which is which. | 2.4.9 (AAA); 2.4.4 (A), arguable | Name the destination: "Lions on Wikipedia", "African lions at National Geographic". |
| S49 | The link to `#` has no real destination, so it seems to be a button built as a link. **Check** what the script does. | 4.1.2 (A) | Use `<button type="button">` for an action, or a real URL for a link. |
| S50 | none found | – | – |
| S51 | none found | – | – |
| S52 | A link that goes to another page is announced as a button. People will press Space, which does not activate a link. | 4.1.2 (A) | Remove `role="button"`. The visual style can stay. |
| S53 | The steps are shown as Cleanse, Exfoliate, Moisturise, but the HTML order is the reverse, so a screen reader gives the wrong routine. | 1.3.2 Meaningful Sequence (A) | Put the steps in the right order in an `<ol>` and lay them out with flexbox or grid. |
| S54 | The error message is white on pale pink (#FFFFFF on #FAE1E1), 1.24:1. It needs 4.5:1. | 1.4.3 Contrast (Minimum) (AA) | Use dark text. Black on this pink is 16.9:1. |
| S54 | The wrong fields are marked only by a pale pink border, 1.24:1 against white. It is almost invisible and relies on colour alone. | 1.4.1 (A); 1.4.11 Non-text Contrast (AA) | Add an error text and icon at the field, and a border of at least 3:1. The box's red #DF3034 is 4.6:1 on white. |
| S54 | No text says which fields are wrong or how to correct them. | 3.3.1 (A); 3.3.3 (AA) | List each error with a link to its field, link the message with `aria-describedby`, and set `aria-invalid="true"`. |
| S55 | none found | – | – |
| S56 | The link opens a new tab without warning. | 3.2.5 Change on Request (AAA) | Remove `target="_blank"`, or add "(opens in new tab)" to the link text. |
| S57 | The button is empty and has no name. | 4.1.2 (A) | Add visible text, or an `aria-label` if it will show only an icon. |
| S58 | The link is only a full stop. It is nearly invisible, very hard to hit, and may be announced as nothing. | 2.4.4 (A); 4.1.2 (A) | `Visit the <a href="https://www.gov.uk/">GOV.UK website</a>.` |
| S59 | The labels are not connected to the checkboxes. The checkboxes have no name, and clicking a label does nothing. | 1.3.1 (A); 4.1.2 (A) | Add `for="n2"`, `for="n3"` and `for="n1"` to the matching labels. Put each checkbox before its label, one per line. |
| S60 | "Date of issue" is tied only to the first field. That field has two labels, while "Month" and "Year" are announced without the question. | 1.3.1 (A) | Use a `<fieldset>` with `<legend>Date of issue</legend>`, and keep one label per field. |

## Worth improving, but not WCAG failures
- **S01:** separate the nested table, or give it a caption. It is hard to follow by ear.
- **S07:** mark the links up as a list if they are navigation.
- **S10, S45:** add `scope="col"` and `scope="row"`. This matters most in S10, which has two header columns.
- **S21:** merge the picture and text into one link with `alt=""`. It now gives two stops for one destination.
- **S51:** use `alt=""`, because "Red Panda" is read twice.
- **S36:** remove the empty paragraph and use CSS for spacing.
- **S38, S41:** fix the duplicate `id` and the stray `</span>`. WCAG 2.2 no longer has the parsing criterion (4.1.1), but a duplicate `id` breaks any label or script that uses it.
- **S43:** use `<td>` for the empty corner cell, or give it a heading such as "Name".
- **S44:** remove the `title`. It repeats the `alt`, and "homepage" is misleading because the image is not a link.
- **S50:** add `dir="rtl"` so that alignment and punctuation behave correctly.
- **S55:** use CSS for layout. If the table must stay, add `role="presentation"`.

## Still to check on the real pages
- **S14:** whether the video has accurate captions.
- **S18, S53:** whether `<h4>` fits the heading order of the page.
- **S22, S54:** whether the date of birth must follow a set format. If so, show an example (3.3.2).
- **All pages:** page language, keyboard focus, zoom and reflow, and a test with a screen reader. These fragments cannot show that a page conforms to WCAG.

I applied no industry rules. If these pages belong to a regulated service, tell me which one and in which country.
