# WF-13 Final screens

| Field | Value |
|---|---|
| ID | WF-13 |
| Purpose | Turn an agreed flow or prototype into the finished screens: every state, real texts, every window, usable by everybody, in a file others can go on with |
| Use when | The way through the task is settled and the screens that will be specified and built do not exist yet, or exist only for the best case |
| Not when | The flow is still open (WF-03, WF-06); the look is open or has to be criticised in rounds (WF-11); finished screens are only judged (WF-05); one screen or one state is wanted (`xnm-figma-production`, `xnm-states-and-feedback-design`) |
| Needs | IN-1 the agreed flow or prototype, such as R7 of WF-03, R7 of WF-04 or R6 of WF-06 |
| Also uses | IN-2 states known so far: R5 of WF-03 or R4 of WF-04; IN-3 design system, or a direction: R1 of WF-11; IN-4 requirements, texts that exist, voice of the brand; IN-5 windows, devices, languages |
| Before the start | It is known what is settled about the flow. What is not stays out, or is drawn as a proposal |
| Skills | `xnm-states-and-feedback-design`, `xnm-ux-writing`, `xnm-writing-review`, `xnm-visual-hierarchy-design`, `xnm-responsive-adaptive-design`, `xnm-figma-production`, `xnm-figma-to-prototype`, `xnm-accessibility-review`, `xnm-browser-check` |
| Leads to | WF-05 for a review by somebody else, with R7; then WF-07 with R1, R2, R6 and R7; WF-11 if the screens work and look like any other |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Lists the screens to make, with their states and windows | `xnm-states-and-feedback-design` | IN-1, IN-2, IN-5 | R1 screen and state list | every screen has an ID, and every state is to be drawn, covered by a shared pattern, or not needed with the reason | yes, main path and its failures |
| S2 | Writes the texts of these screens; texts that exist are reviewed instead | `xnm-ux-writing`; `xnm-writing-review` for texts that exist | IN-1, IN-4, R1 | R2 texts with IDs | no screen holds filler text, and a sentence that waits for a decision is marked | yes, headings, actions, errors |
| S3 | Arranges the hardest screen first, then the others, for each window | `xnm-visual-hierarchy-design`; `xnm-responsive-adaptive-design` if there is more than one window | IN-3, IN-5, R1, R2 | R3 composition with what changes between windows | the first thing seen is the one the task needs, and the longest real text fits | yes, the hardest screen |
| S4 | Builds the screens from the parts of the design system | `xnm-figma-production` with Figma; `xnm-figma-to-prototype` in code | IN-3, R1, R2, R3 | R4 screens, first version | every line of R1 has its screen, and it was read back or opened; the gate comes in S7 | yes |
| S5 | Looks for barriers while they are still cheap to remove | `xnm-accessibility-review`; `xnm-browser-check` measures what opens in a browser | IN-1, R1, R4 | R5 barriers | contrast, target size, text size, labels, order and use without a pointer were each looked at, and what only a build can show is listed | main path |
| S6 | Writes down what a picture does not show | `xnm-accessibility-review`, its list of missing annotations | R1, R4, R5 | R6 notes for the build: name, role, order of focus, what is announced | each control and each change on the screen that nobody triggered has its line | no |
| S7 | Corrects, then tries the screens with long texts, little content and the other windows | `xnm-figma-production` or `xnm-figma-to-prototype`, as in S4 | R2, R4, R5 | R7 final screens with what is open | no barrier that stops a task is left without a named owner, and all screens went through `visual-gate.md` of `xnm-visual-design-review` | yes, critical ones |

## Branches
| If | Then |
|---|---|
| The screens show that the flow does not work | Stop at that point. Back to WF-03 or WF-06 with the screen that shows it |
| There are several languages | Before S7, make the request file from R2 with `xnm-writing-review` and hand it over as `localization.md` in the references of `xnm` says. When translations are back, repeat S7 with them. Without the library for translations, try longer texts and say that no translation was seen |
| A part is missing in the design system | A variant first, then an extension. Something new is a proposal to the owner of the system |
| No file can be written here | R4 is a plan of the layers and numbered screens in text or code. Nothing is called made in Figma |
| Screens exist for the best case only | S1 compares them with the states; the steps after it do what is missing and leave the rest alone |
| A requirement turns out to be missing | Draw the proposal, mark it, ask the product owner |

## When something is missing
No design system: only as much of one as these screens need, called a proposal. No voice of the brand: plain texts, and say so. No windows named: the smallest and the largest that the product meets, as an assumption. No states: S1 finds them from the flow. No device or screen reader: name what was not tried.

## Results
| Result | For whom | Made of |
|---|---|---|
| Final screens in all states and windows | everybody | R7 |
| Screen and state list | who writes the specification, tester | R1 |
| Texts with IDs | writer, translation, developer | R2 |
| Arrangement and what changes between windows | developer | R3 |
| Barriers found and notes for the build | developer, tester | R5, R6 |

## People
The designer looks at the hardest screen after S3, before the others follow. The product owner confirms texts about money, law or data. "Final" means finished for review; approved is what a person says after it.

## Done when
Every state in the list has its screen or its reason, no filler text is left, the main path can be used without a pointer and with enlarged text as far as the design shows it, and somebody else can go on with the file.

## If it goes wrong
The number of screens explodes: draw what a state changes, not the whole screen again. The longest text never fits: change the arrangement, not the size of the letters. The same barrier stands on every screen: correct the part in the design system, once.

## Example
**English:** "The team agreed on the flow for swapping shifts. Now draw all of it properly, with the errors and for tablets too."
**Vietnamese:** "Luồng đổi ca làm đã chốt, giờ dựng đủ màn hình thật, cả lỗi lẫn bản cho máy tính bảng."

**Answer, shortened:** Eleven screens for swapping a shift are in the file: six on the main path, five for what can go wrong, each for phone and tablet. Two things need you: SWP-040 tells the colleague why somebody swaps, and nobody has decided whether they may know. And "Ask for swap" is cut off in the narrow window at double text size, so I moved the date above it. Contrast and sizes were measured in the file; a screen reader was not tried. *Then the screens, the texts and the notes for developers.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
