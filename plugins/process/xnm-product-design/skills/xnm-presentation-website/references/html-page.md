# Every HTML page that is handed over

For each page made with these skills: prototype, report, board, tool. Read before the first line is written, and once more before it goes out. A design system or an agreed look decides colours and type; the rest holds all the same.

**Which rules for what.** Report, board, and the frame around a prototype: all. **The product itself** (screens of a prototype, a start page, an app): its look comes from its own direction, so HTM-02, 07, 09, 13, 14, 16, 17, 21, 23 and 24 do not bind it; a strong ground, very large letters or a face with character are right there when the direction says so. The others hold.

## Purpose first
Write one sentence before building: **who opens this, to do what, and what do they know or have afterwards?** The top of the page answers three questions without scrolling: what is this, why does it exist, what can I do here. A page that begins with controls and no reason has missed this.

## Rules
| Code | Rule |
|---|---|
| HTM-01 | The first screen says what the page is for, and shows its main thing or its one main action |
| HTM-02 | **Type in clear steps,** told apart by size, weight and tone together, not by one of them: title of the page 24 to 32 bold, title of a part 22 bold, small title 16 semibold, text 15, tables and controls 14, notes 13. Quieter text is still easy to read: at least 78 % of the ink, a menu 90 %, 7 to 1 on the ground; the first number 28 to 30. No size between these. A second typeface may carry the titles (`font_head` in the brand file) if it goes with the first; two are the most |
| HTM-03 | The room is used. In a wide window what belongs together stands side by side and stays open. Something is hidden behind a button only when there is no room; no panel covers what one is working on |
| HTM-04 | **Works on every device.** Looked at from 320 to 2560 wide, touch and pointer, and with a phone on its side (844 by 390): 320, 390, 768, 1024, 1440, 1920, 2560. **Nothing is lost on a small window:** every text, picture and control of the wide one is still there, arranged another way (stacked, wrapped, a card, a folded menu), never hidden, cut with dots or out of sight at the side; compare the two, section by section. Nothing runs out sideways, nothing lies on something else, no title is cut; targets for a finger are 44 high; when the menu at the left folds away, its button stands at the top left before the logo, on the side from which the menu comes; bars get lower when the window is low; on very wide windows the content stays in the middle and lines stay short |
| HTM-05 | Every control says what it does and shows its present state. A switch shows all its values. Something with an effect elsewhere says what will be seen there |
| HTM-06 | One main action in a view, the rest quieter. Order comes from space and alignment, then from lines, last from boxes |
| HTM-07 | Quiet ground, one accent, thin lines. No emoji as icons, no gradients or shadows without a job, no card around everything. No large areas of a strong brand colour: bars, menu and opening stay light, the accent stands in buttons, the chosen item and charts |
| HTM-08 | Real words. No placeholder, no text that explains the page's own making |
| HTM-09 | **Top bar and footer stay in place** and carry one light tone that is clearly not the content (about 14 % of the accent on white, with a line; text on it is a deep shade of the same accent, never grey, which looks dull on a tint); **the content between them is plain** white, or plain dark, and never fades out of the tone of the bar. Text on the bars keeps 4.5 to 1. Top left a logo as on any website: the team's own, or a plain mark from the initials of the company or the author, never a drawn stand-in for a logo; beside it the name of the page, larger and bolder than the menu, without a line between, on the same left edge as the content below. A menu in the bar stands in its middle. Footer, one short line: company and department, author, version with the day it was released, and how it may be passed on (Confidential unless said otherwise). Ask once for a name that is missing; never invent it. What is simulated or assumed is said |
| HTM-14 | **Languages and light or dark** at the top right, quiet: a globe with the full name of the language and a list to choose from, and beside it one round button, moon or sun; on small windows both are icons. No row of boxes. The choice is kept. Both themes are looked at: text, charts, logo, chosen buttons. A prototype keeps the theme of its design; only the frame around it changes |
| HTM-15 | **Tables can be read and used:** the head stays, every second row has a light tone, thin lines between the columns, a press on the head sorts, from nine rows on there is a search. **No scrolling sideways:** text wraps, columns without any value are left out on the page, and on a phone each row becomes a card with the names of its columns. A row changes its colour under the pointer only if it can be pressed |
| HTM-10 | Several languages: the language of the reader first, then English, and every text in both. **The typeface has the letters of every language used:** the typeface of the device by default, with one named for Japanese, Korean, Chinese, Thai, Arabic, Hebrew and Hindi; an own typeface only after its letters were checked. More line height for scripts with marks above and below, no letter spacing, and right-to-left languages turn the whole page |
| HTM-16 | A button that does something with data or leads on has an icon before its words: download, copy, delete, start, again, next. The icon never stands alone unless everybody knows it, and then it has a name for screen readers |
| HTM-17 | **Key figures: calm, precise, of value.** One tile leads, on a deep shade of the accent with white figures, a thin bar when it is a share. The others are white with a fine line and a soft shadow, figures of 32 to 38 in the colour of the text, their meaning as a short stroke of colour at the top edge; a zero is quiet. No row of pastel boxes in every colour, and no small grey figures. Colours of charts are few, deep and tested for colour blindness; red, amber and green are kept for their meaning |
| HTM-18 | **Every chart explains itself:** what it shows (title as a sentence), how to read it, what the groups or cards mean. Colour carries the order: what matters most is the strongest |
| HTM-19 | **A screen stands in its device** (phone, tablet, laptop, monitor, browser, built-in display) that looks like one: even rim, metal edge, keys, camera, corners that grow with its size; never a black box with round corners. Copy it from `device-frames.html` beside this page: styles only, for any page and any assistant, no maker's design. The whole device is seen, and nothing of the picture is covered. Before and after stand as a pair: two grounds, sign and word, what changed marked, an arrow between |
| HTM-20 | One way through the page. Where the menu is always seen there is no "Back" and "Next"; they appear where the menu is folded away. **On a small window the menu folds into one button at the top left** (three lines, 44 by 44) and opens on the same side, with the present page marked; it closes on a choice, a press outside and Escape. No row of tabs that runs out of the window. **Every state has a way back that can be seen:** whoever opens a view that hides the frame is told on entering how to return, and the button, Escape and the browser's Back all do it. Corners of controls are 6 to 8, no pills around a list to choose from |
| HTM-21 | **A long page has a rhythm.** Not every part is a heading with a list in two equal columns: the most important one stands on a solid ground, a sequence is a path, a warning has its own ground, words to be spoken stand as a quote, facts get a sign. No two neighbours look alike. Bold belongs to the title and the chosen item, not to every line |
| HTM-22 | A list or table is there for somebody who does something with it; the page says for whom and what. Otherwise it goes, or is folded away |
| HTM-23 | **A heading of a group in a menu is seen to be one:** a line above it, smaller and bolder in the accent, no hand and no ground under the pointer, its entries set in below it. It never looks like an entry that does not answer. What can be pressed looks pressable, everything else does not |
| HTM-24 | The name of the page and what it is stand on one line with a fine line between them, name bold, the rest lighter. Two lines only where there is no room |
| HTM-25 | **Pictures and movement have a job here,** or there are none; no photograph is imitated in SVG or CSS. Before one is chosen or made: `imagery-and-motion.md` in the references of `xnm-art-direction` |
| HTM-26 | **A small mark `XNM`** stands in the corner at the bottom right of a report, a presentation and a board: 9 to 11 high, pale, drawn by the style alone so that no screen reader speaks it, never over words or controls. `"watermark": false` in the file leaves it out, also when the user says so once. **Never on a prototype or a product,** where it would change what people are tested with |
| HTM-11 | Pointer, touch and keyboard work; focus can be seen; text has a contrast of 4.5 to 1 |
| HTM-12 | One theme through a flow, chosen from the scene it tells. The other theme is shown as pairs in a part of its own |
| HTM-13 | It looks like the website of a careful company: white ground, a wide first picture that shows the thing itself, one solid button, corners of 4 to 6, much room around few things. The manner may be learned from good sites; no name, logo, colour code, text or picture of another company goes in |

## Before it goes out
Open it in the three windows, take a picture of each and look, through part 3 of `visual-gate.md` of `xnm-visual-design-review`: what is seen first, is it the purpose, what is too large, what is covered, what is empty. Correct, look again. Then press every control once.

| Weak | Strong |
|---|---|
| A white page with large buttons and "Start test" | Why the study exists and what it decides, then the way to the session |
| A panel over the design, opened and closed for each step | Tasks, design and controls side by side |
| "Scenario 3" | A switch "Connection: On, Off", Off marked, "The next request is not sent. Back to On: it is sent again" |
| Everything 20 to 28 px | 14 to 16 for reading, one number at 30 |

The sizes are our own rule for pages read at a desk; the contrast is WCAG 2.2, 1.4.3.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
