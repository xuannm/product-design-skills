# WF-11 Visual quality

| Field | Value |
|---|---|
| ID | WF-11 |
| Purpose | Get from a brief to an interface with a look of its own, seen rendered, criticised by somebody who did not make it, corrected, and compared |
| Use when | An independent critique with corrections, or before and after, is asked for: "let somebody else judge it", "polish it until it holds" |
| Not when | Something is simply to be made and to look good (`xnm-figma-to-prototype`); a direction is to be found (`xnm-art-direction`); only an opinion is wanted (`xnm-visual-design-review`); one small change in an agreed look; a review of flow and usability (WF-05) |
| Needs | IN-1 a brief, a request or an existing design; IN-2 real content, or permission to assume it |
| Also uses | IN-3 brand, design system, references; IN-4 criteria that decide when it is good enough |
| Before the start | It is known who uses it for what. If not, assume it, mark it, go on |
| Skills | `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system`, `xnm-figma-to-prototype`, `xnm-browser-check`, `xnm-visual-design-review` |
| Leads to | WF-13 for the other screens, states and windows, with R1 and R2; WF-06 to test it with people; WF-08 only if all screens are there |

## Steps
| Step | Does | Skill | Takes | Makes | Goes on when | Quick |
|---|---|---|---|---|---|---|
| S1 | Decides the direction, or takes the approved one as it is, with pictures and motion where the screen needs them; three concepts only if a choice is wanted | `xnm-art-direction` | IN-1, IN-2, IN-3 | R1 direction with its signature and limits | every decision has a value, and what must stay is listed | yes, idea and five decisions |
| S2 | Arranges the hardest screen, large and small | `xnm-visual-hierarchy-design`; letters and colours by `xnm-typography-system` and `xnm-color-system` where they are still open | R1, IN-2 | R2 composition: what comes first, form, both windows | one sentence says why this arrangement and not the other sketches (part 2 of `visual-gate.md`); what the builder already decided by `visual-gate.md` is taken, not made again; where it is unusual, what the user gains by it | yes, what comes first |
| S3 | Builds it with real content and the main states | `xnm-figma-to-prototype`; in a project its own components | R1, R2, IN-2, IN-3 | R3 version 1 | it opens, and the main task can be done; the maker's own gate is left out here, S4 to S6 take its place | yes |
| S4 | Opens it, measures it and takes the pictures: windows, states, themes | `xnm-browser-check` | R3 | R4 pictures and measurements of this version | every picture names version, window, theme and state, or it says that nothing could be rendered | yes, two windows |
| S5 | Criticises the pictures without the maker's reasons: first seconds, gates, points, findings | `xnm-visual-design-review`, in a session of its own where one can be started | IN-1, IN-4, R1, R4 | R5 critique | each point names what was seen; the reviewer is called separate, a person, or self | yes, first seconds and five findings |
| S6 | Corrects: failed gates first, then what hides the main thing, then the rest; renders and judges again | one of `xnm-art-direction`, `xnm-visual-hierarchy-design`, `xnm-typography-system`, `xnm-color-system`, then `xnm-browser-check` and `xnm-visual-design-review` | R3, R5 | R6 next version with pictures and critique | the finding is gone in the picture and no gate broke; what was only clever is taken out; at most three rounds | one round |
| S7 | Compares the versions, keeps the best one that was checked, and says what is open | `xnm-visual-design-review` | R4, R5, R6 | R7 final version with before and after | the kept version is the best judged one, not simply the last | yes, before and after |

## Branches
| If | Then |
|---|---|
| Nothing can be rendered here | Do S1 to S3, then a static review: say what the code states and list what nobody has seen. No points, no "improved" |
| It is a Figma file | S3 builds or changes frames there, S4 takes pictures with the tools of the connection. Without write access, hand over the changes as a list |
| No separate session can be started | Do S5 yourself after looking at the pictures as if for the first time, and call it a self-review |
| Two rounds bring no clear gain | Stop. Keep the better one, or go back to S1 with another idea; no fourth coat of paint |
| A correction breaks something | Back to the version before, and another correction |
| A finding is against brand, system or a wish of the user | Do not correct it. Show both and ask |
| The design system lacks something | Name it as a request to the system; build it apart and marked |
| The user likes it as it is | Stop. Failed gates are still named |

## When something is missing
No brand: the direction is a proposal, say so. No content: write plausible, marked examples; no invented results, customers or numbers of users. No criteria: gates passed and no major finding; with points, 80 of 100 as an estimate. No font: look at the replacement and name it. No pictures from the project: `making-pictures.md` of `xnm-art-direction`.

## Results
| Result | For whom | Made of |
|---|---|---|
| The interface, final version | everybody | R7 |
| Before and after, with what was changed and why | designer, client | R4, R6 |
| Direction | designers, developers | R1, R2 |
| What was checked, by whom, and what is open | product owner | R5, R7 |

## People
The direction is a proposal until those responsible for the brand have seen it; for work inside an approved look nobody has to approve anything first. The critique comes from a separate session or a person where one can be had. Taste decides at the end, and it is the taste of the people responsible.

## Done when
- The final version was opened, and its pictures were looked at after the last change.
- No gate failed, or the failed one stands in the first lines of the answer.
- Every finding is closed, declined with a reason, or open with an owner.
- The kept version is the best judged one, and nothing that worked before is broken.
- It says who criticised, how many rounds were made, and what a person still has to decide.

## If it goes wrong
Points rise and the thing gets duller: the corrections polish what the direction should have decided. Go back to S1. The critic and the maker disagree: show both pictures and the sentence of the brief that is at stake, and let a person choose. The page only works in one window: S2 was skipped for the other.

## Example
**English:** "This is our booking page. It could be anybody's. Make it ours and check it properly."
**Vietnamese:** "Trang đặt lịch này nhìn như của ai cũng được, làm cho ra chất của bên mình rồi soát kỹ giúp."

**Answer, shortened:** The page now opens with the free times as one line of the day, the way your paper diary shows it; the three tiles are gone. Before and after stand side by side in `beside.png`. A separate session criticised the pictures of two rounds; the second is kept. Open: the green of the button is 4.1:1 on your grey, and only you may change either. *Then the direction, the list of changes and what was checked.*

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
